# Find, edit and manage pages

Find a page and open it to edit. Make quick changes from the Pages list, and retire pages you no longer need.

## Find a page {#find-a-page}

::: details Find a page
1. In the dashboard, go to **Pages**
2. Type part of the title in the search box, then select **Search Pages**
3. To narrow the list, select **Published**, **Drafts** or **Trash** above it
4. Point at the title and select **Edit**
:::

Child pages show under their parent, with a dash before the title. Pages with similar titles can be in different sections, so check the parent before you edit.

::: details Edit a page from the live site
1. Sign in to WordPress
2. Go to the page on the site
3. Select **Edit Page** in the black bar at the top of the screen
:::

## Quick Edit {#quick-edit}

Quick Edit changes a few page details from the Pages list, without opening the editor.

::: details Use Quick Edit
1. In the dashboard, go to **Pages**
2. Point at the page title and select **Quick Edit**
3. Change the **Title** or **Status**
4. Select **Update**
:::

- Use Quick Edit for the title and status only <span class="src src-rec">Recommendation</span>
- Change **Slug**, **Parent** and **Order** in the editor's **Page setup** instead. It warns you when a change affects the page address. See [Where a page sits](./page-parts.md#page-location) <span class="src src-theme">Theme</span>
- Do not change **Template** in Quick Edit. Use **Page purpose** in **Page setup**. It changes more than the template <span class="src src-theme">Theme</span>

## Page addresses {#where-pages-sit}

The parent page sets where a page sits in the site, and its address. To create a page or move one, see [Create a page](./page-parts.md#add-page) and [Where a page sits](./page-parts.md#page-location). <span class="src src-theme">Theme</span>

Changing the parent or path of a published page changes its address. Old links to it stop working. Ask your site admin about a redirect first. <span class="src src-rec">Recommendation</span>

## Retire a page {#retire-a-page}

<div class="table-wrap"><table class="change ref-table"><thead><tr><th scope="col">To do this</th><th scope="col">What happens</th><th scope="col">How</th></tr></thead><tbody><tr><th scope="row">Hide it from the site menu</th><td>The page stays public. Anyone with the link can still open it</td><td><span class="ui">Visibility in the site menu</span>. See <a href="./page-parts.html#site-menu">Site menu</a></td></tr><tr><th scope="row">Switch it to draft</th><td>The page comes off the public site. Editors can still open it</td><td>Select <span class="ui">Status</span> in the Page tab, then <span class="ui">Draft</span></td></tr><tr><th scope="row">Make it private</th><td>Only signed-in site admins and editors can see it</td><td>Select <span class="ui">Status</span>, then <span class="ui">Private</span></td></tr><tr><th scope="row">Move it to the trash</th><td>The page comes off the site. You can restore it from the trash until it's emptied</td><td>Select <span class="ui">Move to trash</span> in the Page tab</td></tr></tbody></table></div>

- Hiding a page from the menu does not make it private <span class="src src-theme">Theme</span>
- Before you retire a page, check which pages link to it and decide where people should go instead <span class="src src-rec">Recommendation</span>
- Ask your site admin before you retire a page that has child pages, or one that needs a redirect <span class="src src-rec">Recommendation</span>

::: details Restore a page from the trash
1. In the dashboard, go to **Pages**, then select **Trash**
2. Point at the page and select **Restore**
3. Open the page and check its status. It comes back as a draft
:::
