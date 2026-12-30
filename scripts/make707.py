#!/usr/bin/env python3
"""7.07 MOCK-UP (from the 7.06 trial). Back and Next, the rest of `claude/PLAN_back_next_and_text_sizes.md` (the Project).
David, 30 Dec 2026: "yes please fix" (How to sign in and Check your NHS login), then "In the pending trial 706 and plan
back next and text sizes, address and fix all the identified issues", and, of the button at the end of How to sign in,
"can you change it so that it goes directly to the sign in troubleshooter?".

The rules (the same as Before you sign in got in 7.05; the structure map's four rules between pages are not changed):
  1. Next goes to the next thing, in order. It never jumps over something you have not seen.
  2. Back goes to the last thing you saw: the line before, the question before, or the END of the step or part before.
  3. After Back the guide WAITS: what you went back to is shown finished; nothing types again; nothing moves on until Next.
  4. A demonstration you go back to (here: one instruction's part of a step's video) plays once more, then waits.
  5. Back from a reply (a list of choices) goes to its question.
  A. Next on a question with no answer reads Skip.

A. `#hsi-doc` (How to sign in, both ways of running) and `#cnl-doc` (Check your NHS login), the same edits:
  - `S.hold` = waiting after Back: `vidTick` stops the clock and the video (the troubleshooter's question waits by
    itself, so `hold` lets it through there); no countdown on Next (`cdown`); no Pause (`upd`, `#tp` not `.watch`);
    `html.wait7` hides the typing cursor. `S.demo` / `S.demoT` = a part of the video playing once more after Back; at
    `S.demoT` `frame()` sets `S.hold`. `go()` clears all three, so every move forward plays as it always did.
  - `land7(s, from)` (beside BACK) = arrive at a stop by Back. The step's last stop (its box at the end; in the
    troubleshooter its question): shown and waiting. An instruction: its part of the video once more (the last
    instruction: on to the box), then it waits just before the next instruction would type.
  - BACK with no earlier stop in the step = the END of the step before (`land7` of its last stop). It used to be that
    step's title, which played the whole step again. From the end screen: the end of the last step, waiting.
  - A step reached by Back from another step: its words fade in over 0.26 s (`.ps.bk7`); the phone does not change (a
    step's last picture is the next step's first).
  - The box while it waits reads "Tap Next to start step n" (the words it already used when paused); in the
    run-through the step's last picture `img.e7` is shown on the phone, as the troubleshooter's question has it.
  - Test hooks: `PRES.stops(p)`, `PRES.hold()`, `PRES.demo()`.
  - `#hsi-doc` only: the end screen's "Still can't sign in? Get help" opens the Sign-in troubleshooter (`#signin`) from
    the run-through (it was Troubleshooting, `#s4`). In the troubleshooter's own results it is not changed.
  - The video is brought to the clock's place before the clock follows it (`vidTick`): a Next or Back tapped while
    the video was still starting used to leave the video where it was, and the clock went back to it (the tap was
    lost; seen in Install the App under load, and possible on a slow phone).
Going forward by waiting is not changed: every block lasts what it did (`PRES.B` is the same; the test checks it).

B. `#wel-doc` (the Welcome, with A handy tip), `#hvt-doc` (Find your team) and `#gmd-doc` (GM Early Years App Support):
  - Back to an earlier line: `me.hold` (the lines' clock does not run; `ctl()` hides Pause and the countdown,
    `html.wait7` hides the typing cursor); `ptsNext()` clears it. A finished screen counts as its last line, so Back on
    it shows the line before (it used to be a press that showed nothing, and then the guide moved on).
  - A part you go back to (`playPts` mode 'back', and 'whole' after the tip) is whole and WAITS; it is no longer paused
    (a paused screen showed Play). Back from a part's first line, during a title card, and on a question = `endOf()` the
    part before (it used to be `startPart()`, which played that part again). Find your team: Back from Your area =
    Part 1 whole and waiting.
  - `#gmd-doc`: a menu with nowhere for Next to go has Back only (`html.nonx #nn{visibility:hidden}`; its place is
    kept). Next used to tell the guide `next`, which opened the next page in page order: Accessibility.
  - Test hook `PRES.hold()`.
  The Sign-in troubleshooter's first screen (`#sig-doc`) and NHS login Support (`#nls-doc`) were walked and are right
  as they are. Every fixed page was walked too (Next then Back returns; Done goes back to where you came from).

C. `#ins-doc` (Install the App) is made again from `#hsi-doc` as it now is, the way Check your NHS login was at 6.81:
  its own title, `GRP.store`, `KEY` gmey-install-app (this visit only now), messages `ins:1`, its four `PARTS` as they
  were (the same videos, instructions and tips; not instruction-first), its own `TSQ` (the old questions, shortened to
  fit the box; No shows the old reply as the lead and one row to GM Early Years App Support), `PRE`, `AGT`, `AG` (the
  last screen's large button is Sign in and opens How to sign in, as it always did), a download arrow in the first
  screen's ring. It always asks after each step (`setMode(true)`). The guide: `fin` = `close`; the old lasting copy of
  its place is removed; Clear my answers clears this visit's; Search words made again.
  **The words of its first screen and of its box are drafts for David.** `check_install_app.py` (the old question
  pages) fails on it by design; `check_702.py` part 5 differs for Install the App by design.

usage: python3 scripts/make707.py            (reads preview/index.html, which must be the 7.06 trial)
Writes preview/mockup-7.07.html only.
checks (both must fail on 7.06): python3 scripts/check_back_next_steps.py URL [BEFORE_URL] [names] [quick]
                                 python3 scripts/check_back_next_parts.py URL [names]"""
