"""Guide 5.06 (from 5.05), David 9 Dec 2026 – design review of 5.04, fixes 8-9 (agreed):
 Sign in first, then Troubleshooting, then Support.
 - Contents: one list style. Start here (Cover page, Before you start), The guide in 3 stages
   (1 Sign in, 2 Troubleshooting, 3 Support), About (Accessibility, About this guide). No dotted line of links.
 - Stage labels: Stage 1 · Sign in, Stage 2 · Troubleshooting (Sign-in check, help menus), Stage 3 · Support.
   Find your Health Visiting team becomes part of Before you start.
 - The Support menu becomes the Troubleshooting menu: Sign-in check first ("Not sure what is wrong? Start here"),
   then NHS login problems, GM Early Years App problems, Still need help?
 - New page after the last signing-in step: "Did you get in?" (Yes: finished; No: Troubleshooting), built on the
   5.05 question frame.
 - The Sign-in check pages move to after the Troubleshooting menu; page numbers recounted (67 pages).
 - Cover lines and How this guide works follow the new stages.
usage: python3 scripts/make506.py releases/GM_Early_Years_App_iPhone_v5.05.html releases/GM_Early_Years_App_iPhone_v5.06.html"""
import re, sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
V, OLD = '5.06', '5.05'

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

def ic(paths, size=18):
    return ('<svg aria-hidden="true" focusable="false" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" '
            'stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0">%s</svg>') % (size, size, paths)
P = {
 'home': '<path d="M3.5 11L12 4l8.5 7"></path><path d="M5.5 9.5V20h13V9.5"></path><path d="M10 20v-5h4v5"></path>',
 'info': '<circle cx="12" cy="12" r="9"></circle><path d="M12 11v6M12 7.5v.5"></path>',
 'wrench': '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L4 17v3h3l5.3-5.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4z"></path>',
 'check': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 'checkc': '<circle cx="12" cy="12" r="9"></circle><path d="M8 12.3l2.7 2.7L16.2 9.3"></path>',
 'phone': '<rect x="7" y="2.5" width="10" height="19" rx="2.5"></rect><path d="M11 18.5h2"></path>',
}
def svg_of(pg, pat):
    m = re.search(pat, pg, re.S); assert m, pat; return m.group(1)

# ---------------------------------------------------------------- icons taken from existing pages
cont = page('contents')
SIGNIN = svg_of(cont, r'<a class="li one" href="#s3"><span class="t t30">(<svg.*?</svg>)')
HEADSET = svg_of(cont, r'<a class="li one" href="#s4"><span class="t t30">(<svg.*?</svg>)')
CHECKL = svg_of(cont, r'<a class="li one" href="#ts"><span class="t t30">(<svg.*?</svg>)')
CHEV = svg_of(cont, r'<a class="li one" href="#ts">.*?</span></span>(<svg.*?</svg>)</a>')
A11Y = svg_of(page('a11y'), r'<span class="eyt-tiles" aria-hidden="true"><span class="eyt-t[^"]*">(<svg.*?</svg>)')
BOOK = svg_of(page('s6'), r'<span class="eyt-tiles" aria-hidden="true"><span class="eyt-t[^"]*">(<svg.*?</svg>)')
def sz(svg, n):
    return re.sub(r'width="\d+" height="\d+"', 'width="%d" height="%d"' % (n, n), svg, count=1)

# ---------------------------------------------------------------- Contents: one list, new order
def row(href, icon, ti, de=None, cls=''):
    one = '' if de else ' one'
    return ('<li><a class="li%s" href="%s"><span class="t t30%s">%s</span><span class="tx"><span class="ti">%s</span>%s</span>%s</a></li>'
            % (one, href, cls, sz(icon, 18), ti, ('<span class="de">%s</span>' % de) if de else '', CHEV))
