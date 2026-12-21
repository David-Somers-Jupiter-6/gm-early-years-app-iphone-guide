#!/usr/bin/env python3
"""6.66 mock-up (from mock-up 6.65). David's proposals 2 and 3 (21 Dec 2026): How to sign in is a guided demonstration.
It asks nothing; diagnostic questions belong to Troubleshooting. Only `#hsi-doc` changes.

What a carer sees
1. Seven steps and no questions. The seven question screens are out of the flow (16 stops become 9).
2. Each step waits when its video ends, on the video's last frame (block `wt:true`; `h0` = 0.6 s after the end;
   `html.hold6`): the small line in the title reads "Do it on your phone", the line above the bar reads
   "Then tap Next." (right, over Next) and Next gets the yellow ring (`#pg.up`, `html.cue`, as on the opening). Before, the video moved on by itself
   after 1.7 s and the question was what waited.
3. Watch again is the middle button of the bar once the video has ended (`#np.re`, the circular arrow).
4. Every step has one quiet link in the same place, **Something went wrong** (`button.sww` in `#pg`, at the left
   of the line above the bar, shown while the step waits; the same words as the home screen's choice). The step
   screens have no free room for it while the video plays (measured: the instructions fill their column). It opens that step's "What happened?" choices, the words agreed for 6.63:
   the step's `q` block, reached only this way, always shown answered (`go()` presets `S.ans`), headed
   "Something went wrong" / "Let's sort this out", with **Back to the step** (`again()` -> the video's end).
5. The last screen asks nothing either: "How did it go?" with **I'm signed in** (-> the "You're signed in" screen,
   as before) and **Something went wrong** (-> Troubleshooting, `#s4`). `#ag.ask`, `.ag-e.e3`; Next is hidden there
   (`html.cl-ask`). The "Your results" list of answers is gone: there are no answers.
6. The opening's third point: "If a step doesn't work, tap [Something went wrong]."

Fault found and fixed here for How to sign in (it is on the trial and on live): when step 1's video ended the guide never
moved on by itself (steps 2 to 7 did). See the comment at `V.ended` below.

Under the bonnet: `partStops()` leaves the `q` blocks out (Next and Back never land on one); Next unlocks the next
step's video in the tap (iPhone rule); the page going to the background no longer pauses a step that is waiting;
the place is saved when a step starts waiting (`h:1`), so Welcome back carries on from the end of that step.
Not changed: the step screens' layout and the video's size (measured), Check your NHS login, How to install the App,
Before you sign in, every fixed page. Search reads the words again.
Check: scripts/check_demonstration.py URL   (fails on 6.65)
Writes preview/mockup-6.66.html and releases/GM_Early_Years_App_iPhone_v6.66.html. Trial (6.62) and live (6.22) untouched.
usage: python3 scripts/make666.py releases/GM_Early_Years_App_iPhone_v6.65.html"""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from search_words import entries
OLD, V = '6.65', '6.66'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:80], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)

CSS = r'''<style>/* 6.66 mock-up: How to sign in as a demonstration */
/* the link on every step, when the step is waiting: at the left of the line above the bar; "Then tap Next." sits at the right, above Next */
.sww{display:none;position:absolute;left:0;top:-6px;z-index:3;align-items:center;height:28px;padding:0 12px;border:0;border-radius:999px;
 background:rgba(255,255,255,.1);color:#fff;font:600 14px/1 "Source Sans 3",system-ui,sans-serif;white-space:nowrap;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.38);-webkit-tap-highlight-color:transparent;cursor:pointer}
.sww::after{content:'';position:absolute;inset:-8px -6px}
html.hold6 .sww{display:flex}
html.hold6 #tp #pg.up>.pg-t{text-align:right}
.sww:active{background:rgba(255,255,255,.2)}
html[data-skin="pro"] .sww{background:#fff;color:#0E6185;box-shadow:0 2px 6px rgba(15,42,61,.10),inset 0 0 0 1.5px rgba(14,97,133,.42)}
html[data-skin="pro"] .sww:active{background:#EEF4F8}
html.kb .sww:focus-visible{outline:3px solid #FFD84D;outline-offset:3px}
/* Watch again: the middle button once the video has ended */
#nv .np .i-re{display:none;fill:none;stroke:currentColor;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
#nv .np.re .i-pa,#nv .np.re .i-pl{display:none}
#nv .np.re .i-re{display:block}
/* the last screen: two choices, no list */
#ag.ask .ag-l,#ag.ask .ag-p,#ag.ask .ag-b>*:not(.e3),#ag:not(.ask) .ag-e.e3{display:none}
.ag-e.e3{flex-direction:column;align-items:stretch;gap:12px;justify-self:stretch}
.ag-e.e3 .go{justify-content:center;font-size:17px}
.ag-e.e3 .go svg{fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
.go.yes{background:var(--ok);color:#06160E}
html[data-skin="pro"] .go.yes{background:#36C891;color:#06160E;box-shadow:0 6px 18px rgba(30,122,70,.25)}
html.cl-ask #nv #nn{visibility:hidden}
</style>'''

