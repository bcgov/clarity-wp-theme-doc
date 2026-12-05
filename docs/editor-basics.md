# Editor basics

The parts of the WordPress editor this guide refers to. Where they sit can vary a little between WordPress versions.

For step-by-step tasks, see [Write and format text](./write-text.md), [Select, move and copy](./select-move.md), and [Links and anchors](./links-anchors.md).

<div class="table-wrap"><table class="change ref-table"><thead><tr><th scope="col">Name</th><th scope="col">What it does</th><th scope="col">Where to find it</th></tr></thead><tbody><tr><th scope="row">Block inserter (+)</th><td>Adds blocks and patterns. Patterns are on the <span class="ui">Patterns</span> tab. <span class="ui">Common patterns</span>, just below All, holds 10 everyday patterns</td><td>Top left</td></tr><tr><th scope="row">Undo</th><td>Takes back your last change. You can also press Ctrl+Z (Cmd+Z on a Mac)</td><td>Top left</td></tr><tr><th scope="row">List View</th><td>Shows every block on the page in order, by name. Some versions call it Document overview</td><td>Top left</td></tr><tr><th scope="row">Preview</th><td>Shows the page as people will see it. Choose Desktop, Tablet or Mobile</td><td>Top right</td></tr><tr><th scope="row">Settings</th><td>Opens the sidebar. The <span class="ui">Page</span> tab is for the whole page, including the theme's page settings. See <a href="./page-parts.html#page-settings">Page settings</a>. The <span class="ui">Block</span> tab is for what you selected</td><td>Top right</td></tr><tr><th scope="row">Select parent block</th><td>Selects the block that holds the one you clicked. Use it to step out from a heading to its card, then to the whole pattern</td><td>First button on the block toolbar</td></tr><tr><th scope="row">Item actions <span class="src src-theme">Theme</span></th><td>Moves, duplicates or removes one item in a pattern, like a card, tile, row or column</td><td>Block toolbar, while you work in an item</td></tr><tr><th scope="row">Item buttons <span class="src src-theme">Theme</span></th><td><span class="ui">Move up</span>, <span class="ui">Move down</span>, <span class="ui">Duplicate</span> and <span class="ui">Remove…</span> for steps, tabs, accordion panels, sections and agenda items</td><td>At the bottom of the item, while you're working in it</td></tr><tr><th scope="row">Options (⋮)</th><td>More actions for the selected block, like Duplicate and Delete</td><td>Last button on the block toolbar</td></tr><tr><th scope="row">Add buttons <span class="src src-theme">Theme</span></th><td>Add a new item to a pattern, like Add card, Add step or Add tab. While you work in a card, row or column, it also shows Move up, Move down, Duplicate and Remove…</td><td>Below the last item in the pattern</td></tr><tr><th scope="row">Component settings <span class="src src-theme">Theme</span></th><td>Selects the part of a pattern that has the settings, like Steps or Pattern layout, and opens the Block tab. On narrow screens it shows as a sliders icon</td><td>Block toolbar, when any text in a theme pattern is selected</td></tr><tr><th scope="row">Select entire pattern <span class="src src-theme">Theme</span></th><td>Selects the whole pattern, including its section heading, so you can move, copy or delete it. It shows as an icon. Point at it to see its name</td><td>Block toolbar, beside Component settings. It's hidden when the whole pattern is already selected</td></tr><tr><th scope="row">Pattern layout <span class="src src-theme">Theme</span></th><td>Layout settings for some patterns, like Columns or Layout</td><td>Settings, Block tab, after Component settings</td></tr><tr><th scope="row">Heading level <span class="src src-theme">Theme</span></th><td>Sets the level of headings the toolbar cannot change: tab labels, event dates and featured update titles</td><td>Settings, Block tab, with the tab, date or update selected</td></tr><tr><th scope="row">Links <span class="src src-theme">Theme</span></th><td>A short note on how links work in some card and link patterns. It only shows in the editor</td><td>Settings, Block tab, with a card, tile, row or link list selected</td></tr><tr><th scope="row">Advanced</th><td>Technical settings, including HTML anchor and Additional CSS class(es). Do not change the CSS classes in patterns</td><td>Settings, Block tab, at the bottom</td></tr></tbody></table></div>

