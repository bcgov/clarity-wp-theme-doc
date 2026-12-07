from snippets import *

T = tags
TRACKER = '<a href="https://claude.ai/artifact/PkfhWfF6god6bbortkL6kr" target="_blank" rel="noopener">question tracker</a>'

intro = f'''<!-- =================================================================== -->
<!-- CARDS AND PANELS                                                     -->
<!-- =================================================================== -->
<h2 class="section" id="cards-and-panels">Cards and panels</h2>
<p class="lead">Boxes that group content or lead people to other pages.</p>
{chooser([
    ("A plain box around related content, with no link", "Outlined text card", "outlined-text-card"),
    ("Quick links to common tasks, each with an icon", "Cards: icon links", "icon-link-cards"),
    ("Cards that each lead to one page", "Cards: text links or Cards: image links", "link-cards"),
    ("Cards that each lead to a topic with several links", "Cards: icons and sublinks or Cards: images and sublinks", "sublink-cards"),
    ("A choice between 2 or 3 paths, each with one main link", "Panels: icon links", "panels"),
    ("Steps in order, each in a box", "Steps: cards", "steps"),
    ("2 or 3 options compared in detail", "Comparison cards", "comparison-cards"),
    ("One featured update or announcement", "Featured update", "featured-update"),
])}
'''

outlined = entry(
    "outlined-text-card", "otc", "Outlined text card",
    "A box with a plain border and no fill. It groups related content without adding emphasis.",
    '<clarity-sample slug="outlined-text-card" h3s="Office hours" ps="Monday to Friday, 8:30 am to 4:30 pm. Closed on statutory holidays." />',
    (
        ["Content that belongs together, like office hours or contact details" + T("rec")],
        [f'Information that needs to stand out: <a href="#callout">callout</a>' + T("rec"),
         f'A link to another page: <a href="#link-cards">Cards: text links</a>' + T("rec")],
    ),
    [
        "Keep each card to one topic" + T("rec"),
        "Set the heading one level below the section heading above it" + T("wsg"),
        "Use a card only when the content reads better grouped. Most content works as regular text" + T("rec"),
    ],
    [
        ("Heading level", "One level below the section heading above it", "Select the heading, then the level in the toolbar"),
        ("Text", "Paragraphs, lists, links", "Type in the card"),
        ("Border and colour", "Fixed", "Set by the theme" + T("theme")),
    ],
    add_pattern("Outlined text card", "Cards and panels", "card", "an outlined text card")
    + heading_level("inside the card")
    + add_paragraph("in the card")
    + add_list("in the card")
    + add_link()
    + remove_pattern("Outlined text card", "an outlined text card"),
    task("An H2 in the card has no gold line", paras=["That is expected. The gold line does not show on headings inside cards, panels or boxes." + T("theme")]),
)

