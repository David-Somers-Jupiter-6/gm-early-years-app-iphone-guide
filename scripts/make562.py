"""Mock-up 5.62: from mock-up 5.61. David, 13 Dec 2026: "Perhaps the beginning needs to be a little more positive ... 'You don't
need to work out what's wrong' ... assumes that you've got something wrong ... Maybe it just needs to say the first bit, go at
your own pace ... And then put the handy tip ... The troubleshooting page now needs a makeover like the other presentations
... the same kind of presentation format to allow you to decide ... something short ... a bit more positive. And also support
contacts. We need to do that as a presentation now."

One presentation design for all three (scripts/present562/choose.html), each with its own words (words-*.json):
 - Welcome: Part 1 is three positive points: "This guide will help you sign in to the GM Early Years App on your iPhone."
   "We'll guide you step by step, with help whenever you need it." "Go at your own pace. Tap [pause] to pause, [back] to go
   back or [next] to go on." ("You don't need to work out what's wrong" and "If anything needs sorting out" are gone.)
   Part 2 A handy tip and Part 3 How can we help? as in 5.61.
 - Troubleshooting (the page s4) is now a presentation: "Let's sort it out / Choose one" with four cards:
   Not sure what's wrong? (Start here) - Five quick checks will find it. -> Before you sign in
   Help with NHS login - Signing in, passwords and security codes. -> s4-nhs
   Help with the App - Your account, Activation Link and installing. -> s4-gm
   Still need help? - The GMDP Support Team will help you. -> s4-help
 - Support and contacts (the page s5) is now a presentation: "Get in touch / Choose who to contact" with four cards:
   Your Health Visiting team (Start here) - Your App account and your Activation Link. -> s5-hv
   NHS login Support - Setting up or signing in to NHS login. -> s5-2
   GMDP Support Team - Help with the App, once NHS login works. -> s5-gmdp
   Other formats - Large print, easy read and more. -> a11y
 - Both open with their own title card (amber for Troubleshooting, blue for Support), then wait for a choice. Next goes with
   the first card. Coming back from a page chosen there opens the question again, waiting. Home goes to the cover.
Writes preview/mockup-5.62.html and releases/GM_Early_Years_App_iPhone_v5.62.html.
usage: python3 scripts/make562.py releases/GM_Early_Years_App_iPhone_v5.61.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.62', '5.61'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


# ---------- 1. version ----------
ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.61</span>.*?</li>', s).group(0)
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(f"var VERSION='{OLD}'", f"var VERSION='{V}'", 2)
rep(f'<title>Your Health Visiting team · {OLD} ·', f'<title>Your Health Visiting team · {V} ·')
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: a more positive welcome; Troubleshooting and Support and contacts are presentations '
                                   'that ask what you need') + old_row)

# ---------- 2. the three presentations, from one design ----------
guide_fonts = list(dict.fromkeys(f for f in re.findall(r'@font-face\s*\{[^}]*\}', s) if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)))[:2]
assert len(guide_fonts) == 2
TPL = (ROOT / 'scripts' / 'present562' / 'choose.html').read_text(encoding='utf-8')
for mark in ('/*FONTS*/', '/*EMBED*/false', '/*WORDS*/null', '{{TITLE}}'):
    assert TPL.count(mark) == 1, mark


def doc(words):
    w = json.loads((ROOT / 'scripts' / 'present562' / f'words-{words}.json').read_text(encoding='utf-8'))
    d = (TPL.replace('/*FONTS*/', '\n'.join(guide_fonts)).replace('/*EMBED*/false', 'true').replace('{{VERSION}}', V)
         .replace('{{TITLE}}', w['title']).replace('/*WORDS*/null', json.dumps(w, ensure_ascii=False)))
    return json.dumps(d, ensure_ascii=False).replace('</', '<\\/')


a = s.index('<script type="application/json" id="wel-doc">'); b = s.index('</script>', a) + len('</script>')
s = (s[:a] + '<script type="application/json" id="wel-doc">' + doc('welcome') + '</script>'
     + '<script type="application/json" id="tsh-doc">' + doc('troubleshooting') + '</script>'
     + '<script type="application/json" id="sup-doc">' + doc('support') + '</script>' + s[b:])

# ---------- 3. Troubleshooting and Support and contacts: the presentation is the page ----------
CSS = '''
/* mock-up 5.62: Troubleshooting and Support and contacts are presentations that ask what you need */
#tsh-ov,#sup-ov{position:fixed;left:0;right:0;top:0;height:100vh;height:100dvh;z-index:2147483000;display:none;background:#07111B;
  padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left);box-sizing:border-box}
#tsh-ov.on,#sup-ov.on{display:block}
#tsh-ov iframe,#sup-ov iframe{display:block;width:100%;height:100%;border:0;background:#07111B}
html.tsh-ov-open,html.tsh-ov-open body,html.sup-ov-open,html.sup-ov-open body{overflow:hidden!important}
html.tsh-pres #app #s4,html.sup-pres #app #s5{visibility:hidden!important}
'''
rep('html.bys-pres #app #bys{visibility:hidden!important}\n', 'html.bys-pres #app #bys{visibility:hidden!important}\n' + CSS)

JS = '''<script>
/* mock-up 5.62: Troubleshooting (s4) and Support and contacts (s5) are presentations. Reaching the page opens it at once (its
   title card, then the question); a card goes to its page; coming back from that page opens the question again, waiting.
   Home goes to the cover; Escape goes back. */
(function(){
  var d=document, pages=[].slice.call(d.querySelectorAll('section.screen'));
  function chooser(o){
    var sec=d.getElementById(o.sec); if(!sec) return;
    d.documentElement.classList.add(o.cls);
    var ov=null, fr=null, ready=false, queue=[], opens=0, owner=null, lastOn=null, now=null;
    function ensure(){ if(ov) return;
      ov=d.createElement('div'); ov.id=o.ov; ov.setAttribute('role','dialog'); ov.setAttribute('aria-modal','true'); ov.setAttribute('aria-label',o.label);
      fr=d.createElement('iframe'); fr.title=o.label; fr.name=o.sec; fr.srcdoc=JSON.parse(d.getElementById(o.doc).textContent);
      ov.appendChild(fr); d.body.appendChild(ov); }
    function send(m){ m.wel=1; if(ready&&fr&&fr.contentWindow) fr.contentWindow.postMessage(m,'*'); else queue.push(m); }
    function shown(){ return !!ov&&ov.classList.contains('on'); }
    function open(){ owner=sec; ensure(); ov.classList.add('on'); d.documentElement.classList.add(o.ov+'-open'); opens++;
      send({act:'open',ctx:o.sec,n:opens,view:o.go.indexOf(lastOn)>=0?'end':'start'}); setTimeout(function(){ try{ fr.focus(); }catch(e){} },60); }
    function close(){ if(!shown()) return; owner=null; send({act:'hide'}); ov.classList.remove('on'); d.documentElement.classList.remove(o.ov+'-open'); }
    function leaveBy(sel){ var btn=[].filter.call(sec.querySelectorAll(sel),function(x){ return getComputedStyle(x).display!=='none'; })[0];
      if(!btn){ close(); return; } btn.click(); setTimeout(function(){ if(!sec.classList.contains('on')) close(); },800); }
    window.addEventListener('message',function(e){ if(!fr||e.source!==fr.contentWindow) return; var m=e.data||{}; if(!m.wel) return;
      if(m.act==='ready'){ ready=true; var q=queue; queue=[]; q.forEach(send); }
      else if(m.act==='go'&&o.go.indexOf(m.id)>=0) location.hash='#'+m.id;
      else if(m.act==='done') leaveBy('.bnav .nav-next');
      else if(m.act==='leave') leaveBy('.bnav .nav-back'); });
    new MutationObserver(function(){ var on=pages.filter(function(p){ return p.classList.contains('on'); })[0]; if(!on||on.id===now) return;
      var was=now; now=on.id;
      if(on===sec){ lastOn=was; if(owner!==sec) open(); }
      else if(owner) close(); }).observe(sec.parentNode,{attributes:true,subtree:true,attributeFilter:['class']});
    var first=pages.filter(function(p){ return p.classList.contains('on'); })[0]; now=first?first.id:null;
    if(first===sec) open();
  }
  chooser({sec:'s4',doc:'tsh-doc',ov:'tsh-ov',cls:'tsh-pres',label:'Troubleshooting',go:['bys','s4-nhs','s4-gm','s4-help']});
  chooser({sec:'s5',doc:'sup-doc',ov:'sup-ov',cls:'sup-pres',label:'Support and contacts',go:['s5-hv','s5-2','s5-gmdp','a11y']});
})();
</script>
'''
rep('</body>', JS + '</body>')

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
