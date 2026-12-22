#!/usr/bin/env python3
"""6.72 mock-up (from mock-up 6.71, which is also the trial). David: the "Watch again" label on the video is not
noticed, watching again matters, and a step should be able to cycle. Agreed with him: ONE idea, "Repeat".
Only `#hsi-doc` changes:
1. Repeat, always there: `button#rp7` at the right end of the step line, just above Next (in `#tp`, so it is also there
   when the video is made Bigger; not in `#pg`, which is hidden from screen readers). Before a step's video has started
   (its card), it repeats the step just watched, as the card's own button does. On = this step plays again and again until Next (or Repeat again). `S.rep` = that step.
   While on: the button is filled and the step line reads "Repeating · Tap Next to move on"; Next does not fill; the step
   line takes one text size on a phone, so that its longest words fit beside the button (`fitLab7`);
   Next goes straight to the next step. Tapped after the step's video has ended, the step starts again at once.
   (Not squeezed beside Pause: at 375 wide there are 115 px between Back and Next, and Pause must stay in the middle.)
2. Repeat at the moment it is needed: under each "Up next" card (steps 2 to 7) a button "Repeat step n" (`button.rc7`,
   n = the step just watched). It goes back to that step without its card (`S.skip`) and turns Repeat on.
   The "Watch again" label on the video is gone (`.wa7` hidden).
3. So there is time to read the card and tap: the card stays 5 s (VL 3.9 -> 5.4); the wait after a video is 2.5 s
   (HOLD 3.5 -> 2.5). When repeating, a step starts again 2.2 s after its video ends (LOOP7).
4. Each phone has the first picture of its video over the video (`img.p7`) until the video is really playing, so a
   step that starts again dissolves from its last picture to its first (no jump), also in Safari where a video can
   show an old picture while it winds back.
5. `S.h0`: the title's arrival carries on from the change of step wherever the video block is entered.
Check: scripts/check_demo_672.py URL   (414x715, 414x848 and David's own 375x676)
Writes preview/mockup-6.72.html and releases/GM_Early_Years_App_iPhone_v6.72.html. The trial (6.71) and live (6.22) untouched.
usage: python3 scripts/make672.py releases/GM_Early_Years_App_iPhone_v6.71.html"""
import json, re, sys
OLD, V = '6.71', '6.72'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)

CSS = """<style>/* 6.72 mock-up: Repeat */
.wa7{display:none!important}
/* the first picture of the step's video, over the video until it is really playing */
.phn .p7{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;border-radius:9% / 4.2%;pointer-events:none;opacity:0}
/* Repeat, always there: at the right end of the step line, just above Next */
#tp{position:relative}
#tp>.rp7{position:absolute;right:var(--pad);top:-11px;z-index:3;display:none;align-items:center;gap:6px;height:32px;padding:0 13px 0 10px;border:0;border-radius:16px;
 background:rgba(255,255,255,.1);color:#fff;font:800 13px/1 Montserrat,sans-serif;white-space:nowrap;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.36);
 cursor:pointer;-webkit-tap-highlight-color:transparent;transition:background-color .2s,color .2s,box-shadow .2s,transform .12s}
#tp>.rp7::before{content:'';position:absolute;left:-6px;right:-2px;top:-7px;bottom:-5px}   /* a 44 px place to tap */
html.rp7s #tp>.rp7{display:inline-flex}
#tp>.rp7 svg{flex:none;width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round}
#tp>.rp7:active{transform:scale(.95)}
#tp>.rp7.on{background:#fff;color:#0B1824;box-shadow:0 5px 16px rgba(0,0,0,.32)}
html[data-skin="pro"] #tp>.rp7{background:#fff;color:#0E6185;box-shadow:inset 0 0 0 1.5px rgba(14,97,133,.4),0 2px 8px rgba(15,42,61,.08)}
html[data-skin="pro"] #tp>.rp7.on{background:linear-gradient(180deg,#1A86AB,#0E6185);color:#fff;box-shadow:0 4px 14px rgba(14,97,133,.34)}
html.kb #tp>.rp7:focus-visible{outline:3px solid #FFD84D;outline-offset:3px}
html.rp7s #pg>.pg-t{max-width:calc(100% - 104px)}
/* Repeat, when it is needed: under the Up next card */
.in6 .rc7{display:flex;align-items:center;justify-content:center;gap:8px;width:100%;min-height:48px;margin-top:12px;padding:7px 10px;border:0;border-radius:16px;text-align:left;
 background:rgba(255,255,255,.1);color:#fff;font:700 16.5px/1.15 "Source Sans 3",system-ui,sans-serif;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.34);
 cursor:pointer;-webkit-tap-highlight-color:transparent;transition:transform .12s}
.in6 .rc7 svg{flex:none;width:19px;height:19px;fill:none;stroke:currentColor;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
.in6 .rc7:active{transform:scale(.97)}
html[data-skin="pro"] .in6 .rc7{background:#fff;color:#0E6185;box-shadow:inset 0 0 0 1.5px rgba(14,97,133,.4),0 3px 10px rgba(15,42,61,.08)}
html.kb .in6 .rc7:focus-visible{outline:3px solid #FFD84D;outline-offset:3px}
</style>"""

