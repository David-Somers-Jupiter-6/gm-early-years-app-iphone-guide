"""5.92 (mock-up, from 5.91): the Done tick on Help me sign in. David, 14 Dec 2026: "Show me a mock-up of the done tick."
(From the 5.91 review: GOV.UK services show a list of tasks, each marked Done once finished.)
 - When Before you sign in reaches its end, Help me sign in shows Stage 1 as Done: a green tick in place of the 1, a green
   Done label, "All 5 checks done. Tap to go through them again." Stage 2 becomes "Up next", the small line under the heading
   says "Next: how to sign in", the words above say "The checks are done. Now sign in, one step at a time." and the line at
   the bottom fills half way. Next then opens How to sign in.
 - If the checks ended with things to sort out (or skipped), Stage 1 shows an amber ! and "To sort out" (or "Not finished"),
   and Stage 2 is still up next, since the carer chose to carry on.
 - When How to sign in ends with all six steps working, Stage 2 shows Done too: "You're signed in. Well done."
 - The first time a stage is shown as finished, the circle fills, the tick draws itself and the label appears.
 - So that the tick is seen, Before you sign in's last button (Carry on) now comes back to Help me sign in (it went straight
   to How to sign in), and Back from How to sign in's first screen comes back here too (it went to Before you sign in).
 - Kept on this iPhone in localStorage 'gmey-stages' ({v:1, bys:'done'|'issue'|'todo', hsi:'done', new:'bys'|'hsi'}),
   written by the guide when either presentation sends its end state.
Writes preview/mockup-5.92.html and releases/GM_Early_Years_App_iPhone_v5.92.html. The trial (5.89) and live (5.63) stay.
usage: python3 scripts/make592.py releases/GM_Early_Years_App_iPhone_v5.91.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
HERE = ROOT / 'scripts' / 'present592'
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.92', '5.91'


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

# ---------- Help me sign in (#sig-doc) ----------
d = get('sig-doc')


def drep(a, b, n=1):
    global d
    assert d.count(a) == n, ('sig', a[:90], d.count(a)); d = d.replace(a, b)


a = d.index('var W_='); b = d.index('\n', a); assert d[b - 1] == ';'
d = d[:a] + 'var W_=' + json.dumps(json.loads((HERE / 'words-signin.json').read_text(encoding='utf-8')), ensure_ascii=False) + ';' + d[b:]
a = d.index('<style>\n/* ===== 5.90/5.91: Help me sign in is a presentation screen'); b = d.index('</style>', a)
d = d[:a] + '<style>\n' + (HERE / 'road.css').read_text(encoding='utf-8') + d[b:]
# each card: its number or a tick (done) or ! (to sort out), and a label for its state
drep("""'<span class="rd-n" aria-hidden="true">'+(i+1)+'</span>""",
     """'<span class="rd-n" aria-hidden="true"><b class="rd-num">'+(i+1)+'</b>'+svg(draw(TICK),'rd-ok')+svg('<path d="M12 6.5v7"/><path d="M12 17.4v.1"/>','rd-wn')+'</span>""")
drep("""<span class="hc-a">'+svg(ARR)+'</span></button>'; }).join('')+
   '</div>'+(P.help?""",
     """<span class="hc-a">'+svg(ARR)+'</span><span class="rd-tag" aria-hidden="true">'+svg(TICK)+'<span></span></span></button>'; }).join('')+
   '</div>'+(P.help?""")
# the small line under the heading has room for every state's words
drep("if(W_.answers) Object.keys(W_.answers).forEach(function(k){ SUBS.push(W_.answers[k].sub); });",
     "if(W_.answers) Object.keys(W_.answers).forEach(function(k){ SUBS.push(W_.answers[k].sub); });\n"
     "W_.parts.forEach(function(x){ if(x.states) Object.keys(x.states).forEach(function(k){ SUBS.push(x.states[k].sub||''); }); });")
