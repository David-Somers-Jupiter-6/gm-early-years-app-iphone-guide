#!/usr/bin/env python3
"""6.93 mock-up (from the 6.92 trial). David, 25 Dec 2026: "Add a new setting which is calm with the changes that you've
suggested, using A with C ... the welcome screen, the last bit that you've added, add that, and add a button that's something
along the lines of examples ... And I like that skip the introduction as well."

A fourth look in Settings: **Calm** (localStorage gmey-skin = 'calm'). It is Professional plus a marker, `<html data-skin="pro"
data-calm>`, on the guide and on every presentation, so every Professional rule still applies and nothing changes size.

What Calm changes
1. Everywhere: one flat background (no coloured glow) behind the fixed pages and all ten presentations. Colours only.
2. The Welcome (`#wel-doc`), which is made again when the look changes to or from Calm (the guide reloads its frame):
   - three parts, not four: Welcome, Using this guide, How can we help? (bars read Part n of 3);
   - the Welcome's third line says the handy tip in one sentence, with a **See examples** button under it. The button opens
     A handy tip as a page on request: it shows whole and waits; Back goes to the Welcome as you left it, Next goes on;
   - **Skip the introduction** (a box under the lines) goes straight to How can we help?;
   - each line appears whole in its place (no typing, no caret, no rise, earlier lines are not dimmed), bold in place of the
     yellow highlighter, plain signs in one tint;
   - between parts nothing moves: the title's words, its number and the body change with a fade; the ring and the line stay.
The other three looks are not changed (the same words, parts and timings as the 6.92 trial).

Writes preview/mockup-6.93.html only. The trial (6.92) and live (6.22) are untouched.
usage: python3 scripts/make693.py preview/index.html"""
import json, re, sys

V, OLD = '6.93', '6.92'
out = open(sys.argv[1], encoding='utf-8').read()
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
DOCS = 'wel sup gmd hvt bys hsi cnl ins sig nls'.split()


def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:100], s.count(a)); return s.replace(a, b)


def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))


def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)


# ====================================================================== 1. the look: 'calm' = Professional + data-calm
out = rep(out, " R.setAttribute('data-skin',k==='classic'?'classic':'pro'); if(k==='dark') R.removeAttribute('data-skin');\n",
          " R.setAttribute('data-skin',k==='classic'?'classic':'pro'); if(k==='dark') R.removeAttribute('data-skin');\n"
          " if(k==='calm') R.setAttribute('data-calm','');   /* 6.93: Calm = Professional with a marker */\n")
out = rep(out, """return k==='pro'||k==='classic'?h.replace(/<html\\b/i,'<html data-skin="pro"'):h; };""",
          """return k==='pro'||k==='classic'?h.replace(/<html\\b/i,'<html data-skin="pro"'+(R.hasAttribute('data-calm')?' data-calm=""':'')):h; };""")
out = rep(out, """ window.gmSetSkin=function(v){ v=v==='dark'||v==='classic'?v:'pro'; try{ localStorage.setItem('gmey-skin',v); }catch(e){}
  if(v==='dark') R.removeAttribute('data-skin'); else R.setAttribute('data-skin',v);
  var p=v==='dark'?'':'pro';
  [].forEach.call(document.querySelectorAll('iframe'),function(f){ try{ f.contentWindow.postMessage({act:'skin',skin:p},'*'); }catch(e){} }); };""",
          """ window.gmSetSkin=function(v){ v=v==='dark'||v==='classic'||v==='calm'?v:'pro'; try{ localStorage.setItem('gmey-skin',v); }catch(e){}
  var was=R.hasAttribute('data-calm'), calm=v==='calm';   /* 6.93 */
  if(v==='dark') R.removeAttribute('data-skin'); else R.setAttribute('data-skin',calm?'pro':v);
  if(calm) R.setAttribute('data-calm',''); else R.removeAttribute('data-calm');
  var p=v==='dark'?'':'pro';
  [].forEach.call(document.querySelectorAll('iframe'),function(f){ try{ f.contentWindow.postMessage({act:'skin',skin:p,calm:calm},'*'); }catch(e){} });
  if(was!==calm){ try{ window.dispatchEvent(new Event('gmlook')); }catch(e){} } };""")

