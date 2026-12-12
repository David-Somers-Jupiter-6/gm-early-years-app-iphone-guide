"""5.47 (trial), from 5.45 and mock-up 5.46. David, 12 Dec 2026: "push the trial to live, and then add the
mock-up 5.46 to the trial" (after: "The How to sign in page would get a card that opens the presentation.
The six step pages and the Did you get in? page would be removed, because the presentation now does their job.")

 - How to sign in (s3) keeps its layout exactly. "Then, go step by step" and Begin now open the How to sign in
   presentation (mock-up 5.46) full screen, inside the guide, the same way as Before you sign in (5.44).
   Coming back, the row says "Carry on step by step - Step N of 6: ..." or "See your results".
   The whole sign-in film is unchanged; its "Go step by step" button opens the presentation (it presses Begin).
 - The six step pages (step-2, step-3, step-5, step-7, step-10, step-15) and "Did you get in?" (gotin) are removed.
   Troubleshooting's Back now goes to How to sign in (it went to Did you get in?).
 - The presentation's help links open the guide's own pages; Finish closes it (back to How to sign in).
   Videos: ../clips/ on the trial, clips/ when live (worked out from the guide's address).
 - Page numbers redone (60 pages -> 53); version 5.47; revision row.
usage: python3 scripts/make547.py releases/GM_Early_Years_App_iPhone_v5.45.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.47', '5.45'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


def span(pid):
    m = re.search(r'<section class="screen[^"]*" id="%s"' % re.escape(pid), s)
    assert m, pid
    i = m.start(); depth = 0
    for t in re.finditer(r'<(/?)section\b', s[i:]):
        depth += -1 if t.group(1) else 1
        if depth == 0:
            return i, i + t.end()


def page(pid):
    a, b = span(pid); return s[a:b]


def put(pid, new):
    global s
    a, b = span(pid); s = s[:a] + new + s[b:]


def prep(pid, a, b, n=1):
    blk = page(pid); assert blk.count(a) == n, (pid, a[:90], blk.count(a)); put(pid, blk.replace(a, b))


# ---------- 1. version ----------
ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = ROW(OLD, '12 Dec 2026', 'Cover: the list now starts with Before you sign in')
assert s.count(old_row) == 1
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '12 Dec 2026', 'How to sign in: the six steps become a presentation, each step with its video and a question (from mock-up 5.46)') + old_row)

# ---------- 2. remove the six step pages and Did you get in? ----------
GONE = ['step-2', 'step-3', 'step-5', 'step-7', 'step-10', 'step-15', 'gotin']
for pid in GONE:
    a, b = span(pid)
    while b < len(s) and s[b] in '>\n': b += 1     # the section's closing ">" and its line break
    s = s[:a] + s[b:]
for pid in GONE:
    assert not re.search(r'<section class="screen[^"]*" id="%s"' % pid, s), pid
prep('s4', '<a class="nav-btn nav-back" href="#gotin">', '<a class="nav-btn nav-back" href="#s3">')

# ---------- 3. How to sign in: Begin and "Then, go step by step" open the presentation ----------
prep('s3', '<a class="nav-btn nav-next nav-start" href="#step-2">',
     '<a class="nav-btn nav-next nav-start" href="#s3" id="hsi-begin" role="button" aria-haspopup="dialog">')
prep('s3', '<button type="button" class="wl-r wl-sb" id="wl-step">', '<button type="button" class="wl-r wl-sb" id="wl-step" aria-haspopup="dialog">')
assert '"next": "#s3 .bnav .nav-next"' in s      # the whole film's "Go step by step" presses Begin, so it opens the presentation too
for pid in GONE:
    assert not re.search(r'href="#%s"' % pid, s), pid

# ---------- 4. page numbers ----------
ids = re.findall(r'<section class="screen[^"]*" id="([^"]+)"', s)
assert ids[:4] == ['cover', 'intro', 'contents', 'how'] and ids[-1] == 'search', ids[:5]
T = len(ids) - 1
assert T == 52, T
for idx, pid in enumerate(ids, 1):
    blk = page(pid)
    new = re.sub(r'\(page \d+ of \d+\)', f'(page {idx} of {T})', blk)
    new = re.sub(r'<span class="count">\d+ / \d+</span>', f'<span class="count">{idx} / {T}</span>', new)
    if new != blk: put(pid, new)

# ---------- 5. the presentation full screen ----------
CSS = '''
/* ===== 5.47 How to sign in: the presentation full screen ===== */
#hsi-ov{position:fixed;left:0;right:0;top:0;height:100vh;height:100dvh;z-index:2147483000;display:none;background:#07111B;
  padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left);box-sizing:border-box}
#hsi-ov.on{display:block}
#hsi-ov iframe{display:block;width:100%;height:100%;border:0;background:#07111B}
html.hsi-open,html.hsi-open body{overflow:hidden!important}
'''
rep('</style>\n</head>', CSS + '</style>\n</head>')

guide_fonts = list(dict.fromkeys(f for f in re.findall(r'@font-face\s*\{[^}]*\}', s) if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)))[:2]
assert len(guide_fonts) == 2
tpl = (ROOT / 'scripts' / 'present546' / 'template.html').read_text(encoding='utf-8')
words = (ROOT / 'scripts' / 'present546' / 'words.js').read_text(encoding='utf-8')
assert words.count("sign:['Finish',GUIDE+'#cover']") == 1
words = words.replace("sign:['Finish',GUIDE+'#cover']", "sign:['Finish',GUIDE+'#s3']")     # Finish closes it, back on How to sign in
for mark in ('/*FONTS*/', '/*WORDS*/', "'/*CLIPS*/'", '/*EMBED*/false'):
    assert tpl.count(mark) == 1, mark
CLIPS = r"""(/\/preview\/[^/]*$/.test(new URL(document.baseURI).pathname)?'../clips/':'clips/')"""
doc = (tpl.replace('/*FONTS*/', '\n'.join(guide_fonts)).replace('/*WORDS*/', words).replace("'/*CLIPS*/'", CLIPS)
          .replace('/*EMBED*/false', 'true').replace('{{VERSION}}', V))
TITLES = re.findall(r"\{title:'([^']+)'", words)
assert len(TITLES) == 6, TITLES
payload = json.dumps(doc, ensure_ascii=False).replace('</', '<\\/')
JS = '''<script type="application/json" id="hsi-doc">''' + payload + '''</script>
<script>
/* 5.47 How to sign in: "Then, go step by step" and Begin open the presentation full screen; it reports where it is,
   remembers it on the phone (so the row can say Carry on), and asks the guide to open pages */
(function(){
  var d=document, beg=d.getElementById('hsi-begin'), row=d.getElementById('wl-step');
  if(!beg) return;
  var H=row&&row.querySelector('.wl-h'), M=row&&row.querySelector('.wl-s'), TITLES=''' + json.dumps(TITLES, ensure_ascii=False) + ''';
  var ov=null, fr=null, ready=false, queue=[], st=null;
  function ensure(){ if(ov) return;
    ov=d.createElement('div'); ov.id='hsi-ov'; ov.setAttribute('role','dialog'); ov.setAttribute('aria-modal','true'); ov.setAttribute('aria-label','How to sign in, step by step');
    fr=d.createElement('iframe'); fr.title='How to sign in, step by step'; fr.setAttribute('allow','autoplay'); fr.srcdoc=JSON.parse(d.getElementById('hsi-doc').textContent);
    ov.appendChild(fr); d.body.appendChild(ov); }
  function send(m){ m.hsi=1; if(ready&&fr&&fr.contentWindow) fr.contentWindow.postMessage(m,'*'); else queue.push(m); }
  var back=null;
  function open(m){ back=d.activeElement; ensure(); ov.classList.add('on'); d.documentElement.classList.add('hsi-open'); send(m); setTimeout(function(){ try{ fr.focus(); }catch(e){} },60); }
  function close(){ if(!ov) return; ov.classList.remove('on'); d.documentElement.classList.remove('hsi-open'); send({act:'pause'}); try{ (back&&back.focus?back:beg).focus({preventScroll:true}); }catch(e){} }
  window.addEventListener('message',function(e){ if(!fr||e.source!==fr.contentWindow) return; var m=e.data||{}; if(!m.hsi) return;
    if(m.act==='ready'){ ready=true; var q=queue; queue=[]; q.forEach(send); }
    else if(m.act==='close') close();
    else if(m.act==='go'){ close(); if(location.hash!=='#'+m.id) location.hash='#'+m.id; }
    else if(m.act==='state'){ st=m; paint(); } });
  function saved(){ try{ var x=JSON.parse(localStorage.getItem('gmey-how-to-sign-in')||'null'); return x&&x.v===1?x:null; }catch(e){ return null; } }
  function now(){ if(st) return {started:st.started,end:st.end,part:st.part,title:st.title,heading:st.heading};
    var x=saved(); return x?{started:true,end:!!x.end,part:x.p>=0?x.p+1:0,title:x.p>=0?TITLES[x.p]:'',heading:''}:{started:false}; }
  function paint(){ if(!H||!M) return; var n=now();
    if(!n.started){ H.textContent='Then, go step by step'; M.textContent='Watch a short video, then do it on your phone'; return; }
    if(n.end){ H.textContent='See your results'; M.textContent=n.heading||'Step by step, all 6 steps'; return; }
    H.textContent='Carry on step by step'; M.textContent=n.part?('Step '+n.part+' of 6: '+n.title):'Watch a short video, then do it on your phone'; }
  paint();
  beg.addEventListener('click',function(e){ e.preventDefault(); e.stopPropagation(); var n=now(); open({act:n.started?(n.end?'show':'resume'):'start'}); });
})();
</script>
'''
rep('</body>', JS + '</body>')

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', 'preview/index.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, '-', T, 'pages,', f'{len(s)/1e6:.2f} MB')
