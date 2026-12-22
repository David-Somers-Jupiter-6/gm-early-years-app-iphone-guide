#!/usr/bin/env python3
"""6.74 mock-up (from mock-up 6.73). David: "at the end of the current step, it then puts up the box on the current step":
Up next, the next step's name, the bar, and under it Repeat step (this one) and Repeat it slowly. Only `#hsi-doc` changes:
1. A step page starts with the step itself: `VL` 1 (the video starts 1 s after the page arrives; no card first).
2. When the step's video ends: `TK7` (1.2 s, the last tick is seen), then for `CD7` (6 s) the instructions lift away and,
   in their place, the card: Up next + the NEXT step's name (in its colour) + the bar, and under it one list:
   "Repeat step n" and "Repeat it slowly / again and again", both for the step just shown (the page's title still names it).
   Then the page changes to the next step. The card is on every step, the last one too (Up next: Finish).
3. A repeat asked for on the card does not leave the page: the card goes, the video dissolves back to its first picture
   (`S.rr`, a ramp of `RR7` 0.4 s), and the step plays again (`S.rep` = the step, if slowly).
4. The video made Bigger: the card sits on the large video (dimmed), since the page under it is covered.
5. The small bar of a step is full when its video ends. Next fills while the card's bar fills.
Kept from 6.73: the slow speed (0.6), the rest between rounds (4 s), the banner while repeating, Next while repeating.
Check: scripts/check_demo_674.py URL   (414x715, 414x848 and David's own 375x676)
Writes preview/mockup-6.74.html and releases/GM_Early_Years_App_iPhone_v6.74.html. The trial (6.71) and live (6.22) untouched.
usage: python3 scripts/make674.py releases/GM_Early_Years_App_iPhone_v6.73.html"""
import json, re, sys
OLD, V = '6.73', '6.74'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)

CSS = """/* 6.74: the card comes when a step ends. With the video made Bigger the page is covered, so the card sits on the large video */
.vd .phn::after{content:"";position:absolute;inset:0;z-index:2;border-radius:inherit;background:rgba(8,18,27,.55);opacity:0;pointer-events:none;transition:opacity .3s}
html[data-skin="pro"] .vd .phn::after{background:rgba(15,42,61,.5)}
html.bigv .vd.bigon.c7 .phn.big::after{opacity:1}
html.bigv .vd.bigon.c7 .vpl{visibility:hidden!important}
html.bigv .vd.bigon .in6{position:fixed!important;z-index:1002;--c7w:min(calc(var(--bw) - 44px),220px);width:var(--c7w)!important;left:calc(var(--bl) + (var(--bw) - var(--c7w))/2)!important;top:calc(var(--bt) + (var(--bh) - var(--c7h,290px))/2)!important}
html.bigv .vd.bigon .in6 .up{box-shadow:0 12px 34px rgba(0,0,0,.4),inset 0 0 0 2px rgba(var(--a-rgb),.75);background:#12202C}
html.bigv[data-skin="pro"] .vd.bigon .in6 .up{background:#fff}
html.bigv .vd.bigon .in6 .gp7{background:#1A2A37;box-shadow:0 10px 26px rgba(0,0,0,.35),inset 0 0 0 1.5px rgba(255,255,255,.34)}
html.bigv[data-skin="pro"] .vd.bigon .in6 .gp7{background:#fff;box-shadow:0 10px 26px rgba(0,0,0,.3),inset 0 0 0 1.5px rgba(14,97,133,.4)}
"""

