"""Mock-up 5.78: from mock-up 5.77. Before you sign in and How to sign in on the one bar, with Next and Back as in 5.77.

David, 13 Dec 2026 (with 5.77's request): Next should go to the important bits, not skip them; a section starts from its
beginning; "If you miss something out ... you should still be able to go to the next section." The navigation review (13 Dec)
recommended one bar everywhere, and David agreed ("Yes, please"); these two were the last with the five media controls.

 - Back · Pause (or Contents) · Next, as in the other seven presentations. The five media controls have gone. The middle button is
   Pause (then Play) while something plays, and Contents on the opening, the quick checks and the results.
 - Next goes to the next important moment of the part: Before you sign in: each point fully typed with its key words highlighted,
   then all the points highlighted together, then the example in its finished state, then each quick check. How to sign in: each
   task of the step's video fully typed and highlighted (the video moves to that moment too), the end of the video, then each
   quick check. After the part's last one, Next goes to the start of the next part (its title card).
 - Next during a title card goes straight to the part's first important moment. Next on the opening starts part 1 (How to sign
   in: Carry on when you are coming back).
 - A quick check left unanswered never stops Next: it goes on to the next one (as it always could, but now on the one bar).
 - Back goes to the previous important moment; before the part's first one, to the start of the part before; before part 1, the
   opening; on the opening, the page you came from.
 - Next fills from the left while it counts down to moving on by itself (the "part done" screen, all points highlighted, a
   quick check answered), as in the other seven.
 - Next on the results goes forward (Before you sign in: on to How to sign in; How to sign in: its Finish), even when a quick
   check was skipped.
Both are changed in place (they have no templates).
Writes preview/mockup-5.78.html and releases/GM_Early_Years_App_iPhone_v5.78.html.
usage: python3 scripts/make578.py releases/GM_Early_Years_App_iPhone_v5.77.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.78', '5.77'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.77</span>.*?</li>', s).group(0)
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: Before you sign in and How to sign in on the one bar, Next going from one important point to the next') + old_row)


def get(doc_id):
    tag = f'<script type="application/json" id="{doc_id}">'
    a = s.index(tag) + len(tag); b = s.index('</script>', a)
    return json.loads(s[a:b])


def put(doc_id, html):
    global s
    tag = f'<script type="application/json" id="{doc_id}">'
    a = s.index(tag) + len(tag); b = s.index('</script>', a)
    s = s[:a] + json.dumps(html, ensure_ascii=False).replace('</', '<\\/') + s[b:]


def change(doc_id, reps):
    d = get(doc_id)
    for a, b in reps:
        assert d.count(a) == 1, (doc_id, a[:90], d.count(a)); d = d.replace(a, b)
    put(doc_id, d)


# the bar's look: the same rules as the shared design (present577/choose.html), and its Professional colours
CSS = """<style>/* from 5.78: one bar, as in every presentation (the same rules as the shared design) */
#nv{display:none;justify-content:space-between;align-items:center;gap:10px;max-width:380px;height:62px;margin:0 auto}
#tp.nav #ctl{display:none}#tp.nav #nv{display:flex}
#tp.watch #nc{display:none}#tp:not(.watch) #np{display:none}
#nv .np .f{fill:currentColor}#nv .np .i-pl{display:none}#nv .np.pl .i-pa{display:none}#nv .np.pl .i-pl{display:block}
#nv .nx{position:relative;overflow:hidden;isolation:isolate}
#nv .nx .nf{position:absolute;left:0;top:0;bottom:0;width:100%;z-index:-1;transform-origin:0 50%;transform:scaleX(0);background:rgba(54,200,145,.5);pointer-events:none}
#nv button{appearance:none;-webkit-appearance:none;border:0;margin:0;cursor:pointer;-webkit-tap-highlight-color:transparent}
#nv .nvb{flex:0 0 auto;min-width:112px;height:50px;padding:0 18px;border-radius:25px;display:flex;align-items:center;justify-content:center;gap:8px;font:800 17px/1 Montserrat,sans-serif}
#nv .nvb svg{width:20px;height:20px;flex:none}
#nv .s{fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
#nv .bk{background:rgba(255,255,255,.08);box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.32);color:#fff}
#nv .nx{background:#fff;color:#0B1824;box-shadow:0 6px 20px rgba(0,0,0,.35)}
#nv .nx.dn{background:#36C891;color:#04231A}
#nv .nvc{width:76px;height:50px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;border-radius:14px;background:none;color:#DCE6EE;font:700 12px/1 Montserrat,sans-serif}
#nv .nvc svg{width:22px;height:22px}
#nv button:active{opacity:.75}
@media (max-height:600px){#nv{height:52px}#nv .nvb,#nv .nvc{height:46px}}
html[data-skin="pro"] #nv .nx{background:linear-gradient(180deg,#1A86AB,#0E6185);color:#fff;box-shadow:0 4px 14px rgba(14,97,133,.32)}
html[data-skin="pro"] #nv .nx.dn{background:#36C891;color:#04231A;box-shadow:0 4px 14px rgba(30,122,70,.28)}
html[data-skin="pro"] #nv .bk{background:#fff;color:#0E6185;box-shadow:0 2px 8px rgba(15,42,61,.10),inset 0 0 0 1.5px rgba(14,97,133,.32)}
html[data-skin="pro"] #nv .nvc{color:#0E6185}
html[data-skin="pro"] #nv .nx .nf{background:rgba(255,255,255,.32)}
</style>
"""
NV = ('<div id="nv" role="group" aria-label="Page navigation">'
      '<button id="nb" type="button" class="nvb bk"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="s" d="M19 12H6M11 6.5 5.5 12l5.5 5.5"/></svg><span>Back</span></button>'
      '<button id="np" type="button" class="nvc np" aria-label="Pause"><svg class="i-pa" viewBox="0 0 24 24" aria-hidden="true"><path class="f" d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/></svg><svg class="i-pl" viewBox="0 0 24 24" aria-hidden="true"><path class="f" d="M8 5.2v13.6L19 12z"/></svg><span>Pause</span></button>'
      '<button id="nc" type="button" class="nvc"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="s" d="M4 6.5h16M4 12h16M4 17.5h16"/></svg><span>Contents</span></button>'
      '<button id="nn" type="button" class="nvb nx"><i class="nf" aria-hidden="true"></i><span>Next</span><svg viewBox="0 0 24 24" aria-hidden="true"><path class="s" d="M5 12h13M13 6.5l5.5 5.5-5.5 5.5"/></svg></button></div>')

# the moments Next and Back stop at, per kind of screen
STOPS_BYS = """function stopsOf(b){ var x=B[b], P=PARTS[x.p];
  if(x.k==='pt'){ var tm=P.pts[x.i].tm, a=[tm.he]; if(tm.sum!=null) a.push(tm.sum+.55); return a; }     // typed and highlighted; then all of them
  if(x.k==='gx'){ var G=P.gx; return [G.lead+(G.kind==='compare'?6.95:3.85+(G.notes.length-1)*1.4)]; }  // the example, finished
  if(x.k==='q') return [x.w];                                                                      // the quick check, ready to answer
  return []; }
 function untilOf(b,j){ var x=B[b]; return x.k==='pt'?PARTS[x.p].pts[x.i].tm.sum:9e9; }   // when the next thing starts to appear
 function cdown(x){ if(x.k==='out') return pr(S.t,0,x.d); if(x.k==='q') return S.ans&&respOK()&&S.play?Math.min(1,S.ans.at/AUTO):0;
  if(x.k==='pt'){ var tm=PARTS[x.p].pts[x.i].tm; return tm.sum!=null?pr(S.t,tm.sum+.55,x.d):0; } return 0; }
 function opening(){ go(bi('ti',0),.25,true); }
"""
STOPS_HSI = """function stopsOf(b){ var x=B[b], P=PARTS[x.p];
  if(x.k==='vd') return P.tasks.map(function(X){ return X.tm.n0+.3; }).concat([VL+P.total]);   // each task typed and highlighted; the video's end
  if(x.k==='q') return [x.w];
  return []; }
 function untilOf(b,j){ var x=B[b], P=PARTS[x.p]; if(x.k!=='vd') return 9e9; return j<P.tasks.length-1?VL+P.tasks[j+1].s:VL+P.total; }
 function cdown(x){ if(x.k==='out') return pr(S.t,0,x.d); if(x.k==='q') return S.ans&&respOK()&&S.play?Math.min(1,S.ans.at/AUTO):0;
  if(x.k==='vd'){ var P=PARTS[x.p]; return pr(S.t,VL+P.total,x.d); } return 0; }
 function opening(){ if(S.resume>0){ cont(); return; } unlock(0); go(bi('ti',0),.25,true); kick(); }
"""
ENGINE = """/* ===================== from 5.78: the one bar ===================== */
(function(){
 var tp=$('#tp'); if(!tp) return; tp.classList.add('nav'); tp.insertAdjacentHTML('beforeend',NVHTML);
 var nb=$('#nb'), nn=$('#nn'), np=$('#np'), nc=$('#nc'), NF=$('#nn .nf'), kk=typeof kick==='function'?kick:function(){};
 __STOPS__
 function partStops(p){ var o=[]; B.forEach(function(x,b){ if(x.k!=='ag'&&x.k!=='end'&&x.p===p){ var a=stopsOf(b); a.forEach(function(t,j){ o.push([b,t,j<a.length-1?untilOf(b,j):9e9]); }); } }); return o; }
 function after(a,b,t){ return a[0]>b||(a[0]===b&&a[1]>t); }
 function fwd(){ var a=$('.ag-e.e1 .go.sign'); if(a) a.click(); }
 function NEXT(){ var x=cur(); setPlay(true);
  if(x.k==='ag'){ opening(); return; }
  if(x.k==='end'){ fwd(); return; }
  var nx=null; if(x.k!=='out') partStops(x.p).some(function(s){ if(after(s,S.b,S.t+.05)){ nx=s; return true; } return false; });
  if(nx){ go(nx[0],nx[1],true); kk(); return; }
  if(x.p<NP-1) go(bi('ti',x.p+1),.25,true); else go(B.length-1,0,true); kk(); }
 function BACK(){ var x=cur();
  if(x.k==='ag'){ setPlay(false); tell({act:'close'}); return; }
  // the moment before the one being read (while the next thing is appearing, the one just finished)
  var st=partStops(x.p), k=-1; st.forEach(function(s,i){ if(!after(s,S.b,S.t+.05)) k=i; });
  var tg=k<0?-1:((S.b===st[k][0]&&S.t<st[k][2])?k-1:k);
  setPlay(true);
  if(tg>=0){ go(st[tg][0],st[tg][1],true); kk(); return; }
  if(x.p>0){ go(bi('ti',x.p-1),.25,true); kk(); } else go(0,B[0].w,false); }
 nb.addEventListener('click',BACK); nn.addEventListener('click',NEXT);
 np.addEventListener('click',function(){ var x=cur(); if(x.k==='ag'&&!S.rel){ opening(); return; } setPlay(!S.play); if(S.play) kk(); });
 nc.addEventListener('click',function(){ setPlay(false); tell({act:'contents'}); });
 var last='';
 (function upd(){ var x=cur(), w=x.k==='ti'||x.k==='pt'||x.k==='gx'||x.k==='vd'||x.k==='out';
  if(tp.classList.contains('watch')!==w) tp.classList.toggle('watch',w);
  var sig=S.play?'pa':'pl'; if(sig!==last){ last=sig; np.classList.toggle('pl',!S.play); np.setAttribute('aria-label',S.play?'Pause':'Play'); np.querySelector('span').textContent=S.play?'Pause':'Play'; }
  var f=w||x.k==='q'?cdown(x):0, v='scaleX('+f.toFixed(4)+')'; if(NF._t!==v){ NF._t=v; NF.style.transform=v; }
  requestAnimationFrame(upd); })();
 window.PRES&&(PRES.next=NEXT,PRES.back=BACK);
})();

"""
for doc_id, stops in (('bys-doc', STOPS_BYS), ('hsi-doc', STOPS_HSI)):
    eng = ENGINE.replace('__STOPS__', stops).replace('NVHTML', json.dumps(NV))
    change(doc_id, [('</head>', CSS + '</head>'),
                    ('/* ===================== start ===================== */', eng + '/* ===================== start ===================== */')])

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
