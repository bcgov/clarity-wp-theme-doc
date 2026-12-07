"""Editing content and Help: everyday WordPress tasks, outside patterns."""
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


def code(s):
    return f"<code>{s}</code>"


def banner(title):
    return f"<!-- {'=' * 67} -->\n<!-- {title.upper():<67}-->\n<!-- {'=' * 67} -->\n"


CTRL = "Ctrl"
OPTIONS = ui("Options (⋮)")

# ------------------------------------------------------------------ write and format text
write = banner("write and format text") + f'''<h2 class="section" id="write-text">Write and format text</h2>
<p class="lead">Add headings, paragraphs and lists on their own, without a pattern. Use a pattern when you need a set layout, like cards, steps or a notice.</p>

<h3 class="ref" id="blocks-and-patterns">Blocks and patterns</h3>
{table(["Compare", "Block", "Pattern"], [
    ("What it is", "One piece of content, like a paragraph, heading, list or image", "A ready-made group of blocks in a set layout, like cards, steps or a notice"),
    ("Where to find it", f"The {ui('Blocks')} tab in the Block inserter, or type / on an empty line", f"The {ui('Patterns')} tab in the Block inserter. Start with {a('common-patterns', 'Common patterns')}"),
    ("Use it for", "Plain text: paragraphs, headings and lists", "Content that needs a layout or a feature, like tabs or a checklist"),
    ("After you add it", "Edit it in place", "It becomes this page's own copy. Edit it in place. Changes do not affect other pages"),
])}
{ul([
    "A pattern is made of blocks. Select a heading in a card and you have selected a block inside the pattern" + T("theme"),
    "The inserter preview shows example text so you can see the layout. The pattern you insert has empty fields instead. Each one shows a grey prompt, like &quot;Add step instructions,&quot; that says what goes there. The prompts do not show on the public page" + T("theme"),
    "Theme updates can still change how a pattern looks. The content and structure you inserted stay as they are" + T("theme"),
    f"Some blocks are made for this theme, like Steps, Audience tabs and Featured update. They have their own settings in the Block tab. See {a('blocks-you-can-add', 'Blocks you can add')}" + T("theme"),
    f"Patterns depend on their structure. See {a('keep-patterns-working', 'Keep patterns working')}" + T("theme"),
])}

<h3 class="ref" id="add-a-paragraph">Paragraphs</h3>
{task("Add a paragraph", [
    "Click at the end of the paragraph above where you want the new one, then press Enter. On an empty page, click Type / to choose a block",
    "Type your text. Press Enter to start the next paragraph",
    "For a line break inside the same paragraph, like in a mailing address, press Shift+Enter",
])}
{ul([
    "Start a new paragraph for each new idea" + T("rec"),
    "Do not add empty paragraphs to make space. The theme sets the space between blocks" + T("theme"),
])}

<h3 class="ref" id="add-a-heading">Headings</h3>
{task("Add a heading", [
    'On an empty line, type "/heading" and press Enter',
    "Type the heading",
    "In the toolbar, choose the level. The page title is the H1, so main sections use H2 and the sections inside them use H3",
])}
<p>Choose the level by where the section sits in the page, not by how big it looks. The theme sets how each level looks. See {a("heading-levels", "Heading levels")}. To check every heading on the page at once, see {a("check-heading-order", "Check the heading order")}.{T("theme", "wsg")}</p>

<h3 class="ref" id="add-a-list">Lists</h3>
{task("Add a list", [
    'On an empty line, type "- " (a hyphen and a space) for a bulleted list, or "1. " for a numbered list',
    "Type each item and press Enter after it",
    "To finish the list, press Enter on the empty item at the end. You're back in a normal paragraph",
    f"To indent an item under the one above it, select the item, then {ui('Indent')} in the toolbar",
])}
{ul([
    "Use a numbered list when the order matters, like steps. Use bullets when it does not" + T("rec"),
    f"For steps people follow in order, the {a('steps', 'Steps')} pattern may suit better" + T("rec"),
])}

<h3 class="ref" id="change-block-type">Change a block's type</h3>
{task("Turn a paragraph into a heading or list", [
    "Select the paragraph",
    "Select the block icon at the start of the toolbar",
    f"Under {ui('Transform to')}, choose {ui('Heading')} or {ui('List')}",
])}
<p>This works for plain headings, paragraphs and lists. To change how a pattern is laid out, use the pattern's own settings. See {a("switch-layouts", "Switch layouts")}.</p>

<h3 class="ref" id="paste-text">Paste from another document</h3>
{task("Paste without the old formatting", [
    "Copy the text from the other document",
    "Click where the text should go",
    "Press Ctrl+Shift+V. On a Mac, press Cmd+Shift+V in Chrome, Edge or Firefox, or Option+Shift+Cmd+V in Safari",
    "Check the headings, lists and links. Set any that did not come through",
])}
<p>Pasting this way leaves out the fonts, colours and spacing from the other document. The theme's styles apply instead.{T("theme")} Long pasted text may need to be split into separate paragraphs.</p>
<p>A table you paste becomes a Data table. See {a("data-table", "Data table")}.{T("theme")}</p>
'''

