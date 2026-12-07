"""Convert the built guide (site/index.html) into a VitePress project.

Usage: python3 vitepress.py site OUT_DIR
Writes OUT_DIR/docs (the VitePress source) and OUT_DIR/README.md.
"""
import json
import re
import shutil
import sys
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString, Tag, Comment

SITE = Path(sys.argv[1])
OUT = Path(sys.argv[2])
GUIDE = OUT / "docs"
BASE = "/clarity-wp-theme-doc/"
REPO = "https://github.com/bcgov/clarity-wp-theme-doc"

soup = BeautifulSoup((SITE / "index.html").read_text(), "html.parser")
views = soup.select("section.view")

# ---------------------------------------------------------------- page map
PAGE_OF = {}      # element id -> page slug
TITLE = {}
for v in views:
    vid = v["id"][5:]
    if vid == "search":
        continue
    slug = "index" if vid == "home" else vid
    TITLE[slug] = v.get("data-title")
    PAGE_OF[vid] = slug
    for el in v.find_all(id=True):
        PAGE_OF.setdefault(el["id"], slug)
PAGE_OF["home"] = "index"
VIEW_IDS = {v["id"][5:] for v in views}


def target(href, current, md=True):
    """Rewrite an in-guide #anchor for VitePress."""
    if not href.startswith("#") or len(href) < 2:
        return href
    anchor = href[1:]
    page = PAGE_OF.get(anchor)
    if page is None:
        return href
    whole_page = anchor in VIEW_IDS or anchor == "home"
    if page == current:
        return "#" + anchor if not whole_page else ("./" + page + (".md" if md else ".html"))
    ext = ".md" if md else ".html"
    return f"./{page}{ext}" + ("" if whole_page else "#" + anchor)


# ---------------------------------------------------------------- inline markdown
def esc(text):
    text = text.replace("\\", "\\\\")
    for ch in "*[]`<>":
        text = text.replace(ch, "\\" + ch)
    return text.replace("{{", "{​{")


def inline(node, current):
    out = []
    for ch in node.children:
        if isinstance(ch, Comment):
            continue
        if isinstance(ch, NavigableString):
            out.append(esc(re.sub(r"\s+", " ", str(ch))))
            continue
        cls = ch.get("class", [])
        if ch.name == "a":
            href = target(ch.get("href", ""), current)
            out.append(f"[{inline(ch, current).strip()}]({href})")
        elif ch.name == "span" and "src" in cls:
            out.append(str(ch))
        elif (ch.name == "span" and "ui" in cls) or ch.name in ("strong", "b"):
            inner = inline(ch, current)
            lead, core, trail = re.match(r"^(\s*)(.*?)(\s*)$", inner, re.S).groups()
            out.append(f"{lead}**{core}**{trail}" if core else inner)
        elif ch.name in ("em", "i"):
            inner = inline(ch, current).strip()
            out.append(f"*{inner}*" if inner else "")
        elif ch.name == "code":
            t = ch.get_text()
            out.append(f"`{t}`" if "`" not in t else f"`` {t} ``")
        elif ch.name == "br":
            out.append("<br>")
        else:
            out.append(inline(ch, current))
    return "".join(out)


def line(node, current):
    return re.sub(r"[ \t]+", " ", inline(node, current)).strip()


# ---------------------------------------------------------------- raw HTML blocks
def raw(el, current):
    el = BeautifulSoup(str(el), "html.parser")
    for a in el.find_all("a", href=True):
        a["href"] = target(a["href"], current, md=False)
    for c in el.find_all(string=lambda s: isinstance(s, Comment)):
        c.extract()
    html = str(el)
    html = html.replace("viewbox=", "viewBox=")
    html = re.sub(r"\s*\n\s*", " ", html).strip()
    html = html.replace("{{", "{&#8203;{")
    return html


def md_list(el, current):
    ordered = el.name == "ol"
    rows = []
    for i, li in enumerate(el.find_all("li", recursive=False), 1):
        rows.append((f"{i}. " if ordered else "- ") + line(li, current))
    return "\n".join(rows)


