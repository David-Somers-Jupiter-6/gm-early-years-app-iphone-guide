"""6.51 mock-up (from mock-up 6.50): How to install the App (`#ins-doc`), two things David agreed on 21 Dec 2026:

1. Step 4 opens with the gold box round the whole Open button (video `g-inst2-4g`, made by
   `scripts/assets/install2/get_button.py clips`), the same box as at the end of step 3.
2. Step 3's tip under "tap Get" said "See a cloud instead? Tap the cloud, as here." The video now shows Get (6.50), so
   "as here" is wrong: it becomes "See a cloud instead? Tap the cloud." (Someone who has had the App before sees a cloud.)
   The tip about confirming is already there and is not changed: "You may need Face ID or your Apple ID password."

Writes preview/mockup-6.51.html and releases/GM_Early_Years_App_iPhone_v6.51.html. Trial (6.43) and live (6.22) untouched.
usage: python3 scripts/make651.py releases/GM_Early_Years_App_iPhone_v6.50.html"""
import json, re, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
OLD, V = '6.50', '6.51'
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

# ------------------------------------------------------------------ How to install the App
d = get('ins-doc')
assert (ROOT / 'clips' / 'g-inst2-4g.mp4').exists(), 'run scripts/assets/install2/get_button.py clips first'
d = drep(d, "vid:'g-inst2-4',", "vid:'g-inst2-4g',")
d = drep(d, "n:'See a cloud instead? Tap the cloud, as here.'", "n:'See a cloud instead? Tap the cloud.'")
assert "n:'You may need Face ID or your Apple ID password.'" in d
put('ins-doc', d)
out = ROOT / 'clips' / 'g-inst2-4g-end.jpg'
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-sseof', '-0.2', '-i', str(ROOT / 'clips' / 'g-inst2-4g.mp4'), '-frames:v', '1',
                '-vf', 'scale=418:-2', '-q:v', '4', str(out)], check=True)
assert out.stat().st_size > 5000, out

# ------------------------------------------------------------------ revision history: a row for the mock-up, above 6.50's
a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.50</span>')
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">21 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6.50): How to install the App: the gold box fits the Open button at the start of step 4; '
       'step 3’s tip about the cloud no longer says “as here”</span></span></div></li>')
s = s[:a] + ROW + s[a:]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
