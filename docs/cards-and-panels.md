# Cards and panels

Boxes that group content or lead people to other pages.

<div class="table-wrap"><table class="choose"><thead><tr><th scope="col">If you need</th><th scope="col">Use</th></tr></thead><tbody><tr><td>A plain box around related content, with no link</td><td><a href="#outlined-text-card">Outlined text card</a></td></tr><tr><td>Quick links to common tasks, each with an icon</td><td><a href="#icon-link-cards">Cards: icon links</a></td></tr><tr><td>Cards that each lead to one page</td><td><a href="#link-cards">Cards: text links or Cards: image links</a></td></tr><tr><td>Cards that each lead to a topic with several links</td><td><a href="#sublink-cards">Cards: icons and sublinks or Cards: images and sublinks</a></td></tr><tr><td>A choice between 2 or 3 paths, each with one main link</td><td><a href="#panels">Panels: icon links</a></td></tr><tr><td>Steps in order, each in a box</td><td><a href="./steps-and-processes.html#steps">Steps: cards</a></td></tr><tr><td>2 or 3 options compared in detail</td><td><a href="./comparisons-and-tables.html#comparison-cards">Comparison cards</a></td></tr><tr><td>One featured update or announcement</td><td><a href="./news-and-events.html#featured-update">Featured update</a></td></tr></tbody></table></div>

## Outlined text card {#outlined-text-card}

A box with a plain border and no fill. It groups related content without adding emphasis.

<div class="variants"> <figure class="sample" data-slug="outlined-text-card"><div class="sample-frame"><div class="sample-bar"><span class="sample-tag">Sample</span><span class="sample-label">Outlined text card</span><span aria-label="Preview width for Outlined text card" class="sample-views" role="group"><button aria-pressed="true" class="view-btn" data-width="" type="button">Desktop</button><button aria-pressed="false" class="view-btn" data-width="375" type="button">Mobile</button></span></div><div class="sample-stage"><iframe loading="lazy" src="samples/outlined-text-card-1.html" title="Sample: Outlined text card"></iframe></div></div></figure> </div>

### When to use it {#otc-when}

::: tip Use it for
- Content that belongs together, like office hours or contact details <span class="src src-rec">Recommendation</span>
:::

