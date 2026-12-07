# Troubleshooting and help

Fixes for common problems in the editor, and how to get help.

## Editor problems {#editor-problems}

::: details A red exclamation mark shows beside a block
The theme found a skipped heading level or a link that goes to "#". Point at the mark to read what it found. See [Red exclamation marks](./editor-basics.md#editing-suggestions). <span class="src src-theme">Theme</span>
:::

::: details I cannot find the settings
Select **Settings**, the square icon at the top right, to open the sidebar. Use the **Page** tab for the whole page and the **Block** tab for what you selected.

For a theme pattern, select **Component settings** in the toolbar. Check what you selected in **List View**. <span class="src src-theme">Theme</span>

If the toolbars are hidden, you may be in distraction free mode. Open **Options (⋮)** at the top right and turn off **Distraction free**.
:::

::: details Someone else is editing this page
WordPress shows a message when another editor has the page open. Contact them before you go further.

Selecting **Take over** stops their editing, and they may lose unsaved work.
:::

::: details I do not know how to use or edit a pattern
This guide walks you through how to edit each pattern. **[Find the pattern instructions](./index.md#pattern-finder)** to learn what you can modify on a pattern, and how to make those changes.
:::

::: details New content landed inside a card or panel
Undo it with Ctrl+Z (Cmd+Z on a Mac). Then see [Add content between blocks](./select-move.md#add-between).
:::

### A pattern ended up inside another pattern {#nested-pattern}

This can happen when you add a pattern while text inside another pattern is selected. Check **List View**: the inner pattern shows indented under the outer one.

::: details Move a pattern out of another pattern
1. Click any text in the inner pattern, then select **Select entire pattern** in the toolbar. This selects only the inner pattern <span class="src src-theme">Theme</span>
2. Drag it out by the handle in the toolbar, to a spot above or below the outer pattern. Watch for the blue line that shows where it will land
3. Check **List View**. The pattern should now line up with the outer pattern, not sit under it

**Move up** and **Move down** do not work here. They only move the pattern around inside the outer pattern.

If dragging is hard, delete the inner pattern instead. Then select the outer pattern, open **Options (⋮)**, choose **Add after**, and add the pattern again. See [Add content between blocks](./select-move.md#add-between).
:::

::: details A block says it has unexpected or invalid content
Copy the block's text somewhere safe first, and note the exact message.

Then try **Attempt recovery**. If that does not fix it, ask your site admin. For theme patterns, see [Keep patterns working](./keep-patterns-working.md#pattern-fixes).
:::

## Saving and publishing problems {#saving-problems}

::: details My changes are not showing on the live page
Check that you saved, and that the page is published, not a draft. Check you're looking at the right page.

Press Ctrl+F5 to reload. If the old content still shows, send your site admin the page address and what should have changed.
:::

::: details The page will not save
Keep the editor open. Do not refresh or sign out yet.

Copy your new content somewhere safe, and note the error message. Check your internet connection, then try again.

If it still fails, contact your site admin.
:::

### I need an earlier version {#earlier-version}

See [I need an earlier version of the page](./keep-patterns-working.md#pattern-fixes). Restoring brings back the title, content and Short introduction. Other page settings, like the parent page, Related pages or Written for terms, may not match the version you restored. Check them afterwards. <span class="src src-theme">Theme</span>

## Get help {#get-help}

Contact your site admin. They can help with:

- Content and publishing questions
- New Written for and Applies to terms
- Permissions and access
- Redirects and retired pages
- Technical errors

Include:

- The page address
- What you were trying to do
- What happened, and the exact error message
- A screenshot, if it helps
