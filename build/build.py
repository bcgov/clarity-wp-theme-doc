"""Build the Clarity pattern guide from the theme repo.

Usage: python3 build.py <theme_dir> <guide_template.html> <out_dir>

Samples are rendered from the theme's own pattern files and CSS, so the
guide can be rebuilt whenever the theme changes.
"""
import html
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
THEME = Path(sys.argv[1]).resolve()
TEMPLATE = Path(sys.argv[2]).resolve()
OUT = Path(sys.argv[3]).resolve()

# Stylesheets in the order the theme enqueues them on the front end.
CSS_ORDER = [
    "design-tokens.css", "theme.css", "page-templates.css", "components.css", "audience-tabs.css",
    "banners.css", "page-framework.css", "pattern-components.css",
    "reading-navigation.css", "refinements.css", "page-layouts.css",
]


ICONS = {}


def preset(value):
    """Turn a theme.json 'var:preset|color|primary' reference into a CSS variable."""
    if isinstance(value, str) and value.startswith("var:preset|"):
        _, kind, slug = value.split("|")
        return f"var(--wp--preset--{kind}--{slug})"
    return value


def global_css(tj):
    """Approximate the global styles WordPress generates from theme.json."""
    s, st = tj["settings"], tj["styles"]
    v = []
    for c in s["color"]["palette"]:
        v.append(f"--wp--preset--color--{c['slug']}: {c['color']};")
    for f in s["typography"]["fontSizes"]:
        v.append(f"--wp--preset--font-size--{f['slug']}: {f['size']};")
    for f in s["typography"]["fontFamilies"]:
        v.append(f"--wp--preset--font-family--{f['slug']}: {f['fontFamily']};")
    for sp in s["spacing"]["spacingSizes"]:
        v.append(f"--wp--preset--spacing--{sp['slug']}: {sp['size']};")
    gap = st["spacing"]["blockGap"]
    v.append(f"--wp--style--block-gap: {gap};")
    lay = s["layout"]
    v.append(f"--wp--style--global--content-size: {lay['contentSize']};")
    v.append(f"--wp--style--global--wide-size: {lay['wideSize']};")
    t, e = st["typography"], st["elements"]
    h = e["heading"]
    out = [":root {", *("  " + x for x in v), "}"]
    out.append(
        f"body {{ margin: 0; background: {preset(st['color']['background'])}; color: {preset(st['color']['text'])};"
        f" font-family: {preset(t['fontFamily'])}; font-size: {preset(t['fontSize'])}; font-weight: {t['fontWeight']}; line-height: {t['lineHeight']}; }}"
    )
    out.append(f":root :where(h1, h2, h3, h4, h5, h6) {{ color: {preset(h['color']['text'])}; font-weight: {h['typography']['fontWeight']}; line-height: {h['typography']['lineHeight']}; }}")
    for lvl in ("h1", "h2", "h3"):
        out.append(f":root :where({lvl}) {{ font-size: {preset(e[lvl]['typography']['fontSize'])}; }}")
    link = e["link"]
    out.append(f":root :where(a) {{ color: {preset(link['color']['text'])}; text-decoration: underline; }}")
    out.append(f":root :where(a:hover) {{ color: {preset(link[':hover']['color']['text'])}; }}")
    for blk in ("p", "ul, ol"):
        out.append(f":root :where({blk}) {{ font-size: var(--wp--preset--font-size--large); }}")
    # Preset classes WordPress adds for colour and font size choices.
    for c in s["color"]["palette"]:
        out.append(f".has-{c['slug']}-color {{ color: var(--wp--preset--color--{c['slug']}) !important; }}")
        out.append(f".has-{c['slug']}-background-color {{ background-color: var(--wp--preset--color--{c['slug']}) !important; }}")
    for f in s["typography"]["fontSizes"]:
        out.append(f".has-{f['slug']}-font-size {{ font-size: var(--wp--preset--font-size--{f['slug']}) !important; }}")
    # Core layout rules for flow and constrained layouts.
    out += [
        ".wp-block-group { box-sizing: border-box; }",
        ".wp-block-buttons { display: flex; flex-wrap: wrap; gap: .5em; }",
        f".wp-element-button {{ display: inline-block; text-decoration: none; cursor: pointer; background: {preset(e['button']['color']['background'])}; color: {preset(e['button']['color']['text'])}; border-radius: {e['button']['border']['radius']}; padding: .75rem 1.5rem; font-family: inherit; font-weight: 700; font-size: 1rem; line-height: 1.5; }}",
        ".screen-reader-text { border: 0; clip-path: inset(50%); height: 1px; margin: -1px; overflow: hidden; padding: 0; position: absolute; width: 1px; word-wrap: normal !important; }",
        ".wp-block-table table { border-collapse: collapse; width: 100%; } .wp-block-table th, .wp-block-table td { border: 1px solid; padding: .5em; } .wp-block-table figcaption { margin-top: .5em; }",
        ".wp-block-image img { max-width: 100%; height: auto; display: block; } .wp-block-image { margin: 0; }",
        f":root :where(.is-layout-flow) > * {{ margin-block-start: {gap}; margin-block-end: 0; }}",
        ":root :where(.is-layout-flow) > :first-child { margin-block-start: 0; }",
        ":root :where(.is-layout-flow) > :last-child { margin-block-end: 0; }",
        ".is-layout-constrained > * { max-width: var(--wp--style--global--content-size); margin-left: auto; margin-right: auto; }",
    ]
    return "\n".join(out) + "\n"