d = get(src, 'hsi-doc')
# ---- 1. timings
d = rep(d, "var CPS=30, VL=3.9, HOLD=3.5, TI7=.55, B=[{k:'ag',w:1.6,d:2.7}];", "var CPS=30, VL=5.4, HOLD=2.5, TI7=.55, LOOP7=2.2, B=[{k:'ag',w:1.6,d:2.7}];   /* 6.72: the card 5 s (time to read it and tap Repeat), 2.5 s after a video; repeating: 2.2 s, then again */")
# ---- 2. the page: the first picture over each video; the Repeat button under each card
d = rep(d, "aria-label=\"Video of step '+(p+1)+': '+esc(P.title)+'\"></video>'+\n",
        "aria-label=\"Video of step '+(p+1)+': '+esc(P.title)+'\"></video>'+\n  '<img class=\"p7\" alt=\"\" aria-hidden=\"true\" src=\"'+CLIPS+P.vid+'.jpg?v='+VERSION+'\">'+\n")
d = rep(d, "'<span class=\"up-b\" aria-hidden=\"true\"><i></i></span><span class=\"up-s\">Starts in a moment</span></div></div><ol class=\"tsk\">';",
        "'<span class=\"up-b\" aria-hidden=\"true\"><i></i></span><span class=\"up-s\">Starts in a moment</span></div>'+\n"
        "  (p>0?'<button type=\"button\" class=\"rc7\" tabindex=\"-1\" data-rp=\"'+(p-1)+'\">'+svg(REPEAT7)+'<span>Repeat step&nbsp;'+p+'</span></button>':'')+'</div><ol class=\"tsk\">';   /* 6.72 */")
