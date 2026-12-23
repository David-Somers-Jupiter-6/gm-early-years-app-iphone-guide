#!/usr/bin/env python3
"""Mock-up from the mock-up before it. The Sign-in troubleshooter (page `signin`, reached from Troubleshooting), as agreed
with David from three idea pictures.

1. The first screen (`#sig-doc`): its title is **Troubleshooter** (was Let's sign in), "Sign-in, step by step" under it, the
   spanner in Troubleshooting's colour; plainer words; the two boxes share one style. The full name is too long for the one
   title size every presentation shares, so the bar at the bottom carries it (`barT`).
2. **How to sign in has two ways of running** (`#hsi-doc`, `TS`, `html.ts7`):
   - the main route (Find your team, Contents, the Welcome): the clean run-through, not changed;
   - opened from the troubleshooter: at the end of each step the box asks and **waits** (no timer): "Your turn. Do step n on
     your iPhone. Does it show this screen?" with Yes and No, and Watch again / Watch slowly under them. The step's last
     picture (`img.e7`, `clips/<vid>-end.jpg`) is on the phone beside it, ringed (`.phn.k7`).
     Yes = that step is done, on to the next. No = **What happened?** (`.wh7`): one plain list (`TSQ[p].rows`), each row
     opens its own help page; Back closes it. Next reads Skip while a question waits (`html.q7w`).
   The guide tells it which way (`ts` in the message that opens it): coming from `signin` = troubleshooter; from Find your
   team, Contents, the cover, the Welcome, Search or Settings = run-through; from anywhere else (a help page) = as it was.
   A change of way starts at its first screen. The saved place carries the way (`m`).
3. The questions were reviewed against the guide's own help pages (table sent to David): one question on six steps, the
   choices reworded, "I don't have an NHS login yet" added at step 3, "None of these" where it was missing, no menus as
   answers except step 2 (to check with David, with step 5's "The App can't find my account").

Check: scripts/check_troubleshooter_678.py URL   (must fail on the mock-up before)
Writes preview/mockup-V.html and releases/GM_Early_Years_App_iPhone_vV.html. The trial and live are untouched.
usage: python3 scripts/make678.py releases/GM_Early_Years_App_iPhone_v6.77.html"""
import json, re, sys
OLD, V = '6.77', '6.78'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:110], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)

# =====================================================================================================================
# 1. the first screen
# =====================================================================================================================
g = get(src, 'sig-doc')
g = rep(g, '<title>Let’s sign in · ', '<title>Sign-in troubleshooter · ')
g = rep(g, 'var W_={"title": "Let’s sign in", "parts": [{"tk": "Let’s sign in", "title": "Let’s sign in", "sub": "Here’s what happens", "bar": "Parts 1 and 2",',
        'var W_={"title": "Sign-in troubleshooter", "parts": [{"tk": "Troubleshooter", "title": "Troubleshooter", "barT": "Sign-in troubleshooter", "sub": "Sign-in, step by step", "bar": "Parts 1 and 2",')
g = rep(g, '"acc": ["#36C891", "54,200,145"], "bg": 3, "ri": "signin", "lead": "You’re ready to sign in. It takes [two short parts].", "help": "If anything doesn’t work, we’ll show you what to do, and who can help.",',
        '"acc": ["#D4306C", "212,48,108"], "bg": 3, "ri": "tool", "lead": "Let’s find what’s stopping you. It takes [two short parts].", "help": "If a step doesn’t work, we’ll show you what to do, and who can help.",')
g = rep(g, '"d": "5 quick checks, so signing in works first time."', '"d": "5 quick checks of your account details."')
g = rep(g, '"d": "7 short steps. Watch each one, then do the same.", "n": 0, "dd": {"done": "All 7 steps done. Tap to watch them again."}',
        '"d": "7 short steps. After each one, we ask if it worked.", "n": 0, "dd": {"done": "All 7 steps done. Tap to go through them again."}')
g = rep(g, 'var HEADS=["Let’s sign in", ', 'var HEADS=["Troubleshooter", ')
g = rep(g, "pgt.innerHTML='<b>'+esc(W_.parts[p].bar)+'</b>'+esc(W_.parts[p].title);", "pgt.innerHTML='<b>'+esc(W_.parts[p].bar)+'</b>'+esc(W_.parts[p].barT||W_.parts[p].title);")
g = rep(g, '</head>', '<style>/* the troubleshooter: the two parts share one box style; the one to start with keeps its outline and its tag */\n'
        'html[data-skin="pro"] .hc.rd.rec{background:#fff}\n</style></head>')
assert 'Let’s sign in' not in g
out = put(src, 'sig-doc', g)

# =====================================================================================================================
# 2. How to sign in: the troubleshooter's way of running
# =====================================================================================================================
d = get(src, 'hsi-doc')

