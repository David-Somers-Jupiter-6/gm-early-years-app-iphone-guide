"""Guide 5.11 (from 5.10), David 9 Dec 2026: "The titles still lack impact."
 Title box with a large title (like the iPhone's own large titles):
 - the page icon moves up next to the place line, as a small tile;
 - the place line becomes a small, spaced capital-letter label (STAGE 2 · TROUBLESHOOTING), so it no longer
   competes with the title;
 - the title starts on the 28 px line and is much larger (iPhone 11: 20 px → 24–25 px; Pro Max 26 px;
   iPhone SE 21 px), extra bold, slightly tighter letters. Its size also follows the screen width so the
   longest title ("Open your Activation Link") stays on one line on every iPhone.
 The title box keeps its size and place, so nothing below it moves.
usage: python3 scripts/make511.py releases/GM_Early_Years_App_iPhone_v5.10.html releases/GM_Early_Years_App_iPhone_v5.11.html"""
import re, sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
V, OLD = '5.11', '5.10'

def rep(x, y, n=1):
    global s
    assert s.count(x) == n, (x[:90], s.count(x)); s = s.replace(x, y)

def addcss(css):
    global s
    last = s.rindex('</style>'); s = s[:last] + css + s[last:]

# ---- move each page's icon tile up beside the place line
pat = re.compile(r'<header class="eyt"><div class="eyt-r1">(<span class="eyt-st">[^<]*</span>)(<span class="eyt-pill">[^<]*</span>)?</div>'
                 r'<div class="eyt-r2">(<span class="eyt-tiles" aria-hidden="true">.*?</span></span>)(?=<h1)', re.S)
n = 0
def fix(m):
    global n; n += 1
    return ('<header class="eyt"><div class="eyt-r1"><span class="eyt-lead">' + m.group(3) + m.group(1) + '</span>' + (m.group(2) or '') + '</div>'
            '<div class="eyt-r2">')
s = pat.sub(fix, s)
headers = s.count('<header class="eyt">')
assert n == headers == 66, (n, headers)

# on the narrowest screens (320 px, Display Zoom) the "Stage N · " part can be hidden so the label never cuts off
s, k = re.subn(r'<span class="eyt-st">(Stage \d(?: of 3)? · )', r'<span class="eyt-st"><span class="st-n">\1</span>', s)
assert k > 50, k

CSS = '''
/* ===== 5.11 title box with a large title ===== */
#app#app#app .stage>.screen>header.eyt .eyt-r1{gap:10px}
#app#app#app .stage>.screen>header.eyt .eyt-lead{display:flex;align-items:center;gap:8px;min-width:0;flex:1 1 auto}
#app#app#app .stage>.screen>header.eyt .eyt-lead .eyt-tiles{gap:4px}
#app#app#app .stage>.screen>header.eyt .eyt-lead .eyt-t{width:26px!important;height:26px!important;border-radius:8px!important}
#app#app#app .stage>.screen>header.eyt .eyt-lead .eyt-t svg{width:16px!important;height:16px!important}
#app#app#app .stage>.screen>header.eyt .eyt-lead .eyt-nhsmark{width:20px!important;height:8px!important}
#app#app#app .stage>.screen>header.eyt .eyt-lead .eyt-appi{width:26px!important;height:26px!important;border-radius:8px!important}
#app#app#app .stage>.screen>header.eyt .eyt-st{font-size:12px!important;line-height:16px!important;font-weight:800!important;letter-spacing:.08em!important;text-transform:uppercase!important;min-width:0}
#app#app#app .stage>.screen>header.eyt .eyt-r2{align-items:center!important}
#app#app#app .stage>.screen>header.eyt h1.eyt-h{font-size:min(26px,calc((100vw - 60px) / 14.5))!important;line-height:1.12!important;letter-spacing:-.02em!important;font-weight:800!important;padding-top:0!important;align-self:center!important}
@media (max-height:749px), (max-width:380px) and (max-height:800px){
 #app#app#app .stage>.screen>header.eyt h1.eyt-h{font-size:min(25px,calc((100vw - 56px) / 14.5))!important}
}
@media (max-width:359px){#app#app#app .stage>.screen>header.eyt:has(.eyt-pill) .st-n{display:none}}
@media (max-height:690px){
 #app#app#app .stage>.screen>header.eyt .eyt-lead .eyt-t,#app#app#app .stage>.screen>header.eyt .eyt-lead .eyt-appi{width:22px!important;height:22px!important;border-radius:7px!important}
 #app#app#app .stage>.screen>header.eyt .eyt-lead .eyt-t svg{width:14px!important;height:14px!important}
 #app#app#app .stage>.screen>header.eyt .eyt-lead .eyt-nhsmark{width:17px!important;height:7px!important}
 #app#app#app .stage>.screen>header.eyt .eyt-st{font-size:11.5px!important}
 #app#app#app .stage>.screen>header.eyt h1.eyt-h{font-size:min(23px,calc((100vw - 56px) / 14.5))!important}
}
@media (max-height:600px){
 #app#app#app .stage>.screen>header.eyt .eyt-lead .eyt-t,#app#app#app .stage>.screen>header.eyt .eyt-lead .eyt-appi{width:20px!important;height:20px!important;border-radius:6px!important}
 #app#app#app .stage>.screen>header.eyt .eyt-lead .eyt-t svg{width:13px!important;height:13px!important}
 #app#app#app .stage>.screen>header.eyt .eyt-lead .eyt-nhsmark{width:16px!important;height:6.5px!important}
 #app#app#app .stage>.screen>header.eyt .eyt-st{font-size:11px!important;letter-spacing:.06em!important}
 #app#app#app .stage>.screen>header.eyt h1.eyt-h{font-size:min(21px,calc((100vw - 56px) / 14.5))!important}
}
'''
addcss(CSS)

# ---- version
s = s.replace('Version ' + OLD, 'Version ' + V)
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep('<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>',
    '<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">9 Dec 2026</span>'
    '<span class="rv5-p">Larger page titles with a small label above</span></span></div></li>'
    '<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>')
open(dst, 'w', encoding='utf-8').write(s)
print('written', dst)
