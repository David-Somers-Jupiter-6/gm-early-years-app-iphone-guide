#!/usr/bin/env python3
"""6.68 mock-up (from mock-up 6.65; 6.66 and 6.67 are not used). How to sign in as one calm page design.
David, 21 Dec 2026: 6.67's "Step done" screen looked like a different design from the step page. He wants every step to
say what it is going to do, then do it, on the step page itself; and a calm screen, not a busy one.
Agreed from the pictures "Idea 6.68 D". Only `#hsi-doc` changes (and one line of the guide that reads the saved place).

What a carer sees
1. The opening: three points (were four), one highlight each, and one white card under them:
   "When you're ready, tap Next to start." Next has its yellow ring. No line above the buttons.
2. Each step, on its own page, in three parts. The phone is on the right all the time.
   a. Before: a card in the left column, level with the phone: "Up next", the step's name, a bar that fills,
      "Starts in a moment". The phone shows the step's first picture, still. Only the card's bar counts down.
      The line above the small bars and the Bigger tab are hidden. (Paused: "Tap Next to start step n"; Next starts it.)
   b. The step plays, as before: the instructions type out in time with the video.
   c. After: the ticks stay; one button across the bottom, "Watch step n again", takes the place of the line above
      the small bars; Next fills; then the next step's page slides in.
3. After step 7 the last screen, as 6.67: "That's how to sign in", seven ticks, Watch again, Finish,
   "Still can't sign in? Get help".
No questions, no separate "Step done" screen.

Under the bonnet
- `VL` (when a step's video starts inside its `vd` block) is 3.9 s (was 0.4): the first 3.5 s are the card
  (`.in6` in `.vd`, `P.in6`, `P.inf`, `P.ins`; `html.in6s`). Everything else in the block is timed from `VL`, so it moves with it.
  `startT(vd)` = `VL-.3`, so Watch again and Next on the card start at the video, not at the card.
- After the video the block lasts 3.5 s more (`HOLD`, was 1.7): `html.done6` shows `button.wa6` (in `#pg`).
- `B`: per step `ti`, `vd`; then `end`. No `q` blocks. The `ti` push already shows the phone (no fade-in after it).
- A step is marked seen when its video has ended (`vidTick`), and the saved place is then the next step. Saved `v:3`
  (the guide's own `saved()` reads it too).
- Stops for Next/Back: each instruction, then the step's end.
- `unlockAll()` on every tap; the clock passes the end of an ended video (`VL+tot+.002`), as 6.67.
Not changed: the video's size and place, the instructions, Check your NHS login, How to install the App,
Before you sign in, every fixed page. Search still lists the old questions of How to sign in.
Check: scripts/check_demo_668.py URL   (iPhone 11 sizes only: Safari 414x715, Home Screen 414x848)
Writes preview/mockup-6.68.html and releases/GM_Early_Years_App_iPhone_v6.68.html. Trial (6.62) and live (6.22) untouched.
usage: python3 scripts/make668.py releases/GM_Early_Years_App_iPhone_v6.65.html"""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from search_words import entries
OLD, V = '6.65', '6.68'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)