d = rep(d, "REPLAY='<path d=\"M5 12a7 7 0 1 0 2.2-5.1M5 4.5v3.8h3.8\"/>',", "REPLAY='<path d=\"M5 12a7 7 0 1 0 2.2-5.1M5 4.5v3.8h3.8\"/>', REPEAT7='<path d=\"M16.5 2.8 20 6.3l-3.5 3.5\"/><path d=\"M4 11.2V9.8a3.5 3.5 0 0 1 3.5-3.5H20\"/><path d=\"M7.5 21.2 4 17.7l3.5-3.5\"/><path d=\"M20 12.8v1.4a3.5 3.5 0 0 1-3.5 3.5H4\"/>',")
d = rep(d, "vpl:$('.vpl',el),wa7:$('.wa7',el),", "vpl:$('.vpl',el),wa7:$('.wa7',el),cv7:$('.p7',el),rc7:$('.rc7',el),")
# ---- 3. state
d = rep(d, "tried:{},ret:9,res:blankRes(),resume:-1},dirty=true;", "tried:{},ret:9,res:blankRes(),resume:-1,rep:-1,skip:-1,h0:-99},dirty=true;   /* 6.72: rep = the step that repeats; skip = a step to start without its card; h0 = when its video block was entered from the change of step */")
d = rep(d, " var nb5=Math.max(0,Math.min(B.length-1,b)); S.pv=", " var nb5=Math.max(0,Math.min(B.length-1,b)), fromTi7=B[S.b].k==='ti'&&nb5===S.b+1; S.pv=")
d = rep(d, " if(play!=null) S.play=play;\n var x=cur(); GL.forEach(",
        " if(play!=null) S.play=play;\n var x=cur();\n"
        " if(x.k==='ag'||x.k==='end'||x.p!==S.rep) S.rep=-1; if(x.k==='ag'||x.k==='end'||x.p!==S.skip) S.skip=-1; S.h0=(x.k==='vd'&&fromTi7)?S.t:-99;   /* 6.72: Repeat belongs to its step */\n"
        " GL.forEach(")
d = rep(d, "function next(flow){ if(S.b<B.length-1) go(S.b+1,flow?0:startT(S.b+1),true) }",
        "function next(flow){ if(S.b<B.length-1){ var n7=S.b+1, sk7=!!flow&&B[n7].k==='vd'&&S.skip===B[n7].p; go(n7,sk7?VL-.3:(flow?0:startT(n7)),true); if(sk7) S.skip=-1; } }   /* 6.72: a step asked for again starts without its card */")
d = rep(d, "function watchAgain(){ var x=cur(); go(bi('vd',x.p),startT(bi('vd',x.p)),true); kick(); }",
        "function watchAgain(){ var x=cur(); go(bi('vd',x.p),startT(bi('vd',x.p)),true); kick(); }\n"
        "/* 6.72: Repeat. The step plays again and again until Next (or Repeat again) */\n"
        "function sayRep(s){ try{ live.textContent=s; }catch(e){} }\n"
        "function toggleRep(){ var x=cur(); if(x.k!=='vd'&&x.k!=='ti') return; unlockAll();\n"
        " if(S.rep===x.p){ S.rep=-1; dirty=true; sayRep('Repeat is off.'); return; }\n"
        " if(x.p>0&&(x.k==='ti'||S.t<VL-.4)){ repeatStep(x.p-1); return; }   // before this step has started: the step just watched\n"
        " S.rep=x.p; dirty=true; sayRep('Repeat is on. Step '+(x.p+1)+' will play again and again. Tap Next to move on.');\n"
        " if(x.k==='vd'){ var E7=VL+PARTS[x.p].total; if(S.t>=E7){ S.t=E7+LOOP7-.45; setPlay(true); } } }   // the step has ended: it starts again now\n"
        "function repeatStep(q){ if(!(q>=0&&q<NP)) return; unlockAll(); go(bi('ti',q),0,true); S.rep=q; S.skip=q; dirty=true; kick(); sayRep('Repeating step '+(q+1)+'. Tap Next to move on.'); }")
# ---- 4. the videos: a step that repeats starts again; an ended video is only at its end
d = rep(d, "  if(V.ended){ S.t=VL+tot+.002; dirty=true; return true; }", "  if(V.ended&&V.currentTime>tot-.6){ S.t=VL+tot+.002; dirty=true; return true; }")
d = rep(d, " S.t+=dt; dirty=true; if(S.t>=x.d) next(true); return true;\n}\n\nvar AUTO=3.5,",
        " S.t+=dt; dirty=true;\n"
        " if(S.rep===x.p){ if(S.t>=VL+tot+LOOP7){ go(S.b,VL-.3,true); kick(); } return true; }   /* 6.72: Repeat: the step plays again */\n"
        " if(S.t>=x.d) next(true); return true;\n}\n\nvar AUTO=3.5,")