import json, re, sys, pathlib
OLD, V = '7.06', '7.07'
ROOT = pathlib.Path(__file__).resolve().parent.parent
out = (ROOT / 'preview/index.html').read_text(encoding='utf-8')
assert '<span class="rv5-v">7.06</span>' in out and '<span class="rv5-v">7.07</span>' not in out, 'preview/index.html must be the 7.06 trial'


def R(d, a, b, n=1):
    assert d.count(a) == n, (a[:90], d.count(a)); return d.replace(a, b)


def edit(name, fn):
    global out
    m = re.search(r'(<script type="application/json" id="%s-doc">)(.*?)(</script>)' % name, out, re.S)
    d = fn(json.loads(m.group(2)))
    out = out[:m.start(2)] + json.dumps(d, ensure_ascii=False).replace('</', '<\\/') + out[m.end(2):]


# ======================================================================================================================
# A. How to sign in and Check your NHS login (steps with a video)
# ======================================================================================================================
LAND7 = r"""  if(tg>=0){ land7(st[tg],x.p); return; }
  if(x.p>0){ var ps7=partStops(x.p-1); land7(ps7[ps7.length-1],x.p); } else go(0,B[0].w,false); }   /* rule 2: the END of the step before, not its start */
 /* arrive at a stop by Back */
 function land7(s,from){ var b=s[0], y=B[b], a=stopsOf(b), j=a.indexOf(s[1]), Z=PS[y.p], cross=y.p!==from||cur().k==='end';
  go(b,s[1],true);
  if(j>=a.length-1){                                                                    // the end of the step: its box (the troubleshooter: its question), shown and waiting
   if(!TS){ S.hold=true; if(Z.e7&&!Z.e7.getAttribute('src')) Z.e7.setAttribute('src',Z.e7.getAttribute('data-src'));
    sayRep('Step '+(y.p+1)+' done. Up next: '+(y.p<NP-1?PARTS[y.p+1].title:'Finish')+'. Tap Next to carry on. Or watch step '+(y.p+1)+' again.'); } }
  else if(!S.dw){ S.demo=true; S.demoT=j===a.length-2?a[a.length-1]:s[2]-.02; }           // rule 4: this instruction's part of the video once more, then it waits
  if(cross&&!RM){ Z.el.classList.remove('bk7'); void Z.el.offsetWidth; Z.el.classList.add('bk7'); setTimeout(function(){ Z.el.classList.remove('bk7'); },420); }
  kk(); dirty=true; }
 PRES.stops=function(p){ return partStops(p); }; PRES.hold=function(){ return !!S.hold; }; PRES.demo=function(){ return !!S.demo; };"""