CSS = r"""<style>/* 6.68 mock-up: How to sign in: one calm page design */
.up{display:flex;flex-direction:column;gap:11px;padding:14px 14px 13px;border-radius:18px;background:rgba(var(--a-rgb),.15);box-shadow:inset 0 0 0 1.5px rgba(var(--a-rgb),.6)}
.up-l{font:800 12px/1 Montserrat,sans-serif;letter-spacing:.17em;text-transform:uppercase;color:var(--a)}
.up-t{min-width:0;font:700 20px/1.2 Montserrat,sans-serif}
.up-b{display:block;height:6px;border-radius:3px;background:rgba(255,255,255,.16);overflow:hidden}
.up-b i{display:block;height:100%;border-radius:3px;background:var(--a);transform-origin:0 50%;transform:scaleX(0)}
.up-s{font:600 15.5px/1.2 "Source Sans 3",system-ui,sans-serif;color:#DDE6ED}
html[data-skin="pro"] .up{background:#fff;color:#0F2A3D;box-shadow:0 6px 18px rgba(15,42,61,.12),inset 0 0 0 2px rgba(var(--a-rgb),.75)}
html[data-skin="pro"] .up-l{color:#4F6170}
html[data-skin="pro"] .up-b{background:rgba(15,42,61,.10)}
html[data-skin="pro"] .up-s{color:#33485A}
/* a step's card, before its video: in the left column, level with the phone */
.in6{position:absolute;z-index:2;top:0;left:0;visibility:hidden}
.in6 .up{padding:15px 14px 14px;gap:12px}
html.in6s .bgb{visibility:hidden!important}
html.in6s #tp #pg>.pg-t,html.done6 #tp #pg>.pg-t{visibility:hidden!important}
/* after a step: one button across the bottom, in place of the line above the small bars */
.wa6{position:absolute;left:0;right:0;bottom:14px;z-index:3;display:flex;align-items:center;justify-content:center;gap:9px;min-height:46px;padding:6px 14px;border:0;border-radius:17px;
 background:rgba(255,255,255,.1);color:#fff;font:600 17px/1.2 "Source Sans 3",system-ui,sans-serif;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.3);
 opacity:0;visibility:hidden;transition:opacity .25s,visibility 0s .25s;-webkit-tap-highlight-color:transparent;cursor:pointer}
html.done6 .wa6{opacity:1;visibility:visible;transition:opacity .25s}
.wa6:active{background:rgba(255,255,255,.2)}
.wa6 .op-i{flex:none;display:grid;place-items:center;width:26px;height:26px;border-radius:50%;background:rgba(255,255,255,.14);box-shadow:none}
.wa6 .op-i svg{position:static;opacity:1;width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
html[data-skin="pro"] .wa6{background:#fff;color:#1B2B36;box-shadow:0 4px 14px rgba(15,42,61,.09),inset 0 0 0 1px rgba(15,42,61,.11)}
html[data-skin="pro"] .wa6:active{background:#EEF4F8}
html[data-skin="pro"] .wa6 .op-i{background:rgba(15,42,61,.08)}
html.kb .wa6:focus-visible{outline:3px solid #FFD84D;outline-offset:3px}
/* the opening: one card under the three points; no line above the buttons */
#pg.up{visibility:hidden!important}
html #tp #pg.up>.pg-t{visibility:hidden!important}
.o7-card.up{margin-top:26px;padding:17px 16px;gap:0}
.o7-t{font:600 19px/1.3 "Source Sans 3",system-ui,sans-serif;color:#EEF3F7}
.o7-t b{font-weight:700}
html[data-skin="pro"] .o7-t{color:#0F2A3D}
/* the last screen: a third, full-width button under Watch again and Finish */
#ag .ag-e.e1{flex-wrap:wrap;row-gap:12px}
#ag .ag-e.e1 .go.help6{flex:1 0 100%;justify-content:center;min-height:52px;padding:0 18px;font-size:16.5px;background:rgba(255,255,255,.12);color:#fff;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.3)}
#ag .ag-e.e1 .go.help6 svg{fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
html[data-skin="pro"] #ag .ag-e.e1 .go.help6{background:#fff;color:#0E6185;box-shadow:inset 0 0 0 1.5px rgba(14,97,133,.35)}
</style>"""

d = get(src, 'hsi-doc')

# ------------------------------------------------------------------ the opening: three points, one card
d = rep(d, " pts:[['steps','There are [7 short steps]. Each one has a short video.'],\n"
           "      ['phone','Watch the video, then [do the same] on your phone.'],\n"
           "      ['ask','After each step, we’ll ask [if it worked]. If not, we’ll show you what to do.'],\n"
           "      ['key','Have your [Activation Link] text and your [NHS login] email and password ready.']],",
        " pts:[['steps','There are [7 short steps]. Watch each one, then do the same on your phone.'],\n"
        "      ['auto','Each step moves on by itself. Tap [Pause] if you need more time.'],\n"
        "      ['key','Have ready: your [Activation Link] text, and your NHS login email and password.']],")
