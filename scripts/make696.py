#!/usr/bin/env python3
"""6.96 mock-up (from mock-up 6.95). David, 28 Dec 2026, on Check your NHS login: "the first step is opening the NHS login
page ... how do we show that in the video? ... do we even try, or do we just launch the NHS login page? ... click the link
below to open the NHS login sign-in page. Below that line, we show the NHS login link button ... We could then display the
NHS login page in the video display on the right hand side of the screen, and then on the left hand side of the screen we
ask did it show this screen with the prompts yes, no, and then the options watch again, watch slowly ... Create a mock-up
that does that."

What step 1 did before (6.81 to 6.95, and the trial): its video played at once (a blank white phone for 1.4 s, then the NHS
login page) while the words "Tap Open NHS login" were typed beside it, with no button on the screen to tap; the button came
only afterwards, inside the box that asks.

`#cnl-doc` only. **A step the carer does on this page first** (a part with `dof:1` and `lk:[label,url]`; step 1):

A. **Do.** No video and no phone. The step's line is typed across the page, its tip under it, then the real button
   (`a.dk7`, after the list inside `.vd`), ringed like Next on the first screen. Nothing moves on by itself; no Pause.
   `S.dw` = waiting for the carer's own move (set by `go()` on the step's `ti` block, and on its `vd` block up to
   `P.dh`, the moment everything in A has arrived; `P.dk0` = when the button comes). `vidTick` holds the clock at `P.dh`
   and keeps the video stopped; the page has `.vd.do7` (the phone is out of the layout, the list is the full width).
B. **Confirm.** Tapping the button (`doneDo(true)`) opens NHS login in a new tab and, in the same moment, puts the guide
   on the step's question (`qh7`), drawn before the tab is left, so it is waiting when the carer comes back: the phone
   with the step's last picture, the box "Your turn / Look at the page that opened. / Does it show this screen? / Yes No /
   Watch again / Watch slowly". Next in A (`doneDo(false)`) goes there too, with the phone and the box fading in (`S.dr`).
   The box no longer carries a second Open NHS login button (`TSQ[0].lk` is gone; `TSQ[p].a` = the line in its place).
   Back from the question = A again.

Watch again / Watch slowly play the clip beside the line, as on every step (`S.rw` = a replay: not A). The clip is
`g-nhs-1f` = `g-nhs-1c` from 1.5 s (made here with ffmpeg, with its poster and `-end.jpg`), so the phone never shows the
blank page the old clip began on. The fitting code is untouched; the button is outside `ol.tsk`, which is what it measures.

Why no film of the tap (David asked): the real button is on the page. A picture of a button beside the real one gives two
things to tap, and the picture does nothing.

Check: scripts/check_do_first_696.py URL BEFORE_URL   (must fail on 6.95)
Writes preview/mockup-6.96.html only. The trial (6.92) and live (6.22) are untouched.
usage: python3 scripts/make696.py preview/mockup-6.95.html"""
import json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from search_words import entries
OLD, V = '6.95', '6.96'
out = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:120], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)

# ====================================================================== the clip: the old one without its blank start
def ff(*a): subprocess.run(['ffmpeg', '-loglevel', 'error', '-y'] + list(a), check=True)
def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True, check=True).stdout)
SRC, NEW, CUT = 'clips/g-nhs-1c.mp4', 'clips/g-nhs-1f', 1.5   # the NHS login page is fully drawn from 1.4 s
if not os.path.exists(NEW + '.mp4'):
    ff('-ss', str(CUT), '-i', SRC, '-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', '24', '-pix_fmt', 'yuv420p', '-r', '30', '-movflags', '+faststart', NEW + '.mp4')
if not os.path.exists(NEW + '.jpg'): ff('-i', NEW + '.mp4', '-frames:v', '1', '-q:v', '3', NEW + '.jpg')
if not os.path.exists(NEW + '-end.jpg'): ff('-sseof', '-0.2', '-i', NEW + '.mp4', '-frames:v', '1', '-vf', 'scale=418:-2', '-q:v', '3', NEW + '-end.jpg')
TOT = round(dur(NEW + '.mp4'), 2); assert 4.9 <= TOT <= 5.1, TOT
print('clip', NEW, TOT, 's')

c = get(out, 'cnl-doc')

