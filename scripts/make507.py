"""Guide 5.07 (from 5.06), David 9 Dec 2026 – design review of 5.04, fix 10 and the page-by-page list (agreed).
 Cover: the three lines are plain lines (no white box), so they no longer look like buttons; Bury, Rochdale and
   Stockport are plain bold words, not grey buttons; everything starts on one line.
 Introduction: the tip is information, not a menu (regular words, no dividers).
 Health Visiting team: one name ("Your Health Visiting team") and one layout on both pages.
 Sign-in check start and results: one colour for the question numbers; the start page's question rows are
   information (no question-mark buttons, no links).
 Signing in start page: two blocks instead of three (How each step works becomes one line).
 GM Early Years App problems: PROBLEMS and HOW TO headings; problems named as the carer would say them.
 Add to Home Screen: steps sit inside their card (the list had its own box sticking out; note squeezed).
 NHS login Support team: "Opens the NHS login website" instead of long web addresses.
 Accessibility: "Text too small?" in its own card.
 Document control: issue date December 2026.
 Help pages: the opening line uses the blue information icon (a green tick only means success).
 Install page: the hint line says what to do (the link moves into the page).
 Words start at 28 px on every page (opening lines, leads), as on the question pages.
usage: python3 scripts/make507.py releases/GM_Early_Years_App_iPhone_v5.06.html releases/GM_Early_Years_App_iPhone_v5.07.html"""
import re, sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
V, OLD = '5.07', '5.06'

def rep(x, y, n=1):
    global s
    assert s.count(x) == n, (x[:90], s.count(x)); s = s.replace(x, y)

def bounds(pid):
    a = re.search(r'<section class="screen[^"]*" id="%s"' % re.escape(pid), s).start()
    b = s.index('</section>\n', s.index('<nav class="bnav', a)) + 11
    return a, b

def page(pid):
    a, b = bounds(pid); return s[a:b]

def put(pid, new):
    global s
    a, b = bounds(pid); s = s[:a] + new + s[b:]

def prep(pid, x, y, n=1):
    pg = page(pid); assert pg.count(x) == n, (pid, x[:80], pg.count(x)); put(pid, pg.replace(x, y))

def addcss(css):
    global s
    last = s.rindex('</style>'); s = s[:last] + css + s[last:]

INFO_SVG = ('<svg aria-hidden="true" focusable="false" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" style="color:var(--c-accent);flex-shrink:0">'
            '<circle cx="12" cy="12" r="9"></circle><path d="M12 11v6M12 7.5v.5"></path></svg>')

# ---- help pages: the opening line uses the information icon, not a green tick
TICK = ('<svg aria-hidden="true" focusable="false" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" '
        'stroke-linecap="round" stroke-linejoin="round" style="color:var(--c-green-ink);flex-shrink:0"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>')
n_ok = s.count('<p class="ok fo">' + TICK)
assert n_ok == 13, n_ok
s = s.replace('<p class="ok fo">' + TICK, '<p class="ok fo">' + INFO_SVG)

# ---- Health Visiting team: one name, one layout
hv = page('hv')
hv = hv.replace('<h1 class="eyt-h" tabindex="-1">Find your Health Visiting team</h1>', '<h1 class="eyt-h" tabindex="-1">Your Health Visiting team</h1>', 1)
hv = hv.replace('data-title="Find your Health Visiting team"', 'data-title="Your Health Visiting team"')
put('hv', hv)
prep('s5-hv', '<p class="info-lead hv-lead">Your team can check your account and link.</p>\n', '')
prep('s5-hv', '<p class="q-hint hv-how">Find your team’s contact details:</p>', '<p class="q-hint hv-how">Choose your area, then your team:</p>')

# ---- Sign-in check start page: numbers in one colour; rows are information
ts = page('ts')
ts = ts.replace('<span class="t t30 nhs"><span class=num>', '<span class="t t30"><span class=num>')
ts, n = re.subn(r'<a class="li cmp" style="([^"]*)" href="#[^"]+">(.*?)<span class="qmark">.*?</span></a>', r'<div class="li cmp" style="\1">\2</div>', ts, flags=re.S)
assert n == 6, n
put('ts', ts)
tsum = page('tsum')
tsum = tsum.replace('<span class="t t26 nhs"><span class="num"', '<span class="t t26"><span class="num"')
put('tsum', tsum)

# ---- Signing in start page: How each step works becomes one line
s3 = page('s3')
m = re.search(r'\n    <section class="how read" aria-labelledby="vp-howT">.*?</section>', s3, re.S); assert m
s3 = s3.replace(m.group(0), '\n    <p class="vp-tip">' + INFO_SVG + '<span><b>Watch</b> each short video, then <b>do the same</b> on your phone.</span></p>', 1)
put('s3', s3)