d = rep(d, "var PRE={h:'How to sign in',s:'4 things to know',", "var PRE={h:'How to sign in',s:'3 things to know',")
d = rep(d, "var PICO={steps:", "var PICO={auto:'<circle cx=\"12\" cy=\"12\" r=\"9\"/><path d=\"M10 8.8v6.4M14 8.8v6.4\"/>',steps:")
d = rep(d, "}).join('')+'</ol></div></section>';",
        "}).join('')+'</ol><div class=\"up o7-card\"><span class=\"o7-t\">When you’re ready, tap <b>Next</b> to start.</span></div></div></section>';")
d = rep(d, "var PRE_E={el:$('#pre'),b:$('#pre .pr-b'),l:$('#pre .pr-l'),", "var PRE_E={el:$('#pre'),b:$('#pre .pr-b'),l:$('#pre .pr-l'),c:$('#pre .o7-card'),")
d = rep(d, " var out=S.rel?ez(pr(t,x.w,x.w+.5)):0; fx(PRE_E.b,1-out,0,-14*out,1,out*6);",
        " var out=S.rel?ez(pr(t,x.w,x.w+.5)):0; fx(PRE_E.b,1-out,0,-14*out,1,out*6);\n"
        " var c7=RM?(t>=x.w-.2?1:0):ez(pr(t,x.w-.45,x.w)); fx(PRE_E.c,c7,0,10*(1-c7),1,0);   /* 6.68: the card comes when the last point is read */")
d = rep(d, " function preFits(){ return PRE_E.l.getBoundingClientRect().height<=H-rt0-12; }",
        " function preFits(){ return PRE_E.l.getBoundingClientRect().height+(PRE_E.c?PRE_E.c.offsetHeight+26:0)<=H-rt0-12; }")
d = rep(d, " sub:{back:'Welcome back',res:'Your results'}};", " sub:{back:'Welcome back',res:'All 7 steps'}};")
d = rep(d, " res:{ready:{h:'You’re signed in',p:'Well done. All seven steps worked.'},",
        " res:{ready:{h:'That’s how to sign in',p:'Now do the same on your phone.'},")

# ------------------------------------------------------------------ the step page: a card before the video; no question cards
d = rep(d, " h+='<div class=\"vd\"><ol class=\"tsk\">';",
        " h+='<div class=\"vd\"><div class=\"in6\"><div class=\"up\"><span class=\"up-l\">Up next</span><span class=\"up-t\">'+esc(P.title)+'</span>'+\n"
        "  '<span class=\"up-b\" aria-hidden=\"true\"><i></i></span><span class=\"up-s\">Starts in a moment</span></div></div><ol class=\"tsk\">';")
d = rep(d, "vd:$('.vd',el),tsk:$('.tsk',el),", "vd:$('.vd',el),in6:$('.in6',el),inf:$('.in6 .up-b i',el),ins:$('.in6 .up-s',el),tsk:$('.tsk',el),")
d = rep(d, " P.qs.forEach(function(Q,qi){\n  h+='<div class=\"qc\" data-q=\"'+qi+'\">", " [].forEach(function(Q,qi){   /* 6.68: no question cards */\n  h+='<div class=\"qc\" data-q=\"'+qi+'\">")

