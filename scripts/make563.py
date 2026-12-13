"""5.63 (trial, then live): mock-up 5.62 put into the trial and made live. David, 13 Dec 2026: "Add 5.62 to the trial and live."
Mock-up 5.62 is already a whole copy of the guide (built 5.60 -> 5.61 -> 5.62), so this only:
 - sets the version to 5.63 (also inside the four presentations that carry it: Welcome, Troubleshooting, Support and contacts,
   Your Health Visiting team);
 - replaces the two "Mock-up: ..." rows (5.61, 5.62) in the revision history with one 5.63 row.
Writes preview/index.html and releases/GM_Early_Years_App_iPhone_v5.63.html (index.html is then a copy of the release).
usage: python3 scripts/make563.py releases/GM_Early_Years_App_iPhone_v5.62.html"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.63', '5.62'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(f"var VERSION='{OLD}'", f"var VERSION='{V}'", 4)
for t in ('Your Health Visiting team', 'Welcome', 'Troubleshooting', 'Support and contacts'):
    rep(f'<title>{t} · {OLD} ·', f'<title>{t} · {V} ·')

rows = list(re.finditer(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.6[12]</span>.*?</li>', s))
assert len(rows) == 2 and all('Mock-up:' in m.group(0) for m in rows), len(rows)
assert s[rows[0].start():rows[-1].end()] == ''.join(m.group(0) for m in rows)   # next to each other
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">13 Dec 2026</span>'
       '<span class="rv5-p">A more positive welcome that ends with How can we help? (Help me sign in, Something went wrong, '
       'Contact someone); Troubleshooting and Support and contacts are presentations that ask what you need '
       '(from mock-ups 5.61 and 5.62)</span></span></div></li>')
s = s[:rows[0].start()] + ROW + s[rows[-1].end():]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', 'preview/index.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
