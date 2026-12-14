"""Mock-up 5.84: from mock-up 5.83. A calmer, quicker, professional move between parts (sections) in all nine presentations.

David, 13 Dec 2026: "from the point of view of a UX professional? Do the transitions between sections work successfully? Are they
clear? Are they professional? If not, change them. Come up with something that's better."

The review (recorded frame by frame): each part began with a cut to black (near-white in the Professional look), a light sweep,
then a large title card in the middle of the screen (a ring drawing itself, the title rising letter by letter) that lifted into
the heading, about 2.6 seconds every time; Before you sign in and How to sign in also put a "Part done" screen (4.6 seconds)
between parts, so moving on took about 8 seconds. Clear, but slow, theatrical rather than professional, and the cut read as a
flash. The way in and out of a presentation was a hard cut to an empty screen.

Now, in all nine:
 - Moving between parts is a short push, as in an iPhone app: what is on screen slides 26 px and fades out (0.2 s), then the next
   part slides in from the other side and fades up (0.3 s). Forward slides to the left, Back to the right. The bar (Back, Pause
   or Contents, Next, and "Part 2 of 5") stays still.
 - No cut to black, no sweep, no centred title card: the part's heading is already in its place when it slides in.
 - Before you sign in and How to sign in: no "Part done" screen (the progress line in the bar shows the part finished), and each
   part's content starts sooner (first point after 0.15 s, was 0.75 s; each step's video after 0.4 s, was 1.2 s).
 - A presentation's first part slides in from the right as it opens (with 5.83's fade).
 - Reduce Motion: parts change at once, with no sliding.
The shared designs (six presentations) and Who can help are changed in place, and scripts/present584 = present577 with the same
change for later builds; Before you sign in and How to sign in are changed in place.
Writes preview/mockup-5.84.html and releases/GM_Early_Years_App_iPhone_v5.84.html.
usage: python3 scripts/make584.py releases/GM_Early_Years_App_iPhone_v5.83.html"""
import json, re, sys, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.84', '5.83'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.83</span>.*?</li>', s).group(0)
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: a short push between parts in every presentation, in place of the title cards') + old_row)


def get(doc_id):
    tag = f'<script type="application/json" id="{doc_id}">'
    a = s.index(tag) + len(tag); b = s.index('</script>', a)
    return json.loads(s[a:b])


def put(doc_id, html):
    global s
    tag = f'<script type="application/json" id="{doc_id}">'
    a = s.index(tag) + len(tag); b = s.index('</script>', a)
    s = s[:a] + json.dumps(html, ensure_ascii=False).replace('</', '<\\/') + s[b:]


def apply(text, reps, name):
    for a, b in reps:
        if callable(a):
            text, n = a(text); assert n >= 1, (name, 'callable', n); continue
        assert text.count(a) == 1, (name, a[:90], text.count(a)); text = text.replace(a, b)
    return text


# ---------------- the shared design and Who can help: the push ----------------
OLD_TC_HEAD = "/* the title card: a cut to black (a third of a second), the card (about 2.3 seconds), then it lifts into the header */\nvar tc=null;\nfunction titleCard(p,then){\n"
OLD_TC_TAIL = ("function tcStop(quiet){ if(!tc) return; var t=tc; tc=null; t.lp.on=false; drawTC(99); if(!quiet&&!t.fired&&t.t>=0) t.then(); ctl(); }\n"
               "function tcSkip(){ if(!tc) return; tc.skip=true; if(tc.t>=0&&tc.t<2.3) tc.t=2.3; }\n")