CSS7 = ("<style>/* Back to the end of the step before: its words fade in; the phone does not change */\n"
        "@keyframes bk7{from{opacity:0}}\n.ps.bk7 .hd,.ps.bk7 .in6,.ps.bk7 .tsk{animation:bk7 .26s ease-out}\n"
        "@media (prefers-reduced-motion:reduce){.ps.bk7 .hd,.ps.bk7 .in6,.ps.bk7 .tsk{animation:none}}\n"
        "/* while the guide waits after Back nothing is being typed, so there is no typing cursor */\nhtml.wait7 .ty i.cur::after{display:none}\n</style>\n</head>")


def steps(d, hsi):
    d = R(d, "var S={b:0,t:0,play:false,rel:false,ans:null,prevAns:null,tried:{},ret:9,", "var S={b:0,t:0,play:false,rel:false,ans:null,prevAns:null,tried:{},ret:9,hold:false,demo:false,demoT:0,")
    d = R(d, "S.h0=(x.k==='vd'&&fromTi7)?S.t:-99; S.rr=-1; S.c7=0; S.wh=-1; S.q7=0;",
          "S.h0=(x.k==='vd'&&fromTi7)?S.t:-99; S.rr=-1; S.c7=0; S.wh=-1; S.q7=0; S.hold=false; S.demo=false;   /* any move starts fresh; BACK sets hold or demo after it */")
    d = R(d, "\n if(tv<0){ S.t=Math.min(VL,S.t+dt);",
          "\n if(S.hold&&!(TS&&S.t>=qh7(x.p)-.001)){   /* after Back the guide waits: nothing plays and nothing moves on until Next */\n"
          "  if(!V.paused&&!V._pend){ try{ V.pause(); }catch(e){} }\n"
          "  if(tv>=tot){ var Q7=PARTS[x.p], en7=Q7.sg?Q7.sg[Q7.sg.length-1].c1:(V.duration||tot);   // the step's last picture\n"
          "   if(V.readyState>=1&&!V.seeking&&!V._pend&&Math.abs(V.currentTime-en7)>.35){ try{ V.currentTime=Math.max(0,en7-.04); }catch(e){} } }\n"
          "  return true; }\n"
          " if(tv<0){ S.t=Math.min(VL,S.t+dt);")
    d = R(d, " if(dirty){ dirty=false; render(); }\n requestAnimationFrame(frame);",
          " if(!REC&&S.demo&&S.t>=S.demoT){ S.t=S.demoT; S.demo=false; S.hold=true; dirty=true; }   /* played once more: now it waits */\n"
          " if(dirty){ dirty=false; render(); }\n requestAnimationFrame(frame);")
    # the video is brought to the clock's place before the clock follows it (a Next or Back tapped while the video was still starting used to leave the video where it was, and the clock went back to it: the tap was lost)
    d = R(d, "startVid(V,tv); return true; }\n  var ct=V.currentTime;",
          "startVid(V,tv); return true; }\n  var ct=V.currentTime;\n"
          "  if(Math.abs(ct-tv)>.6){ V._wait=(V._wait||0)+dt; if(!V._pend&&!V.seeking){ try{ V.currentTime=tv; }catch(e){} V._lt=tv-.002; } return true; }   /* not where the clock is: go there first */")
    if hsi:
        d = R(d, "startVid(V,g.v); return true; }\n  var c7=V.currentTime;",
              "startVid(V,g.v); return true; }\n  var c7=V.currentTime;\n"
              "  if(c7<s7.c0-.3||c7>s7.c1+.3){ V._wait=(V._wait||0)+dt; if(!V._pend&&!V.seeking){ try{ V.currentTime=g.v; }catch(e){} V._lt=g.v-.002; } return true; }   /* not in this instruction's part: go there first */")
    d = R(d, "if(TS||S.rep===x.p||S.rr>=0) return 0;", "if(TS||S.hold||S.rep===x.p||S.rr>=0) return 0;")
    d = R(d, "&&!(ASK7()||S.wh>=0", "&&!S.hold&&!(ASK7()||S.wh>=0")
    d = R(d, "function upd(){ var x=cur(), w=", "function upd(){ if(S.hold!==upd.hd){ upd.hd=S.hold; D.documentElement.classList.toggle('wait7',!!S.hold); }\n  var x=cur(), w=")
    d = R(d, "  if(tg>=0){ go(st[tg][0],st[tg][1],true); kk(); return; }\n  if(x.p>0){ go(bi('ti',x.p-1),0,true); kk(); } else go(0,B[0].w,false); }", LAND7)
    d = R(d, "s6=o===O.vd&&!S.play&&!REC?(", "s6=o===O.vd&&(!S.play||S.hold)&&!REC?(")
    if hsi:
        d = R(d, "if(P.e7) op(P.e7,ask7?ez(pr(C7,.3,.7)):0);", "if(P.e7) op(P.e7,ask7?ez(pr(C7,.3,.7)):(S.hold&&o===O.vd&&lv<0&&C7>=.85?1:0));   /* waiting at the step's end: its last picture */")
        d = R(d, "var h6=AGE.e1.querySelector('.go.help6'), no6=TS&&ov!=='todo'; if(h6&&h6._no!==no6){ h6._no=no6; h6.style.display=no6?'none':''; }",
              "var h6=AGE.e1.querySelector('.go.help6'), no6=TS&&ov!=='todo'; if(h6&&h6._no!==no6){ h6._no=no6; h6.style.display=no6?'none':''; }\n"
              " if(h6){ var hr7=TS?AG.help[1]:GUIDE+'#signin'; if(h6._hr!==hr7){ h6._hr=hr7; h6.setAttribute('href',hr7); } }   /* the run-through's end: the Sign-in troubleshooter finds the step that fails */")
    d = R(d, "</head>", CSS7)
    return d