# ------------------------------------------------------------------ select, move and copy
select = banner("select move and copy") + f'''<h2 class="section" id="select-move">Select, move and copy</h2>
<p class="lead">Content is made of blocks. Some blocks hold other blocks, like a card that holds a heading and a paragraph. List View shows how they fit together.</p>

<h3 class="ref" id="list-view">See where content sits</h3>
{task("Use List View", [
    f"Select {ui('List View')} at the top left. Some versions call it {ui('Document overview')}",
    "Expand a pattern to see the blocks inside it",
    "Select a name in the list to select that block on the page",
])}
<p>To select a whole pattern, or one item in it, see {a("select-a-pattern", "Select a pattern or its parts")}.</p>

<h3 class="ref" id="add-between">Add content between blocks</h3>
{task("Add a block between two blocks", [
    f"Point at the space between the 2 blocks until a {ui('+')} appears",
    f"Select the {ui('+')}, then choose a block or pattern",
])}
{task("Add content before or after a pattern", [
    f"Click any text in the pattern, then select {ui('Select entire pattern')} in the toolbar. See {a('select-a-pattern', 'Select a pattern or its parts')}",
    f"Open {OPTIONS} in the block toolbar",
    f"Choose {ui('Add before')} or {ui('Add after')}",
    'Type your text, or type "/" to choose a block',
])}
<p>If the new content lands inside a card, step or panel, undo it. Then select the whole pattern and try again. List View shows where it went. If you added a whole pattern there, see {a("nested-pattern", "A pattern ended up inside another pattern")}.</p>

<h3 class="ref" id="move-blocks">Move, duplicate or delete a block</h3>
{task("Move a block", [
    "Select the block",
    f"Select {ui('Move up')} or {ui('Move down')} in the block toolbar. You can also drag it by the handle beside the block icon",
])}
{task("Duplicate or delete a block", [
    "Select the block",
    f"Open {OPTIONS} in the block toolbar",
    f"Choose {ui('Duplicate')} or {ui('Delete')}",
])}
{ul([
    f"Items inside theme patterns, like cards and steps, use the pattern's own buttons. See {a('select-a-pattern', 'Select a pattern or its parts')}" + T("theme"),
    "After duplicating, check the copy's text, links and HTML anchors. Two headings on one page cannot share an anchor" + T("rec"),
])}

<h3 class="ref" id="copy-to-page">Copy a pattern to another page</h3>
{task("Copy a pattern to another page", [
    f"Click any text in the pattern, then select {ui('Select entire pattern')} in the toolbar",
    f"Open {OPTIONS} and choose {ui('Copy')}",
    "Open the other page",
    "Click an empty paragraph that is not inside another pattern",
    "Press Ctrl+V (Cmd+V on a Mac)",
])}
<p>This copies the content and layout only. Set the other page's title, introduction, location and Written for terms separately. See {a("page-settings", "Page settings")}.</p>
'''

