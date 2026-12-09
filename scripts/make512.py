"""Guide 5.12 (from 5.11), David 9 Dec 2026: "The Contents page should say Support and contacts, like the page."
 Stage 3 is called Support and contacts everywhere: the Contents row, the label above the title on its pages,
 and How this guide works (the cover and the page title already say it).
usage: python3 scripts/make512.py releases/GM_Early_Years_App_iPhone_v5.11.html releases/GM_Early_Years_App_iPhone_v5.12.html"""
import re, sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
V, OLD = '5.12', '5.11'

def rep(x, y, n=1):
    global s
    assert s.count(x) == n, (x[:90], s.count(x)); s = s.replace(x, y)

rep('<span class="ti">3 · Support</span>', '<span class="ti">3 · Support and contacts</span>')
rep('<span class="eyt-st"><span class="st-n">Stage 3 · </span>Support</span>', '<span class="eyt-st"><span class="st-n">Stage 3 · </span>Support and contacts</span>', 5)
rep('<b style="font-size:18px">Support</b>', '<b style="font-size:18px">Support and contacts</b>')

# the Contents button sits exactly in the middle on every page: Back and Next always share the space equally
# (on question pages the Next button sits in a wrapper that came out 2 px narrower, pushing Contents 2 px right)
css = """
/* 5.12 Contents button exactly in the middle of the screen on every page */
#app#app#app .stage>.screen:not(#cover)>nav.bnav>.nav-btn,#app#app#app .stage>.screen:not(#cover)>nav.bnav>.nx{flex:0 0 calc((100% - 86px) / 2)!important;width:auto!important;min-width:0!important}
"""
last = s.rindex('</style>'); s = s[:last] + css + s[last:]

# ---- version
s = s.replace('Version ' + OLD, 'Version ' + V)
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep('<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>',
    '<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">9 Dec 2026</span>'
    '<span class="rv5-p">Stage 3 is called Support and contacts everywhere</span></span></div></li>'
    '<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>')
open(dst, 'w', encoding='utf-8').write(s)
print('written', dst)
