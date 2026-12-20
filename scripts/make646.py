"""6.46 mock-up (from the 6.43 trial; 6.44 and 6.45 were pictures only): the step screens of How to sign in, Check your NHS
login and How to install the App (`#hsi-doc`, `#cnl-doc`, `#ins-doc`).

1. The full list of instructions stays beside the video on every iPhone (no row of ticks with one instruction at a time).
   The fitting code is NOT changed: the list fits again because the line that names the screen the video has reached
   (`.tp.tp-arr`, 6.32) no longer takes room in the list.
2. That line is shown under the video as a label `.ys` ("You should see" + the service's sign + the screen's name). The video
   is never made smaller for it: where there is no room for the full label the words "You should see" are left out
   (`html.ys-c`), and where even that does not fit the label sits over the bottom edge of the phone picture by the few
   pixels it needs (`data-ys-over` on <html> says how many). The label box is the same size and in the same place on every
   step of a guide. The original line stays in the list for screen readers (hidden from sight only).
3. Finished instructions keep their green tick with darker words; the key words are semi-bold (600).

Writes preview/mockup-6.46.html and releases/GM_Early_Years_App_iPhone_v6.46.html. The trial (preview/index.html, 6.43)
and the live guide (index.html, 6.22) are not touched.
usage: python3 scripts/make646.py releases/GM_Early_Years_App_iPhone_v6.43.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
OLD, V = '6.43', '6.46'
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
CSS = r'''<style>/* 6.46 mock-up: the full list beside the video; the name of the screen reached is a label under the video */
.vd .tsk .tp.tp-arr{position:absolute!important;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);clip-path:inset(50%);white-space:nowrap}
.vd .tx{opacity:1!important;text-wrap:balance}
.vd li.ys-done .tx{color:#b9c6d0}
html[data-skin="pro"] .vd li.ys-done .tx{color:#44545f}
.vd .ty mark{font-weight:600}   /* 700 made the list a line longer on one iPhone size, which made the video smaller */
.ys{position:absolute;z-index:3;box-sizing:border-box;display:grid;align-items:center;padding:8px 10px 9px;border-radius:6px 6px 16px 16px;background:#14283a;box-shadow:0 0 0 1.5px rgba(255,255,255,.18),0 8px 20px rgba(0,0,0,.35);opacity:0;transform:translateY(-6px);transition:opacity .35s ease,transform .35s ease;pointer-events:none}
.ys.on{opacity:1;transform:none}
.ys-i{grid-area:1/1;display:flex;align-items:center;gap:9px;min-width:0;opacity:0;transition:opacity .3s ease}
.ys-i.on{opacity:1}
.ys .tp-ic{width:30px;height:30px;flex:0 0 auto;margin:0}
.ys-k{display:block;white-space:nowrap;font:800 11.5px/1.2 Montserrat,sans-serif;letter-spacing:.07em;text-transform:uppercase;color:#a9bac6;margin-bottom:2px}
.ys-n{display:block;font:700 15px/1.2 "Source Sans 3",system-ui,sans-serif;color:#eef3f7}
html[data-skin="pro"] .ys{background:#fff;box-shadow:0 0 0 1.5px rgba(15,42,61,.16),0 8px 20px rgba(15,42,61,.16)}
html[data-skin="pro"] .ys-k{color:#4a5b67}
html[data-skin="pro"] .ys-n{color:#0f2a3d}
html.ys-c .ys{padding:4px 8px 5px;border-radius:6px 6px 14px 14px}
html.ys-c .ys-k{display:none}
html.ys-c .ys .tp-ic{width:24px;height:24px}
html.ys-c .ys-i{gap:7px}
html.ys-c .ys-n{line-height:1.15}
@media (prefers-reduced-motion:reduce){.ys,.ys-i{transition:none}}
</style>'''
JS = r'''<script>/* 6.46 mock-up: the label under the video. It never changes the size of the video (see scripts/make646.py). */
(function(){
 var NAME=/*NAMES*/{}, R=document.documentElement, vds=[], sig='';
 function build(){ vds=[].slice.call(document.querySelectorAll('.vd')); if(!vds.length) return false;
  vds.forEach(function(v){ if(v.querySelector('.ys')) return; var d=document.createElement('div'); d.className='ys'; d.setAttribute('aria-hidden','true');
   [].slice.call(v.querySelectorAll('.tsk .tp-arr')).forEach(function(a,k){ var b=a.querySelector('b'), full=a.textContent.replace(/\s+/g,' ').trim(), nm=NAME[full]||(b?b.textContent:full);
    a.setAttribute('data-ys',k); var i=document.createElement('div'); i.className='ys-i'; i.setAttribute('data-ys',k);
    var ic=document.createElement('i'); ic.className=a.querySelector('.tp-ic').className; var t=document.createElement('span');
    var kk=document.createElement('span'); kk.className='ys-k'; kk.textContent='You should see'; var n=document.createElement('span'); n.className='ys-n'; n.textContent=nm;
    t.appendChild(kk); t.appendChild(n); i.appendChild(ic); i.appendChild(t); d.appendChild(i); });
   v.appendChild(d); }); return true; }
 function tallest(){ return Math.max.apply(null,vds.map(function(v){ var y=v.querySelector('.ys'); y.style.minHeight=''; return y.offsetHeight; })); }
 function layout(){ if(!vds.length) return;
  var ph=vds[0].querySelector('.phn'); if(!ph||!ph.offsetWidth) return;
  vds.forEach(function(v){ var p=v.querySelector('.phn'), y=v.querySelector('.ys'); y.style.left=p.offsetLeft+'px'; y.style.width=p.offsetWidth+'px'; });
  var room=Math.min.apply(null,vds.map(function(v){ var p=v.querySelector('.phn'); return v.clientHeight-(p.offsetTop+p.offsetHeight); }));
  R.classList.remove('ys-c'); var h=tallest(), gap=8, over=0;
  if(h+gap>room){ R.classList.add('ys-c'); h=tallest(); gap=6; if(h+gap>room){ gap=4; over=Math.max(0,Math.ceil(h+gap-room)); } }
  vds.forEach(function(v){ var p=v.querySelector('.phn'), y=v.querySelector('.ys'); y.style.minHeight=h+'px'; y.style.top=(p.offsetTop+p.offsetHeight+gap-over)+'px'; });
  R.setAttribute('data-ys-form',R.classList.contains('ys-c')?'short':'full'); R.setAttribute('data-ys-over',over); }
 function tick(){ if(!vds.length&&!build()){ return requestAnimationFrame(tick); }
  var p=vds[0].querySelector('.phn'), g=p.offsetWidth+'x'+p.offsetHeight+'x'+vds[0].clientHeight+'x'+innerWidth+'x'+(R.getAttribute('data-skin')||'');
  if(g!==sig){ sig=g; layout(); }
  vds.forEach(function(v){ var cur=null;
   [].slice.call(v.querySelectorAll('.tsk>li')).forEach(function(li){ var dn=li.querySelector('.tn .dn');
    li.classList.toggle('ys-done',!!dn&&parseFloat(dn.style.opacity||0)>.5);
    [].slice.call(li.querySelectorAll('.tp-arr')).forEach(function(a){ if(parseFloat(a.style.opacity||0)>.5) cur=a.getAttribute('data-ys'); }); });
   var y=v.querySelector('.ys'); y.classList.toggle('on',cur!==null);
   if(cur!==null) [].slice.call(y.children).forEach(function(c){ c.classList.toggle('on',c.getAttribute('data-ys')===cur); }); });
  requestAnimationFrame(tick); }
 if(document.fonts&&document.fonts.ready) document.fonts.ready.then(function(){ sig=''; });
 requestAnimationFrame(tick);
})();</script>'''
NAMES = {
    'This is the GM Early Years App sign-in page.': 'App sign\u2011in page',
    'This is the GM Early Years App, with Send Code.': 'Send Code',
    'The GM Early Years App opens, with a message on top.': 'The App, with a message',
    'This is your My details page. You\u2019re signed in.': 'My details',
    'This is the GM Early Years App in the results.': 'The App in the results',
    'The GM Early Years App is now installed.': 'The App, now installed',
    'The App is on your Home Screen, called Early Years.': 'The Early Years icon',
}
for d_id in ('hsi-doc', 'cnl-doc', 'ins-doc'):
    d = get(d_id)
    arrs = re.findall(r"arr:\{t:'([^']*)'", d); assert arrs, d_id
    i = d.rindex('</head>'); d = d[:i] + CSS + d[i:]
    i = d.rindex('</body>'); d = d[:i] + JS.replace('/*NAMES*/{}', json.dumps(NAMES, ensure_ascii=False)) + d[i:]
    put(d_id, d)
used = set()
for d_id in ('hsi-doc', 'cnl-doc', 'ins-doc'):
    for t in re.findall(r"arr:\{t:'([^']*)'", get(d_id)):
        used.add(t.replace('[', '').replace(']', ''))
assert set(NAMES) <= used, set(NAMES) - used

# ------------------------------------------------------------------ revision history: a row for the mock-up, above 6.43
a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.43</span>')
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">20 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6.43): in the step-by-step guides every instruction stays beside the video on every iPhone; '
       'the screen you should have reached is named on a label under the video; the video keeps its size</span></span></div></li>')
s = s[:a] + ROW + s[a:]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