# ---------------------------------------------------------------- blocks
def convert(view, slug):
    parts = []
    first_h = view.find(["h1", "h2"])
    title = first_h.get_text(" ", strip=True)
    parts.append(f"# {esc(title)}")

    def emit(x):
        parts.append(x)

    for el in view.children:
        if not isinstance(el, Tag) or el is first_h:
            continue
        cls = el.get("class", [])
        name = el.name
        if name == "nav" or "jumps" in cls and "common-list" not in cls or "jumps-label" in cls:
            continue
        if name in ("h2", "h3") and ("home-h" in cls or "pattern" in cls or "ref" in cls):
            anchor = f" {{#{el['id']}}}" if el.get("id") else ""
            emit(f"## {line(el, slug)}{anchor}")
        elif name == "h4":
            anchor = f" {{#{el['id']}}}" if el.get("id") else ""
            emit(f"### {line(el, slug)}{anchor}")
        elif name == "h5":
            emit(f"#### {line(el, slug)}")
        elif name == "p":
            text = line(el, slug)
            if text:
                emit(text)
        elif name in ("ul", "ol") and "cat-list" in cls:
            items = []
            for li in el.find_all("li", recursive=False):
                main_a = li.find("a", recursive=False)
                lead = li.select_one(".cat-lead")
                pats = li.select_one(".cat-patterns")
                item = f"- [{esc(main_a.get_text())}]({target(main_a['href'], slug)})"
                if lead:
                    item += "\n\n  " + line(lead, slug)
                if pats:
                    item += "\n\n  " + line(pats, slug)
                items.append(item)
            emit('<div class="cat-list">\n\n' + "\n\n".join(items) + "\n\n</div>")
        elif name in ("ul", "ol"):
            emit(md_list(el, slug))
        elif name == "details" and "task" in cls:
            summary = el.find("summary").get_text(" ", strip=True)
            body = el.select_one(".body") or el
            inner = []
            for b in body.children:
                if not isinstance(b, Tag):
                    continue
                if b.name in ("ul", "ol"):
                    inner.append(md_list(b, slug))
                elif b.name == "p":
                    inner.append(line(b, slug))
                elif b.name != "summary":
                    inner.append(raw(b, slug))
            emit(f"::: details {summary}\n" + "\n\n".join(inner) + "\n:::")
        elif name == "div" and "usage" in cls:
            for box, kind in ((el.select_one(".yes"), "tip"), (el.select_one(".no"), "warning")):
                if not box:
                    continue
                heading = box.find("h5").get_text(" ", strip=True)
                lst = box.find(["ul", "ol"])
                emit(f"::: {kind} {heading}\n" + (md_list(lst, slug) if lst else "") + "\n:::")
        elif name == "div" and "icon-group" in cls:
            h = el.find("h3")
            if h:
                h.name = "h2"
                h["id"] = h.get("id") or "group-" + re.sub(r"[^a-z0-9]+", "-", h.get_text().lower()).strip("-")
            emit(raw(el, slug))
        elif name == "ol" and "search-results" in cls:
            continue
        else:
            emit(raw(el, slug))
    return "\n\n".join(parts) + "\n"


# ---------------------------------------------------------------- write pages
# Clear the generated parts of docs/, but keep the lock file and installed packages.
KEEP = {"package-lock.json", "node_modules"}
if GUIDE.exists():
    for item in GUIDE.iterdir():
        if item.name in KEEP:
            continue
        shutil.rmtree(item) if item.is_dir() else item.unlink()
(GUIDE / ".vitepress" / "theme").mkdir(parents=True, exist_ok=True)
pages = []
for v in views:
    vid = v["id"][5:]
    if vid == "search":
        continue
    slug = "index" if vid == "home" else vid
    body = convert(v, slug)
    body = re.sub(r"use (\*\*)?Search the guide(\*\*)? at the top of the menu", r"use \1Search the guide\2 at the top of the page", body)
    body = re.sub(r" This (?:difference |message )?is in the \[question tracker\]\([^)]*\)\.", "", body)
    (GUIDE / f"{slug}.md").write_text(body)
    pages.append(slug)

# ---------------------------------------------------------------- public files
for sub in ("samples", "theme", "assets"):
    shutil.copytree(SITE / sub, GUIDE / "public" / sub)

# ---------------------------------------------------------------- sidebar
groups = {"Patterns": [], "Editing content": [], "Reference": [], "Help": [], "For developers": []}
EDIT_IDS = ["write-text", "select-move", "links-anchors", "images-documents", "find-pages", "save-publish"]
for v in views:
    vid = v["id"][5:]
    if vid in ("home", "search", "sources", "about"):
        continue
    if v.select_one("h3.pattern"):
        groups["Patterns"].append(vid)
    elif vid == "developers":
        groups["For developers"].append(vid)
    elif vid in EDIT_IDS:
        groups["Editing content"].append(vid)
    elif vid == "troubleshooting":
        groups["Help"].append(vid)
    else:
        groups["Reference"].append(vid)
sidebar = [{"text": "Guide home", "link": "/"}, {"text": "About Clarity and this guide", "link": "/about"}]
for g, ids in groups.items():
    sidebar.append({"text": g, "items": [{"text": TITLE[i], "link": f"/{i}"} for i in ids]})
