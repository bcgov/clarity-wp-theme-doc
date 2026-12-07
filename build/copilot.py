"""Write the whole guide as one plain Markdown file, for AI assistants like Copilot.

Usage: python3 copilot.py site OUT.md
"""
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString, Tag, Comment

SITE, OUT = Path(sys.argv[1]), Path(sys.argv[2])
LIVE = "https://bcgov.github.io/clarity-wp-theme-doc/"
soup = BeautifulSoup((SITE / "index.html").read_text(), "html.parser")
views = {v["id"][5:]: v for v in soup.select("section.view")}

ORDER = (
    ["home", "about"]
    + [vid for vid, v in views.items() if v.select_one("h3.pattern")]
    + ["write-text", "select-move", "links-anchors", "images-documents", "find-pages", "save-publish"]
    + ["editor-basics", "page-parts", "keep-patterns-working", "heading-levels", "icons", "troubleshooting", "developers", "sources"]
)

PAGE_OF = {}
for vid, v in views.items():
    page = "index" if vid == "home" else vid
    PAGE_OF[vid] = page
    for el in v.find_all(id=True):
        PAGE_OF.setdefault(el["id"], page)


def url(href):
    if not href.startswith("#") or len(href) < 2:
        return href
    anchor = href[1:]
    page = PAGE_OF.get(anchor)
    if not page:
        return None
    whole = anchor in views or anchor == "home"
    return LIVE + ("" if page == "index" else page + ".html") + ("" if whole else "#" + anchor)


def inline(node):
    out = []
    for ch in node.children:
        if isinstance(ch, Comment):
            continue
        if isinstance(ch, NavigableString):
            out.append(re.sub(r"\s+", " ", str(ch)))
            continue
        cls = ch.get("class", [])
        if ch.name in ("svg", "button", "script", "style", "iframe"):
            continue
        if ch.name == "span" and "src" in cls:
            out.append(f" [{ch.get_text(strip=True)}]")
        elif ch.name == "a":
            text = inline(ch).strip()
            target = url(ch.get("href", ""))
            out.append(f"[{text}]({target})" if target else text)
        elif (ch.name == "span" and "ui" in cls) or ch.name in ("strong", "b"):
            inner = inline(ch).strip()
            out.append(f"**{inner}**" if inner else "")
        elif ch.name == "code":
            out.append(f"`{ch.get_text()}`")
        elif ch.name == "br":
            out.append(" ")
        else:
            out.append(inline(ch))
    return "".join(out)


def line(node):
    return re.sub(r"\s+", " ", inline(node)).replace(" ]", "]").strip()


def md_list(el, ordered=None):
    ordered = el.name == "ol" if ordered is None else ordered
    return "\n".join((f"{i}. " if ordered else "- ") + line(li) for i, li in enumerate(el.find_all("li", recursive=False), 1))


def md_table(table):
    rows = []
    for tr in table.find_all("tr"):
        cells = [line(c).replace("|", "/") for c in tr.find_all(["th", "td"])]
        rows.append("| " + " | ".join(cells) + " |")
        if len(rows) == 1:
            rows.append("|" + "---|" * len(cells))
    return "\n".join(rows)


def sample(fig):
    label = fig.select_one(".sample-label")
    cap = fig.find("figcaption")
    text = f"*Sample in the online guide: {label.get_text(strip=True) if label else 'pattern'}.*"
    if cap:
        text += f" {line(cap)}"
    return text


