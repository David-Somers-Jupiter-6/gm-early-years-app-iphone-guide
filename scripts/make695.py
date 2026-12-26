#!/usr/bin/env python3
"""6.95 mock-up (from mock-up 6.94). David, 26 Dec 2026, on How to sign in: "it's writing the text and then playing the video.
People have only got one focus, so it needs to write the text then play the video, not both." He agreed to a mock-up of
"instruction first, then video" on one step.

`#hsi-doc` only, and only **step 1** (Open your Activation Link), so it can be compared with step 2, which is as it was.

How a step marked `tf:1` plays
- the video waits on its picture while an instruction is typed and its highlight is drawn, then for a short beat (`BEAT7`, 0.8 s);
- then the video plays that instruction's part, and the words hold still;
- then a breath where nothing changes (`GAP7`, 0.3 s), the instruction before is ticked, and the next one is typed, and so on.
  Never both at once.
The step has two clocks: its own clock runs through the waits (`hold`), the video's clock through the rest. `tf7(P)` turns the
step's video times into that longer time line (`P.sg` = one entry per instruction: `h0` wait starts, `h1` video starts, `c0`..`c1`
the part of the video, `t1` it ends; `P.vt` = the video's real length; `P.total` = the longer length, which the rest of the
script already uses for the step's end, its box, Next and the bar). `sg7(P,tv)` says where a moment is.
A task may carry `e` (seconds of video): its part stops there, not at the next instruction's start, when the rest is a still
picture (step 1: 4.0 and 7.8; the pictures there and where the next part starts were compared and are the same).

Step 1 takes about 21.3 s (it was 16.0 s). Writes preview/mockup-6.95.html only. The trial (6.92) and live (6.22) are untouched.
usage: python3 scripts/make695.py preview/mockup-6.94.html"""
import json, re, sys

V, OLD = '6.95', '6.94'
out = open(sys.argv[1], encoding='utf-8').read()
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'


def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:100], s.count(a)); return s.replace(a, b)


def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))


def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)


d = get(out, 'hsi-doc')

# ---- 1. step 1 is marked, and its first two parts stop where the picture goes still
d = rep(d, """ {title:'Open your Activation Link', h:'Activation Link', g:'start', vid:'g-sign2-1', total:16.0,
  tasks:[{s:0,   t:'Open the [Messages] app.'},
         {s:5.0, t:'Find the [GM Early Years] text.'},""",
        """ {title:'Open your Activation Link', h:'Activation Link', g:'start', vid:'g-sign2-1', total:16.0, tf:1,   /* 6.95: instruction first, then the video */
  tasks:[{s:0,   e:4.0, t:'Open the [Messages] app.'},
         {s:5.0, e:7.8, t:'Find the [GM Early Years] text.'},""")

# ---- 2. the longer time line
d = rep(d, "PARTS.forEach(function(P,p){\n var nQ=P.qs.length;\n",
        """/* 6.95: instruction first, then the video (a step with tf:1). The video waits while an instruction is typed and highlighted, then
   plays that instruction's part while the words hold still. P.sg: per instruction, h0 = the wait starts, h1 = the video starts,
   c0..c1 = the part of the video, t1 = it ends (all but c0, c1 in the step's own seconds). P.vt = the video's real length. */
var BEAT7=.8, GAP7=.3;   // the beat after the words before the video; the breath after the video before the next words
function tf7(P){ var acc=0, n=P.tasks.length; P.vt=P.total; P.sg=[];
 P.tasks.forEach(function(X,i){ var s=X.T.plain, tt=.15, c0=X.s, c1=X.e!=null?X.e:(i<n-1?P.tasks[i+1].s:P.vt);
  for(var c=0;c<s.length;c++){ tt+=1/CPS; var ch=s.charAt(c); if(ch===','||ch===':') tt+=.2; else if(ch==='.'&&c<s.length-1) tt+=.3; }
  var lead=i?GAP7:0, h=lead+tt+.25+.3*Math.max(0,X.T.marks-1)+.45+BEAT7, g={h0:acc,h1:acc+h,c0:c0,c1:c1,t1:acc+h+(c1-c0),pe:i?P.sg[i-1].c1:c0};   // a breath, typed, every highlight drawn, a beat
  if(X.arr) X.arr.at=g.h1+Math.max(0,X.arr.at-c0);
  if(X.na!=null) X.na=g.h1+Math.max(0,X.na-c0);
  X.s=acc+lead; P.sg.push(g); acc=g.t1; });
 P.total=acc; }
function sg7(P,tv){ var a=P.sg, k=0; while(k<a.length-1&&tv>=a[k+1].h0) k++; var s=a[k];
 return tv<s.h1?{k:k,hold:1,v:s.c0,s:s}:{k:k,hold:0,v:Math.min(s.c1,s.c0+(tv-s.h1)),s:s}; }
function unl7(p){ var V=VIDS[p]; if(!V||V._unl||V._pend) return; V._unl=1; V._pend=1;   /* a tap while the video waits: the iPhone lets it start by itself later */
 try{ var q=V.play(); if(q&&q.then) q.then(function(){ V._pend=0; var y=cur(), g=y.k==='vd'&&y.p===p?sg7(PARTS[p],S.t-VL):null; if(!(g&&!g.hold&&S.play)){ try{ V.pause(); }catch(e){} } },function(){ V._pend=0; V._unl=0; }); else V._pend=0; }catch(e){ V._pend=0; V._unl=0; } }
PARTS.forEach(function(P,p){
 var nQ=P.qs.length;
 if(P.tf) tf7(P);
""")

