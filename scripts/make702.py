#!/usr/bin/env python3
"""7.02 mock-up (from mock-up 7.00; 7.01 = pictures only: four ideas, A bold only, B bold on quieter words, C the fact first,
D the fact first with a short list). David, 29 Dec 2026: "the highlight will never look professional ... we really need to
know certain text, certain bits of information that the user really does need to know ... if it's just text, people don't
read it. They'll just scan ... Can you come up with something that looks professional?" He chose idea D.

The idea: carers scan, so write for the scanning. The thing to know comes first, as a short bold line; the detail sits under
it, quieter. A carer who reads only the bold lines has still read the facts. Nothing is added to the page: no box, no fill.

1. THE PROFESSIONAL LOOK HAS NO HIGHLIGHT BOX (six presentations: wel, hvt, bys, hsi, cnl, ins). The style block that drew
   the amber-lined box (6.94) is replaced: a key word or the name of something to tap is plain bold, in its line's own ink.
   Dark cinema keeps its yellow highlighter. Calm is Professional with a marker, so in Calm the five presentations other than
   the Welcome lose the box too; the Welcome in Calm keeps its own bold lines (its rule is `:not([data-calm])`).
   EVERY BOLD WORD KEEPS THE WIDTH IT HAD (see bold() below): bold letters are wider, a wider word can break a line in a
   new place, and then a line of words or a step's video changes size (weight 700 alone changed one video and made four
   screens' words 1 px smaller). `window.lk7()`, called at the start of every fit(), measures each word of each key word in
   the browser showing it and sets its letters closer by the difference. So every line breaks where it did in 7.00.

2. THE FACT FIRST. In the words, a point that starts "[[The fact]] the rest" shows the fact as a line of its own
   (`mark.ld`: bold, the point's own size) and the rest under it at 17 px, quieter. Still typed, the fact first.
   - `#hsi-doc` (How to sign in's first screen, "3 things to know"): the two points, and the troubleshooter's second point.
   - `#wel-doc` (the Welcome and A handy tip), in the Professional look only: `W_.lead` holds its words. Calm and Dark
     cinema keep the words they had.

3. A SHORT LIST TO HAVE READY (`#hsi-doc`). The third point, what the carer must have, is a list in a box of its own
   (`li.pr-p.kp7`): its heading typed, then each thing typed with a tick that arrives with it (`.kr.on`).

Not changed, and said so to David: the words of Check your NHS login's and Install the App's first screens, Find your team
and Before you sign in (they are bold in place of boxed, no more); they need his words first.

Writes preview/mockup-7.02.html only. The trial (6.92) and live (6.22) are untouched.
usage: python3 scripts/make702.py preview/mockup-7.00.html"""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from search_words import entries      # noqa: E402

V, OLD = '7.02', '7.00'
out = open(sys.argv[1], encoding='utf-8').read()
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'


def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:100], s.count(a)); return s.replace(a, b)


def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))


def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)


# ====================================================================== 1. no highlight box in the Professional look
BOX = re.compile(r'<style>/\* =====[^\n]{0,40}the highlight is an amber-lined box.*?</style>', re.S)