edit('hsi', lambda d: steps(d, True))
edit('cnl', lambda d: steps(d, False))

# ======================================================================================================================
# B. The Welcome, Find your team and GM Early Years App Support (parts with typed lines, and menus)
# ======================================================================================================================
WAIT7 = "\n/* while the guide waits after Back nothing is being typed, so there is no typing cursor */\nhtml.wait7 .ty i.cur::after{display:none!important}\n"


def welcome(d):
    # Back during a title card, and Back on a question: the END of the part before (it used to play that part again)
    d = R(d, "if(tc){ var p=tc.p; if(p>0) startPart(p-1); else if(EMBED) tell({act:'back'}); return; }   // 5.77: the part before, from its start",
          "if(tc){ var p=tc.p; if(p>0) endOf(p-1); else if(EMBED) tell({act:'back'}); return; }   // rule 2: the end of the part before, waiting")
    d = R(d, "if(cur>0){ startPart(cur-1); return; }             // 5.77: the part before, from its start",
          "if(cur>0){ endOf(cur-1); return; }                // rule 2: the end of the part before, waiting")
    # Back to an earlier line: shown finished, and the guide waits (rule 3). A finished screen counts as its last line, so Back on it is never a press that shows nothing
    d = R(d, " st.forEach(function(x,i){ if(x<=me.lt+.05) k=i; });\n var until=k<0?0:k<n-1?me.rows[k+1].t0-.4:k===n-1?me.end:1e9, tg=k<0?-1:(me.lt<until?k-1:k);\n if(tg>=0){ me.seek(st[tg]); return; }\n"
          " if(me.p===SIDE&&SIDE>=0) sideBack(); else if(me.p>0) startPart(me.p-1); else if(EMBED) tell({act:'back'}); }",
          " st.forEach(function(x,i){ if(x<=me.lt+.05) k=i; }); if(k>=n) k=n-1;\n var until=k<0?0:k<n-1?me.rows[k+1].t0-.4:1e9, tg=k<0?-1:(me.lt<until?k-1:k);\n"
          " if(tg>=0){ me.hold=true; me.seek(st[tg]); return; }\n"
          " if(me.p===SIDE&&SIDE>=0) sideBack(); else if(me.p>0) endOf(me.p-1); else if(EMBED) tell({act:'back'}); }")
    # a part you go back to is whole and waits; it is no longer paused (a paused screen shows Play, and Next could not carry on from it)
    d = R(d, "me.hold=mode==='side';", "me.hold=mode==='side'||mode==='back'||mode==='whole';")
    d = R(d, "me.lt=rA; drawP(rA); if(mode==='back') setPlay(false); }", "me.lt=rA; drawP(rA); }")
    d = R(d, "$('#tp').classList.add('nav'); $('#tp').classList.toggle('watch',!ch); if(tc||ch) nfSet(0);",
          "var wt7=!tc&&!ch&&!!pp&&!!pp.hold; document.documentElement.classList.toggle('wait7',wt7);   /* waiting after Back: no Pause, no countdown */\n"
          " $('#tp').classList.add('nav'); $('#tp').classList.toggle('watch',!ch&&!wt7); if(tc||ch||wt7) nfSet(0);")
    d = R(d, "function ptsNext(){ var me=pp; if(!me) return; var nx=null;", "function ptsNext(){ var me=pp; if(!me) return; me.hold=false; var nx=null;")
    d = R(d, "window.PRES={", "window.PRES={hold:function(){ return !!(pp&&pp.hold); },")
    d = R(d, "</head>", "<style>" + WAIT7 + "</style>\n</head>")
    return d