tiles = entry(
    "icon-link-cards", "ilc", "Cards: icon links",
    "Small tiles with an icon and a short link. They give quick access to common tasks.",
    '<clarity-sample slug="quick-action-tiles" h2="Popular tasks" ps="Apply online|Check your status|Find an office|Forms|Pay a fee|Report a change|Get help|Book an appointment" link_ps="all" icons="laptop|search|location|document|wallet|refresh|help|calendar" caption="Shows 2 tiles per row on phones and 4 per row on most pages. The whole tile is clickable once its label is a link." />',
    (
        ["4 to 8 tasks or resources that people look for often" + T("rec")],
        [f'Links that need a description: <a href="#link-cards">Cards: text links</a>' + T("rec"),
         "A long list of links: Links patterns" + T("rec")],
    ),
    [
        "Link every tile label. A tile is clickable as a whole only once its label has a link" + T("theme"),
        "Keep labels short and say what people can do: \"Pay a fee,\" not \"Payments information\"" + T("wsg"),
        "Use 4 or 8 tiles so every row is full" + T("theme", "rec"),
        "Keep one link per tile. A second link turns off the whole-tile link, so the tile behaves like plain text with two links" + T("theme"),
        "Pick an icon that matches each task" + T("rec"),
    ],
    [
        ("Tiles", "Add, duplicate, move or remove", f"{ui('Add card')} and the buttons beside it" + T("theme")),
        ("Label and link", "Any short text", "Type the label, then add a link to it"),
        ("Icons", 'Any <a href="#icons">theme icon</a>', f"Select an icon, then {ui('Change icon')} in the toolbar" + T("theme")),
        ("Tiles per row", "Set by the screen width", "Set by the theme" + T("theme")),
    ],
    add_pattern("Cards: icon links", "Cards and panels", "icon links", "the pattern to a page")
    + task("Link a tile", [
        "Select the tile's label text",
        f"Select {ui('Link')} in the toolbar, or press Ctrl+K (Cmd+K on a Mac)",
        "Paste the web address or search for a page, then press Enter",
    ])
    + change_icon(" in the tile")
    + add_item("Add card", "a tile", "Type the label, add a link and pick an icon")
    + item_actions("a tile", "Add card", "card")
    + remove_pattern("Cards: icon links", "the whole pattern"),
    task("How whole-tile links work for keyboard and screen reader users", paras=[
        "The link is the tile label. Keyboard users tab to it, and the whole tile gets a focus outline. Screen readers announce only the label, so it must make sense on its own. The icon is not announced." + T("theme")])
    + task("A tile is not clickable", paras=["The label has no link, or the tile has more than one link. Give each tile one link, on its label." + T("theme")])
    + task("The Links panel says to add a link", paras=["The tile's label has no link yet. Select the label, then " + ui("Link") + " in the toolbar. The panel shows in the editor only." + T("theme")])
    + task("Clicking a tile in the editor does not open the page", paras=["That is expected. The whole tile only works as a link on the published page. In the editor, clicking lets you edit the text." + T("theme")]),
)

link_cards = entry(
    "link-cards", "lc", "Link cards",
    "Cards that each lead to one page, with a heading link and a short description. Choose text only or add an image.",
    '<clarity-sample slug="related-topics" label="Cards: text links" h2="Related services" h3s="Find a service centre|Change your address|Request a document" ps="Get help in person in your community.|Update your address for all your accounts at once.|Order a copy of a record or certificate." link_h3s="all" caption="Only the heading is clickable." />\n'
    '<clarity-sample slug="image-card-grid" label="Cards: image links" h2="Explore the program" h3s="Who can apply|How funding works" ps="Check if your organization qualifies.|See what the grant covers and how payments work." link_h3s="all" caption="The whole card is clickable because the heading is its only link. The grey image is the placeholder the pattern starts with." />',
    (
        ["2 to 6 related pages, each with a short description" + T("rec")],
        [f'Cards with several links each: <a href="#sublink-cards">Cards with sublinks</a>' + T("rec"),
         f'Short task links with no description: <a href="#icon-link-cards">Cards: icon links</a>' + T("rec")],
    ),
    [
        "Link each card heading to its page. The pattern starts with no links" + T("theme"),
        "Make the heading say where the link goes. It must make sense on its own" + T("wsg"),
        "Keep each description to one sentence" + T("rec"),
        "Use images only if they help people. Keep each image under 250KB" + T("wsg"),
        "If an image adds nothing the heading does not say, leave its alternative text blank" + T("wsg"),
        "In image link cards, keep the heading as the only link. A second link turns off the whole-card link" + T("theme"),
    ],
    [
        ("Image", "Text only or with an image", "Insert the version you need"),
        ("Cards", "Add, duplicate, move or remove", f"{ui('Add card')} and the buttons beside it" + T("theme")),
        ("Heading link", "Any page", "Select the heading text, then add a link"),
        ("Picture and alternative text", "Any image", f"Select the image, then {ui('Replace')}" + T("theme")),
        ("Cards per row", "Set by the space available", "Set by the theme" + T("theme")),
    ],
    add_pattern("Cards: text links</span> or <span class=\"ui\">Cards: image links", "Cards and panels", "cards", "the pattern to a page")
    + task("Link a card heading", [
        "Select the heading text",
        f"Select {ui('Link')} in the toolbar, or press Ctrl+K (Cmd+K on a Mac)",
        "Paste the web address or search for a page, then press Enter",
    ])
    + change_image()
    + add_item("Add card", "a card", "Fill in the heading, description and link")
    + item_actions("a card", "Add card", "card")
    + remove_pattern("Cards: text links\" or \"Cards: image links", "the whole pattern"),
    task("How whole-card links work for keyboard and screen reader users", paras=[
        "The link is the card heading. Keyboard users tab to it once per card, and the whole card gets a focus outline. Screen readers announce only the heading as the link, then read the description as regular text." + T("theme"),
        "So the heading must make sense on its own, and the description should not repeat it. People can still select and copy the description text." + T("theme"),
        "The whole card works as a link only when the heading has the card's only link. Add a second link, and only the links themselves are clickable." + T("theme")])
    + task("Only the heading is clickable", paras=["That is expected for text link cards. Image link cards are clickable as a whole when the heading is their only link. This difference is in the " + TRACKER + "." + T("theme")])
    + task("The Links panel says to add a link", paras=["The card heading has no link yet. Select the heading, then " + ui("Link") + " in the toolbar. The panel shows in the editor only." + T("theme")])
    + task("A grey box shows instead of my image", paras=["That is the placeholder. Select it and choose " + ui("Replace") + "."])
    + task("The cards show in one column", paras=["That is expected on small screens and in narrow spaces. Cards stack so the text stays readable." + T("theme")]),
)

