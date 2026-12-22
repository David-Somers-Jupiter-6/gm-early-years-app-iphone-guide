#!/usr/bin/env python3
"""6.76 mock-up (from mock-up 6.75) = Idea 6.76 A, chosen by David from pictures: the end-of-step box as ONE box.
Only `#hsi-doc` changes:
0. The box is the same height on every step (`eq7()`: the name gets the room of the longest name at this width; the
   status line always has room for two lines), so the two buttons are in one place on every step, playing or paused.
1. `.in6.o76` is one box (was two boxes that looked alike): a head `.dn7` "Step n done" with a tick; then Up next, the
   next step's name, the bar, "Starts in a moment" (`.up`, no box of its own now); then two real buttons (`.gp7 button`,
   tinted, rounded): "Watch again / one more time" (`.rc7`) and "Watch slowly / on repeat" (`.rs7`).
   Class names are kept, so the engine and the checks find the same parts.
2. The box stays 8 s (`CD7` 6 -> 8): about 18 words to read and a choice to make.
3. Words: Repeat step n -> Watch again; Repeat it slowly -> Watch slowly; again and again -> on repeat.
No signs on the buttons: in the 142 px column of a 375 px iPhone "Watch slowly" with a sign needs 95 px and has 81.
Not changed: the banner while a step repeats, the slow speed, the last step's "Up next: Finish", everything else.
Check: scripts/check_demo_676.py URL   (414x715, 414x848 and David's own 375x676; both looks)
Writes preview/mockup-6.76.html and releases/GM_Early_Years_App_iPhone_v6.76.html. The trial (6.71) and live (6.22) untouched.
usage: python3 scripts/make676.py releases/GM_Early_Years_App_iPhone_v6.75.html"""
import json, re, sys
OLD, V = '6.75', '6.76'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)

CSS = """/* 6.76: one box when a step ends: Step n done; what is next; two buttons */
.in6.o76{display:flex;flex-direction:column;border-radius:18px;overflow:hidden;background:#15242F;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.3),0 8px 22px rgba(0,0,0,.3)}
.in6.o76 .dn7{display:flex;align-items:center;gap:7px;padding:11px 10px 10px;font:700 16.5px/1.1 "Source Sans 3",system-ui,sans-serif;color:#fff;background:rgba(47,191,140,.17);box-shadow:inset 0 -1.5px 0 rgba(47,191,140,.36)}
.in6.o76 .dn7 i{flex:none;display:grid;place-items:center;width:21px;height:21px;border-radius:50%;background:#1F9D6B;color:#fff}
.in6.o76 .dn7 svg{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:3.4;stroke-linecap:round;stroke-linejoin:round}
.in6.o76 .up{padding:12px 11px 13px;gap:7px;border-radius:0;background:none;box-shadow:none}
.in6.o76 .up-b{margin-top:3px}
.in6.o76 .up-s{font-size:16px;min-height:2.4em}   /* room for two lines always ("Tap Next to start step 5" when paused), so the buttons never move */
.in6.o76 .gp7{margin:0;padding:0 8px 9px;gap:8px;border-radius:0;overflow:visible;background:none;box-shadow:none}
.in6.o76 .gp7 button{min-height:54px;padding:6px 10px;gap:2px;border-radius:13px;background:rgba(255,255,255,.11);box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.36);font-size:16.5px;line-height:1.1;white-space:nowrap}
.in6.o76 .gp7 button+button{box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.36)}
.in6.o76 .gp7 button:active{background:rgba(255,255,255,.2)}
.in6.o76 .gp7 small{line-height:1.1}
html.kb .in6.o76 .gp7 button:focus-visible{outline:3px solid #FFD84D;outline-offset:2px}
html[data-skin="pro"] .in6.o76{background:#fff;box-shadow:inset 0 0 0 1.5px rgba(14,97,133,.34),0 8px 22px rgba(15,42,61,.12)}
html[data-skin="pro"] .in6.o76 .dn7{color:#0F2A3D;background:#F1F8F4;box-shadow:inset 0 -1.5px 0 rgba(31,157,107,.22)}
html[data-skin="pro"] .in6.o76 .up{background:none;box-shadow:none}
html[data-skin="pro"] .in6.o76 .gp7{background:none;box-shadow:none}
html[data-skin="pro"] .in6.o76 .gp7 button{background:#E9F2F7;color:#0E6185;box-shadow:inset 0 0 0 1.5px rgba(14,97,133,.3)}
html[data-skin="pro"] .in6.o76 .gp7 button+button{box-shadow:inset 0 0 0 1.5px rgba(14,97,133,.3)}
html[data-skin="pro"] .in6.o76 .gp7 button:active{background:#DCE9F1}
/* the video made Bigger: the one box on the large video */
html.bigv .vd.bigon .in6.o76{background:#15242F;box-shadow:0 12px 34px rgba(0,0,0,.42),inset 0 0 0 1.5px rgba(255,255,255,.3)}
html.bigv[data-skin="pro"] .vd.bigon .in6.o76{background:#fff;box-shadow:0 12px 34px rgba(0,0,0,.32),inset 0 0 0 1.5px rgba(14,97,133,.34)}
html.bigv .vd.bigon .in6.o76 .up,html.bigv[data-skin="pro"] .vd.bigon .in6.o76 .up{background:none;box-shadow:none}
html.bigv .vd.bigon .in6.o76 .gp7,html.bigv[data-skin="pro"] .vd.bigon .in6.o76 .gp7{background:none;box-shadow:none}
"""