# ---- the questions and the choices (reviewed against the help pages they open) ----
TSQ = r'''
/* The troubleshooter (opened from the Sign-in troubleshooter page): after each step the box asks, and waits.
   q = the question beside the step's last picture; p = the line that leads; rows = [what the carer would say, when to
   pick it, the help page it opens]. */
var TSQ=[
 {q:'Does it show this screen?', p:'It may be the text, or the page the link opens.',
  rows:[['I can’t find the text','No text with a link has come to your phone.','s4-activation'],
        ['A different page opened','You tapped the link, but it is not the sign-in page.','s4-help']]},
 {q:'Does it show this screen?', p:'It may be NHS login, or the page before it.',
  rows:[['Nothing happened when I tapped','You tapped Continue to NHS login, but the page did not change.','s4-help'],
        ['An NHS page opened, but not this one','NHS login shows a problem.','s4-nhs']]},
 {q:'Does it show this screen?', p:'It is usually the email address or the password.',
  rows:[['I don’t have an NHS login yet','You have never set one up.','s4-setup'],
        ['I’ve forgotten my password','You are not sure of your password. You can reset it.','s4-pw'],
        ['NHS login shows an error','You typed both, but it won’t let you in.','s4-cannot'],
        ['None of these','NHS login Support can help.','s5-2']]},
 {q:'Did your security code work?', p:'NHS login sends the code by text to your mobile.',
  rows:[['No code arrived','You waited, but no text with a code came.','s4-code'],
        ['My mobile number has changed','Your number has changed, or you no longer have that phone.','s4-mobile'],
        ['None of these','NHS login Support can help.','s5-2']]},
 {q:'Does it show this screen?', p:'You should now be back in the GM Early Years App.',
  rows:[['I’m still on an NHS login page','NHS login has not sent you back to the App.','s5-2'],
        ['The App can’t find my account','Your App account and your NHS login may not match.','s4-problems'],
        ['None of these','Email GM Early Years App Support.','s4-help']]},
 {q:'Does it show this screen?', p:'The App sends its own code to the phone number it shows.',
  rows:[['The phone number isn’t mine','It shows someone else’s number, such as your partner’s.','s4-1b'],
        ['No App code arrived','You tapped Send Code, but no code came.','s4-appcode'],
        ['None of these','Email GM Early Years App Support.','s4-help']]},
 {q:'Does it show this screen?', p:'It may be how your App account is set up.',
  rows:[['Still need help?','Email GM Early Years App Support. Tell them it was step 7.','s4-help']]}
];
function tsBox(p){ var T=TSQ[p];   /* in the box at the end of a step */
 return '<div class="yt7"><i aria-hidden="true">'+svg(PHONE)+'</i><span>Your turn</span></div>'+
  '<div class="q7"><p class="q7a">Do step&nbsp;'+(p+1)+' on your iPhone.</p><p class="q7b">'+esc(T.q)+'</p>'+
  '<div class="yn7"><button type="button" class="a7" data-yn="1" data-p="'+p+'" tabindex="-1">Yes</button><button type="button" class="a7" data-yn="0" data-p="'+p+'" tabindex="-1">No</button></div></div>'; }
function tsPanel(p){ var T=TSQ[p];   /* What happened? One plain list; each row opens its help page */
 return '<div class="wh7" role="group" aria-label="What happened?"><h3>What happened?</h3><p class="wh7-p">'+esc(T.p)+'</p><div class="wl7">'+
  T.rows.map(function(r){ return '<a class="wr7" tabindex="-1" href="'+GUIDE+'#'+r[2]+'"><b>'+esc(r[0])+'</b><small>'+esc(r[1])+'</small>'+svg('<path d="M9 5l7 7-7 7"/>')+'</a>'; }).join('')+'</div></div>'; }
'''
d = rep(d, "/* 6.13: the introduction, in the same style as every presentation's first part, and the title for the screens that had none */\nvar PRE={",
        TSQ + "/* 6.13: the introduction, in the same style as every presentation's first part, and the title for the screens that had none */\nvar PRE={")

# ---- the opening: its second point says what happens in this way of running ----
d = rep(d, "      ['key','Have ready: your [Activation Link] text, and your NHS login email and password.']],\n sub:{back:'Welcome back',res:'All 7 steps'}};",
        "      ['key','Have ready: your [Activation Link] text, and your NHS login email and password.']],\n"
        " ptsT:['ask','After each step, we ask if it worked. Tap [Yes] or [No].'],   /* the troubleshooter: in place of the second point */\n"
        " sub:{back:'Welcome back',res:'All 7 steps'}};\nvar AGT={ready:{h:'Well done',p:'You’re signed in to the App.'}};   /* the troubleshooter: every step answered Yes */")
d = rep(d, "PRE.T=PRE.pts.map(function(x){ return typed(x[1]); });",
        "PRE.L=[PRE.pts[0],PRE.pts[1],PRE.ptsT,PRE.pts[2]]; PRE.T=PRE.L.map(function(x){ return typed(x[1]); }); PRE.T[1].m=0; PRE.T[2].m=1;   /* m: 0 = the run-through only, 1 = the troubleshooter only */")
d = rep(d, "'<div class=\"pr-b\"><ol class=\"pr-l\">'+PRE.pts.map(function(x,i){ return '<li class=\"pr-p\"><span class=\"pr-i\" aria-hidden=\"true\">'",
        "'<div class=\"pr-b\"><ol class=\"pr-l\">'+PRE.L.map(function(x,i){ return '<li class=\"pr-p'+(PRE.T[i].m===0?' m0':PRE.T[i].m===1?' m1':'')+'\"><span class=\"pr-i\" aria-hidden=\"true\">'")
d = rep(d, "(function(){ var T=.45; PRE.T.forEach(function(X){ var s=X.plain, times=[], tt=T;",
        "(function(){ var T=.45, T1=0, E1=0; PRE.T.forEach(function(X){ if(X.m===0) T1=T; if(X.m===1){ E1=T; T=T1; }   /* the two second points share one place in time */\n  var s=X.plain, times=[], tt=T;")