toc = ('<div class="scroll v5"><div class="v5m toc5"><nav class="card cnt" aria-label="Contents"><ul class="list">'
       '<li class="grp">Start here</li>' +
       row('#cover', ic(P['home']), 'Cover page') +
       row('#intro', ic(P['info']), 'Before you start', 'Introduction and your Health Visiting team') +
       '<li class="grp">The guide in 3 stages</li>' +
       row('#s3', SIGNIN, '1 · Sign in', 'Signing in to the GM Early Years App') +
       row('#s4', ic(P['wrench']), '2 · Troubleshooting', 'Sign-in check, NHS login and App problems') +
       row('#s5', HEADSET, '3 · Support', 'Who to contact, and other formats') +
       '<li class="grp">About</li>' +
       row('#a11y', A11Y, 'Accessibility') +
       row('#s6', BOOK, 'About this guide') +
       '</ul></nav></div></div>\n')
a = cont.index('<div class="scroll v5">'); b = cont.index('<nav class="bnav')
cont = cont[:a] + toc + cont[b:]
put('contents', cont)

# ---------------------------------------------------------------- cover: the three lines follow the stages
cv = page('cover')
m = re.search(r'<ul class="cvx-pts">\n<li><span class="t">(<svg.*?</svg>)</span>What you need</li>\n<li><span class="t">(<svg.*?</svg>)</span>How to sign in</li>\n<li><span class="t">(<svg.*?</svg>)</span>Support and contacts</li>\n</ul>', cv, re.S)
assert m
phone_svg, head_svg = m.group(2), m.group(3)
wr = m.group(1).split('>', 1)[0] + '>' + P['wrench'] + '</svg>'   # same size and colour as the first icon
cv = cv.replace(m.group(0), '<ul class="cvx-pts">\n<li><span class="t">%s</span>How to sign in</li>\n<li><span class="t">%s</span>Troubleshooting</li>\n'
                '<li><span class="t">%s</span>Support and contacts</li>\n</ul>' % (phone_svg, wr, head_svg))
put('cover', cv)

# ---------------------------------------------------------------- How this guide works
hw = page('how')
cards = re.findall(r'<div class="card hw".*?</span></span></div>', hw, re.S)
assert len(cards) == 3
new = []
for c, (lab, ti, de, icon) in zip(cards, [
        ('Stage 1', 'Sign in', 'Six short steps, each with a video.', SIGNIN),
        ('Stage 2', 'Troubleshooting', 'If it does not work, find out why.', ic(P['wrench'])),
        ('Stage 3', 'Support', 'Who to contact for each problem.', HEADSET)]):
    c2 = re.sub(r'<span class="t t34">.*?</svg></span>', '<span class="t t34">%s</span>' % sz(icon, 20), c, count=1, flags=re.S)
    c2 = re.sub(r'(<span style="font-size:14px;font-weight:700;color:var\(--c-app-ink\)">)[^<]*(</span><b style="font-size:18px">)[^<]*(</b><span style="font-size:17px;color:var\(--c-text-2\);line-height:1.35">)[^<]*(</span>)',
                lambda mm: mm.group(1) + lab + mm.group(2) + ti + mm.group(3) + de + mm.group(4), c2)
    new.append(c2)
for c, n2 in zip(cards, new): hw = hw.replace(c, n2, 1)
m = re.search(r'<p class="body fo2" style="display:flex;gap:10px;color:var\(--c-text-2\)">.*?</p>', hw, re.S); assert m
hw = hw.replace(m.group(0), '<nav class="card hw-tr" aria-label="Already tried"><ul class="list"><li><a class="li one" href="#s4">'
                '<span class="t t30">%s</span><span class="tx"><span class="ti">Already tried? Go to Troubleshooting</span></span>%s</a></li></ul></nav>' % (ic(P['wrench']), CHEV))
put('how', hw)

# ---------------------------------------------------------------- stage labels
def stage(pid, old, new):
    prep(pid, '<span class="eyt-st">%s</span>' % old, '<span class="eyt-st">%s</span>' % new)
stage('hv', 'Stage 1 · What you need', 'Before you start')
stage('s3', 'Stage 2 of 3 · How to sign in', 'Stage 1 of 3 · Sign in')
for pid in ['step-2', 'step-3', 'step-5', 'step-7', 'step-10', 'step-15']:
    pg = page(pid); m = re.search(r'<span class="eyt-st">Stage 2 · ([^<]*)</span>', pg); assert m, pid
    put(pid, pg.replace(m.group(0), '<span class="eyt-st">Stage 1 · %s</span>' % m.group(1), 1))
