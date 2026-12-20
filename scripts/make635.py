"""6.35 (trial): mock-up 6.34 put into the trial. David, 20 Dec 2026: "Please fix and add to trial".
Mock-up 6.34 is a whole copy of the guide (6.22 trial -> 6.23 -> 6.24 -> 6.25 -> 6.26 -> 6.27 -> 6.28 -> 6.29 -> 6.32 -> 6.34;
6.30/6.31 were for comparing and are left out; 6.33 was the first build of 6.34, not published), so this only:
 - sets the version to 6.35 (also inside the presentations that carry it in their own title or VERSION);
 - replaces the nine "Mock-up ..." rows (6.34 back to 6.23) in the revision history with one 6.35 row.
Writes preview/index.html and releases/GM_Early_Years_App_iPhone_v6.35.html. The live guide (index.html) stays at 6.22.
usage: python3 scripts/make635.py releases/GM_Early_Years_App_iPhone_v6.34.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
OLD, V = '6.34', '6.35'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


def get(i):
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); return json.loads(s[a:s.index('</script>', a)])


def put(i, h):
    global s
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); b = s.index('</script>', a)
    s = s[:a] + json.dumps(h, ensure_ascii=False).replace('</', '<\\/') + s[b:]


rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 0, k; s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
for d_id in re.findall(r'<script type="application/json" id="([a-z]+-doc)">', s):
    d = get(d_id)
    if f' · {OLD} · ' not in d and f"'{OLD}'" not in d: continue
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d); put(d_id, d)
c = get('cnl-doc'); c = c.replace(f'mock-up {OLD} · ', f'{V} · '); put('cnl-doc', c)   # its page title said "mock-up"

rows = list(re.finditer(r'<li><div class="li cmp rv5"><span class="rv5-v">(?:6\.34|6\.32|6\.29|6\.28|6\.27|6\.26|6\.25|6\.24|6\.23)</span>.*?</li>', s))
assert len(rows) == 9, len(rows)
assert s[rows[0].start():rows[-1].end()] == ''.join(m.group(0) for m in rows)   # next to each other
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">20 Dec 2026</span>'
       '<span class="rv5-p">Trial of mock-ups 6.23 to 6.34: page titles and buttons like the presentations; NHS login problems and '
       'GM Early Years App set out like Contents, with a new Getting set up page; How to sign in names the screen each step ends on; '
       'Check your NHS login step by step with short videos</span></span></div></li>')
s = s[:rows[0].start()] + ROW + s[rows[-1].end():]
assert 'Mock-up (from' not in s[s.index('rv5-v">' + V):s.index('rv5-v">6.22')]
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', 'preview/index.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
