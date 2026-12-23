#!/usr/bin/env python3
"""6.79 TRIAL (a milestone; David, 23 Dec 2026: "take the trial with Mock-up 6.78. This is a milestone").
Mock-up 6.78 as it is, plus what was left for a milestone:
- Search reads the presentations' words again (scripts/search_words.py -> PRESW): How to sign in's old questions are
  gone from Search; the troubleshooter's questions and choices can be found.
- Revision history: the mock-up rows 6.63 to 6.78 become one row.
Writes preview/index.html and releases/GM_Early_Years_App_iPhone_v6.79.html. The live guide (index.html) stays at 6.22.
usage: python3 scripts/make679.py releases/GM_Early_Years_App_iPhone_v6.78.html"""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from search_words import entries
OLD, V = '6.78', '6.79'
ROOT = pathlib.Path(__file__).resolve().parent.parent
out = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:70], s.count(a)); return s.replace(a, b)

# ---- Search: the words inside the presentations, made again
PRESW = entries(out)
for e in PRESW: assert re.search(r'<section class="screen[^"]*" id="%s"' % re.escape(e['id']), out), e['id']
a = out.index('  var PRESW=['); b = out.index(';\n', a)
old = json.loads(out[a + len('  var PRESW='):b].replace('<\\/', '</'))
assert [e['id'] for e in old] == [e['id'] for e in PRESW]
out = out[:a] + '  var PRESW=' + json.dumps(PRESW, ensure_ascii=False).replace('</', '<\\/') + out[b:]
hs = [e for e in PRESW if e['id'] == 's3'][0]['text']
assert 'Can you see the' not in hs and 'Does it show this screen?' in hs and 'I don’t have an NHS login yet' in hs

# ---- revision history: one row in place of the mock-up rows
MOCK = '6.78 6.77 6.76 6.75 6.74 6.73 6.72 6.71 6.70 6.69 6.68 6.65 6.63'.split()
rows = list(re.finditer(r'<li><div class="li cmp rv5"><span class="rv5-v">(?:%s)</span>.*?</li>' % '|'.join(re.escape(x) for x in MOCK), out)); assert len(rows) == len(MOCK), len(rows)
assert out[rows[0].start():rows[-1].end()] == ''.join(m.group(0) for m in rows)
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">23 Dec 2026</span>'
       '<span class="rv5-p">Trial, with mock-ups 6.63 to 6.78. The Welcome ends on How can we help? How to sign in is one smooth page: a clean run-through '
       'of the 7 steps, the video stays in place, and at the end of each step a box says what is next, with Watch again and Watch slowly. '
       'It remembers where you were for this visit only. The Sign-in troubleshooter (titled Troubleshooter) opens How to sign in with a question '
       'after each step: Yes or No, and it waits; No shows one plain list of what may have happened. After Change answer an answer can be chosen '
       'again. Search finds the troubleshooter’s questions</span></span></div></li>')
out = out[:rows[0].start()] + '@@ROW@@' + out[rows[-1].end():]
n = out.count(OLD); out = out.replace(OLD, V)
out = rep(out, '@@ROW@@', ROW)
got = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out)[:3]; assert got == ['6.79', '6.62', '6.43'], got
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', 'preview/index.html'):
    (ROOT / o).write_text(out, encoding='utf-8')
print('written', V, n, 'version strings', f'{len(out.encode())/1e6:.2f} MB', len(PRESW), 'search entries')
