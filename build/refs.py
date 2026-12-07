from snippets import *
import pageparts
import devs
import editing
import intro

T = tags
TRACKER = '<a href="https://claude.ai/artifact/PkfhWfF6god6bbortkL6kr" target="_blank" rel="noopener">question tracker</a>'


def ul(items, cls="rules"):
    return f'<ul class="{cls}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def table(headers, rows, cls="change"):
    th = "".join(f'<th scope="col">{h}</th>' for h in headers)
    body = "".join("<tr>" + f'<th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows)
    return f'<div class="table-wrap"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def banner(title):
    return f"<!-- {'=' * 67} -->\n<!-- {title.upper():<67}-->\n<!-- {'=' * 67} -->\n"


# ------------------------------------------------------------ EDITOR BASICS
LEGEND = [
    ("Block inserter (+)", "Adds blocks and patterns. Patterns are on the <span class=\"ui\">Patterns</span> tab. <span class=\"ui\">Common patterns</span>, just below All, holds 10 everyday patterns", "Top left"),
    ("Undo", "Takes back your last change. You can also press Ctrl+Z (Cmd+Z on a Mac)", "Top left"),
    ("List View", "Shows every block on the page in order, by name. Some versions call it Document overview", "Top left"),
    ("Preview", "Shows the page as people will see it. Choose Desktop, Tablet or Mobile", "Top right"),
    ("Settings", "Opens the sidebar. The <span class=\"ui\">Page</span> tab is for the whole page, including the theme's page settings. See <a href=\"#page-settings\">Page settings</a>. The <span class=\"ui\">Block</span> tab is for what you selected", "Top right"),
    ("Select parent block", "Selects the block that holds the one you clicked. Use it to step out from a heading to its card, then to the whole pattern", "First button on the block toolbar"),
    ("Item actions" + T("theme"), "Moves, duplicates or removes one item in a pattern, like a card, tile, row or column", "Block toolbar, while you work in an item"),
    ("Item buttons" + T("theme"), "<span class=\"ui\">Move up</span>, <span class=\"ui\">Move down</span>, <span class=\"ui\">Duplicate</span> and <span class=\"ui\">Remove…</span> for steps, tabs, accordion panels, sections and agenda items", "At the bottom of the item, while you're working in it"),
    ("Options (⋮)", "More actions for the selected block, like Duplicate and Delete", "Last button on the block toolbar"),
    ("Add buttons" + T("theme"), "Add a new item to a pattern, like Add card, Add step or Add tab. While you work in a card, row or column, it also shows Move up, Move down, Duplicate and Remove…", "Below the last item in the pattern"),
    ("Component settings" + T("theme"), "Selects the part of a pattern that has the settings, like Steps or Pattern layout, and opens the Block tab. On narrow screens it shows as a sliders icon", "Block toolbar, when any text in a theme pattern is selected"),
    ("Select entire pattern" + T("theme"), "Selects the whole pattern, including its section heading, so you can move, copy or delete it. It shows as an icon. Point at it to see its name", "Block toolbar, beside Component settings. It's hidden when the whole pattern is already selected"),
    ("Pattern layout" + T("theme"), "Layout settings for some patterns, like Columns or Layout", "Settings, Block tab, after Component settings"),
    ("Heading level" + T("theme"), "Sets the level of headings the toolbar cannot change: tab labels, event dates and featured update titles", "Settings, Block tab, with the tab, date or update selected"),
    ("Links" + T("theme"), "A short note on how links work in some card and link patterns. It only shows in the editor", "Settings, Block tab, with a card, tile, row or link list selected"),
    ("Advanced", "Technical settings, including HTML anchor and Additional CSS class(es). Do not change the CSS classes in patterns", "Settings, Block tab, at the bottom"),
]

editor = banner("editor basics") + f'''<h2 class="section" id="editor-basics">Editor basics</h2>
<p class="lead">The parts of the WordPress editor this guide refers to. Where they sit can vary a little between WordPress versions.</p>
<p>For step-by-step tasks, see <a href="#write-text">Write and format text</a>, <a href="#select-move">Select, move and copy</a>, and <a href="#links-anchors">Links and anchors</a>.</p>
{table(["Name", "What it does", "Where to find it"], LEGEND, cls="change ref-table")}

<p>For how blocks and patterns differ, see <a href="#blocks-and-patterns">Blocks and patterns</a>.</p>

<h3 class="ref" id="blocks-you-can-add">Blocks you can add</h3>
<p>The theme limits which blocks you can add to pages, so the inserter is shorter. This is a trial.{T("theme")}</p>
{table(["Kind", "Blocks"], [
    ("Everyday content", "Paragraph, Heading, List, Quote, Image, Gallery, Cover, Audio, Video, File, Buttons, Separator, Footnotes, Search"),
    ("Tables and panels", "Data table and Accordion panel. For several panels with Expand all, use the <a href=\"#accordions\">Accordion: group</a> pattern"),
    ("Layout", "Group, Row, Stack, Grid and Columns"),
    ("Theme blocks", "Steps, Resource tabs, Audience tabs, Content sections, Featured update, Event agenda and Component icon"),
    ("Embeds", "Embed, YouTube, Vimeo and WordPress"),
    ("Site admins only", "Custom HTML, Shortcode, Code, Preformatted, Math and Classic"),
], cls="change ref-table")}
{ul([
    "You cannot add some WordPress blocks, like Media &amp; Text, Pullquote, Spacer and Page Break" + T("theme"),
    'Instead of Media &amp; Text, use <a href="#intro-image">Introduction: image and text</a>' + T("theme"),
    "Patterns still work. They can use blocks you cannot add on their own" + T("theme"),
])}

<h3 class="ref" id="select-a-pattern">Select a pattern or its parts</h3>
{task("Change a pattern's settings", [
    "Click any text in the pattern",
    f"Select {ui('Component settings')} in the toolbar",
    "The settings open in the Block tab on the right",
], paras=[f"On narrow screens, {ui('Component settings')} shows as a sliders icon. Point at it, or move to it with the keyboard, to see its name." + T("theme")])}
{task("Select a whole pattern", [
    "Click any text in the pattern",
    f"Select {ui('Select entire pattern')} in the toolbar. It's the icon beside {ui('Component settings')}. Point at it, or move to it with the keyboard, to see its name",
    f"The whole pattern is selected, including its section heading. You can also find the pattern by name in {ui('List View')}",
], paras=[
    f"Once the whole pattern is selected, {ui('Select entire pattern')} is hidden. That's expected." + T("theme"),
    f"If a pattern sits inside another pattern, the button selects the pattern you clicked in, not the outer one. To select the outer pattern, click text that belongs only to it, or select it by name in {ui('List View')}. See <a href=\"#nested-pattern\">A pattern ended up inside another pattern</a>." + T("theme"),
])}
{task("Select one item in a pattern", [
    "Click the item's heading or text",
    f"Select {ui('Select parent block')} on the block toolbar until the whole item is outlined",
    f"To move, duplicate or remove the item, you do not need to select all of it. See each pattern's How to section",
])}

<h3 class="ref" id="editing-suggestions">Red exclamation marks</h3>
<p>A small red exclamation mark beside a block is an editing suggestion from the theme. It shows in the editor only.{T("theme")}</p>
{table(["What it flags", "What to do"], [
    ("A heading that skips a level, like an H4 straight after an H2", '<a href="#change-heading-level">Change the heading level</a> so no level is skipped'),
    ('A link that goes to "#" and nowhere else', 'Add the real destination. A link to a named section, like "#eligibility," is fine. See <a href="#links-anchors">Links and anchors</a>'),
    ('A Featured update that links to "#"', f"Select the update, then add its destination in {ui('Component settings')}"),
])}
{ul([
    "Point at the mark, or move to it with the keyboard, to read what it found. Press Escape to close the explanation" + T("theme"),
    "The mark goes away when you fix the problem" + T("theme"),
    "It does not stop you saving or publishing. It never shows on the public page" + T("theme"),
    f'It does not check everything. Still go through <a href="#before-you-publish">Before you publish</a>' + T("theme"),
])}

<h3 class="ref" id="shortcuts">Useful shortcuts</h3>
{table(["To do this", "Press"], [
    ("Undo", "Ctrl+Z (Cmd+Z on a Mac)"),
    ("Redo", "Ctrl+Shift+Z (Cmd+Shift+Z on a Mac)"),
    ("Add a link", "Ctrl+K (Cmd+K on a Mac)"),
    ("Add a block by name", 'Type "/" on an empty line, then the block name, like "/heading"'),
    ("Start a bulleted list", 'Type "- " on an empty line'),
    ("Start a numbered list", 'Type "1. " on an empty line'),
], cls="change ref-table")}
'''

# ------------------------------------------------------------ KEEP PATTERNS WORKING
keep = banner("keep patterns working") + f'''<h2 class="section" id="keep-patterns-working">Keep patterns working</h2>
<p class="lead">Patterns depend on their structure. A small change in the wrong place can break their layout or settings.</p>
<div class="usage">
  <div class="yes"><h5>Do</h5><ul>
    <li>Change text, links, icons and images inside a pattern</li>
    <li>Use the pattern's own buttons, like {ui("Add card")}, {ui("Item actions")} or {ui("Move up")}, to add, move or remove items{T("theme")}</li>
    <li>Use {ui("Pattern layout")} and other Block tab settings to change the layout{T("theme")}</li>
    <li>Check the page in {ui("Preview")} on desktop and mobile{T("rec")}</li>
  </ul></div>
  <div class="no"><h5>Do not</h5><ul>
    <li>Ungroup a pattern or delete its outer group. Its layout settings and add buttons stop working{T("theme")}</li>
    <li>Edit {ui("Additional CSS class(es)")} in the Advanced settings. The theme uses those classes to style the pattern{T("theme")}</li>
    <li>Drag an item out of its pattern or into another one{T("theme")}</li>
    <li>Change colours, fonts or spacing on pattern parts. Your styles override the theme's{T("theme")}</li>
    <li>Pick a heading level to change its size. See <a href="#heading-levels">Heading levels</a>{T("wsg")}</li>
    <li>Publish with empty fields, placeholder images or empty links{T("theme")}</li>
  </ul></div>
</div>

<h3 class="ref" id="before-you-publish">Before you publish</h3>
<ul class="checklist-ref">
  <li>The page title, Short introduction and location are right</li>
  <li>Written for and Applies to terms are right</li>
  <li>No empty fields remain, including in copied content</li>
  <li>Every card, tile, row and task link goes somewhere</li>
  <li>Placeholder images are replaced, with alternative text where the image adds meaning</li>
  <li>No <a href="#editing-suggestions">red exclamation marks</a> are left in the editor</li>
  <li>Heading levels follow the page structure. Check them in the <a href="#check-heading-order">Outline</a></li>
  <li>There is no more than one callout or notice on a screen</li>
  <li>Notices have a plan for when they come down</li>
  <li>Every link and document opens the right place. Document links show the file type and size</li>
  <li>HTML anchors are unique on the page, and links to them work</li>
  <li>Images have alternative text where they add meaning. Videos with speech have captions</li>
  <li>Data tables have a title</li>
  <li>Related pages and the site menu show what you expect</li>
  <li>The page looks right in {ui("Preview")} on desktop and mobile</li>
  <li>Your team's content review is done</li>
</ul>
<p>To publish, see <a href="#save-publish">Save, preview and publish</a>. For other problems, see <a href="#troubleshooting">Troubleshooting and help</a>.</p>

<h3 class="ref" id="pattern-fixes">Fixes</h3>
{task("A pattern lost its layout or buttons", paras=[
    "Press Ctrl+Z (Cmd+Z on a Mac) to undo the last change.",
    "If that does not work, insert a fresh copy of the pattern, move your content into it, then delete the broken one.",
])}
{task("I need an earlier version of the page", [
    f"Open {ui('Settings')}, then the {ui('Page')} tab",
    f"Select {ui('Revisions')}. The screen you see depends on your WordPress version",
    f"Move through the saved versions with the slider, find the one you want, then select {ui('Restore')} or {ui('Restore This Revision')}",
    "Check the page settings afterwards, like the parent page, Related pages and Written for terms. Restoring is meant for the title and content",
])}
{task("Pattern layout or the add button is missing", paras=[
    f"You have a heading or paragraph selected. Select {ui('Component settings')} in the toolbar instead." + T("theme"),
])}
{task("An item will not move where I want it", paras=[
    f"Use the pattern's own {ui('Move up')} and {ui('Move down')} buttons. For cards, tiles, rows and columns, they show beside the Add button below the last item. For steps, tabs, accordion panels and sections, they show at the bottom of each item. Each pattern's How to section says which. Items cannot move between patterns." + T("theme"),
])}
'''

# ------------------------------------------------------------ HEADING LEVELS
headings = banner("heading levels") + f'''<h2 class="section" id="heading-levels">Heading levels</h2>
<p class="lead">Headings show how a page is organized. People who use screen readers move around the page by heading, so the levels need to be right.{T("wsg")}</p>

<h3 class="ref" id="heading-rules">Rules</h3>
{ul([
    "The page title is the H1. The theme adds it, so do not add another" + T("theme"),
    "Use H2 for main sections, H3 under an H2, and H4 under an H3" + T("wsg"),
    "Avoid H5 and H6" + T("wsg"),
    "Never skip a level" + T("wsg"),
    "Give sections that sit side by side the same level. Two H3 sections under one H2 are both H3" + T("wsg"),
    "Choose the level by the page structure, not by how big it looks" + T("rec"),
    "Make headings specific but brief: \"Apply for a fishing licence,\" not \"Apply\"" + T("wsg"),
    "Use sentence case. Do not end a heading with punctuation unless it is a question" + T("wsg"),
    "Do not bold, italicize or underline headings" + T("wsg"),
])}

<h3 class="ref" id="headings-in-patterns">Headings in patterns</h3>
<p>Many patterns start with an H2 section heading and an H3 heading for each item. Change them to fit where you put the pattern.{T("rec")}</p>
{table(["Where you put the pattern", "The pattern's section heading", "Item headings"], [
    ("As a new main section", "Keep it as H2", "H3"),
    ("Inside an H2 section", "Delete it, or change it to H3", "H3 if you deleted it, H4 if you kept it as H3"),
    ("Inside an H3 section", "Delete it", "H4"),
], cls="change ref-table")}
<p>Box patterns, like callouts, notices and cards, start with an H3. Set it one level below the heading of the section the box sits in.{T("rec")}</p>
<p>Tab labels, resource tab names, event dates and featured update titles also start at H3. Change them with the {ui("Heading level")} setting, not the toolbar.{T("theme")}</p>

<h3 class="ref" id="how-headings-look">How the theme shows headings</h3>
{ul([
    "H2 headings in the main content are large, with a short gold line above" + T("theme"),
    "Headings inside cards, panels, boxes and coloured groups have no gold line" + T("theme"),
    "H3 and lower headings have no gold line" + T("theme"),
    "In regular content, each level is a step smaller: H2, then H3, then H4" + T("theme"),
    "In boxes and cards, the first heading keeps the box's heading size at any level. Changing its level does not change how it looks" + T("theme"),
    '<a href="#on-this-page">On this page</a> lists H2 headings only. It skips headings inside accordion panels, tab labels and event dates' + T("theme"),
])}

<h3 class="ref" id="check-heading-order">Check the heading order</h3>
<p>The Outline shows every heading on the page in order, so you can check the levels at once.</p>
{task("Check the heading order with the Outline", [
    f"Select {ui('List View')} at the top left. Some versions call it {ui('Document overview')}",
    f"Select the {ui('Outline')} tab",
    "Check that each heading is indented under the one it belongs to, and that no level is skipped. WordPress marks skipped levels",
    "Select a heading in the Outline to go to it, then change its level in the toolbar",
])}
{ul([
    "The Outline lists heading blocks only. Tab labels, resource tab names, event dates and featured update titles use the Heading level setting, so they do not show. Check those by hand" + T("theme"),
    'Accordion panel titles are not headings, so they do not show either. <a href="#on-this-page">On this page</a> skips them too' + T("theme"),
    'The theme also puts a <a href="#editing-suggestions">red exclamation mark</a> beside a heading that skips a level, right in the page' + T("theme"),
])}

<h3 class="ref" id="change-heading-level">How to change a heading level</h3>
<p>To add a new heading, see <a href="#add-a-heading">Add a heading</a>. To link to a heading, see <a href="#link-to-section">Link to a section of a page</a>.</p>
{task("Change a heading level", [
    "Select the heading",
    "In the toolbar, select the heading level button",
    "Choose the level that fits the page structure",
])}

<h3 class="ref" id="heading-fixes">Fixes</h3>
{task("A heading looks too big or too small", paras=[
    "Check the level first. It should be one level below the heading of the section it belongs to. Sections side by side use the same level.",
    "If the level is right, leave it. Do not pick a level for its size." + T("wsg"),
])}
{task("I cannot change a tab, date or update heading in the toolbar", paras=[
    f"These headings use the {ui('Heading level')} setting. Select the tab, date or update, open {ui('Settings')}, then the {ui('Block')} tab." + T("theme"),
])}
{task("The gold line is missing above my heading", paras=[
    "The line only shows above H2 headings in the main content. It does not show inside cards, panels or boxes." + T("theme"),
])}
{task("I want to remove the gold line", paras=[
    "You cannot turn it off. It marks every H2 section heading in the main content." + T("theme"),
])}
{task("A heading is missing from On this page", paras=[
    'The list shows H2 headings only, and skips headings inside accordion panels. See <a href="#on-this-page">On this page</a>.' + T("theme"),
])}
'''

REFS = intro.ABOUT + editing.EDITING + editor + pageparts.pageparts + keep + headings + editing.HELP + devs.developers