sublink_cards = entry(
    "sublink-cards", "sc", "Cards with sublinks",
    "Cards that each introduce a topic, with a short list of links. Choose an icon or an image for each card.",
    '<clarity-sample slug="navigation-icons" label="Cards: icons and sublinks (three columns, default)" h2="Explore benefits" h3s="Health|Time off|Retirement" ps="Medical, dental and extended health.|Vacation, sick leave and leave without pay.|Pension options and planning." icons="heart|calendar|bank" lis="Health benefits overview|Make a claim|Vacation|Sick leave|Pension plans|Plan your retirement" link_lis="all" />\n'
    '<clarity-sample slug="navigation-image" label="Cards: images and sublinks (two columns, default)" h2="Explore the program" h3s="For applicants|For organizations" ps="Check if you can apply and how to start.|Find out how to host a placement." lis="Check if you can apply|How to apply|Host a placement|Funding for hosts" link_lis="all" />',
    (
        ["Topic hubs, where each card leads to 2 to 4 pages" + T("rec")],
        [f'One page per card: <a href="#link-cards">Link cards</a>' + T("rec"),
         f'One main action per option: <a href="#panels">Panels: icon links</a>' + T("rec")],
    ),
    [
        "Give each card 2 to 4 links" + T("rec"),
        "Make each link say where it goes. It must make sense on its own" + T("wsg"),
        "Match the columns to the number of cards so no card sits alone" + T("rec"),
        "Make the heading carry the meaning. Icons are hidden from screen readers" + T("theme", "bcds"),
    ],
    [
        ("Columns", "Two, three or fit available space", f"{ui('Pattern layout')} in the block settings" + T("theme")),
        ("Cards", "Add, duplicate, move or remove", f"{ui('Add card')} and the buttons beside it" + T("theme")),
        ("Links", "Any number", "Edit the list in each card"),
        ("Icon or image", 'Any <a href="#icons">theme icon</a>, or any image', f"{ui('Change icon')} or {ui('Replace')} in the toolbar" + T("theme")),
    ],
    add_pattern("Cards: icons and sublinks</span> or <span class=\"ui\">Cards: images and sublinks", "Cards and panels", "sublinks", "the pattern to a page")
    + task("Change the number of columns", pattern_layout("Cards: icons and sublinks", "Columns", f"{ui('Two columns')}, {ui('Three columns')} or {ui('Fit available space')}"))
    + task("Add a link to a card", [
        "Click at the end of the last link in the card",
        "Press Enter to start a new line",
        f"Type the link text, select it, then select {ui('Link')} in the toolbar",
        "Paste the web address or search for a page, then press Enter",
    ])
    + change_icon(" in an icon card")
    + change_image()
    + add_item("Add card", "a card", "Fill in the heading, description and links")
    + item_actions("a card", "Add card", "card")
    + remove_pattern("Cards: icons and sublinks\" or \"Cards: images and sublinks", "the whole pattern"),
    task("One card sits alone on the last row", paras=["Match the columns to the number of cards: two columns for 2 or 4, three columns for 3 or 6."])
    + task("Three columns show as two", paras=["That is expected in medium-width spaces. Three columns become two, then one on small screens." + T("theme")])
    + task("I cannot find Pattern layout in the settings", paras=["Click any text in the pattern, then select " + ui("Component settings") + " in the toolbar. It selects the part of the pattern that has the settings." + T("theme")]),
)