def bold(pfx, steps):
    """the block that takes the amber box's place: what matters is bold, and nothing else.

    Bold letters are wider than the letters they replace, and by a different amount for each letter (0.009 em for an o, 0.04 em
    for a w, over the weight 500 they had; less over the 600 they had beside a step's video, `.vd`, in the three step guides:
    steps=True). A wider word can break a line in a new place, and then a line of words or a step's video changes size. So each
    word of a key word is set to exactly the width it had: lk7() measures it in the browser that is showing it (its own letters,
    at 100 px, bold and at the weight it had) and sets its letters closer by the difference, as `--b7` on each letter. It runs
    at the start of every fit(), so the page is always measured with the widths in place. The CSS carries the average
    (-.02 em / -.0125 em) for the moment before that. The room the box had at each side (padding with its opposite margin:
    nothing is drawn in it) stays, because it took part in where a line broke.
    Checked at 17 sizes by scripts/check_702.py: every line breaks where it did, and every key word sits where it did."""
    p2 = pfx + ' .ty mark:not(.ld)'
    css = ('<style>/* ===== 7.02 Professional: what matters is in bold, in its line\'s own ink. No box and no fill (was an amber-lined box) ===== */\n'
           + p2 + '{font-size:1em;font-weight:700;color:inherit;background:none;border-radius:0;padding:0 2.6px;margin:0 -2.6px;box-shadow:none}\n'
           + p2 + ',' + p2 + ' i{letter-spacing:var(--b7,-.02em)}\n'
           + ((pfx + ' .vd .ty mark:not(.ld),' + pfx + ' .vd .ty mark:not(.ld) i{letter-spacing:var(--b7,-.0125em)}\n') if steps else '')
           + p2 + ':has(+i.pn),' + p2 + ':has(+.tw){padding-right:1.6px;margin-right:-1.6px}\n'
           + p2 + '.dk{color:inherit}\n'
           + pfx + ' #pg .t.up mark{font-weight:700;color:inherit;background:none;box-shadow:none;padding:0;margin:0;border-radius:0}\n'
           '</style>\n')
    js = r"""<script>/* 7.02: each word of a bold key word keeps exactly the width it had, so every line breaks where it did (see scripts/make702.py) */
window.lk7=function(){
 try{
  var D=document, ms=D.querySelectorAll('.ty mark:not(.ld)'), memo=window.lk7.m||(window.lk7.m={}), box=null, i, j, q, m, cs, was, key, ls, wd, sp, sh, wb, wo, v, k;
  if(!ms.length||!D.body) return;
  if(D.fonts&&D.fonts.check&&!D.fonts.check('700 20px "Source Sans 3"')) return;            /* not with a stand-in font */
  var look=(D.documentElement.getAttribute('data-skin')||'')+(D.documentElement.hasAttribute('data-calm')?'c':'');
  function word(){                                                                           /* the letters in wd: one word */
   if(!wd.length) return;
   var t='', a; for(a=0;a<wd.length;a++) t+=wd[a].textContent; k=key+t;
   if(!(k in memo)){
    if(!box){ box=D.createElement('span'); box.className='ty'; box.setAttribute('aria-hidden','true');
     box.style.cssText='position:absolute;left:-99999px;top:0;visibility:hidden;white-space:nowrap;font-size:100px;line-height:1;pointer-events:none'; D.body.appendChild(box); }
    box.style.fontFamily=cs.fontFamily; box.style.fontWeight=cs.fontWeight;
    sh=m.cloneNode(false); sh.removeAttribute('style'); sh.style.padding='0'; sh.style.margin='0';
    for(a=0;a<wd.length;a++){ q=wd[a].cloneNode(true); q.removeAttribute('style'); q.style.setProperty('--b7','0em'); sh.appendChild(q); }
    box.appendChild(sh);
    if(getComputedStyle(sh).fontWeight!=='700'){ memo[k]=null; }                             /* another look: its key words are not bold */
    else{ wb=sh.getBoundingClientRect().width; sh.style.fontWeight=was; wo=sh.getBoundingClientRect().width;
     v=(wo-wb)/100/wd.length-.0005; memo[k]=(wb>0&&wo>0&&v<.01&&v>-.07)?v.toFixed(4)+'em':null; }
    box.removeChild(sh);
   }
   for(a=0;a<wd.length;a++){ if(memo[k]===null) wd[a].style.removeProperty('--b7'); else wd[a].style.setProperty('--b7',memo[k]); }
   wd=[];
  }
  for(i=0;i<ms.length;i++){ m=ms[i]; if(!m.parentNode) continue;
   cs=getComputedStyle(m.parentNode); was=(@@VD@@&&m.closest('.vd'))?'600':cs.fontWeight; key=look+'|'+was+'|'+cs.fontFamily+'|';
   if(m._b7===key+m.textContent) continue;
   ls=m.querySelectorAll('i'); wd=[]; sp=[]; k='';
   for(j=0;j<ls.length;j++){
    if(/^\s*$/.test(ls[j].textContent)){ word(); sp.push(ls[j]); } else wd.push(ls[j]);
   }
   word();
   for(j=0;j<sp.length;j++){ if(memo[k]===null) sp[j].style.removeProperty('--b7'); else sp[j].style.setProperty('--b7','0em'); }   /* a space is as wide as it was */
   m._b7=key+m.textContent;
  }
  if(box) D.body.removeChild(box);
 }catch(e){}
};
</script>""".replace('@@VD@@', 'true' if steps else 'false')
    return css + js