def team(d):
    d = R(d, " st.forEach(function(x,i){ if(x<=me.lt+.05) k=i; });\n var until=k<0?0:k<n-1?me.rows[k+1].t0-.4:k===n-1?me.end:1e9, tg=k<0?-1:(me.lt<until?k-1:k);\n if(tg>=0) me.seek(st[tg]); else if(EMBED) tell({act:'leave'}); }",
          " st.forEach(function(x,i){ if(x<=me.lt+.05) k=i; }); if(k>=n) k=n-1;\n var until=k<0?0:k<n-1?me.rows[k+1].t0-.4:1e9, tg=k<0?-1:(me.lt<until?k-1:k);\n"
          " if(tg>=0){ me.hold=true; me.seek(st[tg]); } else if(EMBED) tell({act:'leave'}); }   /* rule 3: after Back the guide waits */")
    d = R(d, "if(mode==='back'||RM){ me.lt=rA; draw(rA); if(mode==='back') setPlay(false); }", "me.hold=mode==='back'; if(mode==='back'||RM){ me.lt=rA; draw(rA); }")
    d = R(d, "me.lp=loop(function(dt){ if(pp!==me) return false; if(!dt) return true; me.lt+=dt; draw(me.lt);", "me.lp=loop(function(dt){ if(pp!==me) return false; if(!dt||me.hold) return true; me.lt+=dt; draw(me.lt);")
    d = R(d, " if(w.p>0) startOf(w.p-1); else if(EMBED) tell({act:'leave'}); });", " if(w.p>0) endOf(w.p-1); else if(EMBED) tell({act:'leave'}); });   /* rule 2: the end of the part before (Part 1: its lines, whole and waiting) */")
    d = R(d, "$('#tp').classList.add('nav'); $('#tp').classList.toggle('watch',!ch); if(w.k!=='pts') nfSet(0);",
          "var wt7=w.k==='pts'&&!!pp&&!!pp.hold; document.documentElement.classList.toggle('wait7',wt7);   /* waiting after Back: no Pause, no countdown */\n"
          " $('#tp').classList.add('nav'); $('#tp').classList.toggle('watch',!ch&&!wt7); if(w.k!=='pts'||wt7) nfSet(0);")
    d = R(d, "function ptsNext(){ var me=pp; if(!me) return; var nx=null;", "function ptsNext(){ var me=pp; if(!me) return; me.hold=false; var nx=null;")
    d = R(d, "window.PRES={", "window.PRES={hold:function(){ return !!(pp&&pp.hold); },")
    d = R(d, "</head>", "<style>" + WAIT7 + "</style>\n</head>")
    return d