d = get(src, 'hsi-doc')
# ---- 1. one box: a head, what is next, two buttons (the same class names as before)
d = rep(d, " h+='<div class=\"vd\"><div class=\"in6\"><div class=\"up\" style=\"--a:'+A7[0]+';--a-rgb:'+A7[1]+'\"><span class=\"up-l\">Up next</span>",
        " h+='<div class=\"vd\"><div class=\"in6 o76\"><div class=\"dn7\"><i aria-hidden=\"true\"><svg viewBox=\"0 0 24 24\"><path d=\"M6 12.6l3.9 3.9L18 8.2\"/></svg></i><span>Step&nbsp;'+(p+1)+' done</span></div>'+\n"
        "  '<div class=\"up\" style=\"--a:'+A7[0]+';--a-rgb:'+A7[1]+'\"><span class=\"up-l\">Up next</span>")
d = rep(d, "  '<div class=\"gp7\"><button type=\"button\" class=\"rc7\" tabindex=\"-1\" data-rp=\"'+p+'\"><span>Repeat step&nbsp;'+(p+1)+'</span></button>'+\n"
           "   '<button type=\"button\" class=\"rs7\" tabindex=\"-1\" data-rp=\"'+p+'\" aria-label=\"Repeat step '+(p+1)+' slowly, again and again\"><span>Repeat it slowly</span><small>again and again</small></button></div></div><ol class=\"tsk\">';",
        "  '<div class=\"gp7\"><button type=\"button\" class=\"rc7\" tabindex=\"-1\" data-rp=\"'+p+'\" aria-label=\"Watch step '+(p+1)+' again, one more time\"><span>Watch again</span><small>one more time</small></button>'+\n"
        "   '<button type=\"button\" class=\"rs7\" tabindex=\"-1\" data-rp=\"'+p+'\" aria-label=\"Watch step '+(p+1)+' slowly, on repeat\"><span>Watch slowly</span><small>on repeat</small></button></div></div><ol class=\"tsk\">';")
# ---- 1b. the same box on every step: the name has the room of the longest name at this width, so the buttons stay in one place
d = rep(d, "vis(P.in6,cv>.01); if(cv>.01){ if(P.in6._w!==P.tsk.offsetWidth){ P.in6._w=P.tsk.offsetWidth; P.in6.style.left=P.tsk.offsetLeft+'px'; P.in6.style.top=P.tsk.offsetTop+'px'; P.in6.style.width=P.tsk.offsetWidth+'px'; }",
        "vis(P.in6,cv>.01); if(cv>.01){ var k7=P.tsk.offsetWidth+(P.phn.classList.contains('big')?'B':''); if(P.in6._w!==k7){ P.in6._w=k7; P.in6.style.left=P.tsk.offsetLeft+'px'; P.in6.style.top=P.tsk.offsetTop+'px'; P.in6.style.width=P.tsk.offsetWidth+'px'; eq7(P); }")
d = rep(d, "var LV7=-1, FROM7='page', PV7=null;",
        "var LV7=-1, FROM7='page', PV7=null;\n"
        "function eq7(P){ var t=P.in6.querySelector('.up-t'), keep=t.textContent, mh=0, i; t.style.minHeight='';   /* the height of the longest step name at this width */\n"
        " for(i=0;i<NP;i++){ t.textContent=i<NP-1?PARTS[i+1].title:'Finish'; mh=Math.max(mh,t.offsetHeight); } t.textContent=keep; t.style.minHeight=mh+'px'; }")
# ---- 2. the box stays 8 s
d = rep(d, "var CPS=30, VL=1, TK7=1.2, CD7=6, HOLD=TK7+CD7,", "var CPS=30, VL=1, TK7=1.2, CD7=8, HOLD=TK7+CD7,")
d = rep(d, "then 6 s of the card; a repeat asked for on the card starts in 0.4 s */", "then 8 s of the box (about 18 words to read, and a choice); a repeat asked for on it starts in 0.4 s */")
# ---- 3. what is read out
d = rep(d, "sayRep(slow?'Repeating step '+(q+1)+' slowly, again and again. Tap Next to move on.':'Step '+(q+1)+' again.'); }",
        "sayRep(slow?'Step '+(q+1)+' slowly, on repeat. Tap Next to move on.':'Step '+(q+1)+' again, one more time.'); }")
d = rep(d, "+'. Or repeat step '+(x.p+1)+'.'); }", "+'. Or watch step '+(x.p+1)+' again.'); }")
# ---- 4. styles
d = rep(d, "/* while a step repeats, the step line is a banner */", CSS + "/* while a step repeats, the step line is a banner */")
for gone in ('Repeat step&nbsp;', '>Repeat it slowly<', '>again and again<', "slowly, again and again. Tap"):
    assert gone not in d, gone
out = put(src, 'hsi-doc', d)

rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[:2] == ['6.75', '6.74'], rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">6·75</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">22 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6·75): in How to sign in, the box at the end of a step is one box: Step done, Up next, and two buttons, Watch again and Watch slowly. '
       'It stays 8 seconds</span></span></div></li>')
out = out[:a] + ROW + out[a:]
n = out.count(OLD); out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace('6·75', OLD)
for o in ('preview/mockup-%s.html' % V, 'releases/GM_Early_Years_App_iPhone_v%s.html' % V):
    open(o, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
