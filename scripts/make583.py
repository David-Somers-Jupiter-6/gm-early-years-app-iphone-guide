"""Mock-up 5.83: from mock-up 5.82. Smooth moves: no flashes between pages and presentations.

David, 13 Dec 2026: "when you go between a page and another page, especially where there's a video, you can sometimes see a
flash of a screen so it's not smooth. Check each one of the transitions and make sure that they are."

Recorded frame by frame (Chromium slowed to a sixth of its speed, like an older iPhone opening a large presentation), each
presentation opened like this: a white frame (its frame created empty), then the old five media controls (its first drawing,
before its script set the one bar), then its heading, which faded away before the title card began. Opening How to sign in
(Begin) showed about a quarter of a second of white, then an empty screen. Between two presentations (the welcome to Before you
sign in) the guide's light background showed through. And How to sign in stayed open on top of other pages when its page was
left any other way than its own buttons (Safari's Back swipe, a link), until it was closed.

 - Each presentation stays invisible until it has drawn itself, then fades in (0.2 s). The white frame, the old controls and the
   left-over screen can no longer be seen.
 - A curtain in the look's own presentation colour (dark in Dark cinema, light in Professional) covers every move into, out of
   and between presentations, so nothing underneath shows: into a presentation it fades in (0.16 s) while the presentation gets
   ready; between two presentations it stays put; back to a guide page it fades away (0.16 s). If a presentation ever fails to
   draw, the curtain lifts after 2.5 seconds.
 - How to sign in closes whenever you leave its page, however you leave (Safari's Back swipe included).
 - Reduce Motion: no fades, the same covering.
Guide only (one style block and one script). Writes preview/mockup-5.83.html and releases/GM_Early_Years_App_iPhone_v5.83.html.
usage: python3 scripts/make583.py releases/GM_Early_Years_App_iPhone_v5.82.html"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.83', '5.82'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.82</span>.*?</li>', s).group(0)
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: smooth moves between pages and presentations, with no flashes') + old_row)

IDS = ['wel', 'tsh', 'sup', 'nhs', 'chk', 'gmd', 'hvt', 'bys', 'hsi']
OV = ','.join(f'#{i}-ov' for i in IDS)
OVS = ','.join(f'#{i}-ov.gm-shown' for i in IDS)
CSS = (f"<style>/* from 5.83: a presentation shows only once it has drawn itself, and a curtain in the look's own colour covers every move */\n"
       f"{OV}{{opacity:0;transition:opacity .2s ease}}\n{OVS}{{opacity:1}}\n"
       "#gm-curtain{position:fixed;inset:0;z-index:2147482999;background:#07111B;opacity:0;pointer-events:none;transition:opacity .16s ease}\n"
       "html[data-skin=\"pro\"] #gm-curtain{background:#EEF5FA}\n#gm-curtain.on{opacity:1}\n"
       f"@media (prefers-reduced-motion:reduce){{{OV},#gm-curtain{{transition:none!important}}}}\n</style>\n")
rep('</head>', CSS + '</head>')

JS = """<script>/* from 5.83: smooth moves. Each presentation stays invisible until it has drawn itself, then fades in; a curtain in the
   look's own presentation colour covers every move into, out of and between presentations; How to sign in closes whenever its
   page is left, however it is left. */
(function(){
 var d=document, IDS=__IDS__, PRESPAGE={intro:1,how:1,s4:1,'s4-nhs':1,'step-a':1,s5:1,'s5-gmdp':1,'s5-hv':1,bys:1};
 var cu=d.createElement('div'); cu.id='gm-curtain'; cu.setAttribute('aria-hidden','true'); d.body.appendChild(cu);
 var booted={}, safety=null;
 function page(){ return decodeURIComponent((location.hash||'#cover').slice(1)); }
 function ovs(){ return IDS.map(function(i){ return d.getElementById(i+'-ov'); }).filter(Boolean); }
 function anyOn(){ return ovs().some(function(o){ return o.classList.contains('on'); }); }
 function curtain(on,instant){ if(instant){ cu.style.transition='none'; cu.classList.toggle('on',on); void cu.offsetWidth; cu.style.transition=''; }
  else cu.classList.toggle('on',on);
  clearTimeout(safety); if(on) safety=setTimeout(function(){ ovs().forEach(function(o){ if(o.classList.contains('on')) o.classList.add('gm-shown'); }); curtain(false); },2500); }
 function reveal(o){ requestAnimationFrame(function(){ requestAnimationFrame(function(){ if(!o.classList.contains('on')) return;
  o.classList.add('gm-shown'); setTimeout(function(){ if(o.classList.contains('gm-shown')) curtain(false,true); },240); }); }); }
 function watch(o){ if(o._gm) return; o._gm=1;
  function check(){ var on=o.classList.contains('on');
   if(on&&!o._on){ o._on=true; o.classList.remove('gm-shown'); curtain(true); if(booted[o.id]) setTimeout(function(){ reveal(o); },90); }
   else if(!on&&o._on){ o._on=false; o.classList.remove('gm-shown');
    if(anyOn()||PRESPAGE[page()]) curtain(true,true);                     // on to another presentation: the curtain holds
    else { curtain(true,true); requestAnimationFrame(function(){ curtain(false); }); } } }   // back to a guide page: it fades away
  new MutationObserver(check).observe(o,{attributes:true,attributeFilter:['class']}); check(); }
 ovs().forEach(watch);
 new MutationObserver(function(){ ovs().forEach(watch); }).observe(d.body,{childList:true});
 window.addEventListener('message',function(e){ var m=e.data||{}; if(m.act!=='ready') return;
  ovs().forEach(function(o){ var f=o.querySelector('iframe'); if(f&&f.contentWindow===e.source){ booted[o.id]=1; if(o.classList.contains('on')) reveal(o); } }); });
 window.addEventListener('hashchange',function(){ var p=page();
  if(PRESPAGE[p]&&!anyOn()) curtain(true);                                // into a presentation: cover while it gets ready
  var h=d.getElementById('hsi-ov'); if(h&&h.classList.contains('on')&&p!=='s3'){     // How to sign in closes when its page is left
   h.classList.remove('on'); d.documentElement.classList.remove('hsi-open');
   var f=h.querySelector('iframe'); try{ f.contentWindow.postMessage({hsi:1,act:'pause'},'*'); }catch(x){} } });
})();
</script>
""".replace('__IDS__', repr(IDS).replace("'", '"'))
rep('</body>', JS + '</body>')

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
