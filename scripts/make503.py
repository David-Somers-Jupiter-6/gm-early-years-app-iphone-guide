"""Guide 5.03 (from 5.01; 5.02 without the gap above the header): new cover - the Simple guide cover's layout in clear glass (cover mock-up v5, approved by David 9 Dec 2026).
 - same GMCA header and photo; the bottom panel is the Simple cover's area (336 px, 314 px on small iPhones) in clear glass,
   running to the bottom of the screen behind the Contents / Start the guide buttons;
 - title, then three points (What you need, How to sign in, Support and contacts), version and area tags in that panel;
 - App icon the Simple guide's size (76 px, 64 px on small iPhones);
 - the top of the cover above the header shows the glass background (12 px, as above every page's title box),
   so the cover's top matches the other pages; theme colour set to the glass background (light and Dark Mode).
usage: python3 scripts/make502.py releases/GM_Early_Years_App_iPhone_v5.01.html releases/GM_Early_Years_App_iPhone_v5.02.html"""
import re, sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
V = '5.03'

def rep(x, y, n=1):
    global s
    assert s.count(x) == n, (x[:90], s.count(x)); s = s.replace(x, y)

# ---- the cover page only (sliced by its id)
a = s.index('<section class="screen cover" id="cover"'); b = s.index('</section>\n', s.index('<nav class="bnav"', a)) + 11
cv = s[a:b]
i = cv.index('<div class="scroll v5c">'); j = cv.index('<div class="v5">', i); k = cv.index('\n<nav class="bnav"', j)
photo = re.search(r'<img class="ph" src="([^"]+)"', cv).group(1)
icon = re.search(r'<img class="ic" src="([^"]+)"', cv).group(1)
SV = 'aria-hidden="true" focusable="false" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"'
I1 = f'<svg {SV}><rect x="5" y="3" width="14" height="18" rx="2.5"/><path d="M9 8l1.5 1.5L13 7M9 14h6M9 17h4"/></svg>'
I2 = f'<svg {SV}><rect x="6" y="2.5" width="12" height="19" rx="2.5"/><path d="M10 6h4M12 10v5M9.5 12.5L12 15l2.5-2.5"/></svg>'
I3 = f'<svg {SV}><path d="M4 13a8 8 0 0 1 16 0"/><path d="M4 13h3v6H6a2 2 0 0 1-2-2zM20 13h-3v6h1a2 2 0 0 0 2-2z"/></svg>'
PIN = '<svg aria-hidden="true" focusable="false" viewBox="0 0 24 24" width="18" height="18"><path d="M12 21s-6.5-6.2-6.5-11a6.5 6.5 0 0 1 13 0c0 4.8-6.5 11-6.5 11z" fill="currentColor"/><circle cx="12" cy="10" r="2.4" fill="#fff"/></svg>'
body = f'''<div class="cvx"><div class="cvx-photo"><img src="{photo}" alt="A young child playing with colourful wooden stacking toys" width="1412" height="1236"></div>
<div class="cvx-body"><img class="cvx-ic" src="{icon}" alt="GM Early Years App" width="76" height="76">
<p class="cvx-kick"><span class="cvx-for">For parents and carers</span><span class="cv-ver">Version {V}</span></p>
<h1 tabindex="-1">GM Early Years App</h1>
<p class="cvx-sub">A guide to signing in on your iPhone</p>
<ul class="cvx-pts">
<li><span class="t">{I1}</span>What you need</li>
<li><span class="t">{I2}</span>How to sign in</li>
<li><span class="t">{I3}</span>Support and contacts</li>
</ul>
<p class="cvx-fam">{PIN}<span>For families in</span><span class="tg">Bury</span><span class="tg">Rochdale</span><span class="tg">Stockport</span></p>
</div></div></div>'''
cv = cv[:i] + '<div class="cvx-glass" aria-hidden="true"></div>' + cv[i:j] + body + cv[k:]
# the old cover body is gone; the scroll div's closing tags: old content ended with </div></div></div> (v5, v5m) + scroll
assert cv.count('<div class="v5">') == 0
s = s[:a] + cv + s[b:]

