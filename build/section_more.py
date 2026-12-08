from snippets import *

T = tags
TRACKER = '<a href="https://claude.ai/artifact/PkfhWfF6god6bbortkL6kr" target="_blank" rel="noopener">question tracker</a>'
LINK = ("Select the words to link",
        f"Select {ui('Link')} in the toolbar, or press Ctrl+K (Cmd+K on a Mac)",
        "Paste the web address or search for a page, then press Enter")


def head(cid, title, lead, rows, note=""):
    n = f'\n<p class="table-note">{note}</p>' if note else ""
    return f'''
<!-- =================================================================== -->
<!-- {title.upper():<67}-->
<!-- =================================================================== -->
<h2 class="section" id="{cid}">{title}</h2>
<p class="lead">{lead}</p>
{chooser(rows)}{n}
'''


def block_setting(select, panel, setting, options):
    return [
        f"Click any text in {select}, then select {ui('Component settings')} in the toolbar. The block settings open on the right",
        f"Under {ui(panel)}, set {ui(setting)} to {options}",
    ]


def switch_layout(name):
    return task("Switch to an accordion, tabs or icon summaries", paras=[
        f'You can change this pattern into one of the others and keep your content. See <a href="#switch-layouts">Switch layouts</a>.' + T("theme"),
    ])


# ---------------------------------------------------------------- IMAGES
images = head("images-and-introductions", "Images and introductions",
              "Introductions that open a page or section with more visual weight.", [
    ("An introduction with a picture beside it", "Introduction: image and text", "intro-image"),
    ("An introduction with supporting text and an optional button, no picture", "Introduction: split text", "intro-split"),
])

images += entry(
    "intro-image", "ii", "Introduction: image and text",
    "A pale blue panel with an image beside a heading and short text.",
    '<clarity-sample slug="image-and-text-introduction" label="Introduction: image and text (overlapping images, default)" h2="Visit a provincial park" ps="Camp, hike and explore more than 1,000 parks across B.C.|&lt;a href=&quot;#&quot;&gt;Find a park near you&lt;/a&gt;" caption="The grey images are placeholders." />\n'
    '<clarity-sample slug="image-and-text-introduction" label="Introduction: image and text (one image)" replace="bc-media-feature bc-media-overlap::bc-media-feature" h2="Visit a provincial park" ps="Camp, hike and explore more than 1,000 parks across B.C.|&lt;a href=&quot;#&quot;&gt;Find a park near you&lt;/a&gt;" />',
    (
        ["Opening a page or section where a picture helps people understand the topic" + T("rec")],
        [f'An introduction with no picture: <a href="#intro-split">Introduction: split text</a>' + T("rec"),
         "Decoration only. Skip the image if it adds nothing" + T("wsg")],
    ),
    [
        "Use images only when they clearly help people" + T("wsg"),
        "Keep each image under 250KB, sized for the web" + T("wsg"),
        "Do not put text in an image unless the same text is on the page" + T("wsg"),
        "Get consent before using photos of people, and confirm you have copyright permission" + T("wsg"),
        "If an image adds nothing the text does not say, leave its alternative text blank" + T("wsg"),
        "Link to the page you are introducing" + T("theme"),
    ],
    [
        ("Images", "Overlapping images or one image", f"{ui('Pattern layout')} in the block settings" + T("theme")),
        ("Pictures and alternative text", "Any image", f"Select an image, then {ui('Replace')}"),
        ("Heading level", "H2 for a main section, H3 under an H2", "Select the heading, then the level in the toolbar"),
        ("Text and link", "Paragraphs, links", "Type beside the image"),
    ],
    add_pattern("Introduction: image and text", "Images and introductions", "introduction", "the pattern to a page")
    + task("Switch between one image and overlapping images", block_setting('"Introduction: image and text"', "Pattern layout", "Images", f"{ui('Overlapping images')} or {ui('One image')}"))
    + change_image()
    + add_link()
    + remove_pattern("Introduction: image and text", "the whole pattern"),
    task("My second image disappeared", paras=["You chose " + ui("One image") + ". The second image is still there but hidden. Switch back to " + ui("Overlapping images") + " to see it." + T("theme")])
    + task("The images do not print", paras=["That is expected. The theme hides these images when people print the page." + T("theme")]),
)

images += entry(
    "intro-split", "is2", "Introduction: split text",
    "A heading and short intro on the left, with more detail and an optional button on the right.",
    '<clarity-sample slug="split-introduction" h2="Income assistance" ps="Money and support to help you meet your basic needs.|You may be able to get monthly payments and help with health costs. Check if you are eligible before you apply." f_a="Check if you can apply" />',
    (
        ["Opening a page or section with a summary and one main action" + T("rec")],
        [f'An introduction with a picture: <a href="#intro-image">Introduction: image and text</a>' + T("rec"),
         f'Several links: <a href="#links">Links patterns</a>' + T("rec")],
    ),
    [
        "Keep the left side short. It is the summary people read first" + T("rec"),
        "Make the button say what people will do: \"Check if you can apply,\" not \"Click here\"" + T("wsg"),
        "Use one button at most" + T("rec"),
        "Delete the button if there is no main action" + T("theme"),
    ],
    [
        ("Heading level", "H2 for a main section, H3 under an H2", "Select the heading, then the level in the toolbar"),
        ("Button", "Keep, change or delete", "Select the button, then edit its text and link"),
        ("Text", "Paragraphs, lists, links", "Type in either side"),
        ("Colour", "Fixed", "Set by the theme" + T("theme")),
    ],
    add_pattern("Introduction: split text", "Images and introductions", "introduction", "the pattern to a page")
    + task("Change the button", [
        "Select the button text and type the new text",
        f"Select {ui('Link')} in the button toolbar",
        "Paste the web address or search for a page, then press Enter",
    ])
    + task("Remove the button", ["Select the button", f"Select {ui('Options')} (⋮) in the toolbar, then {ui('Delete')}"])
    + add_paragraph("on the right side")
    + remove_pattern("Introduction: split text", "the whole pattern"),
    task("The button goes nowhere", paras=["The button starts with no link. Select it and add a link." + T("theme")]),
)

# ---------------------------------------------------------------- LISTS
lists = head("lists-and-checklists", "Lists and checklists",
             "Lists with more structure than a plain bulleted list.", [
    ("A list of things to have ready before a task", "Checklist: before you start", "before-start"),
    ("A few features or benefits, each with an icon and a short checklist", "Checklist: with icon", "icon-checklist"),
    ("Several named lists side by side", "Lists: columns", "list-columns"),
], "For a simple list, type \"- \" in a paragraph. You do not need a pattern.")

