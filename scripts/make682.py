#!/usr/bin/env python3
"""Mock-up from the mock-up before it. **The Welcome is one smooth page** (David: "Update the following pages as a smooth
presentation: Welcome, How to use this guide, Handy tip"), in keeping with How to sign in and Check your NHS login.

`#wel-doc` only (Part 1 Welcome, Part 2 Using this guide, Part 3 A handy tip, and Part 4 How can we help?, which is the
same presentation). Before, moving between parts pushed the whole page 26 px sideways and faded it out and in (5.84).
Now nothing slides: the page, the ring, the line and the bar stay where they are, and for the change of part
(`pushTo()`, 0.26 s out, 0.5 s in):
- the points of the part that is leaving lift 10 px and fade;
- the title rolls: its letters go up and out, the new ones come up from below (the other way when going back);
- the ring is drawn again round the new number, in the new part's colour; the line under the title follows;
- the new part's points are then typed, as before.
The first screen of a visit fades up without moving. With Reduce Motion nothing is animated, as before.
The words, the order, the timings of the points and the buttons are not changed. The other presentations made from the
same design (Troubleshooter, the support pages, Find your team) are not changed.

Check: scripts/check_welcome_smooth.py URL   (must fail on the mock-up before)
Writes preview/mockup-V.html and releases/GM_Early_Years_App_iPhone_vV.html. The trial and live are untouched.
usage: python3 scripts/make682.py releases/GM_Early_Years_App_iPhone_v6.81.html"""
import json, re, sys
OLD, V = '6.81', '6.82'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:110], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)
out = src
w = get(out, 'wel-doc')
i = w.index('function pushTo(p,dir,then){'); j = w.index('function titleCard(p,then)')
NEW = r"""/* One smooth page: nothing slides. For the change of part the points that are leaving lift and fade, the title's letters
   roll out and the new ones roll in, and the ring is drawn again round the new number. SM = 1 while this is the way. */
var SM=1, OUT7=.26, IN7=.5;
function smClear(){ Z.scr.forEach(function(s){ s.style.opacity=''; s.style.transform=''; }); }
function smOut(e,dir){   /* e 0..1: the part on screen leaves */
 var s=cur>=0?Z.scr[cur]:null; if(s){ s.style.opacity=(1-e).toFixed(3); s.style.transform='translate3d(0,'+(-10*e).toFixed(1)+'px,0)'; }
 Z.L.forEach(function(l,k){ var n=Z.L.length, q=ez(pr(e,Math.min(.4,k*.5/n),Math.min(.4,k*.5/n)+.6)); l.style.transform=q<=.001?'':'translateY('+(-dir*q*1.2*lineH).toFixed(1)+'px)'; });
 Z.hs.style.opacity=(1-ez(pr(e,0,.6))).toFixed(3); Z.rn.style.opacity=(1-ez(pr(e,0,.7))).toFixed(3);
 Z.rgc.style.strokeDashoffset=ez(pr(e,.1,1)).toFixed(4); Z.sep.style.transform='scaleX('+(1-.5*ez(pr(e,.2,1))).toFixed(3)+')'; }
function smIn(f,dir){   /* f 0..1: the new part arrives */
 Z.L.forEach(function(l,k){ var n=Z.L.length, a=Math.min(.35,k*.45/n), q=ez(pr(f,a,a+.55)); l.style.transform=q>=.999?'':'translateY('+(dir*(1-q)*1.2*lineH).toFixed(1)+'px)'; });
 Z.hs.style.opacity=ez(pr(f,.35,.85)).toFixed(3); Z.rn.style.opacity=ez(pr(f,.15,.6)).toFixed(3);
 Z.rgc.style.strokeDashoffset=(1-ez(pr(f,0,.9))).toFixed(4); Z.sep.style.transform='scaleX('+(.5+.5*ez(pr(f,0,.8))).toFixed(3)+')'; }
function pushTo(p,dir,then){
 ppStop(); tcStop(true);
 var first=cur<0; LASTP=p;
 if(RM){ hideScreens(); smClear(); setPart(p); bar(); placeT(); drawTC(99); stageFx(1,0); then(); ctl(); return; }
 var me={p:p,ph:first?1:0,t:0,pre:0,then:then,fired:false,skip:false,first:first,dir:dir}; tc=me;   // ph 0: going out; 1: coming in
 if(first){ hideScreens(); smClear(); setPart(p); bar(); placeT(); drawTC(99); stageFx(0,0); }
 ctl();
 me.lp=loop(function(dt){ if(tc!==me) return false; dt=Math.max(0,dt); if(me.skip) dt=Math.max(dt,.6);   // a frame's time can be a moment early
  if(me.ph===0){ me.pre+=dt; var e=pr(me.pre,0,OUT7); smOut(e,dir); if(e<1) return true;
   hideScreens(); smClear(); setPart(p); bar(); placeT(); drawTC(99); smIn(0,dir); me.ph=1; me.t=0; return true; }
  if(!me.fired){ me.fired=true; me.then(); }
  me.t+=dt; var f=pr(me.t,0,IN7);
  if(me.first) stageFx(ez(pr(me.t,0,.3)),0); else smIn(f,dir);
  if(me.t>=IN7){ stageFx(1,0); drawTC(99); Z.hs.style.opacity=''; tc=null; ctl(); return false; }
  return true; });
}
"""
w = w[:i] + NEW + w[j:]
w = rep(w, "function tcStop(quiet){ if(!tc) return; var t=tc; tc=null; t.lp.on=false; stageFx(1,0); drawTC(99);",
        "function tcStop(quiet){ if(!tc) return; var t=tc; tc=null; t.lp.on=false; stageFx(1,0); smClear(); drawTC(99); Z.hs.style.opacity='';")
w = rep(w, "PRES={", "PRES={go:function(p){ startPart(p); },smooth:function(){ return {on:!!SM,ph:tc?tc.ph:-1,st:[st.style.opacity,st.style.transform],L:Z.L.map(function(l){return l.style.transform}),rg:Z.rgc.style.strokeDashoffset}; },") if w.count("PRES={") == 1 else w
out = put(out, 'wel-doc', w)

rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[:2] == ['6.81', '6.80'], rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">6·81</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">23 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6·81): the Welcome, Using this guide and A handy tip are one smooth page. Nothing slides '
       'between parts: the points lift away, the title rolls to the new one and the ring is drawn again</span></span></div></li>')
out = out[:a] + ROW + out[a:]
n = out.count(OLD); out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace('6·81', OLD)
for o in ('preview/mockup-%s.html' % V, 'releases/GM_Early_Years_App_iPhone_v%s.html' % V):
    open(o, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB', 'PRES hook' if 'smooth:function' in w else 'NO hook')