# ====================================================================== 2. Settings: the fourth look
CK = ('<span class="set-ck" aria-hidden="true"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
      'stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></span></button>')
PRO = ('<span class="set-tx"><span class="set-t">Professional</span><span class="set-d">Light, with white cards</span></span>' + CK)
CALM = ('<button type="button" class="set-o" role="radio" aria-checked="false" data-look="calm"><span class="set-sw sw-calm" aria-hidden="true"><i></i><i></i><i></i></span>'
        '<span class="set-tx"><span class="set-t">Calm</span><span class="set-d">Plain, with less movement</span></span>' + CK)
out = rep(out, PRO, PRO + CALM)
out = rep(out, " function paint(){ var k=document.documentElement.getAttribute('data-skin')||'dark'; if(k!=='pro'&&k!=='classic') k='dark';",
          " function paint(){ var k=document.documentElement.getAttribute('data-skin')||'dark'; if(k!=='pro'&&k!=='classic') k='dark';"
          " if(k==='pro'&&document.documentElement.hasAttribute('data-calm')) k='calm';   /* 6.93 */")

CSS = """<style>/* ===== 6.93 Calm (Settings > Look). Professional plus <html data-calm>: one flat background, no coloured glow. Colours only. ===== */
html[data-calm] body,html[data-calm] #app{background:#EEF5FA!important}
@media (prefers-color-scheme:dark){html[data-calm] body,html[data-calm] #app{background:var(--c-bg-2)!important}}
#settings .sw-calm{background:#EEF5FA}
#settings .sw-calm i:nth-child(1){background:#0F2A3D}
#settings .sw-calm i:nth-child(2){background:#fff;box-shadow:inset 0 0 0 1px rgba(15,42,61,.16)}
#settings .sw-calm i:nth-child(3){background:#0E6185}
/* four looks: the list is a little tighter so the page still fits one screen on every iPhone */
@media (max-height:860px){html #settings .set-card{padding-top:10px;padding-bottom:10px;gap:8px}html #settings .set-card>.set-p,html #settings .set-card>.set-note{display:none}
 html #settings .set-ans{gap:6px}html #settings .set-o{min-height:68px;padding-top:6px;padding-bottom:6px}html #settings .set-opts{gap:8px}}
@media (max-height:700px){html #settings .set-o{min-height:62px}}
@media (max-height:600px){html #settings .set-o{min-height:50px;padding-top:2px;padding-bottom:2px}html #settings .set-opts{gap:6px}html #settings .set-sw{height:40px;width:38px}
 html #settings .set-sw i:nth-child(1){top:7px}html #settings .set-sw i:nth-child(2){top:15px;height:9px}html #settings .set-sw i:nth-child(3){bottom:5px;height:7px}
 html #settings .set-d{font-size:15px;line-height:1.2}html #settings .set-t{line-height:1.15}}
</style>
"""
k = out.index('<script type="application/json" id="'); out = out[:k] + CSS + out[k:]

# ====================================================================== 3. the guide: the Welcome is made again when the look changes to or from Calm
out = rep(out, "  var ov=null, fr=null, ready=false, queue=[], opens=0, owner=null;\n  function ensure(sec){ if(ov) return;\n"
          "    ov=d.createElement('div'); ov.id='wel-ov';",
          "  var ov=null, fr=null, ready=false, queue=[], opens=0, owner=null;\n"
          "  /* 6.93: the Calm look has its own Welcome (three parts; the handy tip on request). When the look changes to or from Calm the frame\n"
          "     loads the Welcome again, there and then (you are on Settings), so it is ready long before it is next opened */\n"
          "  window.addEventListener('gmlook',function(){ if(!fr) return; ready=false; queue=[]; fr.srcdoc=gmSkin(JSON.parse(d.getElementById('wel-doc').textContent)); send({act:'hide'}); });\n"
          "  function ensure(sec){ if(ov) return;\n    ov=d.createElement('div'); ov.id='wel-ov';")