lists += entry(
    "before-start", "bs", "Checklist: before you start",
    "A boxed list of things people need before they start a task, with an icon.",
    '<clarity-sample slug="before-you-start" h2="Before you start" h3s="Have these ready" lis="Your social insurance number|Your most recent tax return|Proof of address, like a utility bill" caption="A list of what to gather, in a box with an icon." />',
    (
        ["Documents or details people must gather before a task" + T("rec")],
        ["Steps people follow in order: <a href=\"#steps\">Steps</a>" + T("rec"),
         "Lasting information that needs to stand out: <a href=\"#callout\">callout</a>" + T("rec")],
    ),
    [
        "Put it before the task or form it supports" + T("rec"),
        "Start each item with the thing people need, not a verb" + T("rec"),
        "Keep the list to what everyone needs. Put rare cases in regular text" + T("rec"),
        "Type a section heading that fits your page, like \"Before you start.\" If the box sits inside a section that already has a heading, delete the empty one" + T("rec"),
    ],
    [
        ("Icon", 'Any <a href="#icons">theme icon</a>', f"Select the icon, then {ui('Change icon')} in the toolbar" + T("theme")),
        ("Headings", "Section heading and box heading", "Select a heading, then the level in the toolbar"),
        ("Items", "Any number", "Press Enter at the end of an item to add one"),
    ],
    add_pattern("Checklist: before you start", "Lists and checklists", "checklist", "the pattern to a page")
    + task("Add an item", ["Click at the end of the last item", "Press Enter", "Type the new item"])
    + change_icon(" in the box")
    + add_link("the words in an item that you want to link")
    + remove_pattern("Checklist: before you start", "the whole pattern"),
    "",
)

lists += entry(
    "icon-checklist", "ic", "Checklist: with icon",
    "Items with an icon, heading, short intro and a two-column checklist.",
    '<clarity-sample slug="icon-and-checklist" icons="heart|graduation" h3s="Health benefits|Learning and development" ps="Coverage for you and your family.|Grow your skills on the job." lis="Medical|Dental|Vision|Counselling|Courses|Mentoring|Conferences|Tuition support" />',
    (
        ["Features or benefits that each include a short list" + T("rec")],
        [f'Points with no list: <a href="#icon-summaries">Icon summaries</a>' + T("rec"),
         f'Things to gather before a task: <a href="#before-start">Checklist: before you start</a>' + T("rec")],
    ),
    [
        "Keep list items to a few words each" + T("rec"),
        "Give each item its own icon that matches it" + T("rec"),
        "Set item headings one level below the section heading above them" + T("wsg"),
    ],
    [
        ("Items", "Add, duplicate, move or remove", f"{ui('Add checklist')} and the buttons beside it" + T("theme")),
        ("Icons", 'Any <a href="#icons">theme icon</a>', f"Select an icon, then {ui('Change icon')} in the toolbar" + T("theme")),
        ("Checklist", "Any number of items", "Press Enter at the end of an item to add one"),
        ("Heading level", "One level below the section heading", "Select a heading, then the level in the toolbar"),
    ],
    add_pattern("Checklist: with icon", "Lists and checklists", "checklist", "the pattern to a page")
    + add_item("Add checklist", "an item", "Fill in the heading, intro and checklist, and pick an icon")
    + item_actions("an item", "Add checklist")
    + change_icon()
    + remove_pattern("Checklist: with icon", "the whole pattern"),
    task("The checklist shows in one column", paras=["That is expected in narrow spaces and on phones." + T("theme")]),
)

lists += entry(
    "list-columns", "lcol", "Lists: columns",
    "A section heading and intro, with named bulleted lists side by side.",
    '<clarity-sample slug="three-column-lists" h2="Plan your move to B.C." ps="Here is what to do before and after you arrive." h3s="Before you move|In your first week|In your first 3 months" lis="Research where to live|Find a job or school|Budget for moving costs|Get a B.C. phone number|Open a bank account|Find a family doctor|Apply for health coverage|Get a B.C. driver&#39;s licence|Register your vehicle" />',
    (
        ["2 to 4 short lists that belong together" + T("rec")],
        [f'Summaries in sentences: <a href="#text-columns">Text columns</a>' + T("rec"),
         "Steps people follow in order: <a href=\"#steps\">Steps</a>" + T("rec")],
    ),
    [
        "Give each list a heading that says what it holds" + T("wsg"),
        "Keep list items short. Long items are hard to read in narrow columns" + T("rec"),
        "Match the columns to the number of lists so none sits alone" + T("rec"),
    ],
    [
        ("Columns", "Two, three or fit available space", f"{ui('Pattern layout')} in the block settings" + T("theme")),
        ("Separators", "On or off", f"{ui('Pattern layout')} in the block settings" + T("theme")),
        ("Lists", "Add, duplicate, move or remove", f"{ui('Add column')} and the buttons beside it" + T("theme")),
        ("Section heading and intro", "Keep or delete", "Select them and delete"),
    ],
    add_pattern("Lists: columns", "Lists and checklists", "lists", "the pattern to a page")
    + task("Change the number of columns", block_setting('"Lists: columns"', "Pattern layout", "Columns", f"{ui('Two columns')}, {ui('Three columns')} or {ui('Fit available space')}"))
    + add_item("Add column", "a list", "Fill in the heading and list items")
    + item_actions("a list", "Add column", "column")
    + remove_pattern("Lists: columns", "the whole pattern"),
    task("One list sits alone on the last row", paras=["Match the columns to the number of lists: two columns for 2 or 4, three columns for 3."]),
)

# ---------------------------------------------------------------- LINKS
links = head("links", "Links",
             "Groups of links to other pages, files and services.", [
    ("A short boxed list of resource links, including files", "Links: compact list", "links-compact"),
    ("Links that each need a short description", "Links: icon rows", "links-rows"),
    ("A panel of top tasks with a short introduction", "Links: task list with introduction", "links-tasks"),
], "For links with pictures or several links per topic, see <a href=\"#cards-and-panels\">Cards and panels</a>.")

links += entry(
    "links-compact", "lk", "Links: compact list",
    "A boxed list of links, each with a small icon. Show one or two columns.",
    '<clarity-sample slug="quick-access-links" h2="Quick access" ps="Apply online|Find a Service BC location (external website)|Staff procedures (government employees only)|Application guide (PDF, 1.2MB)" link_ps="all" />',
    (
        ["3 to 8 links people use often, including files" + T("rec")],
        [f'Links that need a description: <a href="#links-rows">Links: icon rows</a>' + T("rec"),
         f'Links with pictures: <a href="#link-cards">Link cards</a>' + T("rec")],
    ),
    [
        "Make each link make sense on its own and say where it goes" + T("wsg"),
        "For files, add the file type and size with no space: (PDF, 94KB)" + T("wsg"),
        "Use the external link icon for other websites, and say so in the link text" + T("wsg", "theme"),
        "Use the document icon for files and the arrow for pages on this site" + T("theme", "rec"),
        "For a link only some people can open, say who in the link text" + T("theme"),
    ],
    [
        ("Columns", "One or two", f"{ui('Pattern layout')} in the block settings" + T("theme")),
        ("Links", "Add, duplicate, move or remove", f"{ui('Add link')} and the buttons beside it" + T("theme")),
        ("Icons", 'Any <a href="#icons">theme icon</a>', f"Select an icon, then {ui('Change icon')} in the toolbar" + T("theme")),
    ],
    add_pattern("Links: compact list", "Links", "links", "the pattern to a page")
    + task("Fill in the starting rows", [
        "The pattern starts with 4 rows: a page on this site, another website, a link only some people can open, and a document",
        "Type the link text where each prompt says. Document prompts ask for the file type and size, like (PDF, 1.2MB)",
        "Add the real link to each row",
        'Remove any row you do not need. See "Move, duplicate or remove a link" below',
    ])
    + task("Link an item", list(LINK))
    + task("Switch between one and two columns", block_setting('"Links: compact list"', "Pattern layout", "Columns", f"{ui('One column')} or {ui('Two columns')}"))
    + add_item("Add link", "a link", "Type the link text, add the link and pick an icon")
    + item_actions("a link", "Add link")
    + remove_pattern("Links: compact list", "the whole pattern"),
    task("An item is not clickable", paras=["The text has no link. Select it and add one." + T("theme")]),
)

