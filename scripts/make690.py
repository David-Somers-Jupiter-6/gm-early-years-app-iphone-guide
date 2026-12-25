#!/usr/bin/env python3
"""Mock-up 6.90 (from mock-up 6.88, the whole guide in the 6.85 "boxes" design that David chose on 25 Dec 2026):
the Contents page put right, and Back / Done / Finish / Contents made to lead to the right place everywhere.

David (25 Dec): "let's go with 685 ... Check all of the links ... if you go through the sign in process, how to sign in, or
the troubleshooter how to sign in, it doesn't always go back to the right place. Also, review the contents page. The contents
page seems to be wrong now ... how you get there, links and returning to it isn't always quite clear. Also, starting things
and going back it just doesn't seem right in some areas ... map out the structure."

The map is notes/structure-map.md. Four rules, and what was wrong against each (found by walking every route with real taps):

1. BACK goes one step back along the way you came.
   - A page opened by its address had the old page order as its Back (Troubleshooting > How to sign in, Contents > Welcome).
     Now each has its parent in the map (PARENT, every look but Classic).
   - Before you sign in opens at Part 1; Back there showed an opening screen you never came through. Now Back leaves.
2. DONE / FINISH / NEXT AT THE END go back to the menu you chose it from.
   - GM Early Years App Support: Done always went to Support Contacts, and went there as a step forward, so Back then
     bounced between the two. Now Done = one step back (Getting set up, Still need help?, Support Contacts ...).
   - How to sign in's Finish went to the cover unless it was opened from Contents, Search or How can we help?. Now it goes
     back to the nearest menu you came through (gmBackToMenu), the cover only when there is none.
   - The troubleshooter's Finish went to the cover. Now it goes one step back (Troubleshooting).
   - Find your team: Next with no area or team chosen left the presentation. Now the choices ask to be tapped.
3. CONTENTS (top right) opens Contents from anywhere, and Back on Contents puts you back exactly where you were.
   - From How can we help? (or any part of the Welcome), Contents then Back started the Welcome again at part 1.
   - App Support, Support Contacts, the troubleshooter, Find your team: the same, from their first screen; and after it,
     Back on App Support's first screen went to Contents, not to where you came from.
   Now every presentation is told which way you arrived (window.gmDir = 'back' or 'fwd'); arriving back, it shows the
   screen you left (view 'keep'). The "origin" a choosing presentation used to remember is gone: Back uses the trail.
4. THE SAME NAME LEADS TO THE SAME PLACE.
   - Contents > Your Health Visiting team opened the old "start" version (its card's Next led on to How to sign in); How can
     we help? and Support Contacts open the one whose Done goes back. Now there is one (every look but Classic), and Search
     lists it once.

The Contents page (every look but Classic; Classic keeps its own): the same order, names, signs and lines as How can we
help?: Start here = Your Health Visiting team; The guide in 3 stages = How to sign in, Troubleshooting, Support Contacts;
More = Welcome, Cover page, Accessibility, About this guide (two by two). Larger rows with their lines (they were 44 px
rows with the lines hidden and a third of the page empty). Fitted by the Troubleshooting menus' fitter, steps c1 to c7.

Check: scripts/check_routes_690.py URL   (must fail on 6.88)
Writes preview/mockup-6.90.html only. The trial (6.79) and live (6.22) are untouched.
usage: python3 scripts/make690.py preview/mockup-6.88.html"""
import json, re, sys

V, OLD = '6.90', '6.88'
out = open(sys.argv[1], encoding='utf-8').read()
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'


def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:100], s.count(a)); return s.replace(a, b)


def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))


def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)


# ====================================================================== 1. the guide's own navigation
# which way you arrived, for the presentations; the trail, for the checks
out = rep(out, "function go(id){ var s=screenFor(id); if(s&&s!==cur){ trail.push(s.id); show(s); } }",
          "function go(id){ var s=screenFor(id); if(s&&s!==cur){ window.gmDir='fwd'; trail.push(s.id); show(s); } }")
out = rep(out, "function done(a,id){ var st=a.getAttribute('data-start'), k=st?trail.lastIndexOf(st):-1;",
          "function done(a,id){ window.gmDir='back'; var st=a.getAttribute('data-start'), k=st?trail.lastIndexOf(st):-1;")