D = {}
for i in ('wel-doc', 'hvt-doc', 'bys-doc', 'hsi-doc', 'cnl-doc', 'ins-doc'):
    d = get(out, i); assert len(BOX.findall(d)) == 1, i
    pfx = 'html[data-skin="pro"]:not([data-calm])' if i == 'wel-doc' else 'html[data-skin="pro"]'
    assert (pfx + ' .ty mark{') in BOX.search(d).group(0), i
    steps = '.vd .ty mark{font-weight:600}' in d; assert steps == (i in ('hsi-doc', 'cnl-doc', 'ins-doc')), i
    d = BOX.sub(lambda m: bold(pfx, steps), d); assert '#EE9A0A' not in d and 'hl94' not in d, i
    assert d.index('window.lk7=') < d.index('</head>'), i
    d = rep(d, '\nfunction fit(){\n', '\nfunction fit(){ if(window.lk7) lk7();   /* 7.02: key words at the width they had, before anything is measured */\n')
    D[i] = d

# ====================================================================== 2 and 3. How to sign in's first screen
h = D['hsi-doc']
# the words: [[the fact]] the rest; and the list
h = rep(h, "['steps','There are [7 short steps]. Watch each one, then do the same on your phone.']",
        "['steps','[[7 short steps]] Watch each one, then do the same on your phone.']")
h = rep(h, "['auto','Each step moves on by itself. Tap [Pause] if you need more time.']",
        "['auto','[[Each step moves on by itself]] Tap [Pause] if you need more time.']")
h = rep(h, "['key','Have ready: your [Activation Link] text, and your NHS login email and password.']",
        "['key',{h:'Have these ready',rows:['Your [Activation Link] text','Your [NHS login] email and password']}]")
h = rep(h, "ptsT:['ask','After each step, we ask if it worked. Tap [Yes] or [No].']",
        "ptsT:['ask','[[We ask if each step worked]] Tap [Yes] or [No].']")