links += entry(
    "links-rows", "lr", "Links: icon rows",
    "Full-width rows, each with an icon, a heading link and a short description.",
    '<clarity-sample slug="icon-link-rows" h2="Find what you need" h3s="Forms|Guides|Online services" ps="Download and print the forms you need.|Step-by-step help for common tasks.|Apply, renew and pay online." link_h3s="all" />',
    (
        ["3 to 6 links that each need a short description" + T("rec")],
        [f'A short list of links: <a href="#links-compact">Links: compact list</a>' + T("rec"),
         f'Links side by side: <a href="#link-cards">Link cards</a>' + T("rec")],
    ),
    [
        "Link each heading. The pattern starts with no links" + T("theme"),
        "Make the heading say where the link goes" + T("wsg"),
        "Keep each description to one sentence" + T("rec"),
        "Only the heading is clickable, even though the whole row looks like a button" + T("theme"),
    ],
    [
        ("Rows", "Add, duplicate, move or remove", f"{ui('Add link')} and the buttons beside it" + T("theme")),
        ("Icons", 'Any <a href="#icons">theme icon</a>', f"Select an icon, then {ui('Change icon')} in the toolbar" + T("theme")),
        ("Heading link", "Any page", "Select the heading text, then add a link"),
    ],
    add_pattern("Links: icon rows", "Links", "icon rows", "the pattern to a page")
    + task("Link a row heading", ["Select the heading text"] + list(LINK[1:]))
    + add_item("Add link", "a row", "Fill in the heading, description and link, and pick an icon")
    + item_actions("a row", "Add link")
    + change_icon(" in the row")
    + remove_pattern("Links: icon rows", "the whole pattern"),
    task("The arrow shows but the row goes nowhere", paras=["The arrow is decoration. Add a link to the heading." + T("theme")]),
)

links += entry(
    "links-tasks", "lt", "Links: task list with introduction",
    "A pale blue panel with a short introduction beside a list of task links.",
    '<clarity-sample slug="task-links-panel" h2="How can we help?" ps="Choose what you want to do." lis="Apply for a licence|Renew a licence|Change your address|Replace a lost card|Contact us" link_lis="all" />',
    (
        ["The top tasks on a landing page" + T("rec")],
        [f'Tasks with icons: <a href="#icon-link-cards">Cards: icon links</a>' + T("rec"),
         f'Links to files: <a href="#links-compact">Links: compact list</a>' + T("rec")],
    ),
    [
        "Start each link with a verb that says what people will do" + T("wsg"),
        "List 3 to 7 tasks, most common first" + T("rec"),
        "Link every item. The pattern starts with no links" + T("theme"),
        "You can also link the heading to an overview page, if there is one" + T("theme"),
    ],
    [
        ("Tasks", "Any number", "Press Enter at the end of a task to add one"),
        ("Links", "Any page", "Select a task, then add a link"),
        ("Heading level", "H2 for a main section, H3 under an H2", "Select the heading, then the level in the toolbar"),
        ("Colour", "Fixed", "Set by the theme" + T("theme")),
    ],
    add_pattern("Links: task list with introduction", "Links", "task", "the pattern to a page")
    + task("Add a task", ["Click at the end of the last task", "Press Enter", "Type the task, then add a link to it"])
    + task("Link a task", list(LINK))
    + remove_pattern("Links: task list with introduction", "the whole pattern"),
    task("A task is not clickable", paras=["The text has no link. Select it and add one." + T("theme")]),
)

# ---------------------------------------------------------------- TABS AND ACCORDIONS
tabs = head("tabs-and-accordions", "Tabs and accordions",
            "Patterns that hide some content until people open it.", [
    ("Extra detail that only some readers need", "Accordion: group or Accordion: single panel", "accordions"),
    ("Different content for different groups of people", "Audience tabs", "audience-tabs"),
    ("Resources people browse by category", "Tabs: resource cards", "resource-tabs"),
], "If most readers need most of the content, do not hide it. Use regular headings and text. To change one layout into another, see <a href=\"#switch-layouts\">Switch layouts</a>.")

tabs += entry(
    "accordions", "ac", "Accordions",
    "Panels that open and close. A group adds Expand all and Collapse all.",
    '<clarity-sample slug="accordion-group" label="Accordion: group" f_summary="If you live outside B.C.|If you are under 19|If you have a disability" ps="You can still apply. Use the mailing address on the form.|A parent or guardian must sign your application.|You may qualify for extra support. Call us to find out." caption="Try opening a panel. Expand all and Collapse all work on the published page." />\n'
    '<clarity-sample slug="accordion-item" label="Accordion: single panel" f_summary="What counts as proof of address" ps="A utility bill, bank statement or lease from the last 3 months." />',
    (
        ["Content that some readers need and others do not, like rules for a region or age group" + T("wsg")],
        ["Content most readers need. Leave it open on the page" + T("wsg"),
         "Tables. Never put a table in an accordion" + T("wsg")],
    ),
    [
        "Write each panel title so people know if it applies to them" + T("rec"),
        "Use a group when you have 2 or more panels, so people get Expand all" + T("rec"),
        "The group has no heading. If it starts a new section, add a heading above it" + T("theme", "rec"),
        "Do not put H2 headings inside a panel. Page contents lists skip headings in panels" + T("theme"),
        "Never put an accordion in a right-hand column box" + T("wsg"),
    ],
    [
        ("Panels", "Add, duplicate, move or remove", f"{ui('Add accordion panel')}, or the buttons at the bottom of each panel" + T("theme")),
        ("Panel title", "Any short text", "Click the title and type"),
        ("Panel content", "Paragraphs, lists, links", f"Click inside the panel and type. Or select the title, then {ui('Edit panel content')} in the toolbar" + T("theme")),
        ("Open or closed", "Closed when the page loads, or open", f"{ui('Open when the page loads')} in the panel's settings" + T("theme")),
        ("One open at a time", "Several can be open, or only one", f"{ui('Exclusive group name (optional)')} in the panel's settings, if you see it" + T("theme")),
        ("Expand all and Collapse all", "Shown in groups only", "Set by the theme" + T("theme")),
    ],
    add_pattern("Accordion: group</span> or <span class=\"ui\">Accordion: single panel", "Tabs and accordions", "accordion", "the pattern to a page")
    + task("Open a panel when the page loads", [
        "Click the panel's title",
        f"Open {ui('Settings')}, then the {ui('Block')} tab",
        f"Under {ui('Accordion panel')}, turn on {ui('Open when the page loads')}",
        "Preview the page to check. In the editor, every panel shows open so you can edit it",
    ])
    + task("Let only one panel open at a time", [
        "Click the first panel's title",
        f"Open {ui('Settings')}, then the {ui('Block')} tab",
        f"Under {ui('Accordion panel')}, type a short name in {ui('Exclusive group name (optional)')}, like \"fees\"",
        "Type the same name in every panel in the group",
    ], paras=["On the published page, opening one panel closes the others. In a group, Expand all and Collapse all then do not work. The setting shows only on newer versions of WordPress." + T("theme")])
    + add_item("Add accordion panel", "a panel", "Type the panel title, then the content")
    + switch_layout("panel")
    + inline_actions("a panel")
    + add_list("in the panel")
    + add_link()
    + remove_pattern("Accordion: group\" or \"Accordion: single panel", "the whole pattern"),
    task("Expand all does nothing in the editor", paras=["That is expected. Expand all and Collapse all only work on the published page." + T("theme")])
    + task("A heading in a panel is missing from On this page", paras=['That is expected. <a href="#on-this-page">On this page</a> skips headings inside panels.' + T("theme")]),
)