def appsupport(d):
    # a menu with nowhere for Next to go has Back only (Next used to open the next page in page order: Accessibility). Its place is kept, empty
    d = R(d, "$('#tp').classList.add('nav'); $('#tp').classList.toggle('watch',!ch); if(tc||ch) nfSet(0);",
          "var P7=p>=0?W_.parts[p]:null, X7=P7&&P7.qs?P7.qs[Q]:P7; document.documentElement.classList.toggle('nonx',!!P7&&!!P7.ask&&!(X7&&(X7.rec||P7.rec)));\n"
          " $('#tp').classList.add('nav'); $('#tp').classList.toggle('watch',!ch); if(tc||ch) nfSet(0);")
    d = R(d, "</head>", "<style>\n/* a menu has Back only: Next's place is kept, empty */\nhtml.nonx #nn{visibility:hidden}\n</style>\n</head>")
    return d


edit('wel', welcome)
edit('hvt', team)
edit('gmd', appsupport)

# ======================================================================================================================
# C. Install the App: made again from How to sign in as it now is (as Check your NHS login was at 6.81), so it is the
#    same design and follows the same rules. It always asks after each step (it is a help task, as the check is).
# ======================================================================================================================
PAT = r'(<script type="application/json" id="%s-doc">)(.*?)(</script>)'
def get(name): return json.loads(re.search(PAT % name, out, re.S).group(2))
def between(s, a, b): i = s.index(a); return i, s.index(b, i)


old = get('ins'); c = get('hsi')
c = R(c, '<title>How to sign in · mock-up 5.47 · GM Early Years App iPhone guide</title>', '<title>How to install the App · %s · GM Early Years App iPhone guide</title>' % OLD)
c = R(c, "var VERSION='5.47';", "var VERSION='%s';" % OLD)
c = R(c, "         app:{n:'GM Early Years App',a:['#EE5A92','238,90,146','214,46,108']}};",
      "         app:{n:'GM Early Years App',a:['#EE5A92','238,90,146','214,46,108']},\n         store:{n:'App Store',a:['#4C9DFF','76,157,255','24,108,226']}};")