# typed(): a line may start with its fact. typedList(): a heading and its rows, typed as one run of letters
a = h.index('function typed(src){'); b = h.index('function btnHTML', a)
assert "return {html:out,len:n,marks:m,plain:src.replace(/[\\[\\]]/g,'')};" in h[a:b]
h = h[:a] + r"""function typed(src){
 /* 7.02: "[[The fact]] the rest" = the fact first, on a line of its own (mark.ld), with a short rest after it (pz); say = how it is read aloud */
 var pm94=false, out='<i class="k0"></i>', n=0, m=0, pz=null, say=null, lead=/^\[\[([^\]]+)\]\]\s*/.exec(src);
 if(lead){ out+='<mark class="ld">'; for(var j=0;j<lead[1].length;j++){ out+='<i>'+esc(lead[1].charAt(j))+'</i>'; n++; } out+='</mark>'; m++; pz={}; pz[n-1]=.4; src=src.slice(lead[0].length); }
 var parts=src.split(/(\[[^\]]+\])/);
 parts.forEach(function(seg){ if(!seg) return; var hl=seg.charAt(0)==='['; if(hl){seg=seg.slice(1,-1); out+='<mark>'; m++;}
  for(var i=0;i<seg.length;i++){out+='<i'+(pm94&&!hl&&i===0&&seg.charAt(0)!==' '?' class="pn"':'')+'>'+esc(seg.charAt(i))+'</i>'; n++;}   /* 7.00: pn = straight after a highlight */
  if(hl) out+='</mark>'; pm94=hl; });
 var rest=src.replace(/[\[\]]/g,''); if(lead) say=lead[1]+(/[.?!:]$/.test(lead[1])?' ':'. ')+rest;
 return {html:out,len:n,marks:m,plain:(lead?lead[1]:'')+rest,say:say,pz:pz,ld:!!lead};
}
function typedList(o){
 /* 7.02: a short list in a box of its own: its heading (the fact), then each row with a tick. kf = the letter each row starts at */
 var out='<i class="k0"></i><mark class="ld">', n=0, m=1, pz={}, plain=o.h, kf=[], say=o.h+': ';
 for(var j=0;j<o.h.length;j++){ out+='<i>'+esc(o.h.charAt(j))+'</i>'; n++; }
 out+='</mark>'; pz[n-1]=.45;
 o.rows.forEach(function(r,k){ var T=typed(r); kf.push(n);
  out+='<span class="kr"><span class="kt" aria-hidden="true">'+svg('<path d="M5.5 12.6l4.2 4.2 8.8-9.6"/>')+'</span><span class="kx">'+T.html.replace('<i class="k0"></i>','')+'</span></span>';
  n+=T.len; m+=T.marks; plain+=T.plain; say+=T.plain+(k<o.rows.length-1?', ':'.'); if(k<o.rows.length-1) pz[n-1]=.45; });
 return {html:out,len:n,marks:m,plain:plain,say:say,pz:pz,list:1,kf:kf};
}
""" + h[b:]
h = rep(h, "PRE.T=PRE.L.map(function(x){ return typed(x[1]); });", "PRE.T=PRE.L.map(function(x){ return typeof x[1]==='string'?typed(x[1]):typedList(x[1]); });   /* 7.02 */")
h = rep(h, "(PRE.T[i].m===0?' m0':PRE.T[i].m===1?' m1':'')+'\"><span class=\"pr-i\"", "(PRE.T[i].m===0?' m0':PRE.T[i].m===1?' m1':'')+(PRE.T[i].ld?' ld7':'')+(PRE.T[i].list?' kp7':'')+'\"><span class=\"pr-i\"")
h = rep(h, "<span class=\"vh\">'+esc(PRE.T[i].plain)+'</span>", "<span class=\"vh\">'+esc(PRE.T[i].say||PRE.T[i].plain)+'</span>")
# its timing: a short rest after the fact, and after each row but the last
a = h.index('PRE.T.forEach(function(X){'); b = h.index('X.tm={t0:T,times:times,te:tt,h0:tt+.2};', a); assert b - a < 420 and h[a:b].count('tt+=1/CPS;') == 1
h = h[:a] + h[a:b].replace('tt+=1/CPS;', 'tt+=1/CPS; if(X.pz&&X.pz[c]) tt+=X.pz[c];') + h[b:]
# its elements, and the ticks: each comes with its own row
h = rep(h, "marks:$$('.ty mark',li),n:-1,cur:null,cb:-1,X:PRE.T[i]}", "marks:$$('.ty mark',li),n:-1,cur:null,cb:-1,X:PRE.T[i],kr:$$('.kr',li)}")
a = h.index('function drawPre'); b = h.index('function drawAgenda', a)
h = h[:a] + rep(h[a:b], "r.ch[c].classList.toggle('on',c<n); r.n=n; }",
                "r.ch[c].classList.toggle('on',c<n); r.n=n;\n   if(r.X.kf) r.kr.forEach(function(el,j){ var k7=n>r.X.kf[j]; if(el._k7!==k7){ el._k7=k7; el.classList.toggle('on',k7); } }); }   /* 7.02 */") + h[b:]
