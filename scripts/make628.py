"""6.28 mock-up (from mock-up 6.27). David's changes to Troubleshooting:
- GM Early Years App (s4-gm): the line was wrong. It now reads "The GM Early Years App is managed by Health Visiting
  teams. Your Health Visiting team can help with the following problems." (short version on small screens: the second
  sentence). The HOW TO block is gone. SUPPORT CONTACTS: Your Health Visiting team (as on Support Contacts, to #s5-hv),
  in place of GM Early Years App Support. Subtitle stays "Choose your problem" (the page is problems only again).
- New page Getting set up (s4-set, before How to install the App; App colours, phone sign): a line, then HOW TO with
  How to install the App and Add to Home Screen, and SUPPORT CONTACTS with GM Early Years App Support (moved here from
  GM Early Years App, as the other two menus end with their contacts). Subtitle "Choose what you need". Back and Done go to Troubleshooting.
- Troubleshooting (s4): a fifth row, Getting set up ("Installing the App, Home Screen"), before Still need help?
  GM Early Years App's row now says "Account details, Activation Link".
- How to install the App and Add to Home Screen go back to Getting set up (Back, Done, and the stage line in Classic).
- Troubleshooting's five boxes and Getting set up are fitted by the 6.27 fitter (Troubleshooting in its own steps g1-g8).
- Page numbers: the new page is 29; the pages after it move up one; 54 pages in all.
Writes preview/mockup-6.28.html and releases/GM_Early_Years_App_iPhone_v6.28.html. Trial and live stay 6.22.
usage: python3 scripts/make628.py releases/GM_Early_Years_App_iPhone_v6.27.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
OLD, V = '6.27', '6.28'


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
k = s.count('?v=' + OLD); assert k > 0, k; s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
for d_id in re.findall(r'<script type="application/json" id="([a-z]+-doc)">', s):
    d = get(d_id)
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d)
    put(d_id, d)


def span(i):
    """start and end of one page: from its <section class="screen..." to the next page's (pages hold inner <section>s)"""
    starts = [m.start() for m in re.finditer(r'<section class="screen[^"]*" id="', s)]
    a = re.search(r'<section class="screen[^"]*" id="' + re.escape(i) + '"', s).start()
    nx = [p for p in starts if p > a]
    return a, (nx[0] if nx else s.index('</main>', a))


def edit(i, f):
    global s
    a, b = span(i); s = s[:a] + f(s[a:b]) + s[b:]


def one(t, a, b, n=1):
    assert t.count(a) == n, (a[:90], t.count(a)); return t.replace(a, b)


CHEV = '<svg aria-hidden="true" focusable="false" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" style="color:var(--c-chev);flex-shrink:0"><path d="M9 6l6 6-6 6"/></svg>'
PHONE24 = '<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><rect x="6.5" y="2.5" width="11" height="19" rx="2.6"></rect><path d="M10.5 18.2h3"></path></svg>'
PHONE20 = '<svg aria-hidden="true" focusable="false" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0"><rect x="6.5" y="2.5" width="11" height="19" rx="2.6"></rect><path d="M10.5 18.2h3"></path></svg>'

# ---- 1. page numbers: the new page will be 29 of 54
assert s.count('of 53)') == 52 and s.count(' / 53<') == 53
s = re.sub(r'\(page (\d+) of 53\)', lambda m: f'(page {int(m.group(1)) + (int(m.group(1)) >= 29)} of 54)', s)
s = re.sub(r'>(\d+) / 53<', lambda m: f'>{int(m.group(1)) + (int(m.group(1)) >= 29)} / 54<', s)

# ---- 2. GM Early Years App: the Health Visiting teams line, problems, Your Health Visiting team
a, b = span('s4-gm'); gm = s[a:b]
HOWTO = re.search(r'<h2 class="lbl tsg-l">How to</h2><nav class="card tsg-c gm5" aria-label="How to"><ul class="list">(.*?)</ul></nav>', gm, flags=re.S)
HOW_ROWS = HOWTO.group(1); assert HOW_ROWS.count('<li>') == 2 and '#inst' in HOW_ROWS and '#a2hs' in HOW_ROWS
gm = gm.replace(HOWTO.group(0), '', 1)
gm = one(gm, '<p class="body tsg-lead tsg-long">The GM Early Years App is run by the GMCA. Its Support team is the Greater Manchester Digital Platform Support team (GMDP Support).</p>',
         '<p class="body tsg-lead tsg-long">The GM Early Years App is managed by Health Visiting teams. Your Health Visiting team can help with the following problems.</p>')
gm = one(gm, '<p class="body tsg-lead tsg-short">The GM Early Years App is run by the GMCA. Its Support team is GMDP Support.</p>',
         '<p class="body tsg-lead tsg-short">Your Health Visiting team can help with the following problems.</p>')
