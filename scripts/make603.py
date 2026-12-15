"""6.03 (trial): mock-ups 5.99 to 6.02 put into the trial. David, 15 Dec 2026, asked whether to put 6.02 on the trial: "Yes please"
Mock-up 6.02 is a whole copy of the guide (5.98 trial -> 5.99 -> 6.00 -> 6.01 -> 6.02), so this only:
 - sets the version to 6.03 (also inside the presentations that carry it in their own title);
 - replaces the four "Mock-up: ..." rows (5.99 to 6.02) in the revision history with one 6.03 row.
Writes preview/index.html and releases/GM_Early_Years_App_iPhone_v6.03.html. The live guide (index.html) stays at 5.63.
usage: python3 scripts/make603.py releases/GM_Early_Years_App_iPhone_v6.02.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '6.03', '6.02'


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

rows = list(re.finditer(r'<li><div class="li cmp rv5"><span class="rv5-v">(?:5\.99|6\.0[0-2])</span>.*?</li>', s))
assert len(rows) == 4 and all('Mock-up' in m.group(0) for m in rows), len(rows)
assert s[rows[0].start():rows[-1].end()] == ''.join(m.group(0) for m in rows)   # next to each other
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">15 Dec 2026</span>'
       '<span class="rv5-p">Trial of mock-ups 5.99 to 6.02: Your Health Visiting team finds your team first; its card reads top '
       'to bottom (Tap to call, Tap to open in Maps with a small map, what they can do), then says “When you’re ready, tap Next '
       'to sign in.” and rings Next; Help me sign in is called Let’s sign in</span></span></div></li>')
s = s[:rows[0].start()] + ROW + s[rows[-1].end():]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', 'preview/index.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB', n, 'presentations')
