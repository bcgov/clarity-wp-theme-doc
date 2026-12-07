"""Small helpers for writing guide sections. Output is HTML for guide.html."""

SRC = {
    "wsg": '<span class="src src-wsg">Web Style Guide</span>',
    "bcds": '<span class="src src-bcds">Design System</span>',
    "theme": '<span class="src src-theme">Theme</span>',
    "rec": '<span class="src src-rec">Recommendation</span>',
}


def tags(*keys):
    return " " + " ".join(SRC[k] for k in keys) if keys else ""


def ui(text):
    return f'<span class="ui">{text}</span>'


def task(summary, steps=None, paras=None):
    body = ""
    if steps:
        body += "<ol>" + "".join(f"<li>{s}</li>" for s in steps) + "</ol>"
    if paras:
        body += "".join(f"<p>{p}</p>" for p in paras)
    return f'<details class="task">\n  <summary>{summary}</summary>\n  <div class="body">{body}</div>\n</details>\n'


def add_pattern(name, category, search, noun):
    return task(f"Add {noun}", [
        f"Select {ui('+')} (Block inserter) at the top of the editor",
        f"Select the {ui('Patterns')} tab",
        f'Choose {ui(category)}, or search for "{search}"',
        f"Select {ui(name)}",
        "Type in each empty field. The grey prompt says what goes there",
    ])


def remove_pattern(name, noun):
    return task(f"Remove {noun}", [
        f"Open {ui('List View')} (Document overview) at the top of the editor",
        f'Find "{name}"',
        f"Select {ui('Options')} (⋮) beside it, then {ui('Delete')}",
    ])


def add_paragraph(where):
    return task("Add another paragraph", [
        f"Click at the end of the last paragraph {where}",
        "Press Enter",
        "Type the new paragraph",
    ])


def add_list(where):
    return task("Add a list", [
        f"Click at the end of the last paragraph {where}, then press Enter",
        'Type "- " (a hyphen and a space) for a bulleted list, or "1. " for a numbered list',
        "Type each item and press Enter after it. Press Enter twice to end the list",
    ])


def add_subheading(where):
    return task("Add a subheading", [
        f"Click at the end of the last paragraph {where}, then press Enter",
        'Type "/heading" and press Enter',
        "In the toolbar, set the level one below the heading this part belongs to. For example, under an H3 card heading, choose H4",
    ])


def add_link(what="the words you want to link"):
    return task("Add a link", [
        f"Select {what}",
        f"Select {ui('Link')} in the toolbar, or press Ctrl+K (Cmd+K on a Mac)",
        "Paste the web address or search for a page, then press Enter",
    ])


def heading_level(where, example="For example, under an H2 section, choose H3"):
    return task("Change the heading level", [
        f"Select the heading {where}",
        "In the toolbar, select the heading level button",
        f"Choose the level one below the heading of the section it sits in. {example}",
    ])


def change_icon(where=""):
    return task("Change an icon", [
        f"Select the icon{where}",
        f"Select {ui('Change icon')} in the toolbar",
        'Pick an icon from the list. See <a href="#icons">Icons</a> for ideas',
    ])


def item_actions(noun, add, kind="item"):
    """Footer buttons that show beside the Add button when an item in a collection is selected."""
    word = noun.split()[-1]
    pos = {"card": "Card 2 of 4", "column": "Column 2 of 4"}.get(kind, "Item 2 of 4")
    dup = {"card": "Duplicate card", "column": "Duplicate column"}.get(kind, "Duplicate")
    rem = {"card": "Remove card…", "column": "Remove column…"}.get(kind, "Remove…")
    return task(f"Move, duplicate or remove {noun}", [
        f"Click any text or image in the {word}",
        f"Below the last {word}, beside {ui(add)}, buttons for that {word} appear. A label like \"{pos}\" shows which one they change",
        f"Select {ui('Move up')}, {ui('Move down')}, {ui(dup)} or {ui(rem)}",
        f"If you chose to remove it, select {ui('Remove item')} to confirm",
    ], paras=[f"The same buttons are in {ui('Item actions')} in the block toolbar. It shows while you work in the {word}."])


def inline_actions(noun):
    word = noun.split()[-1]
    return task(f"Move, duplicate or remove {noun}", [
        f"Click any text in the {word}",
        f"At the bottom of the {word}, select {ui('Move up')}, {ui('Move down')}, {ui('Duplicate')} or {ui('Remove…')}. These buttons show while you're working in that {word}",
        f"If you chose to remove it, select {ui('Remove item')} to confirm",
    ])


def add_item(button, noun, extra="Fill in the new heading and text"):
    return task(f"Add {noun}", [
        "Select the pattern",
        f"Select {ui(button)} below the last {noun.split()[-1]}",
        extra,
    ])


def pattern_layout(name, setting, options):
    return [
        f"Click any text in the pattern, then select {ui('Component settings')} in the toolbar. The block settings open on the right",
        f"Under {ui('Pattern layout')}, set {ui(setting)} to {options}",
    ]


def change_image():
    return task("Change an image", [
        "Select the image",
        f"Select {ui('Replace')} in the toolbar, then choose an image from the Media Library or upload one",
        f"Open {ui('Settings')}, then the {ui('Block')} tab. Under {ui('Alternative text')}, describe what the image shows. Leave it blank if the heading already says it all",
    ])


def jumps(prefix, label, fixes=True):
    items = [("when", "When to use"), ("rules", "Rules"), ("change", "What you can change"), ("how", "How to")] + ([("fixes", "Fixes")] if fixes else [])
    lis = "".join(f'<li><a href="#{prefix}-{k}">{v}</a></li>' for k, v in items)
    return f'<ul class="jumps" aria-label="{label} sections">{lis}</ul>'


def usage(yes, no):
    y = "".join(f"<li>{x}</li>" for x in yes)
    n = "".join(f"<li>{x}</li>" for x in no)
    return (f'<div class="usage">\n  <div class="yes"><h5>Use it for</h5><ul>{y}</ul></div>\n'
            f'  <div class="no"><h5>Use something else for</h5><ul>{n}</ul></div>\n</div>')


def rules(items):
    return '<ul class="rules">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def change_table(rows):
    body = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in rows)
    return ('<div class="table-wrap"><table class="change"><thead><tr><th scope="col">Part</th>'
            '<th scope="col">Options</th><th scope="col">How</th></tr></thead><tbody>' + body + "</tbody></table></div>")


def chooser(rows):
    body = "".join(f'<tr><td>{a}</td><td><a href="#{h}">{n}</a></td></tr>' for a, n, h in rows)
    return ('<div class="table-wrap"><table class="choose"><thead><tr><th scope="col">If you need</th>'
            '<th scope="col">Use</th></tr></thead><tbody>' + body + "</tbody></table></div>")


def entry(pid, prefix, title, lead, samples, when, rule_list, change_rows, how, fixes):
    return f'''
<!-- ================= {title.upper()} ================= -->
<h3 class="pattern" id="{pid}">{title}</h3>
<p class="lead">{lead}</p>
{jumps(prefix, title, bool(fixes))}
<div class="variants">
{samples}
</div>

<h4 id="{prefix}-when">When to use it</h4>
{usage(*when)}

<h4 id="{prefix}-rules">Rules</h4>
{rules(rule_list)}

<h4 id="{prefix}-change">What you can change</h4>
{change_table(change_rows)}

<h4 id="{prefix}-how">How to</h4>
{how}
''' + (f'<h4 id="{prefix}-fixes">Fixes</h4>\n{fixes}\n' if fixes else '')