old_c = re.search(r'<li><a class="li cmp" href="#s5-gmdp">.*?</a></li>', gm, flags=re.S).group(0)
HV = ('<li><a class="li cmp" href="#s5-hv"><span class="t t34"><svg aria-hidden="true" focusable="false" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0"><circle cx="9" cy="8" r="3.5"></circle><path d="M2.5 20a6.5 6.5 0 0 1 13 0"></path><circle cx="17" cy="9" r="2.8"></circle><path d="M16 14.2a5.5 5.5 0 0 1 6 5.8"></path></svg></span>'
      '<span class="tx"><span class="ti">Your Health Visiting team</span><span class="de">Find your team and call them</span></span>' + CHEV + '</a></li>')
gm = gm.replace(old_c, HV, 1)
assert '#inst' not in gm and '#a2hs' not in gm and '#s5-gmdp' not in gm and gm.count('class="lbl tsg-l"') == 2
s = s[:a] + gm + s[b:]

# ---- 3. the new page Getting set up, from GM Early Years App's title box and bar, before How to install the App
hd = gm[gm.index('<header'):gm.index('</header>') + 9]
hd = one(hd, re.search(r'<span class="eyt-t"><svg.*?</svg></span>', hd, flags=re.S).group(0), '<span class="eyt-t">' + PHONE24 + '</span>')
hd = one(hd, '<span class="tx-o">GM Early Years App</span><span class="tx-n">GM Early Years App</span>',
         '<span class="tx-o">Getting set up</span><span class="tx-n">Getting set up</span>')
hd = one(hd, '<span class="nt-s" aria-hidden="true">Choose your problem</span>', '<span class="nt-s" aria-hidden="true">Choose what you need</span>')
nav = gm[gm.index('<nav class="bnav'):gm.rindex('</nav>') + 6]
nav = one(nav, 'aria-label="Contents (page 26 of 54)"', 'aria-label="Contents (page 29 of 54)"')
nav = one(nav, '>26 / 54<', '>29 / 54<')
nav = one(nav, '<span>Choose the problem you have</span>', '<span>Choose what you need help with</span>')
SET = ('<section class="screen" id="s4-set" data-sec="Section 5 · Support" data-title="Getting set up" aria-label="Getting set up">\n'
       + hd + '\n<div class="scroll v5"><div class="v5m tsg">'
       '<p class="body tsg-lead">Get the GM Early Years App on your iPhone, and keep this guide on your Home Screen.</p>'
       '<h2 class="lbl tsg-l">How to</h2><nav class="card tsg-c gm5" aria-label="How to"><ul class="list">' + HOW_ROWS + '</ul></nav>'
       '<h2 class="lbl tsg-l">Support Contacts</h2><nav class="card tsg-c gm5 tsg-k" aria-label="Support Contacts"><ul class="list">' + old_c + '</ul></nav>'
       '</div></div>\n' + nav + '\n</section>\n\n')
a, _ = span('inst'); s = s[:a] + SET + s[a:]

# ---- 4. Troubleshooting: the Getting set up row; GM Early Years App's row words
def s4(t):
    t = one(t, '<span class="ti">GM Early Years App</span><span class="de">Account, Activation Link, installing</span>',
            '<span class="ti">GM Early Years App</span><span class="de">Account details, Activation Link</span>')
    row = ('<li><a class="li " href="#s4-set"><span class="t t34">' + PHONE20 + '</span><span class="tx"><span class="ti">Getting set up</span>'
           '<span class="de">Installing the App, Home Screen</span></span>' + CHEV + '</a></li>')
    return one(t, '<li><a class="li " href="#s4-help">', row + '<li><a class="li " href="#s4-help">')
edit('s4', s4)

# ---- 5. How to install the App and Add to Home Screen belong to Getting set up
STG = '<span class="st-n">Stage 3 · </span>GM Early Years App</span>'
edit('inst', lambda t: one(one(t, 'href="#s4-gm"', 'href="#s4-set"'), STG, '<span class="st-n">Stage 3 · </span>Getting set up</span>'))
edit('inst-7-tip', lambda t: one(t, 'href="#s4-gm"', 'href="#s4-set"'))
edit('a2hs', lambda t: one(one(t, 'href="#s4-gm"', 'href="#s4-set"', 2), STG, '<span class="st-n">Stage 3 · </span>Getting set up</span>'))
for i in ('inst', 'inst-1', 'inst-3', 'inst-4', 'inst-6', 'inst-7-tip', 'a2hs'):
    a, b = span(i); assert '#s4-gm' not in s[a:b], i