d = get(src, 'hsi-doc')
# ---- 1. the card belongs to the end of a step: it names the NEXT step, and its two choices repeat THIS step
d = rep(d, " h+='<div class=\"vd\"><div class=\"in6\"><div class=\"up\"><span class=\"up-l\">Up next</span><span class=\"up-t\">'+esc(P.title)+'</span>'+\n"
           "  '<span class=\"up-b\" aria-hidden=\"true\"><i></i></span><span class=\"up-s\">Starts in a moment</span></div>'+\n"
           "  (p>0?'<div class=\"gp7\"><button type=\"button\" class=\"rc7\" tabindex=\"-1\" data-rp=\"'+(p-1)+'\"><span>Repeat step&nbsp;'+p+'</span></button>'+\n"
           "   '<button type=\"button\" class=\"rs7\" tabindex=\"-1\" data-rp=\"'+(p-1)+'\" aria-label=\"Repeat step '+p+' slowly, again and again\"><span>Repeat it slowly</span><small>again and again</small></button></div>':'')+'</div><ol class=\"tsk\">';",
        " var N7=p<NP-1?PARTS[p+1]:null, A7=N7?GRP[N7.g].a:GRP.start.a;   /* the card shown when this step ends: what is next (in its colour), and two ways to see this step again */\n"
        " h+='<div class=\"vd\"><div class=\"in6\"><div class=\"up\" style=\"--a:'+A7[0]+';--a-rgb:'+A7[1]+'\"><span class=\"up-l\">Up next</span><span class=\"up-t\">'+esc(N7?N7.title:'Finish')+'</span>'+\n"
        "  '<span class=\"up-b\" aria-hidden=\"true\"><i></i></span><span class=\"up-s\">'+(N7?'Starts in a moment':'Finishes in a moment')+'</span></div>'+\n"
        "  '<div class=\"gp7\"><button type=\"button\" class=\"rc7\" tabindex=\"-1\" data-rp=\"'+p+'\"><span>Repeat step&nbsp;'+(p+1)+'</span></button>'+\n"
        "   '<button type=\"button\" class=\"rs7\" tabindex=\"-1\" data-rp=\"'+p+'\" aria-label=\"Repeat step '+(p+1)+' slowly, again and again\"><span>Repeat it slowly</span><small>again and again</small></button></div></div><ol class=\"tsk\">';")
# ---- 2. timings
d = rep(d, "var CPS=30, VL=6, HOLD=2.5, TI7=.55, LOOP7=4, SLOW7=.6,",
        "var CPS=30, VL=1, TK7=1.2, CD7=6, HOLD=TK7+CD7, TI7=.55, LOOP7=4, SLOW7=.6, RR7=.4,   /* a step: 1 s, its video, 1.2 s (the last tick), then 6 s of the card; a repeat asked for on the card starts in 0.4 s */\n   ")
d = rep(d, "rep:-1,skip:-1,h0:-99}", "rep:-1,skip:-1,h0:-99,rr:-1,rrs:false,c7:0,e7:false}")
# ---- 3. moving about
d = rep(d, "S.pv=(B[nb5].k==='ti'&&nb5!==S.b)?{b:S.b,t:S.t,ans:S.prevAns}:null;",
        "S.e7=!!was&&was.k==='vd'&&S.rep!==was.p&&S.rr<0&&S.t>=VL+PARTS[was.p].total+TK7+.3;   /* left while its card was showing */\n S.pv=(B[nb5].k==='ti'&&nb5!==S.b)?{b:S.b,t:S.t,ans:S.prevAns,rep:S.rep,rr:S.rr}:null;")
d = rep(d, "S.h0=(x.k==='vd'&&fromTi7)?S.t:-99;", "S.h0=(x.k==='vd'&&fromTi7)?S.t:-99; S.rr=-1; S.c7=0;")
d = rep(d, "function next(flow){ if(S.b<B.length-1){ var n7=S.b+1, sk7=!!flow&&B[n7].k==='vd'&&S.skip===B[n7].p; go(n7,sk7?VL-.3:(flow?0:startT(n7)),true); if(sk7) S.skip=-1; } }",
        "function next(flow){ if(S.b<B.length-1){ var n7=S.b+1; go(n7,flow?0:startT(n7),true); } }")
d = rep(d, "function repeatStep(q,slow){ if(!(q>=0&&q<NP)) return; unlockAll(); go(bi('ti',q),0,true); S.rep=slow?q:-1; S.skip=q; dirty=true; kick();   /* once more at its usual speed; or slowly, again and again */",
        "function repeatStep(q,slow){ var x=cur(); if(x.k!=='vd'||x.p!==q||S.rr>=0) return; unlockAll(); S.play=true; S.rr=0; S.rrs=!!slow; dirty=true;   /* asked for on this step's card: the card goes, the video dissolves back to its first picture, then the step plays again (once more at its usual speed; or slowly, again and again) */")
