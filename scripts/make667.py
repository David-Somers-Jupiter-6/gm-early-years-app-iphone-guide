#!/usr/bin/env python3
"""6.67 mock-up (from mock-up 6.65; 6.66 is not used). How to sign in as a demonstration that plays through.
David, 21 Dec 2026: 6.66 was a step backwards (it stopped at every step, and its small "Something went wrong" link
looked broken). The carer must be led: when a step ends, say so, and say what comes next. No questions here
(they stay for Troubleshooting). Smooth and polished. Get it right on an iPhone 11 first; other sizes after.
Only `#hsi-doc` changes.

What a carer sees
1. The opening, then seven steps that follow on by themselves. Back, Pause and Next are always there.
2. After each of steps 1 to 6, a hand-over screen (block kind `hv`, 6.5 s, where the question used to be, same layout):
   a green tick and "Step 1 done", the heading "Now for step 2", a card "Up next · 2 · Sign in with NHS login ·
   Starts in a moment" with a bar that fills (paused: "Tap Next to start step 2"), "Watch step 1 again", and on the right the picture of the screen the
   step ended on ("After step 1" + its name). Next fills over the same seconds; then step 2 slides in.
   Pause holds it. Next goes now. Back goes back one instruction, as everywhere.
3. After step 7 the last screen: "That's how to sign in", the seven steps ticked, Watch again and Finish, and one
   full-width button "Still can't sign in? Get help" (Troubleshooting).
4. No question, no "Tap your answer", no Skip, no waiting screen, no small link.

Under the bonnet
- `B`: per step `ti`, `vd`, then `hv` (steps 1 to 6) or `end` (step 7). No `q` blocks. `ord(hv)` = the question's place,
  so the step's own drawing code fades the video out and the card in. The card is `.qc.hv` (kicker `.hv-k`, `.up` card,
  `.op.rp.hv-again`), built in place of the question cards.
- A step is marked seen (`S.res[p]='ok'`) when its hand-over is reached; all seven at the end, so the end is always
  "ready" and Welcome back ticks the steps already seen.
- Next/Back stops: each instruction, then the hand-over (the video's end is no longer a stop of its own).
- Every tap unlocks all seven videos (`unlockAll()`), so each can start by itself on an iPhone.
- The clock passes the end of a video that has ended (`VL+tot+.002`): step 1 (16.0 s) stuck there on the trial and live.
- Saved place: `v:2` (a place saved by the trial or by 6.66 is not read; their blocks are numbered differently).
  The guide's own opener script reads it too (`saved()`), so that one line of the guide changes as well.
Not changed: the step screens (video size and place), Check your NHS login, How to install the App, Before you sign in,
every fixed page. Search still lists the old questions of How to sign in (their words are still in the file).
Check: scripts/check_demo_667.py URL   (iPhone 11 sizes)
Writes preview/mockup-6.67.html and releases/GM_Early_Years_App_iPhone_v6.67.html. Trial (6.62) and live (6.22) untouched.
usage: python3 scripts/make667.py releases/GM_Early_Years_App_iPhone_v6.65.html"""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from search_words import entries
OLD, V = '6.65', '6.67'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)