# ---- 6. fitting: the 6.27 fitter also fits Getting set up, and now Troubleshooting (five boxes), which gives up room
#         in its own steps g1 ... g8 (the general fit markers come off it, as on the other menus)
a = s.index("<script>\n/* 6.27 mock-up: fit NHS login problems and GM Early Years App"); b = s.index('</script>', a) + 9
s = s[:a] + """<script>
/* 6.27/6.28 mock-ups: fit the Troubleshooting menus to the screen, giving up the least first (see their CSS) */
(function(){
 var P=[{id:'s4-nhs',pre:'f',N:9,last:'.tsg>.card:last-child'},{id:'s4-gm',pre:'f',N:9,last:'.tsg>.card:last-child'},
        {id:'s4-set',pre:'f',N:9,last:'.tsg>.card:last-child'},{id:'s4',pre:'g',N:8,last:'.list>li:last-child>.li'}];
 function over(sc,c){ var nav=sc.parentElement.querySelector('.bnav'), last=sc.querySelector(c.last);
  var o=sc.scrollHeight-sc.clientHeight; if(nav&&last){ o=Math.max(o,last.getBoundingClientRect().bottom-nav.getBoundingClientRect().top); } return o>0; }
 function fit(){ P.forEach(function(c){ var p=document.getElementById(c.id); if(!p||!p.classList.contains('on')) return;
  var sc=p.querySelector('.scroll'); if(!sc) return;
  for(var j=1;j<=c.N;j++) p.classList.remove(c.pre+j); p.classList.remove('tsg-sh');
  var L=p.querySelector('.tsg-long'); if(L&&L.getBoundingClientRect().height>3.3*parseFloat(getComputedStyle(L).lineHeight)) p.classList.add('tsg-sh');
  var k=0; while(over(sc,c)&&k<c.N){ k++; p.classList.add(c.pre+k); } p.setAttribute('data-fit',k); }); }
 window.__tsgFit=fit;
 function later(){ requestAnimationFrame(function(){ requestAnimationFrame(fit); }); }
 P.forEach(function(c){ var p=document.getElementById(c.id); if(p) new MutationObserver(later).observe(p,{attributes:true,attributeFilter:['class']}); });
 window.addEventListener('hashchange',later); window.addEventListener('resize',later); window.addEventListener('load',later);
 if(document.fonts&&document.fonts.ready) document.fonts.ready.then(later);
 if(window.visualViewport) visualViewport.addEventListener('resize',later);
 new MutationObserver(later).observe(document.documentElement,{attributes:true,attributeFilter:['data-skin']});
 later();
})();
</script>""" + s[b:]
MARK = '<i class="fit-opt fit-opt2" style="display:none" aria-hidden="true"></i>'
edit('s4', lambda t: one(t, MARK, ''))
G = '#app#app#app .stage>#s4.screen'
CSS = f"""<style>/* 6.28 mock-up: Troubleshooting has five boxes; on shorter screens they give up room step by step (g1 ... g8),
   keeping the boxes the same size as long as possible */
{G}.g1 .v5 .list{{gap:10px}}
{G}.g1 .v5 .list li>.li{{min-height:72px;padding:10px 14px}}
{G}.g2 .v5 .list li>.li{{padding:8px 12px}}
{G}.g2 .v5 .li>.t.t34:first-child{{width:44px;height:44px;border-radius:13px}}
{G}.g2 .v5 .t34 svg{{width:24px;height:24px}}
{G}.g2 .v5 .li .ti{{font-size:18px}}
{G}.g2 .v5 .li .de{{font-size:16px;margin-top:2px}}
{G}.g3 .v5 .list{{gap:8px}}
{G}.g3 .v5 .list li>.li{{min-height:66px}}
{G}.g3 .v5 .li .de{{font-size:15px}}
{G}.g4 .v5 .list{{gap:7px}}
{G}.g4 .v5 .list li>.li{{min-height:0;padding:6px 12px}}
{G}.g4 .v5 .li>.t.t34:first-child{{width:42px;height:42px;border-radius:12px}}
{G}.g5 .v5 .list{{grid-auto-rows:auto}}
{G}.g6 .v5 .v5m>p.lead{{display:none}}
{G}.g7 .v5 .list{{gap:6px}}
{G}.g7 .v5 .list li>.li{{padding:4px 12px}}
{G}.g7 .v5 .li .ti{{font-size:17px}}
{G}.g8 .v5 .li .de{{display:none}}
</style>
"""
rep('</head>', CSS + '</head>')

a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.27</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">19 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6.27): GM Early Years App points to the Health Visiting team; new Getting set up page '
       '(How to install the App, Add to Home Screen) in Troubleshooting</span></span></div></li>')
s = s[:a] + ROW + s[a:]
assert s.count('of 54)') == 53 and s.count(' / 54<') == 54 and 'of 53)' not in s
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
