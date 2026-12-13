"""Mock-up 5.57: from 5.56 (trial). David, 13 Dec 2026: "On selection of Start the guide, a presentation needs to be displayed
automatically which encompasses the introduction. The introduction needs to be a lot more positive ... supportive ... We're
going to lead you through each section step by step ... It should then go to basically how this guide works, and it should
end with probably the tip: read this guide on another screen ... the introduction and the how this guide works should be
combined into a presentation. And then from that presentation, selecting next, takes you to who can help ... It should end
with going to the before you sign in page, which again is a presentation ... you don't go through contents. You get the
choice of going through contents right at the beginning ... we're controlling the narrative."

 - Start the guide (cover) -> the welcome presentation (scripts/present557/template.html, new), which covers the screen at
   once; the Introduction and How this guide works pages are never seen:
     Part 1 Welcome - You're in good hands (4 points), Part 2 How it works - 4 stages (the four stages), Part 3 A handy tip -
     Before you start (read this guide on another screen, or read each step then do it). Then "Let's begin".
   Same title cards, typed points with time to read, highlights, Carry on ring and transport as the Health Visiting team
   presentation. Reaching How this guide works (from Contents) starts it at Part 2; coming back from Who can help
   opens it at the tip, waiting.
 - "Let's begin" -> Who can help (the Health Visiting team presentation, unchanged) -> Done -> Before you sign in.
 - Contents is no longer in the run: the Introduction's Next now goes to Your Health Visiting team (it went to Contents).
   Contents is still on the cover (and every page's Contents button).
 - Before you sign in: reaching the page starts its presentation at once, at Part 1's title card (not the list), and the
   page is never seen. It starts from the beginning every time, except when coming back from a help page opened from inside
   it (then it carries on where it was). The close button goes back to the page before.
Writes preview/mockup-5.57.html and releases/GM_Early_Years_App_iPhone_v5.57.html.
usage: python3 scripts/make557.py releases/GM_Early_Years_App_iPhone_v5.56.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.57', '5.56'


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


# ---------- 1. version ----------
ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = ROW(OLD, '12 Dec 2026', 'Your Health Visiting team: the page is now a presentation that explains first, then asks one question '
                                   'at a time, with the presentation controls (from mock-up 5.55); Find your team is in Contents')
assert s.count(old_row) == 1
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
s = s.replace(f"var VERSION='{OLD}'", f"var VERSION='{V}'")
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: Start the guide opens a welcome presentation, then Who can help, then Before you sign in') + old_row)

# ---------- 2. the welcome presentation, kept inside the guide ----------
guide_fonts = list(dict.fromkeys(f for f in re.findall(r'@font-face\s*\{[^}]*\}', s) if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)))[:2]
assert len(guide_fonts) == 2
tpl = (ROOT / 'scripts' / 'present557' / 'template.html').read_text(encoding='utf-8')
for mark in ('/*FONTS*/', '/*EMBED*/false'):
    assert tpl.count(mark) == 1, mark
doc = tpl.replace('/*FONTS*/', '\n'.join(guide_fonts)).replace('/*EMBED*/false', 'true').replace('{{VERSION}}', V)
payload = json.dumps(doc, ensure_ascii=False).replace('</', '<\\/')

JS = '''<script type="application/json" id="wel-doc">''' + payload + '''</script>
<script>
/* mock-up 5.57: Start the guide opens the welcome presentation (Introduction and How this guide works together). Reaching
   either page starts it at once (the Introduction from Part 1, How this guide works from Part 2); the pages themselves are
   never seen. "Let's begin" goes on to the page's Next (Your Health Visiting team); the close button and Escape go back. */
(function(){
  var d=document, secs=['intro','how'].map(function(id){ return d.getElementById(id); }).filter(Boolean);
  if(!secs.length) return;
  d.documentElement.classList.add('wel-pres');
  var ov=null, fr=null, ready=false, queue=[], opens=0, owner=null;
  function ensure(sec){ if(ov) return;
    ov=d.createElement('div'); ov.id='wel-ov'; ov.setAttribute('role','dialog'); ov.setAttribute('aria-modal','true'); ov.setAttribute('aria-label','Welcome');
    fr=d.createElement('iframe'); fr.title='Welcome'; fr.name=sec.id; fr.srcdoc=JSON.parse(d.getElementById('wel-doc').textContent);
    ov.appendChild(fr); d.body.appendChild(ov); }
  function send(m){ m.wel=1; if(ready&&fr&&fr.contentWindow) fr.contentWindow.postMessage(m,'*'); else queue.push(m); }
  function shown(){ return !!ov&&ov.classList.contains('on'); }
  var lastOn=null, pages=[].slice.call(d.querySelectorAll('section.screen'));
  function open(sec){ owner=sec; ensure(sec); ov.classList.add('on'); d.documentElement.classList.add('wel-open'); opens++;
    send({act:'open',ctx:sec.id,n:opens,view:lastOn==='hv'?'end':'start'}); setTimeout(function(){ try{ fr.focus(); }catch(e){} },60); }
  function close(){ if(!shown()) return; owner=null; send({act:'hide'}); ov.classList.remove('on'); d.documentElement.classList.remove('wel-open'); }
  // leave by one of the page's own buttons, so the guide does exactly what it would do without the presentation
  function leaveBy(sel){ var sec=owner; if(!sec){ close(); return; }
    var btn=[].filter.call(sec.querySelectorAll(sel),function(x){ return getComputedStyle(x).display!=='none'; })[0];
    if(!btn){ close(); return; } btn.click(); setTimeout(function(){ if(owner===sec&&!sec.classList.contains('on')) close(); },800); }
  window.addEventListener('message',function(e){ if(!fr||e.source!==fr.contentWindow) return; var m=e.data||{}; if(!m.wel) return;
    if(m.act==='ready'){ ready=true; var q=queue; queue=[]; q.forEach(send); }
    else if(m.act==='done') leaveBy('.bnav .nav-next');
    else if(m.act==='leave') leaveBy(owner&&owner.classList.contains('trip')?'.bnav .trip-done':'.bnav .nav-back'); });
  // which page was showing before (coming back from Who can help opens it at the tip, waiting)
  new MutationObserver(function(){ var on=pages.filter(function(p){ return p.classList.contains('on'); })[0]; if(!on||on.id===d._welCur) return;
    var was=d._welCur; d._welCur=on.id;
    if(secs.indexOf(on)>=0){ lastOn=was; if(owner!==on) open(on); }
    else if(owner) close(); }).observe(secs[0].parentNode,{attributes:true,subtree:true,attributeFilter:['class']});
  var first=pages.filter(function(p){ return p.classList.contains('on'); })[0]; d._welCur=first?first.id:null;
  if(first&&secs.indexOf(first)>=0) open(first);
})();
</script>
<script>
/* mock-up 5.57: Before you sign in is the page. Reaching it starts the presentation at once, at Part 1's title card, and the
   page itself is never seen. It starts from the beginning every time, except when coming back from a help page that was
   opened from inside it: then it carries on where it was. The close button and Escape go back to the page before. */
(function(){
  var d=document, sec=d.getElementById('bys'), again=d.getElementById('bys-again'), open1=d.getElementById('bys-open');
  if(!sec||!again||!open1) return;
  d.documentElement.classList.add('bys-pres');
  var lastOn=null, help=null;
  function frame(){ return d.querySelector('#bys-ov iframe'); }
  function shown(){ var o=d.getElementById('bys-ov'); return !!o&&o.classList.contains('on'); }
  function hideIt(){ var o=d.getElementById('bys-ov'), f=frame(); if(!o) return; o.classList.remove('on'); d.documentElement.classList.remove('bys-open');
    try{ f.contentWindow.postMessage({bys:1,act:'pause'},'*'); }catch(e){} }
  function arrive(){ var back=help&&lastOn===help; help=null;
    if(back) open1.click(); else again.click(); }
  window.addEventListener('message',function(e){ var f=frame(); if(!f||e.source!==f.contentWindow) return; var m=e.data||{}; if(!m.bys) return;
    if(m.act==='close'){ var btn=[].filter.call(sec.querySelectorAll(sec.classList.contains('trip')?'.bnav .trip-done':'.bnav .nav-back'),function(x){ return getComputedStyle(x).display!=='none'; })[0]; if(btn) btn.click(); }
    else if(m.act==='go'){ help=m.id==='s3'?null:m.id; } });
  // which page was showing before this one, so that coming back from a help page carries on
  var pages=[].slice.call(d.querySelectorAll('section.screen'));
  new MutationObserver(function(){ var on=pages.filter(function(p){ return p.classList.contains('on'); })[0]; if(!on||on.id===lastOn) return;
    var was=lastOn; lastOn=on.id;
    if(on===sec){ lastOn=was; arrive(); lastOn='bys'; }
    else if(was==='bys'&&shown()) hideIt(); }).observe(sec.parentNode,{attributes:true,subtree:true,attributeFilter:['class']});
  var first=pages.filter(function(p){ return p.classList.contains('on'); })[0]; lastOn=first?first.id:null;
  if(first===sec) arrive();
})();
</script>
'''
rep('</body>', JS + '</body>')

CSS = '''
/* mock-up 5.57: the welcome presentation (Introduction and How this guide works) and Before you sign in are the pages */
#wel-ov{position:fixed;left:0;right:0;top:0;height:100vh;height:100dvh;z-index:2147483000;display:none;background:#07111B;
  padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left);box-sizing:border-box}
#wel-ov.on{display:block}
#wel-ov iframe{display:block;width:100%;height:100%;border:0;background:#07111B}
html.wel-open,html.wel-open body{overflow:hidden!important}
html.wel-pres #app :is(#intro,#how){visibility:hidden!important}
html.bys-pres #app #bys{visibility:hidden!important}
'''
rep('</style>\n</head>', CSS + '</style>\n</head>')

# ---------- 3. Contents is no longer in the run: the Introduction's Next goes to Your Health Visiting team ----------
a, b = span('intro'); blk = s[a:b]
nx = re.search(r'<a class="nav-btn nav-next" href="#contents">', blk)
assert nx and blk.count('<a class="nav-btn nav-next" href="#contents">') == 1
blk = blk.replace('<a class="nav-btn nav-next" href="#contents">', '<a class="nav-btn nav-next" href="#hv">')
s = s[:a] + blk + s[b:]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
