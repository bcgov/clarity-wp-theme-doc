import re, html
t = open('guide.html').read()
main = t[t.index('<main id="main">'):t.index('</main>')]
items = re.findall(r'<h2 class="section" id="([^"]+)">([^<]+)</h2>|<h3 class="pattern" id="([^"]+)"[^>]*>([^<]+)</h3>', main)
out, open_ul = [], False
for h2id, h2, h3id, h3 in items:
    if h2id:
        if open_ul:
            out.append('  </ul>')
        if h2id in ("icons", "sources"):
            open_ul = False
            continue
        out.append(f'  <h2>{h2}</h2>\n  <ul>')
        out.append(f'    <li><a href="#{h2id}">Which one?</a></li>')
        open_ul = True
    elif open_ul:
        out.append(f'    <li><a href="#{h3id}">{h3}</a></li>')
if open_ul:
    out.append('  </ul>')
nav = ('<nav class="toc" aria-label="Guide contents">\n' + "\n".join(out) + '''
  <h2>Reference</h2>
  <ul>
    <li><a href="#icons">Icons</a></li>
  </ul>
  <h2>For reviewers</h2>
  <ul>
    <li><a href="https://claude.ai/artifact/PkfhWfF6god6bbortkL6kr" target="_blank" rel="noopener">Question tracker</a></li>
    <li><a href="#sources">Sources</a></li>
  </ul>
</nav>''')
t = re.sub(r'<nav class="toc".*?</nav>', lambda m: nav, t, flags=re.S)
t = t.replace('<strong>Draft pilot.</strong>', '<strong>Draft.</strong>')
open('guide.html', 'w').write(t)
print(nav.count('<li>'), 'nav links')