d = rep(d, " if(!S.play){ if(!V.paused) V.pause(); return true; }\n if(tv<0){",
        " if(!S.play){ if(!V.paused) V.pause(); return true; }\n"
        " if(S.rr>=0){ S.rr+=dt/RR7; dirty=true; if(S.rr>=1){ var sl7=S.rrs; go(S.b,VL-.3,true); S.rep=sl7?x.p:-1; kick(); } return true; }   /* a repeat asked for on the card: the clock waits while the card goes */\n"
        " if(tv<0){")
d = rep(d, " if(S.rep===x.p){ if(S.t>=VL+tot+LOOP7){ go(S.b,VL-.3,true); kick(); } return true; }",
        " if(S.rep!==x.p&&!S.c7&&S.t>=VL+tot+TK7+.3){ S.c7=1; sayRep('Step '+(x.p+1)+' done. Up next: '+(x.p<NP-1?PARTS[x.p+1].title:'Finish')+'. Or repeat step '+(x.p+1)+'.'); }\n"
        " if(S.rep===x.p){ if(S.t>=VL+tot+LOOP7){ go(S.b,VL-.3,true); kick(); } return true; }")
# ---- 4. drawing a step
d = rep(d, "LV7=t; drawPart(P,y,ord(y),pv.t); LV7=-1;", "LV7=t; PV7=pv; drawPart(P,y,ord(y),pv.t); LV7=-1; PV7=null;")
d = rep(d, "var LV7=-1, FROM7='page';", "var LV7=-1, FROM7='page', PV7=null;")
d = rep(d, "  var V7=VIDS[P.p], E7=VL+PARTS[P.p].total, lp7=(lv<0&&o===O.vd&&S.rep===P.p)?ez(pr(lt,E7+LOOP7-.45,E7+LOOP7-.08)):0;",
        "  var V7=VIDS[P.p], E7=VL+PARTS[P.p].total, C7=lt-E7-TK7, rep7=lv>=0?(!!PV7&&PV7.rep===P.p):S.rep===P.p, rr7=lv>=0?(PV7?PV7.rr:-1):(o===O.vd?S.rr:-1);   /* C7 = seconds since this step's card began; rr7 = a repeat asked for on it */\n"
        "  var lp7=(lv<0&&o===O.vd&&rep7)?ez(pr(lt,E7+LOOP7-.45,E7+LOOP7-.08)):0, rq7=rr7>=0?ez(Math.min(1,rr7)):0;")
