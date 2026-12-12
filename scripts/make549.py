"""5.49 (trial), from 5.47 and mock-up 5.48. David, 12 Dec 2026: "let's get the health visiting team pages sorted
first ... Implementing the trial ... take the time you need to do a good job. Make it look professional and polished."
(after: "Both pages keep their title box and bottom buttons. In place of the drop-downs, a dark card ... opens the
presentation full screen. Once someone has picked their team, that card shows the team's name and a tap-to-call number
right on the page.")

 - Both "Your Health Visiting team" pages (hv in Before you start, s5-hv in Support and contacts) keep their title box
   and bottom buttons. The drop-downs, the 23 contact cards and the small maps are replaced by one dark card, like
   Before you sign in's:
     before a team is chosen: 1 Your area, 2 Your team, then their number and address; "Find your team" opens the
     presentation (mock-up 5.48) full screen inside the guide;
     after: "Your team", the team's name, a tap-to-call number with its hours, what to say, the address and
     Open in Maps, and Change (opens the presentation at the team list).
   The team is remembered on the phone, so both pages show it.
 - hv keeps its note "You do not need to call them now ..."; on s5-hv the presentation leaves that note out.
 - Every team name is still on both pages for Search (a hidden line).
 - On small screens the card drops its least important lines, in order, until nothing scrolls.
usage: python3 scripts/make549.py releases/GM_Early_Years_App_iPhone_v5.47.html"""
import json, re, sys, html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.49', '5.47'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


def span(pid):
    m = re.search(r'<section class="screen[^"]*" id="%s"' % re.escape(pid), s)
    assert m, pid
    i = m.start(); depth = 0
    for t in re.finditer(r'<(/?)section\b', s[i:]):
        depth += -1 if t.group(1) else 1
        if depth == 0:
            return i, i + t.end()


def page(pid):
    a, b = span(pid); return s[a:b]


def put(pid, new):
    global s
    a, b = span(pid); s = s[:a] + new + s[b:]


# ---------- 1. version ----------
ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = ROW(OLD, '12 Dec 2026', 'How to sign in: the six steps become a presentation, each step with its video and a question (from mock-up 5.46)')
assert s.count(old_row) == 1
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '12 Dec 2026', 'Your Health Visiting team: two quick questions find your team, and the page then shows their number (from mock-up 5.48)') + old_row)

# ---------- 2. the two pages ----------
TEAMS = json.loads((ROOT / 'scripts' / 'present548' / 'teams.json').read_text(encoding='utf-8'))
assert [len(TEAMS[a]['teams']) for a in ('Bury', 'Rochdale', 'Stockport')] == [6, 5, 12]
E = html.escape
SV = lambda p, w=20, c='': f'<svg aria-hidden="true" focusable="false" width="{w}" height="{w}" viewBox="0 0 24 24"{c}>{p}</svg>'
PLAY = SV('<path d="M8 5.2v13.6L19 12z" fill="currentColor"/>', 26)
TICK = SV('<path d="M6 12.5l4 4 8-9" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>', 16)
PHONE = SV('<path fill="currentColor" d="M6.6 2.8l2 3.1c.3.5.2 1.1-.2 1.5l-1.3 1.1a10 10 0 004.4 4.4l1.1-1.3c.4-.4 1-.5 1.5-.2l3.1 2c.5.3.7 1 .4 1.5l-1 1.7c-.4.7-1.2 1-2 .9C8.5 16.7 3.3 11.5 2.5 4.4c-.1-.8.2-1.6.9-2l1.7-1c.5-.3 1.2-.1 1.5.4z"/>', 22)
SAY = SV('<path d="M4 5h16v11H9l-5 4z" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"/>', 19)
PIN = SV('<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z" fill="none" stroke="currentColor" stroke-width="2.2"/><circle cx="12" cy="9.5" r="2.5" fill="none" stroke="currentColor" stroke-width="2.2"/>', 19)
EXT = SV('<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>', 16)
NOTE = 'You do not need to call them now. Keep their number handy in case the checks find a problem.'
assert NOTE in page('hv') and NOTE not in page('s5-hv')
ALL = ' '.join(f'{a}: ' + ', '.join(t['name'] for t in TEAMS[a]['teams']) + '.' for a in TEAMS)