# ====================================================================== 1. the words
c = rep(c, """ {title:'Open the NHS login website', h:'Open NHS login', g:'start', vid:'g-nhs-1c', total:6.5,
  tasks:[{s:0, t:'Tap [Open NHS login]. It opens in Safari.', n:'See a box about cookies? [Accept all cookies] closes it.', arr:{t:'This is the NHS login page, [Log in to your NHS account].', ic:'nhs', at:2.4}}],""",
""" {title:'Open the NHS login website', h:'Open NHS login', g:'start', vid:'g-nhs-1f', total:%s, dof:1, lk:['Open NHS login','https://settings.login.nhs.uk/'],
  tasks:[{s:0, t:'Tap [Open NHS login]. It opens the NHS login sign-in page.', n:'See a box about cookies? [Accept all cookies] closes it.', arr:{t:'This is the NHS login page, [Log in to your NHS account].', ic:'nhs', at:.9}}],""" % TOT)
c = rep(c, " {q:'Does it show this screen?', p:'Open NHS login should open this page in Safari.', lk:['Open NHS login','https://settings.login.nhs.uk/'],",
           " {q:'Does it show this screen?', p:'Open NHS login should open this page in Safari.', a:'Look at the page that opened.',")
# the box: a step's own line in place of "Do step n on your iPhone."
c = rep(c, """:'<p class="q7a">Do step&nbsp;'+(p+1)+' on your iPhone.</p>')+""", """:'<p class="q7a">'+(T.a?esc(T.a):'Do step&nbsp;'+(p+1)+' on your iPhone.')+'</p>')+""")
c = rep(c, "sayRep(TS?'Your turn. Do step '+(x.p+1)+' on your iPhone. '+TSQ[x.p].q+", "sayRep(TS?'Your turn. '+(TSQ[x.p].a||'Do step '+(x.p+1)+' on your iPhone.')+' '+TSQ[x.p].q+")

# ====================================================================== 2. the page: the button, after the list
c = rep(c, """ h+='</ol><div class="phn"><video muted playsinline""",
           """ h+='</ol>'+(P.dof?'<a class="dk7" tabindex="-1" href="'+esc(P.lk[1])+'" target="_blank" rel="noopener">'+svg(EXT)+'<span>'+esc(P.lk[0])+'</span></a>':'')+'<div class="phn"><video muted playsinline""")
c = rep(c, "vd:$('.vd',el),in6:$('.in6',el),", "vd:$('.vd',el),dk:$('.dk7',el),in6:$('.in6',el),")
# when the button comes, and when everything in A has arrived
c = rep(c, " B.push({k:'vd',p:p,d:VL+P.total+HOLD});", " if(P.dof){ P.dk0=P.tasks[0].tm.n0+.35; P.dh=P.tasks[0].tm.n0+.95; }\n B.push({k:'vd',p:p,d:VL+P.total+HOLD});")

# ====================================================================== 3. the state
c = rep(c, "wh:-1,wha:0,whp:-1,q7:0},dirty=true;", "wh:-1,wha:0,whp:-1,q7:0,dw:false,dr:0,rw:false},dirty=true;")
c = rep(c, "function qh7(p){ return VL+PARTS[p].total+TK7+QH7; }",
           "function qh7(p){ return VL+PARTS[p].total+TK7+QH7; }\n"
           "/* A step the carer does on this page first (dof). S.dw = it waits for their own move: its line and its button, no video.\n"
           "   S.rw = the step is being watched again (not A). S.dr = the question was reached by Next from A: the phone fades in. */\n"
           "function DW7(){ var x=cur(); return (x.k==='vd'||x.k==='ti')&&!!PARTS[x.p].dof&&S.dw; }\n"
           "function doneDo(tap){ var x=cur(); if(x.k!=='vd'||!PARTS[x.p].dof||!S.dw) return false; unlockAll(); var p=x.p, V=VIDS[p];\n"
           "  try{ if(!V.paused) V.pause(); V.currentTime=Math.max(0,PARTS[p].total-.04); }catch(e){}   /* the phone comes with the page they should now see */\n"
           "  go(S.b,tap?qh7(p):VL+PARTS[p].total+TK7,true); S.dw=false; S.dr=tap?0:1; dirty=false; render(); return true; }   /* drawn now: a tap leaves this tab at once */")
c = rep(c, "S.rr=-1; S.c7=0; S.wh=-1; S.q7=0;   /* 6.95: Repeat belongs to its step */",
           "S.rr=-1; S.c7=0; S.wh=-1; S.q7=0;   /* 6.95: Repeat belongs to its step */\n"
           " if(x!==was) S.rw=false; S.dr=0; S.dw=(x.k==='ti'||x.k==='vd')&&!!PARTS[x.p].dof&&!S.rw&&S.rep!==x.p&&(x.k==='ti'||S.t<=PARTS[x.p].dh+.01);")
c = rep(c, "function watchAgain(){ var x=cur(); go(bi('vd',x.p),startT(bi('vd',x.p)),true); kick(); }",
           "function watchAgain(){ var x=cur(); S.rw=true; go(bi('vd',x.p),startT(bi('vd',x.p)),true); S.rw=true; S.dw=false; kick(); }")