# ====================================================================== 4. every presentation: the marker, and the flat background
MARK = """<style>/* 6.93 Calm: one flat background, no coloured light */
html[data-calm] #bg{display:none!important}
html[data-calm],html[data-calm] body{background:#EEF5FA!important}
</style>
<script>/* 6.93: the guide sets or clears the Calm marker when the look is changed in Settings */
addEventListener('message',function(e){ var m=e.data||{}; if(e.source!==window.parent||m.act!=='skin') return;
 if(m.calm) document.documentElement.setAttribute('data-calm',''); else document.documentElement.removeAttribute('data-calm'); });
</script>
"""
for i in DOCS:
    d = get(out, i + '-doc'); a = d.index('</head>'); d = d[:a] + MARK + d[a:]; out = put(out, i + '-doc', d)

# ====================================================================== 5. the Welcome in Calm
d = get(out, 'wel-doc')

# ---- 5a. the words Calm adds, and the parts in Calm's order
a = d.index('var W_='); W, e = json.JSONDecoder().raw_decode(d, a + len('var W_=')); assert d[e:e + 2] == ';\n', d[e:e + 20]
assert [p['title'] for p in W['parts']] == ['Welcome', 'Using this guide', 'A handy tip', 'How can we help?']
W['calm'] = {'line': ['screens', 'If you can, [read this guide on another screen] and sign in on your iPhone.'],
             'ex': 'See examples', 'skip': {'t': 'Skip the introduction', 'd': 'Go straight to How can we help?'}, 'ri': 'screens',
             'keep': ['GM Early Years App', 'step by step']}
SHAPE = """
/* 6.93 Calm (the look chosen in Settings; the guide loads this page again when it changes). Three parts: Welcome, Using this guide and
   How can we help?. The handy tip is no longer a part: the Welcome's third line says it in one sentence, and the See examples button
   under that line opens the tip as a page (SIDE) on request. Skip the introduction goes straight to How can we help?. */
var CALM=document.documentElement.hasAttribute('data-calm')&&!!W_.calm, SIDE=-1, CHEV9='<path d="M9 5.5l6.5 6.5L9 18.5"/>';
if(CALM){ (function(){ var C=W_.calm, a=W_.parts, w=a[0], use=a[1], tip=a[2], ask=a[3];
 w.pts=w.pts.concat([C.line]); w.ex={row:w.pts.length-1,t:C.ex}; w.skip={to:2,t:C.skip.t,d:C.skip.d,box:1};
 /* the lines stand whole, so their breaks are set with care: a name is never split over two lines, and no word is left alone on a last line */
 function glue(s){ (C.keep||[]).forEach(function(k){ s=s.split(k).join(k.replace(/ /g,'\u00A0')); }); return s.replace(/ ([^ ]+)$/,'\u00A0$1'); }
 a.forEach(function(x){ if(x.pts) x.pts=x.pts.map(function(q){ return [q[0],glue(q[1])]; }); });
 [w,use,ask].forEach(function(x,i){ x.bar='Part '+(i+1)+' of 3'; x.tk='Part '+(i+1); });
 tip.side=1; tip.ri=C.ri; tip.bar=w.bar; tip.tk=w.tk;
 W_.parts=[w,use,ask,tip]; SIDE=3; })(); }
"""
d = d[:a] + 'var W_=' + json.dumps(W, ensure_ascii=False) + ';' + SHAPE + d[e + 2:]

