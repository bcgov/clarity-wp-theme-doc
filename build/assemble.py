"""Insert or refresh generated sections in guide.html between GEN markers."""
import sys, re
sys.path.insert(0, '.')
import section_cards, section_more, refs
t = open('guide.html').read()

def put(key, html, before_marker):
    global t
    start, end = f'<!-- GEN:{key} START -->', f'<!-- GEN:{key} END -->'
    block = f'{start}\n{html}\n{end}\n'
    if start in t:
        t = re.sub(re.escape(start) + '.*?' + re.escape(end) + r'\n?', lambda m: block, t, flags=re.S)
    else:
        assert t.count(before_marker) == 1, before_marker
        t = t.replace(before_marker, block + before_marker)

# Cards section already lives in the page between its own comments; refresh it.
a = t.index('<!-- =================================================================== -->\n<!-- CARDS AND PANELS')
b = t.index('<!-- =================================================================== -->\n<!-- TEXT AND COLUMNS')
t = t[:a] + section_cards.SECTION + '\n' + t[b:]

NOTICES = '<!-- =================================================================== -->\n<!-- NOTICES AND CALLOUTS'
ICONS = '<!-- =================================================================== -->\n<!-- ICONS'
for key in ("images", "lists", "links", "tabs", "steps", "comps"):
    put(key, section_more.SECTIONS[key], NOTICES)
for key in ("news", "contact"):
    put(key, section_more.SECTIONS[key], ICONS)
put("refs", refs.REFS, ICONS)
open('guide.html', 'w').write(t)
print('assembled')