# ---- styles (last in the page so they win)
CSS = '''
/* 5.02 new cover: Simple guide layout in clear glass */
#app#app #cover{position:relative}
#app#app#app#app #cover .scroll.v5c{display:flex;flex-direction:column;overflow:hidden;overflow:clip;padding:0!important;gap:0!important;background:none}
#app#app #cover .cv-band{flex:0 0 auto;min-height:66px}
#app#app #cover .cvx{flex:1 1 auto;display:flex;flex-direction:column;min-height:0}
#app#app #cover .cvx-photo{flex:1 1 auto;min-height:90px;position:relative;overflow:hidden;margin-bottom:-25px}
#app#app #cover .cvx-photo img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:30% 38%;display:block}
#app#app #cover .cvx-glass{position:absolute;left:0;right:0;bottom:0;height:calc(244px + var(--cvx-nav,94px));z-index:1;pointer-events:none;
 background:rgba(255,255,255,.62);-webkit-backdrop-filter:blur(24px) saturate(1.8);backdrop-filter:blur(24px) saturate(1.8);
 border:1px solid rgba(255,255,255,.95);border-bottom:0;border-radius:26px 26px 0 0;box-shadow:0 -10px 30px rgba(15,42,61,.10),inset 0 1px 0 #fff}
#app#app #cover .cvx-glass::before{content:"";position:absolute;inset:0;border-radius:inherit;
 background:radial-gradient(circle at 92% 8%,rgba(246,196,214,.45),transparent 45%),radial-gradient(circle at 5% 95%,rgba(176,224,242,.55),transparent 50%)}
#app#app #cover .cvx-body{flex:0 0 auto;height:244px;position:relative;z-index:2;padding:10px 20px 0}
#app#app #cover nav.bnav{z-index:2}
#app#app #cover .cvx-ic{position:absolute;right:20px;top:-46px;width:76px;height:76px;border-radius:20px;border:4px solid #fff;box-shadow:0 10px 22px rgba(31,58,71,.25);margin:0}
#app#app #cover .cvx-kick{display:flex;align-items:baseline;gap:10px;margin:0;padding:0 84px 0 0;white-space:nowrap}
#app#app #cover .cvx-for{font:700 16px 'Source Sans 3',system-ui,sans-serif;color:#a3124f}
#app#app #cover .cv-ver{font:600 13px 'Source Sans 3',system-ui,sans-serif;color:#5d6b70;white-space:nowrap;letter-spacing:0;text-transform:none}
#app#app #cover h1{font-family:Montserrat,sans-serif;font-weight:800;font-size:28px;line-height:1.12;color:#0f2a3d;margin:3px 0 0;outline:none}
#app#app #cover .cvx-sub{font-size:17px;line-height:1.3;color:#3d4d59;margin:2px 0 0}
#app#app #cover .cvx-pts{list-style:none;margin:8px 0 0;padding:2px 0;background:rgba(255,255,255,.9);border:1px solid rgba(15,42,61,.07);border-radius:18px;box-shadow:0 8px 24px rgba(15,42,61,.07),inset 0 1px 0 #fff}
#app#app #cover .cvx-pts li{display:flex;align-items:center;gap:11px;height:32px;margin:0;padding:0 10px;font:700 17px 'Source Sans 3',system-ui,sans-serif;color:#0f2a3d;white-space:nowrap}
#app#app #cover .cvx-pts li::before{display:none}
#app#app #cover .cvx-pts li+li{border-top:1px solid rgba(15,42,61,.07)}
#app#app #cover .cvx-pts .t{flex:0 0 auto;width:28px;height:28px;border-radius:8px;display:grid;place-items:center;background:linear-gradient(#c8246a,#a3124f);box-shadow:0 3px 8px rgba(163,18,79,.28),inset 0 1px 0 rgba(255,255,255,.3)}
#app#app #cover .cvx-fam{display:flex;align-items:center;gap:6px;margin:7px 0 0;font-size:15px;color:#3d4d59;white-space:nowrap}
#app#app #cover .cvx-fam svg{color:#c8102e;flex:0 0 auto}
#app#app #cover .cvx-fam .tg{font-size:14px;font-weight:700;color:#2d5161;padding:3px 9px;border-radius:8px;background:rgba(45,81,97,.08)}
@media (max-height:600px){
 #app#app #cover .cvx-glass{height:calc(222px + var(--cvx-nav,72px))}
 #app#app #cover .cvx-body{height:222px;padding-top:6px}
 #app#app #cover h1{font-size:26px}
 #app#app #cover .cvx-pts{margin-top:6px}
 #app#app #cover .cvx-pts li{height:28px}
 #app#app #cover .cvx-pts .t{width:26px;height:26px}
 #app#app #cover .cvx-fam{margin-top:6px}
 #app#app #cover .cvx-ic{right:16px;top:-36px;width:64px;height:64px;border-radius:17px}
}
@media (max-width:359px){
 #app#app #cover .cvx-body{padding-left:14px;padding-right:14px}
 #app#app #cover .cvx-kick{padding-right:76px;gap:6px}
 #app#app #cover .cvx-for{font-size:14px}
 #app#app #cover .cv-ver{font-size:12px}
 #app#app #cover h1{font-size:23px}
 #app#app #cover .cvx-pts li{font-size:16px}
 #app#app #cover .cvx-fam{gap:4px;font-size:13px}
 #app#app #cover .cvx-fam .tg{font-size:13px;padding:2px 6px}
}
@media (prefers-color-scheme:dark){
 #app#app #cover .cvx-glass{background:rgba(21,42,55,.66);border-color:rgba(255,255,255,.10);box-shadow:0 -10px 30px rgba(0,0,0,.35),inset 0 1px 0 rgba(255,255,255,.08)}
 #app#app #cover .cvx-glass::before{background:radial-gradient(circle at 92% 8%,rgba(163,18,79,.22),transparent 45%),radial-gradient(circle at 5% 95%,rgba(26,134,171,.25),transparent 50%)}
 #app#app #cover .cvx-ic{border-color:#1b2f3d}
 #app#app #cover .cvx-for{color:#ff9ec4}
 #app#app #cover .cv-ver{color:#9fb0bb}
 #app#app #cover h1{color:#eef3f8}
 #app#app #cover .cvx-sub,#app#app #cover .cvx-fam{color:#c3d0da}
 #app#app #cover .cvx-pts{background:rgba(16,32,44,.85);border-color:rgba(255,255,255,.08);box-shadow:0 8px 24px rgba(0,0,0,.3)}
 #app#app #cover .cvx-pts li{color:#eef3f8}
 #app#app #cover .cvx-pts li+li{border-top-color:rgba(255,255,255,.08)}
 #app#app #cover .cvx-fam svg{color:#ff6b7f}
 #app#app #cover .cvx-fam .tg{color:#d6e4ec;background:rgba(255,255,255,.09)}
}
'''
last = s.rindex('</style>')
s = s[:last] + CSS + s[last:]