c = rep(c, "if(S.rr>=1){ var sl7=S.rrs; go(S.b,VL-.3,true); S.rep=sl7?x.p:-1; kick(); } return true; }",
           "if(S.rr>=1){ var sl7=S.rrs; S.rw=true; go(S.b,VL-.3,true); S.dw=false; S.rep=sl7?x.p:-1; kick(); } return true; }")
c = rep(c, "function kick(){ var x=cur(); if(x.k!=='vd'||!S.play) return;", "function kick(){ var x=cur(); if(x.k!=='vd'||!S.play||DW7()) return;")
# the clock: A waits at P.dh; its line is typed whether or not the guide was paused before
c = rep(c, " var V=VIDS[x.p], tot=PARTS[x.p].total, tv=S.t-VL;\n",
           " var V=VIDS[x.p], tot=PARTS[x.p].total, tv=S.t-VL;\n"
           " if(S.dw&&PARTS[x.p].dof){ if(!V.paused&&!V._pend){ try{V.pause()}catch(e){} } var d7=PARTS[x.p].dh; if(S.t<d7){ S.t=Math.min(d7,S.t+dt); dirty=true; } return true; }   /* the carer's own move: nothing moves on by itself */\n")
c = rep(c, "if(TS){ var q7=qh7(x.p); if(S.t>=q7){ S.t=q7;", "if(TS){ var q7=qh7(x.p); if(S.t>=q7){ S.t=q7; S.rw=false;")
c = rep(c, "D.addEventListener('visibilitychange',function(){ if(D.hidden&&cur().k!=='ag'&&cur().k!=='q'&&!ASK7()&&S.wh<0) setPlay(false) });",
           "D.addEventListener('visibilitychange',function(){ if(D.hidden&&cur().k!=='ag'&&cur().k!=='q'&&!ASK7()&&S.wh<0&&!DW7()) setPlay(false) });")

# ====================================================================== 4. drawing
c = rep(c, "  fx(P.vd,1-gone,0,-14*gone,1,gone*6);\n",
           "  fx(P.vd,1-gone,0,-14*gone,1,gone*6);\n"
           "  var dw7=!!Q.dof&&S.dw&&lv<0&&(o===O.vd||o===0); if(P.vd._dw!==dw7){ P.vd._dw=dw7; P.vd.classList.toggle('do7',dw7); P.in6._w=null; }   /* A: the list is the full width, the phone is away */\n"
           "  var dq7=(Q.dof&&S.dr&&o===O.vd&&lv<0)?ez(pr(lt-(VL+Q.total+TK7),0,.4)):1, od7=(lv>=0&&DOIN7)?1-ez(pr(lv,0,.3)):1;   /* the phone comes with the question; a step that leaves for A lets its phone go */\n")
c = rep(c, "  fx(P.phn,pe,0,py,pz,0);\n", "  fx(P.phn,pe*dq7*od7,0,py+8*(1-dq7),pz,0);\n")
c = rep(c, "  if(P.e7) op(P.e7,ask7?ez(pr(C7,.3,.7)):0);", "  if(P.e7) op(P.e7,ask7?(Q.dof&&S.dr?1:ez(pr(C7,.3,.7))):0);")
c = rep(c, "   if(r.ta){ var a0=VL+X.arr.at, ta=ez(pr(lt,a0,a0+.4)); fx(r.ta,ta,0,6*(1-ta),1,0); }\n  });\n",
           "   if(r.ta){ var a0=VL+X.arr.at, ta=ez(pr(lt,a0,a0+.4)); fx(r.ta,ta,0,6*(1-ta),1,0); }\n  });\n"
           "  if(P.dk){ var de7=dw7&&o===O.vd?ez(pr(lt,Q.dk0,Q.dk0+.4)):0; vis(P.dk,de7>.01); if(de7>.01) fx(P.dk,de7,0,8*(1-de7),1,0);   /* the real button, once the line and its tip are there */\n"
           "   var don7=de7>.6; if(P.dk._on!==don7){ P.dk._on=don7; P.dk.tabIndex=don7?0:-1; }\n"
           "   var dc7=dw7&&o===O.vd&&lt>=Q.dh-.05; if(P.dk._cu!==dc7){ P.dk._cu=dc7; P.dk.classList.toggle('cue',dc7); } }   /* (not _c: that is the style cache) */\n")
c = rep(c, "var LV7=-1, FROM7='page', PV7=null;", "var LV7=-1, FROM7='page', PV7=null, DOIN7=false;")
c = rep(c, " FROM7=stepFrom?'step':'page';\n", " FROM7=stepFrom?'step':'page'; DOIN7=x.k==='ti'&&!!PARTS[x.p].dof&&S.dw;\n")
c = rep(c, "if(x.k==='vd') fr=cl(t/(VL+PARTS[p].total)); else if(x.d) fr=cl(t/x.d);", "if(x.k==='vd') fr=DW7()?0:cl(t/(VL+PARTS[p].total)); else if(x.d) fr=cl(t/x.d);")