d = rep(d, "  X.tm={t0:T,times:times,te:tt,h0:tt+.2}; T=tt+.85; });", "  X.tm={t0:T,times:times,te:tt,h0:tt+.2}; T=tt+.85; if(X.m===1) T=Math.max(T,E1); });")

# ---- each step's page: the box's question, the step's last picture, the list of choices ----
d = rep(d, """ var h='<section class="ps" data-p="'+p+'" style="--a:'+A[0]+';--a-rgb:'+A[1]+'" aria-label=""",
        """ var h='<section class="ps" data-p="'+p+'" style="--a:'+A[0]+';--a-rgb:'+A[1]+';--ad-rgb:'+A[2]+'" aria-label=""")
d = rep(d, """<span class="up-s">'+(N7?'Starts in a moment':'Finishes in a moment')+'</span></div>'+
  '<div class="gp7">""", """<span class="up-s">'+(N7?'Starts in a moment':'Finishes in a moment')+'</span></div>'+tsBox(p)+
  '<div class="gp7">""")
d = rep(d, """  '<img class="p7" alt="" aria-hidden="true" src="'+CLIPS+P.vid+'.jpg?v='+VERSION+'">'+""",
        """  '<img class="p7" alt="" aria-hidden="true" src="'+CLIPS+P.vid+'.jpg?v='+VERSION+'">'+
  '<img class="e7" alt="" aria-hidden="true" decoding="async" data-src="'+CLIPS+P.vid+'-end.jpg?v='+VERSION+'">'+""")
d = rep(d, """ h+='<div class="qz"><div class="qcs">';""", """ h+=tsPanel(p);
 h+='<div class="qz"><div class="qcs">';""")
d = rep(d, "  vd:$('.vd',el),in6:$('.in6',el),inf:$('.in6 .up-b i',el),",
        "  e7:$('.e7',el),wh:$('.wh7',el),whr:$$('.wr7',el),yn:$$('.a7',el),q7b:$('.q7b',el),\n  vd:$('.vd',el),in6:$('.in6',el),inf:$('.in6 .up-b i',el),")

# ---- the state ----
d = rep(d, "rr:-1,rrs:false,c7:0,e7:false},dirty=true;", "rr:-1,rrs:false,c7:0,e7:false,wh:-1,wha:0,whp:-1,q7:0},dirty=true;")
d = rep(d, "function save(){ if(REC) return; try{ var sb=S.b; if(B[sb].k==='vd'&&S.t>=VL+PARTS[B[sb].p].total) sb=Math.min(B.length-1,sb+1);",
        """/* The troubleshooter. TS = How to sign in was opened from it. S.wh = the step whose "What happened?" list is open (wha: how
   far open, whp: the step it belongs to); S.q7 = this step's question has been reached. */
var TS=false, QH7=.9;
function qh7(p){ return VL+PARTS[p].total+TK7+QH7; }   /* when a step's question waits: its box has come */
function ASK7(){ var x=cur(); return TS&&x.k==='vd'&&S.rep!==x.p&&S.rr<0&&S.wh<0&&S.t>=qh7(x.p)-.001; }
function setMode(on){ on=!!on; if(on===TS) return false; TS=on; D.documentElement.classList.toggle('ts7',TS);
 PS.forEach(function(Z){ if(TS&&Z.e7&&!Z.e7.getAttribute('src')) Z.e7.setAttribute('src',Z.e7.getAttribute('data-src')); Z.in6._w=null; Z.wh._k=null; });
 dirty=true; return true; }
/* the other way of running starts at its first screen, and the page is measured there, as it is when the guide opens
   (the room above the bar is not the same on every screen, so measuring part-way would give the video another size) */
function modeStart(){ S.res=blankRes(); S.resume=-1; S.rep=-1; forget(); go(0,0,false); render(); fit(); dirty=true; }
function RES7(k){ return TS&&k==='ready'?AGT.ready:AG.res[k]; }
function save(){ if(REC) return; try{ var sb=S.b; if(!TS&&B[sb].k==='vd'&&S.t>=VL+PARTS[B[sb].p].total) sb=Math.min(B.length-1,sb+1);""")
d = rep(d, "sessionStorage.setItem(KEY,JSON.stringify({b:sb,res:S.res,v:3,p:x.k==='ag'?-1:x.p,end:x.k==='end'}));",
        "sessionStorage.setItem(KEY,JSON.stringify({b:sb,res:S.res,v:3,p:x.k==='ag'?-1:x.p,end:x.k==='end',m:TS?1:0}));")
d = rep(d, "S.pv=(B[nb5].k==='ti'&&nb5!==S.b)?{b:S.b,t:S.t,ans:S.prevAns,rep:S.rep,rr:S.rr}:null;",
        "S.pv=(B[nb5].k==='ti'&&nb5!==S.b)?{b:S.b,t:S.t,ans:S.prevAns,rep:S.rep,rr:S.rr,wh:S.wh>=0}:null;")
d = rep(d, "S.h0=(x.k==='vd'&&fromTi7)?S.t:-99; S.rr=-1; S.c7=0;", "S.h0=(x.k==='vd'&&fromTi7)?S.t:-99; S.rr=-1; S.c7=0; S.wh=-1; S.q7=0;")
d = rep(d, " if(x.k==='end') S.res=PARTS.map(function(P){return P.qs.map(function(){return 'ok'})});",
        " if(x.k==='end'&&!TS) S.res=PARTS.map(function(P){return P.qs.map(function(){return 'ok'})});")