PUSH = """/* from 5.84: moving between parts is a short push, as in an iPhone app: what is on screen slides 26 px and fades out (0.2 s),
   then the next part slides in from the other side and fades up (0.3 s); forward from the right, back from the left. The bar
   stays still. No cut to black, no sweep, no title card: the heading is already in its place. */
var tc=null, LASTP=-1;
function stageFx(o,x){ st.style.opacity=o>=.999?'':o.toFixed(3); st.style.transform=Math.abs(x)<.05?'':'translate3d('+x.toFixed(1)+'px,0,0)'; }
function pushTo(p,dir,then){
 __STOP__
 var first=__FIRST__; LASTP=p;
 if(RM){ hideScreens(); setPart(p); bar(); placeT(); drawTC(99); stageFx(1,0); then(); ctl(); return; }
 var me={p:p,ph:first?1:0,t:0,pre:0,then:then,fired:false,skip:false}; tc=me;   // ph 0: going out; 1: coming in
 if(first){ hideScreens(); setPart(p); bar(); placeT(); drawTC(99); stageFx(0,26*dir); }
 ctl();
 me.lp=loop(function(dt){ if(tc!==me) return false; dt=Math.max(0,dt); if(me.skip) dt=Math.max(dt,.5);   // a frame's time can be a moment early
  if(me.ph===0){ me.pre+=dt; var e=ez(pr(me.pre,0,.2)); stageFx(1-e,-26*dir*e); if(e<1) return true;
   hideScreens(); setPart(p); bar(); placeT(); drawTC(99); me.ph=1; me.t=0; stageFx(0,26*dir); return true; }
  if(!me.fired){ me.fired=true; me.then(); }
  me.t+=dt; var f=ez(pr(me.t,0,.3)); stageFx(f,26*dir*(1-f));
  if(me.t>=.3){ stageFx(1,0); tc=null; ctl(); return false; }
  return true; });
}
function titleCard(p,then){ pushTo(p,LASTP<0||p>=LASTP?1:-1,then); }
function tcStop(quiet){ if(!tc) return; var t=tc; tc=null; t.lp.on=false; stageFx(1,0); drawTC(99);
 if(!quiet&&!t.fired){ if(t.ph===0){ hideScreens(); setPart(t.p); bar(); placeT(); drawTC(99); } t.fired=true; t.then(); } ctl(); }
function tcSkip(){ if(!tc) return; tc.skip=true; }
"""


def swap_tc(text, stop, first, name):
    a = text.index(OLD_TC_HEAD); b = text.index(OLD_TC_TAIL, a) + len(OLD_TC_TAIL)
    body = text[a:b]; assert body.count('function titleCard(') == 1 and body.count(stop) == 1, name
    return text[:a] + PUSH.replace('__STOP__', stop).replace('__FIRST__', first) + text[b:]


def shared(text, name):
    text = swap_tc(text, 'ppStop(); tcStop(true);', 'cur<0', name)
    return apply(text, [
        (" placeT(); drawTC(tc?Math.max(0,tc.t):99);\n}", " placeT(); drawTC(99);   // 5.84: the heading is always in its place\n}"),
        ("function home(){ tcStop(true); ppStop(); setPlay(true); prog=0; Q='main'; QB=[]; A=null; hideScreens(); startPart(FROM); }",
         "function home(){ tcStop(true); ppStop(); setPlay(true); prog=0; Q='main'; QB=[]; A=null; hideScreens(); LASTP=-1; startPart(FROM); }"),
        ("function endOf(p){ tcStop(true); ppStop(); setPart(p); placeT(); drawTC(99); show(p,'back'); }",
         "function endOf(p){ if(RM||cur<0){ tcStop(true); ppStop(); setPart(p); placeT(); drawTC(99); show(p,'back'); LASTP=p; return; }\n"
         " pushTo(p,-1,function(){ show(p,'back'); }); }   // 5.84: back to a question pushes from the left"),
    ], name)


def team(text, name):
    text = swap_tc(text, 'tyStop(); ppStop(); tcStop(true);', '!cur', name)
    return apply(text, [
        (" placeT(); drawTC(tc?tc.t:99);\n}", " placeT(); drawTC(99);   // 5.84: the heading is always in its place\n}"),
        ("prog0=0; hideScreens(); titleCard(0,function(){ show('pts',1); }); }", "prog0=0; hideScreens(); LASTP=-1; titleCard(0,function(){ show('pts',1); }); }"),
    ], name)


for doc_id in ('wel-doc', 'tsh-doc', 'sup-doc', 'nhs-doc', 'chk-doc', 'gmd-doc'):
    put(doc_id, shared(get(doc_id), doc_id))
put('hvt-doc', team(get('hvt-doc'), 'hvt-doc'))