for group in sidebar:
    if group.get("text") == "Reference":
        group["items"].append({"text": "Sources", "link": "/sources"})

config = f"""import {{ defineConfig }} from 'vitepress'

// Pages live at https://bcgov.github.io/clarity-wp-theme-doc/
export default defineConfig({{
  lang: 'en-CA',
  title: 'Clarity pattern guide',
  description: 'For content editors using the Clarity: BC Public Service Web Theme',
  base: '{BASE}',
  srcExclude: ['README.md'],
  appearance: false,
  cleanUrls: false,
  ignoreDeadLinks: true,
  themeConfig: {{
    siteTitle: 'Clarity pattern guide',
    sidebar: {json.dumps(sidebar, indent=2).replace(chr(10), chr(10) + '    ')},
    outline: {{ level: 2, label: 'On this page' }},
    search: {{
      provider: 'local',
      options: {{
        translations: {{
          button: {{ buttonText: 'Search the guide', buttonAriaLabel: 'Search the guide' }}
        }}
      }}
    }},
    docFooter: {{ prev: 'Previous', next: 'Next' }},
    editLink: {{
      pattern: '{REPO}/edit/main/docs/:path',
      text: 'Edit this page on GitHub'
    }},
    socialLinks: [{{ icon: 'github', link: '{REPO}' }}],
    returnToTopLabel: 'Back to top',
    sidebarMenuLabel: 'Guide menu',
    darkModeSwitchLabel: 'Appearance'
  }}
}})
"""
(GUIDE / ".vitepress" / "config.mts").write_text(config)

# ---------------------------------------------------------------- theme
draft = soup.select_one(".draft p")
legend = soup.select_one(".legend")
client = r"""// Sizes the sample frames, runs the Desktop and Mobile buttons, and filters the icon and pattern lists.
let listening = false

function measure(frame) {
  try { frame.contentWindow.postMessage('clarityMeasure', '*') } catch (err) {}
}

function fitPage(frame) {
  const fig = frame.closest('.sample-page')
  if (!fig) return
  const box = frame.parentElement
  const height = Number(frame.dataset.h || 0)
  if (fig.classList.contains('is-mobile')) { frame.style.transform = ''; box.style.height = ''; return }
  if (!box.clientWidth) return
  const scale = Math.min(1, box.clientWidth / 1200)
  frame.style.transform = 'scale(' + scale + ')'
  box.style.height = Math.ceil(height * scale) + 'px'
}

function filter(inputId, itemSelector, groupSelector, noteId, noun) {
  const input = document.getElementById(inputId)
  if (!input || input.dataset.bound) return
  input.dataset.bound = '1'
  const items = Array.from(document.querySelectorAll(itemSelector))
  const groups = groupSelector ? Array.from(document.querySelectorAll(groupSelector)) : []
  const note = document.getElementById(noteId)
  input.addEventListener('input', () => {
    const q = input.value.trim().toLowerCase()
    let shown = 0
    items.forEach((item) => {
      const hit = !q || (item.dataset.search || '').includes(q)
      item.hidden = !hit
      if (hit) shown++
    })
    groups.forEach((g) => { g.hidden = !g.querySelector(itemSelector + ':not([hidden])') })
    if (note) note.textContent = q ? (shown ? shown + ' ' + noun + (shown === 1 ? ' matches' : 's match') : 'No ' + noun + 's match. Try another word') : ''
  })
}

export function initGuide() {
  if (typeof window === 'undefined') return
  if (!listening) {
    listening = true
    window.addEventListener('message', (e) => {
      if (!e.data || typeof e.data.clarityHeight !== 'number') return
      document.querySelectorAll('.sample iframe').forEach((f) => {
        if (f.contentWindow !== e.source) return
        f.style.height = Math.ceil(e.data.clarityHeight) + 'px'
        f.dataset.h = e.data.clarityHeight
        fitPage(f)
      })
    })
    window.addEventListener('resize', () => document.querySelectorAll('.sample-page iframe').forEach(fitPage))
  }
  document.querySelectorAll('.sample iframe').forEach((f) => {
    if (!f.dataset.bound) { f.dataset.bound = '1'; f.addEventListener('load', () => measure(f)) }
    measure(f)
  })
  document.querySelectorAll('.sample').forEach((fig) => {
    if (fig.dataset.bound) return
    fig.dataset.bound = '1'
    const buttons = fig.querySelectorAll('.view-btn')
    buttons.forEach((b) => b.addEventListener('click', () => {
      buttons.forEach((x) => x.setAttribute('aria-pressed', x === b ? 'true' : 'false'))
      fig.classList.toggle('is-mobile', !!b.dataset.width)
      const f = fig.querySelector('iframe')
      fitPage(f)
      measure(f)
    }))
  })
  filter('icon-filter-input', '.icon-tile', '.icon-group', 'icon-results', 'icon')
  filter('finder-input', '.finder tbody tr', null, 'finder-results', 'pattern')
}
"""
client = client.replace("export function initGuide", "function initGuide")
draft_html = re.sub(r"\s*\n\s*", " ", draft.decode_contents()).replace("`", "\\`")
legend_html = re.sub(r"\s*\n\s*", " ", legend.decode_contents()).replace("`", "\\`")
(GUIDE / ".vitepress" / "theme" / "index.js").write_text("""// The guide's theme: the default VitePress theme, plus the draft notice,
// the Show sources button, sample frame sizing and the icon and pattern filters.
import DefaultTheme from 'vitepress/theme'
import { h, ref, onMounted, watch, nextTick, defineComponent } from 'vue'
import { useRoute } from 'vitepress'
import './custom.css'

""" + client + """
const DRAFT = `""" + draft_html + """`
const LEGEND = `""" + legend_html + """`

const DraftNotice = defineComponent({
  setup() {
    const on = ref(false)
    const apply = (value) => document.documentElement.classList.toggle('show-sources', value)
    onMounted(() => {
      try { on.value = localStorage.getItem('clarity-guide-sources') === 'on' } catch (err) {}
      apply(on.value)
    })
    const toggle = () => {
      on.value = !on.value
      apply(on.value)
      try { localStorage.setItem('clarity-guide-sources', on.value ? 'on' : 'off') } catch (err) {}
    }
    return () => h('div', { class: 'guide-notice' }, [
      h('div', { class: 'draft' }, [
        h('p', { innerHTML: DRAFT }),
        h('button', { type: 'button', class: 'toggle', 'aria-pressed': on.value ? 'true' : 'false', onClick: toggle }, on.value ? 'Hide sources' : 'Show sources')
      ]),
      h('ul', { class: 'legend', 'aria-label': 'Source tags', innerHTML: LEGEND })
    ])
  }
})

const Layout = defineComponent({
  setup() {
    const route = useRoute()
    const refresh = () => nextTick(() => { initGuide(); setTimeout(initGuide, 150) })
    onMounted(refresh)
    watch(() => route.path, refresh)
    return () => h(DefaultTheme.Layout)
  }
})

export default {
  extends: DefaultTheme,
  Layout
}
""")

