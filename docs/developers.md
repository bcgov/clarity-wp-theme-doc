# Maintaining the theme

What developers need to know to look after Clarity, beyond what the code shows. Written for theme version 2.15.10.

## Start here {#dev-start}

Clarity is a WordPress block theme. It has no build step: the PHP, CSS and JavaScript in the repository are what WordPress loads. <span class="src src-theme">Theme</span>

<div class="table-wrap"><table class="change ref-table"><thead><tr><th scope="col">Layer</th><th scope="col">What it is</th><th scope="col">Where it lives</th></tr></thead><tbody><tr><th scope="row">Design settings</th><td>Colours, fonts and spacing from the B.C. Design System, plus WordPress settings</td><td><code>theme.json</code>, <code>assets/css/design-tokens.css</code>, <code>theme-sources.json</code></td></tr><tr><th scope="row">Templates</th><td>Page layouts: Topic page, Navigation page, home page, search and others</td><td><code>templates/</code>, <code>parts/</code></td></tr><tr><th scope="row">Template blocks</th><td>Parts the theme fills in on the server: page title, breadcrumbs, On this page, Navigation cards, related pages</td><td><code>inc/page-*.php</code>, <code>inc/reading-navigation.php</code></td></tr><tr><th scope="row">Content blocks</th><td>Steps, <a href="./tabs-and-accordions.html#audience-tabs">Audience tabs</a>, resource tabs, Content sections, <a href="./news-and-events.html#featured-update">Featured update</a>, <a href="./news-and-events.html#event-agenda">Event agenda</a> and Component icon</td><td><code>inc/components.php</code>, <code>inc/content-sections.php</code>, <code>assets/js/component-blocks.js</code></td></tr><tr><th scope="row">Patterns</th><td>67 pattern files. 46 show in the inserter. 21 are hidden to keep older content working</td><td><code>patterns/</code></td></tr><tr><th scope="row">Editor tools</th><td>Pattern layout, Item actions, add buttons, Component settings, the Links panel, page settings, Create a page and block access</td><td><code>assets/js/</code>, <code>inc/editor-settings.php</code>, <code>inc/block-access.php</code></td></tr></tbody></table></div>

- Release notes are in `docs/release-notes.md`. The version is in `style.css` <span class="src src-theme">Theme</span>
- Automated tests need Node.js 24.18 or later and npm 11.16 or later. Run `npm ci` once, then `npm test`. GitHub runs the same tests on every pull request <span class="src src-theme">Theme</span>
- `node_modules/` and `test-results/` are for development only. Keep them out of the theme ZIP <span class="src src-theme">Theme</span>

## What a change affects {#dev-change-impact}

Some changes reach every page right away. Others only reach new content. Check this before you change anything. <span class="src src-theme">Theme</span>

<div class="table-wrap"><table class="change ref-table"><thead><tr><th scope="col">If you change…</th><th scope="col">It affects…</th><th scope="col">Watch for</th></tr></thead><tbody><tr><th scope="row">A pattern's starting content</th><td>New insertions only. Pages already using the pattern keep their content</td><td>Update the guide sample and placeholders</td></tr><tr><th scope="row">CSS</th><td>Every page, right away</td><td>Check every pattern that uses the class, on desktop and mobile</td></tr><tr><th scope="row">A server render function</th><td>Every page that uses the block, right away</td><td>Saved content stays the same. Only the output changes</td></tr><tr><th scope="row">A class name or saved block structure</th><td>Can break saved content and the editor tools that look for the class</td><td>Keep the old class working, or migrate saved content</td></tr><tr><th scope="row">A block attribute</th><td>Existing blocks use the default</td><td>Make the default match the old behaviour</td></tr><tr><th scope="row">An editor label or setting name</th><td>Editors, and every guide step that names it</td><td>See the <a href="#dev-guide-impact">guide impact checklist</a></td></tr></tbody></table></div>

