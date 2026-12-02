# Select, move and copy

Content is made of blocks. Some blocks hold other blocks, like a card that holds a heading and a paragraph. List View shows how they fit together.

## See where content sits {#list-view}

::: details Use List View
1. Select **List View** at the top left. Some versions call it **Document overview**
2. Expand a pattern to see the blocks inside it
3. Select a name in the list to select that block on the page
:::

To select a whole pattern, or one item in it, see [Select a pattern or its parts](./editor-basics.md#select-a-pattern).

## Add content between blocks {#add-between}

::: details Add a block between two blocks
1. Point at the space between the 2 blocks until a **+** appears
2. Select the **+**, then choose a block or pattern
:::

::: details Add content before or after a pattern
1. Select the whole pattern with **Select entire pattern**. See [Select a pattern or its parts](./editor-basics.md#select-a-pattern)
2. Open **Options (⋮)** in the block toolbar
3. Choose **Add before** or **Add after**
4. Type your text, or type "/" to choose a block
:::

If the new content lands inside a card, step or panel, undo it. Then select the whole pattern and try again. List View shows where it went.

## Move, duplicate or delete a block {#move-blocks}

::: details Move a block
1. Select the block
2. Select **Move up** or **Move down** in the block toolbar. You can also drag it by the handle beside the block icon
:::

::: details Duplicate or delete a block
1. Select the block
2. Open **Options (⋮)** in the block toolbar
3. Choose **Duplicate** or **Delete**
:::

- Items inside theme patterns, like cards and steps, use the pattern's own buttons. See [Select a pattern or its parts](./editor-basics.md#select-a-pattern) <span class="src src-theme">Theme</span>
- After duplicating, check the copy's text, links and HTML anchors. Two headings on one page cannot share an anchor <span class="src src-rec">Recommendation</span>

## Copy a pattern to another page {#copy-to-page}

::: details Copy a pattern to another page
1. Select the whole pattern with **Select entire pattern**
2. Open **Options (⋮)** and choose **Copy**
3. Open the other page
4. Click an empty paragraph that is not inside another pattern
5. Press Ctrl+V (Cmd+V on a Mac)
:::

This copies the content and layout only. Set the other page's title, introduction, location and Written for terms separately. See [Page settings](./page-parts.md#page-settings).

## Shared and synced content {#shared-content}

Most content belongs to one page. Some is shared, so a change shows on every page that uses it.

<div class="table-wrap"><table class="change ref-table"><thead><tr><th scope="col">Content</th><th scope="col">When you edit it</th></tr></thead><tbody><tr><th scope="row">A pattern you inserted from the theme</th><td>Only that copy changes</td></tr><tr><th scope="row">A pattern you copied or duplicated</th><td>Only that copy changes</td></tr><tr><th scope="row">A synced pattern. It has a purple outline and icon</th><td>Every page that uses it changes</td></tr><tr><th scope="row">The header, footer or site notice</th><td>Every page changes. Only site admins can edit these. See <a href="./notices-and-callouts.html#notice">Notices</a> for the site <a href="./notices-and-callouts.html#notice">notice</a></td></tr></tbody></table></div>

To change a synced pattern on one page only, select it, then **Detach** in the toolbar. That page gets its own copy, and later changes to the synced pattern do not reach it.