# ---- 5b. the lines: the See examples button under its line; the Skip box
d = rep(d, """ var pl='<ol class="pl">'+P.pts.map(function(x){ return '<li class="pt'+(x[0]==='tip'?' tip':'')+'">'+icHTML(x[0])+'<span class="tx" aria-label="'+esc(plain(x[1]))+'">'+typed(x[1],30)+'</span></li>'; }).join('')+'</ol>';""",
        """ var pl='<ol class="pl">'+P.pts.map(function(x,xi){ var tx='<span class="tx" aria-label="'+esc(plain(x[1]))+'">'+typed(x[1],30)+'</span>';
   if(P.ex&&P.ex.row===xi) tx='<span class="txw">'+tx+'<button type="button" class="exb" data-act="examples"><span>'+esc(P.ex.t)+'</span>'+svg(CHEV9)+'</button></span>';   /* 6.93 */
   return '<li class="pt'+(x[0]==='tip'?' tip':'')+'">'+icHTML(x[0])+tx+'</li>'; }).join('')+'</ol>';""")
d = rep(d, """  (P.skip?'<div class="duo"><button type="button" class="bt sec skp" data-act="skip"><span>'+esc(P.skip.t)+'</span></button></div>':'')+""",
        """  (P.skip&&P.skip.box?'<button type="button" class="skb" data-act="skip"><span class="skb-t"><b>'+esc(P.skip.t)+'</b><small>'+esc(P.skip.d)+'</small></span>'+svg(CHEV9)+'</button>':   /* 6.93 */
   P.skip?'<div class="duo"><button type="button" class="bt sec skp" data-act="skip"><span>'+esc(P.skip.t)+'</span></button></div>':'')+""")
d = rep(d, """ if(e.target.closest('[data-act="skip"]')){""", """ if(e.target.closest('[data-act="examples"]')){ openSide(); return; }   /* 6.93 */
 if(e.target.closest('[data-act="skip"]')){""")

# ---- 5c. each line appears whole, in its place; earlier lines stay as they are
d = rep(d, "sty(r.li,'transform',ap>=1?'':'translateY('+((1-ap)*10).toFixed(1)+'px)');",
        "sty(r.li,'transform',ap>=1||CALM?'':'translateY('+((1-ap)*10).toFixed(1)+'px)');\n"
        "   if(CALM){ var s9=ap>.5; if(r.s9!==s9){ r.s9=s9; r.li.classList.toggle('sh',s9); } }   /* 6.93: shown (its button can be pressed) */")
d = rep(d, "var nx=rows[k+1], dim=nx?1-.5*ez(pr(lt,nx.t0-.35,nx.t0)):1; dim=lerp(dim,1,ez(pr(lt,end,end+.6)));",
        "var nx=rows[k+1], dim=nx?1-.5*ez(pr(lt,nx.t0-.35,nx.t0)):1; dim=lerp(dim,1,ez(pr(lt,end,end+.6))); if(CALM) dim=1;")

d = rep(d, "words:plain(W_.parts[p].pts[i][1]).split(' ').length};", "words:plain(W_.parts[p].pts[i][1]).split(/[ \u00A0]/).length};")   # the same reading time

# ---- 5d. the tip as a page: whole, waiting; Back = the Welcome as you left it, Next = on to Using this guide
d = rep(d, " if(mode==='back'||RM){ me.lt=rA; drawP(rA); if(mode==='back') setPlay(false); }",
        " me.hold=mode==='side';   /* 6.93: 'side' = the tip, whole and waiting; 'whole' = the Welcome again after the tip, every line there, Next counting down */\n if(mode==='back'||mode==='side'||mode==='whole'||RM){ me.lt=rA; drawP(rA); if(mode==='back') setPlay(false); }")
d = rep(d, " if(JUMP){ JUMP=false; if(mode!=='back'&&!RM){", " if(JUMP){ JUMP=false; if(mode!=='back'&&mode!=='side'&&mode!=='whole'&&!RM){")
d = rep(d, " me.lp=loop(function(dt){ if(pp!==me) return false; if(!dt) return true; if(me.wait>0){",
        " me.lp=loop(function(dt){ if(pp!==me) return false; if(!dt||me.hold) return true; if(me.wait>0){")