d = rep(d, " if(x.k==='ag') s=S.resume>0?AG.back.h:PRE.h+'. '+PRE.s+'. '+PRE.T.map(function(X){return X.plain}).join(' ')+' '+PRE.goPlain;",
        " if(x.k==='ag') s=S.resume>0?AG.back.h:PRE.h+'. '+PRE.s+'. '+PRE.T.filter(function(X){return X.m==null||X.m===(TS?1:0)}).map(function(X){return X.plain}).join(' ')+' '+PRE.goPlain;")
d = rep(d, "AG.res[overall()]", "RES7(overall())", 2)
d = rep(d, "AG.res[ov]", "RES7(ov)", 3)

# ---- Yes, No, the list ----
d = rep(d, "function answer(qi,oi){\n var x=cur(); if(x.k!=='q'||x.i!==qi||S.ans) return;",
        """/* the troubleshooter's answers */
function tsAsk(p,list){ unlockAll(); go(bi('vd',p),qh7(p),true); if(list){ S.wh=p; S.whp=p; } dirty=true; }   /* straight to a step's question (or its list of choices) */
function tsYes(p){ var x=cur(); if(!TS||x.k!=='vd'||x.p!==p||!ASK7()) return; unlockAll(); S.res[p]=S.res[p].map(function(){return 'ok'}); S.play=true;
 if(p<NP-1) go(bi('ti',p+1),0,true); else go(B.length-1,0,true); kick(); }
function tsNo(p){ var x=cur(); if(!TS||x.k!=='vd'||x.p!==p||!ASK7()) return; unlockAll(); S.res[p]=S.res[p].map(function(){return {r:'no'}}); save();
 S.wh=p; S.whp=p; dirty=true; var T=TSQ[p]; sayRep('What happened? '+T.p+' '+T.rows.map(function(r){return r[0]+'. '+r[1]}).join(' '));
 setTimeout(function(){ try{ if(S.wh===p) PS[p].whr[0].focus({preventScroll:true}); }catch(e){} },380); }
function closeWh(){ var p=S.wh; if(p<0) return; S.wh=-1; dirty=true; setTimeout(function(){ try{ PS[p].yn[1].focus({preventScroll:true}); }catch(e){} },260); }
function answer(qi,oi){
 var x=cur(); if(x.k!=='q'||x.i!==qi||S.ans) return;""")

# ---- the clock: the question waits ----
d = rep(d, " if(S.res[x.p][0]!=='ok'){ S.res[x.p]=S.res[x.p].map(function(){return 'ok'}); save(); }",
        " if(!TS&&S.res[x.p][0]!=='ok'){ S.res[x.p]=S.res[x.p].map(function(){return 'ok'}); save(); }")
d = rep(d, "S.c7=1; sayRep('Step '+(x.p+1)+' done. Up next: '+(x.p<NP-1?PARTS[x.p+1].title:'Finish')+'. Or watch step '+(x.p+1)+' again.'); }",
        "S.c7=1; sayRep(TS?'Your turn. Do step '+(x.p+1)+' on your iPhone. '+TSQ[x.p].q+' Tap Yes or No. Or watch step '+(x.p+1)+' again.':'Step '+(x.p+1)+' done. Up next: '+(x.p<NP-1?PARTS[x.p+1].title:'Finish')+'. Or watch step '+(x.p+1)+' again.'); }")
d = rep(d, " if(S.t>=x.d) next(true); return true;\n}",
        """ if(TS){ var q7=qh7(x.p); if(S.t>=q7){ S.t=q7;   /* the troubleshooter: the question waits for Yes or No; nothing moves on by itself */
   if(!V.paused&&!V._pend){ try{ V.pause(); }catch(e){} }
   if(!S.q7){ S.q7=1; var bg7=PS[x.p].phn, bb7=bg7.classList.contains('big')?bg7.querySelector('.bgb'):null; if(bb7) bb7.click(); } }   /* the question needs the phone beside it: a video made Bigger goes back */
  return true; }
 if(S.t>=x.d) next(true); return true;
}""")
d = rep(d, " if(!REC){\n  var x=cur();\n  if(S.ans){ S.ans.at+=dt;",
        " if(!REC){\n  var x=cur();\n  var w7=S.wh>=0?1:0; if(S.wha!==w7){ S.wha=RM?w7:(w7>S.wha?Math.min(1,S.wha+dt/.3):Math.max(0,S.wha-dt/.22)); dirty=true; }   /* the list of choices opens and closes */\n  if(S.ans){ S.ans.at+=dt;")

# ---- drawing ----
d = rep(d, " for(i=0;i<NP;i++){ t.textContent=i<NP-1?PARTS[i+1].title:'Finish'; mh=Math.max(mh,t.offsetHeight); } t.textContent=keep; t.style.minHeight=mh+'px'; }",
        """ for(i=0;i<NP;i++){ t.textContent=i<NP-1?PARTS[i+1].title:'Finish'; mh=Math.max(mh,t.offsetHeight); } t.textContent=keep; t.style.minHeight=mh+'px';
 /* the troubleshooter: every step's question takes the room of the longest; a short screen gives up the first line, then the buttons' second lines */
 var q=P.q7b, kq=q.textContent, qh=0; q.style.minHeight=''; TSQ.forEach(function(T){ q.textContent=T.q; qh=Math.max(qh,q.offsetHeight); }); q.textContent=kq; q.style.minHeight=qh+'px';
 P.in6.classList.remove('k1','k2'); if(TS&&!P.phn.classList.contains('big')){ var av=P.vd.offsetHeight; if(P.in6.offsetHeight>av) P.in6.classList.add('k1'); if(P.in6.offsetHeight>av) P.in6.classList.add('k2'); } }""")