For how blocks and patterns differ, see [Blocks and patterns](./write-text.md#blocks-and-patterns).

## Blocks you can add {#blocks-you-can-add}

The theme limits which blocks you can add to pages, so the inserter is shorter. This is a trial. Blocks already on a page keep working. <span class="src src-theme">Theme</span>

<div class="table-wrap"><table class="change ref-table"><thead><tr><th scope="col">Kind</th><th scope="col">Blocks</th></tr></thead><tbody><tr><th scope="row">Everyday content</th><td>Paragraph, Heading, List, Quote, Image, Gallery, Cover, Audio, Video, File, Buttons, Separator, Footnotes, Search</td></tr><tr><th scope="row">Tables and panels</th><td><a href="./comparisons-and-tables.html#data-table">Data table</a> and Accordion panel. For several panels with Expand all, use the <a href="./tabs-and-accordions.html#accordions">Accordion: group</a> pattern</td></tr><tr><th scope="row">Layout</th><td>Group, Row, Stack, Grid and Columns</td></tr><tr><th scope="row">Theme blocks</th><td>Steps, Resource tabs, <a href="./tabs-and-accordions.html#audience-tabs">Audience tabs</a>, Content sections, <a href="./news-and-events.html#featured-update">Featured update</a>, <a href="./news-and-events.html#event-agenda">Event agenda</a> and Component icon</td></tr><tr><th scope="row">Embeds</th><td>Embed, YouTube, Vimeo and WordPress</td></tr><tr><th scope="row">Site admins only</th><td>Custom HTML, Shortcode, Code, Preformatted, Math and Classic</td></tr></tbody></table></div>

- You cannot add some WordPress blocks to new content, like Media & Text, Pullquote, Spacer and Page Break <span class="src src-theme">Theme</span>
- Instead of Media & Text, use [Introduction: image and text](./images-and-introductions.md#intro-image) <span class="src src-theme">Theme</span>
- Patterns still work. They can use blocks you cannot add on their own <span class="src src-theme">Theme</span>

## Select a pattern or its parts {#select-a-pattern}

::: details Change a pattern's settings
1. Click any text in the pattern
2. Select **Component settings** in the toolbar
3. The settings open in the Block tab on the right

On narrow screens, **Component settings** shows as a sliders icon. Point at it, or move to it with the keyboard, to see its name. <span class="src src-theme">Theme</span>
:::

::: details Select a whole pattern
1. Click any text in the pattern
2. Select **Select entire pattern** in the toolbar. It's the icon beside **Component settings**. Point at it, or move to it with the keyboard, to see its name
3. The whole pattern is selected, including its section heading. You can also find the pattern by name in **List View**

Once the whole pattern is selected, **Select entire pattern** is hidden. That's expected. <span class="src src-theme">Theme</span>

If a pattern sits inside another pattern, the button selects the pattern you clicked in, not the outer one. To select the outer pattern, click text that belongs only to it, or select it by name in **List View**. See [A pattern ended up inside another pattern](./troubleshooting.md#nested-pattern). <span class="src src-theme">Theme</span>
:::

::: details Select one item in a pattern
1. Click the item's heading or text
2. Select **Select parent block** on the block toolbar until the whole item is outlined
3. To move, duplicate or remove the item, you do not need to select all of it. See each pattern's How to section
:::

## Red exclamation marks {#editing-suggestions}

A small red exclamation mark beside a block is an editing suggestion from the theme. It shows in the editor only. <span class="src src-theme">Theme</span>

<div class="table-wrap"><table class="change"><thead><tr><th scope="col">What it flags</th><th scope="col">What to do</th></tr></thead><tbody><tr><th scope="row">A heading that skips a level, like an H4 straight after an H2</th><td><a href="./heading-levels.html#change-heading-level">Change the heading level</a> so no level is skipped</td></tr><tr><th scope="row">A link that goes to "#" and nowhere else</th><td>Add the real destination. A link to a named section, like "#eligibility," is fine. See <a href="./links-anchors.html">Links and anchors</a></td></tr><tr><th scope="row">A Featured update that links to "#"</th><td>Select the update, then add its destination in <span class="ui">Component settings</span></td></tr></tbody></table></div>

- Point at the mark, or move to it with the keyboard, to read what it found. Press Escape to close the explanation <span class="src src-theme">Theme</span>
- The mark goes away when you fix the problem <span class="src src-theme">Theme</span>
- It does not stop you saving or publishing. It never shows on the public page <span class="src src-theme">Theme</span>
- It does not check everything. Still go through [Before you publish](./keep-patterns-working.md#before-you-publish) <span class="src src-theme">Theme</span>

## Useful shortcuts {#shortcuts}

<div class="table-wrap"><table class="change ref-table"><thead><tr><th scope="col">To do this</th><th scope="col">Press</th></tr></thead><tbody><tr><th scope="row">Undo</th><td>Ctrl+Z (Cmd+Z on a Mac)</td></tr><tr><th scope="row">Redo</th><td>Ctrl+Shift+Z (Cmd+Shift+Z on a Mac)</td></tr><tr><th scope="row">Add a link</th><td>Ctrl+K (Cmd+K on a Mac)</td></tr><tr><th scope="row">Add a block by name</th><td>Type "/" on an empty line, then the block name, like "/heading"</td></tr><tr><th scope="row">Start a bulleted list</th><td>Type "- " on an empty line</td></tr><tr><th scope="row">Start a numbered list</th><td>Type "1. " on an empty line</td></tr></tbody></table></div>
