"""6.47 mock-up (from the 6.43 trial; like mock-up 6.46 but with NO label under the video): the step screens of How to sign in,
Check your NHS login and How to install the App (`#hsi-doc`, `#cnl-doc`, `#ins-doc`).

1. The full list of instructions stays beside the video on every iPhone (no row of ticks with one instruction at a time).
   The fitting code is NOT changed: the list fits again because the line that names the screen the video has reached
   (`.tp.tp-arr`, 6.32) no longer takes room in the list.
2. That line is not shown at all (David, 21 Dec: a title under the video does not look professional). The question after
   each step already asks about that screen. The line stays in the list for screen readers (hidden from sight only).
3. Finished instructions keep their green tick with darker words (`li.ys-done`); the key words are semi-bold (600; 700 made
   the list a line longer on one iPhone size, which made the video smaller).

Writes preview/mockup-6.47.html and releases/GM_Early_Years_App_iPhone_v6.47.html. The trial (preview/index.html, 6.43)
and the live guide (index.html, 6.22) are not touched.
usage: python3 scripts/make647.py releases/GM_Early_Years_App_iPhone_v6.43.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
OLD, V = '6.43', '6.47'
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
CSS = r'''<style>/* 6.47 mock-up: the full list beside the video; the line naming the screen reached is kept for screen readers only */
.vd .tsk .tp.tp-arr{position:absolute!important;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);clip-path:inset(50%);white-space:nowrap}
.vd .tx{opacity:1!important;text-wrap:balance}
.vd li.ys-done .tx{color:#b9c6d0}
html[data-skin="pro"] .vd li.ys-done .tx{color:#44545f}
.vd .ty mark{font-weight:600}
</style>'''
JS = r'''<script>/* 6.47 mock-up: marks the finished instructions (their words are darker, not faded) */
(function(){
 function tick(){ [].slice.call(document.querySelectorAll('.vd .tsk>li')).forEach(function(li){ var dn=li.querySelector('.tn .dn');
   var d=!!dn&&parseFloat(dn.style.opacity||0)>.5; if(li.classList.contains('ys-done')!==d) li.classList.toggle('ys-done',d); });
  requestAnimationFrame(tick); }
 requestAnimationFrame(tick);
})();</script>'''
for d_id in ('hsi-doc', 'cnl-doc', 'ins-doc'):
    d = get(d_id)
    assert re.findall(r"arr:\{t:'([^']*)'", d), d_id
    i = d.rindex('</head>'); d = d[:i] + CSS + d[i:]
    i = d.rindex('</body>'); d = d[:i] + JS + d[i:]
    put(d_id, d)

# ------------------------------------------------------------------ revision history: a row for the mock-up, above 6.43
a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.43</span>')
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">21 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6.43): in the step-by-step guides every instruction stays beside the video on every iPhone; '
       'the line naming each screen is no longer shown; the video keeps its size</span></span></div></li>')
s = s[:a] + ROW + s[a:]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
