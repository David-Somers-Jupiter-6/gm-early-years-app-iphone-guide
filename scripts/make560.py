"""5.60 (trial): mock-up 5.59 put into the trial. David, 13 Dec 2026: "Add the mock up to the trial."
Mock-up 5.59 is already a whole copy of the guide (built 5.56 -> 5.57 -> 5.58 -> 5.59), so this only:
 - sets the version to 5.60 (also inside the welcome and Who can help presentations, whose page titles still said 5.58);
 - replaces the three "Mock-up: ..." rows (5.57-5.59) in the revision history with one 5.60 row.
Writes preview/index.html and releases/GM_Early_Years_App_iPhone_v5.60.html.
usage: python3 scripts/make560.py releases/GM_Early_Years_App_iPhone_v5.59.html"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.60', '5.59'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(f"var VERSION='{OLD}'", f"var VERSION='{V}'", 2)
rep('<title>Your Health Visiting team · mock-up 5.58 ·', f'<title>Your Health Visiting team · {V} ·')
rep('<title>Welcome · 5.58 ·', f'<title>Welcome · {V} ·')

rows = list(re.finditer(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.5[7-9]</span>.*?</li>', s))
assert len(rows) == 3 and all('Mock-up:' in m.group(0) for m in rows), len(rows)
assert s[rows[0].start():rows[-1].end()] == ''.join(m.group(0) for m in rows)   # next to each other
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">13 Dec 2026</span>'
       '<span class="rv5-p">The guide leads the way from Start the guide: a welcome presentation (with how to use the controls), '
       'then Who can help, then Before you sign in, then How to sign in. Three things on the cover; the Your team card with call '
       'and address tiles; Next never stops; Home instead of the cross (from mock-ups 5.57 to 5.59)</span></span></div></li>')
s = s[:rows[0].start()] + ROW + s[rows[-1].end():]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', 'preview/index.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
