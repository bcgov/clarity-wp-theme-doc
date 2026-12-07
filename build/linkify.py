"""Link unlinked mentions of patterns and categories in guide text."""
import re

NAMES = [
    ("Cards: icons and sublinks", "sublink-cards"), ("Cards: images and sublinks", "sublink-cards"),
    ("Links: task list with introduction", "links-tasks"), ("Introduction: image and text", "intro-image"),
    ("Introduction: split text", "intro-split"), ("Checklist: before you start", "before-start"),
    ("Accordion: single panel", "accordions"), ("Checklist: with icon", "icon-checklist"),
    ("Heading and paragraph", "heading-and-paragraph"), ("Cards with sublinks", "sublink-cards"),
    ("Tabs: resource cards", "resource-tabs"), ("Links: compact list", "links-compact"),
    ("Outlined text card", "outlined-text-card"), ("Panels: icon links", "panels"),
    ("Cards: image links", "link-cards"), ("Cards: text links", "link-cards"), ("Cards: icon links", "icon-link-cards"),
    ("Steps: horizontal", "steps"), ("Steps: connected", "steps"), ("Steps: simple", "steps"), ("Steps: cards", "steps"),
    ("Links: icon rows", "links-rows"), ("Accordion: group", "accordions"), ("Contact and support", "contact"),
    ("Comparison cards", "comparison-cards"), ("Featured update", "featured-update"), ("Icon summaries", "icon-summaries"),
    ("Lists: columns", "list-columns"), ("Audience tabs", "audience-tabs"), ("Event agenda", "event-agenda"),
    ("Icon and text", "icon-and-text"), ("Text columns", "text-columns"), ("Data table", "data-table"),
    ("Link cards", "link-cards"), ("Links patterns", "links"), ("Steps patterns", "steps"), ("Steps pattern", "steps"),
    ("Cards and panels", "cards-and-panels"), ("accordions", "accordions"), ("Accordions", "accordions"),
    ("callout", "callout"), ("Callout", "callout"), ("notice", "notice"), ("Notice", "notice"),
]
NAMES.sort(key=lambda n: -len(n[0]))
# "site notice" is a site part, and "people would notice" is a verb. Neither is the Notice pattern.
EXTRA = {"notice": r"(?<!site )(?<!Site )(?<!would )", "Notice": r"(?<!Site )"}
PAT = re.compile("|".join(r"(?<![\w:-])" + EXTRA.get(n, "") + re.escape(n) + r"(?![\w:-])" for n, _ in NAMES))
TARGET = dict(NAMES)

SKIP_TAGS = {"a", "summary", "h1", "h2", "h3", "h4", "h5", "th", "script", "style", "button", "label", "nav", "figure", "caption"}
SKIP_CLASSES = ("ui", "finder", "icon-grid", "cat-list", "sample", "legend", "jumps", "src", "draft")
LINK_IN = {"li", "td", "p", "figcaption"}

def linkify(main):
    out, stack, added = [], [], []
    entry = view = ""
    for tok in re.split(r"(<[^>]+>)", main):
        if tok.startswith("<"):
            m = re.match(r"<(/?)([a-zA-Z0-9]+)([^>]*)>", tok)
            if m and not tok.startswith("<!"):
                close, tag, attrs = m.group(1), m.group(2).lower(), m.group(3)
                if tag in ("br", "img", "input", "hr", "meta", "link", "path", "circle", "rect", "ellipse") or tok.endswith("/>"):
                    pass
                elif close:
                    while stack and stack[-1][0] != tag:
                        stack.pop()
                    if stack:
                        stack.pop()
                else:
                    cls = re.search(r'class="([^"]*)"', attrs)
                    stack.append((tag, cls.group(1) if cls else ""))
                    idm = re.search(r'id="([^"]+)"', attrs)
                    if tag == "section" and idm:
                        view, entry = idm.group(1).replace("view-", ""), ""
                    if tag == "h3" and cls and "pattern" in cls.group(1) and idm:
                        entry = idm.group(1)
            out.append(tok)
            continue
        if view in ("home", "") or not tok.strip():
            out.append(tok); continue
        if any(t in SKIP_TAGS or any(c in cl.split() for c in SKIP_CLASSES) for t, cl in stack):
            out.append(tok); continue
        if not any(t in LINK_IN for t, _ in stack):
            out.append(tok); continue
        seen = set()
        def sub(m):
            tgt = TARGET[m.group(0)]
            if tgt in (entry, view) or tgt in seen:
                return m.group(0)
            seen.add(tgt)
            added.append((view, entry, m.group(0), tgt))
            return f'<a href="#{tgt}">{m.group(0)}</a>'
        out.append(PAT.sub(sub, tok))
    return "".join(out), added
