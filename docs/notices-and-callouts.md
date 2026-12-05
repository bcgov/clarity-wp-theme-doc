# Notices and callouts

Both patterns put text in a box so it stands out. Use one box per screen at most. <span class="src src-bcds">Design System</span> <span class="src src-wsg">Web Style Guide</span>

<div class="table-wrap"><table class="choose"><thead><tr><th scope="col">If you need</th><th scope="col">Use</th></tr></thead><tbody><tr><td>Information that stays true as long as the page is up, like what to have ready before you apply</td><td><a href="#callout">Callout</a></td></tr><tr><td>A status, risk or problem that comes down when it is over, like an office closure</td><td><a href="#notice">Notice</a></td></tr></tbody></table></div>

## Callout {#callout}

A grey box with a gold bar. It makes one lasting point stand out.

<div class="variants"> <figure class="sample" data-slug="callout-paragraph"><div class="sample-frame"><div class="sample-bar"><span class="sample-tag">Sample</span><span class="sample-label">Callout: text only</span><span aria-label="Preview width for Callout: text only" class="sample-views" role="group"><button aria-pressed="true" class="view-btn" data-width="" type="button">Desktop</button><button aria-pressed="false" class="view-btn" data-width="375" type="button">Mobile</button></span></div><div class="sample-stage"><iframe loading="lazy" src="samples/callout-paragraph-1.html" title="Sample: Callout: text only"></iframe></div></div><figcaption>Use for one or two sentences that make sense without a heading.</figcaption></figure> <figure class="sample" data-slug="callout-box"><div class="sample-frame"><div class="sample-bar"><span class="sample-tag">Sample</span><span class="sample-label">Callout: main point</span><span aria-label="Preview width for Callout: main point" class="sample-views" role="group"><button aria-pressed="true" class="view-btn" data-width="" type="button">Desktop</button><button aria-pressed="false" class="view-btn" data-width="375" type="button">Mobile</button></span></div><div class="sample-stage"><iframe loading="lazy" src="samples/callout-box-1.html" title="Sample: Callout: main point"></iframe></div></div><figcaption>Use when the main point needs supporting information.</figcaption></figure> </div>

### When to use it {#callout-when}

::: tip Use it for
- One key point most readers need <span class="src src-bcds">Design System</span>
- Information that does not change <span class="src src-bcds">Design System</span>
:::