# ------------------------------------------------------------------ links and anchors
links = banner("links and anchors") + f'''<h2 class="section" id="links-anchors">Links and anchors</h2>
<p class="lead">Add links to pages, websites and documents. Link to one section of a page with an anchor.</p>

<h3 class="ref" id="add-a-link">Add a link</h3>
{task("Add a link", [
    "Select the words people will click",
    f"Select {ui('Link')} in the toolbar, or press Ctrl+K (Cmd+K on a Mac)",
    "Search for a page on this site by its title, or paste a full web address that starts with https://",
    "Choose the right result, or press Enter",
])}
{ul([
    'Use link text that says where the link goes, like "Apply for education leave." Never use "Click here"' + T("wsg"),
    "Keep links short. A link longer than one line is hard to read" + T("wsg"),
    'If the page needs a sign-in, say so in the link text, like "(BCeID log in required)"' + T("wsg"),
    "Open links in the same tab, unless people need to keep the page open, like when filling in a form" + T("wsg"),
    "Several pages can have similar titles. Check you picked the right one" + T("rec"),
])}
<p>For email addresses and phone numbers, see {a("contact", "Contact and support")}. For documents, see {a("link-a-document", "Link to a document")}.</p>

<h3 class="ref" id="edit-a-link">Change or remove a link</h3>
{task("Change or remove a link", [
    "Click the linked words. A box shows where the link goes",
    f"To change it, select {ui('Edit')} (the pencil), then search or paste the new address",
    f"To remove it, select {ui('Remove link')}. The words stay",
])}
<p>Changing the linked words does not change where the link goes. Check the address too.</p>

<h3 class="ref" id="test-links">Test your links</h3>
<p>Preview the page and select every link. WordPress checks that an address looks right, not that the page exists.{T("rec")}</p>
{task("A web address I pasted turned into a box", paras=[
    "Pasting an address on an empty line can turn it into an embed, like a video player or a preview card.",
    "Press Ctrl+Z (Cmd+Z on a Mac) to undo it. To make a text link, type the link text first, then add the address with Link.",
])}

<h3 class="ref" id="link-to-section">Link to a section of a page</h3>
<p>An anchor link takes people to one heading on a page. Give the heading an HTML anchor, then use that anchor in the link.</p>
{table(["Where", "Example"], [
    (f"Heading, then {ui('Block')} tab, {ui('Advanced')}, {ui('HTML anchor')}", code("apply-online")),
    ("Link from the same page", code("#apply-online")),
    ("Link from another page", f"The page's address, then the anchor: {code('/service-name/#apply-online')}"),
])}
<p>Type the anchor without # in the HTML anchor field. Add the # in the link.</p>
{task("Give a heading an anchor", [
    "Select the heading",
    f"Open {ui('Settings')}, then the {ui('Block')} tab, then {ui('Advanced')}",
    f"Type the anchor in {ui('HTML anchor')}, like apply-online",
    "Save the page",
])}
{ul([
    "Use short names in lowercase, with hyphens between words. Start with a letter" + T("rec"),
    "Use each name only once on a page" + T("rec"),
    "Set the anchor before you share links to the section. The theme keeps it, even if you change the heading text" + T("theme"),
    "Links to a section inside a tab or accordion panel open that tab or panel. Test them on the saved page" + T("theme"),
])}
<p>Every H2 without an anchor gets one from its text, like #section-apply-online. That address changes if the heading text changes. To link to one of these, copy the link from {a("on-this-page", "On this page")} on the published page instead of guessing it.{T("theme")}</p>
'''