# ------------------------------------------------------------------ the running order and its timing
d = rep(d, "var CPS=30, VL=.4, HOLD=1.7, B=[{k:'ag',w:1.6,d:2.7}];", "var CPS=30, VL=3.9, HOLD=3.5, B=[{k:'ag',w:1.6,d:2.7}];   /* 6.68: 3.5 s of card before the video, 3.5 s after it */")
d = rep(d, " P.qs.forEach(function(Q,qi){ Q.off=qi===0?.75:.4; B.push({k:'q',p:p,i:qi,w:Q.off+1.05+(Q.o.length-1)*.13}); });\n", "")
d = rep(d, " var vOn=o===O.vd||(o===O.q0&&t<.5);", " var vOn=o===O.vd||o===0||((o===O.q0||x.k==='end')&&t<.5);   /* 6.68: the phone is there as the page slides in */")
d = rep(d, "  var lt=o===O.vd?t:99, gone=o===O.q0?ez(pr(t,0,.45)):0, tv=lt-VL;", "  var lt=o===O.vd?t:o===0?0:99, gone=o===O.q0||x.k==='end'?ez(pr(t,0,.45)):0, tv=lt-VL;")
d = rep(d, "  var pin=ez(pr(lt,.35,1.0)); fx(P.phn,pin,0,24*(1-pin),lerp(.94,1,pin),0);",
        "  fx(P.phn,1,0,0,1,0);\n"
        "  var iT=VL-.4, ci=ez(pr(lt,.3,.7)), co=ez(pr(lt,iT-.35,iT)), cv=ci*(1-co);   /* 6.68: the step's card, before its video */\n"
        "  vis(P.in6,cv>.01); if(cv>.01){ if(P.in6._w!==P.tsk.offsetWidth){ P.in6._w=P.tsk.offsetWidth; P.in6.style.left=P.tsk.offsetLeft+'px'; P.in6.style.top=P.tsk.offsetTop+'px'; P.in6.style.width=P.tsk.offsetWidth+'px'; }\n"
        "   fx(P.in6,cv,0,10*(1-ci)-8*co,1,0); sty(P.inf,'transform','scaleX('+pr(lt,.7,iT-.35).toFixed(4)+')');\n"
        "   var s6=o===O.vd&&!S.play&&!REC?'Tap Next to start step '+(P.p+1):'Starts in a moment'; if(P.ins._t!==s6){ P.ins._t=s6; P.ins.textContent=s6; } }")
d = rep(d, "nin=ez(pr(lt,.55+i*.09,.95+i*.09));", "nin=ez(pr(lt,VL-.3+i*.09,VL+.1+i*.09));")

# ------------------------------------------------------------------ engine
d = rep(d, " var x=cur(); GL.forEach(function(g,k){ g.style.opacity=x.k==='ag'?(k<2?'.5':'0'):(k===x.p?'1':'0'); });",
        " var x=cur(); GL.forEach(function(g,k){ g.style.opacity=x.k==='ag'?(k<2?'.5':'0'):(k===x.p?'1':'0'); });\n"
        " if(x.k==='end') S.res=PARTS.map(function(P){return P.qs.map(function(){return 'ok'})});   /* 6.68: a demonstration: at the end every step has been shown */")
d = rep(d, "function save(){ if(REC) return; try{ var x=B[S.b]; if(S.b>0) localStorage.setItem(KEY,JSON.stringify({b:S.b,res:S.res,v:1,p:x.k==='ag'?-1:x.k==='out'?Math.min(NP-1,x.p+1):x.p,end:x.k==='end'})); }catch(e){} }",
        "function save(){ if(REC) return; try{ var sb=S.b; if(B[sb].k==='vd'&&S.t>=VL+PARTS[B[sb].p].total) sb=Math.min(B.length-1,sb+1);   /* 6.68: a finished step: carry on with the next */\n"
        "  var x=B[sb]; if(S.b>0) localStorage.setItem(KEY,JSON.stringify({b:sb,res:S.res,v:3,p:x.k==='ag'?-1:x.p,end:x.k==='end'})); }catch(e){} }")
d = rep(d, "if(d&&d.v===1&&d.res&&d.res.length===NP", "if(d&&d.v===3&&d.res&&d.res.length===NP")
d = rep(d, "function unlock(p){", "function unlockAll(){ for(var p6=0;p6<NP;p6++) unlock(p6); }   /* one tap lets every step start by itself (iPhone rule) */\nfunction unlock(p){")
d = rep(d, "if(V.ended){ S.t=VL+tot; dirty=true; return true; }", "if(V.ended){ S.t=VL+tot+.002; dirty=true; return true; }   /* a hair past the end, so the clock can go on (step 1, 16.0 s, stuck here on the trial and live) */")
d = rep(d, " S.t+=dt; dirty=true; if(S.t>=x.d) next(true); return true;\n}",
        " if(S.res[x.p][0]!=='ok'){ S.res[x.p]=S.res[x.p].map(function(){return 'ok'}); save(); }   /* 6.68: this step has been shown */\n"
        " S.t+=dt; dirty=true; if(S.t>=x.d) next(true); return true;\n}")