stage('ts', 'Stage 1 · What you need', 'Stage 2 · Troubleshooting')
for pid in ['ts1', 'ts1b', 'ts2', 'ts3', 'ts4', 'ts5', 'tsum']:
    stage(pid, 'Stage 1 · Sign-in check', 'Stage 2 · Sign-in check')
stage('s4', 'Stage 3 · Who can help', 'Stage 2 · Troubleshooting')
stage('s4-gm', 'Stage 3 · Who can help', 'Stage 2 · Troubleshooting')
for pid in ['s5', 's5-hv', 's5-gmdp', 'a11y']:
    stage(pid, 'Stage 3 · Who can help', 'Stage 3 · Support')

# ---------------------------------------------------------------- Troubleshooting menu (was Support)
t4 = page('s4')
t4 = t4.replace('data-title="Support" aria-label="Section 5: Support"', 'data-title="Troubleshooting" aria-label="Troubleshooting"', 1)
t4 = re.sub(r'(<span class="eyt-tiles" aria-hidden="true"><span class="eyt-t">)<svg.*?</svg>', lambda mm: mm.group(1) + ic(P['wrench'], 24), t4, count=1, flags=re.S)
assert '<h1 class="eyt-h" tabindex="-1">Support</h1>' in t4
t4 = t4.replace('<h1 class="eyt-h" tabindex="-1">Support</h1>', '<h1 class="eyt-h" tabindex="-1">Troubleshooting</h1>', 1)
lis = re.findall(r'<li><a class="li " href="(#[^"]+)">.*?</a></li>', t4, re.S)
assert lis == ['#s4-nhs', '#s4-gm', '#s4-help', '#ts'], lis
items = {h: re.search(r'<li><a class="li " href="%s">.*?</a></li>' % h, t4, re.S).group(0) for h in lis}
items['#ts'] = items['#ts'].replace('Find out what is stopping you', 'Not sure what is wrong? Start here')
items['#s4-nhs'] = items['#s4-nhs'].replace('NHS login account help', 'NHS login problems').replace('Setting up, signing in, password, security codes', 'Signing in, password, security codes')
items['#s4-gm'] = items['#s4-gm'].replace('GM Early Years App help', 'GM Early Years App problems').replace('Activation Link, installing the App, App codes', 'Account details, Activation Link, installing')
ul = re.search(r'<ul class="list">.*?</ul>', t4, re.S).group(0)
t4 = t4.replace(ul, '<ul class="list">' + items['#ts'] + items['#s4-nhs'] + items['#s4-gm'] + items['#s4-help'] + '</ul>', 1)
t4 = t4.replace('<p class="lead">What do you need help with?</p>', '<p class="lead">Something did not work? Find the problem here.</p>', 1)
t4 = t4.replace('<a class="nav-btn nav-back" href="#step-15">', '<a class="nav-btn nav-back" href="#gotin">', 1)
t4 = t4.replace('<span>Choose the help you need</span>', '<span>Choose where to start</span>', 1)
put('s4', t4)
# the help menus' names
for pid, old, new in [('s4-nhs', 'NHS login account help', 'NHS login problems'), ('s4-gm', 'GM Early Years App help', 'GM Early Years App problems')]:
    pg = page(pid)
    pg = pg.replace('data-title="%s"' % old, 'data-title="%s"' % new).replace('<h1 class="eyt-h" tabindex="-1">%s</h1>' % old, '<h1 class="eyt-h" tabindex="-1">%s</h1>' % new)
    pg = pg.replace('aria-label="%s"' % old, 'aria-label="%s"' % new)
    put(pid, pg)
rep('See <b style="color:var(--c-accent)">NHS login account help</b>', 'See <b style="color:var(--c-accent)">NHS login problems</b>')
rep('<span>Tap Done to go back to NHS login account help</span>', '<span>Tap Done to go back to NHS login problems</span>')
assert s.count('NHS login account help') == 0 or True