# fitting: the fact's line takes --pf (20 to 17 px); then tight; then tight2 (the two boxes closer, with less room inside)
h = rep(h, "PRE_E.el.classList.remove('tight'); var pf=20;", "PRE_E.el.classList.remove('tight'); PRE_E.el.classList.remove('tight2'); var pf=20;")
h = rep(h, "function preFits(){ return PRE_E.l.getBoundingClientRect().height+(PRE_E.c?PRE_E.c.offsetHeight+26:0)<=H-rt0-12; }",
        "function preFits(){ return PRE_E.l.getBoundingClientRect().height+(PRE_E.c?PRE_E.c.offsetHeight+(parseFloat(getComputedStyle(PRE_E.c).marginTop)||26):0)<=H-rt0-12; }")
h = rep(h, "if(!preFits()) PRE_E.el.classList.add('tight');", "if(!preFits()) PRE_E.el.classList.add('tight'); if(!preFits()) PRE_E.el.classList.add('tight2');   /* 7.02 */")
LEAD_HSI = """<style>/* ===== 7.02: the fact first. A point that starts with its fact shows it as a bold line of its own, the rest under it, quieter; and a short list to have ready, in a box of its own ===== */
.pr-p.ld7 .pr-x,.pr-p.kp7 .pr-x{font-size:17px;line-height:1.36;font-weight:400;color:var(--mute);padding-top:calc((var(--pi,44px) - var(--pf,20px)*1.25)/2)}
.pr-p.ld7 .ty,.pr-p.kp7 .ty{display:block}
html .ty mark.ld,html .ty mark.ld.dk{display:block;font-size:var(--pf,20px);line-height:1.25;font-weight:700;color:var(--ink);background:none;box-shadow:none;padding:0;margin:0 0 3px;border-radius:0}
html .ty mark.ld i{font-size:1em}
.pr-p.kp7{display:block;border-radius:18px;padding:14px 16px 15px;background:rgba(255,255,255,.07);box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.16)}
.pr-p.kp7 .pr-i{display:none}
.pr-p.kp7 .pr-x{padding-top:0;color:var(--ink)}
html .pr-p.kp7 .ty mark.ld{margin:0 0 9px}
.kr{display:flex;gap:11px;align-items:flex-start;margin:0 0 8px}
.kr:last-child{margin-bottom:0}
.kx{flex:1;min-width:0}
.kt{flex:none;width:22px;height:22px;margin-top:.5px;border-radius:50%;background:rgb(var(--a-rgb));display:grid;place-items:center;opacity:0;transform:scale(.5);transition:opacity .22s ease,transform .32s cubic-bezier(.3,1.5,.5,1)}
.kr.on .kt{opacity:1;transform:none}
.kt svg{width:13px;height:13px;fill:none;stroke:#fff;stroke-width:3.2;stroke-linecap:round;stroke-linejoin:round}
#pre.tight2 .pr-l{gap:11px}
#pre.tight2 .pr-p.kp7{padding:10px 14px 11px}
html #pre.tight2 .pr-p.kp7 .ty mark.ld{margin-bottom:6px}
#pre.tight2 .kr{margin-bottom:5px}
#pre.tight2 .o7-card.up{margin-top:14px;padding:11px 14px}
@media (prefers-reduced-motion:reduce){.kt{transition:none}}
html[data-skin="pro"] .pr-p.ld7 .pr-x{color:#44545F}
html[data-skin="pro"] .pr-p.kp7{background:#fff;box-shadow:0 1px 2px rgba(15,42,61,.06),0 8px 22px rgba(15,42,61,.09)}
html[data-skin="pro"] .pr-p.kp7 .pr-x{color:#22323F}
</style>"""
h = rep(h, '</head>', LEAD_HSI + '</head>')
D['hsi-doc'] = h