def font_css(tj):
    rules = []
    for fam in tj["settings"]["typography"]["fontFamilies"]:
        for face in fam.get("fontFace", []):
            src = face["src"][0].replace("file:./", "../../")
            rules.append(
                f"@font-face {{ font-family: '{face['fontFamily']}'; font-style: {face['fontStyle']}; "
                f"font-weight: {face['fontWeight']}; font-display: {face['fontDisplay']}; src: url('{src}') format('woff2'); }}"
            )
    return "\n".join(rules) + "\n"


def front_end(markup, icons):
    """Convert saved block markup to what WordPress would output."""
    def icon(m):
        attrs = json.loads(m.group(1) or "{}")
        name = attrs.get("icon", "info")
        svg = icons.get(name, icons["info"])
        return f'<div class="wp-block-bcgov-clarity-icon bc-component-icon" aria-hidden="true">{svg}</div>'
    markup = re.sub(r"<!-- wp:bcgov-clarity/icon ?(\{.*?\})? /-->", icon, markup)
    markup = markup.replace(
        "<!-- wp:bcgov-clarity/accordion-controls /-->",
        '<div class="wp-block-bcgov-clarity-accordion-controls bc-accordion-controls" data-bc-accordion-controls '
        'data-expanded-message="All sections expanded." data-collapsed-message="All sections collapsed." hidden>'
        '<div class="bc-accordion-actions"><button type="button" data-bc-expand-all>Expand all</button>'
        '<span aria-hidden="true">|</span><button type="button" data-bc-collapse-all>Collapse all</button></div>'
        '<span class="screen-reader-text" data-bc-accordion-status aria-live="polite"></span></div>')
    def featured(m):
        a = json.loads(m.group(1) or "{}")
        visual = a.get("visual", "none")
        if visual == "photo":
            visual = a.get("fallback", "graphic")
        if visual == "graphic":
            visual = "icon"
        media = icons.get(a.get("icon", "document"), icons["document"]) if visual == "icon" else ""
        title = html.escape(a.get("title", ""))
        if a.get("url"):
            title = f'<a href="{html.escape(a["url"])}">{title}</a>'
        date = f'<p class="bc-featured-date">{html.escape(a["date"])}</p>' if a.get("showDate") and a.get("date") else ""
        vis = ""
        if visual != "none":
            hidden = ' aria-hidden="true"' if visual == "solid" else ""
            vis = f'<div class="bc-featured-visual bc-featured-visual-{visual}"{hidden}>{media}</div>'
        return (f'<div class="wp-block-bcgov-clarity-featured-update bc-featured-update">{vis}<div class="bc-featured-copy">'
                f'<h{a.get("headingLevel", 3)} class="bc-featured-title">{title}</h{a.get("headingLevel", 3)}>{date}<p>{a.get("description", "")}</p></div></div>')
    markup = re.sub(r"<!-- wp:bcgov-clarity/featured-update ?(\{.*?\})? /-->", featured, markup)
    markup = markup.replace('class="wp-block-group ', 'class="wp-block-group is-layout-flow wp-block-group-is-layout-flow ')
    markup = re.sub(r"<!-- /?wp:.*?-->", "", markup)
    return markup


INTERACTIVE = {"button", "input", "select", "textarea", "summary", "details", "iframe", "object", "embed", "video", "audio"}


