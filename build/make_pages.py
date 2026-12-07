"""Build the full-page samples for Page parts from the theme's render markup.

The markup copies what the theme's render functions output (inc/page-framework.php,
inc/page-templates.php, inc/reading-navigation.php, inc/page-layouts.php).
data-part numbers are added by the guide.
Usage: python3 make_pages.py <theme_dir>
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
(HERE / "page_samples").mkdir(exist_ok=True)
if len(sys.argv) < 2:
    sys.exit("Usage: python3 make_pages.py PATH_TO_THEME")
THEME = sys.argv[1]
R = json.loads(subprocess.run(["php", str(HERE / "render_patterns.php"), THEME], capture_output=True, text=True, check=True).stdout)
UI, ICON = R["ui"], R["icons"]
CHEV = UI["chevron-down"]


def crumbs(items, current):
    lis = "".join(f'<li><a href="#">{i}</a></li>' for i in items)
    return (f'<nav class="wp-block-bcgov-clarity-breadcrumbs bc-breadcrumbs" aria-label="Breadcrumbs" data-part="1">'
            f'<ol>{lis}<li><span aria-current="page">{current}</span></li></ol></nav>')


def title(layout, h1, intro, info="", trigger="", panel=""):
    row = f'<div class="bc-title-information-row">{info}{trigger}</div>' if info or trigger else ""
    return (f'<div class="wp-block-bcgov-clarity-page-title bc-page-title bc-layout-title bc-layout-title-{layout}"><div class="bc-layout-title-header">'
            f'<h1 class="wp-block-post-title" data-part="2">{h1}</h1>'
            f'<div class="bc-page-introduction" data-part="3"><p>{intro}</p></div>{row}</div>{panel}</div>')


def related(cards):
    lis = ""
    for t, e, tag in cards:
        spans = "".join(f'<span class="bc-related-page-audience" data-taxonomy="{tax}">{label}</span>' for tax, label in tag)
        tags = f'<div class="bc-related-page-audiences" aria-label="Audience and applicability">{spans}</div>' if tag else ""
        lis += (f'<li class="bc-related-page-card"><h3><a href="#">{t}</a></h3>'
                f'<div class="bc-related-page-excerpt"><p>{e}</p></div>{tags}</li>')
    return (f'<section class="bc-related-pages" aria-labelledby="rp1"><div class="bc-page-shell">'
            f'<h2 id="rp1" data-part="9">Related pages</h2><ul class="bc-related-page-grid">{lis}</ul></div></section>')


def footer(feedback_part, rel=""):
    feedback = (f'<div class="bc-footer-feedback"><div class="bc-page-shell"><div class="guide-standin" data-part="{feedback_part}">'
                'Page feedback form from the B.C. page feedback plugin. The guide shows a stand-in.</div></div></div>')
    group = ('<div class="wp-block-group alignfull bcgov-clarity-footer" style="padding:2rem clamp(1rem,4vw,2.5rem);'
             'background:var(--wp--preset--color--primary);color:#fff"><p style="margin:0;font-weight:700">Site name</p></div>')
    return f'<footer class="wp-block-template-part">{feedback}{rel}{group}</footer>'


# ------------------------------------------------------------------ content page (guide chapter)
GUIDE = "Starting a business"
CHAPTERS = ["Choose a business structure", "Register your business name", "Apply for a business permit", "Set up payroll"]
CURRENT = "Apply for a business permit"
HEADS = [("section-who-needs-a-permit", "Who needs a permit", "Most businesses that sell goods or services in B.C. need a permit. Home-based businesses need one too."),
         ("section-what-it-costs", "What it costs", "A permit costs $50 a year. You pay when you apply."),
         ("section-how-to-apply", "How to apply", "Apply online. It takes about 20 minutes. Have your business number ready."),
         ("section-after-you-apply", "After you apply", "We review your application within 10 business days. We email you when it is approved.")]
rid = "bc-reading-12"
items = "".join(f'<li><a href="#"{" aria-current=\"page\"" if c == CURRENT else ""}>{c}</a></li>' for c in CHAPTERS)
section = f'<h2 class="bc-section-overview"><a href="#">{GUIDE}</a></h2><ol>{items}</ol>'
reading = (f'<div class="wp-block-bcgov-clarity-reading-navigation bc-reading-navigation" data-bc-reading-navigation>'
           f'<div class="bc-reading-page-pane" id="{rid}-page-pane" data-part="6"><h2 class="bc-reading-page-title" data-reading-page-title hidden>On this page</h2>'
           f'<details class="bc-reading-page-disclosure" open><summary>On this page</summary><nav aria-label="On this page" data-bc-reading-index><ul>'
           + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t, _ in HEADS)
           + '</ul></nav></details></div></div>')
body = "".join(f'<h2 class="wp-block-heading" id="{i}">{t}</h2><p>{p}</p>' for i, t, p in HEADS)
guide_nav = (f'<nav class="wp-block-bcgov-clarity-guide-navigation bc-guide-navigation" aria-label="Guide chapters" data-part="7">'
             f'<a class="bc-guide-previous" rel="prev" href="#"><span>{UI["arrow-left"]}Previous</span><strong>{CHAPTERS[1]}</strong></a>'
             f'<a class="bc-guide-next" rel="next" href="#"><span>{UI["arrow-right"]}Next</span><strong>{CHAPTERS[3]}</strong></a></nav>')
trigger = (f'<div class="bc-title-navigation-control" data-part="5"><span class="bc-guide-position">Chapter 3 of 4</span>'
           f'<button type="button" class="bc-section-toggle" hidden data-reading-section-trigger="{rid}-section-pane" aria-expanded="false" aria-controls="{rid}-section-links">Guide contents{CHEV}</button></div>')
panel = (f'<div class="bc-title-navigation-panel"><details class="bc-section-menu" id="{rid}-section-pane" data-reading-section-disclosure>'
         f'<summary id="{rid}-section-summary"><span>Guide contents</span>{CHEV}</summary><div class="bc-section-popup" id="{rid}-section-links">'
         f'<nav class="bc-reading-section-links" aria-label="Guide contents">{section}</nav></div></details></div>')
info = ('<dl class="bc-page-information" data-part="4"><div><dt>Written for</dt><dd>Business owners</dd></div>'
        '<div><dt>Applies to</dt><dd>B.C. businesses</dd></div><div><dt>Last updated</dt><dd><time datetime="2026-12-01">December 1, 2026</time></dd></div></dl>')
content = ('<main id="main-content" class="wp-block-group alignfull bc-template bc-layout-consistent bc-template-detail bc-template-reading"><div class="wp-block-group bc-page-shell">'
           + crumbs(["Home", GUIDE], CURRENT)
           + '<div class="wp-block-group bc-reading-layout"><div class="wp-block-group bc-reading-title">'
           + title("topic", CURRENT, "Find out who needs a permit, what it costs and how to apply online.", info, trigger, panel) + '</div>'
           + '<aside class="wp-block-group bc-reading-rail">' + reading + '</aside>'
           + '<div class="wp-block-group bc-reading-body"><div class="entry-content wp-block-post-content bc-detail-body bc-pattern-flow is-layout-flow">' + body + '</div>'
           + guide_nav + '</div></div></div></main>'
           + footer(8, related([("Business licences by city", "Check what your city or town needs before you open.", [("bc_audience", "Everyone")]),
                                ("Hire your first employee", "What to do before your first employee starts.", [("bc_audience", "For employers"), ("bc_applicability", "Applies to: B.C. businesses")])])))
(HERE / "page_samples" / "content-page.html").write_text(content)


# ------------------------------------------------------------------ navigation page and guide overview
GREY = ('<img class="bc-navigation-card-image" alt="" src="data:image/svg+xml,'
        '%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 16 9%27%3E%3Crect width=%2716%27 height=%279%27 fill=%27%23d9d9d9%27/%3E%3C/svg%3E">')


def cards(kids, rows=False, mark=2, style=None, columns=3):
    style = style or ("rows" if rows else "standard")
    out = ""
    for n, (t, e, icon, grand) in enumerate(kids, 1):
        part = f' data-part="4"' if n == mark else ""
        visual = f'<div class="bc-navigation-card-icon">{ICON[icon]}</div>' if style in ("rows", "icons") else ""
        image = GREY if style == "image" else ""
        gl = ('<ul class="bc-grandchild-links">' + "".join(f'<li><a href="#">{g}</a></li>' for g in grand) + "</ul>") if grand and not rows else ""
        out += (f'<section class="bc-topic-card bc-navigation-card" aria-labelledby="cp{n}"{part}>{image}<div class="bc-topic-card-summary">{visual}'
                f'<div class="bc-topic-card-copy"><h2 id="cp{n}"><a class="bc-auto-topic-heading" href="#"><span>{t}</span>{UI["arrow-right"]}</a></h2>'
                f'<p class="bc-topic-card-excerpt">{e}</p></div></div>{gl}</section>')
    cols = f" bc-navigation-columns-{columns}" if style == "icons" else ""
    return (f'<div class="wp-block-bcgov-clarity-child-page-cards bc-child-page-cards bc-navigation-cards-frame bc-navigation-style-{style}{cols}">'
            f'<div class="bc-navigation-cards">{out}</div></div>')


def nav_page(crumb_items, current, layout, intro, card_html, body=""):
    return ('<main id="main-content" class="wp-block-group alignfull bc-template bc-layout-consistent bc-template-topic"><div class="wp-block-group bc-page-shell">'
            + crumbs(crumb_items, current) + title(layout, current, intro)
            + '<div class="wp-block-group bc-reading-layout bc-navigation-reading-layout"><aside class="wp-block-group bc-reading-rail"></aside>'
            + '<div class="wp-block-group bc-reading-body">' + card_html
            + (f'<div class="entry-content wp-block-post-content bc-topic-content bc-pattern-flow is-layout-flow" data-part="5">{body}</div>' if body else "")
            + '</div></div></div></main>')


hub = nav_page(["Home"], "Business and employers", "navigation", "Start, run and grow a business in B.C.",
               cards([("Starting a business", "Plan, register and get the permits you need.", "briefcase", ["Choose a business structure", "Apply for a business permit"]),
                      ("Hiring employees", "Find, hire and pay the people you need.", "people", ["Hire your first employee", "Set up payroll"]),
                      ("Taxes", "Register for, file and pay business taxes.", "wallet", [])]),
               '<h2 class="wp-block-heading">Other help</h2><p>You can put the content you add above or below the cards.</p>') + footer(6)
(HERE / "page_samples" / "navigation-page.html").write_text(hub)

overview = nav_page(["Home", "Business and employers"], GUIDE, "guide", "Follow these steps in order to set up your business in B.C.",
                    cards([("Choose a business structure", "Compare sole proprietorships, partnerships and corporations.", "people", []),
                           ("Register your business name", "Check your name is free, then register it.", "document", []),
                           ("Apply for a business permit", "Find out who needs a permit, what it costs and how to apply online.", "clipboard", []),
                           ("Set up payroll", "Get ready to pay yourself and your employees.", "wallet", [])], rows=True, mark=1)) + footer(5)
(HERE / "page_samples" / "guide-overview.html").write_text(overview)
KIDS = [("Starting a business", "Plan, register and get the permits you need.", "briefcase", ["Choose a business structure", "Apply for a business permit"]),
        ("Hiring employees", "Find, hire and pay the people you need.", "people", ["Hire your first employee", "Set up payroll"]),
        ("Taxes", "Register for, file and pay business taxes.", "wallet", [])]
for style in ("standard", "image", "icons", "rows"):
    body = ('<main id="main-content" class="wp-block-group alignfull bc-template bc-layout-consistent bc-template-topic"><div class="wp-block-group bc-page-shell">'
            '<div class="wp-block-group bc-reading-layout bc-navigation-reading-layout"><aside class="wp-block-group bc-reading-rail"></aside>'
            '<div class="wp-block-group bc-reading-body">' + cards(KIDS, mark=0, style=style) + '</div></div></div></main>')
    (HERE / "page_samples" / f"navigation-style-{style}.html").write_text(body)
print("Wrote 7 page samples")
