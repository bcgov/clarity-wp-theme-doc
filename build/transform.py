"""Turn guide.html (one long page) into guide.final.html (one view per section).

- Replaces repeated heading guidance with links to the Heading levels reference
- Wraps each section in a view, adds a home view, a short menu and previous/next links
"""
import re

SRC, OUT = "guide.html", "guide.final.html"
t = open(SRC).read()
LINK = '<a href="#heading-levels">Heading levels</a>'
WSG = '<span class="src src-wsg">Web Style Guide</span>'

# ------------------------------------------------------------------ headings
r0 = t.index("<!-- GEN:refs START -->")
r1 = t.index("<!-- GEN:refs END -->")
head_part, refs_part, tail_part = t[:r0], t[r0:r1], t[r1:]

def dedupe_headings(s):
    drop = [
        "Change the heading level", "The heading looks too big or too small", "A heading looks too big or too small",
        "The gold line is missing above my heading", "I want to remove the gold line", "An H2 in the card has no gold line",
        "A heading in a panel is missing from On this page",
    ]
    for summary in drop:
        s = re.sub(r'<details class="task">\s*<summary>' + re.escape(summary) + r'</summary>.*?</details>\n?', "", s, flags=re.S)

    level_phrases = [
        "one level below the", "Use H2 for main sections", "Never skip a level", "Avoid H5",
        "Make headings specific", "Use sentence case. Do not end a heading", "Do not bold, italicize or underline headings",
        "Point headings go one level below",
    ]
    repl = f"<li>Set heading levels to fit the page. See {LINK} {WSG}</li>"
    def li_sub(m):
        inner = m.group(1)
        return repl if any(p.lower() in inner.lower() for p in level_phrases) else m.group(0)
    s = re.sub(r"<li>((?:(?!<li[\s>]).)*?)</li>", li_sub, s, flags=re.S)
    s = re.sub(r"(" + re.escape(repl) + r"\s*)+", repl + "\n", s)  # one per list

    s = re.sub(r'<tr><th scope="row">Heading levels?</th><td>.*?</td><td>.*?</td></tr>',
               f'<tr><th scope="row">Heading level</th><td>Depends on where the pattern sits</td><td>See {LINK}</td></tr>', s, flags=re.S)

    note = f'<p class="fix-note">For heading problems, see {LINK}.</p>\n'
    s = re.sub(r'(<h4 id="[^"]*-fixes">Fixes</h4>\s*)(?=<!--|<h3 class="pattern"|<h2 class="section")', r"\1" + note, s)
    return s

BASICS = [
    ("Add a list", 'Type "- "', "add-a-list", "Add a list"),
    ("Add a subheading", 'Type "/heading"', "add-a-heading", "Add a heading"),
    ("Add a link", "Ctrl+K", "add-a-link", "Add a link"),
    ("Change an image", "Alternative text", "replace-an-image", "Replace an image"),
]

def collapse_basics(s):
    """Replace the generic how-to boxes in each pattern entry with one line that links to Editing content."""
    parts = re.split(r'(?=<h3 class="pattern")', s)
    out = []
    for part in parts:
        found = []
        def take(m):
            summary, body = m.group(1), m.group(2)
            for name, marker, anchor, label in BASICS:
                if summary == name and marker in body and "Add column" not in body and "Add link</span> below" not in body:
                    if (anchor, label) not in found:
                        found.append((anchor, label))
                    return "\x00BASIC\x00"
            return m.group(0)
        part = re.sub(r'<details class="task">\s*<summary>([^<]+)</summary>(.*?)</details>\n?', take, part, flags=re.S)
        if found:
            links = [f'<a href="#{anchor}">{label}</a>' for anchor, label in found]
            joined = links[0] if len(links) == 1 else ", ".join(links[:-1]) + " and " + links[-1]
            nouns = {"add-a-list": "lists", "add-a-heading": "headings", "add-a-link": "links", "replace-an-image": "images"}
            ns = [nouns[x] for x, _ in found]
            subject = ns[0] if len(ns) == 1 else ", ".join(ns[:-1]) + " and " + ns[-1]
            line = f'<p class="basic-link">For {subject}, see {joined}. The steps are the same as anywhere else.</p>\n'
            part = part.replace("\x00BASIC\x00", line, 1).replace("\x00BASIC\x00", "")
        out.append(part)
    return "".join(out)

