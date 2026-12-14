"""5.96 (mock-up): the Pause button made a real control, in every presentation. David, 14 Dec 2026, on the Welcome: "Being able
to stop and start the progress is really important. Right now, right at the bottom, it doesn't look quite professional ...
highlight the pause button for a little longer when you highlight both ... make it professional, slick."
Review (5.94, 375 x 664, both looks): Pause was a bare icon over a 12 px word between two large pills - the most important
control looked like the least. Paused looked almost the same as playing (only the icon and the word changed). When the Welcome
types "Tap (pause) to pause, (back) to go back or (next) to go on", each button lit up in turn and the next one switched the last
one off, so Pause was lit for about half a second and Next for two. The countdown on Next washed it pale (Professional) or mint
green (Dark cinema), which read as a fault.
Now, in all eleven presentations (they share the one bar):
 - the centre control is a round button the height of Back and Next, in their look (white in Professional, glass in Dark
   cinema), with a larger sign; its word stays for VoiceOver;
 - paused, it fills like the main button, shows the play sign, says "Paused" just above it and breathes gently (still with
   Reduce Motion), so it is plain that the guide has stopped and that this is the button to carry on;
 - the countdown on Next is a light tint of the button's own colour;
 - the Welcome: Pause stays lit for 3.6 s with its own label, so it is still lit when Back and then Next light up; tapping it
   ends its highlight at once. While paused, the part's name above makes room for the word Paused.
usage: python3 scripts/make596.py releases/GM_Early_Years_App_iPhone_v5.95.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
HERE = ROOT / 'scripts' / 'present594'
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.96', '5.95'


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
k = s.count('?v=' + OLD); assert k > 20, k; s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
docs = re.findall(r'<script type="application/json" id="([a-z0-9]+-doc)">', s)
for d_id in docs:
    d = get(d_id)
    if d.count(f' · {OLD} · ') == 1:
        d = d.replace(f' · {OLD} · ', f' · {V} · ')
        d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d); put(d_id, d)

CSS = """<style>/* from 5.96: the centre control (Pause, or Contents) is a round button; Paused is plain to see */
#nv .nvc{position:relative;flex:0 0 auto;width:auto;aspect-ratio:1/1;padding:0;gap:0;border-radius:50%;overflow:visible;
  background:rgba(255,255,255,.1);box-shadow:inset 0 0 0 2px rgba(255,255,255,.36);color:#fff;
  transition:background-color .25s,box-shadow .25s,color .25s,transform .12s}
#nv .nvc>span{position:absolute;width:1px;height:1px;margin:-1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
#nv .nvc svg{width:24px;height:24px}
#nv .nvc:active{transform:scale(.93)}
html[data-skin="pro"] #nv .nvc{background:#fff;color:#0E6185;box-shadow:inset 0 0 0 2px rgba(14,97,133,.35),0 4px 14px rgba(14,97,133,.12)}
#nv .np.pl{background:#fff;color:#0B1824;box-shadow:0 6px 20px rgba(0,0,0,.35)}
html[data-skin="pro"] #nv .np.pl{background:linear-gradient(180deg,#1A86AB,#0E6185);color:#fff;box-shadow:0 4px 14px rgba(14,97,133,.32)}
#nv .np.pl::after{content:'';position:absolute;inset:0;border-radius:50%;pointer-events:none;box-shadow:0 0 0 0 rgba(255,255,255,.55);animation:npBreathe 2s ease-out infinite}
html[data-skin="pro"] #nv .np.pl::after{box-shadow:0 0 0 0 rgba(14,97,133,.45)}
@keyframes npBreathe{0%{box-shadow:0 0 0 0 var(--npc,rgba(255,255,255,.5))}70%,100%{box-shadow:0 0 0 12px rgba(255,255,255,0)}}
html[data-skin="pro"] #nv .np.pl::after{--npc:rgba(14,97,133,.42)}
#nv .np.pl::before{content:'Paused';position:absolute;left:50%;bottom:calc(100% + 9px);transform:translateX(-50%);padding:6px 11px 5px;border-radius:10px;
  background:#fff;color:#0B1824;font:800 14px/1 Montserrat,sans-serif;letter-spacing:.02em;white-space:nowrap;pointer-events:none;box-shadow:0 6px 18px rgba(0,0,0,.35)}
