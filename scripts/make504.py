"""Guide 5.04 (from 5.03), David 9 Dec 2026:
 1. "Signing in to the GM Early Years App" (s3): the buttons at the bottom were in the wrong style.
    Cause: one </div> was missing on that page, so its button panel sat inside the page's scrolling area
    and missed the glass panel style. The missing </div> is added; the panel is now the same as every other page.
 2. Titles "jiggle" between one-line and two-line titles: a one-line title was centred in the title row,
    a two-line title filled it, so the first line jumped up and down between pages.
    Now every title starts at the same place (top of the title row, level with the icon tile), so the
    first line never moves; a second line simply appears under it. Two-line titles are balanced
    (e.g. "Open your / Activation Link" instead of "Open your Activation / Link").
usage: python3 scripts/make504.py releases/GM_Early_Years_App_iPhone_v5.03.html releases/GM_Early_Years_App_iPhone_v5.04.html"""
import re, sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
V, OLD = '5.04', '5.03'

def rep(x, y, n=1):
    global s
    assert s.count(x) == n, (x[:90], s.count(x)); s = s.replace(x, y)

# ---- 1. s3: close the scroll area before the button panel (sliced by its id)
a = s.index('<section class="screen" id="s3"'); b = s.index('</section>\n', s.index('<nav class="bnav', a)) + 11
pg = s[a:b]
old = '  </div></div>\n<nav class="bnav"'
assert pg.count(old) == 1
pg = pg.replace(old, '  </div></div></div>\n<nav class="bnav"')
s = s[:a] + pg + s[b:]
# every page now has balanced <div>s before its button panel
for m in re.finditer(r'<section class="screen[^"]*" id="([^"]+)"', s):
    seg = s[m.start():s.index('<nav class="bnav', m.start())]
    assert len(re.findall(r'<div\b', seg)) == seg.count('</div>'), m.group(1)

# the page's scrolling area takes the video pages' frame (class vph), as the design intended: no extra 16 px above, the panel fills the space
CSS1 = '''
/* 5.04 Signing in start page: same frame as the video pages now that its button panel sits outside the scrolling area */
#app#app#app .stage>#s3.screen>.scroll.vph{display:flex;flex-direction:column;padding:0!important;margin:0!important;overflow:hidden;background:none}
#app#app#app .stage>#s3.screen>.scroll.vph>.vpx{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
'''
last = s.rindex('</style>')
s = s[:last] + CSS1 + s[last:]

# ---- 2. titles: first line always in the same place
CSS = '''
/* 5.04 titles: the first line never moves between one-line and two-line titles */
#app#app#app .stage>.screen>header.eyt .eyt-r2:not(:is(.v5,.vpx) *){align-items:flex-start}
#app#app#app .stage>.screen>header.eyt h1.eyt-h:not(:is(.v5,.vpx) *){align-self:flex-start;text-wrap:balance;padding-top:1px}
'''
last = s.rindex('</style>')
s = s[:last] + CSS + s[last:]

# ---- version
s = s.replace('Version ' + OLD, 'Version ' + V)
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep('<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>',
    '<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">9 Dec 2026</span>'
    '<span class="rv5-p">Page titles stay still from page to page; tidier buttons on the Signing in page</span></span></div></li>'
    '<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>')
open(dst, 'w', encoding='utf-8').write(s)
print('written', dst, 'version mentions', s.count('Version ' + V))
