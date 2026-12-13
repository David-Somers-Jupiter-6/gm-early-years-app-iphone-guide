"""5.56 (trial): mock-up 5.55 put into the trial. David, 12 Dec 2026: "add the mockup to the trial. Add the current trial
to live." (5.49 was made live first.)
Mock-up 5.55 is already a whole copy of the guide (built 5.49 -> 5.51 -> 5.52 -> 5.53 -> 5.54 -> 5.55), so this only:
 - sets the version to 5.56;
 - replaces the five "Mock-up: ..." rows (5.51-5.55) in the revision history with one 5.56 row;
 - names the version inside the Health Visiting team presentation 5.56.
Writes preview/index.html and releases/GM_Early_Years_App_iPhone_v5.56.html.
usage: python3 scripts/make556.py releases/GM_Early_Years_App_iPhone_v5.55.html"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.56', '5.55'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rows = list(re.finditer(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.5[1-5]</span>.*?</li>', s))
assert len(rows) == 5 and all('Mock-up:' in m.group(0) for m in rows), len(rows)
assert s[rows[0].start():rows[-1].end()] == ''.join(m.group(0) for m in rows)   # next to each other
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">12 Dec 2026</span>'
       '<span class="rv5-p">Your Health Visiting team: the page is now a presentation that explains first, then asks one question '
       'at a time, with the presentation controls (from mock-up 5.55); Find your team is in Contents</span></span></div></li>')
s = s[:rows[0].start()] + ROW + s[rows[-1].end():]
rep(f"var VERSION='{OLD}'", f"var VERSION='{V}'")
rep(f'mock-up {OLD} ·', f'{V} ·')
rep('/* mock-ups 5.51-5.55: reaching either Health Visiting team page', '/* from 5.56 (mock-ups 5.51-5.55): reaching either Health Visiting team page')

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', 'preview/index.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