def single_link_cards(markup):
    """Mirror the theme's render filter: a card with exactly one real link becomes clickable as a whole."""
    if "bc-image-card" not in markup and "bc-quick-tile" not in markup:
        return markup
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(markup, "html.parser")
    for card in soup.select(".bc-image-card, .bc-quick-tile"):
        links = card.find_all("a", href=True)
        ok = len(links) == 1 and links[0]["href"].strip() not in ("", "#") and not card.find(INTERACTIVE)
        if ok:
            card["class"] = card.get("class", []) + ["bc-single-link-card"]
    return str(soup)


def pre_customise(raw, opts):
    """Changes made to saved block markup before rendering: block settings and setting classes."""
    if "battrs" in opts:
        # Merge attributes into a self-closing dynamic block, e.g. featured-update.
        block, extra = opts["battrs"].split("::", 1)
        extra = json.loads(extra)
        def merge(m):
            a = json.loads(m.group(1) or "{}")
            a.update(extra)
            return f"<!-- wp:{block} {json.dumps(a)} /-->"
        raw = re.sub(rf"<!-- wp:{re.escape(block)} ?(\{{.*?\}})? /-->", merge, raw)
    if "replace" in opts:
        for pair in opts["replace"].split(";;"):
            old, new = pair.split("::")
            if old not in raw:
                raise SystemExit(f"replace target not found: {old!r}")
            raw = raw.replace(old, new)
    return raw


def fill_in_order(markup, tag, values):
    vals = iter(values.split("|"))
    def sub(m):
        try:
            return m.group(1) + next(vals) + m.group(3)
        except StopIteration:
            return m.group(0)
    return re.sub(rf"(<{tag}(?:\s[^>]*)?>)(.*?)(</{tag}>)", sub, markup, flags=re.S)


def keep_items(markup, item_class, n, closes):
    """Trim a repeating group to n items, or extend it by copying the last item.
    closes is how many </div> tags end one item (its own plus nested divs)."""
    starts = [m.start() for m in re.finditer(rf'<div class="[^"]*\b{item_class}">', markup)]
    items = []
    for st in starts:
        pos = st
        for _ in range(closes):
            pos = markup.index("</div>", pos) + len("</div>")
        items.append((st, pos))
    if not items:
        raise SystemExit(f"no items of class {item_class}")
    chunks = [markup[a:b] for a, b in items]
    kept = chunks[:n] + [chunks[-1]] * max(0, n - len(chunks))
    return markup[:items[0][0]] + "".join(kept) + markup[items[-1][1]:]


def customise(markup, opts):
    """Swap in realistic sample text and optional heading level."""
    if "keep" in opts:
        item_class, n, closes = opts["keep"].split(":")
        markup = keep_items(markup, item_class, int(n), int(closes))
    if "tones" in opts:
        tones = iter(opts["tones"].split(","))
        def tone(m):
            try:
                return m.group(0)[:-1] + " bc-comparison-tone-" + next(tones) + '"'
            except StopIteration:
                return m.group(0)
        markup = re.sub(r'class="[^"]*\bbc-comparison-card"', tone, markup)
    if "icons" in opts:
        names = iter(opts["icons"].split("|"))
        def swap(m):
            try:
                name = next(names)
            except StopIteration:
                return m.group(0)
            return m.group(1) + ICONS[name]
        markup = re.sub(r'(<div class="wp-block-bcgov-clarity-icon bc-component-icon" aria-hidden="true">)(<svg.*?</svg>)', swap, markup)
    if "h2" in opts:
        markup = fill_in_order(markup, "h2", opts["h2"])
    if "h3s" in opts:
        markup = fill_in_order(markup, "h3", opts["h3s"])
    if "ps" in opts:
        markup = fill_in_order(markup, "p", opts["ps"])
    if "lis" in opts:
        # Plain list items only; step blocks are also <li> elements but carry a class.
        vals = iter(opts["lis"].split("|"))
        def li_sub(m):
            try:
                return "<li>" + next(vals) + "</li>"
            except StopIteration:
                return m.group(0)
        markup = re.sub(r"<li>(.*?)</li>", li_sub, markup, flags=re.S)
    for key, val in opts.items():
        if key.startswith("f_"):
            markup = fill_in_order(markup, key[2:], val)
    for tag in ("p", "h3", "li"):
        key = f"link_{tag}s"
        if key in opts:
            which = opts[key]
            count = 0
            def wrap(m):
                nonlocal count
                count += 1
                if which != "all" and str(count) not in which.split(","):
                    return m.group(0)
                if "<a " in m.group(2):
                    return m.group(0)
                return f'{m.group(1)}<a href="#example">{m.group(2)}</a>{m.group(3)}'
            tag_re = r"(<li>)(.*?)(</li>)" if tag == "li" else rf"(<{tag}(?:\s[^>]*)?>)(.*?)(</{tag}>)"
            markup = re.sub(tag_re, wrap, markup, flags=re.S)
    if "heading" in opts:
        markup = re.sub(r"(<h3 class=\"wp-block-heading\">).*?(</h3>)", lambda m: m.group(1) + opts["heading"] + m.group(2), markup, count=1)
    if "body" in opts:
        markup = re.sub(r"<p>.*?</p>", lambda m: opts["body"], markup, count=1)
    if "level" in opts:
        lvl = opts["level"]
        markup = re.sub(r"<h3 class=\"wp-block-heading\">(.*?)</h3>", rf'<h{lvl} class="wp-block-heading">\1</h{lvl}>', markup, count=1)
    return markup