html[data-skin="pro"] #nv .np.pl::before{background:#0E6185;color:#fff;box-shadow:0 4px 14px rgba(14,97,133,.3)}
@media (prefers-reduced-motion:reduce){#nv .np.pl::after{animation:none;box-shadow:0 0 0 4px var(--npc,rgba(255,255,255,.3))}}
#nv .nvc.demo{box-shadow:0 0 0 3px var(--hl,#FFD84D)!important}
#nv .np.pl.demo{color:#0B1824} html[data-skin="pro"] #nv .np.pl.demo{color:#fff}
#tp:has(#np.pl) #pg>.t,#tp:has(#np.pl) #pg>.pg-t{visibility:hidden}
#nv .np.demo{color:#fff} html[data-skin="pro"] #nv .np.demo{color:#0E6185}
#nv .nx .nf{background:rgba(14,97,133,.14)}
html[data-skin="pro"] #nv .nx .nf{background:rgba(255,255,255,.16)}
</style>
"""
DEMO = """function demo(k){ var b={pause:np,back:nb,next:nn}[k]; if(!b) return; // from 5.69: the one bar's buttons
  // from 5.96: Pause stays lit longest (3.6 s, with its own label), so it is still lit while Back and then Next light up in turn
  if(k!=='pause') [['back',nb],['next',nn]].forEach(function(x){ if(x[1]!==b){ x[1].classList.remove('demo'); if(TIPS[x[0]]) TIPS[x[0]].classList.remove('on'); } });
  b.classList.remove('demo'); void b.offsetWidth; b.classList.add('demo');
  var t=TIPS[k]; if(!t){ t=TIPS[k]=D.createElement('div'); t.className='tipx'; t.setAttribute('aria-hidden','true'); D.body.appendChild(t); }
  var r=b.getBoundingClientRect(); t.textContent=CHIPL[k]; t.style.left=(r.left+r.width/2)+'px'; t.style.top=(r.top-8)+'px';
  t.classList.remove('on'); void t.offsetWidth; t.classList.add('on');
  clearTimeout(t.tm); t.tm=setTimeout(function(){ t.classList.remove('on'); b.classList.remove('demo'); }, k==='pause'?3600:1900); }
var TIPS={};
setTimeout(function(){ if(typeof np!=='undefined'&&np) np.addEventListener('click',function(){ var t=TIPS.pause; if(t){ clearTimeout(t.tm); t.classList.remove('on'); } np.classList.remove('demo'); }); },0);   // tapping Pause ends its own highlight
"""
done = []
for d_id in docs:
    d = get(d_id)
    if 'nvc np' not in d: continue
    k = d.rindex('</body>'); d = d[:k] + CSS + d[k:]
    m = re.search(r'function demo\(k\)\{.*?(?=function ppStop\(\))', d, re.S)
    if m and 'tip.textContent=CHIPL[k]' in m.group(0) and d.count('#tip') == 4:
        d = d[:m.start()] + DEMO + d[m.end():]
        d = d.replace('#tip', '.tipx')
        done.append(d_id + '+demo')
    else:
        done.append(d_id)
    put(d_id, d)
print('bar:', ' '.join(done))
assert len(done) == 11, len(done)

m = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.95</span>', s); assert m
s = s[:m.start()] + (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">14 Dec 2026</span>'
    '<span class="rv5-p">Mock-up: Pause is a round button in every presentation; paused, it fills, says Paused and shows the play sign; '
    'the Welcome keeps Pause lit longer; a lighter countdown on Next</span></span></div></li>') + s[m.start():]
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