c = R(c, "var KEY='gmey-how-to-sign-in';", "var KEY='gmey-install-app';")
c = R(c, "function tell(m){ m.hsi=1;", "function tell(m){ m.ins=1;")
c = R(c, "var m=e.data||{}; if(!m.hsi) return;", "var m=e.data||{}; if(!m.ins) return;")
# its four steps, as they are (their videos, instructions and tips are not changed)
i, j = between(old, 'var PARTS=[', '\n];'); parts = old[i:j + 3]
assert parts.count("vid:'g-inst2-") == 4 and 'tf:1' not in parts
i, j = between(c, 'var PARTS=[', '\n];'); c = c[:i] + parts + c[j + 3:]
# what the box asks after each step, and what No shows (the words are the old questions and their replies)
TSQ = """var TSQ=[
 {q:'Is the App Store open?', p:'Can’t find it? Swipe down in the middle of your Home Screen, type App Store, then tap it.',
  rows:[['Still need help?','GM Early Years App Support can help.','s5-gmdp']]},
 {q:'Can you see GM Early Years?', p:'Check the spelling, gm early years app, then tap search again.',
  rows:[['Still need help?','GM Early Years App Support can help.','s5-gmdp']]},
 {q:'Does the button say Open?', p:'Give it a little longer. Downloads need an internet connection.',
  rows:[['Still need help?','GM Early Years App Support can help.','s5-gmdp']]},
 {q:'Is Early Years on your Home Screen?', p:'Swipe down in the middle of your Home Screen and type Early Years.',
  rows:[['Still need help?','GM Early Years App Support can help.','s5-gmdp']]}
];
"""
i, j = between(c, 'var TSQ=[', '\n];'); c = c[:i] + TSQ.rstrip('\n') + c[j + 3:]
for pid in re.findall(r"'(s[45]-[a-z0-9-]+)'\]", TSQ): assert re.search(r'<section class="screen[^"]*" id="%s"' % pid, out), pid
# its own words: the first screen, the last screen
i, j = between(c, "var PRE={h:'How to sign in'", 'var PICO=')
c = c[:i] + """var PRE={h:'Install the App',s:'3 things to know',go:'When you’re ready, tap <b>Next</b> to start.',goPlain:'When you’re ready, tap Next to start.',
 pts:[['steps','[[4 short steps]] Watch each one, then do the same on your phone.'],
      ['auto','[[Each step moves on by itself]] Tap [Pause] if you need more time.'],
      ['key',{h:'Have these ready',rows:['Your [Apple ID] password','An [internet connection]']}]],
 ptsT:['ask','[[We ask if each step worked]] Tap [Yes] or [No].'],
 sub:{back:'Welcome back',res:'All 4 steps'}};
var AGT={ready:{h:'The App is installed',p:'Well done. Next, sign in to the App.'}};   /* every step answered Yes */
""" + c[j:]
i, j = between(c, "var AG={k:'You’re ready to sign in'", '/* ===================== icons')
c = c[:i] + """var AG={k:'Install the App',h:'Install the App',p:'Install the GM Early Years App from the App Store. It’s free.',
 between:function(n,t){return 'Step '+n+' done. Next: '+t+'.'},
 back:{h:'Install the App',p:function(n,t){return 'You got to Step '+n+': '+t+'.'}},
 res:{ready:{h:'The App is installed',p:'Well done. Next, sign in to the App.'},
      issue:{h:'Let’s sort this out',p:'Tap Get help next to the step that didn’t work.'},
      todo:{h:'Nearly there',p:'Tap Answer next to any step you skipped.'}},
 sign:['Sign in',GUIDE+'#s3'], help:['Get help',GUIDE+'#s5-gmdp']};


""" + c[j:]
c = R(c, """'">Still can’t sign in? Get help'+svg(ARR)+'</a></div>'+""", """'">Something not right? Get help'+svg(ARR)+'</a></div>'+""")
c = R(c, "setPlay(false); tell({act:'fin',ts:TS?1:0}); return; }", "setPlay(false); tell({act:'go',id:'s3'}); return; }")   # its last screen's large button is Sign in, and opens How to sign in, as it always did
c = R(c, "svg(PICO.signin)", """svg('<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>')""")   # the sign in the first screen's ring: a download arrow
c = R(c, " var sv=REC?null:load();\n", " setMode(true);   /* Install the App always asks after each step */\n var sv=REC?null:load();\n")
# its videos stay the size they were: the steps are measured with the bar as it is on a step (How to sign in measures on its first screen, where the bar is 38 px taller;
# its own instructions are short enough not to mind, Install the App's are longer and the video came out 4% smaller on the smaller iPhones)
c = R(c, " W=st.clientWidth; H=st.clientHeight;\n", " var up7=PGE.classList.contains('up'); if(up7) PGE.classList.remove('up'); W=st.clientWidth; H=st.clientHeight; if(up7) PGE.classList.add('up'); var H1=st.clientHeight;   /* H: the room on a step; H1: on the first screen */\n")
c = R(c, "PRE_E.b.style.height=Math.max(0,H-rt0-10)+'px';", "PRE_E.b.style.height=Math.max(0,H1-rt0-10)+'px';")
c = R(c, "<=H-rt0-12; }", "<=H1-rt0-12; }")
c = R(c, "  if(m.ts!=null&&setMode(!!m.ts)){ modeStart(); return; }", "  if(m.act==='start'&&cur().k==='end'){ fresh(); return; }   /* finished before: the first screen again */")
m = re.search(r'\.tp-ic-store\{[^}]*\}', old); assert m
c = R(c, "</head>", "<style>/* Install the App: the App Store's sign beside the line that names the screen reached */\n" + m.group(0) + "\n</style>\n</head>")
left = sorted(set(re.findall(r"[^'\"<>]{0,40}(?:[Ss]ign in|signed in|sign-in)[^'\"<>]{0,40}", c)))
m = re.search(PAT % 'ins', out, re.S); out = out[:m.start(2)] + json.dumps(c, ensure_ascii=False).replace('</', '<\\/') + out[m.end(2):]
# the guide: its end goes back to where you came from; its place is kept for this visit only; Clear my answers clears it
out = R(out, "  else if(m.act==='close'){ close(); gmBack(from&&from!=='inst'&&d.getElementById(from)?from:'s4-set'); }",
        "  else if(m.act==='close'||m.act==='fin'){ close(); gmBack(from&&from!=='inst'&&d.getElementById(from)?from:'s4-set'); }")