# CSS: keep the guide's component styles, drop its page layout, and map VitePress to B.C. colours and fonts.
html = (SITE / "index.html").read_text()
css = html[html.find("<style>") + 7:html.find("</style>")]
css = re.sub(r"@media \(max-width: 860px\) \{.*?\n\}\n", "", css, flags=re.S)
css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
css = re.sub(r"@media[^{]*\{[^{}]*\{[^}]*\}\s*\}", "", css)
DROP = re.compile(r"^(\*|html|body|a|a:hover|:focus-visible|main|h1|h1, h2, h3, h4|h2\.section.*|h3\.pattern|h3\.ref|h4|p, li|\.lead|"
                  r"\.skip.*|\.site-header.*|\.layout|\.toc.*|\.view\[hidden\]|\.search.*|\.pager.*|\.jumps.*|\.home-h|\.cat-.*|footer.*|"
                  r"details\.task.*|\.usage.*|\.rules.*|\.checklist-ref.*)$")
kept = []
for block in re.findall(r"(/\*.*?\*/|@font-face\s*\{[^}]*\}|:root\s*\{[^}]*\}|@media[^{]*\{[^{}]*\{[^}]*\}\s*\}|[^{}]+\{[^}]*\})", css, flags=re.S):
    block = block.strip()
    if block.startswith("/*"):
        continue
    sel = block.split("{")[0].strip()
    if sel.startswith("@media") or DROP.match(sel):
        continue
    if not sel.startswith(("@", ":root")):
        # Beat the default theme's .vp-doc element styles
        scoped = []
        for one in sel.split(","):
            one = one.strip()
            scoped.append(one.replace(".show-sources ", ".show-sources .VPDoc ", 1) if one.startswith(".show-sources") else ".VPDoc " + one)
        block = ", ".join(scoped) + " {" + block.split("{", 1)[1]
    kept.append(block)