d = rep(d, "var k7=P.tsk.offsetWidth+(P.phn.classList.contains('big')?'B':''); if(P.in6._w!==k7){",
        "var k7=P.tsk.offsetWidth+(P.phn.classList.contains('big')?'B':'')+(TS?'T'+P.vd.offsetHeight:''); if(P.in6._w!==k7){")
d = rep(d, "  op(P.cv7,cov7?1:Math.max(lp7,rq7));",
        """  op(P.cv7,cov7?1:Math.max(lp7,rq7));
  /* the troubleshooter: the step's last picture on the phone while its question waits, and a ring round the phone */
  var ask7=TS&&o===O.vd&&!rep7&&rr7<0, qon7=ask7&&lv<0&&C7>=QH7-.001;
  if(P.e7) op(P.e7,ask7?ez(pr(C7,.3,.7)):0);
  var kr7=ask7&&lv<0&&C7>=.45; if(P.phn._k7!==kr7){ P.phn._k7=kr7; P.phn.classList.toggle('k7',kr7); }""")
d = rep(d, "  if(P.rc7){ var on7=cv>.5&&lv<0&&x.k!=='end'; if(P.rc7._on!==on7){ P.rc7._on=on7; P.rc7.tabIndex=P.rs7.tabIndex=on7?0:-1; } }",
        "  if(P.rc7){ var on7=cv>.5&&lv<0&&x.k!=='end'; if(P.rc7._on!==on7){ P.rc7._on=on7; P.rc7.tabIndex=P.rs7.tabIndex=on7?0:-1; }\n"
        "   var yn7=on7&&TS&&S.wh<0; if(P.in6._yn!==yn7){ P.in6._yn=yn7; P.yn.forEach(function(b7){ b7.tabIndex=yn7?0:-1; }); } }")
d = rep(d, "  var paused=o===O.vd&&!S.play&&!REC&&lv<0; vis(P.vpl,paused);", "  var paused=o===O.vd&&!S.play&&!REC&&lv<0&&!qon7; vis(P.vpl,paused);")
d = rep(d, " // ---- did it work? ----\n vis(P.qz,o>=O.q0);",
        """ // ---- the troubleshooter: What happened? The step's page makes way for one list of choices ----
 var whOld=lv>=0&&!!PV7&&!!PV7.wh, wq=whOld?1-ez(pr(lv,0,.25)):(lv<0&&o===O.vd&&S.whp===P.p?ez(S.wha):0);
 if(whOld||wq>.995) vis(P.vd,false); else if(wq>0&&vOn) fx(P.vd,1-wq,0,-6*wq,1,0);
 vis(P.wh,wq>.01);
 if(wq>.01){ var kw=P.vd.offsetTop+'x'+P.vd.offsetHeight+'x'+W;
  if(P.wh._k!==kw){ P.wh._k=kw; P.wh.style.top=P.vd.offsetTop+'px'; P.wh.classList.remove('t1','t2','t3'); ['t1','t2','t3'].forEach(function(c7){ if(P.wh.offsetHeight>P.vd.offsetHeight) P.wh.classList.add(c7); }); }
  fx(P.wh,wq,0,10*(1-wq),1,0); }
 var ron=wq>.5&&lv<0; if(P.wh._on!==ron){ P.wh._on=ron; P.whr.forEach(function(a7){ a7.tabIndex=ron?0:-1; }); }

 // ---- did it work? ----
 vis(P.qz,o>=O.q0);""")
d = rep(d, " if(R6._i6!==in6){ R6._i6=in6; R6.classList.toggle('in6s',in6); }",
        " var aq7=ASK7()||S.wh>=0; if(R6._q7!==aq7){ R6._q7=aq7; R6.classList.toggle('q7w',aq7); }   /* a question waits: Next reads Skip, no Pause */\n if(R6._i6!==in6){ R6._i6=in6; R6.classList.toggle('in6s',in6); }")

d = rep(d, " var sg=AGE.e1.querySelector('.go.sign'), want=ov==='issue'?AG.help:AG.sign;",
        " var h6=AGE.e1.querySelector('.go.help6'), no6=TS&&ov!=='todo'; if(h6&&h6._no!==no6){ h6._no=no6; h6.style.display=no6?'none':''; }   /* the troubleshooter's results: Get help is already there, or every step was Yes */\n"
        " var sg=AGE.e1.querySelector('.go.sign'), want=ov==='issue'?AG.help:AG.sign;")
# (b) the guide is told which way it ran, so only the troubleshooter's "every step Yes" ticks it as done
d = rep(d, "tell({act:'state',b:S.b,n:B.length,k:x.k,", "tell({act:'state',ts:TS?1:0,b:S.b,n:B.length,k:x.k,")
d = rep(d, "var x=cur(), ov=overall(), sig=S.b+'|'+ov+'|'+S.rel+'|'+S.resume;", "var x=cur(), ov=overall(), sig=S.b+'|'+ov+'|'+S.rel+'|'+S.resume+'|'+TS;")

# ---- taps ----
d = rep(d, " var r7=e.target.closest('.rc7'); if(r7){ repeatStep(+r7.getAttribute('data-rp'),false); return; }",
        " var a7=e.target.closest('.a7'); if(a7){ var p7=+a7.getAttribute('data-p'); if(a7.getAttribute('data-yn')==='1') tsYes(p7); else tsNo(p7); return; }\n"
        " var r7=e.target.closest('.rc7'); if(r7){ repeatStep(+r7.getAttribute('data-rp'),false); return; }")