::: warning Use something else for
- Information that needs to stand out: [callout](./notices-and-callouts.md#callout) <span class="src src-rec">Recommendation</span>
- A link to another page: [Cards: text links](#link-cards) <span class="src src-rec">Recommendation</span>
:::

### Rules {#otc-rules}

- Keep each card to one topic <span class="src src-rec">Recommendation</span>
- Set heading levels to fit the page. See [Heading levels](./heading-levels.md) <span class="src src-wsg">Web Style Guide</span>
- Use a card only when the content reads better grouped. Most content works as regular text <span class="src src-rec">Recommendation</span>

### What you can change {#otc-change}

<div class="table-wrap"><table class="change"><thead><tr><th scope="col">Part</th><th scope="col">Options</th><th scope="col">How</th></tr></thead><tbody><tr><th scope="row">Heading level</th><td>Depends on where the pattern sits</td><td>See <a href="./heading-levels.html">Heading levels</a></td></tr><tr><th scope="row">Text</th><td>Paragraphs, lists, links</td><td>Type in the card</td></tr><tr><th scope="row">Border and colour</th><td>Fixed</td><td>Set by the theme <span class="src src-theme">Theme</span></td></tr></tbody></table></div>

### How to {#otc-how}

::: details Add an outlined text card
1. Select **+** (Block inserter) at the top of the editor
2. Select the **Patterns** tab
3. Choose **Cards and panels**, or search for "card"
4. Select **Outlined text card**
5. Replace the placeholder text
:::

::: details Add another paragraph
1. Click at the end of the last paragraph in the card
2. Press Enter
3. Type the new paragraph
:::

::: details Add a list
1. Click at the end of the last paragraph in the card, then press Enter
2. Type "- " (a hyphen and a space) for a bulleted list, or "1. " for a numbered list
3. Type each item and press Enter after it. Press Enter twice to end the list
:::

::: details Add a link
1. Select the words you want to link
2. Select **Link** in the toolbar, or press Ctrl+K (Cmd+K on a Mac)
3. Paste the web address or search for a page, then press Enter
:::

::: details Remove an outlined text card
1. Open **List View** (Document overview) at the top of the editor
2. Find "Outlined text card"
3. Select **Options** (⋮) beside it, then **Delete**
:::

### Fixes {#otc-fixes}

For heading problems, see [Heading levels](./heading-levels.md).

## Cards: icon links {#icon-link-cards}

Small tiles with an icon and a short link. They give quick access to common tasks.

<div class="variants"> <figure class="sample" data-slug="quick-action-tiles"><div class="sample-frame"><div class="sample-bar"><span class="sample-tag">Sample</span><span class="sample-label">Cards: icon links</span><span aria-label="Preview width for Cards: icon links" class="sample-views" role="group"><button aria-pressed="true" class="view-btn" data-width="" type="button">Desktop</button><button aria-pressed="false" class="view-btn" data-width="375" type="button">Mobile</button></span></div><div class="sample-stage"><iframe loading="lazy" src="samples/quick-action-tiles-1.html" title="Sample: Cards: icon links"></iframe></div></div><figcaption>Shows 2 tiles per row on phones and 4 per row on most pages. The whole tile is clickable once its label is a link.</figcaption></figure> </div>

### When to use it {#ilc-when}

::: tip Use it for
- 4 to 8 tasks or resources that people look for often <span class="src src-rec">Recommendation</span>
:::

::: warning Use something else for
- Links that need a description: [Cards: text links](#link-cards) <span class="src src-rec">Recommendation</span>
- A long list of links: [Links patterns](./links.md) <span class="src src-rec">Recommendation</span>
:::

### Rules {#ilc-rules}

- Link every tile label. A tile is clickable as a whole only once its label has a link <span class="src src-theme">Theme</span>
- Keep labels short and say what people can do: "Pay a fee," not "Payments information" <span class="src src-wsg">Web Style Guide</span>
- Use 4 or 8 tiles so every row is full <span class="src src-theme">Theme</span> <span class="src src-rec">Recommendation</span>
- Keep one link per tile. A second link turns off the whole-tile link, so the tile behaves like plain text with two links <span class="src src-theme">Theme</span>
- Pick an icon that matches each task <span class="src src-rec">Recommendation</span>

### What you can change {#ilc-change}

<div class="table-wrap"><table class="change"><thead><tr><th scope="col">Part</th><th scope="col">Options</th><th scope="col">How</th></tr></thead><tbody><tr><th scope="row">Tiles</th><td>Add, duplicate, move or remove</td><td><span class="ui">Add card</span>, or <span class="ui">Item actions</span> in the toolbar <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">Label and link</th><td>Any short text</td><td>Type the label, then add a link to it</td></tr><tr><th scope="row">Icons</th><td>Any <a href="./icons.html">theme icon</a></td><td>Select an icon, then <span class="ui">Change icon</span> in the toolbar <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">Tiles per row</th><td>Set by the screen width</td><td>Set by the theme <span class="src src-theme">Theme</span></td></tr></tbody></table></div>

### How to {#ilc-how}

::: details Add the pattern to a page
1. Select **+** (Block inserter) at the top of the editor
2. Select the **Patterns** tab
3. Choose **Cards and panels**, or search for "icon links"
4. Select **Cards: icon links**
5. Replace the placeholder text
:::

::: details Link a tile
1. Select the tile's label text
2. Select **Link** in the toolbar, or press Ctrl+K (Cmd+K on a Mac)
3. Paste the web address or search for a page, then press Enter
:::

::: details Change an icon
1. Select the icon in the tile
2. Select **Change icon** in the toolbar
3. Pick an icon from the list. See [Icons](./icons.md) for ideas
:::

::: details Add a tile
1. Select the pattern
2. Select **Add card** below the last tile
3. Type the label, add a link and pick an icon
:::

::: details Move, duplicate or remove a tile
1. Select the tile's heading or text, then **Select parent block** in the toolbar until the whole tile is selected
2. Select **Item actions** in the toolbar. It shows only when the whole tile is selected
3. Choose **Move up**, **Move down**, **Duplicate** or **Remove…**
4. If you chose to remove it, select **Remove item** to confirm
:::

::: details Remove the whole pattern
1. Open **List View** (Document overview) at the top of the editor
2. Find "Cards: icon links"
3. Select **Options** (⋮) beside it, then **Delete**
:::

### Fixes {#ilc-fixes}

::: details How whole-tile links work for keyboard and screen reader users
The link is the tile label. Keyboard users tab to it, and the whole tile gets a focus outline. Screen readers announce only the label, so it must make sense on its own. The icon is not announced. <span class="src src-theme">Theme</span>
:::

::: details A tile is not clickable
The label has no link, or the tile has more than one link. Give each tile one link, on its label. <span class="src src-theme">Theme</span>
:::

::: details The Links panel says to add a link
The tile's label has no link yet. Select the label, then **Link** in the toolbar. The panel shows in the editor only. <span class="src src-theme">Theme</span>
:::

::: details Clicking a tile in the editor does not open the page
That is expected. The whole tile only works as a link on the published page. In the editor, clicking lets you edit the text. <span class="src src-theme">Theme</span>
:::

## Link cards {#link-cards}

Cards that each lead to one page, with a heading link and a short description. Choose text only or add an image.

<div class="variants"> <figure class="sample" data-slug="related-topics"><div class="sample-frame"><div class="sample-bar"><span class="sample-tag">Sample</span><span class="sample-label">Cards: text links</span><span aria-label="Preview width for Cards: text links" class="sample-views" role="group"><button aria-pressed="true" class="view-btn" data-width="" type="button">Desktop</button><button aria-pressed="false" class="view-btn" data-width="375" type="button">Mobile</button></span></div><div class="sample-stage"><iframe loading="lazy" src="samples/related-topics-1.html" title="Sample: Cards: text links"></iframe></div></div><figcaption>Only the heading is clickable.</figcaption></figure> <figure class="sample" data-slug="image-card-grid"><div class="sample-frame"><div class="sample-bar"><span class="sample-tag">Sample</span><span class="sample-label">Cards: image links</span><span aria-label="Preview width for Cards: image links" class="sample-views" role="group"><button aria-pressed="true" class="view-btn" data-width="" type="button">Desktop</button><button aria-pressed="false" class="view-btn" data-width="375" type="button">Mobile</button></span></div><div class="sample-stage"><iframe loading="lazy" src="samples/image-card-grid-1.html" title="Sample: Cards: image links"></iframe></div></div><figcaption>The whole card is clickable because the heading is its only link. The grey image is the placeholder the pattern starts with.</figcaption></figure> </div>

### When to use it {#lc-when}

::: tip Use it for
- 2 to 6 related pages, each with a short description <span class="src src-rec">Recommendation</span>
:::

::: warning Use something else for
- Cards with several links each: [Cards with sublinks](#sublink-cards) <span class="src src-rec">Recommendation</span>
- Short task links with no description: [Cards: icon links](#icon-link-cards) <span class="src src-rec">Recommendation</span>
:::

### Rules {#lc-rules}

- Link each card heading to its page. The pattern starts with no links <span class="src src-theme">Theme</span>
- Make the heading say where the link goes. It must make sense on its own <span class="src src-wsg">Web Style Guide</span>
- Keep each description to one sentence <span class="src src-rec">Recommendation</span>
- Use images only if they help people. Keep each image under 250KB <span class="src src-wsg">Web Style Guide</span>
- If an image adds nothing the heading does not say, leave its alternative text blank <span class="src src-wsg">Web Style Guide</span>
- In image link cards, keep the heading as the only link. A second link turns off the whole-card link <span class="src src-theme">Theme</span>

### What you can change {#lc-change}

<div class="table-wrap"><table class="change"><thead><tr><th scope="col">Part</th><th scope="col">Options</th><th scope="col">How</th></tr></thead><tbody><tr><th scope="row">Image</th><td>Text only or with an image</td><td>Insert the version you need</td></tr><tr><th scope="row">Cards</th><td>Add, duplicate, move or remove</td><td><span class="ui">Add card</span>, or <span class="ui">Item actions</span> in the toolbar <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">Heading link</th><td>Any page</td><td>Select the heading text, then add a link</td></tr><tr><th scope="row">Picture and alternative text</th><td>Any image</td><td>Select the image, then <span class="ui">Replace</span> <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">Cards per row</th><td>Set by the space available</td><td>Set by the theme <span class="src src-theme">Theme</span></td></tr></tbody></table></div>

### How to {#lc-how}

::: details Add the pattern to a page
1. Select **+** (Block inserter) at the top of the editor
2. Select the **Patterns** tab
3. Choose **Cards and panels**, or search for "cards"
4. Select **Cards: text links** or **Cards: image links**
5. Replace the placeholder text
:::

::: details Link a card heading
1. Select the heading text
2. Select **Link** in the toolbar, or press Ctrl+K (Cmd+K on a Mac)
3. Paste the web address or search for a page, then press Enter
:::

::: details Change an image
1. Select the image
2. Select **Replace** in the toolbar, then choose an image from the Media Library or upload one
3. Open **Settings**, then the **Block** tab. Under **Alternative text**, describe what the image shows. Leave it blank if the heading already says it all
:::

::: details Add a card
1. Select the pattern
2. Select **Add card** below the last card
3. Fill in the heading, description and link
:::

::: details Move, duplicate or remove a card
1. Select the card's heading or text, then **Select parent block** in the toolbar until the whole card is selected
2. Select **Item actions** in the toolbar. It shows only when the whole card is selected
3. Choose **Move up**, **Move down**, **Duplicate** or **Remove…**
4. If you chose to remove it, select **Remove item** to confirm
:::

::: details Remove the whole pattern
1. Open **List View** (Document overview) at the top of the editor
2. Find "Cards: text links" or "Cards: image links"
3. Select **Options** (⋮) beside it, then **Delete**
:::

### Fixes {#lc-fixes}

::: details How whole-card links work for keyboard and screen reader users
The link is the card heading. Keyboard users tab to it once per card, and the whole card gets a focus outline. Screen readers announce only the heading as the link, then read the description as regular text. <span class="src src-theme">Theme</span>

So the heading must make sense on its own, and the description should not repeat it. People can still select and copy the description text. <span class="src src-theme">Theme</span>

The whole card works as a link only when the heading has the card's only link. Add a second link, and only the links themselves are clickable. <span class="src src-theme">Theme</span>
:::

::: details Only the heading is clickable
That is expected for text link cards. Image link cards are clickable as a whole when the heading is their only link. <span class="src src-theme">Theme</span>
:::

::: details The Links panel says to add a link
The card heading has no link yet. Select the heading, then **Link** in the toolbar. The panel shows in the editor only. <span class="src src-theme">Theme</span>
:::

::: details A grey box shows instead of my image
That is the placeholder. Select it and choose **Replace**.
:::

::: details The cards show in one column
That is expected on small screens and in narrow spaces. Cards stack so the text stays readable. <span class="src src-theme">Theme</span>
:::

## Cards with sublinks {#sublink-cards}

Cards that each introduce a topic, with a short list of links. Choose an icon or an image for each card.

<div class="variants"> <figure class="sample" data-slug="navigation-icons"><div class="sample-frame"><div class="sample-bar"><span class="sample-tag">Sample</span><span class="sample-label">Cards: icons and sublinks (three columns, default)</span><span aria-label="Preview width for Cards: icons and sublinks (three columns, default)" class="sample-views" role="group"><button aria-pressed="true" class="view-btn" data-width="" type="button">Desktop</button><button aria-pressed="false" class="view-btn" data-width="375" type="button">Mobile</button></span></div><div class="sample-stage"><iframe loading="lazy" src="samples/navigation-icons-1.html" title="Sample: Cards: icons and sublinks (three columns, default)"></iframe></div></div></figure> <figure class="sample" data-slug="navigation-image"><div class="sample-frame"><div class="sample-bar"><span class="sample-tag">Sample</span><span class="sample-label">Cards: images and sublinks (two columns, default)</span><span aria-label="Preview width for Cards: images and sublinks (two columns, default)" class="sample-views" role="group"><button aria-pressed="true" class="view-btn" data-width="" type="button">Desktop</button><button aria-pressed="false" class="view-btn" data-width="375" type="button">Mobile</button></span></div><div class="sample-stage"><iframe loading="lazy" src="samples/navigation-image-1.html" title="Sample: Cards: images and sublinks (two columns, default)"></iframe></div></div></figure> </div>

### When to use it {#sc-when}

::: tip Use it for
- Topic hubs, where each card leads to 2 to 4 pages <span class="src src-rec">Recommendation</span>
:::

::: warning Use something else for
- One page per card: [Link cards](#link-cards) <span class="src src-rec">Recommendation</span>
- One main action per option: [Panels: icon links](#panels) <span class="src src-rec">Recommendation</span>
:::

### Rules {#sc-rules}

- Give each card 2 to 4 links <span class="src src-rec">Recommendation</span>
- Make each link say where it goes. It must make sense on its own <span class="src src-wsg">Web Style Guide</span>
- Match the columns to the number of cards so no card sits alone <span class="src src-rec">Recommendation</span>
- Make the heading carry the meaning. Icons are hidden from screen readers <span class="src src-theme">Theme</span> <span class="src src-bcds">Design System</span>

### What you can change {#sc-change}

<div class="table-wrap"><table class="change"><thead><tr><th scope="col">Part</th><th scope="col">Options</th><th scope="col">How</th></tr></thead><tbody><tr><th scope="row">Columns</th><td>Two, three or fit available space</td><td><span class="ui">Pattern layout</span> in the block settings <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">Cards</th><td>Add, duplicate, move or remove</td><td><span class="ui">Add card</span>, or <span class="ui">Item actions</span> in the toolbar <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">Links</th><td>Any number</td><td>Edit the list in each card</td></tr><tr><th scope="row">Icon or image</th><td>Any <a href="./icons.html">theme icon</a>, or any image</td><td><span class="ui">Change icon</span> or <span class="ui">Replace</span> in the toolbar <span class="src src-theme">Theme</span></td></tr></tbody></table></div>

### How to {#sc-how}

::: details Add the pattern to a page
1. Select **+** (Block inserter) at the top of the editor
2. Select the **Patterns** tab
3. Choose **Cards and panels**, or search for "sublinks"
4. Select **Cards: icons and sublinks** or **Cards: images and sublinks**
5. Replace the placeholder text
:::

::: details Change the number of columns
1. Click any text in the pattern, then select **Component settings** in the toolbar. The block settings open on the right
2. Under **Pattern layout**, set **Columns** to **Two columns**, **Three columns** or **Fit available space**
:::

::: details Add a link to a card
1. Click at the end of the last link in the card
2. Press Enter to start a new line
3. Type the link text, select it, then select **Link** in the toolbar
4. Paste the web address or search for a page, then press Enter
:::

::: details Change an icon
1. Select the icon in an icon card
2. Select **Change icon** in the toolbar
3. Pick an icon from the list. See [Icons](./icons.md) for ideas
:::

::: details Change an image
1. Select the image
2. Select **Replace** in the toolbar, then choose an image from the Media Library or upload one
3. Open **Settings**, then the **Block** tab. Under **Alternative text**, describe what the image shows. Leave it blank if the heading already says it all
:::

::: details Add a card
1. Select the pattern
2. Select **Add card** below the last card
3. Fill in the heading, description and links
:::

::: details Move, duplicate or remove a card
1. Select the card's heading or text, then **Select parent block** in the toolbar until the whole card is selected
2. Select **Item actions** in the toolbar. It shows only when the whole card is selected
3. Choose **Move up**, **Move down**, **Duplicate** or **Remove…**
4. If you chose to remove it, select **Remove item** to confirm
:::

::: details Remove the whole pattern
1. Open **List View** (Document overview) at the top of the editor
2. Find "Cards: icons and sublinks" or "Cards: images and sublinks"
3. Select **Options** (⋮) beside it, then **Delete**
:::

### Fixes {#sc-fixes}

::: details One card sits alone on the last row
Match the columns to the number of cards: two columns for 2 or 4, three columns for 3 or 6.
:::

::: details Three columns show as two
That is expected in medium-width spaces. Three columns become two, then one on small screens. <span class="src src-theme">Theme</span>
:::

::: details I cannot find Pattern layout in the settings
Click any text in the pattern, then select **Component settings** in the toolbar. It selects the part of the pattern that has the settings. <span class="src src-theme">Theme</span>
:::

## Panels: icon links {#panels}

Pale blue panels with an icon, heading, short text and one main link.

<div class="variants"> <figure class="sample" data-slug="navigation-panels"><div class="sample-frame"><div class="sample-bar"><span class="sample-tag">Sample</span><span class="sample-label">Panels: icon links</span><span aria-label="Preview width for Panels: icon links" class="sample-views" role="group"><button aria-pressed="true" class="view-btn" data-width="" type="button">Desktop</button><button aria-pressed="false" class="view-btn" data-width="375" type="button">Mobile</button></span></div><div class="sample-stage"><iframe loading="lazy" src="samples/navigation-panels-1.html" title="Sample: Panels: icon links"></iframe></div></div><figcaption>The last line in each panel is the main link.</figcaption></figure> </div>

### When to use it {#pn-when}

::: tip Use it for
- 2 or 3 paths people choose between, each with one main action <span class="src src-rec">Recommendation</span>
:::

::: warning Use something else for
- A detailed side-by-side comparison: [Comparison cards](./comparisons-and-tables.md#comparison-cards) <span class="src src-rec">Recommendation</span>
- Several links per card: [Cards with sublinks](#sublink-cards) <span class="src src-rec">Recommendation</span>
:::

### Rules {#pn-rules}

- End each panel with one link that says what people will do: "Start your application," not "Click here" <span class="src src-wsg">Web Style Guide</span>
- Put the main link on its own line at the end. The theme makes a line that is only a link bold <span class="src src-theme">Theme</span>
- Give each panel its own link text. Several links with the same text confuse screen reader users <span class="src src-wsg">Web Style Guide</span>
- Match the columns to the number of panels <span class="src src-rec">Recommendation</span>
- Make the heading carry the meaning. Icons are hidden from screen readers <span class="src src-theme">Theme</span> <span class="src src-bcds">Design System</span>

### What you can change {#pn-change}

<div class="table-wrap"><table class="change"><thead><tr><th scope="col">Part</th><th scope="col">Options</th><th scope="col">How</th></tr></thead><tbody><tr><th scope="row">Columns</th><td>Two, three or fit available space</td><td><span class="ui">Pattern layout</span> in the block settings <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">Panels</th><td>Add, duplicate, move or remove</td><td><span class="ui">Add panel</span>, or <span class="ui">Item actions</span> in the toolbar <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">Main link</th><td>Any page</td><td>Select the last line, then add a link</td></tr><tr><th scope="row">Icons</th><td>Any <a href="./icons.html">theme icon</a></td><td>Select an icon, then <span class="ui">Change icon</span> in the toolbar <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">Colour</th><td>Fixed</td><td>Set by the theme <span class="src src-theme">Theme</span></td></tr></tbody></table></div>

### How to {#pn-how}

::: details Add the pattern to a page
1. Select **+** (Block inserter) at the top of the editor
2. Select the **Patterns** tab
3. Choose **Cards and panels**, or search for "panels"
4. Select **Panels: icon links**
5. Replace the placeholder text
:::

::: details Add the main link
1. Select the last line of text in the panel
2. Select **Link** in the toolbar, or press Ctrl+K (Cmd+K on a Mac)
3. Paste the web address or search for a page, then press Enter
:::

::: details Change the number of columns
1. Click any text in the pattern, then select **Component settings** in the toolbar. The block settings open on the right
2. Under **Pattern layout**, set **Columns** to **Two columns**, **Three columns** or **Fit available space**
:::

::: details Change an icon
1. Select the icon in the panel
2. Select **Change icon** in the toolbar
3. Pick an icon from the list. See [Icons](./icons.md) for ideas
:::

::: details Add a panel
1. Select the pattern
2. Select **Add panel** below the last panel
3. Fill in the heading, description and main link
:::

::: details Move, duplicate or remove a panel
1. Select the panel's heading or text, then **Select parent block** in the toolbar until the whole panel is selected
2. Select **Item actions** in the toolbar. It shows only when the whole panel is selected
3. Choose **Move up**, **Move down**, **Duplicate** or **Remove…**
4. If you chose to remove it, select **Remove item** to confirm
:::

::: details Remove the whole pattern
1. Open **List View** (Document overview) at the top of the editor
2. Find "Panels: icon links"
3. Select **Options** (⋮) beside it, then **Delete**
:::

### Fixes {#pn-fixes}

::: details The main link is not bold
Put the link on its own line, with no other words on that line. <span class="src src-theme">Theme</span>
:::

::: details The Links panel asks me to link the heading
Panels have their main link on the last line, so you can leave the heading unlinked. <span class="src src-theme">Theme</span>
:::

::: details I cannot find Pattern layout in the settings
Click any text in the pattern, then select **Component settings** in the toolbar. It selects the part of the pattern that has the settings. <span class="src src-theme">Theme</span>
:::
