"""About Clarity and this guide: the orientation page."""
from snippets import *

T = tags


def ul(items, cls="rules"):
    return f'<ul class="{cls}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def table(headers, rows, cls="change ref-table"):
    th = "".join(f'<th scope="col">{h}</th>' for h in headers)
    body = "".join("<tr>" + f'<th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows)
    return f'<div class="table-wrap"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def a(anchor, text):
    return f'<a href="#{anchor}">{text}</a>'


ABOUT = f'''<!-- {'=' * 67} -->
<!-- ABOUT CLARITY AND THIS GUIDE{' ' * 39}-->
<!-- {'=' * 67} -->
<h2 class="section" id="about">About Clarity and this guide</h2>
<p class="lead">Clarity is a WordPress theme for B.C. Public Service information and services. This guide shows content editors how to use it.</p>

<h3 class="ref" id="what-clarity-does">What Clarity does</h3>
<p>A theme controls how a WordPress site looks and works. Clarity gives your site:{T("theme")}</p>
{ul([
    f"Page layouts: Topic pages, Navigation pages and guides. See {a('page-types', 'Page types')}",
    f"Content patterns: ready-made layouts like cards, steps, tabs and notices. See {a('common-patterns', 'Common patterns')}",
    f"Page parts it fills in for you, like breadcrumbs, On this page, section menus and related pages. See {a('page-parts', 'Page parts')}",
    "Colours, spacing and parts from the B.C. Design System, and the BC Sans font",
])}
<p>You look after the content: the words, headings, links and the patterns you choose. The theme looks after fonts, colours and spacing, so pages across the site look and work the same.{T("theme")}</p>

<h3 class="ref" id="how-pages-work">How Clarity pages work</h3>
{ul([
    f"Every page has a purpose. A Topic page explains a topic or helps someone do a task. A Navigation page helps people find pages in a section. You choose it in {ui('Page setup')}" + T("theme"),
    f"Pages sit in a tree. A page's parent sets where it sits, its address, and where it shows in menus and breadcrumbs. See {a('page-location', 'Where a page sits')}" + T("theme"),
    f"Page settings fill in parts of the page. For example, the {ui('Short introduction')} shows under the title and on the page's card. See {a('page-settings', 'Page settings')}" + T("theme"),
    f"You build the content from blocks and patterns. See {a('blocks-and-patterns', 'Blocks and patterns')}" + T("theme"),
])}

<h3 class="ref" id="what-the-guide-covers">What this guide covers</h3>
{table(["Section", "What's in it"], [
    ("Patterns", f"Each pattern: what it looks like, when to use it, its rules, what you can change, and how to fix common problems. Start with {a('common-patterns', 'Common patterns')}"),
    ("Editing content", f"Everyday WordPress tasks, like adding text, links and images, and publishing. Start with {a('write-text', 'Write and format text')}"),
    ("Reference", f"How the editor and pages work: {a('editor-basics', 'Editor basics')}, {a('page-parts', 'Page parts')}, {a('keep-patterns-working', 'Keep patterns working')}, {a('heading-levels', 'Heading levels')} and {a('icons', 'Icons')}"),
    ("Help", f"Fixes for common problems, and who to ask. See {a('troubleshooting', 'Troubleshooting and help')}"),
    ("For developers", f"How the theme is built and maintained. See {a('developers', 'Maintaining the theme')}"),
])}

<h3 class="ref" id="where-to-start">Where to start</h3>
{table(["If you want to", "Start with"], [
    ("Learn your way around the editor", a("editor-basics", "Editor basics")),
    ("Make a new page", f"{a('add-page', 'Create a page')}, then {a('write-text', 'Write and format text')}"),
    ("Choose a pattern", f"{a('common-patterns', 'Common patterns')}, or {a('pattern-finder', 'Find a pattern')} on the guide home"),
    ("Understand a part of a page", a("page-parts", "Page parts")),
    ("Check a page before it goes live", a("before-you-publish", "Before you publish")),
    ("Fix a problem", a("troubleshooting", "Troubleshooting and help")),
])}

<h3 class="ref" id="reading-the-guide">How to read this guide</h3>
{ul([
    "Samples are made from the theme's own pattern code, so they look like your pages. Their text is made up",
    "Use the Desktop and Mobile buttons on a sample to see it at each size",
    f"Button and setting names are in bold, like {ui('Component settings')}. Labels can vary a little between WordPress versions",
    f"Each rule comes from the theme, the B.C. Web Style Guide, the B.C. Design System or the guide's own advice. See {a('sources', 'Sources')}",
    "To find anything, use Search the guide at the top of the menu",
    "The guide is written for Clarity version 2.15.24",
])}

<h3 class="ref" id="about-help">Get help</h3>
<p>For questions this guide does not answer, contact your site admin. See {a("get-help", "Get help")} for what to include.</p>
'''