# ---- 5. drawing a step
d = rep(d, "h7=RM?99:o===0?t:o===1?TI7+t:99,", "h7=RM?99:o===0?t:o===1?(S.h0>-50?TI7+t-S.h0:99):99,")
d = rep(d, "  if(P.phn._x7!==x7){ P.phn._x7=x7; P.phn.classList.toggle('x7',x7); P.vd.classList.toggle('x7v',x7); }\n",
        "  if(P.phn._x7!==x7){ P.phn._x7=x7; P.phn.classList.toggle('x7',x7); P.vd.classList.toggle('x7v',x7); }\n"
        "  /* 6.72: the video's first picture covers it until it is really playing; a step that repeats dissolves back to it */\n"
        "  var V7=VIDS[P.p], E7=VL+PARTS[P.p].total, lp7=(lv<0&&o===O.vd&&S.rep===P.p)?ez(pr(lt,E7+LOOP7-.45,E7+LOOP7-.08)):0;\n"
        "  var cov7=lv>=0?(o===0||(o===O.vd&&lt<VL)):(o===0||(o===O.vd&&(lt<VL||(lt<VL+.7&&(V7.seeking||V7.currentTime<.06||V7.currentTime>1.5)))));\n"
        "  op(P.cv7,cov7?1:lp7);\n")
d = rep(d, "   var lo7=lv>=0?ez(pr(lv,i*.05,.28+i*.05)):0; fx(r.li,nin*(1-lo7),0,10*(1-nin)-8*lo7,1,0);",
        "   var lo7=lv>=0?ez(pr(lv,i*.05,.28+i*.05)):lp7; fx(r.li,nin*(1-lo7),0,10*(1-nin)-8*lo7,1,0);")
d = rep(d, "cv=ci*(1-co)*(lv>=0?1-ez(pr(lv,0,.25)):1);", "cv=ci*(1-co)*(lv>=0?1-ez(pr(lv,0,.25)):1); if(P.rc7){ var on7=cv>.5&&lv<0; if(P.rc7._on!==on7){ P.rc7._on=on7; P.rc7.tabIndex=on7?0:-1; } }")
# ---- 6. the bar
d = rep(d, " else lab='<b>Step '+(p+1)+' of '+NP+'</b>'+esc(PARTS[p].title);\n", " else lab=S.rep===p?'<b>Repeating</b>Tap Next to move on':'<b>Step '+(p+1)+' of '+NP+'</b>'+esc(PARTS[p].title);   /* 6.72 */\n")
d = rep(d, " if(WA6&&p>=0){ var w6='Watch step '+(p+1)+' again';",
        " var sh7=x.k==='vd'||x.k==='ti', rp7=sh7&&S.rep===p; if(R6._r7!==sh7){ R6._r7=sh7; R6.classList.toggle('rp7s',sh7); }   /* 6.72: Repeat shows on the steps */\n"
        " if(RP7&&RP7._on!==rp7){ RP7._on=rp7; RP7.classList.toggle('on',rp7); RP7.setAttribute('aria-pressed',rp7?'true':'false'); }\n"
        " if(RP7&&sh7){ var q7=(!rp7&&p>0&&(x.k==='ti'||t<VL-.4))?p-1:p, a7=rp7?'Repeat is on. Tap to turn it off':'Repeat step '+(q7+1); if(RP7._a!==a7){ RP7._a=a7; RP7.setAttribute('aria-label',a7); } }\n"
        " if(WA6&&p>=0){ var w6='Watch step '+(p+1)+' again';")
d = rep(d, "var WA6=null;\nfunction drawTransport(x,t,o){", "var WA6=null, RP7=null;\nfunction drawTransport(x,t,o){")
d = rep(d, " var w7=e.target.closest('.wa7'); if(w7){ unlockAll(); watchAgain(); return; }",
        " var r7=e.target.closest('.rc7'); if(r7){ repeatStep(+r7.getAttribute('data-rp')); return; }   /* 6.72 */\n var w7=e.target.closest('.wa7'); if(w7){ unlockAll(); watchAgain(); return; }")