CSS = r'''<style>/* 6.67 mock-up: How to sign in plays through; a hand-over between steps */
.qk.hv-k{color:var(--ok);gap:9px;font-size:13px;letter-spacing:.15em;margin-bottom:12px}
.hv-tk{flex:none;display:grid;place-items:center;width:24px;height:24px;border-radius:50%;background:var(--ok)}
.qk .hv-tk svg{width:15px;height:15px;stroke:#06160E;stroke-width:3.4}
.hv-tk path{stroke-dasharray:1;stroke-dashoffset:1}
.qc.hv .qq{margin-bottom:calc(var(--qfs,23px)*.62)}
.up{display:flex;flex-direction:column;gap:11px;padding:14px 14px 13px;border-radius:18px;background:rgba(var(--a-rgb),.15);box-shadow:inset 0 0 0 1.5px rgba(var(--a-rgb),.6)}
.up-l{font:800 12px/1 Montserrat,sans-serif;letter-spacing:.17em;text-transform:uppercase;color:var(--a)}
.up-r{display:flex;align-items:center;gap:11px}
.up-n{flex:none;display:grid;place-items:center;width:42px;height:42px;border-radius:50%;background:rgba(var(--a-rgb),.22);box-shadow:inset 0 0 0 2px var(--a);font:800 19px/1 Montserrat,sans-serif}
.up-t{min-width:0;font:700 18px/1.2 Montserrat,sans-serif;text-wrap:balance}
.up-b{display:block;height:6px;border-radius:3px;background:rgba(255,255,255,.16);overflow:hidden}
.up-b i{display:block;height:100%;border-radius:3px;background:var(--a);transform-origin:0 50%;transform:scaleX(0)}
.up-s{font:600 15.5px/1.2 "Source Sans 3",system-ui,sans-serif;color:#DDE6ED}
.qa.qa2:not(.qs-no) .op.hv-again,.op.hv-again{min-height:52px;font-size:17px}
.qs figcaption small{display:block;margin-bottom:5px;font:800 11px/1 Montserrat,sans-serif;letter-spacing:.15em;text-transform:uppercase;color:var(--mute)}
html[data-skin="pro"] .qk.hv-k{color:#146C43}
html[data-skin="pro"] .hv-tk{background:#36C891}
html[data-skin="pro"] .up{background:#fff;color:#0F2A3D;box-shadow:0 6px 18px rgba(15,42,61,.12),inset 0 0 0 2px rgba(var(--a-rgb),.75)}
html[data-skin="pro"] .up-l{color:#4F6170}
html[data-skin="pro"] .up-n{background:rgba(var(--a-rgb),.16);color:#0F2A3D}
html[data-skin="pro"] .up-b{background:rgba(15,42,61,.10)}
html[data-skin="pro"] .up-s{color:#33485A}
html[data-skin="pro"] .qs figcaption small{color:#4F6170}
/* the last screen: a third, full-width button under Watch again and Finish */
#ag .ag-e.e1{flex-wrap:wrap;row-gap:12px}
#ag .ag-e.e1 .go.help6{flex:1 0 100%;justify-content:center;min-height:52px;padding:0 18px;font-size:16.5px;background:rgba(255,255,255,.12);color:#fff;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.3)}
#ag .ag-e.e1 .go.help6 svg{fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
html[data-skin="pro"] #ag .ag-e.e1 .go.help6{background:#fff;color:#0E6185;box-shadow:inset 0 0 0 1.5px rgba(14,97,133,.35)}
</style>'''

d = get(src, 'hsi-doc')

# ------------------------------------------------------------------ words
d = rep(d, "['ask','After each step, we’ll ask [if it worked]. If not, we’ll show you what to do.'],",
        "['auto','Each step [moves on by itself]. Tap [Pause] if you need more time.'],")
d = rep(d, "var PICO={steps:", "var PICO={auto:'<circle cx=\"12\" cy=\"12\" r=\"9\"/><path d=\"M10 8.8v6.4M14 8.8v6.4\"/>',steps:")
d = rep(d, " sub:{back:'Welcome back',res:'Your results'}};", " sub:{back:'Welcome back',res:'All 7 steps'}};")
d = rep(d, " res:{ready:{h:'You’re signed in',p:'Well done. All seven steps worked.'},",
        " res:{ready:{h:'That’s how to sign in',p:'Now do the same on your phone.'},")
# the header's small line stays "Step n of 7" (it used to change to "Your turn" on the question)
d = rep(d, "<span>Step '+(p+1)+' of '+NP+'</span><span>Your turn</span>", "<span>Step '+(p+1)+' of '+NP+'</span><span></span>")
d = rep(d, " if(o===O.q0){from=0;to=1;ce=ez(pr(t,.15,.6))} else if(o>O.q0) to=1;\n", "")

# ------------------------------------------------------------------ the hand-over card, in place of the question cards
d = rep(d, " P.qs.forEach(function(Q,qi){\n  h+='<div class=\"qc\" data-q=\"'+qi+'\">",
        " if(p<NP-1){ var NX=PARTS[p+1], NA=GRP[NX.g].a;   /* 6.67: the hand-over to the next step */\n"
        "  h+='<div class=\"qc hv\" data-q=\"0\"><div class=\"qk hv-k\"><span class=\"hv-tk\">'+svg(TICK)+'</span><span>Step '+(p+1)+' done</span></div>'+\n"
        "   '<h3 class=\"qq\">'+('Now for step '+(p+2)).split(' ').map(function(w){return '<span class=\"w\">'+esc(w)+'</span>'}).join(' ')+'</h3>'+\n"
        "   '<div class=\"qa'+(QSN?' qa2':'')+'\">'+(QSN?'<figure class=\"qs\"><figcaption><small>After step '+(p+1)+'</small>'+esc(QSN)+'</figcaption><div class=\"qs-p\"><img src=\"'+CLIPS+P.vid+'-end.jpg?v='+VERSION+'\" alt=\"Picture of the screen after step '+(p+1)+': '+esc(QSN)+'\" decoding=\"async\"></div></figure>':'')+\n"
        "   '<div class=\"qo\"><div class=\"up\" style=\"--a:'+NA[0]+';--a-rgb:'+NA[1]+'\"><span class=\"up-l\">Up next</span><span class=\"up-r\"><b class=\"up-n\" aria-hidden=\"true\">'+(p+2)+'</b><span class=\"up-t\">'+esc(NX.title)+'</span></span>'+\n"
        "   '<span class=\"up-b\" aria-hidden=\"true\"><i></i></span><span class=\"up-s\">Starts in a moment</span></div>'+\n"
        "   '<button type=\"button\" class=\"op rp hv-again\"><span class=\"op-i\">'+svg(REPLAY)+'</span><span class=\"op-t\">Watch step '+(p+1)+' again</span></button></div></div></div>'; }\n"
        " [].forEach(function(Q,qi){\n  h+='<div class=\"qc\" data-q=\"'+qi+'\">")