out = R(out, " if(location.hash==='#inst') setTimeout(open,0);\n})();",
        " try{ localStorage.removeItem('gmey-install-app'); }catch(e){}   /* its place is kept for this visit only now */\n if(location.hash==='#inst') setTimeout(open,0);\n})();")
out = R(out, "sessionStorage.removeItem('gmey-check-nhs-login'); }catch(e){}", "sessionStorage.removeItem('gmey-check-nhs-login'); sessionStorage.removeItem('gmey-install-app'); }catch(e){}")
# Search reads the new words
sys.path.insert(0, str(ROOT / 'scripts'))
from search_words import entries
PRESW = entries(out)
for e in PRESW: assert re.search(r'<section class="screen[^"]*" id="%s"' % re.escape(e['id']), out), e['id']
a = out.index('  var PRESW=['); b = out.index(';\n', a)
was = json.loads(out[a + len('  var PRESW='):b].replace('<\\/', '</')); assert [e['id'] for e in was] == [e['id'] for e in PRESW]
out = out[:a] + '  var PRESW=' + json.dumps(PRESW, ensure_ascii=False).replace('</', '<\\/') + out[b:]
t = [e for e in PRESW if e['id'] == 'inst'][0]['text']; assert 'Is the App Store open?' in t and 'Still need help?' in t, t[:300]
print('Search: entries whose words changed:', [e['id'] for e, w in zip(PRESW, was) if e != w])
print('Install the App: sign-in words left in its code:', [x.strip()[:70] for x in left][:12])

# ======================================================================================================================
# the version, and its row in the revision history (the 7.06 row keeps its number)
# ======================================================================================================================
row0 = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">7\.06</span>', out)
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">30 Dec 2026</span><span class="rv5-p">Mock-up. '
       'Back and Next in every section: Back goes to the last thing you saw (from the start of a step or part: the end of the one before); '
       'after Back the guide waits; a part of a video plays once more, then waits. Install the App in How to sign in’s design. '
       'GM Early Years App Support’s menu has Back only. At the end of How to sign in, Get help opens the Sign-in troubleshooter</span></span></div></li>')
out = out[:row0.start()] + '@@ROW@@' + out[row0.start():]
n = len(re.findall(r'(?<![\d.])7\.06(?!\d)', out)); assert n == out.count(OLD), (n, out.count(OLD))
keep = out.index('@@ROW@@'); e = out.index('</li>', keep) + 5
out = out[:keep].replace(OLD, V) + '@@ROW@@' + out[keep + 7:e] + out[e:].replace(OLD, V)
out = out.replace('@@ROW@@', ROW.replace('@@V@@', V))
assert re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out)[:4] == ['7.07', '7.06', '7.03', '6.92']
for nm in ('hsi', 'cnl', 'ins', 'bys', 'wel', 'hvt', 'sig', 'sup', 'gmd', 'nls'):
    json.loads(re.search(r'<script type="application/json" id="%s-doc">(.*?)</script>' % nm, out, re.S).group(1))
(ROOT / 'preview/mockup-7.07.html').write_text(out, encoding='utf-8'); print('written', V, f'{len(out.encode())/1e6:.2f} MB')