# ---- 2b. the last instruction is ticked when its video has ended (it was 0.45 s before the end, while the video still ran)
d = rep(d, "end=i<P.tasks.length-1?VL+P.tasks[i+1].s:VL+P.total-.45;", "end=i<P.tasks.length-1?VL+P.tasks[i+1].s:VL+P.total-(P.sg?0:.45);")

# ---- 3. the three places that turn the step's clock into the video's
d = rep(d, "function kick(){ var x=cur(); if(x.k!=='vd'||!S.play) return; var tv=S.t-VL; if(tv>=0&&tv<PARTS[x.p].total) startVid(VIDS[x.p],tv); else unlock(x.p); }",
        "function kick(){ var x=cur(); if(x.k!=='vd'||!S.play) return; var tv=S.t-VL, P7=PARTS[x.p];\n"
        " if(P7.sg){ var g7=sg7(P7,tv); if(tv>=0&&tv<P7.total&&!g7.hold) startVid(VIDS[x.p],g7.v); else if(tv<P7.total) unl7(x.p); else unlock(x.p); return; }   /* 6.95 */\n"
        " if(tv>=0&&tv<PARTS[x.p].total) startVid(VIDS[x.p],tv); else unlock(x.p); }")
d = rep(d, " if(tv<0){ S.t=Math.min(VL,S.t+dt); if(S.t>=VL) startVid(V,0); dirty=true; return true; }\n if(tv<tot&&!V.error&&!(V._wait>4)){\n",
        """ var P7=PARTS[x.p];
 if(tv<0){ S.t=Math.min(VL,S.t+dt); if(S.t>=VL&&!P7.sg) startVid(V,0); dirty=true; return true; }
 if(P7.sg&&tv<tot&&!V.error&&!(V._wait>4)){   /* 6.95: instruction first, then the video. One thing changes at a time */
  var g=sg7(P7,tv), s7=g.s;
  if(g.hold){   // the instruction is being typed: the video waits on its picture, and the step's own clock runs
   if(!V.paused&&!V._pend){ try{ V.pause(); }catch(e){} }
   if(V.paused&&!V._pend&&!V.seeking&&Math.abs(V.currentTime-s7.c0)>.3&&Math.abs(V.currentTime-s7.pe)>.3){ try{ V.currentTime=s7.c0; }catch(e){} }   // reached by Back, Next or Watch again: the picture this instruction starts from
   V._wait=0; S.t=Math.min(VL+s7.h1,S.t+dt*rate7); dirty=true; return true; }
  if(V.ended&&V.currentTime>P7.vt-.6){ S.t=VL+tot+.002; dirty=true; return true; }
  if(V.paused){ V._wait=(V._wait||0)+dt; startVid(V,g.v); return true; }
  var c7=V.currentTime;   // the video plays its part: the step's clock follows it, and the words hold still
  if(c7>V._lt+.001){ V._wait=0; V._lt=c7; S.t=VL+Math.min(s7.t1,s7.h1+Math.max(0,c7-s7.c0)); } else V._wait=(V._wait||0)+dt;
  dirty=true; return true;
 }
 if(tv<tot&&!V.error&&!(V._wait>4)){
""")
d = rep(d, "var V=VIDS[x.p], tv=Math.max(0,Math.min(PARTS[x.p].total-.05,S.t-VL)); V.preload='auto';",
        "var V=VIDS[x.p], tv=Math.max(0,Math.min(PARTS[x.p].total-.05,S.t-VL)); if(PARTS[x.p].sg) tv=Math.min(PARTS[x.p].vt-.05,sg7(PARTS[x.p],tv).v); V.preload='auto';")

# ---- 4. for the checks
d = rep(d, "PRES.total=function(p){return PARTS[p].total},",
        "PRES.total=function(p){return PARTS[p].total},PRES.sg=function(p){return PARTS[p].sg||null},PRES.vt=function(p){return PARTS[p].vt||PARTS[p].total},PRES.BEAT=BEAT7,")
out = put(out, 'hsi-doc', d)

# ====================================================================== the version, and its row in the revision history
rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[0] == OLD, rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">%s</span>' % OLD.replace('.', '·'))
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">26 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from %s): How to sign in, step 1 only: each instruction is typed first while the video waits, '
       'then the video plays that part. Never both at once. Step 2 onwards are as they were, to compare.</span></span></div></li>' % OLD.replace('.', '·'))
out = out[:a] + ROW + out[a:]
n = len(re.findall(r'(?<![\d.])6\.94(?!\d)', out)); assert n == out.count(OLD), (n, out.count(OLD))
out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace(OLD.replace('.', '·'), OLD)
got = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out)[:3]; assert got == [V, OLD, '6.93'], got
o = 'preview/mockup-%s.html' % V
open(o, 'w', encoding='utf-8').write(out)
print('written', o, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