d = rep(d, " var an=e.target.closest('.pill.ans'); if(an){ var p=+an.getAttribute('data-p'), q=partStatus(p).q; go(bi('q',p,q<0?0:q),0,true); return; }",
        " var an=e.target.closest('.pill.ans'); if(an){ var p=+an.getAttribute('data-p'), q=partStatus(p).q; if(TS){ tsAsk(p,false); return; } go(bi('q',p,q<0?0:q),0,true); return; }")
d = rep(d, "D.addEventListener('visibilitychange',function(){ if(D.hidden&&cur().k!=='ag'&&cur().k!=='q') setPlay(false) });",
        "D.addEventListener('visibilitychange',function(){ if(D.hidden&&cur().k!=='ag'&&cur().k!=='q'&&!ASK7()&&S.wh<0) setPlay(false) });   /* a question that waits is not paused: the carer leaves to do the step */")
d = rep(d, " D.addEventListener('click',function(e){ var a=e.target.closest&&e.target.closest('a[href]'); if(!a) return; var m=/^index\\.html#(.+)$/.exec(a.getAttribute('href')||''); if(!m) return;",
        " D.addEventListener('click',function(e){ var a=e.target.closest&&e.target.closest('a[href]'); if(!a) return;\n"
        "  if(TS&&a.classList.contains('help')&&a.closest('.ag-i')){ e.preventDefault(); e.stopPropagation(); tsAsk(+a.closest('.ag-i').getAttribute('data-p'),true); return; }   /* the troubleshooter's results: Get help = that step's list of choices */\n"
        "  var m=/^index\\.html#(.+)$/.exec(a.getAttribute('href')||''); if(!m) return;")
d = rep(d, " window.addEventListener('message',function(e){ if(e.source!==window.parent) return; var m=e.data||{}; if(!m.hsi) return;\n  if(m.act==='start'){",
        " window.addEventListener('message',function(e){ if(e.source!==window.parent) return; var m=e.data||{}; if(!m.hsi) return;\n"
        "  if(m.ts!=null&&setMode(!!m.ts)){ modeStart(); return; }   /* the other way of running: from its first screen */\n"
        "  if(TS&&S.wh>=0&&(m.act==='start'||m.act==='resume')){ S.wh=-1; S.wha=0; S.whp=-1; dirty=true; }   /* back from a help page: the step's question again */\n"
        "  if(m.act==='start'){")

# ---- the bar ----
d = rep(d, "  if(x.k==='vd'){ if(S.rep===x.p||S.rr>=0) return 0; var P=PARTS[x.p];", "  if(x.k==='vd'){ if(TS||S.rep===x.p||S.rr>=0) return 0; var P=PARTS[x.p];")
d = rep(d, "  if(x.k==='end'){ fwd(); return; }\n  if((x.k==='vd'||x.k==='ti')&&S.rep===x.p){",
        "  if(x.k==='end'){ fwd(); return; }\n"
        "  if(TS&&x.k==='vd'&&S.rep===x.p){ S.rep=-1; go(S.b,qh7(x.p),true); return; }   /* the troubleshooter, a step repeating: Next = its question */\n"
        "  if((x.k==='vd'||x.k==='ti')&&S.rep===x.p){")
d = rep(d, "  if(x.k==='ag'){ setPlay(false); tell({act:'close'}); return; }\n  unlockAll();",
        "  if(x.k==='ag'){ setPlay(false); tell({act:'close'}); return; }\n  if(S.wh>=0){ closeWh(); return; }   /* the list of choices: Back = the question */\n  unlockAll();")
d = rep(d, " (function upd(){ var x=cur(), w=x.k==='ti'||x.k==='pt'||x.k==='gx'||x.k==='vd'||x.k==='out';",
        " (function upd(){ var x=cur(), w=(x.k==='ti'||x.k==='pt'||x.k==='gx'||x.k==='vd'||x.k==='out')&&!(ASK7()||S.wh>=0);   /* nothing to pause while a question waits */")
d = rep(d, "PRES.total=function(p){return PARTS[p].total});",
        "PRES.total=function(p){return PARTS[p].total},PRES.QH=QH7,PRES.ts=function(){return TS},PRES.setTS=function(v){ if(setMode(v)) modeStart(); },"
        "PRES.asking=function(){return ASK7()},PRES.wh=function(){return S.wh},PRES.yes=function(){var x=cur(); tsYes(x.p)},PRES.no=function(){var x=cur(); tsNo(x.p)},PRES.rows=function(p){return TSQ[p].rows});")

# ---- start-up: the saved place carries the way of running ----
d = rep(d, " if(sv){ S.res=sv.res; S.resume=sv.b; go(0,0,false); }", " if(sv){ if(sv.m) setMode(true); S.res=sv.res; S.resume=sv.b; go(0,0,false); }")

# ---- Next reads Skip while the question waits ----
d = rep(d, "  if(sp){ var ask=R.classList.contains('q-ask'), t=sp.textContent;", "  if(sp){ var ask=R.classList.contains('q-ask')||R.classList.contains('q7w'), t=sp.textContent;")

