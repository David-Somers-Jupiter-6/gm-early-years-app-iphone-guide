"""5.89 (trial): mock-ups 5.86 to 5.88 put into the trial. David, 14 Dec 2026: "Add to the trial."
Mock-up 5.88 is a whole copy of the guide (5.85 -> 5.86 -> 5.87 -> 5.88), so this only:
 - sets the version to 5.89 (also inside the seven presentations that carry it in their own title);
 - replaces the three "Mock-up: ..." rows (5.86 to 5.88) in the revision history with one 5.89 row.
Writes preview/index.html and releases/GM_Early_Years_App_iPhone_v5.89.html. The live guide (index.html) stays at 5.63.
usage: python3 scripts/make589.py releases/GM_Early_Years_App_iPhone_v5.88.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.89', '5.88'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')


def get(doc_id):
    tag = f'<script type="application/json" id="{doc_id}">'
    a = s.index(tag) + len(tag); b = s.index('</script>', a)
    return json.loads(s[a:b])


def put(doc_id, html):
    global s
    tag = f'<script type="application/json" id="{doc_id}">'
    a = s.index(tag) + len(tag); b = s.index('</script>', a)
    s = s[:a] + json.dumps(html, ensure_ascii=False).replace('</', '<\\/') + s[b:]


for doc_id in ('wel-doc', 'tsh-doc', 'sup-doc', 'nhs-doc', 'chk-doc', 'gmd-doc', 'hvt-doc'):
    d = get(doc_id); assert d.count(f' · {OLD} · ') == 1, doc_id
    d = d.replace(f' · {OLD} · ', f' · {V} · '); d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d); put(doc_id, d)

rows = list(re.finditer(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.8[6-8]</span>.*?</li>', s))
assert len(rows) == 3 and all('Mock-up:' in m.group(0) for m in rows), len(rows)
assert s[rows[0].start():rows[-1].end()] == ''.join(m.group(0) for m in rows)   # next to each other
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">14 Dec 2026</span>'
       '<span class="rv5-p">Trial of mock-ups 5.86 to 5.88: the old page order back (Welcome and A handy tip, then Your Health '
       'Visiting team, then a new page, Help me sign in, then Before you sign in); one How to sign in page, which opens from '
       'Next, Contents, Search and links; its first screen marks the big step: You\u2019re ready to sign in</span>'
       '</span></div></li>')
s = s[:rows[0].start()] + ROW + s[rows[-1].end():]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', 'preview/index.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