d = rep(d, "function replay(){ S.res=blankRes(); S.resume=-1; forget(); go(bi('ti',0),0,true); unlock(0); }",
        "function replay(){ S.res=blankRes(); S.resume=-1; forget(); go(bi('ti',0),0,true); unlockAll(); }")
d = rep(d, "function cont(){ var b=resumeAt(); S.resume=-1; go(b,startT(b),true); kick(); }",
        "function cont(){ var b=resumeAt(); S.resume=-1; unlockAll(); go(b,startT(b),true); kick(); }")
d = rep(d, "  var pp=x.k==='ag'?(S.resume>0?B[resumeAt()].p:-1):x.k==='out'?Math.min(NP-1,x.p+1):x.p;", "  var pp=x.k==='ag'?(S.resume>0?B[resumeAt()].p:-1):x.p;")

# ------------------------------------------------------------------ the line above the bar, the seven bars, and the two states
d = rep(d, " else if(x.k==='end') lab='<b>Results</b>'+esc(AG.res[overall()].h);", " else if(x.k==='end') lab='<b>All '+NP+' steps</b>'+esc(AG.res[overall()].h);")
d = rep(d, " if(PGT._l!==lab){PGT._l=lab;PGT.innerHTML=lab}",
        " if(PGT._l!==lab){PGT._l=lab;PGT.innerHTML=lab}\n"
        " var in6=x.k==='ti'||(x.k==='vd'&&t<VL-.4), dn6=x.k==='vd'&&t>=VL+PARTS[p].total+.35, R6=D.documentElement;   /* 6.68: before a step; after a step */\n"
        " if(R6._i6!==in6){ R6._i6=in6; R6.classList.toggle('in6s',in6); } if(R6._d6!==dn6){ R6._d6=dn6; R6.classList.toggle('done6',dn6); }\n"
        " if(WA6&&p>=0){ var w6='Watch step '+(p+1)+' again'; if(WA6._t!==w6){ WA6._t=w6; WA6.querySelector('.wa6-t').textContent=w6; } WA6.tabIndex=dn6?0:-1; }")
d = rep(d, "function drawTransport(x,t,o){", "var WA6=null;\nfunction drawTransport(x,t,o){")
d = rep(d, "   f=x.k==='out'?1:(o+fr)/(O.out+1); }", "   f=x.k==='out'?1:x.k==='vd'?fr:x.k==='ti'?0:(o+fr)/(O.out+1); }   /* 6.68: a step's bar fills over its page */")

# ------------------------------------------------------------------ the bar
d = rep(d, " var nb=$('#nb'), nn=$('#nn'), np=$('#np'), nc=$('#nc'), NF=$('#nn .nf'), kk=typeof kick==='function'?kick:function(){};",
        " var nb=$('#nb'), nn=$('#nn'), np=$('#np'), nc=$('#nc'), NF=$('#nn .nf'), kk=typeof kick==='function'?kick:function(){};\n"
        " WA6=D.createElement('button'); WA6.type='button'; WA6.className='wa6'; WA6.tabIndex=-1; WA6.innerHTML='<span class=\"op-i\">'+svg(REPLAY)+'</span><span class=\"wa6-t\"></span>'; PGE.appendChild(WA6);   /* 6.68 */\n"
        " WA6.addEventListener('click',function(){ unlockAll(); watchAgain(); });")