# ------------------------------------------------------------------ images, documents and video
media = banner("images documents and video") + f'''<h2 class="section" id="images-documents">Images, documents and video</h2>
<p class="lead">Add images, link to documents and show video. Upload new files, or reuse files already in the Media Library.</p>

<h3 class="ref" id="add-an-image">Add an image</h3>
{task("Add an image", [
    'On an empty line, type "/image" and press Enter',
    f"Choose {ui('Upload')} for a new file, or {ui('Media Library')} for one already on the site",
    f"Open {ui('Settings')}, then the {ui('Block')} tab. Under {ui('Alternative text')}, describe what the image shows",
    f"To add a caption, select {ui('Add caption')} in the toolbar",
])}

<h3 class="ref" id="alt-text">Alternative text and captions</h3>
{ul([
    "Write alternative text that says what the image means on this page, not every detail in it" + T("rec"),
    "Leave the alternative text empty when the image is only decoration" + T("rec"),
    "Use a caption for things everyone should see, like a photo credit. Do not repeat the caption in the alternative text" + T("rec"),
])}

<h3 class="ref" id="replace-an-image">Replace an image</h3>
{task("Replace an image", [
    "Select the image",
    f"Select {ui('Replace')} in the toolbar, then choose an image from the Media Library or upload one",
    f"Check the {ui('Alternative text')}. It may change to the new image's text",
    f"Check the crop on mobile in {ui('Preview')}",
])}
{ul([
    "In a pattern, always use Replace. Deleting the image and adding a new one can break the layout" + T("theme"),
    f"To trim an image, select {ui('Crop')} in the toolbar. In a Cover block, use {ui('Focal point')} in the Block tab to choose what stays in view" + T("rec"),
])}

<h3 class="ref" id="link-a-document">Link to a document</h3>
{task("Link to a PDF", [
    f"In the dashboard, go to {ui('Media')}. Upload the PDF, or find it if it's already there",
    f"Open the file and select {ui('Copy URL to clipboard')}. Note the file size shown beside it",
    f"In the page, select the link text, then {ui('Link')}. Paste the address and press Enter",
    'Add the file type and size to the link text, like "2026 fee schedule (PDF, 94.4KB)"',
    "Preview the page and open the link to check the document",
])}
{ul([
    "Put the file type and size in the link text, with no space between the number and the unit" + T("wsg"),
    "Open documents in the same tab, unless people are likely to print them or fill them in while reading the page" + T("wsg"),
    "Check the document is accessible before you upload it" + T("rec"),
])}
<p>You can also use a File block. Type "/file" on an empty line. It shows the file name and a Download button.</p>

<h3 class="ref" id="replace-media">Replace or delete files</h3>
{ul([
    "Replacing a file in a block changes that block only. Other pages keep using the old file" + T("rec"),
    "Deleting a file from the Media Library removes it at once from every page that uses it. It does not go to the trash" + T("rec"),
    "Before you delete a file, check where it's used, or ask your site admin" + T("rec"),
])}

<h3 class="ref" id="video">Video and audio</h3>
{task("Add a YouTube or Vimeo video", [
    "Copy the video's address from YouTube or Vimeo",
    "In the page, click an empty line and paste the address. It turns into a video player",
    "Check it in Preview",
])}
{ul([
    "Videos with speech need captions. Add a transcript where people need the information in text" + T("rec"),
    "Use your team's approved video channel. Upload video files only if your team allows it" + T("rec"),
])}
'''

# ------------------------------------------------------------------ find and manage pages
pages = banner("find and manage pages") + f'''<h2 class="section" id="find-pages">Find, edit and manage pages</h2>
<p class="lead">Find a page and open it to edit. Make quick changes from the Pages list, and retire pages you no longer need.</p>

<h3 class="ref" id="find-a-page">Find a page</h3>
{task("Find a page", [
    f"In the dashboard, go to {ui('Pages')}",
    f"Type part of the title in the search box, then select {ui('Search Pages')}",
    f"To narrow the list, select {ui('Published')}, {ui('Drafts')} or {ui('Trash')} above it",
    f"Point at the title and select {ui('Edit')}",
])}
<p>Child pages show under their parent, with a dash before the title. Pages with similar titles can be in different sections, so check the parent before you edit.</p>
{task("Edit a page from the live site", [
    "Sign in to WordPress",
    "Go to the page on the site",
    f"Select {ui('Edit Page')} in the black bar at the top of the screen",
])}

<h3 class="ref" id="quick-edit">Quick Edit</h3>
<p>Quick Edit changes a few page details from the Pages list, without opening the editor.</p>
{task("Use Quick Edit", [
    f"In the dashboard, go to {ui('Pages')}",
    f"Point at the page title and select {ui('Quick Edit')}",
    f"Change the {ui('Title')} or {ui('Status')}",
    f"Select {ui('Update')}",
])}
{ul([
    f"Use Quick Edit for the title and status only" + T("rec"),
    f"Change {ui('Slug')}, {ui('Parent')} and {ui('Order')} in the editor's {ui('Page setup')} instead. It warns you when a change affects the page address. See {a('page-location', 'Where a page sits')}" + T("theme"),
    f"Do not change {ui('Template')} in Quick Edit. Use {ui('Page purpose')} in {ui('Page setup')}. It changes more than the template" + T("theme"),
])}

<h3 class="ref" id="where-pages-sit">Page addresses</h3>
<p>The parent page sets where a page sits in the site, and its address. To create a page or move one, see {a("add-page", "Create a page")} and {a("page-location", "Where a page sits")}.{T("theme")}</p>
<p>Changing the parent or path of a published page changes its address. Old links to it stop working. Ask your site admin about a redirect first.{T("rec")}</p>

<h3 class="ref" id="retire-a-page">Retire a page</h3>
{table(["To do this", "What happens", "How"], [
    ("Hide it from the site menu", "The page stays public. Anyone with the link can still open it", f"{ui('Visibility in the site menu')}. See {a('site-menu', 'Site menu')}"),
    ("Switch it to draft", "The page comes off the public site. Editors can still open it", f"Select {ui('Status')} in the Page tab, then {ui('Draft')}"),
    ("Make it private", "Only signed-in site admins and editors can see it", f"Select {ui('Status')}, then {ui('Private')}"),
    ("Move it to the trash", "The page comes off the site. You can restore it from the trash until it's emptied", f"Select {ui('Move to trash')} in the Page tab"),
])}
{ul([
    "Hiding a page from the menu does not make it private" + T("theme"),
    "Before you retire a page, check which pages link to it and decide where people should go instead" + T("rec"),
    "Ask your site admin before you retire a page that has child pages, or one that needs a redirect" + T("rec"),
])}
{task("Restore a page from the trash", [
    f"In the dashboard, go to {ui('Pages')}, then select {ui('Trash')}",
    f"Point at the page and select {ui('Restore')}",
    "Open the page and check its status. It comes back as a draft",
])}
'''