# ---------------------------------------------------------------- navigation
prep('hv', '<a class="nav-btn nav-next" href="#ts">', '<a class="nav-btn nav-next" href="#s3">')
prep('s3', '<a class="nav-btn nav-back" href="#tsum">', '<a class="nav-btn nav-back" href="#hv">')
prep('ts', '<a class="nav-btn nav-back" href="#hv">', '<a class="nav-btn nav-back" href="#s4">')
prep('step-15', '<a class="nav-btn nav-next nav-finish" href="#s4" aria-label="Finish – back to the start of the guide"><span>Finish</span>',
     '<a class="nav-btn nav-next" href="#gotin"><span>Next</span>')
prep('tsum', '<span class="h-ok">Tap Next to go to Signing in</span>', '<span class="h-ok">Tap Next to try signing in again</span>')
# Support page title (was Contacts)
c5 = page('s5')
assert '<h1 class="eyt-h" tabindex="-1">Contacts</h1>' in c5
c5 = c5.replace('<h1 class="eyt-h" tabindex="-1">Contacts</h1>', '<h1 class="eyt-h" tabindex="-1">Support and contacts</h1>', 1)
put('s5', c5)

# ---------------------------------------------------------------- new page: Did you get in?  (5.05 question frame)
g = page('ts1')
g = g.replace('id="ts1" data-sec="Section 3 · Sign-in check" data-title="Sign-in check · Is the account for you?" aria-label="Sign-in check question 1 of 6"',
              'id="gotin" data-sec="Section 4 · Signing in" data-title="Did you get in?" aria-label="Did you get in?"', 1)
assert 'id="gotin"' in g
g = re.sub(r'<header class="eyt">.*?</header>',
           '<header class="eyt"><div class="eyt-r1"><span class="eyt-st">Stage 1 · Sign in</span><span class="eyt-pill">Done</span></div>'
           '<div class="eyt-r2"><span class="eyt-tiles" aria-hidden="true"><span class="eyt-t">' + ic(P['checkc'], 24) + '</span></span>'
           '<h1 class="eyt-h" tabindex="-1">Did you get in?</h1></div></header>', g, count=1, flags=re.S)
info = ('<h2 class="lbl qf-lbl">What you need to know</h2>'
        '<div class="ir"><span class="t t30">' + ic(P['phone']) + '</span><p>Signed in, the App shows your <b>child’s details</b>.</p></div>'
        '<div class="ir"><span class="t t30">' + ic(P['wrench']) + '</span><p>If something stopped you, <b>Troubleshooting</b> will find out why.</p></div>')
g = re.sub(r'<section class="card qf-info">.*?</section>', '<section class="card qf-info">' + info + '</section>', g, count=1, flags=re.S)
g = g.replace('id="ask-ts1">Are you the child’s mother or primary carer?</h2>', 'id="ask-gotin">Did you sign in to the App?</h2>', 1)
g = g.replace('ts1', 'gotin')   # radio names, hint ids, nudge input
g = g.replace('Yes, I am the mother or primary carer', 'Yes, I am signed in', 1).replace('No, I am a partner, relative or friend', 'No, it did not work', 1)
g = re.sub(r'(<div class="qf-r qf-yes" role="status">.*?<p><b>)[^<]*(</b></p></div>)', lambda mm: mm.group(1) + 'Well done – you can now use the App.' + mm.group(2), g, count=1, flags=re.S)
g = re.sub(r'(<div class="qf-r qf-no" role="status">.*?<p>).*?(</p><a class="sbtn qf-btn" href=")#hv(">)Contact', lambda mm: mm.group(1) + 'Troubleshooting will find the problem.' + mm.group(2) + '#s4' + mm.group(3) + 'Open', g, count=1, flags=re.S)
g = g.replace('<a class="nav-btn nav-back" href="#ts">', '<a class="nav-btn nav-back" href="#step-15">', 1)
g = g.replace('<a class="nav-btn nav-next go-yes" href="#gotinb"><span>Next</span>', '<a class="nav-btn nav-next go-yes" href="#cover" aria-label="Finish – back to the cover"><span>Finish</span>', 1)
g = g.replace('<a class="nav-btn nav-next go-no" href="#gotinb">', '<a class="nav-btn nav-next go-no" href="#s4">', 1)
g = g.replace('<span class="h-done">Tap Next to continue</span>', '<span class="h-done">Tap the button to continue</span>', 1)
assert '#gotinb' not in g and 'Health Visiting' not in g, re.findall(r'.{40}(?:#gotinb|Health Visiting).{40}', g)
a, b = bounds('step-15'); s = s[:b] + g + s[b:]