# ====================================================================== 2. the Welcome and A handy tip (the Professional look only)
w = D['wel-doc']
m = re.search(r'var W_\s*=\s*(\{.*?\});\s*\n', w, re.S); W = json.loads(m.group(1)); assert 'lead' not in W and W['calm']['line'][0] == 'screens'
W['lead'] = {
    'pts': [["guide", "[[Help to sign in]] This guide helps you sign in to the GM Early Years App on your iPhone."],
            ["steps", "[[One step at a time]] We\u2019ll guide you, with help whenever you need it."]],
    'line': ["screens", "[[Use another screen if you can]] Read this guide there, and sign in on your iPhone."],
    'tip': [["screens", "[[Use another screen]] If you can, read this guide there."],
            ["family", "[[Any screen will do]] A family member\u2019s phone, a computer or a printed copy."],
            ["login", "[[Sign in on your own iPhone]] Follow one step at a time."],
            ["book", "[[Only have your iPhone?]] That\u2019s fine. Read each step, then do it."]],
    'keep': ["GM Early Years App"]}
assert [x[0] for x in W['lead']['tip']] == [x[0] for x in W['parts'][2]['pts']] and W['parts'][2]['title'] == 'A handy tip'
w = w[:m.start(1)] + json.dumps(W, ensure_ascii=False) + w[m.end(1):]
w = rep(w, "var SAME=!!W_.calm&&document.documentElement.getAttribute('data-skin')==='pro';",
        "var SAME=!!W_.calm&&document.documentElement.getAttribute('data-skin')==='pro', LEAD7=false;")
w = rep(w, "if(SAME){ (function(){ var C=W_.calm, a=W_.parts, w=a[0], use=a[1], tip=a[2], ask=a[3];\n",
        "if(SAME){ (function(){ var C=W_.calm, a=W_.parts, w=a[0], use=a[1], tip=a[2], ask=a[3];\n"
        " /* 7.02: in the Professional look each point starts with its fact (W_.lead); Calm keeps its own words */\n"
        " if(!CALM&&W_.lead){ var L7=W_.lead; LEAD7=true; w.pts=L7.pts.slice(); tip.pts=L7.tip.slice(); C={line:L7.line,ex:C.ex,skip:C.skip,ri:C.ri,keep:L7.keep}; }\n")
w = rep(w, "function plain(s){return s.replace(/[\\[\\]]/g,'').replace(",
        "function plain(s){return s.replace(/\\[\\[([^\\]]+)\\]\\]\\s*/g,function(x,f){ return f+(/[.?!:]$/.test(f)?' ':'. '); }).replace(/[\\[\\]]/g,'').replace(")
w = rep(w, "src.split(/(\\[[^\\]]+\\])/).forEach(function(seg){ if(!seg) return; var hl=seg.charAt(0)==='['; if(hl){ seg=seg.slice(1,-1); out+='<mark>'; }",
        "src.split(/(\\[\\[[^\\]]+\\]\\]|\\[[^\\]]+\\])/).forEach(function(seg){ if(!seg) return; var hl=seg.charAt(0)==='[', ld=hl&&seg.charAt(1)==='['; if(hl){ seg=ld?seg.slice(2,-2):seg.slice(1,-1); out+=ld?'<mark class=\"ld\">':'<mark>'; }   /* 7.02: [[the fact]] */")
w = rep(w, "return '<li class=\"pt'+(x[0]==='tip'?' tip':'')+'\">'+icHTML(x[0])+tx+'</li>';",
        "return '<li class=\"pt'+(x[0]==='tip'?' tip':'')+(/^\\[\\[/.test(x[1])?' ld7':'')+'\">'+icHTML(x[0])+tx+'</li>';")