# ---- GM Early Years App problems: PROBLEMS / HOW TO, problems named as the carer would say them
gm = page('s4-gm')
gm = gm.replace('<span class="ti">Who will be set up with an account</span><span class="de">For the child’s mother or primary carer</span>',
                '<span class="ti">The account is in someone else’s name</span><span class="de">It must be the mother or primary carer</span>', 1)
gm = gm.replace('<span class="ti">Only the account holder can access</span><span class="de">Not a partner or family member</span>',
                '<span class="ti">Someone else is trying to sign in</span><span class="de">Only the account holder can sign in</span>', 1)
gm = gm.replace('<span class="ti">Activation Link issues</span>', '<span class="ti">Activation Link problems</span>', 1)
gm = gm.replace('<p class="body fo2" style="font-size:17px">For issues with access to the GM Early Years App.</p>', '', 1)
m = re.search(r'<nav class="card"><ul class="list">(.*?)</ul></nav>', gm, re.S); assert m
lis = re.findall(r'<li><a class="li cmp" href="(#[^"]+)">.*?</a></li>', m.group(1), re.S)
assert lis == ['#s4-who', '#s4-2', '#s4-1b', '#s4-problems', '#s4-activation', '#inst', '#a2hs'], lis
items = re.findall(r'<li><a class="li cmp" href="#[^"]+">.*?</a></li>', m.group(1), re.S)
gm = gm.replace(m.group(0), '<nav class="card gm5"><ul class="list"><li class="grp">Problems</li>' + ''.join(items[:5]) +
                '<li class="grp">How to</li>' + ''.join(items[5:]) + '</ul></nav>', 1)
put('s4-gm', gm)
for pid, old, new in [('s4-who', 'Who will be set up with an account', 'The account is in someone else’s name'),
                      ('s4-2', 'Only the account holder can access', 'Someone else is trying to sign in')]:
    pg = page(pid)
    assert '<h1 class="eyt-h" tabindex="-1">%s</h1>' % old in pg, pid
    pg = pg.replace('<h1 class="eyt-h" tabindex="-1">%s</h1>' % old, '<h1 class="eyt-h" tabindex="-1">%s</h1>' % new, 1)
    pg = pg.replace('data-title="%s"' % old, 'data-title="%s"' % new)
    put(pid, pg)

# ---- NHS login Support team: what the link does, not the web address
s52 = page('s5-2')
s52, n = re.subn(r'<span style="font-size:16px;font-weight:700;color:var\(--c-accent\);text-decoration:underline">[^<]*</span>',
                 '<span class="de">Opens the NHS login website</span>', s52)
assert n == 4, n
s52 = s52.replace('<span>Links open on the NHS login website</span>', '<span>Tap a link to open it</span>', 1)
put('s5-2', s52)

# ---- Accessibility: "Text too small?" in its own card
prep('a11y', '<p class="body"><b>Text too small?</b> Use Safari’s <b>aA</b> button to make it bigger.</p>',
     '<section class="card a11y-ts"><p><b>Text too small?</b> Use Safari’s <b>aA</b> button to make it bigger.</p></section>')

# ---- Document control
prep('doc-control', '<span class="k">Issue date</span><span class="v">November 2026</span>', '<span class="k">Issue date</span><span class="v">December 2026</span>')
prep('doc-control', '<span class="k">Next review</span><span class="v">November 2027</span>', '<span class="k">Next review</span><span class="v">December 2027</span>')

# ---- Install page: the hint says what to do; the help link moves into the page
inst = page('inst')
m = re.search(r'<p class="eyt-hint">(<svg.*?</svg>)<span>Need help\? Contact the <a href="#s5-gmdp">GMDP Support Team</a></span></p>', inst, re.S); assert m
inst = inst.replace(m.group(0), '<p class="eyt-hint" aria-hidden="true">' + m.group(1) + '<span>Tap Begin to start step 1</span></p>', 1)
put('inst', inst)

# ---- Contents: an open book for About this guide
cont = page('contents')
m = re.search(r'(<a class="li one" href="#s6"><span class="t t30">)<svg.*?</svg>', cont, re.S); assert m
cont = cont.replace(m.group(0), m.group(1) + '<svg aria-hidden="true" focusable="false" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" '
                    'stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0"><path d="M3 5.5c2.6-1.4 5.6-1.4 9 .6 3.4-2 6.4-2 9-.6V19c-2.6-1.4-5.6-1.4-9 .6-3.4-2-6.4-2-9-.6z"></path><path d="M12 6.1v13.5"></path></svg>', 1)
put('contents', cont)

for m in re.finditer(r'<section class="screen[^"]*" id="([^"]+)"', s):
    seg = s[m.start():s.index('<nav class="bnav', m.start())]
    assert len(re.findall(r'<div\b', seg)) == seg.count('</div>'), m.group(1)

