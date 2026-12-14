"""5.93 (mock-up, from 5.92): Before you sign in, Part 4 Activation Link. David, 14 Dec 2026: "The Activation link page shows an
example, before explaining what was being shown. Do you think that looks professional? If not, could you review and implement
a professional design?"
Review: after the two points the text message appeared on its own (under two small icons), with typing dots, and only then did
two labels below it say what it was ("This is your Activation Link", "Look for this text in Messages"), both with arrows
pointing at the whole card rather than at the link. Show first, explain after.
Now (tell, show, point): a line is typed first, as the points are: "Look in Messages for a text from GMCA. It looks like this:";
then the message, laid out as the iPhone's Messages app shows it (the sender in the middle, "Text Message · Today 09:41", the
grey bubble; no typing dots, which a text message never shows); then the link is highlighted and a yellow label pointing up at
it says "This is your Activation Link". Same place on screen, same quick check after it. The line keeps its full size (it is
outside the part that shrinks to fit on small iPhones).
Writes preview/mockup-5.93.html and releases/GM_Early_Years_App_iPhone_v5.93.html. Trial (5.89) and live (5.63) stay.
usage: python3 scripts/make593.py releases/GM_Early_Years_App_iPhone_v5.92.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
HERE = ROOT / 'scripts' / 'present593'
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.93', '5.92'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


def get(i):
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); return json.loads(s[a:s.index('</script>', a)])


def put(i, h):
    global s
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); b = s.index('</script>', a)
    s = s[:a] + json.dumps(h, ensure_ascii=False).replace('</', '<\\/') + s[b:]


rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k; s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
for d_id in ('wel-doc', 'tsh-doc', 'sup-doc', 'nhs-doc', 'chk-doc', 'gmd-doc', 'hvt-doc', 'sig-doc'):
    d = get(d_id); assert d.count(f' · {OLD} · ') == 1, d_id
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d); put(d_id, d)

d = get('bys-doc')


def drep(a, b, n=1):
    global d
    assert d.count(a) == n, ('bys', a[:90], d.count(a)); d = d.replace(a, b)


# the words: say what it is first; one label on the link
drep("notes:['This is your Activation Link','Look for this text in Messages'], alt:'A text message saying your GM Early Years App account has been activated, with the Activation Link.'",
     "intro:'Look in [Messages] for a text from [GMCA]. It looks like this:', pin:'This is your Activation Link', notes:[],\n"
     "      alt:'A text message from GMCA saying your GM Early Years App account has been activated. The link at the end of it is your Activation Link.'")
# the line goes above the example, outside the part that shrinks to fit
drep("if(P.gx) h+='<div class=\"gxr\"><div class=\"gxs\">'+gxHTML(P.gx)+'</div></div>';",
     "if(P.gx){ var GI=P.gx.intro?typed(P.gx.intro):null; P.gx.T=GI;   // 5.93: the line that says what the example is, typed first\n"
     "  h+='<div class=\"gxr k-'+P.gx.kind+'\">'+(GI?'<p class=\"gxi\"><span class=\"vh\">'+esc(GI.plain)+'</span><span class=\"ty\" aria-hidden=\"true\">'+GI.html+'</span></p>':'')+'<div class=\"gxs\">'+gxHTML(P.gx)+'</div></div>'; }")
# the message, as the Messages app shows it, with the label on the link
a = d.index("if(G.kind==='message'){"); b = d.index("\n }", a) + 3
d = d[:a] + ("if(G.kind==='message'){   // 5.93: as the Messages app shows it; the label points at the link\n"
             "  return '<div class=\"gx msg\" role=\"img\" aria-label=\"'+esc(G.alt)+'\"><div class=\"ph\"><div class=\"ph-h\"><span class=\"av\">'+esc(G.from.charAt(0))+'</span><span class=\"ph-n\">'+esc(G.from)+svg('<path d=\"M9.5 6l6 6-6 6\"/>')+'</span></div>'+\n"
             "   '<div class=\"ph-t\">'+esc(G.when)+'</div><div class=\"bb\">'+esc(G.text)+' <span class=\"lk\">'+esc(G.link)+'</span></div>'+\n"
             "   '<div class=\"pin\"><span class=\"pin-i\">'+svg('<path d=\"M10.5 13.5a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1.1 1.1\"/><path d=\"M13.5 10.5a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1.1-1.1\"/>')+'</span><span>'+esc(G.pin)+'</span></div></div></div>';\n }") + d[b:]
# its timings: the line is typed (as the points are), its words highlighted, then the message, the link, the label
drep("var GXD={compare:10.2,message:function(G){return 4.6+G.notes.length*1.4+1.6}};",
     "function msgTimes(G){ var T=G.T, s=T?T.plain:'', times=[], tt=.15;   // 5.93\n"
     " for(var c=0;c<s.length;c++){ times.push(tt); tt+=1/CPS; var ch=s.charAt(c); if(ch===','||ch==='…'||ch===':') tt+=.22; else if(ch==='.'&&c<s.length-1) tt+=.38; }\n"
     " var te=tt, h0=te+.3, he=h0+(Math.max(1,T?T.marks:1)-1)*.32+.45, p0=T?he+.25:0;\n"
     " G.tm={t0:.15,times:times,te:te,h0:h0,he:he,p0:p0,end:p0+2.25+2.6}; }\n"
     "var GXD={compare:10.2,message:function(G){ msgTimes(G); return G.tm.end; }};")
drep(" if(G&&G.kind==='message') P.G={ph:$('.msg .ph',el),hd:$('.msg .ph-h',el),dots:$('.msg .dots',el),dd:$$('.msg .dots i',el),bb:$('.msg .bb',el),lk:$('.msg .lk',el),co:$$('.msg .co',el)};",
     " if(G&&G.kind==='message') P.G={ph:$('.msg .ph',el),bb:$('.msg .bb',el),lk:$('.msg .lk',el),pin:$('.msg .pin',el),\n"
     "  ity:$('.gxi .ty',el),ich:$$('.gxi .ty i:not(.k0)',el),ik0:$('.gxi .ty i.k0',el),imk:$$('.gxi .ty mark',el),n:-1,cur:null,cb:1};")
drep("gxr:$('.gxr',el),gxs:$('.gxs',el),G:null", "gxr:$('.gxr',el),gxs:$('.gxs',el),gxi:$('.gxi',el),G:null")
drep("var gh=Z.gxs.offsetHeight, ga=H-below-12,", "var gi=Z.gxi?Z.gxi.offsetHeight+14:0, gh=Z.gxs.offsetHeight, ga=H-below-12-gi,")
# the example's size, again when it starts: the line above it keeps its full size, the example shrinks to fit below it
drep("function msgTimes(G){", "function gxFit(Z){ if(!Z.gxr) return; var below=parseFloat(Z.gxr.style.top)||0; Z.gxs.style.transform='';\n"
     " var gi=Z.gxi?Z.gxi.offsetHeight+14:0, gh=Z.gxs.offsetHeight, ga=st.clientHeight-below-12-gi, sc=Math.min(1,ga/gh); Z.gsc=sc; Z.gxs.style.transform=sc<1?'scale('+sc.toFixed(4)+')':''; }\n"
     "function msgTimes(G){")
a = d.index(" message:function(P,G,a,D2){"); b = d.index("\n }", a) + 3
d = d[:a] + r""" message:function(P,G,a,D2){   // 5.93: the line typed and highlighted, then the message, then the link and its label
  var hh=st.clientWidth+'x'+st.clientHeight; if(G._fh!==hh){ G._fh=hh; gxFit(P); }   // sized again as it starts, to the stage as it is now (the page was first fitted on the opening screen, whose bar is shorter)
  var T=D2.tm, n=count(T.times,a);
  if(n!==G.n){ for(var c=0;c<G.ich.length;c++) G.ich[c].classList.toggle('on',c<n); G.n=n; }
  var cu=null, cb=1; if(a>=T.t0-.25&&a<T.p0+.5){ cu=n>0?G.ich[n-1]:G.ik0; if(a>T.te) cb=Math.floor((a-T.te)/.5)%2===0?1:0; }
  if(cu!==G.cur){ if(G.cur) G.cur.classList.remove('cur'); if(cu) cu.classList.add('cur'); G.cur=cu; }
  if(G.cb!==cb){ G.cb=cb; G.ity.style.setProperty('--cb',cb); }
  G.imk.forEach(function(m,k){ var e=ez(pr(a,T.h0+k*.32,T.h0+k*.32+.45)); sty(m,'backgroundSize',(e*100).toFixed(1)+'% 100%'); var dk=e>.97; if(m._dk!==dk){ m._dk=dk; m.classList.toggle('dk',dk); } });
  var p0=T.p0, e1=ez(pr(a,p0,p0+.5)); fx(G.ph,e1,0,18*(1-e1),1,0);
  var b=pr(a,p0+.5,p0+.95); fx(G.bb,ez(b),0,0,lerp(.9,1,bk(b)),0);
  var lk=ez(pr(a,p0+1.25,p0+1.65)); sty(G.lk,'backgroundColor','rgba(255,216,77,'+(lk*.9).toFixed(3)+')');
  var pe=pr(a,p0+1.8,p0+2.25); fx(G.pin,ez(pe),0,8*(1-ez(pe)),lerp(.85,1,bk(pe)),0);
 }""" + d[b:]
drep('</head>', '<style>\n' + (HERE / 'example.css').read_text(encoding='utf-8') + '</style>\n</head>')
put('bys-doc', d)

m = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.92</span>', s); assert m
s = s[:m.start()] + (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">14 Dec 2026</span>'
    '<span class="rv5-p">Mock-up: Before you sign in, Activation Link. The example now says what it is first (“Look in Messages for '
    'a text from GMCA. It looks like this:”), then shows the text as the Messages app does, then points a label at the link</span></span></div></li>') + s[m.start():]
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
