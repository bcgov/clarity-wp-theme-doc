# Comparisons and tables

Patterns for comparing options and showing data.

<div class="table-wrap"><table class="choose"><thead><tr><th scope="col">If you need</th><th scope="col">Use</th></tr></thead><tbody><tr><td>2 or 3 options side by side, described in words</td><td><a href="#comparison-cards">Comparison cards</a></td></tr><tr><td>Data in rows and columns</td><td><a href="#data-table">Data table</a></td></tr></tbody></table></div>

## Comparison cards {#comparison-cards}

Cards side by side, each describing an option. Starts with two. Show or hide icons, and choose a header colour for each card.

<div class="variants"> <figure class="sample" data-slug="comparison-cards"><div class="sample-frame"><div class="sample-bar"><span class="sample-tag">Sample</span><span class="sample-label">Comparison cards (icons hidden, default)</span><span aria-label="Preview width for Comparison cards (icons hidden, default)" class="sample-views" role="group"><button aria-pressed="true" class="view-btn" data-width="" type="button">Desktop</button><button aria-pressed="false" class="view-btn" data-width="375" type="button">Mobile</button></span></div><div class="sample-stage"><iframe loading="lazy" src="samples/comparison-cards-1.html" title="Sample: Comparison cards (icons hidden, default)"></iframe></div></div></figure> <figure class="sample" data-slug="comparison-cards"><div class="sample-frame"><div class="sample-bar"><span class="sample-tag">Sample</span><span class="sample-label">Comparison cards (icons shown)</span><span aria-label="Preview width for Comparison cards (icons shown)" class="sample-views" role="group"><button aria-pressed="true" class="view-btn" data-width="" type="button">Desktop</button><button aria-pressed="false" class="view-btn" data-width="375" type="button">Mobile</button></span></div><div class="sample-stage"><iframe loading="lazy" src="samples/comparison-cards-2.html" title="Sample: Comparison cards (icons shown)"></iframe></div></div></figure> <figure class="sample" data-slug="comparison-cards"><div class="sample-frame"><div class="sample-bar"><span class="sample-tag">Sample</span><span class="sample-label">Comparison cards (green and red headers)</span><span aria-label="Preview width for Comparison cards (green and red headers)" class="sample-views" role="group"><button aria-pressed="true" class="view-btn" data-width="" type="button">Desktop</button><button aria-pressed="false" class="view-btn" data-width="375" type="button">Mobile</button></span></div><div class="sample-stage"><iframe loading="lazy" src="samples/comparison-cards-3.html" title="Sample: Comparison cards (green and red headers)"></iframe></div></div><figcaption>The headings say Do and Do not, so the meaning does not depend on colour.</figcaption></figure> </div>

### When to use it {#cc-when}

::: tip Use it for
- 2 or 3 options people choose between <span class="src src-rec">Recommendation</span>
:::