out = rep(out, """  function goBack(fallbackId){
    if(trail.length>1){ trail.pop(); show(byId[trail[trail.length-1]]); return; }
    var s=screenFor(fallbackId); if(s){ trail=[s.id]; show(s); }
  }""", """  /* 6.90: a page opened by its address has no way you came; Back then goes to its parent in the guide's map
     (notes/structure-map.md), not to the page before it in the old page order. Classic pages keep the page order. */
  var PARENT={contents:'cover',intro:'cover',how:'contents',hv:'contents',s3:'contents',signin:'s4',bys:'signin',s4:'contents','s4-nhs':'s4','s4-gm':'s4','s4-set':'s4','s4-help':'s4',
    s5:'contents','s5-hv':'s5','s5-2':'s5','s5-gmdp':'s5',a11y:'contents',s6:'contents',search:'contents',settings:'contents'};
  function goBack(fallbackId){
    window.gmDir='back';
    if(trail.length>1){ trail.pop(); show(byId[trail[trail.length-1]]); return; }
    var up=cur&&!(window.gmClassic&&gmClassic())&&PARENT[cur.id];
    var s=screenFor(up||fallbackId); if(s){ trail=[s.id]; show(s); }
  }""")
out = rep(out, "window.gmBackTo=function(id){ var j=trail.length>1?trail.lastIndexOf(id,trail.length-2):-1; if(j<0||!byId[id]) return false; trail=trail.slice(0,j+1); show(byId[id]); return true; };",
          """window.gmBackTo=function(id){ var j=trail.length>1?trail.lastIndexOf(id,trail.length-2):-1; if(j<0||!byId[id]) return false; window.gmDir='back'; trail=trail.slice(0,j+1); show(byId[id]); return true; };
  /* 6.90: the end of something you chose from a menu: back to the nearest menu you came through (else the page given) */
  var MENU={cover:1,intro:1,how:1,contents:1,search:1,s4:1,'s4-nhs':1,'s4-gm':1,'s4-set':1,s5:1};
  window.gmBackToMenu=function(fallbackId){ for(var j=trail.length-2;j>=0;j--){ if(MENU[trail[j]]&&byId[trail[j]]){ window.gmDir='back'; trail=trail.slice(0,j+1); show(byId[trail[j]]); return true; } }
    var s=screenFor(fallbackId); if(s){ window.gmDir='fwd'; trail=[s.id]; show(s); } return false; };
  window.__trail=function(){ return trail.slice(); };   // for the checks""")
out = rep(out, "window.addEventListener('hashchange',function(){ var s=screenFor(decodeURIComponent(location.hash.slice(1))); if(s&&s!==cur){ trail.push(s.id); show(s); } });",
          "window.addEventListener('hashchange',function(){ var s=screenFor(decodeURIComponent(location.hash.slice(1))); if(s&&s!==cur){ window.gmDir='fwd'; trail.push(s.id); show(s); } });")

# the Welcome: arriving back (from Contents, or from a page chosen on How can we help?) shows the screen you left
out = rep(out, "view:BACK.test(lastOn||'')?'end':'start'}); setTimeout(function(){ try{ fr.focus(); }catch(e){} },60); }",
          "view:window.gmDir==='back'?'keep':(BACK.test(lastOn||'')?'end':'start')}); setTimeout(function(){ try{ fr.focus(); }catch(e){} },60); }   /* 6.90: keep */")

# the choosing presentations (Support Contacts, App Support, the troubleshooter, NHS login Support)
out = rep(out, """      var ret=(o.back||o.go).indexOf(lastOn)>=0; if(!ret) origin=lastOn;      // from 5.67: where Back goes from the first screen
      send({act:'open',ctx:o.sec,n:opens,view:ret?'end':'start'});""",
          """      var ret=(o.back||o.go).indexOf(lastOn)>=0;
      send({act:'open',ctx:o.sec,n:opens,view:window.gmDir==='back'?'keep':(ret?'end':'start')});   /* 6.90: arriving back = the screen you left */""")
