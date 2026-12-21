"""6.48 mock-up (from the 6.43 trial; for comparing with mock-up 6.47): the step screens of How to sign in, Check your NHS
login and How to install the App (`#hsi-doc`, `#cnl-doc`, `#ins-doc`) with the VIDEO ON TOP and the words underneath at full
width, the way Google's and IKEA's how-to screens do it (Mobbin, 21 Dec 2026).

There is not room for the whole list under a tall iPhone recording, so this uses the guide's existing one-instruction-at-a-
time mode (`.vd.cmp`: a row of numbers/ticks, then the instruction being shown) on every iPhone, placed under the video.
The video is as tall as the room left above the words. **This makes the video smaller than live on most iPhones** (see the
table in CHANGELOG.md); that is the trade-off this mock-up is for showing.
The line naming the screen reached (`.tp-arr`) is kept for screen readers only, as in 6.47.

Writes preview/mockup-6.48.html and releases/GM_Early_Years_App_iPhone_v6.48.html. Trial (6.43) and live (6.22) untouched.
usage: python3 scripts/make648.py releases/GM_Early_Years_App_iPhone_v6.43.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
OLD, V = '6.43', '6.48'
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

# ------------------------------------------------------------------ the step screens
CSS = r'''<style>/* 6.48 mock-up: the video on top, the instruction being shown underneath at full width */
.vd .tsk .tp.tp-arr{position:absolute!important;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);clip-path:inset(50%);white-space:nowrap}
.vd{flex-direction:column-reverse;justify-content:flex-end;align-items:stretch;gap:16px}
.vd .phn{align-self:center}
.vd.cmp .tsk{flex:0 0 auto;align-self:stretch}
.vd .tx{text-wrap:balance}
.vd .ty mark{font-weight:600}
</style>'''
FIT_OLD = ("CMP=false; PS.forEach(function(Z){Z.vd.classList.remove('cmp')}); tryAll();\n"
           " // on the smallest screens: one task at a time under a row of numbers, so the video can stay large\n"
           " if(!done){ CMP=true; PS.forEach(function(Z){Z.vd.classList.add('cmp')}); tryAll(); if(!done){FS=17;PH=ph0*.8} }\n"
           " setV(FS,PH);")
FIT_NEW = ("/* 6.48 mock-up: always one instruction at a time, under the video; the video takes the height left above the words */\n"
           " CMP=true; PS.forEach(function(Z){Z.vd.classList.add('cmp')}); done=false;\n"
           " for(var f=20;f>=17&&!done;f--){ setV(f,120); var th=Math.max.apply(null,PS.map(function(Z){return Z.tsk.getBoundingClientRect().height}));\n"
           "  var ph=aMin-16-th-1; if(ph*AR>=CW*.44||f===17){ FS=f; PH=Math.max(120,ph); done=true; } }\n"
           " setV(FS,PH);")
for d_id in ('hsi-doc', 'cnl-doc', 'ins-doc'):
    d = get(d_id)
    d = drep(d, FIT_OLD, FIT_NEW)
    i = d.rindex('</head>'); d = d[:i] + CSS + d[i:]
    put(d_id, d)

# ------------------------------------------------------------------ revision history: a row for the mock-up, above 6.43
a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.43</span>')
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">21 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6.43, for comparing with 6.47): in the step-by-step guides the video is on top and the '
       'instruction being shown is underneath at full width; the video is smaller</span></span></div></li>')
s = s[:a] + ROW + s[a:]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
