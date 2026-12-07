# Tabs and accordions

Patterns that hide some content until people open it.

<div class="table-wrap"><table class="choose"><thead><tr><th scope="col">If you need</th><th scope="col">Use</th></tr></thead><tbody><tr><td>Extra detail that only some readers need</td><td><a href="#accordions">Accordion: group or Accordion: single panel</a></td></tr><tr><td>Different content for different groups of people</td><td><a href="#audience-tabs">Audience tabs</a></td></tr><tr><td>Resources people browse by category</td><td><a href="#resource-tabs">Tabs: resource cards</a></td></tr></tbody></table></div>

If most readers need most of the content, do not hide it. Use regular headings and text. To change one layout into another, see [Switch layouts](#switch-layouts).

## Accordions {#accordions}

Panels that open and close. A group adds Expand all and Collapse all.

<div class="variants"> <figure class="sample" data-slug="accordion-group"><div class="sample-frame"><div class="sample-bar"><span class="sample-tag">Sample</span><span class="sample-label">Accordion: group</span><span aria-label="Preview width for Accordion: group" class="sample-views" role="group"><button aria-pressed="true" class="view-btn" data-width="" type="button">Desktop</button><button aria-pressed="false" class="view-btn" data-width="375" type="button">Mobile</button></span></div><div class="sample-stage"><iframe loading="lazy" src="samples/accordion-group-1.html" title="Sample: Accordion: group"></iframe></div></div><figcaption>Try opening a panel. Expand all and Collapse all work on the published page.</figcaption></figure> <figure class="sample" data-slug="accordion-item"><div class="sample-frame"><div class="sample-bar"><span class="sample-tag">Sample</span><span class="sample-label">Accordion: single panel</span><span aria-label="Preview width for Accordion: single panel" class="sample-views" role="group"><button aria-pressed="true" class="view-btn" data-width="" type="button">Desktop</button><button aria-pressed="false" class="view-btn" data-width="375" type="button">Mobile</button></span></div><div class="sample-stage"><iframe loading="lazy" src="samples/accordion-item-1.html" title="Sample: Accordion: single panel"></iframe></div></div></figure> </div>

### When to use it {#ac-when}

::: tip Use it for
- Content that some readers need and others do not, like rules for a region or age group <span class="src src-wsg">Web Style Guide</span>
:::

::: warning Use something else for
- Content most readers need. Leave it open on the page <span class="src src-wsg">Web Style Guide</span>
- Tables. Never put a table in an accordion <span class="src src-wsg">Web Style Guide</span>
:::

### Rules {#ac-rules}

- Write each panel title so people know if it applies to them <span class="src src-rec">Recommendation</span>
- Use a group when you have 2 or more panels, so people get Expand all <span class="src src-rec">Recommendation</span>
- The group has no heading. If it starts a new section, add a heading above it <span class="src src-theme">Theme</span> <span class="src src-rec">Recommendation</span>
- Do not put H2 headings inside a panel. Page contents lists skip headings in panels <span class="src src-theme">Theme</span>
- Never put an accordion in a right-hand column box <span class="src src-wsg">Web Style Guide</span>

### What you can change {#ac-change}

<div class="table-wrap"><table class="change"><thead><tr><th scope="col">Part</th><th scope="col">Options</th><th scope="col">How</th></tr></thead><tbody><tr><th scope="row">Panels</th><td>Add, duplicate, move or remove</td><td><span class="ui">Add accordion panel</span>, or the buttons at the bottom of each panel <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">Panel title</th><td>Any short text</td><td>Click the title and type</td></tr><tr><th scope="row">Panel content</th><td>Paragraphs, lists, links</td><td>Click inside the panel and type. Or select the title, then <span class="ui">Edit panel content</span> in the toolbar <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">Open or closed</th><td>Closed when the page loads, or open</td><td><span class="ui">Open when the page loads</span> in the panel's settings <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">One open at a time</th><td>Several can be open, or only one</td><td><span class="ui">Exclusive group name (optional)</span> in the panel's settings, if you see it <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">Expand all and Collapse all</th><td>Shown in groups only</td><td>Set by the theme <span class="src src-theme">Theme</span></td></tr></tbody></table></div>

### How to {#ac-how}

::: details Add the pattern to a page
1. Select **+** (Block inserter) at the top of the editor
2. Select the **Patterns** tab
3. Choose **Tabs and accordions**, or search for "accordion"
4. Select **Accordion: group** or **Accordion: single panel**
5. Type in each empty field. The grey prompt says what goes there
:::

::: details Open a panel when the page loads
1. Click the panel's title
2. Open **Settings**, then the **Block** tab
3. Under **Accordion panel**, turn on **Open when the page loads**
4. Preview the page to check. In the editor, every panel shows open so you can edit it
:::

::: details Let only one panel open at a time
1. Click the first panel's title
2. Open **Settings**, then the **Block** tab
3. Under **Accordion panel**, type a short name in **Exclusive group name (optional)**, like "fees"
4. Type the same name in every panel in the group

On the published page, opening one panel closes the others. In a group, Expand all and Collapse all then do not work. The setting shows only on newer versions of WordPress. <span class="src src-theme">Theme</span>
:::

::: details Add a panel
1. Select the pattern
2. Select **Add accordion panel** below the last panel
3. Type the panel title, then the content
:::

::: details Switch to an accordion, tabs or icon summaries
You can change this pattern into one of the others and keep your content. See [Switch layouts](#switch-layouts). <span class="src src-theme">Theme</span>
:::

::: details Move, duplicate or remove a panel
1. Click any text in the panel
2. At the bottom of the panel, select **Move up**, **Move down**, **Duplicate** or **Remove…**. These buttons show while you're working in that panel
3. If you chose to remove it, select **Remove item** to confirm
:::

For lists and links, see [Add a list](./write-text.md#add-a-list) and [Add a link](./links-anchors.md#add-a-link). The steps are the same as anywhere else.

::: details Remove the whole pattern
1. Open **List View** (Document overview) at the top of the editor
2. Find "Accordion: group" or "Accordion: single panel"
3. Select **Options** (⋮) beside it, then **Delete**
:::

### Fixes {#ac-fixes}

::: details Expand all does nothing in the editor
That is expected. Expand all and Collapse all only work on the published page. <span class="src src-theme">Theme</span>
:::

## Audience tabs {#audience-tabs}

Tabs that show different content for each group of people. Choose underlined or framed tabs.

<div class="variants"> <figure class="sample" data-slug="audience-tabs"><div class="sample-frame"><div class="sample-bar"><span class="sample-tag">Sample</span><span class="sample-label">Audience tabs (underlined, default)</span><span aria-label="Preview width for Audience tabs (underlined, default)" class="sample-views" role="group"><button aria-pressed="true" class="view-btn" data-width="" type="button">Desktop</button><button aria-pressed="false" class="view-btn" data-width="375" type="button">Mobile</button></span></div><div class="sample-stage"><iframe loading="lazy" src="samples/audience-tabs-1.html" title="Sample: Audience tabs (underlined, default)"></iframe></div></div><figcaption>Try selecting a tab.</figcaption></figure> <figure class="sample" data-slug="audience-tabs"><div class="sample-frame"><div class="sample-bar"><span class="sample-tag">Sample</span><span class="sample-label">Audience tabs (framed)</span><span aria-label="Preview width for Audience tabs (framed)" class="sample-views" role="group"><button aria-pressed="true" class="view-btn" data-width="" type="button">Desktop</button><button aria-pressed="false" class="view-btn" data-width="375" type="button">Mobile</button></span></div><div class="sample-stage"><iframe loading="lazy" src="samples/audience-tabs-2.html" title="Sample: Audience tabs (framed)"></iframe></div></div></figure> </div>

### When to use it {#at-when}

::: tip Use it for
- Content that differs by audience, like individuals and employers <span class="src src-rec">Recommendation</span>
:::

::: warning Use something else for
- Information every audience needs. Put it above the tabs <span class="src src-theme">Theme</span>
- Extra detail for some readers: [accordions](#accordions) <span class="src src-rec">Recommendation</span>
:::

### Rules {#at-rules}

- Put information for every audience above the tabs <span class="src src-theme">Theme</span>
- Set heading levels to fit the page. See [Heading levels](./heading-levels.md) <span class="src src-wsg">Web Style Guide</span>
- Keep tab labels short and name the audience: "Employers," not "Information for employers" <span class="src src-rec">Recommendation</span>
- Use 2 to 5 tabs <span class="src src-rec">Recommendation</span>
- Do not hide content people may search for. Find in page does not search hidden tabs <span class="src src-rec">Recommendation</span>
- Set **Tab group label** so screen reader users know what the tabs are for <span class="src src-theme">Theme</span>

### What you can change {#at-change}

<div class="table-wrap"><table class="change"><thead><tr><th scope="col">Part</th><th scope="col">Options</th><th scope="col">How</th></tr></thead><tbody><tr><th scope="row">Tab appearance</th><td>Underlined or framed</td><td><span class="ui">Audience tabs</span> in the block settings <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">Tabs</th><td>Add, move or remove</td><td><span class="ui">Add tab</span>, or the buttons at the bottom of each tab's content <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">Tab label</th><td>Any short text</td><td>Edit the tab label above each tab's content</td></tr><tr><th scope="row">Tab label heading</th><td>H2 to H6</td><td>Select the tab, then <span class="ui">Heading level</span> in the block settings <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">Tab group label</th><td>Any short text</td><td><span class="ui">Audience tabs</span> in the block settings <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">Tab content</th><td>Any blocks or patterns</td><td>Type or insert below the tab label</td></tr></tbody></table></div>

### How to {#at-how}

::: details Add the pattern to a page
1. Select **+** (Block inserter) at the top of the editor
2. Select the **Patterns** tab
3. Choose **Tabs and accordions**, or search for "tabs"
4. Select **Audience tabs**
5. Type in each empty field. The grey prompt says what goes there
:::

::: details Switch between underlined and framed tabs
1. Click any text in "Audience tabs", then select **Component settings** in the toolbar. The block settings open on the right
2. Under **Audience tabs**, set **Tab appearance** to **Underlined** or **Framed**
:::

::: details Switch to an accordion, tabs or icon summaries
You can change this pattern into one of the others and keep your content. See [Switch layouts](#switch-layouts). <span class="src src-theme">Theme</span>
:::

::: details Set the tab label heading level
1. Select the tab label
2. Open **Settings** at the top right, then the **Block** tab
3. Under **Heading**, choose a **Heading level**. It starts at H3
:::

::: details Add a tab
1. Select the pattern
2. Select **Add tab** below the last tab
3. Type the tab label, then add content below it
:::

::: details Move, duplicate or remove a tab
1. Click any text in the tab
2. At the bottom of the tab, select **Move up**, **Move down**, **Duplicate** or **Remove…**. These buttons show while you're working in that tab
3. If you chose to remove it, select **Remove item** to confirm
:::

::: details Remove the whole pattern
1. Open **List View** (Document overview) at the top of the editor
2. Find "Audience tabs"
3. Select **Options** (⋮) beside it, then **Delete**
:::

### Fixes {#at-fixes}

::: details All the tabs show at once in the editor
That is expected. Tabs stay open while you edit. Preview the page to try them. <span class="src src-theme">Theme</span>
:::

::: details The tabs stack on a phone
That is expected. On small screens, tabs show as a list. <span class="src src-theme">Theme</span>
:::

## Tabs: resource cards {#resource-tabs}

Tabs of image link cards. Each tab is a category of resources.

<div class="variants"> <figure class="sample" data-slug="tabbed-resource-cards"><div class="sample-frame"><div class="sample-bar"><span class="sample-tag">Sample</span><span class="sample-label">Tabs: resource cards</span><span aria-label="Preview width for Tabs: resource cards" class="sample-views" role="group"><button aria-pressed="true" class="view-btn" data-width="" type="button">Desktop</button><button aria-pressed="false" class="view-btn" data-width="375" type="button">Mobile</button></span></div><div class="sample-stage"><iframe loading="lazy" src="samples/tabbed-resource-cards-1.html" title="Sample: Tabs: resource cards"></iframe></div></div><figcaption>Try selecting a tab. The grey images are placeholders.</figcaption></figure> </div>

### When to use it {#rt-when}

::: tip Use it for
- Resources people browse by category <span class="src src-rec">Recommendation</span>
:::

::: warning Use something else for
- One set of resources with no categories: [Link cards](./cards-and-panels.md#link-cards) <span class="src src-rec">Recommendation</span>
- Different instructions for different people: [Audience tabs](#audience-tabs) <span class="src src-rec">Recommendation</span>
:::

### Rules {#rt-rules}

- Name each tab for the category people look for <span class="src src-rec">Recommendation</span>
- Do not hide content people may search for. Find in page does not search hidden tabs <span class="src src-rec">Recommendation</span>
- Link each card heading. The pattern starts with no links <span class="src src-theme">Theme</span>
- Keep the heading as each card's only link, so the whole card is clickable <span class="src src-theme">Theme</span>
- Use images only when they help people <span class="src src-wsg">Web Style Guide</span>

### What you can change {#rt-change}

<div class="table-wrap"><table class="change"><thead><tr><th scope="col">Part</th><th scope="col">Options</th><th scope="col">How</th></tr></thead><tbody><tr><th scope="row">Tabs</th><td>Add, move or remove</td><td><span class="ui">Add tab</span>, or the buttons at the bottom of each tab's content <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">Tab name</th><td>Any short text</td><td>Edit the group heading</td></tr><tr><th scope="row">Tab name heading</th><td>H2 to H6</td><td>Select the group, then <span class="ui">Heading level</span> in the block settings <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">Cards</th><td>Add, duplicate, move or remove</td><td><span class="ui">Add card</span> and the buttons beside it <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">Tab group label</th><td>Any short text</td><td><span class="ui">Resource tabs</span> in the block settings <span class="src src-theme">Theme</span></td></tr></tbody></table></div>

### How to {#rt-how}

::: details Add the pattern to a page
1. Select **+** (Block inserter) at the top of the editor
2. Select the **Patterns** tab
3. Choose **Tabs and accordions**, or search for "tabs"
4. Select **Tabs: resource cards**
5. Type in each empty field. The grey prompt says what goes there
:::

::: details Add a tab
1. Select the pattern
2. Select **Add tab** below the last tab
3. Type the tab name, then add cards
:::

::: details Switch to an accordion, tabs or icon summaries
You can change this pattern into one of the others and keep your content. See [Switch layouts](#switch-layouts). <span class="src src-theme">Theme</span>
:::

::: details Set the tab name heading level
1. Select the group heading
2. Open **Settings** at the top right, then the **Block** tab
3. Under **Heading**, choose a **Heading level**. It starts at H3
:::

::: details Add a card
1. Select the pattern
2. Select **Add card** below the last card
3. Fill in the heading, description, link and image
:::

For images, see [Replace an image](./images-documents.md#replace-an-image). The steps are the same as anywhere else.

::: details Remove the whole pattern
1. Open **List View** (Document overview) at the top of the editor
2. Find "Tabs: resource cards"
3. Select **Options** (⋮) beside it, then **Delete**
:::

### Fixes {#rt-fixes}

::: details All the groups show at once in the editor
That is expected. The tabs only work on the published page. <span class="src src-theme">Theme</span>
:::

## Switch layouts {#switch-layouts}

Turn an accordion, tabs or icon summaries into one of the others without retyping. The result is a Content sections block.

### Rules {#sl-rules}

- Works on [Accordion: group](#accordions), [Audience tabs](#audience-tabs), [Tabs: resource cards](#resource-tabs) and [Icon summaries](./text-and-columns.md#icon-summaries) <span class="src src-theme">Theme</span>
- Your text, links, icons and order stay. If the pattern has a heading and intro, they stay above the sections <span class="src src-theme">Theme</span>
- Tabs made this way use the [Tabs: resource cards](#resource-tabs) look <span class="src src-theme">Theme</span>
- Choose the layout by what readers need, not by how it looks. See [Which one?](./tabs-and-accordions.md) <span class="src src-rec">Recommendation</span>

### How to {#sl-how}

::: details Switch an existing pattern
1. Click one panel, tab or point, then **Select parent block** until all of them are outlined together
2. Open **Settings**, then the **Block** tab
3. Under **Content layout**, choose **Display as**: **Accordion**, **Tabs** or **Icon summaries**
:::

::: details Switch again
1. Select the **Content sections** block. In **List View**, it's called Content sections
2. Under **Content sections** in the Block tab, change **Display as**
:::

::: details Add a Content sections block from scratch
1. Select **+** (Block inserter) and search for "Content sections"
2. It starts as an accordion with 2 sections. Type a title and content in each
3. Use **Display as** to choose the layout
:::

::: details Add, move or remove a section
1. Select **Add section** below the last section to add one
2. To move, duplicate or remove one, click any text in it. Then use **Move up**, **Move down**, **Duplicate** or **Remove…** at the bottom of the section
:::

::: details Change a section's heading level, icon or open state
1. Select the section
2. Open **Settings**, then the **Block** tab
3. Under **Content section**, choose a **Heading level**. For icon summaries, pick an icon. For an accordion, turn **Open initially** on or off
:::

### Fixes {#sl-fixes}

::: details Display as is greyed out
You can see the setting, but the editor does not allow the change here. The group may be locked against removal, or this spot may not allow a Content sections block. Ask your site admin. <span class="src src-theme">Theme</span>
:::

::: details I cannot find Display as
The theme hides the setting when it cannot switch the group safely. This happens when there is extra content between the items, like a paragraph between two panels. It also happens when items are locked, or when an icon summary has more than one icon or extra content. <span class="src src-theme">Theme</span>

Move any extra content above or below the items. Then select the whole group, or the whole pattern, and look under **Content layout**.
:::

::: details Every section shows open in the editor
That is expected. Preview the page to try the tabs or panels. <span class="src src-theme">Theme</span>
:::
