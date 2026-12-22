#!/usr/bin/env python3
"""6.73 mock-up (from mock-up 6.72) = Idea 6.73 A, chosen by David from four pictures ("quite a novel idea").
David on 6.72: the Repeat button above Next sat in leftover space and did not say what it does; he likes "play the
previous step" as a thing of its own; cycling a step must go slowly. Only `#hsi-doc` changes:
1. The Repeat button above Next (`#rp7`) is gone, with its code (`toggleRep`, `fitLab7`).
2. Under each "Up next" card (steps 2 to 7) one list with two choices (`.gp7`):
   - "Repeat step n" (`.rc7`): plays the step just watched once more, at its usual speed, then carries on.
   - "Repeat it slowly / again and again" (`.rs7`): the cycle. The step plays at `SLOW7` (0.6) of its speed, again and
     again, with `LOOP7` (4 s) of rest between rounds, until Next. The video is the clock, so the instructions slow
     down with it (`V.playbackRate`, set in `vidTick`).
3. While a step repeats, the step line is a banner (`.pg-t.cyc`): "Repeating slowly · Tap Next to move on".
4. The card stays about 5.5 s (`VL` 5.4 -> 6): there are two more lines to read.
Kept from 6.72: Next while repeating = the next step; the dissolve when a step starts again (`img.p7`); `S.skip`; `S.h0`.
Check: scripts/check_demo_673.py URL   (414x715, 414x848 and David's own 375x676)
Writes preview/mockup-6.73.html and releases/GM_Early_Years_App_iPhone_v6.73.html. The trial (6.71) and live (6.22) untouched.
usage: python3 scripts/make673.py releases/GM_Early_Years_App_iPhone_v6.72.html"""
import json, re, sys
OLD, V = '6.72', '6.73'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); return s.replace(a, b)
def cut(s, a, b, new):
    assert s.count(a) == 1, (a[:60], s.count(a)); i = s.index(a); j = s.index(b, i); return s[:i] + new + s[j:]
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)

CSS = """/* 6.73: two choices under the Up next card, as one list */
.in6 .gp7{display:flex;flex-direction:column;margin-top:12px;border-radius:16px;overflow:hidden;background:rgba(255,255,255,.1);box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.34)}
.in6 .gp7 button{display:flex;flex-direction:column;justify-content:center;gap:3px;width:100%;min-height:50px;margin:0;padding:8px 11px;border:0;border-radius:0;background:none;color:#fff;text-align:left;
 font:700 16.5px/1.15 "Source Sans 3",system-ui,sans-serif;cursor:pointer;-webkit-tap-highlight-color:transparent}
.in6 .gp7 button+button{box-shadow:inset 0 1.5px 0 rgba(255,255,255,.24)}
.in6 .gp7 small{font:600 14.5px/1.15 "Source Sans 3",system-ui,sans-serif;color:#C9D6E0}
.in6 .gp7 button:active{background:rgba(255,255,255,.14)}
@media (max-width:400px){.in6 .gp7 button{font-size:16px}}   /* room to spare on a 375 px iPhone: real Safari sets words a little wider than Chromium */
html[data-skin="pro"] .in6 .gp7{background:#fff;box-shadow:inset 0 0 0 1.5px rgba(14,97,133,.4),0 3px 10px rgba(15,42,61,.08)}
html[data-skin="pro"] .in6 .gp7 button{color:#0E6185}
html[data-skin="pro"] .in6 .gp7 button+button{box-shadow:inset 0 1.5px 0 rgba(14,97,133,.22)}
html[data-skin="pro"] .in6 .gp7 small{color:#4F6170}
html[data-skin="pro"] .in6 .gp7 button:active{background:#EEF4F8}
html.kb .in6 .gp7 button:focus-visible{outline:3px solid #FFD84D;outline-offset:-3px}
/* while a step repeats, the step line is a banner */
#pg>.pg-t.cyc{display:inline-flex;align-items:center;gap:7px;height:28px;margin:-12px 0 5px;padding:0 13px 0 10px;border-radius:14px;max-width:100%;
 background:#fff;color:#0B1824;font:600 14px/1 "Source Sans 3",system-ui,sans-serif;box-shadow:0 5px 16px rgba(0,0,0,.32)}
#pg>.pg-t.cyc b{margin-right:1px;color:inherit;font:800 12px Montserrat,sans-serif;letter-spacing:.07em}
#pg>.pg-t.cyc svg{flex:none;width:15px;height:15px;fill:none;stroke:currentColor;stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round}
html[data-skin="pro"] #pg>.pg-t.cyc{background:linear-gradient(180deg,#1A86AB,#0E6185);color:#fff;box-shadow:0 4px 12px rgba(14,97,133,.3)}
html.bigv #pg>.pg-t.cyc{height:24px;margin-top:-8px}   /* the video made Bigger: clear of its Smaller tab */
"""

d = get(src, 'hsi-doc')
# ---- 1. styles: the button above Next goes; the card's two choices; the banner
d = cut(d, "/* Repeat, always there: at the right end of the step line, just above Next */\n", "/* Repeat, when it is needed: under the Up next card */\n", "")
d = cut(d, "/* Repeat, when it is needed: under the Up next card */\n", "</style>", CSS)
# ---- 2. the card's two choices
d = rep(d, "  (p>0?'<button type=\"button\" class=\"rc7\" tabindex=\"-1\" data-rp=\"'+(p-1)+'\">'+svg(REPEAT7)+'<span>Repeat step&nbsp;'+p+'</span></button>':'')+'</div><ol class=\"tsk\">';",
        "  (p>0?'<div class=\"gp7\"><button type=\"button\" class=\"rc7\" tabindex=\"-1\" data-rp=\"'+(p-1)+'\"><span>Repeat step&nbsp;'+p+'</span></button>'+\n"
        "   '<button type=\"button\" class=\"rs7\" tabindex=\"-1\" data-rp=\"'+(p-1)+'\" aria-label=\"Repeat step '+p+' slowly, again and again\"><span>Repeat it slowly</span><small>again and again</small></button></div>':'')+'</div><ol class=\"tsk\">';")