def body(pid):
    lead = ('Two quick questions find your team and how to contact them.' if pid == 'hv'
            else 'They can help with your App account details and your Activation Link.')
    note = f'<p class="hvt-note" data-fit="4">{E(NOTE)}</p>' if pid == 'hv' else ''
    return f'''<div class="scroll v5 hvt-scroll"><div class="v5m hvt-m">
<p class="lead hvt-lead" data-fit="1">{E(lead)}</p>
<div class="hvt-card">
<div class="hvt-a">
<ol class="hvt-list" aria-label="Find your team in 2 quick questions">
<li><i>1</i><span>Your area<small>Bury, Rochdale or Stockport</small></span></li>
<li><i>2</i><span>Your team</span></li>
<li><i class="ok">{TICK}</i><span>Their number and address</span></li>
</ol>
<button type="button" class="hvt-main" data-hvt="find" aria-haspopup="dialog"><span class="hvt-pl" aria-hidden="true">{PLAY}</span><span class="hvt-tx"><b>Find your team</b><small>2 quick questions</small></span></button>
</div>
<div class="hvt-b" hidden>
<div class="hvt-k"><span>Your team</span><button type="button" class="hvt-chg" data-hvt="change" aria-haspopup="dialog">Change</button></div>
<h2 class="hvt-n"></h2>
<a class="hvt-call" href="#"><span class="ci" aria-hidden="true">{PHONE}</span><span class="cx"><b></b><small></small></span></a>
<p class="hvt-say" data-fit="3">{SAY}<span>Say you need help signing in to the GM Early Years App.</span></p>
<p class="hvt-ad" data-fit="2">{PIN}<span></span></p>
<a class="hvt-maps" href="#" target="_blank" rel="noopener">Open in Maps{EXT}</a>
</div>
</div>
{note}
<p class="vh">The Health Visiting teams. {E(ALL)}</p>
</div></div>
'''


for pid in ('hv', 's5-hv'):
    blk = page(pid)
    a = blk.index('<div class="scroll hv5">'); b = blk.index('<nav class="bnav')
    old = blk[a:b]
    assert old.count('<div') == old.count('</div>'), (pid, old.count('<div'), old.count('</div>'))
    assert old.count('class="hv-card ') == 23
    blk = blk[:a] + body(pid) + blk[b:]
    assert blk.count('<span>Choose your area, then your team</span>') == 1
    blk = blk.replace('<span>Choose your area, then your team</span>', '<span>Tap Find your team</span>')
    put(pid, blk)
assert s.count('class="hv-card ') == 0 and s.count('data-map=') == 0

