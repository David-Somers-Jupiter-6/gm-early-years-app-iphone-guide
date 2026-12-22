#!/usr/bin/env python3
"""6.71 mock-up (from mock-up 6.70). David: could How to sign in be ONE page, where the video display stays still and
only the words change as it goes through the steps, smooth, almost like a video?
Yes: each step's video starts on exactly the screen the step before ended on (checked on the clips' own pictures:
`<vid>-end.jpg` of step n = `<vid>.jpg` of step n+1), so the new video can fade in inside the same phone and nothing
is seen to change. Only `#hsi-doc` changes:
1. No push between steps. For TI7 (0.55 s) the step that is leaving and the step that is coming are both drawn:
   - the phone never moves or fades: the new step's video fades in inside it (`.phn.x7` = the new phone drawn without
     its own frame or shadow until the old one goes, so nothing gets darker for a moment);
   - the old instructions lift away one after another; the old title rolls up and out, the new title rolls in from
     below, the ring draws round the new number; "Step 2 of 7" follows; then the step's card, as before.
2. The first step's phone arrives once (a short rise); the opening and the results fade away under it. No sideways move.
3. The Bigger tab stays on the phone all the time (it used to go while a card showed), and a video made Bigger stays
   Bigger from step to step (it used to go back to small at every step).
4. The step line above the small bars changes with a short fade.
Timings a step: card 3.5 s, video, 3.5 s (unchanged).
Check: scripts/check_demo_671.py URL   (414x715, 414x848 and David's own 375x676)
Writes preview/mockup-6.71.html and releases/GM_Early_Years_App_iPhone_v6.71.html. Trial (6.62) and live (6.22) untouched.
usage: python3 scripts/make671.py releases/GM_Early_Years_App_iPhone_v6.70.html"""
import json, re, sys
OLD, V = '6.70', '6.71'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); return s.replace(a, b)
def cut(s, a, b, new):
    assert s.count(a) == 1 and s.count(b) == 1, (a[:60], s.count(a), b[:60], s.count(b)); i, j = s.index(a), s.index(b); assert i < j; return s[:i] + new + s[j:]
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)

CSS = """<style>/* 6.71 mock-up: one page. The phone stays where it is; a new step's video fades in inside it */
html .ps .phn.x7{box-shadow:none!important;background:transparent!important}
.phn.x7 video{background:transparent!important}
.phn.x7 .bgb,.phn.x7 .wa7,.phn.x7 .vpl{visibility:hidden!important}
html.bigv .phn.x7.big .bgb{visibility:inherit!important}   /* made Bigger: the new phone covers the old one's tab, so it shows its own */
html.bigv .vd.bigon.x7v .bigbg{display:none!important}
@keyframes sw7{from{opacity:0}to{opacity:1}}
#pg .pg-t.sw7{animation:sw7 .45s ease both}
</style>"""

RENDER = r"""var LV7=-1, FROM7='page';
function render(){
 var x=cur(), t=S.t, o=x.k==='ag'?-1:ord(x);
 /* 6.71: one page. Between steps nothing slides and the phone stays where it is. For the length of the 'ti' block the
    step that is leaving (as it was, LV7 = the time since it began to leave) and the step that is coming are both drawn. */
 var pv=(S.pv&&x.k==='ti'&&!RM)?S.pv:null, y=pv?B[pv.b]:null;
 if(y&&y.k!=='ag'&&y.k!=='end'&&y.p===x.p){ pv=null; y=null; }
 var stepFrom=!!y&&y.k!=='ag'&&y.k!=='end', pageFrom=!!y&&!stepFrom, ka=S.ans;
 FROM7=stepFrom?'step':'page';
 PS.forEach(function(P,p){ var isNew=x.k!=='ag'&&p===x.p, isOld=stepFrom&&p===y.p;
  root(P.el,isNew||isOld); sty(P.el,'zIndex',isNew&&stepFrom&&x.p<y.p?'2':'');
  if(isOld){ S.ans=pv.ans?pv.ans.ans:null; LV7=t; drawPart(P,y,ord(y),pv.t); LV7=-1; S.ans=ka; }
  if(isNew) drawPart(P,x,o,t); });
 var lv=pageFrom?ez(pr(t,0,.3)):0, z=pageFrom?y:x, tz=pageFrom?pv.t:t, kr=S.resume, kq=S.res;
 if(pageFrom&&pv.resume>0) S.resume=pv.resume; if(pageFrom&&pv.res) S.res=pv.res;   // the page that is leaving, as it was
 drawAgenda(z,tz); drawPre(z,tz); S.resume=kr; S.res=kq;
 sty(AGE.el,'opacity',lv>0?(1-lv).toFixed(3):''); sty(PRE_E.el,'opacity',lv>0?(1-lv).toFixed(3):'');
 sty(st,'opacity',''); sty(st,'transform','');
 sty(SW,'opacity','0'); sty(BLK,'opacity','0');
 drawTransport(x,t,o);
}

"""