d = rep(d, " WA6.addEventListener('click',function(){ unlockAll(); watchAgain(); });\n",
        " WA6.addEventListener('click',function(){ unlockAll(); watchAgain(); });\n"
        " RP7=D.createElement('button'); RP7.type='button'; RP7.id='rp7'; RP7.className='rp7'; RP7.setAttribute('aria-pressed','false'); RP7.setAttribute('aria-label','Repeat this step');\n"
        " RP7.innerHTML=svg(REPEAT7)+'<span>Repeat</span>'; tp.insertBefore(RP7,$('#nv')); RP7.addEventListener('click',toggleRep);   /* 6.72 */\n"
        " function fitLab7(){ var m=D.createElement('span'), w=0; m.className='pg-t'; m.style.cssText='position:absolute;left:0;top:0;display:inline-block;max-width:none;overflow:visible;visibility:hidden;font-size:13px';   /* the step line: one size, so its longest words fit beside Repeat */\n"
        "  PGE.appendChild(m); PARTS.forEach(function(P,p){ m.innerHTML='<b>Step '+(p+1)+' of '+NP+'</b>'+esc(P.title); w=Math.max(w,m.getBoundingClientRect().width); });\n"
        "  m.innerHTML='<b>Repeating</b>Tap Next to move on'; w=Math.max(w,m.getBoundingClientRect().width); PGE.removeChild(m);\n"
        "  var av=PGE.clientWidth-108; PGT.style.fontSize=(w>av&&av>0?Math.max(11,Math.floor(130*av/w)/10):13)+'px'; }\n"
        " fitLab7(); window.addEventListener('resize',fitLab7); if(D.fonts&&D.fonts.ready) D.fonts.ready.then(fitLab7);\n")
d = rep(d, "  if(x.k==='vd'){ var P=PARTS[x.p]; return pr(S.t,VL+P.total+.8,x.d); } return 0; }", "  if(x.k==='vd'){ if(S.rep===x.p) return 0; var P=PARTS[x.p]; return pr(S.t,VL+P.total+.8,x.d); } return 0; }")
d = rep(d, "  if(x.k==='vd'&&S.t<VL-.4){ go(S.b,VL-.3,true); kk(); return; }   /* 6.71: on a step's card, Next starts the step */\n",
        "  if(x.k==='vd'&&S.t<VL-.4){ go(S.b,VL-.3,true); kk(); return; }   /* 6.71: on a step's card, Next starts the step */\n"
        "  if((x.k==='vd'||x.k==='ti')&&S.rep===x.p){ if(x.p<NP-1) go(bi('ti',x.p+1),0,true); else go(B.length-1,0,true); kk(); return; }   /* 6.72: repeating: Next moves on to the next step */\n")
d = rep(d, " window.PRES&&(PRES.next=NEXT,PRES.back=BACK);", " window.PRES&&(PRES.next=NEXT,PRES.back=BACK,PRES.HOLD=HOLD,PRES.LOOP=LOOP7,PRES.total=function(p){return PARTS[p].total});   /* 6.72: for the checks */")
d = rep(d, '</head>', CSS + '</head>')
out = put(src, 'hsi-doc', d)

rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[:2] == ['6.71', '6.70'], rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">6·71</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">22 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6·71): Repeat in How to sign in. A Repeat button above Next plays a step again and again until Next; '
       'a Repeat step button under each Up next card</span></span></div></li>')
out = out[:a] + ROW + out[a:]
n = out.count(OLD); out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace('6·71', OLD)
for o in ('preview/mockup-%s.html' % V, 'releases/GM_Early_Years_App_iPhone_v%s.html' % V):
    open(o, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