# ---------------- Before you sign in and How to sign in: the same push, drawn from their clock ----------------
RENDER_OLD = """ PS.forEach(function(P,p){ var on=p===x.p&&x.k!=='ag'; root(P.el,on); if(on) drawPart(P,x,o,t); });
 drawAgenda(x,t);
 var sw=0,sx=0;
 if(x.k==='out'||x.k==='end'){sx=pr(t,.35,1.25);sw=Math.sin(Math.PI*sx)}
 else if(x.k==='ti'){sx=pr(t,1.45,2.45);sw=Math.sin(Math.PI*sx)*.6}
 else if(x.k==='ag'&&S.rel){sx=pr(t,1.62,2.4);sw=Math.sin(Math.PI*sx)*.8}
 sty(SW,'opacity',RM?'0':sw.toFixed(3)); sty(SW,'transform','translateX('+((-1.1+sx*3.4)*W*.46).toFixed(1)+'px) rotate(14deg)');
 var bk2=0; if(x.k==='ag') bk2=ez(pr(t,2.15,2.7)); else if(x.k==='ti') bk2=1-ez(pr(t,0,.65)); else if(x.k==='out') bk2=ez(pr(t,3.95,4.6));
 sty(BLK,'opacity',bk2.toFixed(3));
"""
RENDER_NEW = """ /* from 5.84: between parts, a short push: the moment before slides out (0.2 s), then the new part slides in (0.3 s);
    no cut to black, no sweep, no title card */
 var pv=(S.pv&&x.k==='ti'&&t<.2&&!RM)?S.pv:null, y=pv?B[pv.b]:x, ty=pv?pv.t:t, oy=y.k==='ag'?-1:ord(y), ka=S.ans;
 if(pv) S.ans=pv.ans?pv.ans.ans:null;
 PS.forEach(function(P,p){ var on=p===y.p&&y.k!=='ag'; root(P.el,on); if(on) drawPart(P,y,oy,ty); });
 drawAgenda(y,ty);
 S.ans=ka;
 var mv=0, sh=0;
 if(pv){ var e5=ez(pr(t,0,.2)); mv=e5; sh=-26*(S.dir||1)*e5; }
 else if(x.k==='ti'&&!RM){ var f5=ez(pr(t,.2,.5)); mv=1-f5; sh=26*(S.dir||1)*(1-f5); }
 sty(st,'opacity',mv>.001?(1-mv).toFixed(3):''); sty(st,'transform',Math.abs(sh)>.05?'translate3d('+sh.toFixed(1)+'px,0,0)':'');
 sty(SW,'opacity','0'); sty(BLK,'opacity','0');
"""
COMMON = [
    ("B.push({k:'ti',p:p,d:3.7});", "B.push({k:'ti',p:p,d:.5});   // 5.84: the push (0.2 s out, 0.3 s in)"),
    ("B.push(p===NP-1?{k:'end',p:p,w:3.2}:{k:'out',p:p,d:4.6});", "if(p===NP-1) B.push({k:'end',p:p,w:3.2});   // 5.84: no \"Part done\" screen"),
    ("var tt=o===0?t:99, L=o===0?0:o===1?(RM?(t>.4?1:0):ezio(pr(t,0,.8))):1, out=o===O.out?t:-1;",
     "var tt=99, L=1, out=x.k==='end'?t:-1;   // 5.84: the heading is always in its place"),
    ("var sp=o===0?0:o===1?ez(pr(t,.45,1.1)):1; sp*=1-disp;", "var sp=1-disp;"),
    ("S.b=Math.max(0,Math.min(B.length-1,b));",
     "var nb5=Math.max(0,Math.min(B.length-1,b)); S.pv=(B[nb5].k==='ti'&&nb5!==S.b)?{b:S.b,t:S.t,ans:S.prevAns}:null; S.dir=nb5<S.b?-1:1; S.b=nb5;"),
    (RENDER_OLD, RENDER_NEW),
    (lambda t: re.subn(r"(go\(bi\('ti',[^()]*(?:\([^()]*\))?[^()]*\)),\.25,true\)", r"\1,0,true)", t), None),   # to a part: from the push's start
]
change_b = get('bys-doc')
change_b = apply(change_b, COMMON + [("lead=i===0?.75:0", "lead=i===0?.15:0"),
                                      ("if(x.k==='ti') return .25; return 0}", "if(x.k==='ti') return 0; return 0}")], 'bys')
put('bys-doc', change_b)
change_h = get('hsi-doc')
change_h = apply(change_h, COMMON + [("var CPS=30, VL=1.2, HOLD=1.7,", "var CPS=30, VL=.4, HOLD=1.7,"),
                                      ("if(x.k==='ti') return .25; return 0}", "if(x.k==='ti') return 0; return 0}")], 'hsi')
put('hsi-doc', change_h)

# the seven carry the guide's version in their own title and VERSION
for doc_id in ('wel-doc', 'tsh-doc', 'sup-doc', 'nhs-doc', 'chk-doc', 'gmd-doc', 'hvt-doc'):
    d = get(doc_id); n = d.count(' · 5.77 · ') + d.count(' · 5.76 · ')
    d = re.sub(r" · 5\.7\d · ", f" · {V} · ", d); d = re.sub(r"(VERSION\s*=\s*)'5\.7\d'", lambda m: m.group(1) + f"'{V}'", d); put(doc_id, d)

# the designs, for later builds
P8 = ROOT / 'scripts' / 'present584'
if P8.exists(): shutil.rmtree(P8)
shutil.copytree(ROOT / 'scripts' / 'present577', P8)
for name, fn in (('choose.html', shared), ('team.html', team)):
    f = P8 / name; f.write_text(fn(f.read_text(encoding='utf-8'), name), encoding='utf-8')

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