d = rep(d, "qo:$('.qo',c),ops:$$('.op',c),", "qo:$('.qo',c),up:$('.up',c),upf:$('.up-b i',c),ups:$('.up-s',c),tkc:$('.hv-tk',c),tkp:$('.hv-tk path',c),figp:$('.qs-p',c),figc:$('.qs figcaption',c),ops:$$('.op',c),")
d = rep(d, "  fx(C.k,ez(pr(lt,0,.35)),0,0,1,0);\n",
        "  fx(C.k,ez(pr(lt,0,.35)),0,0,1,0);\n"
        "  if(C.up){ var u6=ez(pr(lt,.5,1.0)); fx(C.up,u6,0,14*(1-u6),1,0);   /* 6.67: the tick is drawn, the card rises, its bar fills with Next */\n"
        "   fx(C.tkc,ez(pr(lt,0,.3)),0,0,lerp(.5,1,bk(pr(lt,0,.45))),0); sty(C.tkp,'strokeDashoffset',(1-ez(pr(lt,.15,.6))).toFixed(3));\n"
        "   sty(C.upf,'transform','scaleX('+(x.k==='hv'?pr(t,x.c0,x.d):1).toFixed(4)+')');\n"
        "   var s6=x.k==='hv'&&!S.play&&!REC?'Tap Next to start step '+(P.p+2):'Starts in a moment'; if(C.ups._t!==s6){ C.ups._t=s6; C.ups.textContent=s6; }   /* paused: say what to tap */\n"
        "   if(C.figp){ var f6=ez(pr(lt,.05,.55)); fx(C.figc,f6,0,8*(1-f6),1,0); fx(C.figp,f6,0,12*(1-f6),lerp(.96,1,f6),0); } }   /* the picture comes in as the video goes */\n")

# ------------------------------------------------------------------ the running order: ti, vd, then the hand-over (or the last screen)
d = rep(d, " P.qs.forEach(function(Q,qi){ Q.off=qi===0?.75:.4; B.push({k:'q',p:p,i:qi,w:Q.off+1.05+(Q.o.length-1)*.13}); });\n"
           " if(p===NP-1) B.push({k:'end',p:p,w:3.2});",
        " P.qs.forEach(function(Q){ Q.off=.3; });\n"
        " if(p<NP-1) B.push({k:'hv',p:p,i:0,d:6.5,c0:1.5});   /* 6.67: step done, up next; it moves on by itself */\n"
        " else B.push({k:'end',p:p,w:3.2});")
d = rep(d, "function ord(b){ var O=PARTS[b.p].O; return b.k==='ti'?0:b.k==='vd'?1:b.k==='q'?O.q0+b.i:O.out; }",
        "function ord(b){ var O=PARTS[b.p].O; return b.k==='ti'?0:b.k==='vd'?1:b.k==='q'?O.q0+b.i:b.k==='hv'?O.q0:O.out; }")
# the video fades out as the last screen comes (it used to be the question that faded)
d = rep(d, " var vOn=o===O.vd||(o===O.q0&&t<.5);", " var vOn=o===O.vd||((o===O.q0||x.k==='end')&&t<.5);")
d = rep(d, "  var lt=o===O.vd?t:99, gone=o===O.q0?ez(pr(t,0,.45)):0, tv=lt-VL;", "  var lt=o===O.vd?t:99, gone=o===O.q0||x.k==='end'?ez(pr(t,0,.45)):0, tv=lt-VL;")