tabs += entry(
    "audience-tabs", "at", "Audience tabs",
    "Tabs that show different content for each group of people. Choose underlined or framed tabs.",
    '<clarity-sample slug="audience-tabs" label="Audience tabs (underlined, default)" h2="How to apply" ps="Choose the option that describes you.|Apply online with your BC Services Card. It takes about 20 minutes.|Your employer applies for you. Ask your manager for the form." h3s="Individuals|What you need|Employers|What to do" lis="Your BC Services Card|Your bank details" caption="Try selecting a tab." />\n'
    '<clarity-sample slug="audience-tabs" label="Audience tabs (framed)" replace="bc-audience-tabs-underlined::bc-audience-tabs-framed" h2="How to apply" ps="Choose the option that describes you.|Apply online with your BC Services Card. It takes about 20 minutes.|Your employer applies for you. Ask your manager for the form." h3s="Individuals|What you need|Employers|What to do" lis="Your BC Services Card|Your bank details" />',
    (
        ["Content that differs by audience, like individuals and employers" + T("rec")],
        ["Information every audience needs. Put it above the tabs" + T("theme"),
         f'Extra detail for some readers: <a href="#accordions">accordions</a>' + T("rec")],
    ),
    [
        "Put information for every audience above the tabs" + T("theme"),
        "Set the tab labels' heading level to fit the page. Headings inside a tab go one level below the tab label" + T("theme", "wsg"),
        "Keep tab labels short and name the audience: \"Employers,\" not \"Information for employers\"" + T("rec"),
        "Use 2 to 5 tabs" + T("rec"),
        "Do not hide content people may search for. Find in page does not search hidden tabs" + T("rec"),
        f"Set {ui('Tab group label')} so screen reader users know what the tabs are for" + T("theme"),
    ],
    [
        ("Tab appearance", "Underlined or framed", f"{ui('Audience tabs')} in the block settings" + T("theme")),
        ("Tabs", "Add, move or remove", f"{ui('Add tab')}, or the buttons at the bottom of each tab's content" + T("theme")),
        ("Tab label", "Any short text", "Edit the tab label above each tab's content"),
        ("Tab label heading", "H2 to H6", f"Select the tab, then {ui('Heading level')} in the block settings" + T("theme")),
        ("Tab group label", "Any short text", f"{ui('Audience tabs')} in the block settings" + T("theme")),
        ("Tab content", "Any blocks or patterns", "Type or insert below the tab label"),
    ],
    add_pattern("Audience tabs", "Tabs and accordions", "tabs", "the pattern to a page")
    + task("Switch between underlined and framed tabs", block_setting('"Audience tabs"', "Audience tabs", "Tab appearance", f"{ui('Underlined')} or {ui('Framed')}"))
    + switch_layout("tab")
    + task("Set the tab label heading level", [
        "Select the tab label",
        f"Open {ui('Settings')} at the top right, then the {ui('Block')} tab",
        f"Under {ui('Heading')}, choose a {ui('Heading level')}. It starts at H3",
    ])
    + add_item("Add tab", "a tab", "Type the tab label, then add content below it")
    + inline_actions("a tab")
    + remove_pattern("Audience tabs", "the whole pattern"),
    task("All the tabs show at once in the editor", paras=["That is expected. Tabs stay open while you edit. Preview the page to try them." + T("theme")])
    + task("The tabs stack on a phone", paras=["That is expected. On small screens, tabs show as a list." + T("theme")]),
)

tabs += entry(
    "resource-tabs", "rt", "Tabs: resource cards",
    "Tabs of image link cards. Each tab is a category of resources.",
    '<clarity-sample slug="tabbed-resource-cards" h2="Resources for employers" ps="Browse resources by topic.|Templates you can adapt for your job ads.|Questions and scoring guides for interviews.|Steps for a new employee&#39;s first week.|How to write a safety plan for your workplace.|How and when to report an injury.|What payroll records you must keep.|What to keep in each employee file." f_h4="Job posting templates|Interview guides|Onboarding checklist|Workplace safety plans|Incident reporting|Payroll records|Employee files" h3s="Hiring|Safety|Records" link_h4s="all" caption="Try selecting a tab. The grey images are placeholders." />',
    (
        ["Resources people browse by category" + T("rec")],
        [f'One set of resources with no categories: <a href="#link-cards">Link cards</a>' + T("rec"),
         f'Different instructions for different people: <a href="#audience-tabs">Audience tabs</a>' + T("rec")],
    ),
    [
        "Name each tab for the category people look for" + T("rec"),
        "Do not hide content people may search for. Find in page does not search hidden tabs" + T("rec"),
        "Link each card heading. The pattern starts with no links" + T("theme"),
        "Keep the heading as each card's only link, so the whole card is clickable" + T("theme"),
        "Use images only when they help people" + T("wsg"),
    ],
    [
        ("Tabs", "Add, move or remove", f"{ui('Add tab')}, or the buttons at the bottom of each tab's content" + T("theme")),
        ("Tab name", "Any short text", "Edit the group heading"),
        ("Tab name heading", "H2 to H6", f"Select the group, then {ui('Heading level')} in the block settings" + T("theme")),
        ("Cards", "Add, duplicate, move or remove", f"{ui('Add card')} and the buttons beside it" + T("theme")),
        ("Tab group label", "Any short text", f"{ui('Resource tabs')} in the block settings" + T("theme")),
    ],
    add_pattern("Tabs: resource cards", "Tabs and accordions", "tabs", "the pattern to a page")
    + add_item("Add tab", "a tab", "Type the tab name, then add cards")
    + switch_layout("tab")
    + task("Set the tab name heading level", [
        "Select the group heading",
        f"Open {ui('Settings')} at the top right, then the {ui('Block')} tab",
        f"Under {ui('Heading')}, choose a {ui('Heading level')}. It starts at H3",
    ])
    + add_item("Add card", "a card", "Fill in the heading, description, link and image")
    + change_image()
    + remove_pattern("Tabs: resource cards", "the whole pattern"),
    task("All the groups show at once in the editor", paras=["That is expected. The tabs only work on the published page." + T("theme")]),
)