w = rep(w, "PRES.same=function(){ return SAME; };", "PRES.same=function(){ return SAME; }; PRES.lead=function(){ return LEAD7; };")
# fitting: a screen whose points start with their facts hardly changes with the size of the words, so it tightens (k1 to k3) at each size,
# and the size of the words is then decided by the other screens (on the smallest iPhones Using this guide keeps larger words)
w = rep(w, " [[21,46],[20,44],[19,42],[18,40],[17,38],[17,36]].some(function(v){ Z.hvp.style.setProperty('--fs',v[0]+'px'); Z.hvp.style.setProperty('--ic',v[1]+'px');\n"
        "  return Z.scr.every(function(s,i){ return W_.parts[i].ask||W_.parts[i].ans||W_.parts[i].shot||$('.in',s).getBoundingClientRect().height<=avail-1; }); });",
        " function fitK7(s){ s.classList.remove('k1','k2','k3'); if($('.in',s).getBoundingClientRect().height<=avail-1) return true;   /* 7.02 */\n"
        "  return ['k1','k2','k3'].some(function(c){ s.classList.add(c); return $('.in',s).getBoundingClientRect().height<=avail-1; }); }\n"
        " [[21,46],[20,44],[19,42],[18,40],[17,38],[17,36]].some(function(v){ Z.hvp.style.setProperty('--fs',v[0]+'px'); Z.hvp.style.setProperty('--ic',v[1]+'px');\n"
        "  return Z.scr.every(function(s,i){ return W_.parts[i].ask||W_.parts[i].ans||W_.parts[i].shot||(LEAD7&&$('.pt.ld7',s)?fitK7(s):$('.in',s).getBoundingClientRect().height<=avail-1); }); });")
LEAD_WEL = """<style>/* ===== 7.02: the fact first. A point that starts with its fact shows it as a bold line of its own, the rest under it, quieter ===== */
.pt.ld7{--ld:max(17px,calc(var(--fs,21px) - 1px))}
.pt.ld7 .tx{font-size:17px;line-height:1.36;font-weight:400;color:var(--mute);padding-top:calc((var(--ic,44px) - var(--ld,20px)*1.25)/2)}
.pt.ld7 .ty{display:block}
html .ty mark.ld,html .ty mark.ld.dk{display:block;font-size:var(--ld,20px);line-height:1.25;font-weight:700;color:var(--ink);background:none;box-shadow:none;padding:0;margin:0 0 3px;border-radius:0}
html .ty mark.ld i,html .ty mark.ld .tw{font-size:1em}
html[data-skin="pro"] .pt.ld7 .tx{color:#44545F}
</style>"""
w = rep(w, '</head>', LEAD_WEL + '</head>')
D['wel-doc'] = w

for i, d in D.items(): out = put(out, i, d)

# ====================================================================== Search reads the Welcome's new words too
PRESW = entries(out)
a = out.index('  var PRESW=['); b = out.index(';\n', a)
old = json.loads(out[a + len('  var PRESW='):b].replace('<\\/', '</'))
assert [e['id'] for e in old] == [e['id'] for e in PRESW]
ch = [e['id'] for e, f in zip(old, PRESW) if e != f]; assert ch == ['intro'], ch
assert 'One step at a time.' in PRESW[[e['id'] for e in PRESW].index('intro')]['text']
out = out[:a] + '  var PRESW=' + json.dumps(PRESW, ensure_ascii=False).replace('</', '<\\/') + out[b:]

# ====================================================================== the version, and its row in the revision history
rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[0] == OLD, rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">%s</span>' % OLD.replace('.', '·'))
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">29 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from %s): in the Professional look nothing is highlighted with a box. On How to sign in’s first '
       'screen and on the Welcome each point starts with the thing to know, in bold, with the detail under it. What to have ready is a '
       'short list. The names of things to tap are in bold.</span></span></div></li>' % OLD.replace('.', '·'))
out = out[:a] + ROW + out[a:]
n = len(re.findall(r'(?<![\d.])7\.00(?!\d)', out)); assert n == out.count(OLD), (n, out.count(OLD))
out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace(OLD.replace('.', '·'), OLD)
got = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out)[:3]; assert got == [V, OLD, '6.99'], got
o = 'preview/mockup-%s.html' % V
open(o, 'w', encoding='utf-8').write(out)
print('written', o, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