out = rep(out, """      else if(m.act==='done'){ if(o.done==='back'){ if(origin&&origin!==o.sec&&d.getElementById(origin)){ if(!gmBackTo(origin)) location.hash='#'+origin; } else leaveBy('.bnav .nav-back'); }   // 5.94: done:'back' = where you came from
        else if(o.done) location.hash='#'+o.done; else leaveBy('.bnav .nav-next'); }""",
          """      else if(m.act==='done'){ if(o.done){ close(); gmBack(o.done==='back'?'s5':o.done); }   /* 6.90: Done = one step back along the way you came (o.done = where, if the page was opened by its address) */
        else leaveBy('.bnav .nav-next'); }""")
out = rep(out, """      else if(m.act==='back'){ if(origin&&origin!==o.sec&&d.getElementById(origin)){ if(!gmBackTo(origin)) location.hash='#'+origin; } else leaveBy('.bnav .nav-back'); }
      else if(m.act==='next'){ if(o.next) location.hash='#'+o.next; else leaveBy('.bnav .nav-next'); } });""",
          """      else if(m.act==='back'){ close(); gmBack(o.up||'contents'); }   /* 6.90: Back on the first screen = one step back (was a remembered "origin", which Contents could change) */
      else if(m.act==='next'){ if(o.next==='back'){ close(); gmBack(o.up||'contents'); } else if(o.next) location.hash='#'+o.next; else leaveBy('.bnav .nav-next'); } });""")
out = rep(out, "chooser({sec:'s5-gmdp',doc:'gmd-doc',ov:'gmd-ov',cls:'gmd-pres',label:'GM Early Years App Support',go:['s5-2','s5-hv'],done:'s5',back:['s5-2','s5-hv']});",
          "chooser({sec:'s5-gmdp',doc:'gmd-doc',ov:'gmd-ov',cls:'gmd-pres',label:'GM Early Years App Support',go:['s5-2','s5-hv'],done:'s5',up:'s5',back:['s5-2','s5-hv']});")
out = rep(out, "chooser({sec:'signin',doc:'sig-doc',ov:'sig-ov',cls:'sig-pres',label:'Sign-in troubleshooter',go:['bys','s3'],next:'cover'});",
          "chooser({sec:'signin',doc:'sig-doc',ov:'sig-ov',cls:'sig-pres',label:'Sign-in troubleshooter',go:['bys','s3'],next:'back',up:'s4'});   /* 6.90: Finish = back to where you chose it (was the cover) */")
out = rep(out, "chooser({sec:'s5-2',doc:'nls-doc',ov:'nls-ov',cls:'nls-pres',label:'NHS login Support',go:[],done:'back'});",
          "chooser({sec:'s5-2',doc:'nls-doc',ov:'nls-ov',cls:'nls-pres',label:'NHS login Support',go:[],done:'back',up:'s5'});")

# How to sign in: Finish = the nearest menu you came through; come back to a finished one = its last screen still
out = rep(out, "    if(/^(contents|search|intro|how)$/.test(gmFrom())) gmBack('cover'); else location.hash='#cover'; }",
          "    gmBackToMenu('cover'); }   /* 6.90: was the cover unless opened from Contents, Search or the Welcome */")
out = rep(out, "open({act:n.started?(n.end?'fresh':'resume'):'start',ts:way()});",
          "open({act:n.started?(n.end&&window.gmDir!=='back'?'fresh':'resume'):'start',ts:way()});")
# Check your NHS login, How to install the App: the same
out = rep(out, "d.documentElement.classList.add('cnl-open'); send({act:'start'});", "d.documentElement.classList.add('cnl-open'); send({act:window.gmDir==='back'?'resume':'start'});")
out = rep(out, "d.documentElement.classList.add('ins-open'); send({act:'start'});", "d.documentElement.classList.add('ins-open'); send({act:window.gmDir==='back'?'resume':'start'});")
# Before you sign in: its end goes to the troubleshooter you came through as a step BACK (a step forward put Before you
# sign in behind the troubleshooter again, so Back from the troubleshooter went into it; until 6.90 the chooser's "origin" hid that)
out = rep(out, "    else if(m.act==='go'){ close(); location.hash='#'+m.id; }\n    else if(m.act==='state'){ st=m; paint(); } });\n  function paint(){\n    if(!st||!st.started){ H.textContent='Start the checks';",
          "    else if(m.act==='go'){ close(); if(!gmBackTo(m.id)) location.hash='#'+m.id; }   /* 6.90 */\n    else if(m.act==='state'){ st=m; paint(); } });\n  function paint(){\n    if(!st||!st.started){ H.textContent='Start the checks';")
