"""6.22 (trial): the 6.20 trial plus one fix. David, 18 Dec 2026 (screenshot, How to sign in, Step 1 of 6, iPhone): "the steps
are all completed, but the final step is not given a green tick. Is there a reason for this? If not, could it be fixed?"

Cause: in #hsi-doc each task's tick starts to appear at its `end` (the last task's end = the end of the video) and takes 0.25 s
to come in. Next on a step stops at the end of the video and waits there, so the last task's circle stayed empty (no yellow
number, no tick) until Next was tapped again. Played through without Next, the tick came 0.25 s after the video had ended.
Fix: the last task of each step ends 0.45 s before the end of its video, so its tick is fully drawn by the moment the video
ends (every step's video already shows the finished result by then). Nothing else changes. Mock-up 6.21 (round buttons on the
pages) is not part of this.
Writes preview/index.html and releases/GM_Early_Years_App_iPhone_v6.22.html. Live is 5.63.
usage: python3 scripts/make622.py releases/GM_Early_Years_App_iPhone_v6.20.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
OLD, V = '6.20', '6.22'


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

d = get('hsi-doc')
a = "end=i<P.tasks.length-1?VL+P.tasks[i+1].s:VL+P.total;"
assert d.count(a) == 1
d = d.replace(a, "end=i<P.tasks.length-1?VL+P.tasks[i+1].s:VL+P.total-.45;   // 6.22: the last tick is drawn by the end of the video")
put('hsi-doc', d)

a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.20</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">18 Dec 2026</span>'
       '<span class="rv5-p">How to sign in: the last task of each step gets its green tick when the video ends, also after '
       'tapping Next</span></span></div></li>')
s = s[:a] + ROW + s[a:]
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', 'preview/index.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