t = collapse_basics(dedupe_headings(head_part)) + refs_part + tail_part

# ------------------------------------------------------------------ views
m0, m1 = t.index('<main id="main">') + len('<main id="main">'), t.index("</main>")
main = t[m0:m1]
first = main.index('<h2 class="section"')
pre, body = main[:first], main[first:]

pre_global = pre[: pre.index("<h1")]          # draft banner and legend
home_intro = pre[pre.index("<h1"):]          # h1 and lead
home_intro = home_intro.replace("<h1>", '<h1 id="home" tabindex="-1">', 1)

starts = [m.start() for m in re.finditer(r'<h2 class="section" id="', body)] + [len(body)]
chunks = [body[a:b] for a, b in zip(starts, starts[1:])]
REF_IDS = ["editor-basics", "page-parts", "keep-patterns-working", "heading-levels", "icons"]

views, cats, refs, devs, edits, helps, abouts = [], [], [], [], [], [], []
DEV_IDS = ["developers"]
EDIT_IDS = ["write-text", "select-move", "links-anchors", "images-documents", "find-pages", "save-publish"]
HELP_IDS = ["troubleshooting"]
for c in chunks:
    vid, title = re.match(r'<h2 class="section" id="([^"]+)">([^<]+)</h2>', c).groups()
    lead = re.search(r'</h2>\s*<p class="lead">(.*?)</p>', c, flags=re.S)
    pats = re.findall(r'<h3 class="pattern" id="([^"]+)"[^>]*>([^<]+)</h3>', c)
    info = dict(id=vid, title=title, lead=re.sub(r"<span class=\"src.*?</span>", "", lead.group(1)).strip() if lead else "", pats=pats, html=c)
    info["subs"] = re.findall(r'<h3 class="ref" id="([^"]+)"[^>]*>([^<]+)</h3>', c)
    if pats:
        cats.append(info)
    elif vid in REF_IDS:
        refs.append(info)
    elif vid in DEV_IDS:
        devs.append(info)
    elif vid in EDIT_IDS:
        edits.append(info)
    elif vid == "about":
        abouts.append(info)
    elif vid in HELP_IDS:
        helps.append(info)
    views.append(info)

def pager(i):
    prev = cats[i - 1] if i > 0 else None
    nxt = cats[i + 1] if i + 1 < len(cats) else None
    a = f'<a class="pager-prev" href="#{prev["id"]}"><span>Previous</span>{prev["title"]}</a>' if prev else "<span></span>"
    b = f'<a class="pager-next" href="#{nxt["id"]}"><span>Next</span>{nxt["title"]}</a>' if nxt else "<span></span>"
    return f'<nav class="pager" aria-label="Other categories">{a}{b}</nav>'

out = []
for v in views:
    h = v["html"].replace(f'<h2 class="section" id="{v["id"]}">', f'<h2 class="section" id="{v["id"]}" tabindex="-1">', 1)
    extra = pager(cats.index(v)) if v in cats else ""
    if (v in refs or v in devs or v in edits or v in helps or v in abouts) and len(v["subs"]) > 1:
        jl = '<p class="jumps-label">On this page</p><ul class="jumps" aria-label="' + v["title"] + ' sections">' + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in v["subs"]) + "</ul>"
        h = re.sub(r'(<p class="lead">.*?</p>)', lambda m: m.group(1) + "\n" + jl, h, count=1, flags=re.S)
    out.append(f'<section class="view" id="view-{v["id"]}" data-title="{v["title"]}" hidden>\n{h}{extra}\n</section>\n')

def cat_items(items, show_patterns):
    lis = []
    for c in items:
        pats = ""
        if show_patterns:
            pats = '<span class="cat-patterns">' + " · ".join(f'<a href="#{p[0]}">{p[1]}</a>' for p in c["pats"]) + "</span>"
        lis.append(f'<li><a href="#{c["id"]}">{c["title"]}</a><span class="cat-lead">{c["lead"]}</span>{pats}</li>')
    return '<ul class="cat-list">' + "".join(lis) + "</ul>"