tabs += f'''
<!-- ================= SWITCH LAYOUTS ================= -->
<h3 class="pattern" id="switch-layouts">Switch layouts</h3>
<p class="lead">Turn an accordion, tabs or icon summaries into one of the others without retyping. The result is a Content sections block.</p>
<h4 id="sl-rules">Rules</h4>
<ul class="rules">
<li>Works on Accordion: group, Audience tabs, Tabs: resource cards and Icon summaries{T("theme")}</li>
<li>Your text, links, icons and order stay. If the pattern has a heading and intro, they stay above the sections{T("theme")}</li>
<li>Tabs made this way use the Tabs: resource cards look{T("theme")}</li>
<li>Choose the layout by what readers need, not by how it looks. See <a href="#tabs-and-accordions">Which one?</a>{T("rec")}</li>
</ul>
<h4 id="sl-how">How to</h4>
''' + task("Switch an existing pattern", [
    f"Click one panel, tab or point, then {ui('Select parent block')} until all of them are outlined together",
    f"Open {ui('Settings')}, then the {ui('Block')} tab",
    f"Under {ui('Content layout')}, choose {ui('Display as')}: {ui('Accordion')}, {ui('Tabs')} or {ui('Icon summaries')}",
]) + task("Switch again", [
    f"Select the {ui('Content sections')} block. In {ui('List View')}, it's called Content sections",
    f"Under {ui('Content sections')} in the Block tab, change {ui('Display as')}",
]) + task("Add a Content sections block from scratch", [
    f"Select {ui('+')} (Block inserter) and search for \"Content sections\"",
    "It starts as an accordion with 2 sections. Type a title and content in each",
    f"Use {ui('Display as')} to choose the layout",
]) + task("Add, move or remove a section", [
    f"Select {ui('Add section')} below the last section to add one",
    f"To move, duplicate or remove one, click any text in it. Then use {ui('Move up')}, {ui('Move down')}, {ui('Duplicate')} or {ui('Remove…')} at the bottom of the section",
]) + task("Change a section's heading level, icon or open state", [
    "Select the section",
    f"Open {ui('Settings')}, then the {ui('Block')} tab",
    f"Under {ui('Content section')}, choose a {ui('Heading level')}. For icon summaries, pick an icon. For an accordion, turn {ui('Open initially')} on or off",
]) + '<h4 id="sl-fixes">Fixes</h4>' + task("Display as is greyed out", paras=[
    "You can see the setting, but the editor does not allow the change here. The group may be locked against removal, or this spot may not allow a Content sections block. Ask your site admin." + T("theme"),
]) + task("I cannot find Display as", paras=[
    "The theme hides the setting when it cannot switch the group safely. This happens when there is extra content between the items, like a paragraph between two panels. It also happens when items are locked, or when an icon summary has more than one icon or extra content." + T("theme"),
    f"Move any extra content above or below the items. Then select the whole group, or the whole pattern, and look under {ui('Content layout')}.",
]) + task("Every section shows open in the editor", paras=[
    "That is expected. Preview the page to try the tabs or panels." + T("theme"),
])


# ---------------------------------------------------------------- STEPS
steps = head("steps-and-processes", "Steps and processes",
             "Numbered steps people follow in order. All four patterns are the same block with a different layout.", [
    ("Steps with a few details each", "Steps: connected", "steps"),
    ("Short instructions", "Steps: simple", "steps"),
    ("Steps that need to stand out, each in a box", "Steps: cards", "steps"),
    ("A short overview of up to 5 stages", "Steps: horizontal", "steps"),
], "If the order does not matter, use <a href=\"#icon-summaries\">Icon summaries</a> or a bulleted list.")

steps += entry(
    "steps", "st", "Steps",
    "Numbered steps in order. Choose a layout and whether each step shows a number or an icon.",
    '<clarity-sample slug="numbered-steps" label="Steps: connected (default)" h2="How to apply" h3s="Check if you qualify|Gather your documents|Apply online" ps="You must live in B.C. and be 19 or older.|You need photo ID and proof of address.|The form takes about 20 minutes." />\n'
    '<clarity-sample slug="simple-steps" label="Steps: simple" h2="How to reset your password" h3s="Select Forgot password|Check your email|Choose a new password" ps="It is under the sign-in button.|We send a link that works for 1 hour.|Use at least 12 characters." />\n'
    '<clarity-sample slug="numbered-step-cards" label="Steps: cards (Boxed steps)" h2="How to apply" h3s="Check if you qualify|Gather your documents|Apply online" ps="You must live in B.C. and be 19 or older.|You need photo ID and proof of address.|The form takes about 20 minutes." />\n'
    '<clarity-sample slug="icon-roadmap" label="Steps: horizontal (with icons)" h2="Your first year" ps="What happens after you are hired.|Sign your offer and set up your accounts.|Meet your team and supervisor.|Complete required training.|Set goals with your supervisor.|Review your progress." h3s="Accept|Start|Learn|Plan|Review" caption="Shows side by side with 5 steps or fewer in a wide space. Otherwise it stacks." />',
    (
        ["Tasks people must do in order" + T("rec")],
        [f'Points people can read in any order: <a href="#icon-summaries">Icon summaries</a>' + T("rec"),
         "One or two actions. Write them as regular text" + T("rec")],
    ),
    [
        "Start each step heading with a verb: \"Apply online,\" not \"Online application\"" + T("rec"),
        "Keep one action in each step" + T("rec"),
        "Use numbers unless icons clearly help. Numbers show the order" + T("rec"),
        "Use the horizontal layout for 5 steps or fewer" + T("theme"),
        "Set step headings one level below the section heading above them" + T("wsg"),
    ],
    [
        ("Layout", "Simple, connected, boxed or horizontal", f"{ui('Steps')} in the block settings, then {ui('Layout')}" + T("theme")),
        ("Markers", "Numbers or icons", f"{ui('Steps')} in the block settings, then {ui('Markers')}" + T("theme")),
        ("Steps", "Add, duplicate, move or remove", f"{ui('Add step')}, or the buttons at the bottom of each step" + T("theme")),
        ("Icons", 'Any <a href="#icons">theme icon</a>', f"Select an icon, then {ui('Change icon')} in the toolbar" + T("theme")),
        ("Step content", "Paragraphs, lists, links. Each step starts with a heading and one paragraph", "Type in each step. Add a list when you need one"),
    ],
    add_pattern("Steps: connected</span>, <span class=\"ui\">Steps: simple</span>, <span class=\"ui\">Steps: cards</span> or <span class=\"ui\">Steps: horizontal", "Steps and processes", "steps", "the pattern to a page")
    + task("Change the layout", block_setting('"Steps"', "Steps", "Layout", f"{ui('Simple steps')}, {ui('Connected steps')}, {ui('Boxed steps')} or {ui('Horizontal steps')}"))
    + task("Switch between numbers and icons", block_setting('"Steps"', "Steps", "Markers", f"{ui('Numbers')} or {ui('Icons')}") + ["If you chose icons, select each icon and pick one that fits the step"])
    + add_item("Add step", "a step", "Fill in the heading and text")
    + inline_actions("a step")
    + add_list("in the step")
    + remove_pattern("Steps", "the whole pattern"),
    task("My horizontal steps show as a list", paras=["Horizontal steps stack when there are 6 or more steps, or when the space is narrow. The Layout setting shows this as a reminder. Cut to 5 steps or choose another layout." + T("theme")])
    + task("Icons stay when I switch back to numbers", paras=["The theme keeps the icons hidden so you can switch back later. They do not show with numbers." + T("theme")]),
)

