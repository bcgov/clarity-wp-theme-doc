"""For developers: what a developer needs that the repository does not explain on its own."""
import json
from pathlib import Path
from snippets import *

T = tags
HERE = Path(__file__).parent


def ul(items, cls="rules"):
    return f'<ul class="{cls}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def ol(items):
    return '<ol class="steps-list">' + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def table(headers, rows, cls="change ref-table"):
    th = "".join(f'<th scope="col">{h}</th>' for h in headers)
    body = "".join("<tr>" + f'<th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows)
    return f'<div class="table-wrap"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def code(s):
    return f"<code>{s}</code>"


def a(anchor, text):
    return f'<a href="#{anchor}">{text}</a>'


# Guide entry for each pattern name
ENTRY = {
    "Accordion: group": "accordions", "Accordion: single panel": "accordions", "Audience tabs": "audience-tabs",
    "Callout: text only": "callout", "Callout: main point": "callout", "Cards: icon links": "icon-link-cards",
    "Cards: icons and sublinks": "sublink-cards", "Cards: image links": "link-cards", "Cards: images and sublinks": "sublink-cards",
    "Cards: text links": "link-cards", "Checklist: before you start": "before-start", "Checklist: with icon": "icon-checklist",
    "Comparison cards": "comparison-cards", "Contact and support": "contact", "Contact: structured details": "contact-details",
    "Data table": "data-table", "Event agenda": "event-agenda", "Featured update": "featured-update",
    "Heading and paragraph": "heading-and-paragraph", "Icon and text": "icon-and-text", "Icon summaries": "icon-summaries",
    "Introduction: image and text": "intro-image", "Introduction: split text": "intro-split", "Links: compact list": "links-compact",
    "Links: icon rows": "links-rows", "Links: task list with introduction": "links-tasks", "Lists: columns": "list-columns",
    "Notice: error": "notice", "Notice: information": "notice", "Notice: success": "notice", "Notice: warning": "notice",
    "Outlined text card": "outlined-text-card", "Panels: icon links": "panels", "Steps: cards": "steps", "Steps: connected": "steps",
    "Steps: horizontal": "steps", "Steps: simple": "steps", "Tabs: resource cards": "resource-tabs", "Text columns": "text-columns",
}
NAMEMAP = json.loads((HERE / "namemap.json").read_text())
name_rows = [
    (a(ENTRY.get(t, "home"), t), code(f"patterns/{s}.php"), code(c) if c else "None", code(b) if b else "None", ui(add) if add else "None")
    for t, s, c, b, add in NAMEMAP
]


def banner(title):
    return f"<!-- {'=' * 67} -->\n<!-- {title.upper():<67}-->\n<!-- {'=' * 67} -->\n"


developers = banner("for developers") + f'''<h2 class="section" id="developers">Maintaining the theme</h2>
<p class="lead">What developers need to know to look after Clarity, beyond what the code shows. Written for theme version 2.15.25.</p>

<h3 class="ref" id="dev-start">Start here</h3>
<p>Clarity is a WordPress block theme. There is no compile step. The PHP, CSS and JavaScript in the repository are what WordPress loads. {code('npm run build:theme')} only packages them into a ZIP.{T("theme")}</p>
{table(["Layer", "What it is", "Where it lives"], [
    ("Design settings", "Colours, fonts and spacing from the B.C. Design System, plus WordPress settings", f"{code('theme.json')}, {code('assets/css/design-tokens.css')}, {code('theme-sources.json')}"),
    ("Templates", "Page layouts: Topic page, Navigation page, home page, search and others", f"{code('templates/')}, {code('parts/')}"),
    ("Template blocks", "Parts the theme fills in on the server: page title, breadcrumbs, On this page, Navigation cards, related pages", f"{code('inc/page-*.php')}, {code('inc/reading-navigation.php')}"),
    ("Content blocks", "Steps, Audience tabs, resource tabs, Content sections, Featured update, Event agenda and Component icon", f"{code('inc/components.php')}, {code('inc/content-sections.php')}, {code('assets/js/component-blocks.js')}"),
    ("Patterns", "47 pattern files. 46 show in the inserter. The Navigation page starter is hidden. Page settings adds it", code("patterns/")),
    ("Editor tools", "Pattern layout, Item actions, add buttons and the buttons beside them, inserter previews, Component settings, the Links panel, page settings, Create a page and block access", f"{code('assets/js/')}, {code('inc/editor-settings.php')}, {code('inc/block-access.php')}"),
    ("Editing indicators", "The red exclamation marks for skipped heading levels and links to #", f"{code('assets/js/inline-checks.js')}, {code('inc/inline-checks.php')}, {code('assets/css/inline-checks.css')}"),
])}
{ul([
    f"Release notes are in {code('docs/release-notes.md')}. The version is in {code('style.css')}" + T("theme"),
    "The theme needs WordPress 6.6 or later and PHP 7.4 or later" + T("theme"),
    f"Automated tests need Node.js 24.18 or later and npm 11.16 or later. Run {code('npm ci')} once, then {code('npm test')}. On Windows PowerShell, type {code('npm.cmd')} instead of {code('npm')}" + T("theme"),
    "The tests make a temporary WordPress site with example content. They do not connect to a real site" + T("theme"),
    "GitHub runs every test on pull requests and on changes to main. It tests the oldest supported versions, WordPress 6.6 and PHP 7.4, and the development versions, WordPress 7.1 and PHP 8.3" + T("theme"),
    f"{code('npm run build:theme')} packages only the theme's own files. {code('node_modules/')} and {code('test-results/')} stay out of the ZIP" + T("theme"),
])}

<h3 class="ref" id="dev-change-impact">What a change affects</h3>
<p>Some changes reach every page right away. Others only reach new content. Check this before you change anything.{T("theme")}</p>
{table(["If you change…", "It affects…", "Watch for"], [
    ("A pattern's starting fields or prompts", "New insertions only. Pages already using the pattern keep their content", f"Update the guide sample. The inserter preview fills empty fields with example text from {code('assets/js/editor-tools.js')}. Check it still fits"),
    ("An editing indicator check", "What editors see in the editor, right away. Never the public page", "Update the guide's Red exclamation marks section"),
    ("CSS", "Every page, right away", "Check every pattern that uses the class, on desktop and mobile"),
    ("A server render function", "Every page that uses the block, right away", "Saved content stays the same. Only the output changes"),
    ("A class name or saved block structure", "Can break saved content and the editor tools that look for the class", "Keep the old class working, or migrate saved content"),
    ("A block attribute", "Existing blocks use the default", "Make the default match the old behaviour"),
    ("An editor label or setting name", "Editors, and every guide step that names it", f"See the {a('dev-guide-impact', 'guide impact checklist')}"),
])}

<h3 class="ref" id="dev-name-map">Pattern names in the code</h3>
<p>Each pattern has a name in the inserter, a file name and a class name. Some names in the code differ from the inserter names, like quick tiles for Cards: icon links, and roadmap for Steps: horizontal.{T("theme")}</p>
{table(["Inserter name", "File", "Class that owns its settings", "Theme block", "Add button"], name_rows, cls="change ref-table dev-map")}

<h3 class="ref" id="dev-page-data">Page data</h3>
<p>Page settings are saved as page meta and two term lists. WordPress's own excerpt, parent and order are used too.{T("theme")}</p>
{table(["Saved as", "Editors see it as", "Values"], [
    (code("_bc_menu_visibility"), "Visibility in the site menu", f"{code('branch')} (default), {code('page')} or {code('hidden')}"),
    (code("_bc_guide_start"), "This page starts a guide", "True or false"),
    (code("_bc_related_pages"), "Related pages", "A list of page IDs, in order"),
    (code("_bc_navigation_panels"), "Show a contents list for this page and Show section pages, on Topic pages", f"{code('both')} (default), {code('page')}, {code('section')} or {code('none')}"),
    (code("_bc_hub_section_menu"), "Show section pages, on Navigation pages with a parent", "True or false. Off to start"),
    (code("_bc_page_icon"), "Page icon", f"Any theme icon name. {code('document')} to start"),
    (code("_bc_title_style"), "Page title presentation, on the home page", f"{code('plain')}, {code('image-compact')}, {code('image-tall')}, {code('solid-compact')} or {code('solid-tall')}"),
    (code("_bc_navigation_cards"), "Navigation cards, then Child-page links", f"{code('standard')} (Standard cards, default), {code('image')} (Plain cards), {code('icons')} (Icon cards) or {code('rows')} (Compact icon rows)."),
    (code("_bc_navigation_columns"), "Columns on wide screens, for Icon cards", f"{code('3')} (default) or {code('2')}"),
    (code("bc_audience"), "Written for", "Terms. Site admins create them. Editors pick existing ones"),
    (code("bc_applicability"), "Applies to", "Terms. Site admins create them. Editors pick existing ones"),
    ("Excerpt", "Short introduction", "Plain text"),
])}

<h3 class="ref" id="dev-full-width">Full-width banners</h3>
<p>Only the home page has a full-width banner. It stretches to the edges of the screen, and its text lines up with the page content.{T("theme")}</p>
{task("Make a full-width banner on the home page", [
    f"Edit the home page. Open {ui('Settings')}, then the {ui('Page')} tab",
    f"Open {ui('Page title')}, then choose a {ui('Presentation')}: {ui('Taller image')}, {ui('Compact image')}, {ui('Taller solid colour')} or {ui('Compact solid colour')}",
    f"For an image presentation, choose an image in {ui('Page image (optional)')}",
    f"Edit the title and {ui('Short introduction')}, then save",
])}
<p>Topic and Navigation pages use fixed title styles, so editors cannot add a banner there.{T("theme")}</p>
<p>To offer a banner on other pages, these are the options. They have not been tested:</p>
{ul([
    f"In the Site Editor, make a template without a fixed title. Its {ui('Page title and introduction')} block then offers {ui('Presentation')} and a title image. The banner fits the page width, not the screen" + T("theme"),
    f"For edge-to-edge, add a template class with full-width rules like the home page's, in {code('assets/css/page-layouts.css')}. Add a test for it" + T("rec"),
    "Avoid Additional CSS for this. It is not tested, and it is easy to lose in an update" + T("rec"),
])}
<p>Whatever you choose, keep text on a solid background, and keep the heading level right for the page.{T("wsg")}</p>

<h3 class="ref" id="dev-workflow">Optional page workflow</h3>
<p>The theme works with the B.C. page workflow plugin. When the plugin is active, {ui("Create a page")} is turned off and some page settings are not available. The guide's {a("save-publish", "Save, preview and publish")} steps assume the plugin is not active. Update them if a site turns it on.{T("theme")}</p>

<h3 class="ref" id="dev-site-parts">Header, footer, site menu and site notice</h3>
<p>These are shared template parts. Changing them changes every page. They need access to edit templates.{T("theme")}</p>
{table(["Part", "What to change", "Where"], [
    ("Site menu", f"The top-level topics, their labels and an optional support link. Select the {ui('Mega menu')} block, then use {ui('Menu settings')} and {ui('Add a section')}", f"{ui('Appearance')}, {ui('Editor')}, {ui('Patterns')}, {ui('Template parts')}, {ui('Header')}"),
    ("Site notice", f"A message at the top of every page. For the steps, see {a('notice', 'Notices')}", f"{ui('Template parts')}, {ui('Site notice')}"),
    ("Footer", "Footer links and text", f"{ui('Template parts')}, {ui('Footer')}"),
    ("Home page", f"The banner and home content. See {a('dev-full-width', 'Full-width banners')}", "The home page, and the Home template"),
])}
{ul([
    "Pages appear in the site menu from their parent pages. Editors control each page with Visibility in the site menu" + T("theme"),
    "A custom template that leaves out the shared header also leaves out the site menu and site notice" + T("theme"),
    f"The header slides out of view when people scroll down, and comes back when they scroll up. The code is in {code('assets/js/site-header.js')} and {code('assets/css/site-header.css')}" + T("theme"),
])}

<h3 class="ref" id="dev-icons">Icons, fonts and design tokens</h3>
{ul([
    f"Versions of the B.C. Design System tokens, BC Sans and Font Awesome are listed in {code('theme-sources.json')}. Their licences are in {code('licenses/')} and {code('THIRD-PARTY-NOTICES.txt')}" + T("theme"),
    f"The theme bundles only the Font Awesome icons it uses. Each icon has a label, a group and search words in {code('inc/components.php')}" + T("theme"),
    f"To add an icon, add its artwork and its entry with a label, group and search words. Then rebuild the guide so {a('icons', 'Icons')} shows it" + T("rec"),
    "Icons are decorative. Text next to an icon must carry the meaning" + T("wsg"),
])}

<h3 class="ref" id="dev-guide-impact">Guide impact checklist</h3>
<p>Check this list for every theme change. If any item applies, update and rebuild the guide.{T("rec")}</p>
{ul([
    "A button, setting, panel or field label changed or moved",
    "A pattern was added, removed, renamed, hidden or moved to another category, including Common patterns",
    "A pattern's starting content changed, like its prompts, headings or number of items",
    "An editing indicator was added or changed, or its message changed",
    "A pattern's look changed in a way people would notice",
    "A page setting, page type or page layout changed",
    "A rule changed, like when a card is clickable as a whole",
    "A block was added to or removed from the blocks editors can add",
    "An icon was added, removed or renamed",
], cls="checklist-ref")}

<h3 class="ref" id="dev-new-pattern">Adding or changing a pattern</h3>
{ul([
    "Name it like the others: the kind of thing, then a colon and the variation, like Cards: image links" + T("rec"),
    "Give it a category, search words and a one-sentence description" + T("theme"),
    "Start each field empty, with a short prompt that says what goes there. The inserter preview fills empty fields with example text, so the pattern still looks complete there" + T("theme"),
    "Write prompts in plain language that does not assume a topic or audience" + T("theme", "wsg"),
    f"Start box headings at H3, and let editors change the level. See {a('heading-levels', 'Heading levels')}" + T("rec"),
    "Name add buttons after the item, like Add card or Add link" + T("rec"),
    f"For a group of items, add its class to the collection list in {code('assets/js/editor-tools.js')}. That gives it the Add button and the Move up, Move down, Duplicate and Remove buttons beside it" + T("theme"),
    "If it has settings, make Component settings find them" + T("theme"),
    "Make it work without colour, on a phone, with a keyboard and with a screen reader" + T("wsg"),
    f"Add a test, then update the guide. See {a('dev-guide-impact', 'Guide impact checklist')}" + T("rec"),
    "Hide a pattern instead of deleting it if pages already use it" + T("theme"),
], cls="checklist-ref")}

<h3 class="ref" id="dev-rules">Rules the theme must keep</h3>
<p>These come from the B.C. Web Style Guide and the B.C. Design System. Editors rely on the theme to keep them.{T("wsg")}</p>
{ul([
    f"The page title is the only H1. Headings follow the page structure. See {a('heading-levels', 'Heading levels')}",
    f"Icons are decorative. See {a('icons', 'Icons')}",
    f"A card is clickable as a whole only when it has one link. See {a('link-cards', 'Link cards')}",
    "Link text, button labels and starting content make sense on their own",
    "Text keeps enough contrast against its background, including on coloured headers and banners",
    "Content that starts hidden, in tabs or accordions, is still reachable with a keyboard and screen reader",
])}

<h3 class="ref" id="dev-why">Why it works this way</h3>
{table(["Behaviour", "Reason"], [
    ("Notice icons follow the notice type", "So the icon always matches the meaning. Editors cannot pick a misleading icon"),
    ("A second link turns off the whole-card link", "So every link in a card stays clickable for mouse users"),
    ("Editors can add only some blocks", "Fewer choices, and fewer blocks that break the design. It's a trial"),
    ("Topic pages have a fixed reading width", "Long lines are hard to read. Comparisons can still use more width"),
    ("Navigation pages use the full body width for text", "So text lines up with the cards and other parts of the page. The editor matches it when the page type changes"),
    ("Topic and Navigation pages have fixed title styles", "Pages of the same type look and work the same"),
    ("Common patterns in the inserter", "A short starting set for most editors. Each pattern stays in its own category too"),
    ("Patterns stay fully editable in WordPress 7", f"WordPress 7 limits inserted patterns to content edits by default. The theme turns that off in {code('inc/pattern-library.php')}, so editors can move, add and remove parts as this guide describes. Locks set in a pattern still apply"),
    ("Patterns insert empty fields with prompts", "Example text never reaches the public page. Editors fill each field with their own content"),
    ("Editing indicators do not block publishing", "They are suggestions. Editors can still save and publish"),
    ("The Navigation cards block cannot be deleted", "So a Navigation page always lists its child pages. Site admins can unlock it. If the block is missing, the template adds the cards after the content"),
])}

<h3 class="ref" id="dev-install">Build, install and update the theme</h3>
{table(["Task", "How"], [
    ("Build an installation ZIP", f"Run {code('npm run build:theme')} from a checkout with locked dependencies installed. The ZIP and a file that lists its contents and its SHA-256 checksum go in {code('dist/')}"),
    ("Keep the theme folder name", f"An existing site's theme folder must keep its name during an update. The default is {code('bcgov-clarity')}. If the site uses another name, build with {code('npm run build:theme -- --slug=that-name')}"),
    ("Before updating a live site", "Back up the database and the installed theme files together. Install the new ZIP on a staging site with the same plugins, customizations and real content first"),
    ("Site Editor changes", "Templates and template parts customized in the Site Editor are stored in the database. They can override the updated theme files. Compare them with the new defaults before resetting anything"),
    ("Site-specific changes", f"Use a child theme for styles and templates, or a small site plugin for integrations. Keep the theme's {code('bcgov-clarity/')} names so saved content still works. See {a('dev-extend', 'Extending the theme')}"),
])}
{table(["Command", "What it runs"], [
    (code("npm test"), "PHP and editor checks"),
    (code("npm run test:browser"), "Real browser checks, including automated accessibility scans, the returning header, Navigation cards styles and editing indicators. Run npm run test:browser:install once first"),
    (code("npm run test:package"), "Installs the built ZIP, upgrades from an earlier release and checks that content and settings are kept"),
    (code("npm run audit:dependencies"), "Checks development packages for known security problems"),
])}

<h3 class="ref" id="dev-extend">Extending the theme</h3>
<p>A child theme or site plugin can rely on these five filters. Treat every other PHP function, filter and JavaScript global as internal. Internal code can change in any release, and the theme does not promise a deprecation period yet.{T("theme")}</p>
{table(["Filter", "What it receives", "Use it to"], [
    (code("bcgov_clarity_page_editor_types"), f"A list of post type names. It starts with {code('page')}", "Turn on the page controls for other post types. Each post type needs matching REST metadata and user permissions"),
    (code("bcgov_clarity_page_meta"), "The saved value, the post ID and the meta key", "Supply a page setting value the theme shows. It does not register or save the value"),
    (code("bcgov_clarity_page_terms"), "The terms, an error or false, plus the page and the taxonomy", "Change the Written for and Applies to terms shown in page information and related pages"),
    (code("bcgov_clarity_page_image"), "The image HTML, the page and the image attributes", "Change the page image. Return escaped HTML"),
    (code("bcgov_clarity_footer_feedback"), "The feedback form HTML", "Add the site's own page feedback form. Return escaped HTML"),
])}
{ul([
    f"Hook names follow the {code('bcgov_clarity_')} pattern, but other hooks in the code are not on this list. Do not build on them" + T("theme"),
    "Before each theme update, check whether the release notes change any of these five filters. Then test the child themes and plugins that use them on staging" + T("rec"),
])}

<h3 class="ref" id="dev-testing">Testing on the development site</h3>
<p>The automated accessibility scans cover sample pages and the theme's own editor controls. They do not replace checks by a person. Check how pages look, screen readers and full keyboard use on the development site.{T("theme")}</p>
{table(["Page", "Check"], [
    ("Topic page", "Title, page information, Section pages, On this page, Previous and next, related pages"),
    ("Guide chapter", "Guide contents, chapter number, Previous and next"),
    ("Navigation page", "Blue title band, each Child-page links style, Navigation cards above and below content, text using the full width, Section pages when turned on"),
    ("Home page", "Banner and home content"),
    ("Each pattern", "Desktop and phone widths, keyboard only, and a screen reader"),
])}

<h3 class="ref" id="dev-guide-build">How this guide is built</h3>
<p>The guide has its own repository, {code('bcgov/clarity-wp-theme-doc')}. The source is in its {code('docs')} folder. When a change reaches the main branch, GitHub builds the site with VitePress and publishes it.{T("rec")}</p>
{table(["File", "What it does"], [
    (code("docs/*.md"), "The pages. Scripts write them, and you can also edit them on GitHub"),
    (code("docs/public/samples/"), "The samples. Scripts make them from the theme's own pattern files"),
    (code("docs/.vitepress/config.mts"), "The menu, search and site address"),
    (code("docs/.vitepress/theme/"), "Styles, the sources button and the sample frames"),
    (code(".github/workflows/deploy.yml"), "Builds and publishes the site"),
    (code("build/"), f"The scripts that make the samples, the pages and the Copilot version. Its {code('README.md')} has the full steps"),
])}
<p>The build scripts are in the repository's {code("build")} folder. {code("render_patterns.php")}, {code("make_pages.py")} and {code("build.py")} make the samples. {code("vitepress.py")} writes the Markdown pages from the same source, and {code("copilot.py")} writes the single-file version for Copilot. They need Python 3 with Beautiful Soup, PHP 8 and Git.{T("rec")}</p>
<p>A rebuild rewrites every page. If someone changes a page on GitHub, copy the change into the script source too, or the next rebuild undoes it.{T("rec")}</p>
{task("Change text in the guide", [
    f"Open the page's file in the {code('docs')} folder on GitHub, or select Edit this page on GitHub at the bottom of the page",
    "Select the pencil icon and make the change",
    "Commit the change and open a pull request. The site updates when it's merged",
])}
{task("Update the guide after a theme release", [
    "Get the latest theme, and the latest copy of this repository",
    f"Check the {a('dev-guide-impact', 'guide impact checklist')}. Update the script source in {code('build/')} for anything that changed",
    f"Bring any page edits made on GitHub into the script source too",
    f"In {code('build/')}, run {code('./update_guide.sh PATH_TO_THEME')}. It makes the samples, checks the guide and writes the pages to {code('build/out/')}",
    f"Compare {code('build/out/docs')} with {code('docs')}. Copy across the changed pages, samples and theme files",
    "Commit the changes and open a pull request. The site updates when it's merged",
])}
'''