# Before you sign in: arriving back carries on where it was
out = rep(out, "function arrive(){ var back=help&&lastOn===help; help=null;", "function arrive(){ var back=(help&&lastOn===help)||window.gmDir==='back'; help=null;")
# Find your team: one version (every look but Classic), and arriving back shows the screen you left
out = rep(out, "function ctxOf(sec){ return sec&&sec.id==='s5-hv'?'support':'start'; }",
          "function ctxOf(sec){ return (sec&&sec.id==='s5-hv')||!gmClassic()?'support':'start'; }   /* 6.90: Done goes back, wherever it was opened from */")
out = rep(out, "send({act:'open',view:view||'auto',ctx:ctxOf(sec),n:opens});", "send({act:'open',view:view||(window.gmDir==='back'?'keep':'auto'),ctx:ctxOf(sec),n:opens});")
# Search: Your Health Visiting team once (the page hv is the Classic pages' own)
out = rep(out, "      if(built!=='c'&&OLDP[s.id]) return;", "      if(built!=='c'&&(OLDP[s.id]||s.id==='hv')) return;")
out = rep(out, ".tp-card,.v5big,.tsg-short'),function(x){ x.parentNode.removeChild(x); });", ".tp-card,.v5big,.tsg-short'+(built==='c'?',.cn9':',.toc5')),function(x){ x.parentNode.removeChild(x); });")

# ====================================================================== 2. the presentations
KEEP = """  else if(m.view==='keep'&&m.n>1){ var kp=W_.parts[P]||{}; if(A!==null&&ANS>=0) endOf(ANS); else if(kp.ask) endOf(P); else if(kp.ans) endOf(ASK); else startPart(P); }   // 6.90: arriving back (from Contents, say): the screen you left
  else if(m.n>1) home();
 });
}"""
for i in ('wel-doc', 'sup-doc', 'sig-doc', 'gmd-doc', 'nls-doc'):
    d = get(out, i)
    d = rep(d, "  else if(m.n>1) home();\n });\n}", KEEP)
    out = put(out, i, d)

h = get(out, 'hvt-doc')
h = rep(h, "  setCtx(m.ctx);\n  if(m.n>1) home();",
        "  setCtx(m.ctx);\n  if(m.n>1){ if(m.view==='keep'&&cur&&cur!=='pts'&&!tc){ setPlay(true); show(cur,-1,true); } else home(); }   // 6.90: arriving back: the screen you left")
h = rep(h, "else if(w.k==='q'&&canPart(w.p+1)) goPart(w.p+1); else finish(); });   // 5.77: point by point",
        "else if(w.k==='q'&&canPart(w.p+1)) goPart(w.p+1); else if(w.k==='q') nudgeQ(); else finish(); });   // 5.77: point by point; 6.90: nothing chosen yet = the choices ask to be tapped (it used to leave)")
h = rep(h, "nn.addEventListener('click',function(){ var w=where(); setPlay(true);",
        "function nudgeQ(){ var s=Z.scr[cur]; if(!s) return; s.classList.remove('nq'); void s.offsetWidth; s.classList.add('nq'); try{ live.textContent=''; setTimeout(function(){ live.textContent=cur==='area'?'Tap your area first.':'Tap your team first.'; },60); }catch(e){} }\nnn.addEventListener('click',function(){ var w=where(); setPlay(true);")
h = rep(h, "</head>", """<style>/* 6.90: Next with nothing chosen: the choices ask to be tapped */
@keyframes nq{0%,100%{transform:none}28%{transform:translateX(-6px)}62%{transform:translateX(5px)}}
.scr.nq .op{animation:nq .44s ease both}
.scr.nq .op:nth-child(2){animation-delay:.04s}.scr.nq .op:nth-child(3){animation-delay:.08s}.scr.nq .op:nth-child(n+4){animation-delay:.12s}
@media (prefers-reduced-motion:reduce){.scr.nq .op{animation:none;outline:2px solid currentColor;outline-offset:-2px}}
</style>
</head>""")
out = put(out, 'hvt-doc', h)