HEAD = r""" // ---- header: always in its place. When the step changes the old title rolls up and away, the new one rolls in ----
 var lv=LV7, h7=RM?99:o===0?t:o===1?TI7+t:99, L=1, out=x.k==='end'?t:-1;   // h7 = seconds since this step began to arrive
 var disp=out>=0?ez(pr(out,0,.85)):0, T=P.T;
 function place(el,k,eo,eb,ey,es){ var a=T[k], tx=a.dx*(1-L), ty=a.dy*(1-L)+(ey||0), s=lerp(a.s,1,L)*(es||1); fx(el,eo,tx,ty,s,eb||0); }
 var rIn=ez(pr(h7,0,.25)), rOut=lv>=0?ez(pr(lv,0,.25)):0, nIn=ez(pr(h7,.12,.42)), nOut=lv>=0?ez(pr(lv,0,.2)):0;
 sty(P.rgc,'strokeDashoffset',(1-ezio(pr(h7,0,.7))).toFixed(4));
 fx(P.rgn,nIn*(1-nOut),0,6*(1-nIn)-6*nOut,1,0);
 place(P.rg,'rg',(1-disp)*rIn*(1-rOut),disp*8,-disp*14,1+disp*.25);
 var free=out>=0; if(P.hh._fr!==free){P.hh._fr=free;P.hh.classList.toggle('free',free)}
 place(P.hh,'hh',1,0,0);
 P.L.forEach(function(l,j){
  if(out>=0){ var e=ez(pr(out,j*.022,.55+j*.022)), r1=hash(j+P.p*31)-.5, r2=hash(j*3.3+7);
   fx(l,1-e,r1*46*e,-(18+r2*46)*e,1+r2*.3*e,RM?0:e*7); }
  else if(lv>=0){ var e3=ez(pr(lv,j*.012,.2+j*.012)); fx(l,1-e3,0,-e3*1.15*P.lineH,1,0); }
  else { var e2=ez(pr(h7,.16+j*.022,.56+j*.022)); fx(l,1,0,(1-e2)*1.15*P.lineH,1,0); }
 });
 var sIn=ez(pr(h7,.4,.75))*(lv>=0?1-ez(pr(lv,0,.2)):1); place(P.hs,'hs',sIn*(1-disp),disp*6,-disp*10);
 var from=-1,to=0,ce=1;
 if(o===O.q0){from=0;to=1;ce=ez(pr(t,.15,.6))} else if(o>O.q0) to=1;
 P.hss.forEach(function(s,k){ var v=k===to?ce:k===from?1-ce:0; fx(s,v,0,k===to?6*(1-ce):k===from?-6*ce:0,1,0); });
 fx(P.tk,0,0,0,1,0); op(P.tl,0); sty(P.tl,'transform','scaleX(0)');
 var sp=1-disp; sty(P.sep,'transform','scaleX('+sp.toFixed(3)+')'); op(P.sep,sp>0?rIn*(1-rOut):0);

"""

d = get(src, 'hsi-doc')
# 1. the running order: the change of step
d = rep(d, "var CPS=30, VL=3.9, HOLD=3.5, B=[{k:'ag',w:1.6,d:2.7}];", "var CPS=30, VL=3.9, HOLD=3.5, TI7=.55, B=[{k:'ag',w:1.6,d:2.7}];")
d = rep(d, " B.push({k:'ti',p:p,d:.5});   // 5.84: the push (0.2 s out, 0.3 s in)", " B.push({k:'ti',p:p,d:TI7});   // one page: the change of step (the old words leave; the new title and the new video come in)")
# 2. the video that is coming shows its first picture
d = rep(d, " if(x.k!=='ag'){ VIDS[x.p].preload='auto'; VIDS[x.p]._wait=0; VIDS[x.p]._lt=-1; if(x.p+1<NP) VIDS[x.p+1].preload='auto'; }\n",
        " if(x.k!=='ag'){ VIDS[x.p].preload='auto'; VIDS[x.p]._wait=0; VIDS[x.p]._lt=-1; if(x.p+1<NP) VIDS[x.p+1].preload='auto'; }\n"
        " if(x.k==='ti'){ var V7=VIDS[x.p]; try{ if(V7.paused&&!V7._pend&&V7.currentTime>.05) V7.currentTime=0; }catch(e){} }   /* one page: the video that is coming shows its first picture */\n")
# 3. the page that is leaving is drawn as it was
d = rep(d, "function replay(){ S.res=blankRes(); S.resume=-1; forget(); go(bi('ti',0),0,true); unlockAll(); }",
        "function replay(){ var r7=S.resume, q7=S.res; S.res=blankRes(); S.resume=-1; forget(); go(bi('ti',0),0,true); if(S.pv){ S.pv.resume=r7; S.pv.res=q7; } unlockAll(); }")
d = rep(d, "function cont(){ var b=resumeAt(); S.resume=-1; unlockAll(); go(b,startT(b),true); kick(); }",
        "function cont(){ var b=resumeAt(), r7=S.resume; S.resume=-1; unlockAll(); go(b,startT(b),true); if(S.pv) S.pv.resume=r7; kick(); }")