# ---- the styles ----
CSS = r'''<style>/* The troubleshooter (How to sign in opened from the Sign-in troubleshooter page) */
.pr-p.m1{display:none} html.ts7 .pr-p.m0{display:none} html.ts7 .pr-p.m1{display:flex}
/* the box at the end of a step asks, and waits */
.in6.o76 .yt7,.in6.o76 .q7{display:none}
html.ts7 .in6.o76 .dn7,html.ts7 .in6.o76 .up{display:none}
html.ts7 .in6.o76 .yt7{display:flex;align-items:center;gap:7px;padding:11px 10px 10px;font:700 16.5px/1.1 "Source Sans 3",system-ui,sans-serif;color:#fff;background:rgba(var(--a-rgb),.2);box-shadow:inset 0 -1.5px 0 rgba(var(--a-rgb),.42)}
.in6.o76 .yt7 i{flex:none;display:grid;place-items:center;width:21px;height:21px;border-radius:50%;background:rgb(var(--ad-rgb));color:#fff}
.in6.o76 .yt7 svg{width:13px;height:13px;fill:none;stroke:currentColor;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
html.ts7 .in6.o76 .q7{display:block;padding:12px 11px 14px}
.q7a{margin:0 0 7px;font:400 16px/1.3 "Source Sans 3",system-ui,sans-serif;color:#DDE6ED}
.q7b{margin:0 0 11px;font:800 18px/1.2 Montserrat,sans-serif;color:#fff}
.yn7{display:flex;gap:8px}
.a7{flex:1 1 0;min-width:0;height:46px;margin:0;padding:0;border:0;border-radius:13px;background:rgba(255,255,255,.12);box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.55);color:#fff;font:800 17px/1 Montserrat,sans-serif;text-align:center;cursor:pointer;-webkit-tap-highlight-color:transparent}
.a7:active{background:rgba(255,255,255,.24)}
html.kb .a7:focus-visible{outline:3px solid #FFD84D;outline-offset:2px}
html[data-skin="pro"].ts7 .in6.o76 .yt7{color:#0F2A3D;background:rgba(var(--a-rgb),.14);box-shadow:inset 0 -1.5px 0 rgba(var(--a-rgb),.32)}
html[data-skin="pro"] .q7a{color:#33485A}
html[data-skin="pro"] .q7b{color:#0F2A3D}
html[data-skin="pro"] .a7{background:#fff;color:#0E6185;box-shadow:inset 0 0 0 1.5px rgba(14,97,133,.5)}
html[data-skin="pro"] .a7:active{background:#EEF4F8}
.in6.o76.k1 .q7a{display:none}
.in6.o76.k2 .gp7 small{display:none}
.in6.o76.k2 .gp7 button{min-height:44px}
/* the step's last picture on the phone, and the ring that ties "this screen" to it */
.phn .e7{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;border-radius:9% / 4.2%;pointer-events:none;opacity:0}
.phn.k7{outline:2.5px solid rgba(var(--a-rgb),.9);outline-offset:3px}
html.bigv .phn.k7{outline:0}
html.ts7.bigv .vd.bigon .in6{visibility:hidden!important}   /* made Bigger while the question waits: the picture, clear; Smaller brings the question back */
html.ts7.bigv .vd.bigon.c7 .phn.big::after{opacity:0}
/* What happened? One plain list */
.wh7{position:absolute;left:var(--pad);right:var(--pad);top:0;z-index:3;visibility:hidden}
.wh7 h3{margin:2px 0 5px;font:800 22px/1.15 Montserrat,sans-serif;color:#fff}
.wh7-p{margin:0 0 13px;font:400 17px/1.35 "Source Sans 3",system-ui,sans-serif;color:#DDE6ED}
.wl7{border-radius:18px;overflow:hidden;background:#15242F;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.3),0 8px 22px rgba(0,0,0,.3)}
.wr7{display:block;position:relative;min-height:44px;padding:12px 46px 12px 16px;color:#fff;text-decoration:none;-webkit-tap-highlight-color:transparent}
.wr7+.wr7{box-shadow:inset 0 1px 0 rgba(255,255,255,.2)}
.wr7 b{display:block;font:700 18px/1.22 "Source Sans 3",system-ui,sans-serif;color:#A9DDF2}
.wr7 small{display:block;margin-top:2px;font:400 16px/1.3 "Source Sans 3",system-ui,sans-serif;color:#DDE6ED}
.wr7 svg{position:absolute;right:15px;top:50%;width:18px;height:18px;margin-top:-9px;fill:none;stroke:currentColor;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round;opacity:.8}
.wr7:active{background:rgba(255,255,255,.1)}
html.kb .wr7:focus-visible{outline:3px solid #FFD84D;outline-offset:-3px}
html[data-skin="pro"] .wh7 h3{color:#0F2A3D}
html[data-skin="pro"] .wh7-p{color:#33485A}
html[data-skin="pro"] .wl7{background:#fff;box-shadow:0 0 0 1px rgba(15,42,61,.07),0 8px 22px rgba(15,42,61,.1)}
html[data-skin="pro"] .wr7{color:#0E6185}
html[data-skin="pro"] .wr7+.wr7{box-shadow:inset 0 1px 0 rgba(15,42,61,.11)}
html[data-skin="pro"] .wr7 b{color:#0E6185}
html[data-skin="pro"] .wr7 small{color:#33485A}
html[data-skin="pro"] .wr7:active{background:#EEF4F8}
.wh7.t1 .wr7{padding-top:9px;padding-bottom:9px}
.wh7.t1 .wh7-p{margin-bottom:10px}
.wh7.t2 .wh7-p{display:none}
.wh7.t2 h3{margin-bottom:9px;font-size:20px}
.wh7.t3 .wr7 small{display:none}
</style></head>'''
d = rep(d, '</head>', CSS)
for must in ('var TSQ=[', 'function tsYes', 'html.ts7', "PRES.asking"):
    assert must in d, must