d = get(src, 'hsi-doc')

# ------------------------------------------------------------------ words
d = rep(d, "['ask','After each step, we’ll ask [if it worked]. If not, we’ll show you what to do.'],",
        "['ask','If a step doesn’t work, tap [Something went wrong].'],")
d = rep(d, "sub:{back:'Welcome back',res:'Your results'}};", "sub:{back:'Welcome back',res:'Your results',end:'That’s every step'}};")
d = rep(d, "issue:{h:'Let’s sort this out',p:'Tap Get help next to the step that didn’t work.'},", "issue:{h:'How did it go?',p:''},")
d = rep(d, "todo:{h:'Nearly there',p:'Tap Answer next to any step you skipped.'}},", "todo:{h:'How did it go?',p:''}},")
qs = re.findall(r"qs:\[\{q:'([^']*)',", d); assert len(qs) == 7, qs
d = re.sub(r"qs:\[\{q:'([^']*)',", lambda m: "qs:[{q:'Let’s sort this out',was:'%s'," % m.group(1), d)       # `was` = the question it used to ask
d = rep(d, "['again','Change answer'],['carry']]}", "['again','Back to the step']]}", 7)
d = rep(d, "<div class=\"qk\">'+svg(PHONE)+'<span>Do it on your phone</span></div>",
        "<div class=\"qk\">'+svg('<circle cx=\"12\" cy=\"12\" r=\"9\"/>'+INFO)+'<span>Something went wrong</span></div>")

# ------------------------------------------------------------------ each step waits at the end of its video
d = rep(d, "B.push({k:'vd',p:p,d:VL+P.total+HOLD});", "B.push({k:'vd',p:p,d:VL+P.total+HOLD,wt:true,h0:VL+P.total+.6});   /* 6.66: wt = waits for Next; h0 = when it says Your turn */")
d = rep(d, " S.t+=dt; dirty=true; if(S.t>=x.d) next(true); return true;\n}",
        " if(x.wt&&tv>=tot){   /* 6.66: the video has ended: stay on its last frame and wait for Next */\n"
        "  try{ if(!V.paused&&!V.ended) V.pause(); var vend=(isFinite(V.duration)&&V.duration>0?V.duration:tot)-.05; if(V.readyState>=1&&!V.ended&&V.currentTime<vend-.3) V.currentTime=vend; }catch(e){}\n"
        "  if(S.t+dt>=x.d-.05){ if(S.t<x.d-.05){S.t=x.d-.05;dirty=true} if(!S.hs){ S.hs=1; save(); live.textContent='Your turn. Do it on your phone, then tap Next.'; } return true; } }\n"
        " S.t+=dt; dirty=true; if(S.t>=x.d) next(true); return true;\n}")