# ---------------------------------------------------------------- COMPARISONS
comps = head("comparisons-and-tables", "Comparisons and tables",
             "Patterns for comparing options and showing data.", [
    ("2 or 3 options side by side, described in words", "Comparison cards", "comparison-cards"),
    ("Data in rows and columns", "Data table", "data-table"),
])

comps += entry(
    "comparison-cards", "cc", "Comparison cards",
    "Cards side by side, each describing an option. Starts with two. Show or hide icons, and choose a header colour for each card.",
    '<clarity-sample slug="comparison-cards" label="Comparison cards (icons hidden, default)" h2="Choose a payment plan" ps="Compare the two ways to pay.|Pay the full amount at once.|Spread the cost over 12 months." h3s="Pay in full|Monthly payments" f_h4="What to know|What to know" lis="No interest|Due by March 31|Pay online or by cheque|2% interest added|Set up automatic payments|Cancel any time" />\n'
    '<clarity-sample slug="comparison-cards" label="Comparison cards (icons shown)" replace="bc-comparison-cards::bc-comparison-cards bc-comparison-icons" icons="wallet|calendar" h2="Choose a payment plan" ps="Compare the two ways to pay.|Pay the full amount at once.|Spread the cost over 12 months." h3s="Pay in full|Monthly payments" f_h4="What to know|What to know" lis="No interest|Due by March 31|Pay online or by cheque|2% interest added|Set up automatic payments|Cancel any time" />\n'
    '<clarity-sample slug="comparison-cards" label="Comparison cards (green and red headers)" tones="green,red" h2="Writing link text" ps="Link text should tell people where the link goes.|Link text that makes sense on its own.|Link text that needs the words around it." h3s="Do|Do not" f_h4="Examples|Examples" lis="Apply for a fishing licence|Download the 2026 fee schedule|Contact the Licensing Office|Click here|Read more|This page" caption="The headings say Do and Do not, so the meaning does not depend on colour." />',
    (
        ["2 or 3 options people choose between" + T("rec")],
        ["Many options or exact figures: <a href=\"#data-table\">Data table</a>" + T("rec"),
         f'Paths with one main action each: <a href="#panels">Panels: icon links</a>' + T("rec")],
    ),
    [
        "Use the same subheadings in each card so people can compare" + T("rec"),
        "Put the same kind of fact in the same order in each card" + T("rec"),
        "Keep icons off unless they help people tell the options apart" + T("rec"),
        "Use header colours to support the headings, not replace them. Write headings like Do and Do not so the meaning does not depend on colour" + T("theme", "wsg"),
        "Match the colour to its meaning: blue for information, green for positive, red for negative or avoid, yellow for caution, grey for neutral" + T("theme"),
    ],
    [
        ("Icons", "Show or hide, for all cards at once", f"Select the comparison group, not a card. Then {ui('Pattern layout')} and {ui('Show icons')}" + T("theme")),
        ("Header colour", "Blue, green, red, yellow or grey, for each card", f"Select the card, then {ui('Pattern layout')} and {ui('Header colour')}" + T("theme")),
        ("Cards", "Add, duplicate, move or remove", f"{ui('Add card')} and the buttons beside it" + T("theme")),
        ("Card content", "Paragraphs, subheadings, lists", "Type in each card"),
    ],
    add_pattern("Comparison cards", "Comparisons and tables", "comparison", "the pattern to a page")
    + task("Show or hide icons", [
        f"Click the pattern's main heading, above the cards. Then select {ui('Component settings')} in the toolbar. This selects the comparison group, which holds the setting for all cards",
        f"Under {ui('Pattern layout')}, turn {ui('Show icons')} on or off",
        f"If you see {ui('Header colour')} instead, you selected one card. Select {ui('Select parent block')} once to select the group",
    ])
    + task("Change a card's header colour", [
        f"Click any text in the card, then select {ui('Component settings')} in the toolbar",
        f"Under {ui('Pattern layout')}, choose a {ui('Header colour')}",
        "Repeat for each card. Each card has its own colour",
    ])
    + add_item("Add card", "an option", "Fill in the heading, introduction and Requirements list")
    + item_actions("a card", "Add card", "card")
    + add_subheading("in the card")
    + remove_pattern("Comparison cards", "the whole pattern"),
    task("Three cards show in two columns", paras=["Three cards need a wide space. On topic pages, comparisons can use extra width beside the text. In narrower spaces, and on phones, the cards wrap to two columns or one." + T("theme")])
    + task("I turned icons off but they come back", paras=["Turning icons off hides them and keeps them for later. They do not show on the page while off." + T("theme")]),
)

comps += entry(
    "data-table", "dt", "Data table",
    "A simple table with a title and column headings. The editor checks it before you publish.",
    '<clarity-sample slug="reference-table" f_th="Licence|Fee|Valid for" f_td="Basic|$25|1 year|Extended|$60|3 years" replace="&lt;/table&gt;&lt;/figure&gt;::&lt;/table&gt;&lt;figcaption class=&quot;wp-element-caption&quot;&gt;Fishing licence fees for B.C. residents&lt;/figcaption&gt;&lt;/figure&gt;" />',
    (
        ["Data people compare across rows and columns" + T("wsg")],
        ["Layout or lists. Use tables for tabular data only" + T("wsg"),
         f'Two options described in words: <a href="#comparison-cards">Comparison cards</a>' + T("rec")],
    ),
    [
        "Give the table a title that says what it shows" + T("theme"),
        "The pattern is only the table, with no section heading. If it starts a new section, add a heading above it" + T("theme", "rec"),
        "Use one row of column headings" + T("theme"),
        "Do not merge cells or put a table inside another table" + T("theme"),
        "Never put a table in an accordion or a right-hand column box" + T("wsg"),
        "Turn on row headings if the first column names each row" + T("theme"),
        "A table you paste from another document becomes a Data table. Check its title and headings" + T("theme"),
    ],
    [
        ("Title", "Required", f"Type in {ui('Table title (required)')}, above the table" + T("theme")),
        ("Row headings", "On or off", f"{ui('Table headings')}, then {ui('First column contains row headings')}" + T("theme")),
        ("Rows and columns", "Add or delete", f"Select a cell, then {ui('Component settings')}. Use {ui('Table editing')} at the top of the Block tab" + T("theme")),
        ("Cell text", "Any text or numbers", "Click a cell and type. Press Tab to go to the next cell and Shift+Tab to go back" + T("theme")),
    ],
    add_pattern("Data table", "Comparisons and tables", "table", "the pattern to a page")
    + task("Add a row or column", ["Click in a cell next to where you want it", f"Select {ui('Component settings')} in the toolbar. {ui('Table editing')} opens at the top of the Block tab", f"To add more than one row, type how many in {ui('Rows to insert')}, from 1 to 100", f"Choose {ui('Insert row before')}, {ui('Insert row after')}, {ui('Insert column before')} or {ui('Insert column after')}"])
    + task("Delete a row or column", ["Click in a cell in the row or column", f"Select {ui('Component settings')} in the toolbar", f"Under {ui('Table editing')}, choose {ui('Delete row')} or {ui('Delete column')}. Delete row removes one row at a time"])
    + task("Paste a table from another document", ["Copy the table from Word, Excel or a web page", 'Click an empty line in the page and paste. It becomes a Data table', f"Type a title in {ui('Table title (required)')}", "Check the heading row. If the table had no headings, the theme adds an empty heading row. Fill it in", "Fix anything the editor lists under Before publishing, like merged cells"])
    + task("Set the title", ["Select the table", f"Type the title in {ui('Table title (required)')}, above the table"])
    + task("Turn row headings on or off", ["Select the table", f"Open {ui('Settings')}, then the {ui('Block')} tab", f"Under {ui('Table headings')}, turn {ui('First column contains row headings')} on or off"])
    + remove_pattern("Data table", "the whole pattern"),
    task("I see \"Before publishing\" warnings", paras=["The editor checks the table. Fix each item it lists, like a missing title or an empty heading." + T("theme")])
    + task("I cannot turn off the heading row", paras=["That is expected. Data tables need one row of column headings." + T("theme")])
    + task("I cannot delete the heading row or the last column", paras=["That is expected. A Data table always keeps its heading row and at least one column." + T("theme")])
    + task("Table editing is missing, or the table has no checks", paras=[f"A table copied from another WordPress block may use the standard WordPress table. Select the table, then under {ui('Table headings')}, select {ui('Use Data table checks')}." + T("theme")])
    + task("Table editing buttons are greyed out", paras=["The buttons need even rows and no merged cells. Fix those first, or use the table toolbar instead." + T("theme")]),
)