ROADSTATE = r"""/* ===================== 5.92: each stage shows Done once it has been finished ===================== */
/* The guide keeps the result in localStorage 'gmey-stages' when Before you sign in (bys) or How to sign in (hsi) reaches its
   end: bys = done | issue | todo, hsi = done; `new` names the stage just finished, so its moment is shown once. */
var RD={nx:0};
function stages(){ try{ var x=JSON.parse(localStorage.getItem('gmey-stages')||'null'); return x&&x.v===1?x:{v:1}; }catch(e){ return {v:1}; } }
function roadFit(s){ var avail=H-parseFloat(s.style.top||0)-12; s.classList.remove('tight','tight2','tight3','roomy');
 s.classList.add('roomy'); if($('.in',s).getBoundingClientRect().height>avail-24) s.classList.remove('roomy');
 ['tight','tight2','tight3'].forEach(function(c){ if($('.in',s).getBoundingClientRect().height>avail-1) s.classList.add(c); }); }
function roadState(p){ var P=W_.parts[p], sc=Z.scr[p], st=stages(), S=P.states||{};
 var s1=st.bys||'', signed=st.hsi==='done', key=signed?'signed':s1==='done'?'checked':s1?'tosort':'', X=S[key]||{}, stat=[s1,signed?'done':''];
 RD.nx=signed?-1:s1?1:0;
 $$('.hc.rd',sc).forEach(function(c,i){ var o=P.opts[i], k=stat[i], lab=i===0?P.rec:(P.recNext||P.rec), tg=k&&o.tag?o.tag[k]||'':'';
  c.classList.remove('st-done','st-issue','st-todo','just'); if(k) c.classList.add('st-'+k);
  if(k&&st['new']===['bys','hsi'][i]){ void c.offsetWidth; c.classList.add('just'); }
  c.classList.toggle('rec',i===RD.nx); c.style.setProperty('--rec',"'"+lab+"'");
  var dd=k&&o.dd&&o.dd[k]?o.dd[k]:o.d; $('.hc-t small',c).textContent=dd; $('.rd-tag>span',c).textContent=tg;
  c.setAttribute('aria-label',(o.k?o.k+': ':'')+o.t+'. '+(tg?tg+'. ':'')+dd+(i===RD.nx?' '+lab+'.':'')); });
 /* the moment is shown once: forgotten 1.8 s later (the page can be drawn twice as it opens, so not at once) */
 if(st['new']){ clearTimeout(RD.t); RD.t=setTimeout(function(){ var x=stages(); if(x['new']){ delete x['new']; try{ localStorage.setItem('gmey-stages',JSON.stringify(x)); }catch(e){} } },1800); }
 var ld=$('.rd-lead',sc); if(ld) ld.innerHTML=esc(X.lead||P.lead).replace(/\[([^\]]+)\]/g,'<b>$1</b>');
 setSub(X.sub||P.sub); $('#pg').style.setProperty('--rdp',signed?'1':s1==='done'?'.5':'0');
 roadFit(sc);
 live.textContent=P.title+'. '+(X.sub?X.sub+'. ':'')+plain(X.lead||P.lead)+' '+$$('.hc.rd',sc).map(function(c){ return c.getAttribute('aria-label'); }).join(' ')+(P.help?' '+P.help:''); }
"""
drep('function show(p,mode){', ROADSTATE + 'function show(p,mode){')
drep("  setTimeout(function(){ try{ $('.hc',nw).focus({preventScroll:true}); }catch(e){} },RM||mode==='back'?0:700); return; }",
     "  if(W_.parts[p].road) roadState(p);\n"
     "  setTimeout(function(){ try{ ($('.hc.rec',nw)||$('.hc',nw)).focus({preventScroll:true}); }catch(e){} },RM||mode==='back'?0:700); return; }")
# Next (and the card marked up next) follow the stages: Stage 1, then Stage 2; when both are done, the guide's next page
drep(" choose(P.opts[0].go); }", " if(P.road){ if(RD.nx>=0) choose(P.opts[RD.nx].go); else if(EMBED) tell({act:'next'}); return; }\n choose(P.opts[0].go); }")
assert 'st-done' in d and 'rd-tag' in d
put('sig-doc', d)

# ---------- Before you sign in: Carry on at the end comes back to Help me sign in (Stage 1 ticked, Stage 2 up next) ----------
b2 = get('bys-doc')
assert b2.count("sign:['Carry on',GUIDE+'#s3']") == 1
b2 = b2.replace("sign:['Carry on',GUIDE+'#s3']", "sign:['Carry on',GUIDE+'#signin']   /* 5.92: back to Help me sign in, where Stage 1 shows Done */")
put('bys-doc', b2)

# ---------- How to sign in: Back from its first screen comes back to Help me sign in ----------
rep("""var m=e.data||{}; if(!m.hsi) return;
    if(m.act==='ready'){ ready=true; var q=queue; queue=[]; q.forEach(send); }
    else if(m.act==='close'){ close(); if(location.hash==='#s3') location.hash='#bys'; }""",
    """var m=e.data||{}; if(!m.hsi) return;
    if(m.act==='ready'){ ready=true; var q=queue; queue=[]; q.forEach(send); }
    else if(m.act==='close'){ close(); if(location.hash==='#s3') location.hash='#signin'; }   /* 5.92: was #bys */""")

# ---------- the guide keeps each stage's result ----------
rep('</body>\n</html>', """<script>/* from 5.92: Help me sign in shows each stage as Done once it has been finished. When Before you sign in (bys) or How to
   sign in (hsi) reaches its end, the result is kept on this iPhone in localStorage 'gmey-stages' (bys = done | issue | todo,
   hsi = done); `new` names the stage just finished, so Help me sign in shows the moment once. */
(function(){ var KEY='gmey-stages';
 window.addEventListener('message',function(e){ var m=e.data||{}; if(m.act!=='state'||!m.end) return; var k=m.bys?'bys':m.hsi?'hsi':''; if(!k) return;
  var f=document.querySelector('#'+k+'-ov iframe'); if(!f||e.source!==f.contentWindow) return;
  var x=null; try{ x=JSON.parse(localStorage.getItem(KEY)||'null'); }catch(err){} if(!x||x.v!==1) x={v:1};
  var v=m.overall==='ready'?'done':(k==='bys'?(m.overall||''):'');
  if((x[k]||'')===v) return; if(v){ x[k]=v; x['new']=k; } else delete x[k];
  try{ localStorage.setItem(KEY,JSON.stringify(x)); }catch(err){} });
})();</script>
</body>
</html>""")

m = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.91</span>', s); assert m
s = s[:m.start()] + (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">14 Dec 2026</span>'
    '<span class="rv5-p">Mock-up: Help me sign in shows each stage as Done, with a tick, once it has been finished. Before you '
    'sign in now comes back to it at the end, so the tick is seen</span></span></div></li>') + s[m.start():]
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