d = rep(d, "cv7:$('.p7',el),rc7:$('.rc7',el),", "cv7:$('.p7',el),rc7:$('.rc7',el),rs7:$('.rs7',el),")
d = rep(d, "if(P.rc7){ var on7=cv>.5&&lv<0; if(P.rc7._on!==on7){ P.rc7._on=on7; P.rc7.tabIndex=on7?0:-1; } }", "if(P.rc7){ var on7=cv>.5&&lv<0; if(P.rc7._on!==on7){ P.rc7._on=on7; P.rc7.tabIndex=P.rs7.tabIndex=on7?0:-1; } }")
# ---- 3. timings: the card about 5.5 s; a step that repeats goes slowly, with a rest between rounds
d = rep(d, "var CPS=30, VL=5.4, HOLD=2.5, TI7=.55, LOOP7=2.2,", "var CPS=30, VL=6, HOLD=2.5, TI7=.55, LOOP7=4, SLOW7=.6,")
# ---- 4. the two ways of repeating
d = cut(d, "function toggleRep(){", "function repeatStep(q){", "")
d = rep(d, "function repeatStep(q){ if(!(q>=0&&q<NP)) return; unlockAll(); go(bi('ti',q),0,true); S.rep=q; S.skip=q; dirty=true; kick(); sayRep('Repeating step '+(q+1)+'. Tap Next to move on.'); }",
        "function repeatStep(q,slow){ if(!(q>=0&&q<NP)) return; unlockAll(); go(bi('ti',q),0,true); S.rep=slow?q:-1; S.skip=q; dirty=true; kick();   /* once more at its usual speed; or slowly, again and again */\n"
        " sayRep(slow?'Repeating step '+(q+1)+' slowly, again and again. Tap Next to move on.':'Step '+(q+1)+' again.'); }")
d = rep(d, " var r7=e.target.closest('.rc7'); if(r7){ repeatStep(+r7.getAttribute('data-rp')); return; }",
        " var r7=e.target.closest('.rc7'); if(r7){ repeatStep(+r7.getAttribute('data-rp'),false); return; }\n var s7=e.target.closest('.rs7'); if(s7){ repeatStep(+s7.getAttribute('data-rp'),true); return; }")
d = rep(d, " var V=VIDS[x.p], tot=PARTS[x.p].total, tv=S.t-VL;\n if(!S.play){ if(!V.paused) V.pause(); return true; }",
        " var V=VIDS[x.p], tot=PARTS[x.p].total, tv=S.t-VL;\n"
        " var rate7=S.rep===x.p?SLOW7:1; if(V.playbackRate!==rate7){ try{ V.playbackRate=rate7; }catch(e){} }   /* a step that repeats plays slowly; the instructions follow the video, so they slow down too */\n"
        " if(!S.play){ if(!V.paused) V.pause(); return true; }")
# ---- 5. the step line while repeating; no button above Next
d = rep(d, " else lab=S.rep===p?'<b>Repeating</b>Tap Next to move on':'<b>Step '+(p+1)+' of '+NP+'</b>'+esc(PARTS[p].title);",
        " else lab=S.rep===p?svg(REPEAT7)+'<b>Repeating slowly</b><span>Tap Next to move on</span>':'<b>Step '+(p+1)+' of '+NP+'</b>'+esc(PARTS[p].title);")
d = cut(d, " var sh7=x.k==='vd'||x.k==='ti', rp7=sh7&&S.rep===p;", " if(WA6&&p>=0){ var w6='Watch step '+(p+1)+' again';",
        " var cy7=(x.k==='vd'||x.k==='ti')&&S.rep===p; if(PGT._cy!==cy7){ PGT._cy=cy7; PGT.classList.toggle('cyc',cy7); }   /* the banner */\n")
d = rep(d, "var WA6=null, RP7=null;", "var WA6=null;")
d = cut(d, " RP7=D.createElement('button'); RP7.type='button'; RP7.id='rp7';", " function stopsOf(b){ var x=B[b], P=PARTS[x.p];", "")
d = rep(d, "PRES.HOLD=HOLD,PRES.LOOP=LOOP7,", "PRES.HOLD=HOLD,PRES.LOOP=LOOP7,PRES.SLOW=SLOW7,")
for gone in ('rp7s', 'RP7', 'toggleRep', 'fitLab7', '#rp7'):
    assert gone not in d, gone
out = put(src, 'hsi-doc', d)

rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[:2] == ['6.72', '6.71'], rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">6·72</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">22 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6·72): in How to sign in, two choices under each Up next card: Repeat step, and Repeat it slowly, again and again. '
       'The Repeat button above Next has gone</span></span></div></li>')
out = out[:a] + ROW + out[a:]
n = out.count(OLD); out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace('6·72', OLD)
for o in ('preview/mockup-%s.html' % V, 'releases/GM_Early_Years_App_iPhone_v%s.html' % V):
    open(o, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
