from snippets import *

T = tags
TRACKER = '<a href="https://claude.ai/artifact/PkfhWfF6god6bbortkL6kr" target="_blank" rel="noopener">question tracker</a>'


def ul(items, cls="rules"):
    return f'<ul class="{cls}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def table(headers, rows, cls="change ref-table"):
    th = "".join(f'<th scope="col">{h}</th>' for h in headers)
    body = "".join("<tr>" + f'<th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows)
    return f'<div class="table-wrap"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def parts_table(rows):
    th = "".join(f'<th scope="col">{h}</th>' for h in ["", "Part", "Where it gets its content", "How to change it"])
    body = "".join(
        f'<tr><td><b class="part-n">{n}</b></td><th scope="row">{p}</th><td>{src}</td><td>{how}</td></tr>'
        for n, (p, src, how) in enumerate(rows, 1)
    )
    return f'<div class="table-wrap"><table class="change ref-table parts-table"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def banner(title):
    return f"<!-- {'=' * 67} -->\n<!-- {title.upper():<67}-->\n<!-- {'=' * 67} -->\n"


def a(anchor, text):
    return f'<a href="#{anchor}">{text}</a>'


PAGE_TAB = ui("Page")
SETUP = ui("Page setup")
INTRO = a("page-introduction", "Page introduction")
OPEN_SETTINGS = f"Open {ui('Settings')}, then the {PAGE_TAB} tab"

BREADCRUMBS = ("Breadcrumbs", "This page's title and its published parent pages", f"Change the {a('page-location', 'parent page')}")
TITLE = ("Page title", "The page title. It's the H1", "Edit the title at the top of the editor")
INTRO_ROW = (INTRO, f"The {ui('Short introduction')} panel", f"Type in {ui('Short introduction')}")
FEEDBACK = ("Page feedback", "The B.C. page feedback plugin", "Site admins manage it")

TOPIC_ROWS = [
    BREADCRUMBS, TITLE, INTRO_ROW,
    ("Page information", "Written for and Applies to terms, and the date the page was last saved",
     f"Choose terms in the {PAGE_TAB} tab. Site admins create the terms"),
    (a("section-pages", "Guide contents or Section pages"), "The guide's chapters, or published pages in the same section",
     f"Guide chapters always show Guide contents. Other topic pages use {ui('Show section pages')}"),
    (a("on-this-page", "On this page"), "The page's H2 headings", ui("Show a contents list for this page")),
    (a("guides", "Previous and next"), "The chapters of the guide, in order", "Shows on guide chapters only"),
    FEEDBACK,
    (a("related-pages", "Related pages"), "Pages you choose", ui("Related pages")),
]

NAV_ROWS = [
    BREADCRUMBS, TITLE, INTRO_ROW,
    (a("child-page-cards", "Navigation cards"), "This page's published child pages", "Edit the child pages. Move the Navigation cards block to put content above or below the cards"),
    ("Page content", "What you add in the editor", "Edit it like any other page"),
    FEEDBACK,
]

GUIDE_ROWS = [
    BREADCRUMBS, TITLE, INTRO_ROW,
    ("Chapter list", "The guide's chapters, in order, with each chapter's introduction and page icon",
     f"Edit the chapters, or {a('page-location', 'change their position')}"),
    FEEDBACK,
]

pageparts = banner("page parts") + f'''<h2 class="section" id="page-parts">Page parts</h2>
<p class="lead">The theme adds these parts to pages. Most fill in from page settings, not from what you type on the page.</p>

<h3 class="ref" id="page-types">Page types</h3>
<p>Choose the type in {SETUP}, under {ui("Page purpose")}. The type sets the page's layout. You cannot change the title style yourself. On a Navigation page, you can choose how the links to its child pages look. See {a("child-page-cards", "Navigation cards")}.{T("theme")}</p>
{table(["Type", "Use it for", "What it shows"], [
    (ui("Topic page"), "Explaining a topic or helping someone do a task", "A title with a gold line, and an optional contents list and section menu"),
    (ui("Navigation page"), "Helping people find pages in a section", f"A blue title area and a link for each child page, in the {a('child-page-cards', 'style you choose')}"),
    (f'{a("guides", "Guide")}', "Chapters people read in order", f"A Navigation page with {ui('This page starts a guide')} turned on. It lists the chapters in order"),
])}
<p>On a Navigation page, text uses the full width of the page body, in line with the cards. That includes headings, paragraphs and lists, and the text in patterns like callouts, notices and steps. Topic pages and the first page of a guide keep a narrower column, which is easier to read.{T("theme")}</p>
<p>The editor shows the same difference. When you change {ui("Page purpose")}, the text width in the editor changes to match.{T("theme")} Keep text on Navigation pages short.{T("rec")}</p>
<p>Site admins set up the home page.{T("theme")}</p>

<h3 class="ref" id="content-page-parts">Parts of a topic page</h3>
<clarity-page-sample file="content-page" label="Topic page, as a guide chapter" caption="Numbers match the table below. The guide adds the dashed outlines, numbers and the feedback stand-in. Select Guide contents to open it. Try Mobile to see the menus move." />
{parts_table(TOPIC_ROWS)}

<h3 class="ref" id="navigation-page-parts">Parts of a navigation page</h3>
<clarity-page-sample file="navigation-page" label="Navigation page" caption="Numbers match the table below. The guide adds the dashed outlines, numbers and the feedback stand-in." />
{parts_table(NAV_ROWS)}
<p>Navigation pages do not show Written for or Last updated.{T("theme")}</p>

<h3 class="ref" id="guide-parts">Parts of a guide</h3>
<clarity-page-sample file="guide-overview" label="Guide: first page" caption="Numbers match the table below. The guide adds the dashed outlines, numbers and the feedback stand-in." />
{parts_table(GUIDE_ROWS)}
<p>Each chapter is a topic page. It shows Guide contents and its chapter number in the title area, and Previous and next links at the bottom. See the {a("content-page-parts", "topic page sample")}.{T("theme")}</p>

<h3 class="ref" id="page-settings">Page settings</h3>
<p>The theme's page settings are in the {PAGE_TAB} tab of {ui("Settings")}. They replace some standard WordPress settings, like Parent, Order, Excerpt and Template.{T("theme")}</p>
{table(["Panel", "What it holds"], [
    (ui("Short introduction"), f"The text below the title. See {INTRO}"),
    (ui("Page setup"), f"{ui('Page purpose')}, {ui('This page starts a guide')}, {ui('Parent page')}, {ui('Position in this section')}, {ui('Page path')} and {ui('Visibility in the site menu')}"),
    (ui("Reading navigation"), f"{ui('Show a contents list for this page')} and {ui('Show section pages')}, where the page type allows them"),
    (ui("Navigation cards"), f"Navigation pages only. {ui('Child-page links')} sets how the links to child pages look. {ui('Restore navigation cards')} shows if the block is missing. See {a('child-page-cards', 'Navigation cards')}"),
    (ui("Navigation page setup"), f"Empty Navigation pages only. {ui('Insert navigation page starter')} adds the Navigation cards block and space for related links"),
    (ui("Page image (optional)"), f"The image on this page's card when its parent page uses {ui('Plain cards')}. The panel shows only then"),
    (ui("Page icon (optional)"), f"The icon beside this page when its parent page uses {ui('Icon cards')} or {ui('Compact icon rows')}, or when this page is a guide chapter"),
    (ui("Related pages"), f"Pages to link at the bottom. See {a('related-pages', 'Related pages')}"),
])}

<h3 class="ref" id="add-page">Create a page</h3>
<p>The {ui("Create a page")} window walks you through 3 steps before the editor opens.{T("theme")}</p>
{table(["Step", "What you set"], [
    (ui("Page basics"), "The title, page type and introduction. The introduction takes up to 300 characters. A Navigation page can start a guide here"),
    (ui("Location and path"), "The parent page, the position in its section, and the page path"),
    (ui("Finish setup"), "Written for, Applies to, the page icon, and any menu and navigation options. To see the choices, click Written for or Applies to"),
])}
{task("Create a page", [
    f"In the WordPress dashboard, go to {ui('Pages')}, then {ui('Add Page')} (or {ui('Add New Page')})",
    f"Fill in each step. Select {ui('Back')} to change an earlier step",
    f"Select {ui('Create draft')}. The page saves as a draft and the editor opens",
    f"Add your content. Choose {ui('Related pages')} in the editor",
])}
{ul([
    "Use 1 to 4 descriptive words for the page path" + T("theme"),
    "Written for and Applies to only accept existing terms. Ask a site admin to add a new one" + T("theme"),
    f"{ui('Cancel')} returns to Pages without saving your choices" + T("theme"),
    "Sites that use the B.C. page workflow plugin open the regular editor instead" + T("theme"),
])}
<p>To save, preview and publish the new page, see {a("save-publish", "Save, preview and publish")}. To find an existing page, see {a("find-a-page", "Find a page")}.</p>

<h3 class="ref" id="page-introduction">Page introduction</h3>
<p>You write it once in the {ui("Short introduction")} panel. It shows in these places:{T("theme")}</p>
{ul([
    "Below the page title",
    f'On the parent page\'s {a("child-page-cards", "navigation cards")}, or in a {a("guides", "guide")}\'s chapter list',
    f'On {a("related-pages", "Related pages")} cards on other pages',
    f'In the {a("site-menu", "site menu")} on wide screens, cut to the first 35 words',
    "In search results. If it's empty, WordPress usually uses the first words of the page",
])}
<p>When you write it:</p>
{ul([
    "Write 1 or 2 sentences that make sense on their own" + T("rec"),
    "Say what people can find or do on the page" + T("rec"),
    "Keep it under 35 words so the site menu can show all of it" + T("theme"),
    "Use plain text. Links and formatting do not work here" + T("theme"),
    "The box takes up to 300 characters. A counter below it shows how many you've used" + T("theme"),
])}
{task("I cannot save the introduction", paras=[
    "It's over 300 characters. The counter below the box shows how far over. Shorten it, then save. The theme keeps your text and does not cut it for you." + T("theme"),
])}

<h3 class="ref" id="page-location">Where a page sits</h3>
<p>{SETUP} sets where the page sits in the site and its web address.{T("theme")}</p>
{ul([
    f"{ui('Parent page')} decides the breadcrumbs, the page's section and its address" + T("theme"),
    f"{ui('Position in this section')} sets the order everywhere the section is listed: navigation cards, Section pages, and a guide's chapters" + T("theme"),
    f"{ui('Page path')} is the last part of the address. New pages suggest one from the title" + T("theme"),
])}
{task("Move a page under another page", [
    OPEN_SETTINGS + f", then {SETUP}",
    f"Select {ui('Choose parent page')}",
    f"Search for the page, or expand a section to find it. Select its name. For a page with no parent, choose {ui('Top-level page')}",
    f"Select {ui('Save')} or {ui('Update')}",
])}
{task("Change a page's position in its section", [
    OPEN_SETTINGS + f", then {SETUP}",
    f"Under {ui('Position in this section')}, choose {ui('First in this section')} or {ui('After another page')}",
    "If you chose After another page, pick the page it should follow",
    f"Select {ui('Save')} or {ui('Update')}",
])}
{task("Change the page path", [
    OPEN_SETTINGS + f", then {SETUP}",
    f"Edit {ui('Page path')}. The full address shows below it",
    f"Select {ui('Save')} or {ui('Update')}",
])}
{task("I see \"Changing this address may require a redirect\"", paras=[
    "The page is published, so people and other pages may already link to the old address. Ask your site admin to set up a redirect from the old address." + T("theme"),
])}
{task("A page is missing from a list or menu", paras=[
    f"Check that the page is published, and that its {ui('Parent page')} is the right one." + T("theme"),
])}

<h3 class="ref" id="on-this-page">On this page</h3>
<p>A list of links to the main sections of the current page. Topic pages only.{T("theme")}</p>
{ul([
    "Lists the page's H2 headings. Each heading becomes a link" + T("theme"),
    "Shows when the page has at least 2 H2 headings" + T("theme"),
    "Includes H2 headings inside patterns. Skips headings in accordion panels, tab labels and event dates" + T("theme"),
    "On wide screens, it stays beside the content as you scroll and highlights the section you're reading" + T("theme"),
    "On narrow screens, it's a closed list above the content" + T("theme"),
])}
<p>To make it work well:</p>
{ul([
    "Keep H2 headings short. They become the link text" + T("rec"),
    f'Use H2 only for main sections. See {a("heading-levels", "Heading levels")}' + T("wsg"),
])}
{task("Turn On this page on or off", [
    OPEN_SETTINGS + f", then {ui('Reading navigation')}",
    f"Turn {ui('Show a contents list for this page')} on or off",
])}
{task("A heading is missing from On this page", paras=[
    "The list shows H2 headings only, and skips headings in accordion panels. Check the heading level." + T("theme"),
])}
{task("On this page is not showing", paras=[
    f"The page needs at least 2 H2 headings, and {ui('Show a contents list for this page')} must be on. Guide chapters follow the same rule as other topic pages. Navigation pages never show it, and neither does the first page of a guide." + T("theme"),
])}
{task("A link to a section stopped working", paras=[
    "If a heading has no HTML anchor, the theme makes its section address from the heading text. Changing the text changes the address, so old links stop working." + T("theme"),
    f"To keep the address the same, give the heading an HTML anchor. See {a('link-to-section', 'Link to a section of a page')}.",
])}

<h3 class="ref" id="section-pages">Section pages and Guide contents</h3>
<p>A button in the title area, beside the page information. It opens a list of the other pages in the same part of the site. On guide chapters, it's called Guide contents and shows the chapter number, like "Chapter 3 of 4".{T("theme")}</p>
{table(["Page", "What shows"], [
    ("Guide chapter", "Guide contents. Always on"),
    ("Topic page", f"Section pages. Turn it on or off with {ui('Show section pages')}"),
    ("Navigation page with a parent", f"Section pages. Off to start. Turn on {ui('Show section pages')} to show it"),
    ("Top-level Navigation page, or the first page of a guide", "Not available. The first page of a guide already lists its chapters"),
])}
{ul([
    "The list opens below the title line. On this page stays in the side column" + T("theme"),
    "Section pages starts at the parent page and lists the published pages below it" + T("theme"),
    f'Pages follow their {a("page-location", "position in the section")}' + T("theme"),
    "On narrow screens, the button moves below the page information" + T("theme"),
])}
{task("Turn Section pages on or off", [
    OPEN_SETTINGS + f", then {ui('Reading navigation')}",
    f"Turn {ui('Show section pages')} on or off",
])}

<h3 class="ref" id="guides">Guides</h3>
<p>A guide is a set of pages people read in order, like chapters. The first page lists the chapters. Each chapter gets Previous and next links.{T("theme")}</p>
{ul([
    "Use a guide only when people need to read the pages in order. To let people browse a topic, use a regular Navigation page" + T("theme"),
    "The first page has no contents list, Guide contents or Previous and next links. The first chapter's Previous link goes back to it" + T("theme"),
    "Each chapter shows Guide contents and its chapter number in the title area" + T("theme"),
    "The chapter list uses each chapter's introduction and page icon" + T("theme"),
    f"Turning on {ui('This page starts a guide')} changes the Navigation cards to a chapter list, in reading order. Turning it off brings back the style the page used before" + T("theme"),
])}
{task("Set up a guide", [
    f"Create the first page as a {ui('Navigation page')}",
    f"In {SETUP}, turn on {ui('This page starts a guide')}",
    f"Create each chapter as a {ui('Topic page')}, with the first page as its {ui('Parent page')}",
    f"Use {ui('Position in this section')} to put the chapters in order",
    f"Give each chapter a {ui('Page icon')} and a short introduction",
])}

<h3 class="ref" id="child-page-cards">Navigation cards</h3>
<p>Links on a navigation page to the pages below it. The theme makes them for you from the child pages.{T("theme")}</p>
{ul([
    "Navigation pages make a link for each published child page" + T("theme"),
    "Each one shows the child page's title and " + INTRO + ", plus text links to its own child pages" + T("theme"),
    f'They follow each child page\'s {a("page-location", "position in the section")}' + T("theme"),
    f"In the editor, the links are a block called {ui('Navigation cards')}. Move it to put your content above or below them" + T("theme"),
    "You cannot delete the Navigation cards block. It's locked so a Navigation page always lists its child pages" + T("theme"),
    "Links in the block do not work in the editor. They work on the published page" + T("theme"),
])}
<p>Choose a style in {ui("Navigation cards")}, under {ui("Child-page links")}. {ui("Standard cards")} is the default.{T("theme")}</p>
{table(["Style", "What it shows", "Columns on wide screens"], [
    (ui("Standard cards"), "The title and introduction in a blue area, with child-page links below it", "2"),
    (ui("Plain cards"), f"The title and introduction on white, with child-page links below. Shows the child page's {ui('Page image')} if it has one", "2"),
    (ui("Icon cards"), f"The child page's {ui('Page icon')} beside its title and introduction, on white, with child-page links below", f"2 or 3. Set it in {ui('Columns on wide screens')}"),
    (ui("Compact icon rows"), f"A short row for each child page, with its {ui('Page icon')}, title, introduction and child-page links", "1"),
])}
{ul([
    "Cards in the same row are the same height. Compact icon rows use their natural height" + T("theme"),
    "On narrow screens, all styles stack in one column" + T("theme"),
    f"Guides always use a chapter list, so {ui('Child-page links')} does not show. See {a('guides', 'Guides')}" + T("theme"),
    f"Before you choose Icon cards or Compact icon rows, give each child page a {ui('Page icon')} that fits it. Every page starts with the document icon" + T("theme", "rec"),
])}
<clarity-page-sample file="navigation-style-standard" label="Standard cards" caption="The default. Try Mobile to see the cards stack." />
<clarity-page-sample file="navigation-style-image" label="Plain cards" caption="The grey boxes stand in for each child page's Page image." />
<clarity-page-sample file="navigation-style-icons" label="Icon cards, 3 columns" caption="Each icon is the child page's Page icon." />
<clarity-page-sample file="navigation-style-rows" label="Compact icon rows" caption="One row for each child page." />
{task("Change how the child-page links look", [
    f"Open {ui('Settings')}, then the {PAGE_TAB} tab",
    f"Open {ui('Navigation cards')}. Under {ui('Child-page links')}, choose a style",
    f"For {ui('Icon cards')}, set {ui('Columns on wide screens')} to {ui('2 columns')} or {ui('3 columns')}",
    "Check the preview in the editor, then save the page",
])}
{task("Add an image or icon for a child page", [
    "Edit the child page, not the navigation page",
    f"Open {ui('Settings')}, then the {PAGE_TAB} tab",
    f"For an image, open {ui('Page image (optional)')} and select {ui('Choose image')}. The panel shows only when the parent page uses {ui('Plain cards')}",
    f"For an icon, open {ui('Page icon (optional)')} and pick an icon",
    "Save the child page",
])}
{task("Move the cards", [
    f"Click the Navigation cards in the editor. You can also open {ui('List View')} and select {ui('Navigation cards')}",
    f"Select {ui('Move up')} or {ui('Move down')} in the block toolbar, or drag the block",
])}
<p>If the Navigation cards block is missing from a Navigation page, the cards still show, after the page content. To choose where they go, add the block back:{T("theme")}</p>
{task("Add the Navigation cards block back", [
    f"Open {ui('Settings')}, then the {PAGE_TAB} tab",
    f"Open {ui('Navigation cards')} and select {ui('Restore navigation cards')}. The block is added at the end of the page. Your content stays as it is. The button shows only when the block is missing",
    "Move the block where you want the cards",
])}
{task("A card has no description", paras=[
    f"Add a {INTRO} to that child page." + T("theme"),
])}
{task("A card is missing", paras=[
    f"Check that the child page is published and its {ui('Parent page')} is this navigation page." + T("theme"),
])}
{task("I cannot delete the cards", paras=[
    "That's expected. The block is locked so it cannot be removed. You can still move it. Ask your site admin if the cards really need to come off the page." + T("theme"),
])}
{task("Child-page links is missing", paras=[
    f"That's expected when the page starts a guide. Guides always list their chapters in reading order." + T("theme"),
    f"Turn off {ui('This page starts a guide')} in {SETUP} only if people no longer need to read the pages in order. Saving that change ends the guide. The chapter pages and their content stay." + T("theme"),
])}
{task("Every card shows the same icon", paras=[
    f"The child pages still have the starting document icon. Edit each child page and choose a {ui('Page icon')}." + T("theme"),
])}
{task("Restore navigation cards is greyed out", paras=[
    "Your editing permissions or a locked block on the page stop the theme adding it. Ask your site admin." + T("theme"),
])}

<h3 class="ref" id="related-pages">Related pages</h3>
<p>Links to other pages that may help, which you choose yourself.{T("theme")}</p>
{ul([
    "Cards show below page feedback, just above the footer" + T("theme"),
    f"Each card shows the page's title and {INTRO}. Below that, tags show the page's Written for and Applies to terms, like \"Everyone\" or \"Applies to: BCGEU\"" + T("theme"),
    "Choose those terms carefully on every page. They show on other pages' cards too" + T("rec"),
    "The section is hidden until you choose a page. Unpublished and password-protected pages are left out" + T("theme"),
])}
{task("Add related pages", [
    OPEN_SETTINGS + f", then {ui('Related pages')}",
    f"Select {ui('Add a related page')}",
    "Search for the page, or expand a section to find it. Select its name",
    f"Use {ui('Move up')} and {ui('Move down')} to change the order, or {ui('Remove')} to take one out",
    f"Select {ui('Save')} or {ui('Update')}",
])}

<h3 class="ref" id="site-menu">Site menu</h3>
<p>The main menu in the header at the top of every page. It lists the site's main topics. Selecting a topic opens a panel with its pages, then the pages below those.{T("theme")}</p>
{ul([
    f"The menu builds itself from published pages and their {ui('Parent page')}. You do not add pages to it by hand" + T("theme"),
    f"On narrow screens, it's behind a {ui('Menu')} button" + T("theme"),
    "On wide screens, a topic's panel shows its " + INTRO + T("theme"),
    "Site admins choose the menu's top-level topics and labels in the header" + T("theme"),
    "The header and menu slide out of view when people scroll down the page. They come back as soon as people scroll up a little" + T("theme"),
])}
<p>{ui("Visibility in the site menu")}, in {SETUP}, decides whether a page shows in the menu. You can also set it when you {a("add-page", "create a page")}.{T("theme")}</p>
{ul([
    ui("Show page and subpages") + ": the page and the pages below it show. This is the default",
    ui("Show page only") + ": the page shows, but the pages below it do not",
    ui("Hide page and subpages") + ": neither shows",
])}
<p>Pages below follow their parent's setting. Hidden pages still show in search, breadcrumbs and guide links.{T("theme")}</p>
<p>Hiding a page from the menu does not take it off the site. To retire a page, see {a("retire-a-page", "Retire a page")}.</p>
'''