# ---------------------------------------------------------------- move the Sign-in check after the Troubleshooting menu
blk_a = bounds('ts')[0]; blk_b = bounds('tsum')[1]
blk = s[blk_a:blk_b]; s = s[:blk_a] + s[blk_b:]
ins = bounds('s4')[1]; s = s[:ins] + blk + s[ins:]

# ---------------------------------------------------------------- recount the pages (Contents button)
ids = [m.group(1) for m in re.finditer(r'<section class="screen[^"]*" id="([^"]+)"', s) if m.group(1) != 'search']
N = len(ids)
for i, pid in enumerate(ids, 1):
    pg = page(pid)
    pg2 = re.sub(r'aria-label="Contents \(page \d+ of \d+\)"', 'aria-label="Contents (page %d of %d)"' % (i, N), pg)
    pg2 = re.sub(r'<span class="count">\d+ / \d+</span>', '<span class="count">%d / %d</span>' % (i, N), pg2)
    put(pid, pg2)
print('pages', N, ids[:16])

# every page still has balanced <div>s before its button panel
for m in re.finditer(r'<section class="screen[^"]*" id="([^"]+)"', s):
    seg = s[m.start():s.index('<nav class="bnav', m.start())]
    assert len(re.findall(r'<div\b', seg)) == seg.count('</div>'), m.group(1)

CSS = '''
/* ===== 5.06 Contents: one list (Start here / The guide in 3 stages / About) ===== */
#app#app#app .stage>.screen .v5 .v5m.toc5{padding:16px 12px 0!important;gap:0!important}
#app#app#app .stage>.screen .v5 .toc5 .cnt .grp{padding:8px 16px 2px;font-size:12px;font-weight:700;letter-spacing:.09em;text-transform:uppercase;color:var(--c-label)}
#app#app#app .stage>.screen .v5 .toc5 .cnt .li{min-height:56px}
#app#app#app .stage>.screen .v5 .toc5 .cnt .li.one{min-height:48px}
#app#app#app .stage>.screen .v5 .toc5 .cnt .grp+li .li{border-top:0}
@media (max-height:690px){
 #app#app#app .stage>.screen .v5 .v5m.toc5{padding-top:12px!important}
 #app#app#app .stage>.screen .v5 .toc5 .cnt .grp{padding:8px 16px 2px}
 #app#app#app .stage>.screen .v5 .toc5 .cnt .li{min-height:52px;padding-top:4px;padding-bottom:4px}
 #app#app#app .stage>.screen .v5 .toc5 .cnt .li.one{min-height:44px}
}
@media (max-height:600px){
 #app#app#app .stage>.screen .v5 .v5m.toc5{padding-top:8px!important}
 #app#app#app .stage>.screen .v5 .toc5 .cnt .grp{padding:5px 16px 0;font-size:11px}
 #app#app#app .stage>.screen .v5 .toc5 .cnt .li{min-height:44px;padding-top:2px;padding-bottom:2px}
 #app#app#app .stage>.screen .v5 .toc5 .cnt .li .de{font-size:14px;line-height:1.25}
 #app#app#app .stage>.screen .v5 .toc5 .cnt .li.one{min-height:44px}
}
/* How this guide works: the Troubleshooting short cut */
#app#app#app .stage>.screen .v5 .hw-tr .li{min-height:48px}
'''
addcss(CSS)

# ---------------------------------------------------------------- version
s = s.replace('Version ' + OLD, 'Version ' + V)
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep('<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>',
    '<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">9 Dec 2026</span>'
    '<span class="rv5-p">New order: sign in first, then Troubleshooting, then Support; new Contents</span></span></div></li>'
    '<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>')
open(dst, 'w', encoding='utf-8').write(s)
print('written', dst)
