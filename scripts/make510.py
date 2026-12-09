"""Guide 5.10 (from 5.09), David 9 Dec 2026:
 1. "Contents say Sign in, while the page states How to sign in. Both should say How to sign in."
    Contents row, the stage line on How to sign in / Did you get in?, and How this guide works now all say How to sign in.
 2. "Go to the How to sign in page, tap Back, then tap forward, and the wrong design is displayed again."
    Cause: the video player switched itself off when you left a step page and only switched on again for a
    *different* step page. Coming back to the same step (e.g. How to sign in › Begin › Back › Begin) showed the
    old version 4 player underneath. The player now switches on again whenever a step page opens.
 3. "The Contents page separator needs to be improved."
    Each group now has its own card with its heading above it (Start here / The guide in 3 stages / About), with
    space between the groups, like the iPhone's Settings. Lines between rows start where the words start
    (80 px), not at the edge of the card – on every list in the guide.
usage: python3 scripts/make510.py releases/GM_Early_Years_App_iPhone_v5.09.html releases/GM_Early_Years_App_iPhone_v5.10.html"""
import re, sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
V, OLD = '5.10', '5.09'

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

# ---- 1. How to sign in, everywhere
prep('contents', '<span class="ti">1 · Sign in</span>', '<span class="ti">1 · How to sign in</span>')
prep('s3', '<span class="eyt-st">Stage 1 · Sign in</span>', '<span class="eyt-st">Stage 1 · How to sign in</span>')
prep('gotin', '<span class="eyt-st">Stage 1 · Sign in</span>', '<span class="eyt-st">Stage 1 · How to sign in</span>')
prep('how', '<b style="font-size:18px">Sign in</b>', '<b style="font-size:18px">How to sign in</b>')

# ---- 2. the video player switches on again when you come back to the same step page
rep("if (on && on !== scr) attach(on);", "if (on && (on !== scr || !on.classList.contains('vp-on'))) attach(on);")

# ---- 3. Contents: one card per group, heading above it
cont = page('contents')
m = re.search(r'<nav class="card cnt" aria-label="Contents"><ul class="list">(.*?)</ul></nav>', cont, re.S); assert m
parts = re.split(r'<li class="grp">([^<]*)</li>', m.group(1))
assert parts[0] == '' and len(parts) == 7, len(parts)
groups = ''
for i in range(1, 7, 2):
    groups += ('<h2 class="lbl tocg">%s</h2><nav class="card cnt" aria-label="%s"><ul class="list">%s</ul></nav>' % (parts[i], parts[i], parts[i + 1]))
cont = cont.replace(m.group(0), groups, 1)
put('contents', cont)

CSS = '''
/* ===== 5.10 Contents: one card per group (heading above, space between); lines start where the words start ===== */
#app#app#app .stage>.screen .v5 .v5m.toc5{display:flex!important;flex-direction:column!important;gap:0!important}
#app#app#app .stage>.screen .v5 .toc5 .tocg{margin:0 16px 6px!important;font-size:12px;line-height:16px}
#app#app#app .stage>.screen .v5 .toc5 .cnt+.tocg{margin-top:14px!important}
#app#app#app .stage>.screen .v5 .toc5 .cnt .li{min-height:54px}
#app#app#app .stage>.screen .v5 .toc5 .cnt .li.one{min-height:46px}
@media (max-height:690px){
 #app#app#app .stage>.screen .v5 .toc5 .cnt+.tocg{margin-top:10px!important}
 #app#app#app .stage>.screen .v5 .toc5 .tocg{margin-bottom:4px!important}
 #app#app#app .stage>.screen .v5 .toc5 .cnt .li,#app#app#app .stage>.screen .v5 .toc5 .cnt .li.one{min-height:44px}
}
@media (max-height:600px){
 #app#app#app .stage>.screen .v5 .toc5 .cnt+.tocg{margin-top:8px!important}
 #app#app#app .stage>.screen .v5 .toc5 .tocg{font-size:11px;line-height:14px;margin-bottom:3px!important}
 #app#app#app .stage>.screen .v5 .toc5 .cnt .li,#app#app#app .stage>.screen .v5 .toc5 .cnt .li.one{min-height:42px}
}
/* every list: the line between two rows starts at the words (80 px from the screen edge), like the iPhone */
#app#app#app .v5 .list li+li>.li{border-top:0!important;position:relative}
#app#app#app .v5 .list li+li>.li::before{content:"";position:absolute;top:0;left:68px;right:0;height:1px;background:rgba(var(--rgb-line),.10);pointer-events:none}
#app#app#app .v5 .list li.grp+li>.li::before{display:none}
'''
addcss(CSS)

# ---- version
s = s.replace('Version ' + OLD, 'Version ' + V)
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep('<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>',
    '<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">9 Dec 2026</span>'
    '<span class="rv5-p">Contents in separate groups; video steps always show the new player</span></span></div></li>'
    '<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>')
open(dst, 'w', encoding='utf-8').write(s)
print('written', dst)
