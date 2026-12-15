"""5.98 (trial): mock-ups 5.96 and 5.97 put into the trial. David, 15 Dec 2026: "Add 5.97 to the trial."
Mock-up 5.97 is a whole copy of the guide (5.95 trial -> 5.96 -> 5.97), so this only:
 - sets the version to 5.98 (also inside the presentations that carry it in their own title);
 - replaces the two "Mock-up: ..." rows (5.96 and 5.97) in the revision history with one 5.98 row.
Writes preview/index.html and releases/GM_Early_Years_App_iPhone_v5.98.html. The live guide (index.html) stays at 5.63.
usage: python3 scripts/make598.py releases/GM_Early_Years_App_iPhone_v5.97.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.98', '5.97'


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
docs = re.findall(r'<script type="application/json" id="([a-z]+-doc)">', s)
n = 0
for d_id in docs:
    d = get(d_id)
    if f' · {OLD} · ' not in d and f"'{OLD}'" not in d: continue
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d); put(d_id, d); n += 1
assert n >= 9, (n, docs)
left = re.sub(r'//[^\n]*|/\*.*?\*/', '', ''.join(get(i) for i in docs), flags=re.S)   # code comments may name the version that made them
assert OLD not in left, 'a presentation still says ' + OLD

rows = list(re.finditer(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.9[67]</span>.*?</li>', s))
assert len(rows) == 2 and all('Mock-up' in m.group(0) for m in rows), len(rows)
assert s[rows[0].start():rows[-1].end()] == ''.join(m.group(0) for m in rows)   # next to each other
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">15 Dec 2026</span>'
       '<span class="rv5-p">Trial of mock-ups 5.96 and 5.97: Pause is a round button and Paused is plain to see; the Welcome '
       'has a part of its own for the buttons, Using this guide: one button at a time, ringed and named while its line is read, '
       'then all four named together</span></span></div></li>')
s = s[:rows[0].start()] + ROW + s[rows[-1].end():]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', 'preview/index.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB', n, 'presentations')