# 4. drawing
d = cut(d, "function render(){\n", "function drawPart(P,x,o,t){\n", RENDER)
d = cut(d, " // ---- header: title reveal, then lift into place ----\n", " // ---- the video and the tasks ----\n", HEAD)
d = rep(d, "  fx(P.phn,1,0,0,1,0);\n",
        "  var pe=1, py=0, pz=1, x7=false;   /* one page: the phone never moves. A new step's video fades in inside it; only the first step's phone arrives */\n"
        "  if(o===0&&!RM&&lv<0){ if(FROM7==='step'){ pe=ez(pr(t,.06,.5)); x7=true; } else { pe=ez(pr(t,.12,.55)); py=12*(1-pe); pz=lerp(.975,1,pe); } }\n"
        "  fx(P.phn,pe,0,py,pz,0);\n"
        "  if(P.phn._x7!==x7){ P.phn._x7=x7; P.phn.classList.toggle('x7',x7); P.vd.classList.toggle('x7v',x7); }\n")
d = rep(d, "var iT=VL-.4, ci=ez(pr(lt,.3,.7)), co=ez(pr(lt,iT-.35,iT)), cv=ci*(1-co);", "var iT=VL-.4, ci=ez(pr(lt,.15,.55)), co=ez(pr(lt,iT-.35,iT)), cv=ci*(1-co)*(lv>=0?1-ez(pr(lv,0,.25)):1);")
d = rep(d, "  var paused=o===O.vd&&!S.play&&!REC; vis(P.vpl,paused);", "  var paused=o===O.vd&&!S.play&&!REC&&lv<0; vis(P.vpl,paused);")
d = rep(d, "   fx(r.li,nin,0,10*(1-nin),1,0);\n   fx(r.on,aOn", "   var lo7=lv>=0?ez(pr(lv,i*.05,.28+i*.05)):0; fx(r.li,nin*(1-lo7),0,10*(1-nin)-8*lo7,1,0);   /* the old instructions lift away, one after another */\n   fx(r.on,aOn")
# 5. the step line changes with a short fade
d = rep(d, " if(PGT._l!==lab){PGT._l=lab;PGT.innerHTML=lab}", " if(PGT._l!==lab){ var was7=PGT._l; PGT._l=lab; PGT.innerHTML=lab; if(was7&&!RM){ PGT.classList.remove('sw7'); void PGT.offsetWidth; PGT.classList.add('sw7'); } }")
# 6. the Bigger tab is always on the phone; a video made Bigger stays Bigger from step to step
d = rep(d, "html.in6s .bgb{visibility:hidden!important}\n", "")
d = rep(d, " function open(vd){ if(big) return; big=vd; place(); vd.classList.add('bigon'); vd.querySelector('.phn').classList.add('big'); R.classList.add('bigv'); label(vd); }\n"
           " function close(){ if(!big) return; var vd=big; big=null; R.classList.remove('bigv'); vd.classList.remove('bigon'); vd.querySelector('.phn').classList.remove('big'); label(vd); }\n",
        " function mark(vd,on){ vd.classList.toggle('bigon',on); vd.querySelector('.phn').classList.toggle('big',on); var b=vd.querySelector('.bgb'); if(b) b.setAttribute('aria-label',on?'Make the video smaller':'Make the video bigger'); }\n"
        " function open(vd){ if(big) return; big=vd; place(); mark(vd,true); R.classList.add('bigv'); }\n"
        " function close(){ if(!big) return; big=null; R.classList.remove('bigv'); $$('.vd').forEach(function(vd){ if(vd.classList.contains('bigon')) mark(vd,false); }); }\n")
d = rep(d, "b.addEventListener('click',function(e){ e.stopPropagation(); if(big===vd) close(); else open(vd); });", "b.addEventListener('click',function(e){ e.stopPropagation(); if(big) close(); else open(vd); });")
d = rep(d, "   if(big&&!shown(big)) close();\n",
        "   if(big){ var sh=$$('.vd').filter(shown);   /* one page: a video made Bigger stays Bigger from step to step */\n"
        "    if(!sh.length) close(); else { $$('.vd').forEach(function(vd){ var on=sh.indexOf(vd)>=0; if(vd.classList.contains('bigon')!==on) mark(vd,on); }); if(sh.indexOf(big)<0) big=sh[sh.length-1]; } }\n")
d = rep(d, '</head>', CSS + '</head>')
out = put(src, 'hsi-doc', d)

rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[:2] == ['6.70', '6.69'], rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">6·70</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">22 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6·70): How to sign in as one page. The phone stays still; the video carries on inside it and only the words change</span></span></div></li>')
out = out[:a] + ROW + out[a:]
n = out.count(OLD); out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace('6·70', OLD)
for o in ('preview/mockup-%s.html' % V, 'releases/GM_Early_Years_App_iPhone_v%s.html' % V):
    open(o, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