d = rep(d, "  op(P.cv7,cov7?1:lp7);", "  op(P.cv7,cov7?1:Math.max(lp7,rq7));")
a = d.index("  var iT=VL-.4, ci=ez(pr(lt,.15,.55)), co=ez(pr(lt,iT-.35,iT)),"); b = d.index("  var paused=o===O.vd&&!S.play&&!REC&&lv<0;", a)
d = d[:a] + (
    "  /* the card, when the step's video has ended: what is next, and two ways to see this step again */\n"
    "  var ci=x.k==='end'?(S.e7?1:0):(o===O.vd&&!rep7?ez(pr(C7,.3,.7)):0), lq7=lv>=0?ez(pr(lv,0,.25)):0, cq7=rr7>=0?ez(pr(rr7,0,.6)):0, cv=ci*(1-lq7)*(1-cq7);\n"
    "  if(P.rc7){ var on7=cv>.5&&lv<0&&x.k!=='end'; if(P.rc7._on!==on7){ P.rc7._on=on7; P.rc7.tabIndex=P.rs7.tabIndex=on7?0:-1; } }\n"
    "  if(P.vd._c7!==(cv>.5)){ P.vd._c7=cv>.5; P.vd.classList.toggle('c7',cv>.5); }\n"
    "  vis(P.in6,cv>.01); if(cv>.01){ if(P.in6._w!==P.tsk.offsetWidth){ P.in6._w=P.tsk.offsetWidth; P.in6.style.left=P.tsk.offsetLeft+'px'; P.in6.style.top=P.tsk.offsetTop+'px'; P.in6.style.width=P.tsk.offsetWidth+'px'; }\n"
    "   if(P.in6._h!==P.in6.offsetHeight){ P.in6._h=P.in6.offsetHeight; P.in6.style.setProperty('--c7h',P.in6._h+'px'); }\n"
    "   fx(P.in6,cv,0,10*(1-ci)-8*lq7-6*cq7,1,0); sty(P.inf,'transform','scaleX('+pr(C7,.9,CD7-.15).toFixed(4)+')');\n"
    "   var nx7=P.p<NP-1, s6=o===O.vd&&!S.play&&!REC?(nx7?'Tap Next to start step '+(P.p+2):'Tap Next to finish'):(nx7?'Starts in a moment':'Finishes in a moment'); if(P.ins._t!==s6){ P.ins._t=s6; P.ins.textContent=s6; } }\n"
) + d[b:]
d = rep(d, "   var lo7=lv>=0?ez(pr(lv,i*.05,.28+i*.05)):lp7;",
        "   var cl7=x.k==='end'?(S.e7?1:0):(o===O.vd&&!rep7&&C7>0?ez(pr(C7,i*.05,.28+i*.05)):0), lo7=Math.max(cl7,lv>=0?ez(pr(lv,i*.05,.28+i*.05)):lp7);   /* the instructions make way for the card */")
# ---- 5. the bar
d = rep(d, " var in6=x.k==='ti'||(x.k==='vd'&&t<VL-.4), dn6=x.k==='vd'&&t>=VL+PARTS[p].total+.35,",
        " var in6=x.k==='vd'&&S.rep!==p&&S.rr<0&&t>=VL+PARTS[p].total+TK7+.3, dn6=x.k==='vd'&&t>=VL+PARTS[p].total+.35,")
d = rep(d, "   if(x.d) fr=cl(t/x.d); else if(x.k==='q')", "   if(x.k==='vd') fr=cl(t/(VL+PARTS[p].total)); else if(x.d) fr=cl(t/x.d); else if(x.k==='q')")
d = rep(d, ".concat([VL+P.total+.6]);", ".concat([VL+P.total+TK7+.9]);")
d = rep(d, "  if(x.k==='vd'){ if(S.rep===x.p) return 0; var P=PARTS[x.p]; return pr(S.t,VL+P.total+.8,x.d); } return 0; }",
        "  if(x.k==='vd'){ if(S.rep===x.p||S.rr>=0) return 0; var P=PARTS[x.p]; return pr(S.t,VL+P.total+TK7+.9,x.d-.15); } return 0; }")
a = d.index("  if(x.k==='vd'&&S.t<VL-.4){ go(S.b,VL-.3,true); kk(); return; }"); b = d.index("\n", a) + 1
d = d[:a] + d[b:]
d = rep(d, "PRES.HOLD=HOLD,PRES.LOOP=LOOP7,PRES.SLOW=SLOW7,", "PRES.HOLD=HOLD,PRES.LOOP=LOOP7,PRES.SLOW=SLOW7,PRES.TK=TK7,PRES.CD=CD7,PRES.RR=RR7,")
# ---- 6. styles
d = rep(d, "/* while a step repeats, the step line is a banner */", CSS + "/* while a step repeats, the step line is a banner */")
for gone in ('S.skip===', 'sk7=', 'co=ez('):
    assert gone not in d, gone
out = put(src, 'hsi-doc', d)

rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[:2] == ['6.73', '6.72'], rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">6·73</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">22 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6·73): in How to sign in, the Up next card and its two choices come at the end of the step they belong to. '
       'A step page starts with the step itself</span></span></div></li>')
out = out[:a] + ROW + out[a:]
n = out.count(OLD); out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace('6·73', OLD)
for o in ('preview/mockup-%s.html' % V, 'releases/GM_Early_Years_App_iPhone_v%s.html' % V):
    open(o, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
