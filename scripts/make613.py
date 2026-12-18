"""6.13 (mock-up, from mock-up 6.12). David, 18 Dec 2026: "after the find your health visitor, I want it to go directly to ...
how to sign in ... you will need to have a preamble that explains how the sign-in page works ... Currently, it says how to sign
in, but it doesn't use the title that the other pages do ... I actually quite like that how to sign in design, but it just
doesn't match ... make it look professional and polished. If you've got to change some of the text for the preamble, please do
... clear for somebody who doesn't know what they're doing."

1. The way through the guide: Find your team -> How to sign in (Before you sign in and Let's sign in stay in Troubleshooting,
   under the Sign-in troubleshooter). The hv page's Next goes to #s3; the s3 page's Back goes to #hv. How to sign in's Back on
   its first screen goes back to the page you came from (Find your team, or Let's sign in from the Sign-in troubleshooter, or
   Contents), not always to Let's sign in.
2. How to sign in opens with an introduction in the same style as every other presentation's first part:
   the title in its place (a ring with a sign-in sign, HOW TO SIGN IN, "4 things to know", the line under it), then four points
   typed one after another with the words to notice highlighted:
     There are 6 short steps. Each one has a short video.
     Watch the video, then do the same on your phone.
     After each step, we'll ask if it worked. If not, we'll show you what to do.
     Have your Activation Link text and your NHS login email and password ready.
   At the bottom, in place of the progress line: "When you're ready, tap Next to start." and, once the points are typed, the
   yellow ring round Next (as on Find your team's card). Opening How to sign in no longer starts Step 1 by itself.
   (Before: a different opening, "You're ready to sign in / How to sign in", the six steps listed and a Start button, lower down
   and without the title.)
3. The other screens that had no title (Welcome back, when you come back part-way; Your results, at the end) get the same title
   in the same place (HOW TO SIGN IN, "Welcome back" / "Your results"), with their words underneath.
The six steps themselves are unchanged. Writes preview/mockup-6.13.html and releases/GM_Early_Years_App_iPhone_v6.13.html.
Trial 6.11, live 5.63.
usage: python3 scripts/make613.py releases/GM_Early_Years_App_iPhone_v6.12.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '6.13', '6.12'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


def get(i):
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); return json.loads(s[a:s.index('</script>', a)])


def put(i, h):
    global s
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); b = s.index('</script>', a)
    s = s[:a] + json.dumps(h, ensure_ascii=False).replace('</', '<\\/') + s[b:]


def span(i):
    m = re.search(r'<section class="screen[^"]*" id="%s"' % re.escape(i), s); assert m, i
    a = m.start(); b = s.find('<section class="screen', a + 10); return a, (b if b > 0 else len(s))


def secrep(i, a, b, n=1):
    global s
    x, y = span(i); t = s[x:y]; assert t.count(a) == n, (i, a[:80], t.count(a)); s = s[:x] + t.replace(a, b) + s[y:]


def drep(d, a, b, n=1):
    assert d.count(a) == n, (a[:100], d.count(a)); return d.replace(a, b)


# ---------- version ----------
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 0, k; s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
n = 0
for d_id in re.findall(r'<script type="application/json" id="([a-z]+-doc)">', s):
    d = get(d_id)
    if f' · {OLD} · ' not in d and f"'{OLD}'" not in d: continue
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d); put(d_id, d); n += 1
assert n >= 5, n

# ---------- 1. the way through: Find your team -> How to sign in ----------
secrep('hv', '<a class="nav-btn nav-next" href="#signin">', '<a class="nav-btn nav-next" href="#s3">')
secrep('s3', '<a class="nav-btn nav-back" href="#bys">', '<a class="nav-btn nav-back" href="#hv">')
rep("    else if(m.act==='close'){ close(); if(location.hash==='#s3') location.hash='#signin'; }   /* 5.92: was #bys */",
    "    else if(m.act==='close'){ close(); if(location.hash==='#s3') location.hash='#'+S3FROM; }   /* 6.13: back to where you came from (was #signin) */")
rep("  function saved(){ try{ var x=JSON.parse(localStorage.getItem('gmey-how-to-sign-in')||'null');",
    "  /* 6.13: the page you came to How to sign in from (Find your team, Let's sign in, Contents ...); Back on its first screen goes there */\n"
    "  var S3FROM='hv'; window.addEventListener('hashchange',function(e){ var o=String(e.oldURL||'').split('#')[1]||'', n=location.hash.slice(1);\n"
    "    if(n==='s3'&&o&&o!=='s3') S3FROM=decodeURIComponent(o); });\n"
    "  function saved(){ try{ var x=JSON.parse(localStorage.getItem('gmey-how-to-sign-in')||'null');")

# ---------- 2-3. How to sign in: the introduction, and the same title on every screen ----------
d = get('hsi-doc')
# the words and signs
d = drep(d, "var AG={k:'You’re ready to sign in',h:'How to sign in',",
         "/* 6.13: the introduction, in the same style as every presentation's first part, and the title for the screens that had none */\n"
         "var PRE={h:'How to sign in',s:'4 things to know',go:'When you’re ready, tap <b>Next</b> to start.',goPlain:'When you’re ready, tap Next to start.',\n"
         " pts:[['steps','There are [6 short steps]. Each one has a short video.'],\n"
         "      ['phone','Watch the video, then [do the same] on your phone.'],\n"
         "      ['ask','After each step, we’ll ask [if it worked]. If not, we’ll show you what to do.'],\n"
         "      ['key','Have your [Activation Link] text and your [NHS login] email and password ready.']],\n"
         " sub:{back:'Welcome back',res:'Your results'}};\n"
         "var PICO={steps:'<path d=\"M9.5 6.5H20M9.5 12H20M9.5 17.5H20\"/><path d=\"M4.6 6.5h.01M4.6 12h.01M4.6 17.5h.01\" stroke-width=\"3\"/>',\n"
         " phone:'<rect x=\"7\" y=\"2.5\" width=\"10\" height=\"19\" rx=\"2.6\"/><path d=\"M11 18.3h2\"/>',\n"
         " ask:'<path d=\"M4.5 19V6.5a2 2 0 0 1 2-2h11a2 2 0 0 1 2 2v7.5a2 2 0 0 1-2 2H8z\"/><path d=\"M10.3 8.9a1.8 1.8 0 1 1 2.5 1.7c-.5.2-.8.6-.8 1.1v.3M12 13.9v.01\"/>',\n"
         " key:'<circle cx=\"8\" cy=\"15.5\" r=\"4\"/><path d=\"M10.9 12.6 19.5 4M16.3 7.2l2.6 2.6M14 9.5l1.9 1.9\"/>',\n"
         " signin:'<path d=\"M14 4h4a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2h-4\"/><path d=\"M10 16l4-4-4-4M14 12H4\"/>'};\n"
         "function hdHTML(h,sb){ return '<div class=\"hd\"><div class=\"rg\"><svg viewBox=\"0 0 48 48\" aria-hidden=\"true\"><circle class=\"rg-t\" cx=\"24\" cy=\"24\" r=\"22.5\"/>'+\n"
         "  '<path class=\"rg-c\" pathLength=\"1\" style=\"stroke-dashoffset:0\" d=\"M24 1.5a22.5 22.5 0 1 1 0 45a22.5 22.5 0 1 1 0-45\"/></svg><b class=\"rgi\" aria-hidden=\"true\">'+svg(PICO.signin)+'</b></div>'+\n"
         "  '<div class=\"hx\"><h2 class=\"hh\">'+esc(h)+'</h2><div class=\"hs\"><span>'+esc(sb)+'</span></div></div></div><div class=\"sep\"></div>'; }\n"
         "var AG={k:'You’re ready to sign in',h:'How to sign in',")
# the screens: the introduction (new), and the title on the Welcome back / results screen
d = drep(d, "var ag='<section id=\"ag\" aria-label=\"'+esc(AG.h)+'\"><div class=\"ag-k\">'",
         "var ag='<section id=\"ag\" aria-label=\"'+esc(AG.h)+'\" style=\"--a:'+GRP.start.a[0]+';--a-rgb:'+GRP.start.a[1]+'\">'+hdHTML(PRE.h,PRE.sub.res)+'<div class=\"ag-k\">'")
d = drep(d, "st.innerHTML=scenes+ag+'<div id=\"sw\"></div><div id=\"blk\"></div>';",
         "PRE.T=PRE.pts.map(function(x){ return typed(x[1]); });\n"
         "var pre='<section id=\"pre\" aria-label=\"'+esc(PRE.h)+'\" style=\"--a:'+GRP.start.a[0]+';--a-rgb:'+GRP.start.a[1]+'\">'+hdHTML(PRE.h,PRE.s)+\n"
         " '<div class=\"pr-b\"><ol class=\"pr-l\">'+PRE.pts.map(function(x,i){ return '<li class=\"pr-p\"><span class=\"pr-i\" aria-hidden=\"true\">'+svg(PICO[x[0]])+'</span>'+\n"
         "  '<p class=\"pr-x\"><span class=\"vh\">'+esc(PRE.T[i].plain)+'</span><span class=\"ty\" aria-hidden=\"true\">'+PRE.T[i].html+'</span></p></li>'; }).join('')+'</ol></div></section>';\n"
         "st.innerHTML=scenes+ag+pre+'<div id=\"sw\"></div><div id=\"blk\"></div>';")
# its timing: typed at the same speed as the steps; the opening waits at the end of the last point
d = drep(d, "function ord(b){ var O=PARTS[b.p].O;",
         "(function(){ var T=.45; PRE.T.forEach(function(X){ var s=X.plain, times=[], tt=T;\n"
         "  for(var c=0;c<s.length;c++){ times.push(tt); tt+=1/CPS; var ch=s.charAt(c); if(ch===','||ch===':') tt+=.2; else if(ch==='.'&&c<s.length-1) tt+=.3; }\n"
         "  X.tm={t0:T,times:times,te:tt,h0:tt+.2}; T=tt+.85; });\n"
         " var L=PRE.T[PRE.T.length-1], w=L.tm.h0+.3*Math.max(0,L.marks-1)+.6; B[0].w=w; B[0].d=w+1.1; })();   /* 6.13: the introduction; it waits once the last highlight is drawn */\n"
         "function ord(b){ var O=PARTS[b.p].O;")
d = drep(d, "var SW=$('#sw'), BLK=$('#blk'), PGT=$('#pg .pg-t'), PGB=$$('#pg .pg-b i');",
         "var PRE_E={el:$('#pre'),b:$('#pre .pr-b'),l:$('#pre .pr-l'),rows:$$('#pre .pr-p').map(function(li,i){ return {li:li,ic:$('.pr-i',li),ty:$('.ty',li),\n"
         "  ch:$$('.ty i:not(.k0)',li),k0:$('.ty i.k0',li),marks:$$('.ty mark',li),n:-1,cur:null,cb:-1,X:PRE.T[i]}; })};\n"
         "var AGH={hd:$('#ag .hd'),sep:$('#ag .sep'),hs:$('#ag .hs span')}, PGE=$('#pg');\n"
         "var SW=$('#sw'), BLK=$('#blk'), PGT=$('#pg .pg-t'), PGB=$$('#pg .pg-b i');")
# fitting: the same title size and place as the steps; the introduction's words as large as fit (20 px down to 17)
d = drep(d, " var aMin=Math.min.apply(null,PS.map(function(Z){return Z.avail}));",
         " var top0=parseFloat(PS[0].sep.style.top), rt0=top0+14;   /* 6.13: the introduction and the Welcome back / results screen */\n"
         " [PRE_E.el,AGE.el].forEach(function(el){ el.style.setProperty('--rs',rs+'px'); el.style.setProperty('--hs',common+'px');\n"
         "  $('.hd',el).style.minHeight=Math.ceil(hdH)+'px'; $('.sep',el).style.top=top0+'px'; });\n"
         " PRE_E.b.style.top=rt0+'px'; PRE_E.b.style.height=Math.max(0,H-rt0-10)+'px'; AGE.el.style.paddingTop=rt0+'px';\n"
         " PRE_E.el.classList.remove('tight'); var pf=20;\n"
         " function preFits(){ return PRE_E.l.getBoundingClientRect().height<=H-rt0-12; }\n"
         " for(;pf>17;pf--){ PRE_E.el.style.setProperty('--pf',pf+'px'); if(preFits()) break; }\n"
         " PRE_E.el.style.setProperty('--pf',pf+'px'); if(!preFits()) PRE_E.el.classList.add('tight');\n"
         " var aMin=Math.min.apply(null,PS.map(function(Z){return Z.avail}));")
# drawing
d = drep(d, " if(agNeed()>H) AGE.el.classList.add('tightest');\n",
            " if(agNeed()>H) AGE.el.classList.add('tightest');\n if(agNeed()>H) AGE.el.classList.add('tightest2');   /* 6.13: with the title, on the iPhone SE */\n")
d = drep(d, "AGE.el.classList.remove('tight','tighter','tightest');", "AGE.el.classList.remove('tight','tighter','tightest','tightest2');")
d = drep(d, " drawAgenda(y,ty);\n S.ans=ka;", " drawAgenda(y,ty);\n drawPre(y,ty);\n S.ans=ka;")
d = drep(d, "function drawAgenda(x,t){\n var on=x.k==='ag'||x.k==='out'||x.k==='end'; root(AGE.el,on); if(!on) return;",
         "/* 6.13: the introduction: the title in its place, then each point typed, its words to notice highlighted */\n"
         "function drawPre(x,t){\n"
         " var on=x.k==='ag'&&!(S.resume>0); root(PRE_E.el,on); if(!on) return;\n"
         " var out=S.rel?ez(pr(t,x.w,x.w+.5)):0; fx(PRE_E.b,1-out,0,-14*out,1,out*6);\n"
         " PRE_E.rows.forEach(function(r){ var tm=r.X.tm, nin=ez(pr(t,tm.t0-.35,tm.t0));\n"
         "  fx(r.li,nin,0,10*(1-nin),1,0); fx(r.ic,nin,0,0,lerp(.6,1,bk(pr(t,tm.t0-.35,tm.t0+.05))),0);\n"
         "  var n=count(tm.times,t);\n"
         "  if(n!==r.n){ var lo=r.n<0?0:Math.min(n,r.n), hi=r.n<0?r.X.len:Math.max(n,r.n); for(var c=lo;c<hi;c++) r.ch[c].classList.toggle('on',c<n); r.n=n; }\n"
         "  var cu=null, cb=1; if(t>=tm.t0-.1&&t<tm.te+.6&&!RM){ cu=n>0?r.ch[n-1]:r.k0; if(t>tm.te) cb=Math.floor((t-tm.te)/.5)%2===0?1:0; }\n"
         "  if(cu!==r.cur){ if(r.cur) r.cur.classList.remove('cur'); if(cu) cu.classList.add('cur'); r.cur=cu; } if(r.cb!==cb){ r.cb=cb; r.ty.style.setProperty('--cb',cb); }\n"
         "  r.marks.forEach(function(m,k){ var e=RM?(t>=tm.h0?1:0):ez(pr(t,tm.h0+k*.3,tm.h0+k*.3+.45)); sty(m,'backgroundSize',(e*100).toFixed(1)+'% 100%');\n"
         "   var dk=e>.97; if(m._dk!==dk){ m._dk=dk; m.classList.toggle('dk',dk); } }); });\n"
         "}\n"
         "function drawAgenda(x,t){\n var on=(x.k==='ag'&&S.resume>0)||x.k==='out'||x.k==='end'; root(AGE.el,on); if(!on) return;   // 6.13: the opening is the introduction")
d = drep(d, " if(AGE._m!==mode){AGE._m=mode;AGE.el.classList.toggle('res',mode===2)}",
         " if(AGE._m!==mode){AGE._m=mode;AGE.el.classList.toggle('res',mode===2)}\n"
         " var hst=mode===2?PRE.sub.res:PRE.sub.back; if(AGH.hs._t!==hst){ AGH.hs._t=hst; AGH.hs.textContent=hst; }   /* 6.13: the title, as on every screen */\n"
         " var he=mode===2?ez(pr(t,.55,1.0)):ez(pr(t,0,.3)); fx(AGH.hd,he,0,0,1,0); op(AGH.sep,he);")
d = drep(d, " if(x.k==='ag') lab='<b>'+NP+' steps</b>'+esc(AG.h);",
         " var intro=x.k==='ag'&&!(S.resume>0)&&!S.rel;   /* 6.13: the introduction: what to tap, then the ring round Next */\n"
         " if(PGE._u!==intro){ PGE._u=intro; PGE.classList.toggle('up',intro); }\n"
         " var cue=intro&&t>=x.w-.05; if(PGE._c!==cue){ PGE._c=cue; D.documentElement.classList.toggle('cue',cue); }\n"
         " if(intro) lab=PRE.go;\n"
         " else if(x.k==='ag') lab='<b>'+NP+' steps</b>'+esc(AG.h);")
d = drep(d, " if(x.k==='ag') s=S.resume>0?AG.back.h:AG.h;",
         " if(x.k==='ag') s=S.resume>0?AG.back.h:PRE.h+'. '+PRE.s+'. '+PRE.T.map(function(X){return X.plain}).join(' ')+' '+PRE.goPlain;")
# opening How to sign in shows the introduction and waits for Next (it used to start Step 1 by itself)
d = drep(d, "  if(m.act==='start'){ if(cur().k==='ag'&&S.resume>0) cont(); else if(cur().k==='ag'&&!S.rel) release(); else if(cur().k!=='end'){ setPlay(true); kick(); } }",
         "  if(m.act==='start'){ if(cur().k==='ag'&&S.resume>0) cont(); else if(cur().k==='ag'&&!S.rel){} else if(cur().k!=='end'){ setPlay(true); kick(); } }   /* 6.13: the introduction waits for Next */")
d = drep(d, "  else if(m.act==='resume'){ var y=cur(); if(y.k==='ag'&&S.resume>0){} else if(y.k==='ag'&&!S.rel) release(); else if(y.k!=='end'){ setPlay(true); kick(); } }",
         "  else if(m.act==='resume'){ var y=cur(); if(y.k==='ag'&&S.resume>0){} else if(y.k==='ag'&&!S.rel){} else if(y.k!=='end'){ setPlay(true); kick(); } }")
CSS = """<style>/* 6.13: How to sign in's introduction, and its title on every screen */
#pre{position:absolute;inset:0;visibility:hidden}
#pre .pr-b{position:absolute;left:var(--pad);right:var(--pad)}
.pr-l{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:calc(var(--pf,20px)*.95)}
.pr-p{display:flex;gap:15px;align-items:flex-start}
.pr-i{flex:none;width:var(--pi,44px);height:var(--pi,44px);border-radius:50%;display:grid;place-items:center;background:rgba(var(--a-rgb),.17);
 box-shadow:inset 0 0 0 1.5px rgba(var(--a-rgb),.6),0 0 22px rgba(var(--a-rgb),.18);color:#fff}
.pr-i svg{width:56%;height:56%;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;overflow:visible}
.pr-x{flex:1;min-width:0;margin:0;font-size:var(--pf,20px);line-height:1.32;font-weight:500;color:#EEF3F7;padding-top:calc((var(--pi,44px) - var(--pf,20px)*1.32)/2)}
#pre.tight{--pi:38px}#pre.tight .pr-l{gap:calc(var(--pf,20px)*.7)}
.rg b.rgi svg{position:static;inset:auto;width:54%;height:54%;fill:none;stroke:currentColor;stroke-width:2.1;stroke-linecap:round;stroke-linejoin:round}
#ag{justify-content:flex-start}
#ag .ag-k{display:none!important}
#ag .ag-h{text-transform:none;font-size:24px;line-height:1.15;margin:0 0 8px!important}
#ag.tight .ag-h{font-size:22px;margin:0 0 5px!important}
#ag.tightest2 .ag-h{font-size:21px;margin:0 0 2px!important}#ag.tightest2 .ag-l{margin-top:5px;gap:2px}#ag.tightest2 .ag-i{min-height:38px}#ag.tightest2 .ag-n{width:32px;height:32px}#ag.tightest2 .ag-b{margin-top:6px}
#pg.up .pg-bars{visibility:hidden}
#tp #pg.up>.pg-t{visibility:visible!important;height:16px;overflow:visible;font:500 16px/16px 'Source Sans 3',sans-serif;color:#EEF3F7;text-overflow:clip}
#pg.up .pg-t b{font:700 16px/16px 'Source Sans 3',sans-serif;color:inherit;letter-spacing:0;text-transform:none;margin:0}
html.cue #nn{outline:3px solid var(--hl);outline-offset:4px;animation:cueP 1.8s ease-in-out infinite}
@keyframes cueP{50%{outline-offset:7px}}
@media (prefers-reduced-motion:reduce){html.cue #nn{animation:none}}
html[data-skin="pro"] .pr-i{background:rgb(var(--a-rgb));box-shadow:0 4px 12px rgba(var(--a-rgb),.32);color:#0B1824}
html[data-skin="pro"] .pr-x,html[data-skin="pro"] #tp #pg.up>.pg-t{color:#0F2A3D}
html[data-skin="pro"].cue #nn{outline-color:#E8A400}
</style>
"""
d = drep(d, '<style>/* from 5.96: the centre control', CSS + '<style>/* from 5.96: the centre control')
put('hsi-doc', d)

# ---------- revision history ----------
a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.12</span>')
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">18 Dec 2026</span>'
       '<span class="rv5-p">Mock-up: after Find your team the guide goes straight to How to sign in, which opens with a short '
       'introduction (4 things to know) and the same title as every other part; then tap Next to start</span></span></div></li>')
s = s[:a] + ROW + s[a:]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
