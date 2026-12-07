# Keep patterns working

Patterns depend on their structure. A small change in the wrong place can break their layout or settings.

::: tip Do
- Change text, links, icons and images inside a pattern
- Use the pattern's own buttons, like **Add card**, **Item actions** or **Move up**, to add, move or remove items <span class="src src-theme">Theme</span>
- Use **Pattern layout** and other Block tab settings to change the layout <span class="src src-theme">Theme</span>
- Check the page in **Preview** on desktop and mobile <span class="src src-rec">Recommendation</span>
:::

::: warning Do not
- Ungroup a pattern or delete its outer group. Its layout settings and add buttons stop working <span class="src src-theme">Theme</span>
- Edit **Additional CSS class(es)** in the Advanced settings. The theme uses those classes to style the pattern <span class="src src-theme">Theme</span>
- Drag an item out of its pattern or into another one <span class="src src-theme">Theme</span>
- Change colours, fonts or spacing on pattern parts. Your styles override the theme's <span class="src src-theme">Theme</span>
- Pick a heading level to change its size. See [Heading levels](./heading-levels.md) <span class="src src-wsg">Web Style Guide</span>
- Publish with empty fields, placeholder images or empty links <span class="src src-theme">Theme</span>
:::

## Before you publish {#before-you-publish}

- The page title, Short introduction and location are right
- Written for and Applies to terms are right
- No empty fields remain, including in copied content
- Every card, tile, row and task link goes somewhere
- Placeholder images are replaced, with alternative text where the image adds meaning
- No [red exclamation marks](./editor-basics.md#editing-suggestions) are left in the editor
- Heading levels follow the page structure. Check them in the [Outline](./heading-levels.md#check-heading-order)
- There is no more than one [callout](./notices-and-callouts.md#callout) or [notice](./notices-and-callouts.md#notice) on a screen
- Notices have a plan for when they come down
- Every link and document opens the right place. Document links show the file type and size
- HTML anchors are unique on the page, and links to them work
- Images have alternative text where they add meaning. Videos with speech have captions
- Data tables have a title
- Related pages and the site menu show what you expect
- The page looks right in **Preview** on desktop and mobile
- Your team's content review is done

To publish, see [Save, preview and publish](./save-publish.md). For other problems, see [Troubleshooting and help](./troubleshooting.md).

## Fixes {#pattern-fixes}

::: details A pattern lost its layout or buttons
Press Ctrl+Z (Cmd+Z on a Mac) to undo the last change.

If that does not work, insert a fresh copy of the pattern, move your content into it, then delete the broken one.
:::

::: details I need an earlier version of the page
1. Open **Settings**, then the **Page** tab
2. Select **Revisions**. The screen you see depends on your WordPress version
3. Move through the saved versions with the slider, find the one you want, then select **Restore** or **Restore This Revision**
4. Check the page settings afterwards, like the parent page, Related pages and Written for terms. Restoring is meant for the title and content
:::

::: details Pattern layout or the add button is missing
You have a heading or paragraph selected. Select **Component settings** in the toolbar instead. <span class="src src-theme">Theme</span>
:::

::: details An item will not move where I want it
Use the pattern's own **Move up** and **Move down** buttons. For cards, tiles, rows and columns, they show beside the Add button below the last item. For steps, tabs, accordion panels and sections, they show at the bottom of each item. Each pattern's How to section says which. Items cannot move between patterns. <span class="src src-theme">Theme</span>
:::