# ---------- 3. styles ----------
CSS = '''
/* ===== 5.49 Your Health Visiting team: one dark card that opens the presentation, then shows your team ===== */
#app :is(#hv,#s5-hv) .hvt-m{gap:12px;padding:14px 12px 0}
#app :is(#hv,#s5-hv) .hvt-m>*{flex:none}
#app :is(#hv,#s5-hv) .hvt-lead{margin:0 4px}
#app :is(#hv,#s5-hv) .hvt-card{position:relative;border-radius:22px;padding:14px 14px 14px;color:#fff;overflow:hidden;
  background:radial-gradient(120% 90% at 100% 0%,rgba(214,46,108,.46),rgba(214,46,108,0) 55%),radial-gradient(110% 90% at 0% 100%,rgba(43,154,166,.36),rgba(43,154,166,0) 55%),linear-gradient(160deg,#122A3D,#0A1724);
  box-shadow:0 12px 30px rgba(8,20,30,.28),inset 0 0 0 1px rgba(255,255,255,.08)}
#app :is(#hv,#s5-hv) .hvt-card [hidden]{display:none!important}
#app :is(#hv,#s5-hv) .hvt-list{list-style:none;margin:0;padding:0 0 10px;display:flex;flex-direction:column;gap:7px;border-bottom:1px solid rgba(255,255,255,.12)}
#app :is(#hv,#s5-hv) .hvt-list li{display:flex;align-items:center;gap:12px;min-height:34px;font:700 17px/1.2 var(--font-head,Montserrat),sans-serif;color:#fff!important}
#app :is(#hv,#s5-hv) .hvt-list li span{display:flex;flex-direction:column;gap:2px}
#app :is(#hv,#s5-hv) .hvt-list small{font:600 15px/1.2 var(--font-body,inherit);color:#B7C6D3!important}
#app :is(#hv,#s5-hv) .hvt-list i{flex:none;width:30px;height:30px;border-radius:50%;display:grid;place-items:center;font:800 15px/1 var(--font-head,Montserrat),sans-serif;font-style:normal;color:#fff;
  background:rgba(238,90,146,.22);box-shadow:inset 0 0 0 1.5px #EE5A92}
#app :is(#hv,#s5-hv) .hvt-list i.ok{background:#36C891;box-shadow:none;color:#08160F}
#app :is(#hv,#s5-hv) .hvt-main{all:unset;box-sizing:border-box;display:flex;align-items:center;gap:14px;width:100%;min-height:64px;padding:12px 2px 0;cursor:pointer;-webkit-tap-highlight-color:transparent}
#app :is(#hv,#s5-hv) .hvt-main::after{content:'';position:absolute;inset:0;border-radius:22px}
#app :is(#hv,#s5-hv) .hvt-main:focus-visible::after{outline:3px solid #FFD84D;outline-offset:-3px}
#app :is(#hv,#s5-hv) .hvt-pl{flex:none;width:54px;height:54px;border-radius:50%;background:#fff;color:#0B1824;display:grid;place-items:center;box-shadow:0 6px 18px rgba(0,0,0,.35)}
#app :is(#hv,#s5-hv) .hvt-pl svg{margin-left:3px}
#app :is(#hv,#s5-hv) .hvt-main:active .hvt-pl{transform:scale(.95)}
#app :is(#hv,#s5-hv) .hvt-tx{display:flex;flex-direction:column;gap:3px;min-width:0}
#app :is(#hv,#s5-hv) .hvt-tx b{font:800 19px/1.15 var(--font-head,Montserrat),sans-serif!important;color:#fff!important}
#app :is(#hv,#s5-hv) .hvt-tx small{font-size:16px!important;line-height:1.25!important;color:#B7C6D3!important}
#app :is(#hv,#s5-hv) .hvt-k{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:-4px 0 4px}
#app :is(#hv,#s5-hv) .hvt-k span{font:700 12.5px/1 var(--font-head,Montserrat),sans-serif;letter-spacing:.17em;text-transform:uppercase;color:#FFD84D!important}
#app :is(#hv,#s5-hv) .hvt-chg{min-height:44px;padding:0 16px;border-radius:22px;border:0;font:700 16px/1 var(--font-body,inherit);color:#fff;cursor:pointer;
  background:rgba(255,255,255,.12);box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.3);margin-right:-4px}
#app :is(#hv,#s5-hv) .hvt-n{margin:0 0 12px;font:800 19px/1.2 var(--font-head,Montserrat),sans-serif!important;color:#fff!important;text-wrap:balance}
#app :is(#hv,#s5-hv) .hvt-call{display:flex;align-items:center;gap:12px;min-height:60px;padding:8px 16px 8px 8px;border-radius:31px;background:#fff;color:#0B1824!important;text-decoration:none!important;box-shadow:0 8px 22px rgba(0,0,0,.32)}
#app :is(#hv,#s5-hv) .hvt-call .ci{flex:none;width:44px;height:44px;border-radius:50%;background:#36C891;display:grid;place-items:center;color:#06160E}
#app :is(#hv,#s5-hv) .hvt-call .cx{display:flex;flex-direction:column;gap:3px;min-width:0}
#app :is(#hv,#s5-hv) .hvt-call b{font:800 20px/1.1 var(--font-head,Montserrat),sans-serif!important;color:#0B1824!important;letter-spacing:.01em}
#app :is(#hv,#s5-hv) .hvt-call small{font-size:16px!important;line-height:1.2!important;font-weight:600;color:#3D5163!important}
#app :is(#hv,#s5-hv) .hvt-call:active{transform:scale(.98)}
#app :is(#hv,#s5-hv) :is(.hvt-say,.hvt-ad){display:flex;gap:8px;align-items:flex-start;margin:11px 0 0;font-size:17px!important;line-height:1.3!important;color:#E6EDF2!important}
#app :is(#hv,#s5-hv) :is(.hvt-say,.hvt-ad) svg{flex:none;margin-top:1px}
#app :is(#hv,#s5-hv) .hvt-say svg{color:#FFD84D}
#app :is(#hv,#s5-hv) .hvt-ad svg{color:#5CC3CF}
#app :is(#hv,#s5-hv) .hvt-maps{display:inline-flex;align-items:center;gap:7px;min-height:44px;margin:8px 0 0 27px;padding:0 15px;border-radius:22px;font-weight:700;font-size:16px;color:#fff!important;text-decoration:none!important;
  background:rgba(255,255,255,.1);box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.26)}
#app :is(#hv,#s5-hv) .hvt-note{margin:0 4px;font-size:17px;line-height:1.35}
#app :is(#hv,#s5-hv).hvt-c1 [data-fit="1"],#app :is(#hv,#s5-hv).hvt-c2 [data-fit="2"],#app :is(#hv,#s5-hv).hvt-c3 [data-fit="3"],#app :is(#hv,#s5-hv).hvt-c4 [data-fit="4"]{display:none!important}
#app :is(#hv,#s5-hv).hvt-c2 .hvt-maps{margin-left:0}
@media (max-height:600px){#app :is(#hv,#s5-hv) .hvt-m{gap:10px;padding-top:10px}#app :is(#hv,#s5-hv) .hvt-list{gap:4px}#app :is(#hv,#s5-hv) .hvt-list li{min-height:30px}
  #app :is(#hv,#s5-hv) .hvt-main{min-height:58px;padding-top:9px}#app :is(#hv,#s5-hv) .hvt-pl{width:48px;height:48px}}
#hvt-ov{position:fixed;left:0;right:0;top:0;height:100vh;height:100dvh;z-index:2147483000;display:none;background:#07111B;
  padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left);box-sizing:border-box}
#hvt-ov.on{display:block}
#hvt-ov iframe{display:block;width:100%;height:100%;border:0;background:#07111B}
html.hvt-open,html.hvt-open body{overflow:hidden!important}
'''
rep('</style>\n</head>', CSS + '</style>\n</head>')