d = rep(d, "function startPart(p){ setPlay(true); titleCard(p,function(){ show(p,'start'); }); }",
        "function startPart(p){ setPlay(true); titleCard(p,function(){ show(p,'start'); }); }\n"
        "/* 6.93 Calm: A handy tip, opened by See examples */\n"
        "function sideOn(){ var p=tc?tc.p:cur; return SIDE>=0&&p===SIDE; }\n"
        "function openSide(){ if(SIDE<0) return; setPlay(true); ppStop(); titleCard(SIDE,function(){ show(SIDE,'side'); }); }\n"
        "function sideBack(){ setPlay(true); if(RM||cur<0){ tcStop(true); ppStop(); setPart(0); placeT(); drawTC(99); show(0,'whole'); LASTP=0; return; }\n"
        " pushTo(0,-1,function(){ show(0,'whole'); }); }\n"
        "function sideNext(){ startPart(1); }")
d = rep(d, "function carry(){ var p=tc?tc.p:cur; setPlay(true); ppStop();\n",
        "function carry(){ var p=tc?tc.p:cur; setPlay(true); ppStop();\n if(p===SIDE&&SIDE>=0){ sideNext(); return; }   /* 6.93 */\n")
d = rep(d, "nb.addEventListener('click',function(){ setPlay(true);\n", "nb.addEventListener('click',function(){ setPlay(true);\n if(sideOn()){ sideBack(); return; }   /* 6.93 */\n")
d = rep(d, "nn.addEventListener('click',function(){ setPlay(true);\n", "nn.addEventListener('click',function(){ setPlay(true);\n if(sideOn()){ sideNext(); return; }   /* 6.93 */\n")
d = rep(d, "function ctl(){ var p=tc?tc.p:cur, ch=p>=0&&!!(W_.parts[p].ask||W_.parts[p].ans), an=",
        "function ctl(){ var p=tc?tc.p:cur, ch=p>=0&&!!(W_.parts[p].ask||W_.parts[p].ans||W_.parts[p].side), an=")
d = rep(d, " bars.forEach(function(b,k){ var v=k<p?1:k>p?0:(cur===p&&!tc?prog:0); b.style.transform='scaleX('+v.toFixed(3)+')'; }); }",
        " var sd=!!W_.parts[p].side;   /* 6.93: the tip belongs to Part 1 */\n"
        " bars.forEach(function(b,k){ var v=sd?(k===0?1:0):k<p?1:k>p?0:(cur===p&&!tc?prog:0); b.style.transform='scaleX('+v.toFixed(3)+')'; }); }")
d = rep(d, "else if(kp.ans) endOf(ASK); else startPart(P); }", "else if(kp.ans) endOf(ASK); else if(kp.side) openSide(); else startPart(P); }")

d = rep(d, " nw.classList.remove('leave','leaveR','on','anim','ready'); void nw.offsetWidth; nw.classList.add('on'); if(mode!=='back') nw.classList.add('anim');",
        " nw.classList.remove('leave','leaveR','on','anim','ready'); void nw.offsetWidth; nw.classList.add('on'); if(mode!=='back'&&mode!=='side'&&mode!=='whole') nw.classList.add('anim');")

# ---- 5e. between parts nothing moves: the title's words and the body change with a fade
d = rep(d, " var s=cur>=0?Z.scr[cur]:null; if(s){ s.style.opacity=(1-e).toFixed(3); s.style.transform='translate3d(0,'+(-10*e).toFixed(1)+'px,0)'; }",
        " var s=cur>=0?Z.scr[cur]:null; if(s){ s.style.opacity=(1-e).toFixed(3); s.style.transform=CALM?'':'translate3d(0,'+(-10*e).toFixed(1)+'px,0)'; }\n"
        " if(CALM) Z.hl.style.opacity=(1-ez(pr(e,0,.7))).toFixed(3);   /* 6.93 */")