# ------------------------------------------------------------------ engine
d = rep(d, " var x=cur(); GL.forEach(function(g,k){ g.style.opacity=x.k==='ag'?(k<2?'.5':'0'):(k===x.p?'1':'0'); });",
        " var x=cur(); GL.forEach(function(g,k){ g.style.opacity=x.k==='ag'?(k<2?'.5':'0'):(k===x.p?'1':'0'); });\n"
        " if(x.k==='hv') S.res[x.p]=S.res[x.p].map(function(){return 'ok'});   /* 6.67: this step has been shown */\n"
        " else if(x.k==='end') S.res=PARTS.map(function(P){return P.qs.map(function(){return 'ok'})});")
d = rep(d, "localStorage.setItem(KEY,JSON.stringify({b:S.b,res:S.res,v:1,p:x.k==='ag'?-1:x.k==='out'?Math.min(NP-1,x.p+1):x.p,end:x.k==='end'}));",
        "localStorage.setItem(KEY,JSON.stringify({b:S.b,res:S.res,v:2,p:x.k==='ag'?-1:(x.k==='out'||x.k==='hv')?Math.min(NP-1,x.p+1):x.p,end:x.k==='end'}));")
d = rep(d, "if(d&&d.v===1&&d.res&&d.res.length===NP", "if(d&&d.v===2&&d.res&&d.res.length===NP")
d = rep(d, "if(x.k==='q') return S.resume; if(x.k==='out') return", "if(x.k==='q') return S.resume; if(x.k==='out'||x.k==='hv') return")
d = rep(d, " else if(x.k==='out') s='Step '+(x.p+1)+' done.'; else s=AG.res[overall()].h;",
        " else if(x.k==='hv') s='Step '+(x.p+1)+' done. Up next: step '+(x.p+2)+', '+PARTS[x.p+1].title+'. It starts in a moment.';\n"
        " else if(x.k==='out') s='Step '+(x.p+1)+' done.'; else s=AG.res[overall()].h+'. '+AG.res[overall()].p;")
d = rep(d, "  var pp=x.k==='ag'?(S.resume>0?B[resumeAt()].p:-1):x.k==='out'?Math.min(NP-1,x.p+1):x.p;",
        "  var pp=x.k==='ag'?(S.resume>0?B[resumeAt()].p:-1):(x.k==='out'||x.k==='hv')?Math.min(NP-1,x.p+1):x.p;")
d = rep(d, "function unlock(p){", "function unlockAll(){ for(var p6=0;p6<NP;p6++) unlock(p6); }   /* 6.67: one tap lets every step start by itself (iPhone rule) */\nfunction unlock(p){")
# found while building 6.66 (it is on the trial and live): step 1's video is exactly 16.0 s and (0.4 + 16.0) - 0.4 is a hair under 16.0,
# so "the video has ended" kept setting the clock to the same moment and the step never moved on by itself.
d = rep(d, "if(V.ended){ S.t=VL+tot; dirty=true; return true; }", "if(V.ended){ S.t=VL+tot+.002; dirty=true; return true; }   /* 6.67: a hair past the end, so the clock can go on */")
d = rep(d, "function replay(){ S.res=blankRes(); S.resume=-1; forget(); go(bi('ti',0),0,true); unlock(0); }",
        "function replay(){ S.res=blankRes(); S.resume=-1; forget(); go(bi('ti',0),0,true); unlockAll(); }")
d = rep(d, "function cont(){ var b=resumeAt(); S.resume=-1; go(b,startT(b),true); kick(); }",
        "function cont(){ var b=resumeAt(); S.resume=-1; unlockAll(); go(b,startT(b),true); kick(); }")
d = rep(d, " var b=e.target.closest('.op'); if(b){ var c=b.closest('.qc');",
        " var hb=e.target.closest('.hv-again'); if(hb){ unlockAll(); watchAgain(); return; }   /* 6.67 */\n"
        " var b=e.target.closest('.op'); if(b){ var c=b.closest('.qc');")

# ------------------------------------------------------------------ the line above the bar, and the seven bars
d = rep(d, " else if(x.k==='end') lab='<b>Results</b>'+esc(AG.res[overall()].h);",
        " else if(x.k==='end') lab='<b>All '+NP+' steps</b>'+esc(AG.res[overall()].h);\n"
        " else if(x.k==='hv') lab='<b>Step '+(p+1)+' of '+NP+'</b>Done';")
d = rep(d, "   f=x.k==='out'?1:(o+fr)/(O.out+1); }", "   f=(x.k==='out'||x.k==='hv')?1:x.k==='vd'?fr:x.k==='ti'?0:(o+fr)/(O.out+1); }   /* 6.67: a step's bar fills with its video */")