out = put(out, 'hsi-doc', d)

# =====================================================================================================================
# 3. the guide
# =====================================================================================================================
# which way How to sign in runs: decided by the page you came to it from
out = rep(out, "  beg.addEventListener('click',function(e){ e.preventDefault(); e.stopPropagation(); var n=now(); open({act:n.started?(n.end?'fresh':'resume'):'start'});",
          """  /* The troubleshooter: How to sign in runs in one of two ways. Opened from the Sign-in troubleshooter page it asks after each
     step; from Find your team, Contents, the cover, the Welcome, Search or Settings it is the run-through; from any other
     page (a help page it opened) it stays as it was. LASTP = the page that was showing before How to sign in. */
  var TSM=false, LASTP=''; try{ TSM=sessionStorage.getItem('gmey-hsi-way')==='1'; }catch(err){}   // kept for this visit, so a reload carries on the same way
  (function(){ var stg=d.getElementById('stage'); function see(){ var on=d.querySelector('.stage>.screen.on'); if(on&&on.id!=='s3') LASTP=on.id; }
    if(stg&&window.MutationObserver) new MutationObserver(see).observe(stg,{attributes:true,attributeFilter:['class'],subtree:true}); see(); })();
  function way(){ if(LASTP==='signin') TSM=true; else if(/^(hv|contents|cover|intro|how|search|settings)$/.test(LASTP)) TSM=false;
    try{ sessionStorage.setItem('gmey-hsi-way',TSM?'1':'0'); }catch(err){} return TSM?1:0; }
  window.__hsiWay=function(){ return {ts:TSM,from:LASTP}; };   // for the checks
  beg.addEventListener('click',function(e){ e.preventDefault(); e.stopPropagation(); var n=now(); open({act:n.started?(n.end?'fresh':'resume'):'start',ts:way()});""")
out = rep(out, "var k=m.bys?'bys':m.hsi?'hsi':''; if(!k) return;",
          "var k=m.bys?'bys':m.hsi?'hsi':''; if(!k) return; if(k==='hsi'&&!m.ts) return;   /* How to sign in counts as done only when the troubleshooter's every step was answered Yes (the run-through only shows the steps) */")
out = rep(out, "chooser({sec:'signin',doc:'sig-doc',ov:'sig-ov',cls:'sig-pres',label:'Let’s sign in',go:['bys','s3'],next:'bys'});",
          "chooser({sec:'signin',doc:'sig-doc',ov:'sig-ov',cls:'sig-pres',label:'Sign-in troubleshooter',go:['bys','s3'],next:'bys'});")
# the fixed page underneath (Classic pages, Search)
out = rep(out, '<section class="screen" id="signin" data-sec="Section 3 · Let’s sign in" data-title="Let’s sign in" aria-label="Let’s sign in">',
          '<section class="screen" id="signin" data-sec="Section 3 · Sign-in troubleshooter" data-title="Sign-in troubleshooter" aria-label="Sign-in troubleshooter">')
out = rep(out, '<h1 class="eyt-h" tabindex="-1">Let’s sign in</h1>', '<h1 class="eyt-h" tabindex="-1">Sign-in troubleshooter</h1>')
out = rep(out, '<p class="lead bys-lead">You’re ready to sign in. It takes two short parts: 5 quick checks, then each sign-in screen in turn.</p>',
          '<p class="lead bys-lead">Let’s find what’s stopping you. It takes two short parts: 5 quick checks, then each sign-in screen in turn.</p>')
out = rep(out, "'Section 3 · Let’s sign in':'Troubleshooting'", "'Section 3 · Sign-in troubleshooter':'Troubleshooting'")
a = out.index('{"id": "signin", "title": "Let’s sign in", "sec": "Troubleshooting", "text": "'); b = out.index('"}', a)
e = out[a:b]
e = rep(e, '"title": "Let’s sign in"', '"title": "Sign-in troubleshooter"')
e = rep(e, '"text": "Let’s sign in. Here’s what happens. You’re ready to sign in. It takes two short parts. If anything doesn’t work, we’ll show you what to do, and who can help.',
        '"text": "Sign-in troubleshooter. Sign-in, step by step. Let’s find what’s stopping you. It takes two short parts. If a step doesn’t work, we’ll show you what to do, and who can help.')
e = rep(e, '5 quick checks, so signing in works first time.', '5 quick checks of your account details.')
e = rep(e, '7 short steps. Watch each one, then do the same. All 7 steps done. Tap to watch them again.', '7 short steps. After each one, we ask if it worked. All 7 steps done. Tap to go through them again.')
out = out[:a] + e + out[b:]

# =====================================================================================================================
# the version, and its row in the revision history
# =====================================================================================================================
rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[:2] == ['6.77', '6.76'], rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">6·77</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">23 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6·77): the Sign-in troubleshooter. Its first screen is titled Troubleshooter. Opened from it, '
       'How to sign in asks after each step (Yes or No) and waits; No shows one plain list of what may have happened. '
       'The main route is not changed</span></span></div></li>')
out = out[:a] + ROW + out[a:]
n = out.count(OLD); out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace('6·77', OLD)
for o in ('preview/mockup-%s.html' % V, 'releases/GM_Early_Years_App_iPhone_v%s.html' % V):
    open(o, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