## Pattern names in the code {#dev-name-map}

Each pattern has a name in the inserter, a file name and a class name. Older names also show up in the code, like quick tiles for [Cards: icon links](./cards-and-panels.md#icon-link-cards), and roadmap for [Steps: horizontal](./steps-and-processes.md#steps). <span class="src src-theme">Theme</span>

<div class="table-wrap"><table class="change ref-table dev-map"><thead><tr><th scope="col">Inserter name</th><th scope="col">File</th><th scope="col">Class that owns its settings</th><th scope="col">Theme block</th><th scope="col">Add button</th></tr></thead><tbody><tr><th scope="row"><a href="./tabs-and-accordions.html#accordions">Accordion: group</a></th><td><code>patterns/accordion-group.php</code></td><td><code>bc-accordion-group</code></td><td>None</td><td><span class="ui">Add accordion panel</span></td></tr><tr><th scope="row"><a href="./tabs-and-accordions.html#accordions">Accordion: single panel</a></th><td><code>patterns/accordion-item.php</code></td><td><code>bc-accordion-item</code></td><td>None</td><td>None</td></tr><tr><th scope="row"><a href="./tabs-and-accordions.html#audience-tabs">Audience tabs</a></th><td><code>patterns/audience-tabs.php</code></td><td>None</td><td><code>bcgov-clarity/audience-tabs</code></td><td><span class="ui">Add tab</span></td></tr><tr><th scope="row"><a href="./notices-and-callouts.html#callout">Callout: text only</a></th><td><code>patterns/callout-paragraph.php</code></td><td><code>bc-component-callout</code></td><td>None</td><td>None</td></tr><tr><th scope="row"><a href="./notices-and-callouts.html#callout">Callout: with heading</a></th><td><code>patterns/callout-box.php</code></td><td><code>bc-component-callout</code></td><td>None</td><td>None</td></tr><tr><th scope="row"><a href="./cards-and-panels.html#icon-link-cards">Cards: icon links</a></th><td><code>patterns/quick-action-tiles.php</code></td><td><code>bc-quick-tiles</code></td><td>None</td><td><span class="ui">Add card</span></td></tr><tr><th scope="row"><a href="./cards-and-panels.html#sublink-cards">Cards: icons and sublinks</a></th><td><code>patterns/navigation-icons.php</code></td><td><code>bc-navigation-icons-grid</code></td><td>None</td><td><span class="ui">Add card</span></td></tr><tr><th scope="row"><a href="./cards-and-panels.html#link-cards">Cards: image links</a></th><td><code>patterns/image-card-grid.php</code></td><td><code>bc-image-card-grid</code></td><td>None</td><td><span class="ui">Add card</span></td></tr><tr><th scope="row"><a href="./cards-and-panels.html#sublink-cards">Cards: images and sublinks</a></th><td><code>patterns/navigation-image.php</code></td><td><code>bc-navigation-image-grid</code></td><td>None</td><td><span class="ui">Add card</span></td></tr><tr><th scope="row"><a href="./cards-and-panels.html#link-cards">Cards: text links</a></th><td><code>patterns/related-topics.php</code></td><td><code>bc-component-related</code></td><td>None</td><td><span class="ui">Add card</span></td></tr><tr><th scope="row"><a href="./lists-and-checklists.html#before-start">Checklist: before you start</a></th><td><code>patterns/before-you-start.php</code></td><td><code>bc-before-start</code></td><td>None</td><td>None</td></tr><tr><th scope="row"><a href="./lists-and-checklists.html#icon-checklist">Checklist: with icon</a></th><td><code>patterns/icon-and-checklist.php</code></td><td><code>bc-feature-list</code></td><td>None</td><td><span class="ui">Add checklist</span></td></tr><tr><th scope="row"><a href="./comparisons-and-tables.html#comparison-cards">Comparison cards</a></th><td><code>patterns/comparison-cards.php</code></td><td><code>bc-comparison-cards</code></td><td>None</td><td><span class="ui">Add card</span></td></tr><tr><th scope="row"><a href="./contact-and-support.html#contact">Contact and support</a></th><td><code>patterns/contact-and-support.php</code></td><td><code>bc-component-support</code></td><td>None</td><td>None</td></tr><tr><th scope="row"><a href="./contact-and-support.html#contact-details">Contact: structured details</a></th><td><code>patterns/contact-details.php</code></td><td><code>bc-component-support</code></td><td>None</td><td>None</td></tr><tr><th scope="row"><a href="./comparisons-and-tables.html#data-table">Data table</a></th><td><code>patterns/reference-table.php</code></td><td><code>bc-reference-table</code></td><td>None</td><td>None</td></tr><tr><th scope="row"><a href="./news-and-events.html#event-agenda">Event agenda</a></th><td><code>patterns/event-agenda.php</code></td><td>None</td><td><code>bcgov-clarity/agenda</code></td><td><span class="ui">Add date group, Add session</span></td></tr><tr><th scope="row"><a href="./news-and-events.html#featured-update">Featured update</a></th><td><code>patterns/featured-update.php</code></td><td>None</td><td><code>bcgov-clarity/featured-update</code></td><td>None</td></tr><tr><th scope="row"><a href="./text-and-columns.html#heading-and-paragraph">Heading and paragraph</a></th><td><code>patterns/heading-and-paragraph.php</code></td><td><code>bc-heading-paragraph</code></td><td>None</td><td>None</td></tr><tr><th scope="row"><a href="./text-and-columns.html#icon-and-text">Icon and text</a></th><td><code>patterns/icon-and-text.php</code></td><td><code>bc-icon-text</code></td><td>None</td><td>None</td></tr><tr><th scope="row"><a href="./text-and-columns.html#icon-summaries">Icon summaries</a></th><td><code>patterns/icon-information-list.php</code></td><td><code>bc-icon-list</code></td><td>None</td><td><span class="ui">Add summary</span></td></tr><tr><th scope="row"><a href="./images-and-introductions.html#intro-image">Introduction: image and text</a></th><td><code>patterns/image-and-text-introduction.php</code></td><td><code>bc-media-feature</code></td><td>None</td><td>None</td></tr><tr><th scope="row"><a href="./images-and-introductions.html#intro-split">Introduction: split text</a></th><td><code>patterns/split-introduction.php</code></td><td><code>bc-split-introduction</code></td><td>None</td><td>None</td></tr><tr><th scope="row"><a href="./links.html#links-compact">Links: compact list</a></th><td><code>patterns/quick-access-links.php</code></td><td><code>bc-quick-links-list</code></td><td>None</td><td><span class="ui">Add link</span></td></tr><tr><th scope="row"><a href="./links.html#links-rows">Links: icon rows</a></th><td><code>patterns/icon-link-rows.php</code></td><td><code>bc-link-rows</code></td><td>None</td><td><span class="ui">Add link</span></td></tr><tr><th scope="row"><a href="./links.html#links-tasks">Links: task list with introduction</a></th><td><code>patterns/task-links-panel.php</code></td><td><code>bc-task-panel</code></td><td>None</td><td>None</td></tr><tr><th scope="row"><a href="./lists-and-checklists.html#list-columns">Lists: columns</a></th><td><code>patterns/three-column-lists.php</code></td><td><code>bc-three-column-grid</code></td><td>None</td><td><span class="ui">Add column</span></td></tr><tr><th scope="row"><a href="./notices-and-callouts.html#notice">Notice: error</a></th><td><code>patterns/error-notice.php</code></td><td><code>bc-notice</code></td><td>None</td><td>None</td></tr><tr><th scope="row"><a href="./notices-and-callouts.html#notice">Notice: information</a></th><td><code>patterns/information-notice.php</code></td><td><code>bc-notice</code></td><td>None</td><td>None</td></tr><tr><th scope="row"><a href="./notices-and-callouts.html#notice">Notice: success</a></th><td><code>patterns/success-notice.php</code></td><td><code>bc-notice</code></td><td>None</td><td>None</td></tr><tr><th scope="row"><a href="./notices-and-callouts.html#notice">Notice: warning</a></th><td><code>patterns/warning-notice.php</code></td><td><code>bc-notice</code></td><td>None</td><td>None</td></tr><tr><th scope="row"><a href="./cards-and-panels.html#outlined-text-card">Outlined text card</a></th><td><code>patterns/outlined-text-card.php</code></td><td><code>bc-component-card</code></td><td>None</td><td>None</td></tr><tr><th scope="row"><a href="./cards-and-panels.html#panels">Panels: icon links</a></th><td><code>patterns/navigation-panels.php</code></td><td><code>bc-navigation-panels-grid</code></td><td>None</td><td><span class="ui">Add panel</span></td></tr><tr><th scope="row"><a href="./steps-and-processes.html#steps">Steps: cards</a></th><td><code>patterns/numbered-step-cards.php</code></td><td>None</td><td><code>bcgov-clarity/steps</code></td><td><span class="ui">Add step</span></td></tr><tr><th scope="row"><a href="./steps-and-processes.html#steps">Steps: connected</a></th><td><code>patterns/numbered-steps.php</code></td><td>None</td><td><code>bcgov-clarity/steps</code></td><td><span class="ui">Add step</span></td></tr><tr><th scope="row"><a href="./steps-and-processes.html#steps">Steps: horizontal</a></th><td><code>patterns/icon-roadmap.php</code></td><td>None</td><td><code>bcgov-clarity/steps</code></td><td><span class="ui">Add step</span></td></tr><tr><th scope="row"><a href="./steps-and-processes.html#steps">Steps: simple</a></th><td><code>patterns/simple-steps.php</code></td><td>None</td><td><code>bcgov-clarity/steps</code></td><td><span class="ui">Add step</span></td></tr><tr><th scope="row"><a href="./tabs-and-accordions.html#resource-tabs">Tabs: resource cards</a></th><td><code>patterns/tabbed-resource-cards.php</code></td><td><code>bc-image-card-grid</code></td><td><code>bcgov-clarity/resource-tabs</code></td><td><span class="ui">Add tab, Add card</span></td></tr><tr><th scope="row"><a href="./text-and-columns.html#text-columns">Text columns</a></th><td><code>patterns/text-columns.php</code></td><td><code>bc-three-column-grid</code></td><td>None</td><td><span class="ui">Add column</span></td></tr></tbody></table></div>

## Page data {#dev-page-data}

Page settings are saved as page meta and two term lists. WordPress's own excerpt, parent and order are used too. <span class="src src-theme">Theme</span>

<div class="table-wrap"><table class="change ref-table"><thead><tr><th scope="col">Saved as</th><th scope="col">Editors see it as</th><th scope="col">Values</th></tr></thead><tbody><tr><th scope="row"><code>_bc_menu_visibility</code></th><td>Visibility in the site menu</td><td><code>branch</code> (default), <code>page</code> or <code>hidden</code></td></tr><tr><th scope="row"><code>_bc_guide_start</code></th><td>This page starts a guide</td><td>True or false</td></tr><tr><th scope="row"><code>_bc_related_pages</code></th><td>Related pages</td><td>A list of page IDs, in order</td></tr><tr><th scope="row"><code>_bc_navigation_panels</code></th><td>Show a contents list for this page and Show section pages, on Topic pages</td><td><code>both</code> (default), <code>page</code>, <code>section</code> or <code>none</code></td></tr><tr><th scope="row"><code>_bc_hub_section_menu</code></th><td>Show section pages, on Navigation pages with a parent</td><td>True or false. Off to start</td></tr><tr><th scope="row"><code>_bc_page_icon</code></th><td>Page icon</td><td>Any theme icon name. <code>document</code> to start</td></tr><tr><th scope="row"><code>_bc_title_style</code></th><td>Page title presentation, on the home page and older templates</td><td><code>plain</code>, <code>image-compact</code>, <code>image-tall</code>, <code>solid-compact</code> or <code>solid-tall</code></td></tr><tr><th scope="row"><code>_bc_navigation_cards</code></th><td>Child page card style. Hidden on current templates</td><td><code>standard</code> to start</td></tr><tr><th scope="row"><code>_bc_template_backup</code></th><td>Not shown. Saved when Theme setup moves a page to a new template, so it can be restored</td><td>The old template and title style</td></tr><tr><th scope="row"><code>bc_audience</code></th><td>Written for</td><td>Terms. Site admins create them. Editors pick existing ones</td></tr><tr><th scope="row"><code>bc_applicability</code></th><td>Applies to</td><td>Terms. Site admins create them. Editors pick existing ones</td></tr><tr><th scope="row">Excerpt</th><td>Short introduction</td><td>Plain text</td></tr></tbody></table></div>

## Full-width banners {#dev-full-width}

Only the home page has a full-width banner. It stretches to the edges of the screen, and its text lines up with the page content. <span class="src src-theme">Theme</span>

::: details Make a full-width banner on the home page
1. Edit the home page. Open **Settings**, then the **Page** tab
2. Open **Page title**, then choose a **Presentation**: **Taller image**, **Compact image**, **Taller solid colour** or **Compact solid colour**
3. For an image presentation, choose an image in **Page image (optional)**
4. Edit the title and **Short introduction**, then save
:::

Topic and Navigation pages use fixed title styles, so editors cannot add a banner there. The four Banner patterns are hidden. They stay only so older pages keep working. <span class="src src-theme">Theme</span>

To offer a banner on other pages, these are the options. They have not been tested:

- In the Site Editor, make a template without a fixed title. Its **Page title and introduction** block then offers **Presentation** and a title image. The banner fits the page width, not the screen <span class="src src-theme">Theme</span>
- For edge-to-edge, add a template class with full-width rules like the home page's, in `assets/css/page-layouts.css`. Add a test for it <span class="src src-rec">Recommendation</span>
- Avoid Additional CSS for this. It is not tested, and it is easy to lose in an update <span class="src src-rec">Recommendation</span>

Whatever you choose, keep text on a solid background, and keep the heading level right for the page. <span class="src src-wsg">Web Style Guide</span>

## Optional page workflow {#dev-workflow}

The theme works with the B.C. page workflow plugin. When the plugin is active, **Create a page** is turned off and some page settings are not available. The guide's [Save, preview and publish](./save-publish.md) steps assume the plugin is not active. Update them if a site turns it on. <span class="src src-theme">Theme</span>

## Header, footer, site menu and site notice {#dev-site-parts}

These are shared template parts. Changing them changes every page. They need access to edit templates. <span class="src src-theme">Theme</span>

<div class="table-wrap"><table class="change ref-table"><thead><tr><th scope="col">Part</th><th scope="col">What to change</th><th scope="col">Where</th></tr></thead><tbody><tr><th scope="row">Site menu</th><td>The top-level topics, their labels and an optional support link. Select the <span class="ui">Mega menu</span> block, then use <span class="ui">Menu settings</span> and <span class="ui">Add a section</span></td><td><span class="ui">Appearance</span>, <span class="ui">Editor</span>, <span class="ui">Patterns</span>, <span class="ui">Template parts</span>, <span class="ui">Header</span></td></tr><tr><th scope="row">Site notice</th><td>A message at the top of every page. For the steps, see <a href="./notices-and-callouts.html#notice">Notices</a></td><td><span class="ui">Template parts</span>, <span class="ui">Site notice</span></td></tr><tr><th scope="row">Footer</th><td>Footer links and text</td><td><span class="ui">Template parts</span>, <span class="ui">Footer</span></td></tr><tr><th scope="row">Home page</th><td>The banner and home content. See <a href="#dev-full-width">Full-width banners</a></td><td>The home page, and the Home template</td></tr></tbody></table></div>

- Pages appear in the site menu from their parent pages. Editors control each page with Visibility in the site menu <span class="src src-theme">Theme</span>
- A custom template that leaves out the shared header also leaves out the site menu and site [notice](./notices-and-callouts.md#notice) <span class="src src-theme">Theme</span>

## Icons, fonts and design tokens {#dev-icons}

- Versions of the B.C. Design System tokens, BC Sans and Font Awesome are listed in `theme-sources.json`. Their licences are in `licenses/` and `THIRD-PARTY-NOTICES.txt` <span class="src src-theme">Theme</span>
- The theme bundles only the Font Awesome icons it uses. Each icon has a label, a group and search words in `inc/components.php` <span class="src src-theme">Theme</span>
- To add an icon, add its artwork and its entry with a label, group and search words. Then rebuild the guide so [Icons](./icons.md) shows it <span class="src src-rec">Recommendation</span>
- Icons are decorative. Text next to an icon must carry the meaning <span class="src src-wsg">Web Style Guide</span>

## Guide impact checklist {#dev-guide-impact}

Check this list for every theme change. If any item applies, update and rebuild the guide. <span class="src src-rec">Recommendation</span>

- A button, setting, panel or field label changed or moved
- A pattern was added, removed, renamed, hidden or moved to another category, including Common patterns
- A pattern's starting content changed, like its heading, placeholder text or number of items
- A pattern's look changed in a way people would [notice](./notices-and-callouts.md#notice)
- A page setting, page type or page layout changed
- A rule changed, like when a card is clickable as a whole
- A block was added to or removed from the blocks editors can add
- An icon was added, removed or renamed

## Adding or changing a pattern {#dev-new-pattern}

- Name it like the others: the kind of thing, then a colon and the variation, like [Cards: image links](./cards-and-panels.md#link-cards) <span class="src src-rec">Recommendation</span>
- Give it a category, search words and a one-sentence description <span class="src src-theme">Theme</span>
- Write starting content in plain language that shows the right way to use it <span class="src src-wsg">Web Style Guide</span>
- Start box headings at H3, and let editors change the level. See [Heading levels](./heading-levels.md) <span class="src src-rec">Recommendation</span>
- Name add buttons after the item, like Add card or Add link <span class="src src-rec">Recommendation</span>
- If it has settings, make Component settings find them <span class="src src-theme">Theme</span>
- Make it work without colour, on a phone, with a keyboard and with a screen reader <span class="src src-wsg">Web Style Guide</span>
- Add a test, then update the guide. See [Guide impact checklist](#dev-guide-impact) <span class="src src-rec">Recommendation</span>
- Hide a pattern instead of deleting it if pages already use it <span class="src src-theme">Theme</span>

## Rules the theme must keep {#dev-rules}

These come from the B.C. Web Style Guide and the B.C. Design System. Editors rely on the theme to keep them. <span class="src src-wsg">Web Style Guide</span>

- The page title is the only H1. Headings follow the page structure. See [Heading levels](./heading-levels.md)
- Icons are decorative. See [Icons](./icons.md)
- A card is clickable as a whole only when it has one link. See [Link cards](./cards-and-panels.md#link-cards)
- Link text, button labels and starting content make sense on their own
- Text keeps enough contrast against its background, including on coloured headers and banners
- Content that starts hidden, in tabs or [accordions](./tabs-and-accordions.md#accordions), is still reachable with a keyboard and screen reader

## Why it works this way {#dev-why}

<div class="table-wrap"><table class="change ref-table"><thead><tr><th scope="col">Behaviour</th><th scope="col">Reason</th></tr></thead><tbody><tr><th scope="row">Notice icons follow the notice type</th><td>So the icon always matches the meaning. Editors cannot pick a misleading icon</td></tr><tr><th scope="row">A second link turns off the whole-card link</th><td>So every link in a card stays clickable for mouse users</td></tr><tr><th scope="row">Editors can add only some blocks</th><td>Fewer choices, and fewer blocks that break the design. It's a trial</td></tr><tr><th scope="row">Topic pages have a fixed reading width</th><td>Long lines are hard to read. Comparisons can still use more width</td></tr><tr><th scope="row">Topic and Navigation pages have fixed title styles</th><td>Pages of the same type look and work the same</td></tr><tr><th scope="row">Common patterns in the inserter</th><td>A short starting set for most editors. Each pattern stays in its own category too</td></tr><tr><th scope="row">Hidden patterns are kept</th><td>Older pages still use them. Deleting them would break those pages</td></tr><tr><th scope="row">The Navigation cards block cannot be deleted</th><td>So a Navigation page always lists its child pages. Site admins can unlock it. If the block is missing, the template adds the cards after the content</td></tr></tbody></table></div>

## Testing on the development site {#dev-testing}

The automated tests do not check how pages look, colour contrast, screen readers or full keyboard use. Check these on the development site. <span class="src src-theme">Theme</span>

<div class="table-wrap"><table class="change ref-table"><thead><tr><th scope="col">Page</th><th scope="col">Check</th></tr></thead><tbody><tr><th scope="row">Topic page</th><td>Title, page information, Section pages, On this page, Previous and next, related pages</td></tr><tr><th scope="row">Guide chapter</th><td>Guide contents, chapter number, Previous and next</td></tr><tr><th scope="row">Navigation page</th><td>Blue title band, Navigation cards above and below content, Section pages when turned on</td></tr><tr><th scope="row">Home page</th><td>Banner and home content</td></tr><tr><th scope="row">Each pattern</th><td>Desktop and phone widths, keyboard only, and a screen reader</td></tr></tbody></table></div>

## How this guide is built {#dev-guide-build}

The guide has its own repository, `bcgov/clarity-wp-theme-doc`. The source is in its `docs` folder. When a change reaches the main branch, GitHub builds the site with VitePress and publishes it. <span class="src src-rec">Recommendation</span>

<div class="table-wrap"><table class="change ref-table"><thead><tr><th scope="col">File</th><th scope="col">What it does</th></tr></thead><tbody><tr><th scope="row"><code>docs/*.md</code></th><td>The pages. Edit these to change the guide's text</td></tr><tr><th scope="row"><code>docs/public/samples/</code></th><td>The samples. Scripts make them from the theme's own pattern files</td></tr><tr><th scope="row"><code>docs/.vitepress/config.mts</code></th><td>The menu, search and site address</td></tr><tr><th scope="row"><code>docs/.vitepress/theme/</code></th><td>Styles, the sources button and the sample frames</td></tr><tr><th scope="row"><code>.github/workflows/deploy.yml</code></th><td>Builds and publishes the site</td></tr></tbody></table></div>

The sample scripts are not in a repository yet. Put them in one before handing the guide over. The main ones are `render_patterns.php`, `make_pages.py` and `build.py`. <span class="src src-rec">Recommendation</span>

::: details Change text in the guide
1. Open the page's file in the `docs` folder on GitHub, or select Edit this page on GitHub at the bottom of the page
2. Select the pencil icon and make the change
3. Commit the change and open a pull request. The site updates when it's merged
:::

::: details Update the samples after a theme release
1. Get the latest theme
2. Run `python3 make_pages.py THEME`, then `python3 assemble.py`, `python3 transform.py` and `python3 build.py THEME guide.final.html site`
3. Replace `docs/public/samples/` with the new `site/samples/` folder
4. Check the [guide impact checklist](#dev-guide-impact) and update the Markdown pages
:::