d = rep(d, "function smIn(f,dir){   /* f 0..1: the new part arrives */\n",
        "function smIn(f,dir){   /* f 0..1: the new part arrives */\n if(CALM) Z.hl.style.opacity=ez(pr(f,.1,.6)).toFixed(3);   /* 6.93 */\n")
n = d.count("Z.hs.style.opacity='';"); assert n >= 2, n
d = d.replace("Z.hs.style.opacity='';", "Z.hs.style.opacity=''; Z.hl.style.opacity='';")

# ---- 5f. fitting: where Calm's first screen is still too tall at the smallest words, it is tightened in three steps
d = rep(d, " [[21,46],[20,44],[19,42],[18,40],[17,38],[17,36]].some(function(v){",
        " if(CALM) Z.scr.forEach(function(s){ s.classList.remove('k1','k2','k3'); });   /* 6.93 */\n"
        " [[21,46],[20,44],[19,42],[18,40],[17,38],[17,36]].some(function(v){")
d = rep(d, " // the question: roomy if it fits, otherwise tighter\n",
        " if(CALM) Z.scr.forEach(function(s,i){ var X=W_.parts[i]; if(X.ask||X.ans||X.shot) return;\n"
        "  ['k1','k2','k3'].some(function(c){ if($('.in',s).getBoundingClientRect().height<=avail-1) return true; s.classList.add(c); return false; }); });\n"
        " // the question: roomy if it fits, otherwise tighter\n")

# ---- 5f2. the bars: one for each part you go through (the tip is a page of Part 1), each in its part's own colour
i1 = d.index("var ACC="); i2 = d.index("$('#pg .bars').innerHTML=W_.parts.map(function(){ return '<i><b></b></i>'; }).join('');"); assert i1 < i2, (i1, i2)
d = rep(d, "$('#pg .bars').innerHTML=W_.parts.map(function(){ return '<i><b></b></i>'; }).join('');",
        "$('#pg .bars').innerHTML=W_.parts.map(function(x,i){ return x.side?'':'<i><b'+(CALM?' style=\"background:'+(x.acc||ACC[i])[0]+'\"':'')+'></b></i>'; }).join('');   /* 6.93 */")

# ---- 5g. for the checks
d = rep(d, "/* ===================== start ===================== */\nfunction boot(){",
        "PRES.calm=function(){ return CALM; }; PRES.side=function(){ return sideOn(); }; PRES.sideIndex=function(){ return SIDE; };   /* 6.93 */\n"
        "/* ===================== start ===================== */\nfunction boot(){")

