"""6.50 mock-up (from mock-up 6.49): How to install the App shows a **Get** button next to GM Early Years, as a first-time
carer sees it, with the gold box round the whole button (David, 21 Dec 2026). The recording showed a cloud-with-arrow,
because the App had been downloaded on that iPhone before, while the instruction says "tap Get".

Only `#ins-doc` changes: steps 2 and 3 use the videos `g-inst2-2g` and `g-inst2-3g`, made from the old ones by
`scripts/assets/install2/get_button.py clips` (same length and timings, so no words or times change). The picture on
step 2's question (`clips/g-inst2-2g-end.jpg`) is made here. The old videos stay for the trial (6.43) and older mock-ups.

Writes preview/mockup-6.50.html and releases/GM_Early_Years_App_iPhone_v6.50.html. Trial (6.43) and live (6.22) untouched.
usage: python3 scripts/make650.py releases/GM_Early_Years_App_iPhone_v6.49.html"""
import json, re, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
OLD, V = '6.49', '6.50'
DOCS = re.findall(r'<script type="application/json" id="([a-z]+-doc)">', s)
assert len(DOCS) == 10, DOCS


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


def get(i):
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); return json.loads(s[a:s.index('</script>', a)])


def put(i, h):
    global s
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); b = s.index('</script>', a)
    s = s[:a] + json.dumps(h, ensure_ascii=False).replace('</', '<\\/') + s[b:]


def drep(d, a, b, n=1):
    assert d.count(a) == n, (a[:100], d.count(a)); return d.replace(a, b)


# ------------------------------------------------------------------ version
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 0, k; s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
for d_id in DOCS:
    d = get(d_id)
    if f' · {OLD} · ' not in d and f"'{OLD}'" not in d: continue
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d); put(d_id, d)

# ------------------------------------------------------------------ How to install the App: the videos with Get
d = get('ins-doc')
for v in ('g-inst2-2', 'g-inst2-3'):
    assert (ROOT / 'clips' / f'{v}g.mp4').exists() and (ROOT / 'clips' / f'{v}g.jpg').exists(), f'run scripts/assets/install2/get_button.py clips first ({v}g)'
    d = drep(d, f"vid:'{v}',", f"vid:'{v}g',")
assert 'Next to [GM Early Years], tap [Get].' in d
put('ins-doc', d)
for v in ('g-inst2-2g', 'g-inst2-3g'):       # the picture for the question: the video's last frame (as make649.py)
    out = ROOT / 'clips' / f'{v}-end.jpg'
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-sseof', '-0.2', '-i', str(ROOT / 'clips' / f'{v}.mp4'), '-frames:v', '1',
                    '-vf', 'scale=418:-2', '-q:v', '4', str(out)], check=True)
    assert out.stat().st_size > 5000, out

# ------------------------------------------------------------------ revision history: a row for the mock-up, above 6.49's
a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.49</span>')
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">21 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6.49): How to install the App shows a Get button next to GM Early Years, '
       'with the gold box round the whole button</span></span></div></li>')
s = s[:a] + ROW + s[a:]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