# ---------------------------------------------------------------- NEWS
news = head("news-and-events", "News and events",
            "Patterns for dated content that changes over time.", [
    ("One update or announcement to feature", "Featured update", "featured-update"),
    ("Event sessions grouped by date", "Event agenda", "event-agenda"),
])

FU = "bcgov-clarity/featured-update::"
news += entry(
    "featured-update", "fu", "Featured update",
    "One linked update with a short description. Choose an icon, a photo, a solid colour or text only.",
    f'<clarity-sample slug="featured-update" h2="Latest update" label="Featured update (icon, default)" battrs="{FU}{{&quot;title&quot;:&quot;Applications open January 15&quot;,&quot;description&quot;:&quot;Apply for the 2027 grant intake before March 31.&quot;,&quot;url&quot;:&quot;#example&quot;,&quot;visual&quot;:&quot;icon&quot;,&quot;icon&quot;:&quot;calendar&quot;}}" caption="New featured updates start with an icon on blue. Pick any theme icon." />\n'
    f'<clarity-sample slug="featured-update" h2="Latest update" label="Featured update (solid colour, with date)" battrs="{FU}{{&quot;title&quot;:&quot;Applications open January 15&quot;,&quot;description&quot;:&quot;Apply for the 2027 grant intake before March 31.&quot;,&quot;url&quot;:&quot;#example&quot;,&quot;visual&quot;:&quot;solid&quot;,&quot;showDate&quot;:true,&quot;date&quot;:&quot;December 1, 2026&quot;}}" caption="With Photo, the card shows your image. If the image is missing, it shows an icon or solid colour instead." />\n'
    f'<clarity-sample slug="featured-update" h2="Latest update" label="Featured update (text only)" battrs="{FU}{{&quot;title&quot;:&quot;Applications open January 15&quot;,&quot;description&quot;:&quot;Apply for the 2027 grant intake before March 31.&quot;,&quot;url&quot;:&quot;#example&quot;,&quot;visual&quot;:&quot;none&quot;}}" />',
    (
        ["One current update people should notice" + T("rec")],
        [f'Urgent or time-sensitive status: <a href="#notice">notice</a>' + T("rec"),
         "A list of news. Link to the news page instead" + T("rec")],
    ),
    [
        "Add a link destination. The title becomes the link" + T("theme"),
        "Link to news releases only when they hold key information not found elsewhere" + T("wsg"),
        "Remove or replace a news release link after 30 days, unless it is about an active project" + T("wsg"),
        "Show the date when it helps people judge if the update is current" + T("rec"),
        "For a photo, add alternative text if it adds meaning. Leave it blank if it is decorative" + T("theme"),
    ],
    [
        ("Link", "Any page", f"{ui('Featured update')} in the block settings, then {ui('Link destination')}" + T("theme")),
        ("Visual", "Icon, photo, solid colour or text only", f"{ui('Featured update')} in the block settings, then {ui('Visual')}" + T("theme")),
        ("Icon", 'Any <a href="#icons">theme icon</a>', f"{ui('Featured update')} in the block settings, under {ui('Visual')}" + T("theme")),
        ("Backup visual", "Icon or solid colour. Icon to start", f"{ui('When the photo is unavailable')}" + T("theme")),
        ("Date", "Show or hide", f"{ui('Show date')}, then type the date in the card" + T("theme")),
        ("Title heading", "H2 to H6", f"{ui('Featured update')} in the block settings, then {ui('Heading level')}" + T("theme")),
        ("Title and description", "Any text", "Type in the card"),
    ],
    add_pattern("Featured update", "News and events", "update", "the pattern to a page")
    + task("Add the link", block_setting('the featured update', "Featured update", "Link destination", "the web address"))
    + task("Change the visual", block_setting('the featured update', "Featured update", "Visual", f"{ui('Icon')}, {ui('Photo')}, {ui('Solid colour')} or {ui('Text only')}") + [f"For an icon, pick one from the list below {ui('Visual')}", f"For a photo, choose the image, then fill in {ui('Image alt text')} if it adds meaning"])
    + task("Show a date", ["Select the featured update", f"In the block settings, turn on {ui('Show date')}", "Type the date in the card"])
    + task("Set the title heading level", block_setting('the featured update', "Featured update", "Heading level", "the level that fits the page. It starts at H3"))
    + remove_pattern("Featured update", "the whole pattern"),
    task("The title is not a link", paras=["Add a " + ui("Link destination") + " in the block settings." + T("theme")])

    + task("My photo does not show", paras=["The image is missing or was removed. The card shows the backup visual instead. Choose the photo again." + T("theme")]),
)

