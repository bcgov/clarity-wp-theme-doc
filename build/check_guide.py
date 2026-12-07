"""Checks the built guide (site/index.html) for broken links, duplicate IDs and style rules.

Run after build.py. Exits with an error if links or IDs are broken.
"""
import collections
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup

page = Path(sys.argv[1] if len(sys.argv) > 1 else "site/index.html")
soup = BeautifulSoup(page.read_text(), "html.parser")
for t in soup(["script", "style"]):
    t.decompose()
main = soup.find("main")

ids = [t["id"] for t in soup.find_all(id=True)]
dups = [k for k, v in collections.Counter(ids).items() if v > 1]
idset = set(ids)
broken = sorted({a["href"] for a in soup.find_all("a", href=True)
                 if a["href"].startswith("#") and len(a["href"]) > 1 and a["href"][1:] not in idset})
print("Duplicate IDs:", dups or "none")
print("Broken links in the guide:", broken or "none")

for s in main.select(".src"):
    s.decompose()
txt = main.get_text(" ")

print("Em dashes:", txt.count("—"), " En dashes:", txt.count("–"))
print("Negative contractions:", sorted(set(re.findall(r"\b\w+n[’']t\b", txt, re.I))) or "none")
for w in ["stakeholder", "corpus", "utilize", "leverage", "ensure", "in order to", "please", "simply", "easily", "note that", "e.g.", "i.e."]:
    n = len(re.findall(r"\b" + re.escape(w), txt, re.I))
    if n:
        print(f"Word to check: {w!r} x{n}")
us = r"\b(color|behavior|center|favorite|labeled|canceled|catalog|gray|analyz\w*)\b"
spell = collections.Counter(m.group(0).lower() for m in re.finditer(us, txt, re.I))
print("US spellings:", dict(spell) or "none")

punct = [li.get_text(" ", strip=True)[:90] for li in main.find_all("li")
         if not li.find(["ul", "ol", "p", "li"]) and re.search(r"[.;:]$", li.get_text(" ", strip=True))]
print("List items ending in punctuation:", len(punct))
for p in punct[:20]:
    print("   ", p)

long = []
for el in main.find_all(["p", "li", "td", "summary"]):
    if el.find(["p", "li", "ul", "ol", "table"]):
        continue
    t = re.sub(r"\s+", " ", el.get_text(" ", strip=True))
    long += [s for s in re.split(r"(?<=[.!?])\s+", t) if len(s.split()) > 25]
print("Sentences over 25 words:", len(long))
for s in long[:20]:
    print("   ", s[:200])

if dups or broken:
    sys.exit("Fix the duplicate IDs or broken links above.")