search_view = '''<section class="view" id="view-search" data-title="Search">
<h2 class="section" id="search" tabindex="-1">Search results</h2>
<p class="search-status" id="search-status" aria-live="polite">Type a word in Search the guide.</p>
<ol class="search-results" id="search-results"></ol>
</section>
'''
home = f'''<section class="view" id="view-home" data-title="Home">
{home_intro}
<p>New to Clarity? Start with <a href="#about">About Clarity and this guide</a>.</p>
<h2 class="home-h" id="common-patterns">Common patterns</h2>
<p>Start with these. They're in the <span class="ui">Common patterns</span> category, just below <span class="ui">All</span> in the pattern inserter. Each one is also in its usual category. <span class="src src-theme">Theme</span></p>
<ul class="jumps common-list" aria-label="Common patterns"><li><a href="#outlined-text-card">Outlined text card</a></li><li><a href="#icon-summaries">Icon summaries</a></li><li><a href="#callout">Callout: main point</a></li><li><a href="#notice">Notice: information</a></li><li><a href="#notice">Notice: warning</a></li><li><a href="#before-start">Checklist: before you start</a></li><li><a href="#steps">Steps: cards</a></li><li><a href="#links-compact">Links: compact list</a></li><li><a href="#accordions">Accordion: group</a></li><li><a href="#data-table">Data table</a></li></ul>
<h2 class="home-h">Pattern categories</h2>
{cat_items(cats, True)}
<h2 class="home-h">Editing content</h2>
{cat_items(edits, False)}
<h2 class="home-h">Reference</h2>
{cat_items(refs, False)}
<h2 class="home-h">Help</h2>
{cat_items(helps, False)}
<h2 class="home-h">For developers</h2>
{cat_items(devs, False)}
<h2 class="home-h" id="pattern-finder">Find a pattern</h2>
{{{{finder}}}}
</section>
'''
main_new = pre_global + home + search_view + "".join(out)
t = t[:m0] + main_new + t[m1:]

# ------------------------------------------------------------------ menu
def sub(c):
    return '<ul class="toc-sub">' + "".join(f'<li><a href="#{pid}">{name}</a></li>' for pid, name in c["pats"]) + "</ul>"
nav = ('<nav class="toc" aria-label="Guide contents">\n'
       '<form class="toc-search" role="search" action="#search"><label for="guide-search">Search the guide</label>'
       '<input type="search" id="guide-search" autocomplete="off" spellcheck="false"></form>\n'
       '<button type="button" class="toc-toggle" aria-expanded="false" aria-controls="toc-body">'
       '<span class="toc-toggle-label">Guide menu</span><span class="toc-where"></span></button>\n'
       '<div class="toc-body" id="toc-body">\n<p class="toc-home"><a href="#home">Guide home</a></p>\n'
       '<ul class="toc-cats toc-about"><li data-view="about"><a href="#about">About Clarity and this guide</a></li></ul>\n'
       '<h2>Patterns</h2>\n<ul class="toc-cats">'
       + "".join(f'<li data-view="{c["id"]}"><a href="#{c["id"]}">{c["title"]}</a>{sub(c)}</li>' for c in cats)
       + '</ul>\n<h2>Editing content</h2>\n<ul class="toc-cats">'
       + "".join(f'<li data-view="{r["id"]}"><a href="#{r["id"]}">{r["title"]}</a>' + ('<ul class="toc-sub">' + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in r["subs"]) + '</ul>' if len(r["subs"]) > 1 else '') + '</li>' for r in edits)
       + '</ul>\n<h2>Reference</h2>\n<ul class="toc-cats">'
       + "".join(f'<li data-view="{r["id"]}"><a href="#{r["id"]}">{r["title"]}</a>' + ('<ul class="toc-sub">' + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in r["subs"]) + '</ul>' if len(r["subs"]) > 1 else '') + '</li>' for r in refs)
       + '</ul>\n<h2>Help</h2>\n<ul class="toc-cats">'
       + "".join(f'<li data-view="{r["id"]}"><a href="#{r["id"]}">{r["title"]}</a>' + ('<ul class="toc-sub">' + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in r["subs"]) + '</ul>' if len(r["subs"]) > 1 else '') + '</li>' for r in helps)
       + '</ul>\n<h2>For developers</h2>\n<ul class="toc-cats">'
       + "".join(f'<li data-view="{r["id"]}"><a href="#{r["id"]}">{r["title"]}</a>' + ('<ul class="toc-sub">' + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in r["subs"]) + '</ul>' if len(r["subs"]) > 1 else '') + '</li>' for r in devs)
       + '</ul>\n<h2>For reviewers</h2>\n<ul class="toc-cats">'
       '<li><a href="https://claude.ai/artifact/PkfhWfF6god6bbortkL6kr" target="_blank" rel="noopener">Question tracker</a></li>'
       '<li data-view="sources"><a href="#sources">Sources</a></li></ul>\n</div>\n</nav>')
