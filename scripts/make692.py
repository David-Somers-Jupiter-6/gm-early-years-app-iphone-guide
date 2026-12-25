#!/usr/bin/env python3
"""6.92 TRIAL (not a milestone; David, 25 Dec 2026: "update the latest version to the trial. This is not a milestone").
Mock-up 6.90 as it is. 6.91 is the number on the picture of the three Welcome ideas (pictures only, nothing built).
- Revision history: the mock-up rows 6.80 to 6.90 become one row.
- Search reads the presentations' words again (scripts/search_words.py -> PRESW), as every trial build does.
Writes preview/index.html and releases/GM_Early_Years_App_iPhone_v6.92.html. The live guide (index.html) stays at 6.22.
usage: python3 scripts/make692.py preview/mockup-6.90.html"""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from search_words import entries
OLD, V = '6.90', '6.92'
ROOT = pathlib.Path(__file__).resolve().parent.parent
out = open(sys.argv[1], encoding='utf-8').read()

# ---- Search: the words inside the presentations, made again
PRESW = entries(out)
for e in PRESW: assert re.search(r'<section class="screen[^"]*" id="%s"' % re.escape(e['id']), out), e['id']
a = out.index('  var PRESW=['); b = out.index(';\n', a)
old = json.loads(out[a + len('  var PRESW='):b].replace('<\\/', '</'))
assert [e['id'] for e in old] == [e['id'] for e in PRESW]
out = out[:a] + '  var PRESW=' + json.dumps(PRESW, ensure_ascii=False).replace('</', '<\\/') + out[b:]

# ---- revision history: one row in place of the mock-up rows
MOCK = '6.90 6.88 6.85 6.84 6.83 6.82 6.81 6.80'.split()
rows = list(re.finditer(r'<li><div class="li cmp rv5"><span class="rv5-v">(?:%s)</span>.*?</li>' % '|'.join(re.escape(x) for x in MOCK), out)); assert len(rows) == len(MOCK), len(rows)
assert out[rows[0].start():rows[-1].end()] == ''.join(m.group(0) for m in rows)
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">25 Dec 2026</span>'
       '<span class="rv5-p">Trial, with mock-ups 6.80 to 6.90. Back, Done, Finish and Contents lead to the right place from every way in. '
       'How can we help?, Support Contacts, the troubleshooter, Troubleshooting, Getting set up and Contents share one menu design: Your Health Visiting team '
       'first, with the NHS mark; How to sign in with the App icon. The Welcome is one smooth page. Check your NHS login is in How to sign in’s design, '
       'with five steps, and the NHS login pages follow NHS login’s own help</span></span></div></li>')
out = out[:rows[0].start()] + '@@ROW@@' + out[rows[-1].end():]
n = len(re.findall(r'(?<![\d.])6\.90(?!\d)', out)); assert n == out.count(OLD), (n, out.count(OLD))
out = out.replace(OLD, V)
assert out.count('@@ROW@@') == 1; out = out.replace('@@ROW@@', ROW)
got = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out)[:3]; assert got == ['6.92', '6.79', '6.62'], got
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', 'preview/index.html'):
    (ROOT / o).write_text(out, encoding='utf-8')
print('written', V, n, 'version strings', f'{len(out.encode())/1e6:.2f} MB', len(PRESW), 'search entries')
