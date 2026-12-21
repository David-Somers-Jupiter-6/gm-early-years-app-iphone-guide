"""6.53 mock-up (from mock-up 6.51; a second design for Bigger, after David tried 6.52 on 21 Dec 2026). How to sign in,
Check your NHS login, How to install the App (`#hsi-doc`, `#cnl-doc`, `#ins-doc`).

David on 6.52: the Bigger button at the top of the video got in the way, and the large view lost the Back / Pause / Next
bar. So in 6.53:
1. **Bigger sits at the bottom of the video**, as a tab on its bottom edge (`button.bgb`, centred, half over the edge), and
   **Smaller sits in the same place on the large video**. One button, two states.
2. **The bar stays** (Back, Pause, Next and the line above them). The large video (`.phn.big`, position:fixed, sized by
   `--bw --bh --bl --bt`) fills the screen above the bar; `.bigbg` covers the page and `#tp` is lifted above it (z-index), so the bar sits on the same plain background.
   Only the Contents button (`#bx`) is hidden while it is open. It closes when the step's video screen is left
   (Next, Back, or the step ending).
3. **Tap your answer** stays as in 6.52 (David: keep it).

The video in its usual place does not change size or move. One style block and one script per doc; fitting code untouched.
Writes preview/mockup-6.53.html and releases/GM_Early_Years_App_iPhone_v6.53.html. Trial (6.43) and live (6.22) untouched.
usage: python3 scripts/make653.py releases/GM_Early_Years_App_iPhone_v6.51.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
OLD, V = '6.51', '6.53'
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
CSS = r'''<style>/* 6.53 mock-up: Bigger / Smaller as a tab on the video's bottom edge; the bar stays; "Tap your answer" */
.vd .phn{overflow:visible}
.vd .phn>video{border-radius:inherit}
.bgb{position:absolute;left:50%;bottom:-15px;transform:translateX(-50%);z-index:3;display:flex;align-items:center;gap:6px;height:32px;padding:0 13px 0 11px;border:0;border-radius:999px;background:#fff;color:#0E6185;font:800 14px/1 Montserrat,sans-serif;white-space:nowrap;box-shadow:0 3px 10px rgba(15,42,61,.28),inset 0 0 0 1.5px rgba(14,97,133,.55);-webkit-tap-highlight-color:transparent;cursor:pointer}
.bgb::after{content:'';position:absolute;inset:-7px -8px}
.bgb svg{width:15px;height:15px;fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round;flex:none}
.bgb:active{background:#EEF4F8}
.bgb .s0{display:contents}
.bgb .s1,.phn.big .bgb .s0{display:none}
.phn.big .bgb .s1{display:contents}
.phn.big .bgb{height:38px;bottom:-19px;font-size:16px;padding:0 16px 0 13px}
.bigbg{display:none}
html.bigv .vd.bigon .bigbg{display:block;position:fixed;inset:0;z-index:1000;background:#0B1620}
html.bigv #tp{position:relative;z-index:1003}
html.bigv[data-skin="pro"] .vd.bigon .bigbg{background:#EDF3F7}
html.bigv .vd.bigon .phn.big{position:fixed!important;left:var(--bl)!important;top:var(--bt)!important;width:var(--bw)!important;height:var(--bh)!important;z-index:1001;transform:none!important;opacity:1!important;filter:none!important;border-radius:26px}
html.bigv #bx{visibility:hidden!important}
#pg{position:relative}
.pg-tya{display:none;position:absolute;left:0;top:0;height:16px;font:500 16px/16px "Source Sans 3",system-ui,sans-serif;color:#EEF3F7;white-space:nowrap}
.pg-tya b{font-weight:700}
html[data-skin="pro"] .pg-tya{color:#0F2A3D}
html.q-ask #pg .pg-tya{display:block}
html.q-ask #tp #pg>.pg-t{visibility:hidden!important}
</style>'''
JS = r'''<script>/* 6.53 mock-up: Bigger / Smaller for the step videos (the bar stays), and "Tap your answer" while a question waits */
(function(){
 var AR=836/1808, R=document.documentElement, big=null;
 var GROW='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 4h6v6M20 4l-7 7M10 20H4v-6M4 20l7-7"/></svg>';
 var SHRINK='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 10h-6V4M14 10l7-7M4 14h6v6M10 14l-7 7"/></svg>';
 function $$(q,e){return [].slice.call((e||document).querySelectorAll(q))}
 function shown(e){ return !!e&&getComputedStyle(e).visibility==='visible'&&e.getBoundingClientRect().width>0; }
 function place(){ var vw=innerWidth, vh=innerHeight, tp=document.getElementById('tp'), bar=tp?Math.ceil(vh-tp.getBoundingClientRect().top):110, top=10, tab=24;
  var h=Math.min(vh-bar-top-tab,(vw-24)/AR), w=h*AR;
  R.style.setProperty('--barh',bar+'px'); R.style.setProperty('--bw',Math.round(w)+'px'); R.style.setProperty('--bh',Math.round(h)+'px');
  R.style.setProperty('--bl',Math.round((vw-w)/2)+'px'); R.style.setProperty('--bt',top+'px'); }
 function label(vd){ var b=vd.querySelector('.bgb'); b.setAttribute('aria-label',vd===big?'Make the video smaller':'Make the video bigger'); }
 function open(vd){ if(big) return; big=vd; place(); vd.classList.add('bigon'); vd.querySelector('.phn').classList.add('big'); R.classList.add('bigv'); label(vd); }
 function close(){ if(!big) return; var vd=big; big=null; R.classList.remove('bigv'); vd.classList.remove('bigon'); vd.querySelector('.phn').classList.remove('big'); label(vd); }
 function build(){ var vds=$$('.vd'); if(!vds.length) return false;
  vds.forEach(function(vd){ var ph=vd.querySelector('.phn'); if(!ph||ph.querySelector('.bgb')) return;
   var b=document.createElement('button'); b.type='button'; b.className='bgb'; b.setAttribute('aria-label','Make the video bigger');
   b.innerHTML='<span class="s0">'+GROW+'<span>Bigger</span></span><span class="s1">'+SHRINK+'<span>Smaller</span></span>'; ph.appendChild(b);
   b.addEventListener('click',function(e){ e.stopPropagation(); if(big===vd) close(); else open(vd); });
   var bg=document.createElement('div'); bg.className='bigbg'; vd.insertBefore(bg,ph); });
  var pg=document.getElementById('pg'); if(pg&&!pg.querySelector('.pg-tya')){ var t=document.createElement('span'); t.className='pg-tya'; t.innerHTML='Tap your <b>answer</b>'; pg.appendChild(t); }
  return true; }
 var ready=false;
 function tick(){ if(!ready) ready=build();
  if(ready){
   if(big&&!shown(big)) close();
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
       '<span class="rv5-p">Mock-up (from 6.51): Bigger and Smaller on the bottom edge of the step videos, with the Back, Pause and Next bar kept; “Tap your answer” on the questions</span></span></div></li>')
s = s[:a] + ROW + s[a:]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
