# Links and anchors

Add links to pages, websites and documents. Link to one section of a page with an anchor.

## Add a link {#add-a-link}

::: details Add a link
1. Select the words people will click
2. Select **Link** in the toolbar, or press Ctrl+K (Cmd+K on a Mac)
3. Search for a page on this site by its title, or paste a full web address that starts with https://
4. Choose the right result, or press Enter
:::

- Use link text that says where the link goes, like "Apply for education leave." Never use "Click here" <span class="src src-wsg">Web Style Guide</span>
- Keep links short. A link longer than one line is hard to read <span class="src src-wsg">Web Style Guide</span>
- If the page needs a sign-in, say so in the link text, like "(BCeID log in required)" <span class="src src-wsg">Web Style Guide</span>
- Open links in the same tab, unless people need to keep the page open, like when filling in a form <span class="src src-wsg">Web Style Guide</span>
- Several pages can have similar titles. Check you picked the right one <span class="src src-rec">Recommendation</span>

For email addresses and phone numbers, see [Contact and support](./contact-and-support.md#contact). For documents, see [Link to a document](./images-documents.md#link-a-document).

## Change or remove a link {#edit-a-link}

::: details Change or remove a link
1. Click the linked words. A box shows where the link goes
2. To change it, select **Edit** (the pencil), then search or paste the new address
3. To remove it, select **Remove link**. The words stay
:::

Changing the linked words does not change where the link goes. Check the address too.

## Test your links {#test-links}

Preview the page and select every link. WordPress checks that an address looks right, not that the page exists. <span class="src src-rec">Recommendation</span>

::: details A web address I pasted turned into a box
Pasting an address on an empty line can turn it into an embed, like a video player or a preview card.

Press Ctrl+Z (Cmd+Z on a Mac) to undo it. To make a text link, type the link text first, then add the address with Link.
:::

## Link to a section of a page {#link-to-section}

An anchor link takes people to one heading on a page. Give the heading an HTML anchor, then use that anchor in the link.

<div class="table-wrap"><table class="change ref-table"><thead><tr><th scope="col">Where</th><th scope="col">Example</th></tr></thead><tbody><tr><th scope="row">Heading, then <span class="ui">Block</span> tab, <span class="ui">Advanced</span>, <span class="ui">HTML anchor</span></th><td><code>apply-online</code></td></tr><tr><th scope="row">Link from the same page</th><td><code>#apply-online</code></td></tr><tr><th scope="row">Link from another page</th><td>The page's address, then the anchor: <code>/service-name/#apply-online</code></td></tr></tbody></table></div>

Type the anchor without # in the HTML anchor field. Add the # in the link.

::: details Give a heading an anchor
1. Select the heading
2. Open **Settings**, then the **Block** tab, then **Advanced**
3. Type the anchor in **HTML anchor**, like apply-online
4. Save the page
:::

- Use short names in lowercase, with hyphens between words. Start with a letter <span class="src src-rec">Recommendation</span>
- Use each name only once on a page <span class="src src-rec">Recommendation</span>
- Set the anchor before you share links to the section. The theme keeps it, even if you change the heading text <span class="src src-theme">Theme</span>
- Links to a section inside a tab or accordion panel open that tab or panel. Test them on the saved page <span class="src src-theme">Theme</span>

Every H2 without an anchor gets one from its text, like #section-apply-online. That address changes if the heading text changes. To link to one of these, copy the link from [On this page](./page-parts.md#on-this-page) on the published page instead of guessing it. <span class="src src-theme">Theme</span>