# ------------------------------------------------------------------ save, preview and publish
publish = banner("save preview and publish") + f'''<h2 class="section" id="save-publish">Save, preview and publish</h2>
<p class="lead">Check the page's status before you save. Saving a draft keeps it off the public site. On a published page, saving makes your changes live right away.</p>
<p>Your site does not use a review workflow. Follow your team's process for who checks a page before it goes live.</p>

<h3 class="ref" id="save-draft">Save a draft</h3>
{task("Save a draft", [
    f"Select {ui('Save draft')} at the top right",
    "Save again before you leave the page. WordPress saves now and then on its own, but do not count on it",
])}

<h3 class="ref" id="preview">Preview a page</h3>
{task("Preview a page", [
    f"Select {ui('Preview')}, the screen icon beside {ui('Save draft')}",
    f"Choose {ui('Desktop')}, {ui('Tablet')} or {ui('Mobile')} to see that size in the editor",
    f"For the full page with the header and menus, choose {ui('Preview in new tab')}",
    "Go back to the editor tab to make changes",
])}
<p>Preview links only open for people signed in to WordPress who can edit the page. Use your team's usual way to share work for review.</p>

<h3 class="ref" id="publish-a-page">Publish a page</h3>
{task("Publish a page", [
    f"Check the {a('before-you-publish', 'Before you publish')} list",
    f"Select {ui('Publish')} at the top right",
    f"Check the settings in the panel that opens, then select {ui('Publish')} again",
    f"Select {ui('View Page')} and check the published page",
])}
{task("Publish later", [
    f"In the Page tab, select the date beside {ui('Publish')}. It says {ui('Immediately')} until you change it",
    "Choose the date and time",
    f"Select {ui('Schedule')}, then confirm",
])}
<p>If you see {ui("Submit for Review")} instead of Publish, your role cannot publish. A site admin reviews and publishes the page.</p>

<h3 class="ref" id="change-published">Change a published page</h3>
{task("Change a published page", [
    "Make your changes",
    f"Check them with {ui('Preview in new tab')}",
    f"Select {ui('Save')} at the top right. Some versions say {ui('Update')}. The changes are live right away",
])}
{ul([
    "For big changes, build them in a new draft page first. Copy the content over when it's ready" + T("rec"),
    f"To go back to an earlier version, see {a('earlier-version', 'I need an earlier version')}" + T("rec"),
])}
'''