# found while building (it is on trial 6.62 and live 6.22 too): step 1 never moved on when its video ended. Its length is 16.0 s, and
# in the script's arithmetic (0.4 + 16.0) - 0.4 is a hair under 16.0, so "the video has ended" kept setting the clock to the same moment.
d = rep(d, "if(V.ended){ S.t=VL+tot; dirty=true; return true; }", "if(V.ended){ S.t=VL+tot+.002; dirty=true; return true; }   /* 6.66: a hair past the end, so the clock can go on (step 1 stuck here) */")
d = rep(d, ",end:x.k==='end'})); }catch(e){} }", ",end:x.k==='end',h:(x.k==='vd'&&S.t>=VL+PARTS[x.p].total)?1:0})); }catch(e){} }")
d = rep(d, "else { S.resume=sv.b; go(0,0,false); } }", "else { S.resume=sv.b; S.rh=sv.h?1:0; go(0,0,false); } }")
d = rep(d, "function cont(){ var b=resumeAt(); S.resume=-1; go(b,startT(b),true); kick(); }",
        "function cont(){ var sb=B[S.resume], hb=sb&&((sb.k==='vd'&&S.rh)||sb.k==='q')?bi('vd',sb.p):-1, b=resumeAt(); S.resume=-1; S.rh=0;\n"
        " if(hb>=0){ go(hb,B[hb].h0,true); return; }   /* 6.66: you were at the end of that step: carry on from there */\n"
        " go(b,startT(b),true); kick(); }")
d = rep(d, "if(x.k==='q') return S.resume;", "if(x.k==='q') return bi('ti',x.p);")
d = rep(d, "if(D.hidden&&cur().k!=='ag'&&cur().k!=='q') setPlay(false)",
        "if(D.hidden&&cur().k!=='ag'&&cur().k!=='q'&&!(cur().k==='vd'&&cur().wt&&S.t>=cur().h0)) setPlay(false)   /* 6.66: a step that is waiting stays as it is while you do it on your phone */")

# ------------------------------------------------------------------ the question blocks are reached only by the link, and always show their choices
d = rep(d, " announce(); save(); dirty=true;\n}",
        " S.hs=0;\n if(x.k==='q'){ var Qg=PARTS[x.p].qs[x.i], og=-1; Qg.o.forEach(function(o,i){ if(og<0&&!o.act&&Qg.r[o.r].k!=='ok') og=i; });   /* 6.66: the help screen opens already showing its choices */\n"
        "  if(og>=0){ S.ans={o:og,r:Qg.o[og].r,at:.8,from:null}; if(S.t<x.w) S.t=x.w; } }\n"
        " announce(); save(); dirty=true;\n}")
n_again = len(re.findall(r"function again\(\)\{.*?dirty=true \}", d)); assert n_again == 1, n_again
d = re.sub(r"function again\(\)\{.*?dirty=true \}", lambda m: "function again(){ var x=cur(); if(x.k!=='q') return; var vb=bi('vd',x.p); go(vb,B[vb].h0,true); }   /* 6.66: Back to the step */", d, count=1)
d = rep(d, "else if(x.k==='q') s='Do it on your phone. '+PARTS[x.p].qs[x.i].q;", "else if(x.k==='q') s='Something went wrong. '+PARTS[x.p].qs[x.i].q;")
d = rep(d, " var v=e.target.closest('.vpl'); if(v){ setPlay(true); kick(); return; }",
        " if(e.target.closest('.go.yes')){ S.res=PARTS.map(function(P){return P.qs.map(function(){return 'ok'})}); go(B.length-1,0,true); return; }   /* 6.66: I'm signed in */\n"
        " var v=e.target.closest('.vpl'); if(v){ setPlay(true); kick(); return; }")

# ------------------------------------------------------------------ drawing: Your turn, the line above the bar, the bar's fill
d = rep(d, "<span>Step '+(p+1)+' of '+NP+'</span><span>Your turn</span>", "<span>Step '+(p+1)+' of '+NP+'</span><span>Do it on your phone</span>")
d = rep(d, " if(o===O.q0){from=0;to=1;ce=ez(pr(t,.15,.6))} else if(o>O.q0) to=1;",
        " if(o===O.vd&&x.wt&&t>=x.h0){from=0;to=1;ce=ez(pr(t,x.h0,x.h0+.45))}   /* 6.66: Do it on your phone, once the video has ended */")