b = get(out, 'bys-doc')
b = rep(b, "  if(x.p>0){ go(bi('ti',x.p-1),0,true); kk(); } else go(0,B[0].w,false); }\n nb.addEventListener('click',BACK);",
        "  if(x.p>0){ go(bi('ti',x.p-1),0,true); kk(); } else if(EMBED){ setPlay(false); tell({act:'close'}); } else go(0,B[0].w,false); }   /* 6.90: it opens at Part 1, so Back there leaves (it used to show an opening screen you never came through) */\n nb.addEventListener('click',BACK);")
out = put(out, 'bys-doc', b)

# ====================================================================== 3. the Contents page
a = out.index('<section class="screen" id="contents"'); z = out.index('</section>', a); sec = out[a:z]
assert sec.count('<div class="v5m toc5">') == 1 and out.count('class="v5m toc5"') == 1


def tile(href):
    m = re.search(r'<a class="li[^"]*" href="%s">(.*?)<span class="tx">' % re.escape(href), sec, re.S); assert m, href
    return m.group(1).replace('class="t t30', 'class="t t34')


CHEV = ('<svg aria-hidden="true" focusable="false" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" '
        'stroke-linecap="round" stroke-linejoin="round" style="color:var(--c-chev);flex-shrink:0"><path d="M9 6l6 6-6 6"/></svg>')


def row(href, src, name, line=None):
    return ('<li><a class="li cmp" href="%s">%s<span class="tx"><span class="ti">%s</span>%s</span>%s</a></li>'
            % (href, tile(src), name, '<span class="de">%s</span>' % line if line else '', CHEV))


def block(label, rows, cls=''):
    return ('<h2 class="lbl tsg-l">%s</h2><nav class="card tsg-c%s" aria-label="%s"><ul class="list%s">%s</ul></nav>'
            % (label, ' cn9-m' if cls else '', label, ' ' + cls if cls else '', ''.join(rows)))


NEW = ('<div class="v5m tsg cn9">'
       + block('Start here', [row('#s5-hv', '#hv', 'Your Health Visiting team', 'The team that set up your account')])
       + block('The guide in 3 stages', [row('#s3', '#s3', '1 · How to sign in', 'Step by step, with videos'),
                                          row('#s4', '#s4', '2 · Troubleshooting', 'Find your problem and who can fix it'),
                                          row('#s5', '#s5', '3 · Support Contacts', 'Who to contact, and other formats')])
       + block('More', [row('#intro', '#intro', 'Welcome'), row('#cover', '#cover', 'Cover page'),
                        row('#a11y', '#a11y', 'Accessibility'), row('#s6', '#s6', 'About this guide')], 'cn9-2')
       + '</div>')
k = sec.index('<div class="v5m toc5">')
out = out[:a] + sec[:k] + NEW + sec[k:] + out[z:]