# ------------------------------------------------------------------ troubleshooting and help
help_ = banner("troubleshooting and help") + f'''<h2 class="section" id="troubleshooting">Troubleshooting and help</h2>
<p class="lead">Fixes for common problems in the editor, and how to get help.</p>

<h3 class="ref" id="editor-problems">Editor problems</h3>
{task("A red exclamation mark shows beside a block", paras=[
    f'The theme found a skipped heading level or a link that goes to "#". Point at the mark to read what it found. See {a("editing-suggestions", "Red exclamation marks")}.' + T("theme"),
])}
{task("I cannot find the settings", paras=[
    f"Select {ui('Settings')}, the square icon at the top right, to open the sidebar. Use the {ui('Page')} tab for the whole page and the {ui('Block')} tab for what you selected.",
    f"For a theme pattern, select {ui('Component settings')} in the toolbar. Check what you selected in {ui('List View')}.{T('theme')}",
    f"If the toolbars are hidden, you may be in distraction free mode. Open {OPTIONS} at the top right and turn off {ui('Distraction free')}.",
])}
{task("Someone else is editing this page", paras=[
    "WordPress shows a message when another editor has the page open. Contact them before you go further.",
    f"Selecting {ui('Take over')} stops their editing, and they may lose unsaved work.",
])}
{task("I do not know how to use or edit a pattern", paras=[
    f"This guide walks you through how to edit each pattern. <strong>{a('pattern-finder', 'Find the pattern instructions')}</strong> to learn what you can modify on a pattern, and how to make those changes.",
])}
{task("New content landed inside a card or panel", paras=[
    f"Undo it with Ctrl+Z (Cmd+Z on a Mac). Then see {a('add-between', 'Add content between blocks')}.",
])}
<h4 id="nested-pattern">A pattern ended up inside another pattern</h4>
<p>This can happen when you add a pattern while text inside another pattern is selected. Check {ui("List View")}: the inner pattern shows indented under the outer one.</p>
{task("Move a pattern out of another pattern", [
    f"Click any text in the inner pattern, then select {ui('Select entire pattern')} in the toolbar. This selects only the inner pattern" + T("theme"),
    f"Drag it out by the handle in the toolbar, to a spot above or below the outer pattern. Watch for the blue line that shows where it will land",
    f"Check {ui('List View')}. The pattern should now line up with the outer pattern, not sit under it",
], paras=[
    f"{ui('Move up')} and {ui('Move down')} do not work here. They only move the pattern around inside the outer pattern.",
    f"If dragging is hard, delete the inner pattern instead. Then select the outer pattern, open {OPTIONS}, choose {ui('Add after')}, and add the pattern again. See {a('add-between', 'Add content between blocks')}.",
])}
{task("A block says it has unexpected or invalid content", paras=[
    "Copy the block's text somewhere safe first, and note the exact message.",
    f"Then try {ui('Attempt recovery')}. If that does not fix it, ask your site admin. For theme patterns, see {a('pattern-fixes', 'Keep patterns working')}.",
])}

<h3 class="ref" id="saving-problems">Saving and publishing problems</h3>
{task("My changes are not showing on the live page", paras=[
    "Check that you saved, and that the page is published, not a draft. Check you're looking at the right page.",
    "Press Ctrl+F5 to reload. If the old content still shows, send your site admin the page address and what should have changed.",
])}
{task("The page will not save", paras=[
    "Keep the editor open. Do not refresh or sign out yet.",
    "Copy your new content somewhere safe, and note the error message. Check your internet connection, then try again.",
    "If it still fails, contact your site admin.",
])}
<h4 id="earlier-version">I need an earlier version</h4>
<p>See {a("pattern-fixes", "I need an earlier version of the page")}. Restoring brings back the title, content and Short introduction. Other page settings, like the parent page, Related pages or Written for terms, may not match the version you restored. Check them afterwards.{T("theme")}</p>

<h3 class="ref" id="get-help">Get help</h3>
<p>Contact your site admin. They can help with:</p>
{ul([
    "Content and publishing questions",
    "New Written for and Applies to terms",
    "Permissions and access",
    "Redirects and retired pages",
    "Technical errors",
])}
<p>Include:</p>
{ul([
    "The page address",
    "What you were trying to do",
    "What happened, and the exact error message",
    "A screenshot, if it helps",
])}
'''

EDITING = write + select + links + media + pages + publish
HELP = help_
EDIT_IDS = ["write-text", "select-move", "links-anchors", "images-documents", "find-pages", "save-publish"]
HELP_IDS = ["troubleshooting"]
