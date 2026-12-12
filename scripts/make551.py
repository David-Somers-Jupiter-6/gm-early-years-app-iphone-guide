"""Mock-up 5.51: Your Health Visiting team opens straight into the presentation (the dark cinema design). From 5.49.

David, 12 Dec 2026: "2 mock-ups ... one with the clear frosted glass of the design for the whole site, and one with
the dark cinema selection, both of which they actually start once you go to the page ... I think we're going to get to
the point where it goes directly to the cinema presentation rather than there's a preset page and then you start it."
"The first screen ... needs to be how you use it, and then you select it." "I like the idea of having it preset to the
team that you've got ... but you need to be able to clear it."

 - Arriving at either Health Visiting team page (hv, s5-hv) opens the presentation full screen straight away.
 - The first time: the title reveal, then how it works (1 Your area, 2 Your team, then their number and address) and
   Start. Then the two questions and the team's card.
 - Once chosen, the page opens straight on the team's card. The card has Clear (forgets the team, back to how it
   works) beside the area's name; the ↺ button in the bottom bar has gone.
 - Done carries on with the guide (the page's Next, or Done after a side trip). ✕, Escape, and Back on the first
   screen go back to the page before (or back to where you were after a side trip).
 - On s5-hv (Support and contacts) the card leaves out the note and says "Call them for help".
Template: scripts/present551/template.html (from present548). Writes preview/mockup-5.51.html (a whole copy of the
guide) and releases/GM_Early_Years_App_iPhone_v5.51.html.
usage: python3 scripts/make551.py releases/GM_Early_Years_App_iPhone_v5.49.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.51', '5.49'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


# ---------- 1. version ----------
ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = ROW(OLD, '12 Dec 2026', 'Your Health Visiting team: two quick questions find your team, and the page then shows their number (from mock-up 5.48)')
assert s.count(old_row) == 1
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '12 Dec 2026', 'Mock-up: Your Health Visiting team opens straight into the presentation (dark cinema design)') + old_row)

# ---------- 2. the presentation (new template) ----------
TEAMS = json.loads((ROOT / 'scripts' / 'present548' / 'teams.json').read_text(encoding='utf-8'))
guide_fonts = list(dict.fromkeys(f for f in re.findall(r'@font-face\s*\{[^}]*\}', s) if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)))[:2]
assert len(guide_fonts) == 2
tpl = (ROOT / 'scripts' / 'present551' / 'template.html').read_text(encoding='utf-8')
for mark in ('/*FONTS*/', '/*TEAMS*/{}', '/*EMBED*/false'):
    assert tpl.count(mark) == 1, mark
tj = json.dumps(TEAMS, ensure_ascii=False).replace('</', '<\\/')
doc = tpl.replace('/*FONTS*/', '\n'.join(guide_fonts)).replace('/*TEAMS*/{}', tj).replace('/*EMBED*/false', 'true').replace('{{VERSION}}', V)
payload = json.dumps(doc, ensure_ascii=False).replace('</', '<\\/')
a = s.index('<script type="application/json" id="hvt-doc">')
b = s.index('</script>', a) + len('</script>')
s = s[:a] + '<script type="application/json" id="hvt-doc">' + payload + '</script>' + s[b:]

# ---------- 3. the guide opens it when either page is reached ----------
a = s.index('/* 5.49 Your Health Visiting team: Find your team / Change open the presentation full screen')
a = s.rindex('<script>', 0, a)
b = s.index('window.__hvtPaint=paint;\n})();\n</script>\n', a) + len('window.__hvtPaint=paint;\n})();\n</script>\n')
JS = '''<script>
/* mock-up 5.51: reaching either Health Visiting team page opens the presentation full screen. Done carries on with the
   guide (the page's Next, or Done after a side trip); the close button, Escape and Back on the first screen go back. The
   page underneath (5.49's card) stays as it was, for Search and in case the presentation cannot open. */
(function(){
  var d=document, secs=['hv','s5-hv'].map(function(id){ return d.getElementById(id); }).filter(function(x){ return x&&x.querySelector('.hvt-card'); });
  if(!secs.length) return;
  var DATA=''' + tj + ''', KEY='gmey-hv-team', RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  var HINT={'hv':['Tap Find your team','Tap Next when you are ready'],'s5-hv':['Tap Find your team','Tap the number to call']};
  function saved(){ try{ var x=JSON.parse(localStorage.getItem(KEY)||'null'); if(x&&DATA[x.a]&&DATA[x.a].teams[x.t]) return x; }catch(e){} return null; }
  function fitSec(sec){ if(!sec.classList.contains('on')) return; var sc=sec.querySelector('.scroll'); if(!sc) return;
    for(var k=1;k<=4;k++) sec.classList.remove('hvt-c'+k);
    for(var j=1;j<=4;j++){ if(sc.scrollHeight-sc.clientHeight<=1) break; sec.classList.add('hvt-c'+j); } }
  function paint(){ var sv=saved();
    secs.forEach(function(sec){
      var A=sec.querySelector('.hvt-a'), B=sec.querySelector('.hvt-b'); A.hidden=!!sv; B.hidden=!sv;
      if(sv){ var X=DATA[sv.a].teams[sv.t], c=B.querySelector('.hvt-call'), m=B.querySelector('.hvt-maps');
        B.querySelector('.hvt-n').textContent=X.h;
        c.setAttribute('href',X.tel[0][0]); c.setAttribute('aria-label','Call '+X.h+' on '+X.tel[0][1]);
        c.querySelector('b').textContent=X.tel[0][1]; c.querySelector('small').textContent=X.hours[0]||'';
        B.querySelector('.hvt-ad span').textContent=X.addr;
        m.setAttribute('href',X.amap); m.setAttribute('aria-label','Open '+X.addr+' in Maps'); }
      var h=sec.querySelector('.bnav .eyt-hint span'); if(h) h.textContent=HINT[sec.id][sv?1:0];
      fitSec(sec); }); }
  var ov=null, fr=null, ready=false, queue=[], opens=0, owner=null, hideT=0;
  function ctxOf(sec){ return sec&&sec.id==='s5-hv'?'support':'start'; }
  function ensure(sec){ if(ov) return;
    ov=d.createElement('div'); ov.id='hvt-ov'; ov.setAttribute('role','dialog'); ov.setAttribute('aria-modal','true'); ov.setAttribute('aria-label','Your Health Visiting team');
    fr=d.createElement('iframe'); fr.title='Your Health Visiting team'; fr.name=ctxOf(sec); fr.srcdoc=JSON.parse(d.getElementById('hvt-doc').textContent);
    ov.appendChild(fr); d.body.appendChild(ov); }
  function send(m){ m.hvt=1; if(ready&&fr&&fr.contentWindow) fr.contentWindow.postMessage(m,'*'); else queue.push(m); }
  function shown(){ return !!ov&&ov.classList.contains('on')&&!ov.classList.contains('out'); }
  function open(sec,view){ clearTimeout(hideT); var again=shown()&&owner===sec; owner=sec; ensure(sec);
    if(!again){ ov.classList.remove('out','on'); void ov.offsetWidth; ov.classList.add('on'); }
    d.documentElement.classList.add('hvt-open'); opens++;
    send({act:'open',view:view||'auto',ctx:ctxOf(sec),n:opens}); setTimeout(function(){ try{ fr.focus(); }catch(e){} },60); }
  function close(){ if(!shown()) return; owner=null; ov.classList.add('out'); d.documentElement.classList.remove('hvt-open'); paint();
    clearTimeout(hideT); hideT=setTimeout(function(){ ov.classList.remove('on','out'); },RM?0:320); }
  // leave by one of the page's own buttons, so the guide does exactly what it would do without the presentation
  function leaveBy(sel){ var sec=owner; if(!sec){ close(); return; }
    var btn=[].filter.call(sec.querySelectorAll(sel),function(x){ return getComputedStyle(x).display!=='none'; })[0];
    close(); if(btn) btn.click(); }
  window.addEventListener('message',function(e){ if(!fr||e.source!==fr.contentWindow) return; var m=e.data||{}; if(!m.hvt) return;
    if(m.act==='ready'){ ready=true; var q=queue; queue=[]; q.forEach(send); }
    else if(m.act==='done') leaveBy('.bnav .nav-next');
    else if(m.act==='leave') leaveBy(owner&&owner.classList.contains('trip')?'.bnav .trip-done':'.bnav .nav-back');
    else if(m.act==='close') close();
    else if(m.act==='go'){ close(); if(location.hash!=='#'+m.id) location.hash='#'+m.id; }
    else if(m.act==='state') paint(); });
  secs.forEach(function(sec){
    sec.addEventListener('click',function(e){ var b=e.target.closest('[data-hvt]'); if(!b) return; e.preventDefault(); e.stopPropagation();
      open(sec,b.getAttribute('data-hvt')==='change'?'change':'start'); });
    // reaching the page opens the presentation; leaving the page closes it
    new MutationObserver(function(){ var on=sec.classList.contains('on'); if(on!==sec._hvtOn){ sec._hvtOn=on;
      if(on){ fitSec(sec); open(sec); } else if(owner===sec) close(); } }).observe(sec,{attributes:true,attributeFilter:['class']});
    if(sec.classList.contains('on')){ sec._hvtOn=true; open(sec); } });
  window.addEventListener('resize',function(){ secs.forEach(fitSec); });
  try{ if(d.fonts&&d.fonts.ready) d.fonts.ready.then(paint); }catch(e){}
  paint();
  window.__hvtPaint=paint;
})();
</script>
'''
s = s[:a] + JS + s[b:]
assert s.count('id="hvt-doc"') == 1 and '5.49 Your Health Visiting team: Find your team' not in s

CSS = '''
/* mock-up 5.51: the presentation fades in when the page is reached, and out when you leave */
#hvt-ov.on{animation:hvtOvIn .38s cubic-bezier(.2,.8,.2,1) both}
#hvt-ov.out{animation:hvtOvOut .3s ease both;pointer-events:none}
@keyframes hvtOvIn{from{opacity:0}}
@keyframes hvtOvOut{to{opacity:0}}
@media (prefers-reduced-motion:reduce){#hvt-ov.on,#hvt-ov.out{animation:none}}
'''
rep('</style>\n</head>', CSS + '</style>\n</head>')

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