# ---------- 4. the presentation, kept inside the guide ----------
guide_fonts = list(dict.fromkeys(f for f in re.findall(r'@font-face\s*\{[^}]*\}', s) if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)))[:2]
assert len(guide_fonts) == 2
tpl = (ROOT / 'scripts' / 'present548' / 'template.html').read_text(encoding='utf-8')
for mark in ('/*FONTS*/', '/*TEAMS*/{}', '/*EMBED*/false'):
    assert tpl.count(mark) == 1, mark
tj = json.dumps(TEAMS, ensure_ascii=False).replace('</', '<\\/')
doc = tpl.replace('/*FONTS*/', '\n'.join(guide_fonts)).replace('/*TEAMS*/{}', tj).replace('/*EMBED*/false', 'true').replace('{{VERSION}}', V)
payload = json.dumps(doc, ensure_ascii=False).replace('</', '<\\/')
JS = '''<script type="application/json" id="hvt-doc">''' + payload + '''</script>
<script>
/* 5.49 Your Health Visiting team: Find your team / Change open the presentation full screen; the chosen team is
   remembered on the phone, and both pages show it with a tap-to-call number */
(function(){
  var d=document, secs=['hv','s5-hv'].map(function(id){ return d.getElementById(id); }).filter(function(x){ return x&&x.querySelector('.hvt-card'); });
  if(!secs.length) return;
  var DATA=''' + tj + ''', KEY='gmey-hv-team';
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
  var ov=null, fr=null, ready=false, queue=[], back=null;
  function ensure(){ if(ov) return;
    ov=d.createElement('div'); ov.id='hvt-ov'; ov.setAttribute('role','dialog'); ov.setAttribute('aria-modal','true'); ov.setAttribute('aria-label','Find your Health Visiting team');
    fr=d.createElement('iframe'); fr.title='Find your Health Visiting team'; fr.srcdoc=JSON.parse(d.getElementById('hvt-doc').textContent);
    ov.appendChild(fr); d.body.appendChild(ov); }
  function send(m){ m.hvt=1; if(ready&&fr&&fr.contentWindow) fr.contentWindow.postMessage(m,'*'); else queue.push(m); }
  function open(view,sec){ back=d.activeElement; ensure(); ov.classList.add('on'); d.documentElement.classList.add('hvt-open');
    send({act:'open',view:view,ctx:sec&&sec.id==='s5-hv'?'support':'start'}); setTimeout(function(){ try{ fr.focus(); }catch(e){} },60); }
  function close(){ if(!ov) return; ov.classList.remove('on'); d.documentElement.classList.remove('hvt-open'); paint();
    try{ (back&&back.focus&&back.offsetParent?back:(d.querySelector('section.screen.on .hvt-call:not([hidden])')||d.querySelector('section.screen.on .hvt-main'))).focus({preventScroll:true}); }catch(e){} }
  window.addEventListener('message',function(e){ if(!fr||e.source!==fr.contentWindow) return; var m=e.data||{}; if(!m.hvt) return;
    if(m.act==='ready'){ ready=true; var q=queue; queue=[]; q.forEach(send); }
    else if(m.act==='close') close();
    else if(m.act==='go'){ close(); if(location.hash!=='#'+m.id) location.hash='#'+m.id; }
    else if(m.act==='state') paint(); });
  secs.forEach(function(sec){
    sec.addEventListener('click',function(e){ var b=e.target.closest('[data-hvt]'); if(!b) return; e.preventDefault(); e.stopPropagation();
      open(b.getAttribute('data-hvt')==='change'?'change':'start',sec); });
    // tidy the card when the page comes into view (only then: tidying changes the page's classes too)
    new MutationObserver(function(){ var on=sec.classList.contains('on'); if(on!==sec._hvtOn){ sec._hvtOn=on; if(on) fitSec(sec); } }).observe(sec,{attributes:true,attributeFilter:['class']}); });
  window.addEventListener('resize',function(){ secs.forEach(fitSec); });
  try{ if(d.fonts&&d.fonts.ready) d.fonts.ready.then(paint); }catch(e){}
  paint();
  window.__hvtPaint=paint;
})();
</script>
'''
rep('</body>', JS + '</body>')

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', 'preview/index.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