CSS = '''
/* ===== 5.07 page-by-page fixes (design review of 5.04) ===== */
/* cover: the three lines are information, not buttons; the areas are words, not grey buttons */
#app#app #cover .cvx-pts{background:none!important;border:0!important;box-shadow:none!important;border-radius:0!important;padding:0!important;margin-top:6px!important}
#app#app #cover .cvx-pts li{padding:0!important;height:30px!important}
#app#app #cover .cvx-pts li+li{border-top:0!important}
#app#app #cover .cvx-fam .tg{background:none!important;padding:0!important;border-radius:0!important;font-size:15px!important;color:#0f2a3d!important}
#app#app #cover .cvx-fam .tg+.tg::before{content:"·";margin:0 6px 0 0;font-weight:700;color:#3d4d59}
/* Introduction: the tip is information */
#app#app#app .stage>#intro.screen .v5 .card .li.st{min-height:40px!important}
#app#app#app .stage>#intro.screen .v5 .card .li .ti{font-weight:400}
#app#app#app .stage>#intro.screen .v5 .card .list li+li .li{border-top:0}
@media (max-height:600px){
 #app#app#app .stage>#intro.screen .v5 .card .li.st{min-height:34px!important;padding-top:2px!important;padding-bottom:2px!important}
 #app#app#app .stage>#intro.screen .v5 .v5m{gap:8px!important}
 #app#app#app .stage>#s4-activation.screen .v5 .ir{padding:2px 0!important}
 #app#app#app .stage>#s4-activation.screen .v5 .pbtn{margin-top:0!important;margin-bottom:8px!important}
 #app#app#app .stage>#s4-activation.screen .v5 .stuck{padding-top:4px!important;padding-bottom:4px!important;min-height:0!important}
 #app#app#app .stage>#s4-activation.screen .v5 .stuck .sbtn{min-height:44px!important}
}
/* GM Early Years App problems: group headings */
#app#app#app .stage>.screen .v5 .gm5 .grp{padding:10px 16px 2px;font-size:12px;font-weight:700;letter-spacing:.09em;text-transform:uppercase;color:var(--c-label)}
#app#app#app .stage>.screen .v5 .gm5 .grp+li .li{border-top:0}
#app#app#app .stage>.screen .v5 .gm5 .li.cmp{min-height:52px}
@media (max-height:690px){#app#app#app .stage>.screen .v5 .gm5 .li.cmp{min-height:46px}#app#app#app .stage>.screen .v5 .gm5 .grp{padding:6px 16px 0}}
@media (max-height:600px){#app#app#app .stage>.screen .v5 .gm5 .li .de{display:none}#app#app#app .stage>.screen .v5 .gm5 .li.cmp{min-height:44px}}
/* Accessibility: Text too small? card */
#app#app#app .stage>.screen .v5 .a11y-ts{padding:12px 16px}
#app#app#app .stage>.screen .v5 .a11y-ts p{margin:0;font-size:17px;line-height:1.35}
/* Signing in start page: one line instead of the How each step works block */
#app#app#app .stage>#s3.screen .vp-tip{display:flex;align-items:center;gap:10px;margin:0;padding:12px 16px;border-radius:20px;background:rgba(var(--rgb-surface),.94);border:1px solid rgba(var(--rgb-line),.07);box-shadow:0 8px 24px rgba(var(--rgb-shadow),.07);font-size:17px;line-height:1.35;color:var(--c-ink)}
#app#app#app .stage>#s3.screen .vp-tip svg{margin:0 11px 0 11px}
/* Add to Home Screen: the steps sit inside their card */
#app#app#app #a2hs .ah-steps .ah-list{border:0!important;box-shadow:none!important;background:none!important;border-radius:0!important;overflow:visible!important}
#app#app#app #a2hs .ah-steps .ah-note{margin:0!important;padding:6px 16px 12px!important;font-size:15px!important;line-height:1.35!important;color:var(--c-text-2)!important}
@media (max-height:600px){#app#app#app #a2hs .ah-list li{min-height:44px!important;padding:2px 16px!important}#app#app#app #a2hs .ah-lead{font-size:16px!important}}
/* opening lines and leads start at 28 px, like the question pages */
#app#app#app .stage>.screen .v5 .v5m>:is(p.body,p.lead,p.ok,p.info-lead){margin-left:16px!important;margin-right:16px!important}
#app#app#app .stage>.screen .hv5>:is(p.q-hint,p.info-lead){margin-left:16px!important;margin-right:16px!important}
#app#app#app .stage>.screen .v5 p.ok{gap:10px}
'''
addcss(CSS)

# ---- version
s = s.replace('Version ' + OLD, 'Version ' + V)
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep('<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>',
    '<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">9 Dec 2026</span>'
    '<span class="rv5-p">Tidier cover, help menus and help pages; Add to Home Screen steps fixed</span></span></div></li>'
    '<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>')
open(dst, 'w', encoding='utf-8').write(s)
print('written', dst)