PAGE_SHELL = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
{links}
<style>
body {{ margin: 0; padding: 1.25rem 0 0; background: #fff; }}
.wp-site-blocks {{ min-height: 0 !important; }}
/* Added by the guide, not the theme: numbered outlines and a stand-in for the feedback plugin */
[data-part] {{ position: relative; outline: 2px dashed #b3261e; outline-offset: 3px; }}
[data-part]::before {{ content: attr(data-part); position: absolute; z-index: 60; top: -.85rem; left: -.85rem; width: 1.6rem; height: 1.6rem; border-radius: 50%; background: #b3261e; color: #fff; font: 700 .9rem/1.6rem "BC Sans", sans-serif; text-align: center; }}
.guide-standin {{ border: 1px dashed #9c9c9c; background: #f3f2f1; padding: 1.25rem; margin: 1.5rem 0; font-size: 1rem; color: #313132; }}
</style>
</head><body>
<div class="wp-site-blocks">
{body}
</div>
<script src="../theme/js/components.js"></script>
<script src="../theme/js/page-navigation.js"></script>
<script src="../theme/js/reading-navigation.js"></script>
<script>
(function () {{
  document.addEventListener('click', function (e) {{ var a = e.target.closest('a[href^="#"]'); if (a) e.preventDefault(); }});
  function send() {{ parent.postMessage({{ clarityHeight: Math.ceil(document.querySelector('.wp-site-blocks').getBoundingClientRect().height + 20), id: location.pathname }}, '*'); }}
  new ResizeObserver(send).observe(document.body);
  window.addEventListener('load', send);
  window.addEventListener('message', function (e) {{ if (e.data === 'clarityMeasure') send(); }});
}})();
</script>
</body></html>
"""

SAMPLE_SHELL = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
{links}
<style>body {{ padding: 1.5rem clamp(1rem, 3vw, 2rem); background: transparent; }} .wp-site-blocks {{ min-height: 0 !important; }}</style>
</head><body>
<div class="wp-site-blocks"><main><div class="entry-content wp-block-post-content is-layout-constrained">
{body}
</div></main></div>
<script src="../theme/js/components.js"></script>
<script src="../theme/js/audience-tabs.js"></script>
<script>
(function () {{
  function send() {{ parent.postMessage({{ clarityHeight: Math.ceil(document.querySelector('.wp-site-blocks').getBoundingClientRect().height + parseFloat(getComputedStyle(document.body).paddingTop) + parseFloat(getComputedStyle(document.body).paddingBottom)), id: location.pathname }}, '*'); }}
  new ResizeObserver(send).observe(document.body);
  window.addEventListener('load', send);
  window.addEventListener('message', function (e) {{ if (e.data === 'clarityMeasure') send(); }});
}})();
</script>
</body></html>
"""


def icon_section(rendered):
    """Icon reference built from the theme's own icon list, groups and search words."""
    topics = json.loads((HERE / "icon_topics.json").read_text())
    icons, labels = rendered["icons"], rendered["icon_labels"]
    theme_groups, theme_words = rendered["icon_groups"], rendered["icon_keywords"]
    notes = {g["name"]: g.get("note") for g in topics["groups"]}
    order = [g["name"] for g in topics["groups"]]
    groups = {}
    for name in sorted(icons, key=lambda k: labels[k].lower()):
        groups.setdefault(theme_groups.get(name) or "Other", []).append(name)
    names = sorted(groups, key=lambda g: (order.index(g) if g in order else len(order), g))
    out = []
    for g in names:
        tiles = []
        for name in groups[g]:
            seen, words = set(), []
            for w in theme_words.get(name, "").split(","):
                w = w.strip()
                if w and w.lower() not in seen and w.lower() != labels[name].lower():
                    seen.add(w.lower()); words.append(w)
            words = ", ".join(words)
            tiles.append(
                f'<li class="icon-tile" id="icon-{name}" data-search="{html.escape((labels[name] + " " + words).lower())}">'
                f'{icons[name]}<span class="icon-name">{html.escape(labels[name])}</span>'
                + (f'<span class="icon-words">{html.escape(words)}</span>' if words else "") + "</li>"
            )
        note = f'<p class="icon-note">{html.escape(notes[g])} <span class="src src-rec">Recommendation</span></p>' if notes.get(g) else ""
        out.append(f'<div class="icon-group"><h3 class="icon-group-name">{html.escape(g)}</h3>{note}<ul class="icon-grid">{"".join(tiles)}</ul></div>')
    return f'<p class="icon-count">{len(icons)} icons</p>' + "".join(out)


GENERIC_WORDS = ("clarity", "bc public service", "b.c. public service")


def finder_section(tpl, rendered):
    """A-Z list of every inserter pattern, its guide entry, category and search words."""
    rows = {}
    for m in re.finditer(r'<clarity-sample\s+([^>]*?)/?>', tpl):
        slug = re.search(r'slug="([^"]+)"', m.group(1)).group(1)
        if slug in rows:
            continue
        before = tpl[:m.start()]
        entry = re.findall(r'<h3 class="pattern" id="([^"]+)"[^>]*>([^<]+)</h3>', before)[-1]
        cat = re.findall(r'<h2 class="section" id="([^"]+)"[^>]*>([^<]+)</h2>', before)[-1]
        meta = rendered["patterns"][slug]["meta"]
        title = meta["Title"]
        words = []
        for w in meta.get("Keywords", "").split(","):
            w = w.strip()
            lw = w.lower()
            if not w or any(g in lw for g in GENERIC_WORDS) or lw == title.lower() or ":" in w or w in words:
                continue
            words.append(w)
        rows[slug] = (title, entry[0], cat[1], words[:8])
    body = ""
    for title, eid, cat, words in sorted(rows.values(), key=lambda r: r[0].lower()):
        search = html.escape(f"{title} {cat} {' '.join(words)}".lower())
        body += (f'<tr data-search="{search}"><th scope="row"><a href="#{eid}">{html.escape(title)}</a></th>'
                 f'<td>{html.escape(cat)}</td><td>{html.escape(", ".join(words))}</td></tr>')
    return (f'<p>Every pattern in the block inserter, A to Z. The search words find the pattern in the inserter.</p>'
            f'<div class="icon-filter"><label for="finder-input">Filter patterns</label>'
            f'<input id="finder-input" type="search" placeholder="For example: tabs, steps, contact" autocomplete="off">'
            f'<p id="finder-results" class="icon-results" aria-live="polite"></p></div>'
            f'<div class="table-wrap"><table class="change finder"><thead><tr><th scope="col">Pattern</th>'
            f'<th scope="col">Category</th><th scope="col">Search words</th></tr></thead><tbody>{body}</tbody></table></div>')


def main():
    tj = json.loads((THEME / "theme.json").read_text())
    style = (THEME / "style.css").read_text()
    version = re.search(r"Version:\s*(\S+)", style).group(1)
    commit = subprocess.run(["git", "-C", str(THEME), "log", "-1", "--format=%h|%ad", "--date=format:%B %-d, %Y"],
                            capture_output=True, text=True).stdout.strip().split("|")

    tpl = TEMPLATE.read_text()
    samples = re.findall(r"<clarity-sample\s+([^>]*?)/?>", tpl)
    slugs = sorted({re.search(r'slug="([^"]+)"', a).group(1) for a in samples})
    global ICONS
    rendered = json.loads(subprocess.run(["php", str(HERE / "render_patterns.php"), str(THEME), *slugs],
                                         capture_output=True, text=True, check=True).stdout)

    ICONS = rendered["icons"]
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "theme" / "css").mkdir(parents=True)
    (OUT / "assets" / "fonts").mkdir(parents=True)
    (OUT / "samples").mkdir()
    shutil.copytree(THEME / "assets" / "images", OUT / "assets" / "images")
    for f in (THEME / "assets" / "fonts").glob("*.woff2"):
        shutil.copy(f, OUT / "assets" / "fonts" / f.name)
    (OUT / "theme" / "js").mkdir(parents=True)
    for f in ("components.js", "audience-tabs.js", "page-navigation.js", "reading-navigation.js"):
        shutil.copy(THEME / "assets" / "js" / f, OUT / "theme" / "js" / f)
    for f in CSS_ORDER:
        shutil.copy(THEME / "assets" / "css" / f, OUT / "theme" / "css" / f)
    (OUT / "theme" / "css" / "wp-global.css").write_text(global_css(tj))
    (OUT / "theme" / "css" / "fonts.css").write_text(font_css(tj))
    links = "\n".join(f'<link rel="stylesheet" href="../theme/css/{f}">' for f in ["fonts.css", "wp-global.css", *CSS_ORDER])

    counter = {}

    def sample(m):
        attrs = dict(re.findall(r'(\w+)="([^"]*)"', m.group(1)))
        slug = attrs.pop("slug")
        label = attrs.pop("label", "")
        caption = html.unescape(attrs.pop("caption", ""))
        opts = {k: html.unescape(v) for k, v in attrs.items()}
        pat = rendered["patterns"][slug]
        body = single_link_cards(customise(front_end(pre_customise(pat["html"], opts), rendered["icons"]), opts))
        counter[slug] = counter.get(slug, 0) + 1
        name = f"{slug}-{counter[slug]}.html"
        (OUT / "samples" / name).write_text(SAMPLE_SHELL.format(title=html.escape(pat["meta"]["Title"]), links=links, body=body))
        title = html.escape(pat["meta"]["Title"])
        shown = html.escape(label) if label else title
        return (
            f'<figure class="sample" data-slug="{slug}">'
            f'<div class="sample-frame">'
            f'<div class="sample-bar"><span class="sample-tag">Sample</span><span class="sample-label">{shown}</span>'
            f'<span class="sample-views" role="group" aria-label="Preview width for {shown}">'
            f'<button type="button" class="view-btn" aria-pressed="true" data-width="">Desktop</button>'
            f'<button type="button" class="view-btn" aria-pressed="false" data-width="375">Mobile</button></span></div>'
            f'<div class="sample-stage"><iframe src="samples/{name}" title="Sample: {shown}" loading="lazy"></iframe></div>'
            f'</div>'
            + (f"<figcaption>{caption}</figcaption>" if caption else "")
            + "</figure>"
        )

    def page_sample(m):
        attrs = {k: html.unescape(v) for k, v in re.findall(r'(\w+)="([^"]*)"', m.group(1))}
        name = f"page-{attrs['file']}.html"
        body = (HERE / "page_samples" / f"{attrs['file']}.html").read_text()
        shown = html.escape(attrs["label"])
        (OUT / "samples" / name).write_text(PAGE_SHELL.format(title=shown, links=links, body=body))
        return (
            f'<figure class="sample sample-page">'
            f'<div class="sample-frame">'
            f'<div class="sample-bar"><span class="sample-tag">Sample page</span><span class="sample-label">{shown}</span>'
            f'<span class="sample-views" role="group" aria-label="Preview width for {shown}">'
            f'<button type="button" class="view-btn" aria-pressed="true" data-width="">Desktop</button>'
            f'<button type="button" class="view-btn" aria-pressed="false" data-width="375">Mobile</button></span></div>'
            f'<div class="sample-stage"><div class="scale-box"><iframe src="samples/{name}" title="Sample page: {shown}" loading="lazy"></iframe></div></div>'
            f'</div><figcaption>{attrs["caption"]}</figcaption></figure>'
        )

    page = re.sub(r"<clarity-page-sample\s+([^>]*?)/?>", page_sample, tpl)
    page = re.sub(r"<clarity-sample\s+([^>]*?)/?>", sample, page)
    # Pull pattern descriptions from the theme so the guide matches the inserter.
    page = re.sub(r"\{\{desc:([\w-]+)\}\}",
                  lambda m: html.escape(rendered["patterns"][m.group(1)]["meta"]["Description"].replace(" Included with this site's theme.", "")),
                  page)
    page = page.replace("{{icons}}", icon_section(rendered))
    page = page.replace("{{finder}}", finder_section(tpl, rendered))
    page = page.replace("{{version}}", version).replace("{{commit}}", commit[0]).replace("{{commit_date}}", commit[1])
    (OUT / "index.html").write_text(page)
    print(f"Built {len(counter)} patterns, {sum(counter.values())} samples, theme {version} at {commit[0]}")


if __name__ == "__main__":
    main()