d = rep(d, " if(PGE._u!==intro){ PGE._u=intro; PGE.classList.toggle('up',intro); }",
        " var hold=x.k==='vd'&&!!x.wt&&t>=x.h0, ask6=x.k==='end'&&overall()!=='ready';   /* 6.66 */\n"
        " if(PGE._u!==(intro||hold)){ PGE._u=intro||hold; PGE.classList.toggle('up',intro||hold); }\n"
        " if(PGE._a!==ask6){ PGE._a=ask6; D.documentElement.classList.toggle('cl-ask',ask6); }\n"
        " if(PGE._h!==hold){ PGE._h=hold; D.documentElement.classList.toggle('hold6',hold); }")
d = rep(d, " var cue=intro&&t>=x.w-.05; if(PGE._c!==cue){ PGE._c=cue; D.documentElement.classList.toggle('cue',cue); }",
        " var cue=(intro&&t>=x.w-.05)||hold; if(PGE._c!==cue){ PGE._c=cue; D.documentElement.classList.toggle('cue',cue); }")
d = rep(d, " if(intro) lab=PRE.go;", " if(intro) lab=PRE.go;\n else if(hold) lab='Then tap <b>Next</b>.';")
d = rep(d, " else if(x.k==='end') lab='<b>Results</b>'+esc(AG.res[overall()].h);", " else if(x.k==='end') lab=(ask6?'<b>'+NP+' steps</b>':'<b>Results</b>')+esc(AG.res[overall()].h);")
d = rep(d, "   f=x.k==='out'?1:(o+fr)/(O.out+1); }", "   f=x.k==='q'?1:Math.min(1,(o+fr)/2); }   /* 6.66: a step is its title and its video */")
d = rep(d, "if(x.k==='vd'){ var P=PARTS[x.p]; return pr(S.t,VL+P.total,x.d); } return 0; }", "if(x.k==='vd'){ if(x.wt) return 0; var P=PARTS[x.p]; return pr(S.t,VL+P.total,x.d); } return 0; }")

# ------------------------------------------------------------------ the bar: Next and Back skip the question blocks; Watch again in the middle
d = rep(d, "if(x.k!=='ag'&&x.k!=='end'&&x.p===p){ var a=stopsOf(b);", "if(x.k!=='ag'&&x.k!=='end'&&x.k!=='q'&&x.p===p){ var a=stopsOf(b);")
d = rep(d, "  if(x.k==='end'){ fwd(); return; }", "  if(x.k==='end'){ if(overall()==='ready') fwd(); return; }")
d = rep(d, "  if(x.p<NP-1) go(bi('ti',x.p+1),0,true); else go(B.length-1,0,true); kk(); }",
        "  if(x.p<NP-1){ unlock(x.p+1); go(bi('ti',x.p+1),0,true); } else go(B.length-1,0,true); kk(); }   /* 6.66: the tap on Next lets the next video start by itself */")
d = rep(d, "<span>Pause</span></button><button id=\\\"nc\\\"",
        "<svg class=\\\"i-re\\\" viewBox=\\\"0 0 24 24\\\" aria-hidden=\\\"true\\\">\"+REPLAY+\"</svg><span>Pause</span></button><button id=\\\"nc\\\"")
d = rep(d, " var nb=$('#nb'), nn=$('#nn'), np=$('#np'), nc=$('#nc'), NF=$('#nn .nf'), kk=typeof kick==='function'?kick:function(){};",
        " var nb=$('#nb'), nn=$('#nn'), np=$('#np'), nc=$('#nc'), NF=$('#nn .nf'), kk=typeof kick==='function'?kick:function(){};\n"
        " var sww=D.createElement('button'); sww.type='button'; sww.className='sww'; sww.textContent='Something went wrong'; PGE.appendChild(sww);   /* 6.66: the link, shown while a step waits */\n"
        " sww.addEventListener('click',function(){ var xw=cur(); if(xw.k==='vd'){ var qb6=bi('q',xw.p,0); go(qb6,B[qb6].w,true); } });")
d = rep(d, "np.addEventListener('click',function(){ var x=cur(); if(x.k==='ag'&&!S.rel){ opening(); return; } setPlay(!S.play); if(S.play) kk(); });",
        "np.addEventListener('click',function(){ var x=cur(); if(x.k==='ag'&&!S.rel){ opening(); return; } if(x.k==='vd'&&x.wt&&S.t>=x.h0){ watchAgain(); return; }   /* 6.66 */ setPlay(!S.play); if(S.play) kk(); });")