CSS = """<style>/* 6.90 mock-up: the Contents page in the design of How can we help? (every look but Classic pages, which keep
their own list): the same order, names, signs and lines; larger rows; fitted by steps c1 to c7 (the Troubleshooting menus' fitter) */
html[data-skin="classic"] #app#app#app#app #contents .v5 .v5m.cn9{display:none!important}
html:not([data-skin="classic"]) #app#app#app#app #contents .v5 .v5m.toc5{display:none!important}
#app#app#app#app #contents .v5 .v5m.cn9{--t-top:12px;--t-gap:14px;--t-lb:6px;--t-row:50px;--t-row2:66px;--c-ic:42px;--c-ti:19px;--c-de:15.5px;--c-m:50px}
@media (min-width:390px){#app#app#app#app #contents .v5 .v5m.cn9{--c-de:16px}}
#app#app#app#app #contents .cn9 .li.cmp{padding:5px 10px 5px 12px!important;gap:12px!important}
#app#app#app#app #contents .cn9 .li>.t.t34:first-child{width:var(--c-ic);height:var(--c-ic);border-radius:13px;margin:0;flex:none}
#app#app#app#app #contents .cn9 .t34 svg{width:23px;height:23px}
#app#app#app#app #contents .cn9 .li .ti{font-size:var(--c-ti);line-height:1.2}
#app#app#app#app #contents .cn9 .li .de{font-size:var(--c-de);line-height:1.25;margin-top:1px}
#app#app#app#app #contents .cn9 .list li+li>.li::before{left:66px}
/* More: four small links, two by two */
#app#app#app#app #contents .cn9 .list.cn9-2{display:grid;grid-template-columns:1fr 1.14fr}   /* the wider half holds About this guide on one line at 375 wide */
#app#app#app#app #contents .cn9 .cn9-2 .li.cmp{min-height:var(--c-m)!important;padding:4px 6px 4px 10px!important;gap:9px!important}
#app#app#app#app #contents .cn9 .cn9-2 .li>.t.t34:first-child{width:30px;height:30px;border-radius:9px}
#app#app#app#app #contents .cn9 .cn9-2 .t34 svg{width:18px;height:18px}
#app#app#app#app #contents .cn9 .cn9-2 .ti{font-size:17px;line-height:1.15;white-space:nowrap}
#app#app#app#app #contents .cn9 .cn9-2 .li>svg:last-child{display:none}
#app#app#app#app #contents .cn9 .cn9-2 li:nth-child(2)>.li::before{top:9px;bottom:9px;left:0;right:auto;width:1px;height:auto}
#app#app#app#app #contents .cn9 .cn9-2 li:nth-child(n+3)>.li::before{left:12px;right:12px}
#app#app#app#app #contents .cn9 .cn9-2 li:nth-child(3)>.li::before{right:0}
#app#app#app#app #contents .cn9 .cn9-2 li:nth-child(4)>.li::before{left:0}
#app#app#app#app #contents .cn9 .cn9-2 li:nth-child(4)>.li::after{content:"";position:absolute;top:9px;bottom:9px;left:0;width:1px;background:rgba(var(--rgb-line),.10);pointer-events:none}
/* the fitter adds c1, c2 ... to the page, one at a time, until it fits */
#app#app#app#app #contents.c1 .v5 .v5m.cn9{--t-top:8px;--t-gap:10px;--t-lb:4px}
#app#app#app#app #contents.c2 .v5 .v5m.cn9{--t-row2:60px;--c-ic:40px;--c-m:46px}
#app#app#app#app #contents.c3 .v5 .v5m.cn9{--t-row2:56px;--c-ti:18px;--c-de:15px}
#app#app#app#app #contents.c4 .cn9 .li .de{display:none!important}
#app#app#app#app #contents.c4 .cn9 .li.cmp:has(.de){min-height:var(--t-row)!important}
#app#app#app#app #contents.c5 .v5 .v5m.cn9{--t-top:5px;--t-gap:7px;--t-lb:3px}
#app#app#app#app #contents.c5 .cn9 .tsg-l{font-size:11px!important;line-height:14px!important}
#app#app#app#app #contents.c6 .v5 .v5m.cn9{--t-row:46px;--c-m:44px;--c-ic:36px}
#app#app#app#app #contents.c7 .v5 .v5m.cn9{--t-row:44px;--t-gap:5px;--t-top:4px;--t-lb:1px}
#app#app#app#app #contents.c7 .cn9 .tsg-l{font-size:10.5px!important;line-height:12px!important}
</style>
"""
k = out.index('<script type="application/json" id="'); out = out[:k] + CSS + out[k:]
out = rep(out, "{id:'s4-set',pre:'f',N:9,last:'.tsg>.card:last-child'},{id:'s4',pre:'g',N:8,last:'.list>li:last-child>.li'}];",
          "{id:'s4-set',pre:'f',N:9,last:'.tsg>.card:last-child'},{id:'s4',pre:'g',N:8,last:'.list>li:last-child>.li'},\n        {id:'contents',pre:'c',N:7,last:'.cn9>.card:last-child'}];   /* 6.90: the Contents page */")

# ====================================================================== 4. the version, and its row in the revision history
rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[0] == OLD, rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">%s</span>' % OLD.replace('.', '·'))
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">25 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from %s): the Contents page follows How can we help?; Back, Done, Finish and Contents lead '
       'to the right place from every way in</span></span></div></li>' % OLD.replace('.', '·'))
out = out[:a] + ROW + out[a:]
nv = out.count(OLD); out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace(OLD.replace('.', '·'), OLD)
o = 'preview/mockup-%s.html' % V
open(o, 'w', encoding='utf-8').write(out)
print('written', o, nv, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