custom = "\n".join(kept).replace("url('assets/fonts/", "url('/assets/fonts/")
custom = """/* B.C. colours and fonts for the VitePress default theme */
:root {
  --vp-font-family-base: 'BC Sans', Arial, sans-serif;
  --vp-c-brand-1: #013366;
  --vp-c-brand-2: #255a90;
  --vp-c-brand-3: #013366;
  --vp-c-brand-soft: #f1f8fe;
  --vp-c-text-1: #2d2d2d;
  --vp-c-tip-1: #2e5f30;
  --vp-c-tip-soft: #f6fff8;
  --vp-c-warning-1: #a2312d;
  --vp-c-warning-soft: #fdf6f6;
  --vp-c-divider: #d8d8d8;
}
.vp-doc a { color: #255a90; text-decoration: underline; }
.vp-doc h2 { border-top: 0; padding-top: 0; margin-top: 3rem; }
.vp-doc h2::before { content: ''; display: block; width: 2rem; height: 4px; background: #fcba19; margin-bottom: .75rem; }
.vp-doc .custom-block.details { background: #fff; border: 1px solid #d8d8d8; }
.vp-doc table.change, .vp-doc table.choose { display: table; width: 100%; }
.vp-doc .icon-group h2::before { display: none; }

/* No alternating table row backgrounds */
.vp-doc tr:nth-child(2n) { background-color: var(--vp-c-bg); }

/* Home page cards: each list item in a cat-list box is a card.
   A card's title, description and links can be separate paragraphs, or lines in one paragraph. */
.vp-doc .cat-list ul { list-style: none; padding: 0; margin: 1rem 0 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 17rem), 1fr)); gap: .75rem; }
.vp-doc .cat-list li { border: 1px solid #d8d8d8; border-radius: 6px; padding: .8rem 1rem; margin: 0; line-height: 1.5; }
.vp-doc .cat-list li p { margin: 0 0 .35rem; line-height: 1.5; }
.vp-doc .cat-list li > p:only-child, .vp-doc .cat-list li:not(:has(> p)) { white-space: pre-line; margin: 0; font-size: .9688rem; }
.vp-doc .cat-list li > p:first-child:not(:only-child) a,
.vp-doc .cat-list li > p:only-child > a:first-child,
.vp-doc .cat-list li:not(:has(> p)) > a:first-child { font-weight: 700; font-size: 1.125rem; text-decoration: none; color: #013366; }
.vp-doc .cat-list li a:first-child:hover { text-decoration: underline; }
.vp-doc .cat-list li > p:nth-child(2) { font-size: .9688rem; }
.vp-doc .cat-list li > p:nth-child(3) { font-size: .875rem; color: #595959; margin-bottom: 0; }

/* Guide components, from the original guide */
""" + custom
(GUIDE / ".vitepress" / "theme" / "custom.css").write_text(custom)

# ---------------------------------------------------------------- package, ignore, readme
(GUIDE / "package.json").write_text(json.dumps({
    "name": "clarity-pattern-guide",
    "private": True,
    "type": "module",
    "scripts": {"docs:dev": "vitepress dev", "docs:build": "vitepress build", "docs:preview": "vitepress preview"},
    "devDependencies": {"vitepress": "1.6.3"},
    # @babel/types 7.29.17 asks for helper packages that were never published (December 2026).
    # Remove this once a later @babel/types installs cleanly, or once there is a lock file.
    "overrides": {"@babel/types": "7.29.15"},
}, indent=2) + "\n")
if not (OUT / "README.md").exists():
  (OUT / "README.md").write_text("""# Clarity pattern guide

A guide for content editors using the Clarity: BC Public Service Web Theme ([bcgov/clarity-wp-theme](https://github.com/bcgov/clarity-wp-theme)).

The guide is published at https://bcgov.github.io/clarity-wp-theme-doc/

- Each page is a Markdown file in `docs/`, like `docs/cards-and-panels.md`
- Samples are HTML files in `docs/public/samples/`. They come from the guide build scripts, so do not edit them by hand
- The menu and site settings are in `docs/.vitepress/config.mts`
- Every change to `docs/` on the `main` branch rebuilds the site. See `.github/workflows/deploy.yml`

## Change some text

1. Open the page's Markdown file in `docs/`
2. Select the pencil icon
3. Make the change, then select Commit changes

## After a theme release

Rerun the guide build scripts to make new samples, then replace the files in `docs/public/samples/`.

## For developers

- To preview on your own computer: go to `docs/`, run `npm install`, then `npm run docs:dev`
- The workflow uses `npm install` because there is no lock file yet. Commit a `docs/package-lock.json`, then change the workflow to `npm ci`
- The Markdown pages were first made from the earlier guide with `vitepress.py`. Do not run it again: it replaces the pages and any edits made since
""")

print(f"{len(pages)} pages written to {GUIDE}")