# ====================================================================== 5. taps, Back and Next
c = rep(c, " var a7=e.target.closest('.a7'); if(a7){", " if(e.target.closest('.dk7')){ doneDo(true); return; }   /* the link opens; the question is waiting on the way back */\n var a7=e.target.closest('.a7'); if(a7){")
c = rep(c, "  if(x.k==='vd') return P.tasks.map(function(X){ return X.tm.n0+.3; }).concat([VL+P.total+TK7+.9]);",
           "  if(x.k==='vd') return P.tasks.map(function(X,i7){ return P.dof&&i7===0?P.dh:X.tm.n0+.3; }).concat([VL+P.total+TK7+.9]);")
c = rep(c, "  if(x.k==='end'){ fwd(); return; }\n", "  if(x.k==='end'){ fwd(); return; }\n  if(x.k==='vd'&&DW7()&&S.t>=PARTS[x.p].dh-.06){ doneDo(false); return; }   /* A: Next = its question */\n")
c = rep(c, "w=(x.k==='ti'||x.k==='pt'||x.k==='gx'||x.k==='vd'||x.k==='out')&&!(ASK7()||S.wh>=0);", "w=(x.k==='ti'||x.k==='pt'||x.k==='gx'||x.k==='vd'||x.k==='out')&&!(ASK7()||S.wh>=0||DW7());")
c = rep(c, "PRES.QH=QH7,", "PRES.QH=QH7,PRES.doing=function(){return DW7()},PRES.dh=function(p){return PARTS[p].dh||0},")

# ====================================================================== 6. the look
CSS = """<style>
/* a step the carer does on this page first: one line, its tip, one button. The phone comes with the question */
.dk7{display:none}
.vd.do7{flex-wrap:wrap;align-content:flex-start;row-gap:20px}
.vd.do7 .tsk{flex:1 0 100%}
.vd.do7 .phn{position:absolute!important;visibility:hidden!important;pointer-events:none}
.vd.do7 .dk7{display:flex;flex:1 0 100%;box-sizing:border-box;align-items:center;justify-content:center;gap:10px;min-height:58px;padding:8px 20px;border-radius:999px;background:#005EB8;color:#fff;font:700 20px/1.15 "Source Sans 3",system-ui,sans-serif;text-decoration:none;box-shadow:0 8px 20px rgba(0,40,90,.3);-webkit-tap-highlight-color:transparent;visibility:hidden}
.dk7:active{background:#004A93}
.dk7 svg{flex:none;width:21px;height:21px;fill:none;stroke:currentColor;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
.dk7.cue{outline:3px solid var(--hl);outline-offset:4px}
html[data-skin="pro"] .dk7.cue{outline-color:#E8A400}
html.kb .dk7:focus-visible{outline:3px solid #FFD84D;outline-offset:4px}
</style>
"""
assert c.count('</head>') == 1; c = c.replace('</head>', CSS + '</head>')
out = put(out, 'cnl-doc', c)

# ====================================================================== Search reads the new words
PRESW = entries(out)
a = out.index('  var PRESW=['); b = out.index(';\n', a)
was = json.loads(out[a + len('  var PRESW='):b].replace('<\\/', '</'))
assert [e['id'] for e in was] == [e['id'] for e in PRESW]
out = out[:a] + '  var PRESW=' + json.dumps(PRESW, ensure_ascii=False).replace('</', '<\\/') + out[b:]
t = [e for e in PRESW if e['id'] == 'step-a'][0]['text']
assert 'It opens the NHS login sign-in page' in t, t[:400]

# ====================================================================== the version, and its row in the revision history
rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[0] == OLD, rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">%s</span>' % OLD.replace('.', '·'))
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">28 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from %s): Check your NHS login, step 1: the line and the Open NHS login button come first, '
       'with no video. Tapping it opens NHS login; the guide then shows the NHS login page beside the question Does it show '
       'this screen?</span></span></div></li>' % OLD.replace('.', '·'))
out = out[:a] + ROW + out[a:]
n = len(re.findall(r'(?<![\d.])6\.95(?!\d)', out)); assert n == out.count(OLD), (n, out.count(OLD))
out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace(OLD.replace('.', '·'), OLD)
got = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out)[:3]; assert got == [V, OLD, '6.94'], got
o = 'preview/mockup-%s.html' % V
open(o, 'w', encoding='utf-8').write(out)
print('written', o, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