d = rep(d, "  var sig=S.play?'pa':'pl'; if(sig!==last){ last=sig; np.classList.toggle('pl',!S.play); np.setAttribute('aria-label',S.play?'Pause':'Play'); np.querySelector('span').textContent=S.play?'Pause':'Play'; }",
        "  var re6=x.k==='vd'&&!!x.wt&&S.t>=x.h0, sig=re6?'re':S.play?'pa':'pl'; if(sig!==last){ last=sig; var nl=re6?'Watch again':S.play?'Pause':'Play'; np.classList.toggle('re',re6); np.classList.toggle('pl',!re6&&!S.play); np.setAttribute('aria-label',nl); np.querySelector('span').textContent=nl; }")

# ------------------------------------------------------------------ the last screen: How did it go?
d = rep(d, "'<div class=\"ag-e e1\"><button type=\"button\" class=\"go ri\">'+svg(REPLAY)+'Watch again</button><a class=\"go sign\" href=\"'+esc(AG.sign[1])+'\">'+esc(AG.sign[0])+svg(ARR)+'</a></div>'+",
        "'<div class=\"ag-e e1\"><button type=\"button\" class=\"go ri\">'+svg(REPLAY)+'Watch again</button><a class=\"go sign\" href=\"'+esc(AG.sign[1])+'\">'+esc(AG.sign[0])+svg(ARR)+'</a></div>'+\n"
        " '<div class=\"ag-e e3\"><button type=\"button\" class=\"go yes\">'+svg(TICK)+'I’m signed in</button><a class=\"go wrong\" href=\"'+esc(AG.help[1])+'\">Something went wrong'+svg(ARR)+'</a></div>'+")
d = rep(d, " if(AGE._m!==mode){AGE._m=mode;AGE.el.classList.toggle('res',mode===2)}",
        " if(AGE._m!==mode){AGE._m=mode;AGE.el.classList.toggle('res',mode===2)}\n"
        " var ask6=mode===2&&ov!=='ready'; if(AGE._q!==ask6){AGE._q=ask6;AGE.el.classList.toggle('ask',ask6)} AGE.e3=AGE.e3||AGE.el.querySelector('.ag-e.e3');   /* 6.66 */")
d = rep(d, " var hst=mode===2?PRE.sub.res:PRE.sub.back;", " var hst=mode===2?(ask6?PRE.sub.end:PRE.sub.res):PRE.sub.back;")
d = rep(d, " vis(AGE.e1,mode===2&&e2>.05); fx(AGE.e1,mode===2?e2:0,0,10*(1-e2),1,0);",
        " vis(AGE.e1,mode===2&&!ask6&&e2>.05); fx(AGE.e1,mode===2&&!ask6?e2:0,0,10*(1-e2),1,0);\n"
        " var e6=ask6?ez(pr(t,1.1,1.6)):0; vis(AGE.e3,ask6&&e6>.05); fx(AGE.e3,e6,0,10*(1-e6),1,0);   /* 6.66 */")
d = rep(d, '</head>', CSS + '</head>')
out = put(src, 'hsi-doc', d)

# ------------------------------------------------------------------ Search reads the presentations' words again
m = re.search(r'var PRESW=(\[.*?\]);\n', out, re.S); assert m
PRESW = entries(out)
out = out[:m.start(1)] + json.dumps(PRESW, ensure_ascii=False).replace('</', '<\\/') + out[m.end(1):]

# ------------------------------------------------------------------ revision history: a row for the mock-up; earlier rows keep their numbers
rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[:2] == ['6.65', '6.63'], rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">6·65</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">21 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6·65): How to sign in is a demonstration. It asks nothing: each step waits for Next, '
       'and “Something went wrong” on every step opens the help for that step</span></span></div></li>')
out = out[:a] + ROW + out[a:]
n = out.count(OLD); out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace('6·65', OLD)
for o in ('preview/mockup-%s.html' % V, 'releases/GM_Early_Years_App_iPhone_v%s.html' % V):
    open(o, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB', len(PRESW), 'search entries')