# ---- 5h. how Calm looks in the Welcome
WELCSS = """<style>/* ===== 6.93 Calm: the Welcome ===== */
/* each line appears whole: no typing, no caret */
html[data-calm] .ty i{opacity:1!important}
html[data-calm] .ty i.cur::after{display:none!important}
/* bold in place of the highlighter */
html[data-calm] .ty mark,html[data-calm] .ty mark.dk{background:none!important;color:#0F2A3D!important;font-weight:650;padding:0;margin:0;border-radius:0;transition:none}
/* plain signs: one tint, one colour, no gloss */
html[data-calm] .pt>.ic:not(.rep){background:#D9E7EE!important;box-shadow:none!important;border-radius:13px!important;color:#0E6185!important}
html[data-calm] .pt>.ic:not(.rep)::after{display:none!important}
html[data-calm] .pt>.ic:not(.rep) svg{filter:none!important}
html[data-calm] .pt>.ic svg path{stroke-dashoffset:0!important}
html[data-calm] .pt>.ic:not(.rep) svg .x{stroke:currentColor!important}
/* the title stays in its place: its words change with a fade; the ring and the line under it do not move */
html[data-calm] .hh .L{transform:none!important}
html[data-calm] .rg-c{stroke-dashoffset:0!important;transition:stroke .3s ease}
html[data-calm] .sep{transform:none!important}
/* See examples: under the line it belongs to */
html[data-calm] .txw{flex:1;min-width:0;display:flex;flex-direction:column;align-items:flex-start}
html[data-calm] .txw>.tx{flex:none;width:100%}
.exb{-webkit-appearance:none;appearance:none;border:0;margin:10px 0 0;display:inline-flex;align-items:center;gap:5px;min-height:44px;padding:0 11px 0 16px;border-radius:22px;
 background:#fff;box-shadow:inset 0 0 0 1.5px rgba(15,42,61,.18),0 1px 2px rgba(15,42,61,.06);color:#0B5574;font:700 17px/1.1 'Source Sans 3',system-ui,sans-serif;white-space:nowrap;cursor:pointer;-webkit-tap-highlight-color:transparent}
.exb svg{flex:none;width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
.exb:active{background:#EAF2F6}
.pt:not(.sh) .exb{visibility:hidden}
/* Skip the introduction: there from the start */
html[data-calm] .scr .pts-b{opacity:1!important;pointer-events:auto!important;animation:none!important}
.skb{-webkit-appearance:none;appearance:none;border:0;margin:0;width:100%;box-sizing:border-box;display:flex;align-items:center;gap:10px;min-height:64px;padding:9px 12px 9px 16px;border-radius:18px;text-align:left;
 background:#fff;box-shadow:0 6px 18px rgba(15,42,61,.07),inset 0 0 0 1px rgba(15,42,61,.07);color:#1B2B36;font-family:'Source Sans 3',system-ui,sans-serif;cursor:pointer;-webkit-tap-highlight-color:transparent}
.skb-t{flex:1;min-width:0;display:flex;flex-direction:column;gap:2px}
.skb b{font-size:17px;font-weight:700;line-height:1.2;color:#0F2A3D}
.skb small{font-size:16px;line-height:1.25;color:#3D4D59}
.skb svg{flex:none;width:20px;height:20px;fill:none;stroke:#566775;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
.skb:active{background:#F1F6F9}
html:not(.kb) .exb:focus,html:not(.kb) .skb:focus{outline:none}
html.kb .exb:focus-visible,html.kb .skb:focus-visible{outline:3px solid #FFD84D;outline-offset:2px}
/* the smallest iPhones: tighter in three steps (fit()) */
html[data-calm] .scr.k1 .pl{gap:calc(var(--fs,20px)*.6)}
html[data-calm] .scr.k1 .pts-b{margin-top:calc(var(--fs,20px)*.7)}
html[data-calm] .scr.k1 .exb{margin-top:7px}
html[data-calm] .scr.k2 .skb{min-height:46px;padding-top:5px;padding-bottom:5px}
html[data-calm] .scr.k2 .skb small{display:none}
html[data-calm] .scr.k3 .pl{gap:calc(var(--fs,20px)*.4)}
html[data-calm] .scr.k3 .pts-b{margin-top:9px}
html[data-calm] .scr.k3 .exb{margin-top:4px}
@media (prefers-reduced-motion:reduce){html[data-calm] .rg-c{transition:none}}
</style>
"""
a = d.index('</head>'); d = d[:a] + WELCSS + d[a:]
out = put(out, 'wel-doc', d)

# ====================================================================== 6. the version, and its row in the revision history
rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[0] == OLD, rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">%s</span>' % OLD.replace('.', '·'))
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">25 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from %s): a fourth look in Settings, Calm. One flat background; in the Welcome each line appears whole, '
       'the handy tip opens from a See examples button, and Skip the introduction goes straight to How can we help?</span></span></div></li>' % OLD.replace('.', '·'))
out = out[:a] + ROW + out[a:]
n = len(re.findall(r'(?<![\d.])6\.92(?!\d)', out)); assert n == out.count(OLD), (n, out.count(OLD))
out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace(OLD.replace('.', '·'), OLD)
got = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out)[:3]; assert got == [V, OLD, '6.79'], got
o = 'preview/mockup-%s.html' % V
open(o, 'w', encoding='utf-8').write(out)
print('written', o, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