# ------------------------------------------------------------------ the bar: stops, the countdown on Next, Pause on the hand-over
d = rep(d, "  if(x.k==='vd') return P.tasks.map(function(X){ return X.tm.n0+.3; }).concat([VL+P.total]);   // each task typed and highlighted; the video's end\n"
           "  if(x.k==='q') return [x.w];",
        "  if(x.k==='vd') return P.tasks.map(function(X){ return X.tm.n0+.3; });   // each task typed and highlighted (6.67: then the hand-over)\n"
        "  if(x.k==='hv') return [0];\n"
        "  if(x.k==='q') return [x.w];")
d = rep(d, " function cdown(x){ if(x.k==='out') return pr(S.t,0,x.d);", " function cdown(x){ if(x.k==='hv') return pr(S.t,x.c0,x.d); if(x.k==='vd') return 0; if(x.k==='out') return pr(S.t,0,x.d);")
d = rep(d, " function opening(){ if(S.resume>0){ cont(); return; } unlock(0); go(bi('ti',0),0,true); kick(); }",
        " function opening(){ if(S.resume>0){ cont(); return; } unlockAll(); go(bi('ti',0),0,true); kick(); }")
d = rep(d, " function NEXT(){ var x=cur(); setPlay(true);\n", " function NEXT(){ var x=cur(); setPlay(true); unlockAll();\n")
d = rep(d, " function BACK(){ var x=cur();\n  if(x.k==='ag'){ setPlay(false); tell({act:'close'}); return; }\n",
        " function BACK(){ var x=cur();\n  if(x.k==='ag'){ setPlay(false); tell({act:'close'}); return; }\n  unlockAll();\n")
d = rep(d, " np.addEventListener('click',function(){ var x=cur(); if(x.k==='ag'&&!S.rel){ opening(); return; } setPlay(!S.play); if(S.play) kk(); });",
        " np.addEventListener('click',function(){ var x=cur(); if(x.k==='ag'&&!S.rel){ opening(); return; } unlockAll(); setPlay(!S.play); if(S.play) kk(); });")
d = rep(d, " (function upd(){ var x=cur(), w=x.k==='ti'||x.k==='pt'||x.k==='gx'||x.k==='vd'||x.k==='out';",
        " (function upd(){ var x=cur(), w=x.k==='ti'||x.k==='pt'||x.k==='gx'||x.k==='vd'||x.k==='out'||x.k==='hv';")

# ------------------------------------------------------------------ the last screen: a full-width way to help
d = rep(d, "<a class=\"go sign\" href=\"'+esc(AG.sign[1])+'\">'+esc(AG.sign[0])+svg(ARR)+'</a></div>'+",
        "<a class=\"go sign\" href=\"'+esc(AG.sign[1])+'\">'+esc(AG.sign[0])+svg(ARR)+'</a><a class=\"go help6\" href=\"'+esc(AG.help[1])+'\">Still can’t sign in? Get help'+svg(ARR)+'</a></div>'+")

# ------------------------------------------------------------------ "Tap your answer" and Skip belong to questions only
d = rep(d, "var ask=$$('.qc').some(function(q){", "var ask=$$('.qc:not(.hv)').some(function(q){")

d = rep(d, '</head>', CSS + '</head>')
out = put(src, 'hsi-doc', d)
# the guide's own opener reads the saved place too (to choose Welcome back): it must read the new kind
out = rep(out, "localStorage.getItem('gmey-how-to-sign-in')||'null'); return x&&x.v===1?x:null;", "localStorage.getItem('gmey-how-to-sign-in')||'null'); return x&&x.v===2?x:null;")

# ------------------------------------------------------------------ Search reads the presentations' words again
m = re.search(r'var PRESW=(\[.*?\]);\n', out, re.S); assert m
PRESW = entries(out)
out = out[:m.start(1)] + json.dumps(PRESW, ensure_ascii=False).replace('</', '<\\/') + out[m.end(1):]

# ------------------------------------------------------------------ revision history: a row for the mock-up; earlier rows keep their numbers
rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[:2] == ['6.65', '6.63'], rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">6·65</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">21 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6·65): How to sign in plays through as a demonstration. After each step it says the step is done '
       'and what comes next, then moves on by itself</span></span></div></li>')
out = out[:a] + ROW + out[a:]
n = out.count(OLD); out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace('6·65', OLD)
for o in ('preview/mockup-%s.html' % V, 'releases/GM_Early_Years_App_iPhone_v%s.html' % V):
    open(o, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB', len(PRESW), 'search entries')
