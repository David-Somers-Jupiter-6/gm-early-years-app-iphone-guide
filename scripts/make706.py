#!/usr/bin/env python3
"""7.06 TRIAL, not a milestone (30 Dec 2026; David: "Add the updates to the trial") = mock-up 7.05 as it is.
What it brings to the trial (from mock-ups 7.04 and 7.05):
  - Before you sign in follows the rules for Back and Next inside a section (make705.py; the plan is
    claude/PLAN_back_next_and_text_sizes.md in the Project): after Back the guide waits; Back goes to the last thing
    you saw; an example always plays from its start; Back from a reply goes to its question; Next reads Skip on a
    question with no answer.
  - A handy tip, opened from See examples, has Back only (make704.py).
Nothing else changes: the ten presentations are 7.05's but for the version number (asserted below).
The two mock-up rows of the revision history (7.04, 7.05) become one 7.06 row. The Search words are made again
(scripts/search_words.py -> PRESW), as every trial build does.
Writes preview/index.html and releases/GM_Early_Years_App_iPhone_v7.06.html. The live guide (index.html) stays at 6.22.
usage: python3 scripts/make706.py preview/mockup-7.05.html"""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from search_words import entries
OLD, V = '7.05', '7.06'; MOCK = ['7.05', '7.04']
ROOT = pathlib.Path(__file__).resolve().parent.parent
out = open(sys.argv[1], encoding='utf-8').read()
DOCS = re.findall(r'<script type="application/json" id="([a-z]+-doc)">(.*?)</script>', out, re.S)

# ---- the Search words, made again from the presentations' own words
PRESW = entries(out)
for e in PRESW: assert re.search(r'<section class="screen[^"]*" id="%s"' % re.escape(e['id']), out), e['id']
a = out.index('  var PRESW=['); b = out.index(';\n', a)
old = json.loads(out[a + len('  var PRESW='):b].replace('<\\/', '</'))
assert [e['id'] for e in old] == [e['id'] for e in PRESW]
same_words = old == PRESW
out = out[:a] + '  var PRESW=' + json.dumps(PRESW, ensure_ascii=False).replace('</', '<\\/') + out[b:]

# ---- the revision history: the mock-up rows become one row
rows = list(re.finditer(r'<li><div class="li cmp rv5"><span class="rv5-v">(?:%s)</span>.*?</li>' % '|'.join(re.escape(x) for x in MOCK), out)); assert len(rows) == len(MOCK), len(rows)
assert out[rows[0].start():rows[-1].end()] == ''.join(m.group(0) for m in rows)
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">30 Dec 2026</span>'
       '<span class="rv5-p">Trial, with mock-ups 7.04 and 7.05. Before you sign in: after Back the guide waits; Back goes to the last thing you saw; '
       'an example always plays from its start; Back from a reply goes to its question; Next reads Skip on a question with no answer. '
       'A handy tip, opened from See examples, has Back only</span></span></div></li>')
out = out[:rows[0].start()] + '@@ROW@@' + out[rows[-1].end():]
n = len(re.findall(r'(?<![\d.])7\.05(?!\d)', out)); assert n == out.count(OLD), (n, out.count(OLD))
assert '7.04' not in out, out.count('7.04')
out = out.replace(OLD, V)
assert out.count('@@ROW@@') == 1; out = out.replace('@@ROW@@', ROW)
got = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out)[:3]; assert got == ['7.06', '7.03', '6.92'], got

# ---- nothing else: every presentation is 7.05's but for the version number
NEW = re.findall(r'<script type="application/json" id="([a-z]+-doc)">(.*?)</script>', out, re.S)
assert [k for k, _ in NEW] == [k for k, _ in DOCS]
for (k, was), (_, now) in zip(DOCS, NEW): assert was.replace(OLD, V) == now, k
for k, now in NEW: json.loads(now)
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', 'preview/index.html'):
    (ROOT / o).write_text(out, encoding='utf-8')
print('written', V, n, 'version strings', f'{len(out.encode())/1e6:.2f} MB', len(PRESW), 'search entries', '(the same words as 7.05)' if same_words else '(words changed)')
