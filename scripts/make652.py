"""6.52 mock-up (from mock-up 6.51): two things from the fix plan's step-and-question-screens stage, for David to try
(21 Dec 2026). How to sign in, Check your NHS login, How to install the App (`#hsi-doc`, `#cnl-doc`, `#ins-doc`).

1. **Bigger** (review point A4): a small Bigger button on the video (`button.bgb` in `.phn`). It shows the same video as
   large as the screen allows (`.phn.big`, `html.bigv`), with the instruction being shown and Pause under it and a
   Smaller button that puts everything back (`.bigbar`). The video in its usual place does not change size or move:
   the large view is the same element, lifted over the page (position:fixed) while it is open, so the video keeps playing.
   It closes by itself when the step's video screen is left.
2. **Tap your answer** (B1, first half): while a question is waiting for an answer the line above Back and Next reads
   "Tap your answer" (`.pg-tya` in `#pg`, `html.q-ask`). Skip is not part of this mock-up.

Everything is one style block and one script added to each of the three docs; the fitting code is not touched.
Writes preview/mockup-6.52.html and releases/GM_Early_Years_App_iPhone_v6.52.html. Trial (6.43) and live (6.22) untouched.
usage: python3 scripts/make652.py releases/GM_Early_Years_App_iPhone_v6.51.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
OLD, V = '6.51', '6.52'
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

# ------------------------------------------------------------------ Bigger, and Tap your answer
CSS = r'''<style>/* 6.52 mock-up: Bigger (the video as large as the screen allows, and back) and "Tap your answer" */
.bgb{position:absolute;top:6px;right:6px;z-index:2;display:flex;align-items:center;gap:5px;height:28px;padding:0 10px 0 8px;border:0;border-radius:999px;background:rgba(11,24,36,.82);color:#fff;font:700 13px/1 Montserrat,sans-serif;letter-spacing:.01em;box-shadow:0 2px 8px rgba(0,0,0,.3);-webkit-tap-highlight-color:transparent;cursor:pointer}
.bgb::after{content:'';position:absolute;inset:-8px -6px -10px -8px}
.bgb svg{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round;flex:none}
.bgb:active{background:rgba(11,24,36,.95)}
.phn.big .bgb{display:none}
.bigbg,.bigbar{display:none}
html.bigv .vd.bigon .bigbg{display:block;position:fixed;inset:0;z-index:1000;background:#0B1620}
html.bigv[data-skin="pro"] .vd.bigon .bigbg{background:#EDF3F7}
html.bigv .vd.bigon .phn.big{position:fixed!important;left:var(--bl)!important;top:var(--bt)!important;width:var(--bw)!important;height:var(--bh)!important;z-index:1001;transform:none!important;opacity:1!important;filter:none!important;border-radius:26px}
html.bigv .vd.bigon .bigbar{display:flex;position:fixed;z-index:1002;left:12px;right:12px;bottom:calc(8px + env(safe-area-inset-bottom));height:56px;align-items:center;gap:10px}
.bigbar .bgp{flex:none;width:48px;height:48px;border-radius:50%;border:0;display:grid;place-items:center;background:#0E6185;color:#fff;box-shadow:0 3px 10px rgba(15,42,61,.25)}
.bigbar .bgp svg{width:22px;height:22px;fill:currentColor;stroke:none}
.bigbar .bgt{flex:1;min-width:0;margin:0;font:500 15px/1.25 "Source Sans 3",system-ui,sans-serif;color:#EEF3F7;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
html[data-skin="pro"] .bigbar .bgt{color:#0F2A3D}
.bigbar .bgs{flex:none;display:flex;align-items:center;gap:6px;height:48px;padding:0 16px 0 13px;border-radius:999px;border:0;background:#fff;color:#0E6185;font:800 16px/1 Montserrat,sans-serif;box-shadow:0 2px 8px rgba(15,42,61,.14),inset 0 0 0 1.5px rgba(14,97,133,.55)}
.bigbar .bgs svg{width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
html.bigv #tp,html.bigv #bx{visibility:hidden!important}
#pg{position:relative}
.pg-tya{display:none;position:absolute;left:0;top:0;height:16px;font:500 16px/16px "Source Sans 3",system-ui,sans-serif;color:#EEF3F7;white-space:nowrap}
.pg-tya b{font-weight:700}
html[data-skin="pro"] .pg-tya{color:#0F2A3D}
html.q-ask #pg .pg-tya{display:block}
html.q-ask #tp #pg>.pg-t{visibility:hidden!important}
</style>'''
JS = r'''<script>/* 6.52 mock-up: Bigger / Smaller for the step videos, and "Tap your answer" while a question waits */
(function(){
 var AR=836/1808, R=document.documentElement, big=null;
 var GROW='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 4h6v6M20 4l-7 7M10 20H4v-6M4 20l7-7"/></svg>';
 var SHRINK='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 10h-6V4M14 10l7-7M4 14h6v6M10 14l-7 7"/></svg>';
 function $$(q,e){return [].slice.call((e||document).querySelectorAll(q))}
 function shown(e){ return !!e&&getComputedStyle(e).visibility==='visible'&&e.getBoundingClientRect().width>0; }
 function place(){ var vw=innerWidth, vh=innerHeight, bar=56+8+10, top=12;
  var h=Math.min(vh-top-bar-10,(vw-24)/AR), w=h*AR;
  R.style.setProperty('--bw',Math.round(w)+'px'); R.style.setProperty('--bh',Math.round(h)+'px');
  R.style.setProperty('--bl',Math.round((vw-w)/2)+'px'); R.style.setProperty('--bt',top+'px'); }
 function open(vd){ if(big) return; big=vd; place(); vd.classList.add('bigon'); vd.querySelector('.phn').classList.add('big'); R.classList.add('bigv');
 }
 function close(){ if(!big) return; var vd=big; big=null; R.classList.remove('bigv'); vd.classList.remove('bigon'); vd.querySelector('.phn').classList.remove('big');
 }
 function build(){ var vds=$$('.vd'); if(!vds.length) return false;
  vds.forEach(function(vd){ var ph=vd.querySelector('.phn'); if(!ph||ph.querySelector('.bgb')) return;
   var b=document.createElement('button'); b.type='button'; b.className='bgb'; b.setAttribute('aria-label','Make the video bigger'); b.innerHTML=GROW+'<span>Bigger</span>'; ph.appendChild(b);
   b.addEventListener('click',function(e){ e.stopPropagation(); open(vd); });
   var bg=document.createElement('div'); bg.className='bigbg'; vd.insertBefore(bg,ph);
   var bar=document.createElement('div'); bar.className='bigbar';
   bar.innerHTML='<button type="button" class="bgp" aria-label="Pause"></button><p class="bgt" aria-live="polite"></p><button type="button" class="bgs" aria-label="Make the video smaller">'+SHRINK+'<span>Smaller</span></button>';
   vd.appendChild(bar);
   bar.querySelector('.bgs').addEventListener('click',function(e){ e.stopPropagation(); close(); });
   bar.querySelector('.bgp').addEventListener('click',function(e){ e.stopPropagation(); var np=document.getElementById('np'); if(np) np.click(); }); });
  var pg=document.getElementById('pg'); if(pg&&!pg.querySelector('.pg-tya')){ var t=document.createElement('span'); t.className='pg-tya'; t.innerHTML='Tap your <b>answer</b>'; pg.appendChild(t); }
  return true; }
 var ready=false;
 function tick(){ if(!ready) ready=build();
  if(ready){
   if(big){ if(!shown(big)) close(); else { var bar=big.querySelector('.bigbar'), p=bar.querySelector('.bgp');
     var vid=big.querySelector('video'), st=(vid&&vid.paused)?'Play':'Pause';
     if(p.getAttribute('aria-label')!==st){ p.setAttribute('aria-label',st); p.innerHTML=st==='Play'?'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/></svg>'; }
     var cur=null, last=null; $$('.tsk>li',big).forEach(function(li){ var on=li.querySelector('.tn .on'), dn=li.querySelector('.tn .dn');
       if(on&&parseFloat(on.style.opacity||0)>.5) cur=li; if(dn&&parseFloat(dn.style.opacity||0)>.5) last=li; });
     var li=cur||last||big.querySelector('.tsk>li'), vh=li&&li.querySelector('.tx .vh'), tx=vh?vh.textContent:'', t=bar.querySelector('.bgt'); if(t.textContent!==tx) t.textContent=tx; } }
   var ask=$$('.qc').some(function(q){ if(!shown(q)) return false; var qo=q.querySelector('.qo'); return !!qo&&qo.style.visibility!=='hidden'&&parseFloat(qo.style.opacity===''?1:qo.style.opacity)>.5; });
   if(R.classList.contains('q-ask')!==ask) R.classList.toggle('q-ask',ask); }
  requestAnimationFrame(tick); }
 addEventListener('resize',function(){ if(big) place(); });
 addEventListener('keydown',function(e){ if(e.key==='Escape') close(); });
 requestAnimationFrame(tick);
})();</script>'''
for d_id in ('hsi-doc', 'cnl-doc', 'ins-doc'):
    d = get(d_id)
    i = d.rindex('</head>'); d = d[:i] + CSS + d[i:]
    i = d.rindex('</body>'); d = d[:i] + JS + d[i:]
    put(d_id, d)

# ------------------------------------------------------------------ revision history: a row for the mock-up, above 6.51's
a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.51</span>')
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">21 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6.51): a Bigger button on the step videos, and “Tap your answer” on the questions</span></span></div></li>')
s = s[:a] + ROW + s[a:]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
