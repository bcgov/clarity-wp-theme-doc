# Heading levels

Headings show how a page is organized. People who use screen readers move around the page by heading, so the levels need to be right. <span class="src src-wsg">Web Style Guide</span>

## Rules {#heading-rules}

- The page title is the H1. The theme adds it, so do not add another <span class="src src-theme">Theme</span>
- Use H2 for main sections, H3 under an H2, and H4 under an H3 <span class="src src-wsg">Web Style Guide</span>
- Avoid H5 and H6 <span class="src src-wsg">Web Style Guide</span>
- Never skip a level <span class="src src-wsg">Web Style Guide</span>
- Give sections that sit side by side the same level. Two H3 sections under one H2 are both H3 <span class="src src-wsg">Web Style Guide</span>
- Choose the level by the page structure, not by how big it looks <span class="src src-rec">Recommendation</span>
- Make headings specific but brief: "Apply for a fishing licence," not "Apply" <span class="src src-wsg">Web Style Guide</span>
- Use sentence case. Do not end a heading with punctuation unless it is a question <span class="src src-wsg">Web Style Guide</span>
- Do not bold, italicize or underline headings <span class="src src-wsg">Web Style Guide</span>

## Headings in patterns {#headings-in-patterns}

Many patterns start with an H2 section heading and an H3 heading for each item. Change them to fit where you put the pattern. <span class="src src-rec">Recommendation</span>

<div class="table-wrap"><table class="change ref-table"><thead><tr><th scope="col">Where you put the pattern</th><th scope="col">The pattern's section heading</th><th scope="col">Item headings</th></tr></thead><tbody><tr><th scope="row">As a new main section</th><td>Keep it as H2</td><td>H3</td></tr><tr><th scope="row">Inside an H2 section</th><td>Delete it, or change it to H3</td><td>H3 if you deleted it, H4 if you kept it as H3</td></tr><tr><th scope="row">Inside an H3 section</th><td>Delete it</td><td>H4</td></tr></tbody></table></div>

Box patterns, like callouts, notices and cards, start with an H3. Set it one level below the heading of the section the box sits in. <span class="src src-rec">Recommendation</span>

Tab labels, resource tab names, event dates and featured update titles also start at H3. Change them with the **Heading level** setting, not the toolbar. <span class="src src-theme">Theme</span>

## How the theme shows headings {#how-headings-look}

- H2 headings in the main content are large, with a short gold line above <span class="src src-theme">Theme</span>
- Headings inside cards, panels, boxes and coloured groups have no gold line <span class="src src-theme">Theme</span>
- H3 and lower headings have no gold line <span class="src src-theme">Theme</span>
- In regular content, each level is a step smaller: H2, then H3, then H4 <span class="src src-theme">Theme</span>
- In boxes and cards, the first heading keeps the box's heading size at any level. Changing its level does not change how it looks <span class="src src-theme">Theme</span>
- [On this page](./page-parts.md#on-this-page) lists H2 headings only. It skips headings inside accordion panels, tab labels and event dates <span class="src src-theme">Theme</span>

## Check the heading order {#check-heading-order}

The Outline shows every heading on the page in order, so you can check the levels at once.

::: details Check the heading order with the Outline
1. Select **List View** at the top left. Some versions call it **Document overview**
2. Select the **Outline** tab
3. Check that each heading is indented under the one it belongs to, and that no level is skipped. WordPress marks skipped levels
4. Select a heading in the Outline to go to it, then change its level in the toolbar
:::

- The Outline lists heading blocks only. Tab labels, resource tab names, event dates and featured update titles use the Heading level setting, so they do not show. Check those by hand <span class="src src-theme">Theme</span>
- Accordion panel titles are not headings, so they do not show either. [On this page](./page-parts.md#on-this-page) skips them too <span class="src src-theme">Theme</span>
- The theme also puts a [red exclamation mark](./editor-basics.md#editing-suggestions) beside a heading that skips a level, right in the page <span class="src src-theme">Theme</span>

## How to change a heading level {#change-heading-level}

To add a new heading, see [Add a heading](./write-text.md#add-a-heading). To link to a heading, see [Link to a section of a page](./links-anchors.md#link-to-section).

::: details Change a heading level
1. Select the heading
2. In the toolbar, select the heading level button
3. Choose the level that fits the page structure
:::

## Fixes {#heading-fixes}

::: details A heading looks too big or too small
Check the level first. It should be one level below the heading of the section it belongs to. Sections side by side use the same level.

If the level is right, leave it. Do not pick a level for its size. <span class="src src-wsg">Web Style Guide</span>
:::

::: details I cannot change a tab, date or update heading in the toolbar
These headings use the **Heading level** setting. Select the tab, date or update, open **Settings**, then the **Block** tab. <span class="src src-theme">Theme</span>
:::

::: details The gold line is missing above my heading
The line only shows above H2 headings in the main content. It does not show inside cards, panels or boxes. <span class="src src-theme">Theme</span>
:::

::: details I want to remove the gold line
You cannot turn it off. It marks every H2 section heading in the main content. <span class="src src-theme">Theme</span>
:::

::: details A heading is missing from On this page
The list shows H2 headings only, and skips headings inside accordion panels. See [On this page](./page-parts.md#on-this-page). <span class="src src-theme">Theme</span>
:::