::: warning Use something else for
- Status updates or time-sensitive news: [notice](#notice) <span class="src src-bcds">Design System</span>
- Links to other pages: [Links patterns](./links.md) <span class="src src-rec">Recommendation</span>
:::

### Rules {#callout-rules}

- Use only one callout or [notice](#notice) on a screen <span class="src src-bcds">Design System</span>
- Keep it to one idea, in one to three short sentences <span class="src src-rec">Recommendation</span>
- Make the main point say the point: "Have your documents ready," not "Note" <span class="src src-rec">Recommendation</span>
- The main point is bold, large text, not a heading. It does not add a heading level to the page <span class="src src-theme">Theme</span>
- Do not bold the supporting text. The box already adds emphasis <span class="src src-wsg">Web Style Guide</span>
- Write it so it makes sense without the box. Screen readers do not announce the box <span class="src src-theme">Theme</span>

### What you can change {#callout-change}

<div class="table-wrap"> <table class="change"> <thead><tr><th scope="col">Part</th><th scope="col">Options</th><th scope="col">How</th></tr></thead> <tbody> <tr><th scope="row">Version</th><td>Text only, or with a main point</td><td>Insert the one you need</td></tr> <tr><th scope="row">Main point</th><td>One short sentence</td><td>Type it where it says "Summarize main point"</td></tr> <tr><th scope="row">Text</th><td>Paragraphs, lists, links</td><td>Type in the box</td></tr> <tr><th scope="row">Colour and style</th><td>Fixed</td><td>Set by the theme <span class="src src-theme">Theme</span></td></tr> </tbody> </table> </div>

### How to {#callout-how}

::: details Add a callout
1. Select **+** (Block inserter) at the top of the editor
2. Select the **Patterns** tab
3. Choose **Notices and callouts**, or search for "callout"
4. Select **Callout: text only** or **Callout: main point**
5. Type in the empty fields. In Callout: main point, type the main point where it says "Summarize main point." Type the details where it says "Add supporting information"
:::

::: details Add another paragraph
1. Click at the end of the last paragraph in the callout
2. Press Enter
3. Type the new paragraph
:::

For lists and links, see [Add a list](./write-text.md#add-a-list) and [Add a link](./links-anchors.md#add-a-link). The steps are the same as anywhere else.

::: details Remove a callout
1. Open **List View** (Document overview) at the top of the editor
2. Find the callout by its name, like "Callout: main point"
3. Select **Options** (⋮) beside it, then **Delete**
:::

### Fixes {#callout-fixes}

::: details I cannot find callouts in the inserter
Callouts are patterns, not blocks. Check that you are on the **Patterns** tab, then search for "callout." <span class="src src-theme">Theme</span>
:::

::: details I cannot find Callout: with heading
It's now called **Callout: main point**. Searching for the old name still finds it. <span class="src src-theme">Theme</span>
:::

::: details An older callout has a heading
Callouts added before the change keep their saved heading. Check that its level fits the page, one level below the section heading above it. You can also replace the callout with a new Callout: main point. <span class="src src-theme">Theme</span>
:::

## Notice {#notice}

A coloured box with an icon. It tells people about a status, a risk or a problem for a limited time.

<div class="variants"> <figure class="sample" data-slug="information-notice"><div class="sample-frame"><div class="sample-bar"><span class="sample-tag">Sample</span><span class="sample-label">Notice: information</span><span aria-label="Preview width for Notice: information" class="sample-views" role="group"><button aria-pressed="true" class="view-btn" data-width="" type="button">Desktop</button><button aria-pressed="false" class="view-btn" data-width="375" type="button">Mobile</button></span></div><div class="sample-stage"><iframe loading="lazy" src="samples/information-notice-1.html" title="Sample: Notice: information"></iframe></div></div><figcaption>Use for time-sensitive updates, like longer wait times or a program change on a set date. <span class="src src-wsg">Web Style Guide</span></figcaption></figure> <figure class="sample" data-slug="success-notice"><div class="sample-frame"><div class="sample-bar"><span class="sample-tag">Sample</span><span class="sample-label">Notice: success</span><span aria-label="Preview width for Notice: success" class="sample-views" role="group"><button aria-pressed="true" class="view-btn" data-width="" type="button">Desktop</button><button aria-pressed="false" class="view-btn" data-width="375" type="button">Mobile</button></span></div><div class="sample-stage"><iframe loading="lazy" src="samples/success-notice-1.html" title="Sample: Notice: success"></iframe></div></div><figcaption>Use for good news about a status, like applications opening or a service back online. <span class="src src-wsg">Web Style Guide</span></figcaption></figure> <figure class="sample" data-slug="warning-notice"><div class="sample-frame"><div class="sample-bar"><span class="sample-tag">Sample</span><span class="sample-label">Notice: warning</span><span aria-label="Preview width for Notice: warning" class="sample-views" role="group"><button aria-pressed="true" class="view-btn" data-width="" type="button">Desktop</button><button aria-pressed="false" class="view-btn" data-width="375" type="button">Mobile</button></span></div><div class="sample-stage"><iframe loading="lazy" src="samples/warning-notice-1.html" title="Sample: Notice: warning"></iframe></div></div><figcaption>Use to help people avoid delays, like a closure or a temporary change. <span class="src src-wsg">Web Style Guide</span></figcaption></figure> <figure class="sample" data-slug="error-notice"><div class="sample-frame"><div class="sample-bar"><span class="sample-tag">Sample</span><span class="sample-label">Notice: error</span><span aria-label="Preview width for Notice: error" class="sample-views" role="group"><button aria-pressed="true" class="view-btn" data-width="" type="button">Desktop</button><button aria-pressed="false" class="view-btn" data-width="375" type="button">Mobile</button></span></div><div class="sample-stage"><iframe loading="lazy" src="samples/error-notice-1.html" title="Sample: Notice: error"></iframe></div></div><figcaption>Use for serious problems, like a service outage or a risk to health or safety. <span class="src src-wsg">Web Style Guide</span></figcaption></figure> </div>

### When to use it {#notice-when}

::: tip Use it for
- Important, time-sensitive information <span class="src src-wsg">Web Style Guide</span>
- Changes people need to act on now <span class="src src-rec">Recommendation</span>
:::

::: warning Use something else for
- Lasting information: [callout](#callout) <span class="src src-wsg">Web Style Guide</span>
- Quotes, examples or highlighted text: [callout](#callout) <span class="src src-wsg">Web Style Guide</span>
- Popular content, news releases or bulletins: [Featured update](./news-and-events.md#featured-update) or [Links patterns](./links.md) <span class="src src-wsg">Web Style Guide</span> <span class="src src-rec">Recommendation</span>
:::

### Rules {#notice-rules}

- Use only one notice on a page <span class="src src-wsg">Web Style Guide</span>
- Place it near the top of the page <span class="src src-bcds">Design System</span>
- Choose the type by what the message means, not by colour <span class="src src-rec">Recommendation</span>
- Put the key fact in the heading. The icon is hidden from screen readers <span class="src src-theme">Theme</span> <span class="src src-bcds">Design System</span>
- Set heading levels to fit the page. See [Heading levels](./heading-levels.md) <span class="src src-wsg">Web Style Guide</span>
- Say what people need to do and link to the next step <span class="src src-wsg">Web Style Guide</span>
- Keep it short <span class="src src-wsg">Web Style Guide</span>
- Remove it when it is out of date. It does not disappear on its own <span class="src src-wsg">Web Style Guide</span> <span class="src src-theme">Theme</span>

<div class="pair"> <div class="verdict-do"><figure class="sample" data-slug="warning-notice"><div class="sample-frame"><div class="sample-bar"><span class="sample-tag">Sample</span><span class="sample-label">Do</span><span aria-label="Preview width for Do" class="sample-views" role="group"><button aria-pressed="true" class="view-btn" data-width="" type="button">Desktop</button><button aria-pressed="false" class="view-btn" data-width="375" type="button">Mobile</button></span></div><div class="sample-stage"><iframe loading="lazy" src="samples/warning-notice-2.html" title="Sample: Do"></iframe></div></div><figcaption>The heading gives the key fact.</figcaption></figure></div> <div class="verdict-dont"><figure class="sample" data-slug="warning-notice"><div class="sample-frame"><div class="sample-bar"><span class="sample-tag">Sample</span><span class="sample-label">Do not</span><span aria-label="Preview width for Do not" class="sample-views" role="group"><button aria-pressed="true" class="view-btn" data-width="" type="button">Desktop</button><button aria-pressed="false" class="view-btn" data-width="375" type="button">Mobile</button></span></div><div class="sample-stage"><iframe loading="lazy" src="samples/warning-notice-3.html" title="Sample: Do not"></iframe></div></div><figcaption>The heading repeats the type. The dates are vague.</figcaption></figure></div> </div>

### What you can change {#notice-change}

<div class="table-wrap"> <table class="change"> <thead><tr><th scope="col">Part</th><th scope="col">Options</th><th scope="col">How</th></tr></thead> <tbody> <tr><th scope="row">Type</th><td>Information, success, warning, error</td><td>Insert the type you need. You cannot switch an existing notice. <span class="src src-theme">Theme</span></td></tr> <tr><th scope="row">Icon</th><td>Matches the type</td><td>Set by the theme. You cannot change it <span class="src src-theme">Theme</span></td></tr> <tr><th scope="row">Heading level</th><td>Depends on where the pattern sits</td><td>See <a href="./heading-levels.html">Heading levels</a></td></tr> <tr><th scope="row">Text</th><td>Paragraphs, lists, links</td><td>Type in the box</td></tr> <tr><th scope="row">Colour and style</th><td>Fixed by type</td><td>Set by the theme <span class="src src-theme">Theme</span></td></tr> </tbody> </table> </div>

### How to {#notice-how}

::: details Add a notice
1. Select **+** (Block inserter) at the top of the editor
2. Select the **Patterns** tab
3. Choose **Notices and callouts**, or search for "notice"
4. Select the type you need, like **Notice: warning**
5. Type the main point in the heading, where it says "Summarized main point." Then type the details in the text below it
:::

::: details Change a notice to another type
1. Add a new notice of the type you need, next to the old one
2. Copy your heading and text into the new notice
3. Delete the old notice. See "Remove a notice"
:::

::: details Add another paragraph
1. Click at the end of the last paragraph in the notice
2. Press Enter
3. Type the new paragraph
:::

For links, see [Add a link](./links-anchors.md#add-a-link). The steps are the same as anywhere else.

::: details Remove a notice
1. Open **List View** (Document overview) at the top of the editor
2. Find the notice by its name, like "Notice: warning"
3. Select **Options** (⋮) beside it, then **Delete**
:::

::: details Show a notice on every page
Site admins can put a notice in the Site notice area, just below the site menu. It needs access to edit templates. <span class="src src-theme">Theme</span>

1. Go to **Appearance**, then **Editor**, **Patterns**, **Template parts**, and select **Site notice**
2. In **List View**, select the Group that is already there
3. Insert **Notice: information** or **Notice: warning** inside it, then write the message
4. Save, then check the home page and a regular page

To take it down, delete the notice inside the Group and save. The notice does not expire on its own. <span class="src src-theme">Theme</span>
:::

### Fixes {#notice-fixes}

::: details I need a message on every page
Do not add a notice to every page. The theme has a **Site notice** area in the header that shows on every page. Ask the person who manages your site templates. <span class="src src-theme">Theme</span>
:::