d = rep(d, "  if(x.k==='vd') return P.tasks.map(function(X){ return X.tm.n0+.3; }).concat([VL+P.total]);   // each task typed and highlighted; the video's end",
        "  if(x.k==='vd') return P.tasks.map(function(X){ return X.tm.n0+.3; }).concat([VL+P.total+.6]);   // each task typed and highlighted; the step's end (Watch again showing)")
d = rep(d, "  if(x.k==='vd'){ var P=PARTS[x.p]; return pr(S.t,VL+P.total,x.d); } return 0; }",
        "  if(x.k==='vd'){ var P=PARTS[x.p]; return pr(S.t,VL+P.total+.8,x.d); } return 0; }   /* 6.68: Next fills only after the step */")
d = rep(d, " function opening(){ if(S.resume>0){ cont(); return; } unlock(0); go(bi('ti',0),0,true); kick(); }",
        " function opening(){ if(S.resume>0){ cont(); return; } unlockAll(); go(bi('ti',0),0,true); kick(); }")
d = rep(d, " function NEXT(){ var x=cur(); setPlay(true);\n  if(x.k==='ag'){ opening(); return; }\n  if(x.k==='end'){ fwd(); return; }\n",
        " function NEXT(){ var x=cur(); setPlay(true); unlockAll();\n  if(x.k==='ag'){ opening(); return; }\n  if(x.k==='end'){ fwd(); return; }\n"
        "  if(x.k==='vd'&&S.t<VL-.4){ go(S.b,VL-.3,true); kk(); return; }   /* 6.68: on a step's card, Next starts the step */\n")
d = rep(d, " function BACK(){ var x=cur();\n  if(x.k==='ag'){ setPlay(false); tell({act:'close'}); return; }\n",
        " function BACK(){ var x=cur();\n  if(x.k==='ag'){ setPlay(false); tell({act:'close'}); return; }\n  unlockAll();\n")
d = rep(d, " np.addEventListener('click',function(){ var x=cur(); if(x.k==='ag'&&!S.rel){ opening(); return; } setPlay(!S.play); if(S.play) kk(); });",
        " np.addEventListener('click',function(){ var x=cur(); if(x.k==='ag'&&!S.rel){ opening(); return; } unlockAll(); setPlay(!S.play); if(S.play) kk(); });")

# ------------------------------------------------------------------ the last screen: a full-width way to help
d = rep(d, "<a class=\"go sign\" href=\"'+esc(AG.sign[1])+'\">'+esc(AG.sign[0])+svg(ARR)+'</a></div>'+",
        "<a class=\"go sign\" href=\"'+esc(AG.sign[1])+'\">'+esc(AG.sign[0])+svg(ARR)+'</a><a class=\"go help6\" href=\"'+esc(AG.help[1])+'\">Still can’t sign in? Get help'+svg(ARR)+'</a></div>'+")

d = rep(d, '</head>', CSS + '</head>')
out = put(src, 'hsi-doc', d)
# the guide's own opener reads the saved place too (to choose Welcome back): it must read the new kind
out = rep(out, "localStorage.getItem('gmey-how-to-sign-in')||'null'); return x&&x.v===1?x:null;", "localStorage.getItem('gmey-how-to-sign-in')||'null'); return x&&x.v===3?x:null;")
# ------------------------------------------------------------------ Search reads the presentations' words again
m = re.search(r'var PRESW=(\[.*?\]);\n', out, re.S); assert m
PRESW = entries(out)
out = out[:m.start(1)] + json.dumps(PRESW, ensure_ascii=False).replace('</', '<\\/') + out[m.end(1):]

# ------------------------------------------------------------------ revision history: a row for the mock-up; earlier rows keep their numbers
rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[:2] == ['6.65', '6.63'], rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">6·65</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">21 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6·65): How to sign in on one calm page design. Each step says what is coming, plays, '
       'then offers Watch again and moves on by itself</span></span></div></li>')
out = out[:a] + ROW + out[a:]
n = out.count(OLD); out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace('6·65', OLD)
for o in ('preview/mockup-%s.html' % V, 'releases/GM_Early_Years_App_iPhone_v%s.html' % V):
    open(o, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB', len(PRESW), 'search entries')
