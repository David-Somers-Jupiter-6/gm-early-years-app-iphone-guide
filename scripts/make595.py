"""5.95 (trial): mock-ups 5.90 to 5.94 put into the trial. David, 14 Dec 2026: "Add updates to the trial."
Mock-up 5.94 is a whole copy of the guide (5.89 -> 5.90 -> ... -> 5.94), so this only:
 - sets the version to 5.95 (also inside the eight presentations that carry it in their own title);
 - replaces the five "Mock-up: ..." rows (5.90 to 5.94) in the revision history with one 5.95 row.
Writes preview/index.html and releases/GM_Early_Years_App_iPhone_v5.95.html. The live guide (index.html) stays at 5.63.
usage: python3 scripts/make595.py releases/GM_Early_Years_App_iPhone_v5.94.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.95', '5.94'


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
k = s.count('?v=' + OLD); assert k > 20, k; s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
for d_id in ('wel-doc', 'tsh-doc', 'sup-doc', 'nhs-doc', 'chk-doc', 'gmd-doc', 'hvt-doc', 'sig-doc', 'nls-doc'):
    d = get(d_id); assert d.count(f' · {OLD} · ') == 1, d_id
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d); put(d_id, d)

rows = list(re.finditer(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.9[0-4]</span>.*?</li>', s))
assert len(rows) == 5 and all('Mock-up:' in m.group(0) for m in rows), len(rows)
assert s[rows[0].start():rows[-1].end()] == ''.join(m.group(0) for m in rows)   # next to each other
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">14 Dec 2026</span>'
       '<span class="rv5-p">Trial of mock-ups 5.90 to 5.94: Help me sign in in the new design (why we check first, then the two '
       'stages, each marked Done with a tick once finished; Before you sign in comes back to it at the end); the Activation Link '
       'example says what it is first, then shows it, then points at the link; NHS login Support in the new design</span>'
       '</span></div></li>')
s = s[:rows[0].start()] + ROW + s[rows[-1].end():]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', 'preview/index.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