news += entry(
    "event-agenda", "ea", "Event agenda",
    "Event sessions grouped under dates. Add dates and sessions with buttons.",
    '<clarity-sample slug="event-agenda" h2="Upcoming information sessions" ps="Join a free online session to learn how to apply.|10 am to 11 am, online|An overview of who can apply and how.|1 pm to 2 pm, online|Get help filling out the form." f_h3="Tuesday, January 20" f_h4="Applying for the grant|Help with your application" link_h4s="all" />',
    (
        ["A schedule of sessions or events on set dates" + T("rec")],
        [f'One event to promote: <a href="#featured-update">Featured update</a>' + T("rec"),
         "Ongoing office hours. Use regular text" + T("rec")],
    ),
    [
        "Write the full date, like \"Tuesday, January 20\"" + T("rec"),
        "Give each session a time and a place, or say it is online" + T("rec"),
        "Link a session heading only if the session has its own page" + T("theme"),
        "Remove past dates" + T("rec"),
        "Set the date heading level to fit the page. New sessions go one level below it" + T("theme"),
    ],
    [
        ("Dates", "Add, move or remove", f"{ui('Add date group')}, or {ui('Date group controls')}" + T("theme")),
        ("Sessions", "Add, move or remove", f"{ui('Add session')}, or {ui('Session controls')}" + T("theme")),
        ("Date text", "Any text", "Click the date and type"),
        ("Date heading", "H2 to H5", f"Select the date, then {ui('Heading level')} in the block settings" + T("theme")),
        ("Session content", "Heading, time and place, description", "Type in each session"),
    ],
    add_pattern("Event agenda", "News and events", "event", "the pattern to a page")
    + task("Add a date", ["Select the agenda", f"Select {ui('Add date group')}", "Type the date, then fill in the first session"])
    + task("Add a session", ["Select a session in the date you want", f"Select {ui('Add session')}", "Fill in the heading, time and place, and description"])
    + task("Set the date heading level", ["Select the date", f"Open {ui('Settings')} at the top right, then the {ui('Block')} tab", f"Under {ui('Heading')}, choose a {ui('Heading level')}. It starts at H3", "Check the session headings below it. Existing sessions keep their level, so change them to one level below the date"])
    + task("Move or remove a date or session", ["Select the date or session", f"Use {ui('Move up')}, {ui('Move down')} or {ui('Remove…')} under {ui('Date group controls')} or {ui('Session controls')}", f"If you chose to remove it, select {ui('Remove item')} to confirm"])
    + remove_pattern("Event agenda", "the whole pattern"),
    task("A past event still shows", paras=["Events do not disappear on their own. Remove past dates when they are over." + T("theme")]),
)

# ---------------------------------------------------------------- CONTACT
contact = head("contact-and-support", "Contact and support",
               "A pattern for telling people how to get help.", [
    ("A short note on how and when to reach a team", "Contact and support", "contact"),
    ("Several ways to reach a team, each on its own line", "Contact: structured details", "contact-details"),
])

contact += entry(
    "contact", "cs", "Contact and support",
    "A pale blue box with an icon, heading and contact details.",
    '<clarity-sample slug="contact-and-support" h3s="Contact the Licensing Office" ps="Call &lt;a href=&quot;#&quot;&gt;1-800-555-0100&lt;/a&gt;, Monday to Friday, 8:30 am to 4:30 pm. Or email &lt;a href=&quot;#&quot;&gt;Licensing.Office@gov.bc.ca&lt;/a&gt;." />',
    (
        ["How and when to contact the team responsible" + T("rec")],
        [f'Urgent service problems: <a href="#notice">notice</a>' + T("rec"),
         "A full list of offices. Link to a contact page" + T("rec")],
    ),
    [
        "Name the team, how to reach them and when" + T("rec"),
        "Link phone numbers so people can call with one tap" + T("wsg"),
        "Use a generic email address, and use the address itself as the link text" + T("wsg"),
        "Pick an icon that matches the main way to contact: phone, email or chat" + T("rec"),
    ],
    [
        ("Icon", 'Any <a href="#icons">theme icon</a>', f"Select the icon, then {ui('Change icon')} in the toolbar" + T("theme")),
        ("Heading level", "One level below the section heading above it", "Select the heading, then the level in the toolbar"),
        ("Text", "Paragraphs, lists, links", "Type beside the icon"),
    ],
    add_pattern("Contact and support", "Contact and support", "contact", "the pattern to a page")
    + task("Link a phone number", ["Select the phone number", f"Select {ui('Link')} in the toolbar", "Type tel: then the number with no spaces, like tel:18005550100, then press Enter"])
    + task("Link an email address", ["Select the email address", f"Select {ui('Link')} in the toolbar", "Type mailto: then the address, like mailto:Licensing.Office@gov.bc.ca, then press Enter"])
    + change_icon(" in the box")
    + remove_pattern("Contact and support", "the whole pattern"),
    task("The icon does not match the contact method", paras=["Select the icon, then " + ui("Change icon") + ". Pick Phone, Contact (email) or Chat / feedback." + T("rec")]),
)

contact += entry(
    "contact-details", "cd", "Contact: structured details",
    "A contact box with a separate line for each way to reach the team, like email, phone, address and hours.",
    '<clarity-sample slug="contact-details" h3s="Contact the Licensing Office" ps="Contact this team for help with your application or questions about the service.|&lt;strong&gt;Email&lt;/strong&gt;&lt;br&gt;&lt;a href=&quot;#example&quot;&gt;office@example.com&lt;/a&gt;|&lt;strong&gt;Phone&lt;/strong&gt;&lt;br&gt;&lt;a href=&quot;#example&quot;&gt;1-800-555-0100&lt;/a&gt;|&lt;strong&gt;Address&lt;/strong&gt;&lt;br&gt;Street address&lt;br&gt;City, province and postal code|&lt;strong&gt;Hours&lt;/strong&gt;&lt;br&gt;Monday to Friday, 8:30 am to 4:30 pm Pacific time" />',
    (
        ["A team people can reach in more than one way" + T("rec"),
         "Contact details people need to scan, like a phone number or office hours" + T("rec")],
        [f'One or two sentences about how to get help: <a href="#contact">Contact and support</a>' + T("rec")],
    ),
    [
        "Keep only the ways people can really use. Remove the rest" + T("rec"),
        "Start each line with a label, like Email or Phone. The icons are decorative, so the label says what the line is" + T("theme", "rec"),
        "When you change an email or phone number, change the link too" + T("theme"),
        "Link phone numbers so people can call with one tap" + T("wsg"),
        "Use a generic email address, and use the address itself as the link text" + T("wsg"),
    ],
    [
        ("Heading and introduction", "Any text", "Type in the empty fields"),
        ("Contact lines", "Email, Phone, Address and Hours to start, each empty with a prompt", f"{ui('Add contact method')} and the buttons beside it" + T("theme")),
        ("Icons", 'Any <a href="#icons">theme icon</a>', f"Select the icon, then {ui('Change icon')} in the toolbar" + T("theme")),
    ],
    add_pattern("Contact: structured details", "Contact and support", "contact", "the pattern to a page")
    + task("Fill in a contact line", [
        "Click the empty line. Its prompt says what goes there, like \"Email address\"",
        "Type the label, like Email. Press Shift+Enter to start a new line in the same paragraph",
        "Type the details, like the email address",
        "Delete any line you do not need. See \"Move, duplicate or remove a contact line\" below",
    ])
    + task("Link an email address or phone number", [
        "Select the email address or phone number",
        f"Select {ui('Link')} in the toolbar",
        "Type mailto: before an email address, or tel: before a phone number with no spaces, like tel:18005550100. Press Enter",
        "If you change the text later, change the link too",
    ])
    + add_item("Add contact method", "a contact line", "Type the label and details, add the link, and change the icon to match. See \"Fill in a contact line\" above")
    + item_actions("a contact line", "Add contact method")
    + remove_pattern("Contact: structured details", "the whole pattern"),
    task("An email or phone link goes to the old address", paras=["The text and the link are separate. Select the text, then " + ui("Link") + ", and update the link." + T("theme")]),
)

SECTIONS = {
    "images": images, "lists": lists, "links": links, "tabs": tabs,
    "steps": steps, "comps": comps, "news": news, "contact": contact,
}