def block(el, level_shift):
    cls = el.get("class", [])
    name = el.name
    if name in ("nav", "footer") or "jumps" in cls and "common-list" not in cls or cls and cls[0] in ("jumps-label", "icon-filter", "search-status", "search-results", "icon-count"):
        return ""
    if name in ("h3", "h4", "h5"):
        n = int(name[1]) + level_shift
        return "#" * n + " " + line(el)
    if name == "h2":
        return "## " + line(el)
    if name == "p":
        return line(el)
    if name in ("ul", "ol") and "cat-list" in cls:
        rows = []
        for li in el.find_all("li", recursive=False):
            main_a = li.find("a", recursive=False)
            lead = li.select_one(".cat-lead")
            rows.append(f"- [{main_a.get_text()}]({url(main_a['href'])}): {line(lead) if lead else ''}")
        return "\n".join(rows)
    if name in ("ul", "ol"):
        return md_list(el)
    if name == "details":
        summary = el.find("summary").get_text(" ", strip=True)
        body = el.select_one(".body") or el
        parts = [f"**How to: {summary}**" if body.find("ol") else f"**Problem: {summary}**"]
        for b in body.children:
            if isinstance(b, Tag) and b.name != "summary":
                parts.append(md_list(b) if b.name in ("ul", "ol") else line(b))
        return "\n\n".join(p for p in parts if p)
    if name == "div" and "usage" in cls:
        out = []
        for box in el.select(".yes, .no"):
            h = box.find("h5")
            lst = box.find(["ul", "ol"])
            out.append(f"**{h.get_text(' ', strip=True)}:**\n\n" + (md_list(lst) if lst else ""))
        return "\n\n".join(out)
    if name == "div" and "table-wrap" in cls:
        return md_table(el.find("table"))
    if name == "table":
        return md_table(el)
    if name == "figure":
        return sample(el)
    if name == "div" and ("variants" in cls or "pair" in cls):
        return "\n\n".join(sample(f) for f in el.select("figure"))
    if name == "div" and "icon-group" in cls:
        h = el.find(["h2", "h3"])
        rows = ["| Icon | Search words |", "|---|---|"]
        for tile in el.select(".icon-tile"):
            name_el, words_el = tile.select_one(".icon-name"), tile.select_one(".icon-words")
            rows.append(f"| {name_el.get_text(strip=True) if name_el else ''} | {words_el.get_text(' ', strip=True) if words_el else ''} |")
        return f"### {h.get_text(' ', strip=True) if h else 'Icons'}\n\n" + "\n".join(rows)
    if name == "div" and "draft" in cls:
        return ""
    text = line(el)
    return text


out = [
    "# Clarity pattern guide",
    "",
    f"The full text of the Clarity pattern guide, in one file. The online guide, with samples, is at {LIVE}",
    "",
    "Clarity is the WordPress theme for B.C. government websites (BC Public Service Web Theme). The guide is for content editors. "
    "It explains each content pattern, everyday editing tasks in WordPress, and how the theme's pages work. "
    "Samples in the online guide are shown here as notes. Labels in square brackets show where a rule comes from: "
    "[Theme] is how the theme works, [Web Style Guide] is the B.C. Web Style Guide, [Design System] is the B.C. Design System, "
    "and [Recommendation] is advice from the guide's authors.",
    "",
    "Written for theme version 2.15.24.",
]
for vid in ORDER:
    v = views.get(vid)
    if v is None:
        continue
    if vid == "home":
        out += ["", "# Contents", ""]
        for other in ORDER[1:]:
            if other in views:
                out.append(f"- {views[other].get('data-title')}")
        start = v.find(id="where-to-start")
        if start:
            out += ["", "# Where to start", "", md_table(start.find_next("table"))]
        continue
    title = v.find("h2", class_="section").get_text(" ", strip=True)
    out += ["", "---", "", f"# {title}", "", f"Online: {LIVE}{vid}.html"]
    shift = -1  # h3 sections become ##, h4 become ###
    for el in v.children:
        if not isinstance(el, Tag) or (el.name == "h2" and "section" in el.get("class", [])):
            continue
        text = block(el, shift)
        if text:
            out += ["", text]

md = "\n".join(out) + "\n"
md = re.sub(r"\n{3,}", "\n\n", md)
md = md.replace("- To find anything, use Search the guide at the top of the menu\n", "").replace("- Use the Desktop and Mobile buttons on a sample to see it at each size\n", "")
md = re.sub(r" This (?:difference |message )?is in the \[question tracker\]\([^)]*\)\.", "", md)
OUT.write_text(md)
print(f"{OUT}: {len(md.split())} words, {len(md) // 1024} KB")