::: warning Use something else for
- Many options or exact figures: [Data table](#data-table) <span class="src src-rec">Recommendation</span>
- Paths with one main action each: [Panels: icon links](./cards-and-panels.md#panels) <span class="src src-rec">Recommendation</span>
:::

### Rules {#cc-rules}

- Use the same subheadings in each card so people can compare <span class="src src-rec">Recommendation</span>
- Put the same kind of fact in the same order in each card <span class="src src-rec">Recommendation</span>
- Keep icons off unless they help people tell the options apart <span class="src src-rec">Recommendation</span>
- Use header colours to support the headings, not replace them. Write headings like Do and Do not so the meaning does not depend on colour <span class="src src-theme">Theme</span> <span class="src src-wsg">Web Style Guide</span>
- Match the colour to its meaning: blue for information, green for positive, red for negative or avoid, yellow for caution, grey for neutral <span class="src src-theme">Theme</span>

### What you can change {#cc-change}

<div class="table-wrap"><table class="change"><thead><tr><th scope="col">Part</th><th scope="col">Options</th><th scope="col">How</th></tr></thead><tbody><tr><th scope="row">Icons</th><td>Show or hide, for all cards at once</td><td>Select the comparison group, not a card. Then <span class="ui">Pattern layout</span> and <span class="ui">Show icons</span> <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">Header colour</th><td>Blue, green, red, yellow or grey, for each card</td><td>Select the card, then <span class="ui">Pattern layout</span> and <span class="ui">Header colour</span> <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">Cards</th><td>Add, duplicate, move or remove</td><td><span class="ui">Add card</span> and the buttons beside it <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">Card content</th><td>Paragraphs, subheadings, lists</td><td>Type in each card</td></tr></tbody></table></div>

### How to {#cc-how}

::: details Add the pattern to a page
1. Select **+** (Block inserter) at the top of the editor
2. Select the **Patterns** tab
3. Choose **Comparisons and tables**, or search for "comparison"
4. Select **Comparison cards**
5. Type in each empty field. The grey prompt says what goes there
:::

::: details Show or hide icons
1. Click the pattern's main heading, above the cards. Then select **Component settings** in the toolbar. This selects the comparison group, which holds the setting for all cards
2. Under **Pattern layout**, turn **Show icons** on or off
3. If you see **Header colour** instead, you selected one card. Select **Select parent block** once to select the group
:::

::: details Change a card's header colour
1. Click any text in the card, then select **Component settings** in the toolbar
2. Under **Pattern layout**, choose a **Header colour**
3. Repeat for each card. Each card has its own colour
:::

::: details Add an option
1. Select the pattern
2. Select **Add card** below the last option
3. Fill in the heading, introduction and Requirements list
:::

::: details Move, duplicate or remove a card
1. Click any text or image in the card
2. Below the last card, beside **Add card**, buttons for that card appear. A label like "Card 2 of 4" shows which one they change
3. Select **Move up**, **Move down**, **Duplicate card** or **Remove card…**
4. If you chose to remove it, select **Remove item** to confirm

The same buttons are in **Item actions** in the block toolbar. It shows while you work in the card.
:::

For headings, see [Add a heading](./write-text.md#add-a-heading). The steps are the same as anywhere else.

::: details Remove the whole pattern
1. Open **List View** (Document overview) at the top of the editor
2. Find "Comparison cards"
3. Select **Options** (⋮) beside it, then **Delete**
:::

### Fixes {#cc-fixes}

::: details Three cards show in two columns
Three cards need a wide space. On topic pages, comparisons can use extra width beside the text. In narrower spaces, and on phones, the cards wrap to two columns or one. <span class="src src-theme">Theme</span>
:::

::: details I turned icons off but they come back
Turning icons off hides them and keeps them for later. They do not show on the page while off. <span class="src src-theme">Theme</span>
:::

## Data table {#data-table}

A simple table with a title and column headings. The editor checks it before you publish.

<div class="variants"> <figure class="sample" data-slug="reference-table"><div class="sample-frame"><div class="sample-bar"><span class="sample-tag">Sample</span><span class="sample-label">Data table</span><span aria-label="Preview width for Data table" class="sample-views" role="group"><button aria-pressed="true" class="view-btn" data-width="" type="button">Desktop</button><button aria-pressed="false" class="view-btn" data-width="375" type="button">Mobile</button></span></div><div class="sample-stage"><iframe loading="lazy" src="samples/reference-table-1.html" title="Sample: Data table"></iframe></div></div></figure> </div>

### When to use it {#dt-when}

::: tip Use it for
- Data people compare across rows and columns <span class="src src-wsg">Web Style Guide</span>
:::

::: warning Use something else for
- Layout or lists. Use tables for tabular data only <span class="src src-wsg">Web Style Guide</span>
- Two options described in words: [Comparison cards](#comparison-cards) <span class="src src-rec">Recommendation</span>
:::

### Rules {#dt-rules}

- Give the table a title that says what it shows <span class="src src-theme">Theme</span>
- The pattern is only the table, with no section heading. If it starts a new section, add a heading above it <span class="src src-theme">Theme</span> <span class="src src-rec">Recommendation</span>
- Use one row of column headings <span class="src src-theme">Theme</span>
- Do not merge cells or put a table inside another table <span class="src src-theme">Theme</span>
- Never put a table in an accordion or a right-hand column box <span class="src src-wsg">Web Style Guide</span>
- Turn on row headings if the first column names each row <span class="src src-theme">Theme</span>
- A table you paste from another document becomes a Data table. Check its title and headings <span class="src src-theme">Theme</span>

### What you can change {#dt-change}

<div class="table-wrap"><table class="change"><thead><tr><th scope="col">Part</th><th scope="col">Options</th><th scope="col">How</th></tr></thead><tbody><tr><th scope="row">Title</th><td>Required</td><td>Type in <span class="ui">Table title (required)</span>, above the table <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">Row headings</th><td>On or off</td><td><span class="ui">Table headings</span>, then <span class="ui">First column contains row headings</span> <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">Rows and columns</th><td>Add or delete</td><td>Select a cell, then <span class="ui">Component settings</span>. Use <span class="ui">Table editing</span> at the top of the Block tab <span class="src src-theme">Theme</span></td></tr><tr><th scope="row">Cell text</th><td>Any text or numbers</td><td>Click a cell and type. Press Tab to go to the next cell and Shift+Tab to go back <span class="src src-theme">Theme</span></td></tr></tbody></table></div>

### How to {#dt-how}

::: details Add the pattern to a page
1. Select **+** (Block inserter) at the top of the editor
2. Select the **Patterns** tab
3. Choose **Comparisons and tables**, or search for "table"
4. Select **Data table**
5. Type in each empty field. The grey prompt says what goes there
:::

::: details Add a row or column
1. Click in a cell next to where you want it
2. Select **Component settings** in the toolbar. **Table editing** opens at the top of the Block tab
3. To add more than one row, type how many in **Rows to insert**, from 1 to 100
4. Choose **Insert row before**, **Insert row after**, **Insert column before** or **Insert column after**
:::

::: details Delete a row or column
1. Click in a cell in the row or column
2. Select **Component settings** in the toolbar
3. Under **Table editing**, choose **Delete row** or **Delete column**. Delete row removes one row at a time
:::

::: details Paste a table from another document
1. Copy the table from Word, Excel or a web page
2. Click an empty line in the page and paste. It becomes a Data table
3. Type a title in **Table title (required)**
4. Check the heading row. If the table had no headings, the theme adds an empty heading row. Fill it in
5. Fix anything the editor lists under Before publishing, like merged cells
:::

::: details Set the title
1. Select the table
2. Type the title in **Table title (required)**, above the table
:::

::: details Turn row headings on or off
1. Select the table
2. Open **Settings**, then the **Block** tab
3. Under **Table headings**, turn **First column contains row headings** on or off
:::

::: details Remove the whole pattern
1. Open **List View** (Document overview) at the top of the editor
2. Find "Data table"
3. Select **Options** (⋮) beside it, then **Delete**
:::

### Fixes {#dt-fixes}

::: details I see "Before publishing" warnings
The editor checks the table. Fix each item it lists, like a missing title or an empty heading. <span class="src src-theme">Theme</span>
:::

::: details I cannot turn off the heading row
That is expected. Data tables need one row of column headings. <span class="src src-theme">Theme</span>
:::

::: details I cannot delete the heading row or the last column
That is expected. A Data table always keeps its heading row and at least one column. <span class="src src-theme">Theme</span>
:::

::: details Table editing is missing, or the table has no checks
Older tables, and tables copied from other WordPress blocks, may use the standard WordPress table. Select the table, then under **Table headings**, select **Use Data table checks**. <span class="src src-theme">Theme</span>
:::

::: details Table editing buttons are greyed out
The buttons need even rows and no merged cells. Fix those first, or use the table toolbar instead. <span class="src src-theme">Theme</span>
:::
