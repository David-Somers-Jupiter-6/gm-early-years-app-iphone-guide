"""5.44 (trial), from 5.29 and mock-up 5.43. David, 12 Dec 2026: "Yes please" to:
 put 5.43 into the trial as its own "Before you sign in" section, placed before Signing in,
 and take the Sign-in check pages out of Troubleshooting.

 - New page "Before you sign in" (id bys, Stage 1) between "Find your Health Visiting team" and
   "How to sign in". Its dark card lists the five parts and opens the presentation (mock-up 5.43,
   the words David chose in 5.42) full screen, inside the guide. The presentation has a Close button;
   its Get help links and "Start signing in" open the guide's own pages. Coming back to the page,
   the card says "Carry on" (Part N of 5) or "See your results", with "Start again".
 - The 8 Sign-in check pages (ts, ts1, ts1b, ts2, ts3, ts4, ts5, tsum) are removed.
   Troubleshooting's first row now opens "Before you sign in" ("Do the 5 checks again");
   "No Activation Link (2)" points to "Before you sign in" instead of question 6.
 - Stages renumbered: 1 Before you sign in, 2 How to sign in, 3 Troubleshooting, 4 Support and contacts
   (title boxes, How this guide works, Contents). The cover is unchanged (asked David first).
 - Page numbers redone (66 pages -> 59); version 5.44; revision row.
usage: python3 scripts/make544.py releases/GM_Early_Years_App_iPhone_v5.29.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.44', '5.29'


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
old_row = ROW(OLD, '10 Dec 2026', 'Step pages: the video on the left and every task on the right, with a Full screen button (from mock-up 5.27)')
assert s.count(old_row) == 1
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '12 Dec 2026', 'Before you sign in: the Sign-in check becomes five short checks in a presentation, before How to sign in (from mock-up 5.43)') + old_row)

# ---------- 2. remove the Sign-in check pages ----------
TS = ['ts', 'ts1', 'ts1b', 'ts2', 'ts3', 'ts4', 'ts5', 'tsum']
for pid in TS:
    a, b = span(pid)
    while b < len(s) and s[b] in '>\n': b += 1     # the section's closing ">" and its line break
    s = s[:a] + s[b:]
assert not re.search(r'<section class="screen[^"]*" id="ts', s)

# ---------- 3. stage numbers in every title box (4 <- 3, 3 <- 2, 2 <- 1) ----------
n3, n2, n1 = (s.count(f'<span class="st-n">Stage {i} · </span>') for i in (3, 2, 1))
assert (n1, n2, n3) == (8, 32, 5), (n1, n2, n3)
for i in (3, 2, 1):
    s = s.replace(f'<span class="st-n">Stage {i} · </span>', f'<span class="st-n">Stage {i + 1} · </span>')

# ---------- 4. the new page ----------
ICON = ('<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.1" stroke-linecap="round" '
        'stroke-linejoin="round"><rect x="5" y="3" width="14" height="18" rx="2.5"></rect><path d="M9 8l1.5 1.5L13 7M9 14h6M9 17h4"></path></svg>')
PARTS = [('#EE5A92', 'The account holder'), ('#4FA6F2', 'Your own NHS login'), ('#3FC3CF', 'Matching details'),
         ('#A68CF6', 'Your Activation Link'), ('#3CCB95', 'What you’ll need')]
hv_nav = re.search(r'<nav class="bnav has-hint".*?</nav>', page('hv'), flags=re.S).group(0)
SVG_BACK = re.search(r'<a class="nav-btn nav-back"[^>]*>(<svg.*?</svg>)', hv_nav, flags=re.S).group(1)
SVG_MENU = re.search(r'<a class="menu-btn"[^>]*>(<svg.*?</svg>)', hv_nav, flags=re.S).group(1)
SVG_NEXT = re.search(r'<a class="nav-btn nav-next" href="#s3"><span>Next</span>(<svg.*?</svg>)', hv_nav, flags=re.S).group(1)
SVG_HINT = re.search(r'<p class="eyt-hint" aria-hidden="true">(<svg.*?</svg>)', hv_nav, flags=re.S).group(1)
rows = ''.join(f'<li><i style="--a:{c}">{n}</i><span>{t}</span></li>' for n, (c, t) in enumerate(PARTS, 1))
BYS = f'''<section class="screen" id="bys" data-sec="Section 3 · Before you sign in" data-title="Before you sign in" aria-label="Before you sign in">
<header class="eyt"><div class="eyt-r1"><span class="eyt-lead"><span class="eyt-tiles" aria-hidden="true"><span class="eyt-t">{ICON}</span></span><span class="eyt-st"><span class="st-n">Stage 1 · </span>Before you sign in</span></span><span class="eyt-pill">5 checks</span></div><div class="eyt-r2"><h1 class="eyt-h" tabindex="-1">Before you sign in</h1></div></header>
<div class="scroll v5"><div class="v5m bys-m">
<p class="lead bys-lead">Five quick checks before you sign in. At the end, you’ll know if you’re ready.</p>
<div class="bys-card">
<ol class="bys-list" aria-label="The five checks">{rows}</ol>
<button type="button" class="bys-main" id="bys-open" aria-haspopup="dialog"><span class="bys-pl" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M8 5.2v13.6L19 12z"/></svg></span><span class="bys-tx"><b id="bys-h">Start the checks</b><small id="bys-m">5 parts · about 3 minutes</small></span></button>
<button type="button" class="bys-again" id="bys-again" hidden>Start again</button>
</div>
</div></div>
<nav class="bnav has-hint" aria-label="Page navigation"><p class="eyt-hint" aria-hidden="true">{SVG_HINT}<span>Tap Start the checks, or Next to sign in</span></p><a class="nav-btn nav-back" href="#hv">{SVG_BACK}<span>Back</span></a><a class="menu-btn" href="#contents" aria-label="Contents (page 6 of 59)">{SVG_MENU}<span class="ml">Contents</span><span class="count">6 / 59</span></a><a class="nav-btn nav-next" href="#s3"><span>Next</span>{SVG_NEXT}</a></nav>
</section>
'''
a, b = span('s3'); s = s[:a] + BYS + s[a:]
prep('hv', '<a class="nav-btn nav-next" href="#s3">', '<a class="nav-btn nav-next" href="#bys">')
prep('hv', 'in case the sign-in check finds a problem.', 'in case the checks find a problem.')
prep('s3', '<a class="nav-btn nav-back" href="#hv">', '<a class="nav-btn nav-back" href="#bys">')

# ---------- 5. Troubleshooting and the Activation Link page ----------
prep('s4', '<a class="li " href="#ts">', '<a class="li " href="#bys">')
prep('s4', '<span class="ti">Sign-in check</span><span class="de">Not sure what is wrong? Start here</span>',
     '<span class="ti">Before you sign in</span><span class="de">Not sure what is wrong? Do the 5 checks</span>')
prep('s4-activation-2', 'Go back to the <b>Sign-in check</b>, answer <a href="#ts5">question 6</a>, then follow the <a href="#s3">sign-in steps</a>.',
     'Go back to <a href="#bys">Before you sign in</a>, then follow the <a href="#s3">sign-in steps</a>.')
prep('s4-activation-2', '<a class="pbtn" href="#ts">', '<a class="pbtn" href="#bys">')
prep('s4-activation-2', 'Back to the Sign-in check</a>', 'Back to Before you sign in</a>')

# ---------- 6. How this guide works: 4 stages ----------
how = page('how')
cards = re.findall(r'<div class="card hw".*?</span></span></div>', how, flags=re.S)
assert len(cards) == 3, len(cards)
new1 = re.sub(r'<span class="t t34">.*?</svg></span>', '<span class="t t34">' + ICON.replace('width="24" height="24"', 'width="20" height="20"') + '</span>', cards[0], count=1, flags=re.S)
new1 = new1.replace('>Stage 1<', '>Stage 1<').replace('<b style="font-size:18px">How to sign in</b>', '<b style="font-size:18px">Before you sign in</b>') \
           .replace('Six short steps, each with a video.', 'Five quick checks, so you know you are ready.')
assert 'Before you sign in' in new1
new1 = new1.replace('Five quick checks, so you know you are ready.', 'Five quick checks first.')
renum = [c.replace('>Stage 1<', '>Stage 2<') if i == 0 else c.replace('>Stage 2<', '>Stage 3<') if i == 1 else c.replace('>Stage 3<', '>Stage 4<') for i, c in enumerate(cards)]
# 5.44: four stages did not fit as four cards, so they share one card, with a line between them
rows4 = [c.replace('<div class="card hw" style="display:flex;gap:14px;padding:14px 16px">', '<div class="hw4-r" style="display:flex;gap:14px;padding:11px 0">', 1) for c in [new1] + renum]
assert all('hw4-r' in r for r in rows4)
# the stage number goes into the title, as on Contents ("1 · Before you sign in"); that saves a line per stage
def numtitle(r, n):
    r2 = re.sub(r'<span style="font-size:14px;font-weight:700;color:var\(--c-app-ink\)">Stage %d</span>' % n, '', r)
    assert r2 != r, n
    return re.sub(r'<b style="font-size:18px">', '<b style="font-size:18px">%d · ' % n, r2, count=1)
rows4 = [numtitle(r, n).replace('padding:11px 0', 'padding:10px 0') for n, r in enumerate(rows4, 1)]
how2 = how.replace(cards[0] + cards[1] + cards[2], '<div class="card hw hw4" style="padding:2px 16px">' + ''.join(rows4) + '</div>')
assert how2 != how
how2 = how2.replace('This guide does that with you. There are 3 stages:', 'This guide does that with you. There are 4 stages:')
put('how', how2)

# ---------- 7. Contents: the guide in 4 stages ----------
toc = page('contents')
li = re.findall(r'<li><a class="li" href="#s[345]">.*?</a></li>', toc, flags=re.S)
assert len(li) == 3, len(li)
bys_li = re.sub(r'<span class="t t30">.*?</svg></span>', '<span class="t t30">' + ICON.replace('width="24" height="24"', 'width="18" height="18"') + '</span>', li[0], count=1, flags=re.S)
bys_li = bys_li.replace('href="#s3"', 'href="#bys"').replace('1 · How to sign in', '1 · Before you sign in').replace('Six short video steps', 'Five quick checks')
new_li = [bys_li, li[0].replace('1 · How to sign in', '2 · How to sign in'),
          li[1].replace('2 · Troubleshooting', '3 · Troubleshooting').replace('Sign-in check, NHS login and App problems', 'NHS login and App problems'),
          li[2].replace('3 · Support and contacts', '4 · Support and contacts')]
toc2 = toc.replace(''.join(li), ''.join(new_li))
assert toc2 != toc
toc2 = toc2.replace('The guide in 3 stages', 'The guide in 4 stages')
assert toc2.count('The guide in 4 stages') == 2
put('contents', toc2)

# ---------- 8. page numbers ----------
ids = re.findall(r'<section class="screen[^"]*" id="([^"]+)"', s)
assert ids[:4] == ['cover', 'intro', 'contents', 'how'] and ids[-1] == 'search', ids[:5]
T = len(ids) - 1
assert T == 59, T
for idx, pid in enumerate(ids, 1):
    blk = page(pid)
    new = re.sub(r'\(page \d+ of \d+\)', f'(page {idx} of {T})', blk)
    new = re.sub(r'<span class="count">\d+ / \d+</span>', f'<span class="count">{idx} / {T}</span>', new)
    if new != blk: put(pid, new)

# ---------- 9. styles for the new page and the full-screen presentation ----------
CSS = '''
/* ===== 5.44 Before you sign in: the page, and the presentation full screen ===== */
#app #bys .bys-m{gap:12px;padding:14px 12px 0}
#app #bys .bys-lead{margin:0 4px}
#app #bys .bys-card{position:relative;border-radius:22px;padding:14px 14px 12px;color:#fff;overflow:hidden;
  background:radial-gradient(120% 90% at 100% 0%,rgba(214,46,108,.42),rgba(214,46,108,0) 55%),radial-gradient(110% 90% at 0% 100%,rgba(43,154,166,.38),rgba(43,154,166,0) 55%),linear-gradient(160deg,#122A3D,#0A1724);
  box-shadow:0 12px 30px rgba(8,20,30,.28),inset 0 0 0 1px rgba(255,255,255,.08)}
#app #bys .bys-list{list-style:none;margin:0;padding:0 0 10px;display:flex;flex-direction:column;gap:6px;border-bottom:1px solid rgba(255,255,255,.12)}
#app #bys .bys-list li{display:flex;align-items:center;gap:12px;min-height:34px;font:700 17px/1.2 var(--font-head,Montserrat),sans-serif;color:#fff}
#app #bys .bys-list i{flex:none;width:30px;height:30px;border-radius:50%;display:grid;place-items:center;font:800 15px/1 var(--font-head,Montserrat),sans-serif;font-style:normal;color:#fff;
  background:color-mix(in srgb,var(--a) 22%,transparent);box-shadow:inset 0 0 0 1.5px var(--a)}
#app #bys .bys-main{all:unset;box-sizing:border-box;display:flex;align-items:center;gap:14px;width:100%;min-height:64px;padding:12px 2px 2px;cursor:pointer;-webkit-tap-highlight-color:transparent}
#app #bys .bys-main::after{content:'';position:absolute;inset:0;border-radius:22px}
#app #bys .bys-main:focus-visible::after{outline:3px solid #FFD84D;outline-offset:-3px}
#app #bys .bys-pl{flex:none;width:54px;height:54px;border-radius:50%;background:#fff;color:#0B1824;display:grid;place-items:center;box-shadow:0 6px 18px rgba(0,0,0,.35)}
#app #bys .bys-pl svg{width:26px;height:26px;fill:currentColor;margin-left:3px}
#app #bys .bys-tx{display:flex;flex-direction:column;gap:3px;min-width:0}
#app #bys .bys-tx b{font:800 19px/1.15 var(--font-head,Montserrat),sans-serif!important;color:#fff!important}
#app #bys .bys-tx small{font-size:16px!important;line-height:1.25!important;color:#B7C6D3!important}
#app #bys .bys-main:active .bys-pl{transform:scale(.95)}
#app #bys .bys-again{position:absolute;z-index:2;right:12px;top:12px;min-height:44px;padding:0 16px;border-radius:22px;border:0;font:700 16px/1 var(--font-body,inherit);color:#fff;
  background:rgba(255,255,255,.12);box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.3);cursor:pointer}
#app #bys .bys-again[hidden]{display:none}
@media (max-height:700px){#app #bys .bys-m{gap:10px;padding-top:10px}#app #bys .bys-list{gap:3px}#app #bys .bys-list li{min-height:32px}}
@media (max-height:600px){#app #bys .bys-lead{display:none}#app #bys .bys-list li{min-height:30px;font-size:16.5px}#app #bys .bys-list i{width:28px;height:28px}
  #app #bys .bys-main{min-height:58px;padding-top:8px}#app #bys .bys-pl{width:48px;height:48px}}
#app #how .hw4-r+.hw4-r{border-top:1px solid var(--line,rgba(0,0,0,.1))}
@media (max-height:880px){#app#app#app#app #contents .toc5 .list .li:not(.one){padding-top:3px!important;padding-bottom:3px!important}
  #app#app#app#app #contents .toc5 .lbl.tocg+.card+.lbl.tocg,#app#app#app#app #contents .toc5 .card+.lbl.tocg{margin-top:8px!important}}
@media (max-height:600px){#app#app#app#app #contents .toc5 .list .li .de{display:none!important}#app#app#app#app #contents .toc5 .lbl.tocg{display:none!important}#app#app#app#app #contents .toc5 .card+.card{margin-top:10px!important}}
#bys-ov{position:fixed;left:0;right:0;top:0;height:100vh;height:100dvh;z-index:2147483000;display:none;background:#07111B;
  padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left);box-sizing:border-box}
#bys-ov.on{display:block}
#bys-ov iframe{display:block;width:100%;height:100%;border:0;background:#07111B}
html.bys-open,html.bys-open body{overflow:hidden!important}
'''
rep('</style>\n</head>', CSS + '</style>\n</head>')

# ---------- 10. the presentation, kept inside the guide ----------
guide_fonts = [f for f in re.findall(r'@font-face\s*\{[^}]*\}', s) if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)]
assert len(guide_fonts) == 2
tpl = (ROOT / 'scripts' / 'present544' / 'template.html').read_text(encoding='utf-8')
words = (ROOT / 'scripts' / 'present544' / 'words.js').read_text(encoding='utf-8')
for mark in ('/*FONTS*/', '/*WORDS*/', '/*EMBED*/false'):
    assert tpl.count(mark) == 1, mark
doc = tpl.replace('/*FONTS*/', '\n'.join(guide_fonts)).replace('/*WORDS*/', words).replace('/*EMBED*/false', 'true').replace('{{VERSION}}', V)
payload = json.dumps(doc, ensure_ascii=False).replace('</', '<\\/')
JS = '''<script type="application/json" id="bys-doc">''' + payload + '''</script>
<script>
/* 5.44 Before you sign in: open the presentation full screen; it reports where it is, and asks the guide to open pages */
(function(){
  var d=document, open1=d.getElementById('bys-open'), again=d.getElementById('bys-again'), H=d.getElementById('bys-h'), M=d.getElementById('bys-m');
  if(!open1) return;
  var ov=null, fr=null, ready=false, queue=[], st=null;
  function ensure(){ if(ov) return;
    ov=d.createElement('div'); ov.id='bys-ov'; ov.setAttribute('role','dialog'); ov.setAttribute('aria-modal','true'); ov.setAttribute('aria-label','Before you sign in: 5 quick checks');
    fr=d.createElement('iframe'); fr.title='Before you sign in: 5 quick checks'; fr.srcdoc=JSON.parse(d.getElementById('bys-doc').textContent);
    ov.appendChild(fr); d.body.appendChild(ov); }
  function send(m){ m.bys=1; if(ready&&fr&&fr.contentWindow) fr.contentWindow.postMessage(m,'*'); else queue.push(m); }
  function open(m){ ensure(); ov.classList.add('on'); d.documentElement.classList.add('bys-open'); send(m); setTimeout(function(){ try{ fr.focus(); }catch(e){} },60); }
  function close(){ if(!ov) return; ov.classList.remove('on'); d.documentElement.classList.remove('bys-open'); send({act:'pause'}); try{ open1.focus({preventScroll:true}); }catch(e){} }
  window.addEventListener('message',function(e){ if(!fr||e.source!==fr.contentWindow) return; var m=e.data||{}; if(!m.bys) return;
    if(m.act==='ready'){ ready=true; var q=queue; queue=[]; q.forEach(send); }
    else if(m.act==='close') close();
    else if(m.act==='go'){ close(); location.hash='#'+m.id; }
    else if(m.act==='state'){ st=m; paint(); } });
  function paint(){
    if(!st||!st.started){ H.textContent='Start the checks'; M.textContent='5 parts \\u00b7 about 3 minutes'; again.hidden=true; return; }
    again.hidden=false;
    if(st.end){ H.textContent='See your results'; M.textContent=st.heading; }
    else { H.textContent='Carry on'; M.textContent=st.k==='ag'?'5 parts \\u00b7 about 3 minutes':'Part '+st.part+' of '+st.parts+' \\u00b7 '+st.title; } }
  open1.addEventListener('click',function(e){ e.preventDefault(); open({act:st&&st.started?(st.end?'show':'resume'):'start'}); });
  again.addEventListener('click',function(e){ e.preventDefault(); e.stopPropagation(); open({act:'restart'}); });
})();
</script>
'''
rep('</body>', JS + '</body>')

for o in ('releases/GM_Early_Years_App_iPhone_v5.44.html', 'preview/index.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, '-', T, 'pages,', f'{len(s)/1e6:.2f} MB')