t = re.sub(r'<nav class="toc".*?</nav>', lambda m: nav, t, flags=re.S)

# ------------------------------------------------------------------ script: router replaces scroll spy
old = t[t.index("  const links = Array.from(document.querySelectorAll('.toc a[href^=\"#\"]'));"):t.index("  const search = document.getElementById(\"icon-filter-input\");")]
router = r'''  const views = Array.from(document.querySelectorAll('.view'));
  const navItems = Array.from(document.querySelectorAll('.toc-cats > li[data-view]'));
  let firstRoute = true;
  const route = () => {
    let id = '';
    try { id = decodeURIComponent(location.hash.slice(1)); } catch (err) {}
    let target = id ? document.getElementById(id) : null;
    let view = target ? target.closest('.view') : null;
    if (!view) { view = document.getElementById('view-home'); target = null; }
    views.forEach((v) => { v.hidden = v !== view; });
    const key = view.id.replace(/^view-/, '');
    navItems.forEach((li) => {
      const on = li.dataset.view === key;
      li.classList.toggle('is-open', on);
      const a = li.querySelector(':scope > a');
      if (on) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
    });
    document.querySelectorAll('.toc-sub a').forEach((a) => {
      if (target && a.getAttribute('href') === '#' + target.id) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current');
    });
    document.querySelector('.toc-home a').toggleAttribute('aria-current', key === 'home');
    document.title = (key === 'home' ? '' : view.dataset.title + ' | ') + 'Clarity pattern guide (draft)';
    const heading = view.querySelector('h1, h2.section');
    if (target && target !== heading && target.id !== 'home') {
      requestAnimationFrame(() => target.scrollIntoView({ block: 'start' }));
    } else {
      window.scrollTo(0, 0);
      if (!firstRoute && heading && key !== 'search') heading.focus({ preventScroll: true });
    }
    const where = document.querySelector('.toc-where');
    if (where) where.textContent = key === 'home' ? 'Home' : view.dataset.title;
    const tg = document.querySelector('.toc-toggle');
    if (tg) { tg.setAttribute('aria-expanded', 'false'); document.querySelector('.toc').classList.remove('is-open'); }
    view.querySelectorAll('.sample iframe').forEach((f) => { try { f.contentWindow.postMessage('clarityMeasure', '*'); } catch (err) {} });
    firstRoute = false;
  };
  const tocToggle = document.querySelector('.toc-toggle');
  tocToggle.addEventListener('click', () => {
    const open = tocToggle.getAttribute('aria-expanded') !== 'true';
    tocToggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    document.querySelector('.toc').classList.toggle('is-open', open);
  });
  window.addEventListener('hashchange', route);
  route();

  // Full-guide search
  const sInput = document.getElementById('guide-search');
  const sForm = sInput.closest('form');
  const sList = document.getElementById('search-results');
  const sStatus = document.getElementById('search-status');
  let index = null;
  const clean = (x) => x.replace(/\s+/g, ' ').trim();
  const textOf = (el) => {
    let out = '';
    const tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    let t;
    while ((t = tw.nextNode())) { if (!t.parentElement.closest('.src, .sample, svg, button, script, style')) out += t.nodeValue; }
    return clean(out);
  };
  const buildIndex = () => {
    index = [];
    document.querySelectorAll('.view').forEach((view) => {
      if (view.id === 'view-home' || view.id === 'view-search') return;
      const vt = view.dataset.title;
      let cur = null;
      let parentTitle = '';
      const walker = document.createTreeWalker(view, NodeFilter.SHOW_ELEMENT, {
        acceptNode: (n) => n.matches('.sample, iframe, script, style, .src, .pager, .jumps, nav, button, svg') ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT,
      });
      let n;
      while ((n = walker.nextNode())) {
        if (/^H[2-4]$/.test(n.tagName) && n.id) {
          const lv = +n.tagName[1];
          let title = textOf(n);
          if (lv === 3) parentTitle = title;
          if (lv === 4 && parentTitle) title = parentTitle + ': ' + title;
          cur = { id: n.id, title, view: vt, level: lv, text: [] };
          index.push(cur);
        } else if (cur && n.matches('p, li, td, th, dt, dd, h4, h5, figcaption, summary, caption')) {
          if (!n.querySelector('p, li, td, th, dd')) { const tx = textOf(n); if (tx) cur.text.push(tx); }
        }
      }
    });
    index.forEach((e) => { e.body = e.text.join(' · '); e.lt = e.title.toLowerCase(); e.lb = e.body.toLowerCase(); });
  };
  const esc = (x) => x.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const mark = (x, words) => {
    const ws = words.filter((w) => w.length > 1).sort((a, b) => b.length - a.length).map((w) => w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'));
    if (!ws.length) return esc(x);
    const re = new RegExp('(' + ws.join('|') + ')', 'gi');
    return x.split(re).map((part, i) => (i % 2 ? '<mark>' + esc(part) + '</mark>' : esc(part))).join('');
  };
  const snippet = (e, words) => {
    const i = Math.max(0, e.lb.indexOf(words[0]));
    if (i < 0 || !e.body) return '';
    const start = Math.max(0, e.body.lastIndexOf(' ', Math.max(0, i - 60)));
    let s = e.body.slice(start, start + 180);
    if (start + 180 < e.body.length) s = s.slice(0, s.lastIndexOf(' '));
    return (start > 0 ? '… ' : '') + s.trim() + (start + 180 < e.body.length ? ' …' : '');
  };
  const runSearch = () => {
    if (!index) buildIndex();
    const q = sInput.value.trim().toLowerCase();
    sList.innerHTML = '';
    if (q.length < 2) { sStatus.textContent = 'Type at least 2 letters in Search the guide.'; return; }
    const words = q.split(/\s+/).filter(Boolean);
    const hits = [];
    index.forEach((e) => {
      if (!words.every((w) => e.lt.includes(w) || e.lb.includes(w))) return;
      let score = 0;
      words.forEach((w) => { if (e.lt.includes(w)) score += 10; if (e.lt === q) score += 20; score += Math.min(5, e.lb.split(w).length - 1); });
      if (words.length > 1 && (e.lt.includes(q) || e.lb.includes(q))) score += 8;
      score += 4 - e.level;
      hits.push([score, e]);
    });
    hits.sort((a, b) => b[0] - a[0]);
    const top = hits.slice(0, 60);
    sStatus.textContent = hits.length ? (hits.length === 1 ? '1 result' : hits.length + ' results') + ' for “' + sInput.value.trim() + '”' + (hits.length > 60 ? '. Showing the first 60' : '') : 'No results for “' + sInput.value.trim() + '”. Try another word.';
    sList.innerHTML = top.map(([, e]) => '<li><a href="#' + e.id + '">' + mark(e.title, words) + '</a>' + (e.title !== e.view ? '<span class="search-where">' + esc(e.view) + '</span>' : '') + '<p>' + mark(snippet(e, words), words) + '</p></li>').join('');
  };
  let sTimer;
  sInput.addEventListener('input', () => {
    clearTimeout(sTimer);
    sTimer = setTimeout(() => {
      if (location.hash !== '#search') { history.pushState(null, '', '#search'); route(); }
      runSearch();
    }, 150);
  });
  sForm.addEventListener('submit', (ev) => { ev.preventDefault(); if (location.hash !== '#search') { history.pushState(null, '', '#search'); route(); } runSearch(); });
'''
t = t.replace(old, router)
t = t.replace("\n  update();\n}", "\n  const finder = document.getElementById('finder-input');\n  if (finder) {\n    const rows = Array.from(document.querySelectorAll('.finder tbody tr'));\n    const note = document.getElementById('finder-results');\n    finder.addEventListener('input', () => {\n      const q = finder.value.trim().toLowerCase();\n      let shown = 0;\n      rows.forEach((r) => { const hit = !q || r.dataset.search.includes(q); r.hidden = !hit; if (hit) shown++; });\n      note.textContent = q ? (shown ? shown + (shown === 1 ? ' pattern matches' : ' patterns match') : 'No patterns match. Try another word') : '';\n    });\n  }\n}")
from linkify import linkify
m0, m1 = t.index('<main id="main">'), t.index("</main>")
linked, added = linkify(t[m0:m1])
t = t[:m0] + linked + t[m1:]
open("linkify.log", "w").write("\n".join(" | ".join(a) for a in added))
open(OUT, "w").write(t)
print(f"{len(cats)} categories, {len(refs)} references, {len(views)} views")