panels = entry(
    "panels", "pn", "Panels: icon links",
    "Pale blue panels with an icon, heading, short text and one main link.",
    '<clarity-sample slug="navigation-panels" h2="Choose how to apply" h3s="Apply online|Apply in person" ps="Most people apply online. It takes about 20 minutes.|Start your application|Bring your documents to any service centre.|Find a service centre" link_ps="2,4" caption="The last line in each panel is the main link." />',
    (
        ["2 or 3 paths people choose between, each with one main action" + T("rec")],
        ["A detailed side-by-side comparison: Comparison cards" + T("rec"),
         f'Several links per card: <a href="#sublink-cards">Cards with sublinks</a>' + T("rec")],
    ),
    [
        "End each panel with one link that says what people will do: \"Start your application,\" not \"Click here\"" + T("wsg"),
        "Put the main link on its own line at the end. The theme makes a line that is only a link bold" + T("theme"),
        "Give each panel its own link text. Several links with the same text confuse screen reader users" + T("wsg"),
        "Match the columns to the number of panels" + T("rec"),
        "Make the heading carry the meaning. Icons are hidden from screen readers" + T("theme", "bcds"),
    ],
    [
        ("Columns", "Two, three or fit available space", f"{ui('Pattern layout')} in the block settings" + T("theme")),
        ("Panels", "Add, duplicate, move or remove", f"{ui('Add panel')} and the buttons beside it" + T("theme")),
        ("Main link", "Any page", "Select the last line, then add a link"),
        ("Icons", 'Any <a href="#icons">theme icon</a>', f"Select an icon, then {ui('Change icon')} in the toolbar" + T("theme")),
        ("Colour", "Fixed", "Set by the theme" + T("theme")),
    ],
    add_pattern("Panels: icon links", "Cards and panels", "panels", "the pattern to a page")
    + task("Add the main link", [
        "Select the last line of text in the panel",
        f"Select {ui('Link')} in the toolbar, or press Ctrl+K (Cmd+K on a Mac)",
        "Paste the web address or search for a page, then press Enter",
    ])
    + task("Change the number of columns", pattern_layout("Panels: icon links", "Columns", f"{ui('Two columns')}, {ui('Three columns')} or {ui('Fit available space')}"))
    + change_icon(" in the panel")
    + add_item("Add panel", "a panel", "Fill in the heading, description and main link")
    + item_actions("a panel", "Add panel")
    + remove_pattern("Panels: icon links", "the whole pattern"),
    task("The main link is not bold", paras=["Put the link on its own line, with no other words on that line." + T("theme")])
    + task("The Links panel asks me to link the heading", paras=["Panels have their main link on the last line, so you can leave the heading unlinked. This message is in the " + TRACKER + "." + T("theme")])
    + task("I cannot find Pattern layout in the settings", paras=["Click any text in the pattern, then select " + ui("Component settings") + " in the toolbar. It selects the part of the pattern that has the settings." + T("theme")]),
)

SECTION = intro + outlined + tiles + link_cards + sublink_cards + panels

if __name__ == "__main__":
    print(SECTION)