# ---- the glass panel starts exactly where the cover text starts, whatever the height of the button area
JSX = """<script>(function(){var c=document.getElementById('cover');if(!c)return;var s=c.querySelector('.scroll');
function fit(){var a=c.getBoundingClientRect(),b=s.getBoundingClientRect();if(!a.height)return;c.style.setProperty('--cvx-nav',Math.round(a.bottom-b.bottom)+'px');}
window.addEventListener('resize',fit);window.addEventListener('pageshow',fit);window.addEventListener('load',fit);
if(window.ResizeObserver)new ResizeObserver(fit).observe(s);fit();})();</script>"""
assert s.count('</body>') == 1
s = s.replace('</body>', JSX + '</body>')

# ---- glass colour behind Safari's status bar (was NHS blue)
rep('<meta name="theme-color" content="#0f4c8a"/>',
    '<meta name="theme-color" content="#e6f3fa" media="(prefers-color-scheme: light)"/><meta name="theme-color" content="#0b1a24" media="(prefers-color-scheme: dark)"/>')

# ---- version (document control etc.)
n = s.count('Version 5.01'); assert n >= 1
s = s.replace('Version 5.01', 'Version ' + V)
s = s.replace('?v=5.01', '?v=' + V)
open(dst, 'w', encoding='utf-8').write(s)
print('written', dst, len(s), 'version mentions', s.count('Version ' + V))

# ---- document control and a revision history row (as 5.01 did)
s = open(dst, encoding='utf-8').read()
def rep2(x, y):
    global s
    assert s.count(x) == 1, (x[:80], s.count(x)); s = s.replace(x, y)
rep2('5.01 (iPhone edition)', V + ' (iPhone edition)')
rep2('<li><div class="li cmp rv5"><span class="rv5-v">5.01</span>',
     '<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">9 Dec 2026</span>'
     '<span class="rv5-p">New cover without the gap above the header; more room so no cover text is cut off</span></span></div></li>'
     '<li><div class="li cmp rv5"><span class="rv5-v">5.02</span><span class="tx"><span class="de rv5-d">9 Dec 2026</span>'
     '<span class="rv5-p">New cover: large photo, one clear glass panel with the title and the three parts of the guide</span></span></div></li>'
     '<li><div class="li cmp rv5"><span class="rv5-v">5.01</span>')
open(dst, 'w', encoding='utf-8').write(s)
print('doc control and revision row updated')
