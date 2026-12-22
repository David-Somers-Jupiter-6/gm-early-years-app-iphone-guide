#!/usr/bin/env python3
"""6.70 mock-up (from mock-up 6.69). David's screenshots from his own iPhone: on steps 3 and 4 the
"Watch step n again" box dropped down, hid the step line, and on step 4 covered the last line of the instructions.
His iPhone 11 is set to Display Zoom, so the guide is 375 wide on it (about 375x676 in Safari), not 414; and Safari
breaks the instructions onto more lines than Chromium does. There is no room under the instructions on his phone.
So the button no longer depends on that room. Only `#hsi-doc` changes:
1. "Watch again" sits on the video, near the bottom of the phone picture, just above the Bigger tab
   (`button.wa7` in each step's `.phn`, shown under `html.done6`). The same place on every step and every iPhone.
   It never touches the instructions, the step line or the bar.
2. The button of 6.68/6.69 in `#pg` (`.wa6`) and its `html.walow` fallback are switched off.
Check: scripts/check_demo_670.py URL   (414x715, 414x848 and David's own 375x676)
Writes preview/mockup-6.70.html and releases/GM_Early_Years_App_iPhone_v6.70.html. Trial (6.62) and live (6.22) untouched.
usage: python3 scripts/make670.py releases/GM_Early_Years_App_iPhone_v6.69.html"""
import json, re, sys
OLD, V = '6.69', '6.70'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)

CSS = """<style>/* 6.70 mock-up: Watch again sits on the video, above the Bigger tab: the same place on every step and every iPhone */
.wa6{display:none!important}
.wa7{position:absolute;left:6%;right:6%;bottom:32px;z-index:4;display:flex;align-items:center;justify-content:center;gap:8px;min-height:44px;padding:4px 10px;border:0;border-radius:22px;
 background:#fff;color:#0E6185;font:800 15px/1.1 Montserrat,sans-serif;white-space:nowrap;box-shadow:0 8px 22px rgba(8,24,36,.4),inset 0 0 0 1.5px rgba(14,97,133,.35);
 opacity:0;visibility:hidden;transform:translateY(6px);transition:opacity .25s,transform .25s,visibility 0s .25s;-webkit-tap-highlight-color:transparent;cursor:pointer}
html.done6 .wa7{opacity:1;visibility:inherit;transform:none;transition:opacity .25s,transform .25s}   /* inherit, not visible: only the step being shown has its button */
.wa7:active{background:#EEF4F8}
.wa7 .op-i{flex:none;display:grid;place-items:center;width:24px;height:24px;border-radius:50%;background:rgba(14,97,133,.12);box-shadow:none}
.wa7 .op-i svg{position:static;opacity:1;width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
html.kb .wa7:focus-visible{outline:3px solid #FFD84D;outline-offset:3px}
</style>"""

d = get(src, 'hsi-doc')
d = rep(d, "'<button type=\"button\" class=\"vpl\" aria-label=\"Play the video\">'+svg('<path d=\"M7.5 4.8v14.4L19 12z\"/>')+'</button></div></div>';",
        "'<button type=\"button\" class=\"vpl\" aria-label=\"Play the video\">'+svg('<path d=\"M7.5 4.8v14.4L19 12z\"/>')+'</button>'+\n"
        "  '<button type=\"button\" class=\"wa7\" tabindex=\"-1\" aria-label=\"Watch step '+(p+1)+' again\"><span class=\"op-i\">'+svg(REPLAY)+'</span><span>Watch again</span></button></div></div>';   /* 6.70 */")
d = rep(d, "vpl:$('.vpl',el),", "vpl:$('.vpl',el),wa7:$('.wa7',el),")
d = rep(d, " var v=e.target.closest('.vpl'); if(v){ setPlay(true); kick(); return; }",
        " var w7=e.target.closest('.wa7'); if(w7){ unlockAll(); watchAgain(); return; }   /* 6.70 */\n"
        " var v=e.target.closest('.vpl'); if(v){ setPlay(true); kick(); return; }")
d = rep(d, " if(R6._d6!==dn6){ R6._d6=dn6; R6.classList.toggle('done6',dn6);\n"
           "  if(dn6){ var Z6=PS[p], lo6=0, bg6=Z6.phn.querySelector('.bgb'); Z6.rows.forEach(function(r){ lo6=Math.max(lo6,r.li.getBoundingClientRect().bottom); });   /* 6.69: is there room above the step line? */\n"
           "   if(bg6) lo6=Math.max(lo6,bg6.getBoundingClientRect().bottom); R6.classList.toggle('walow',PGE.getBoundingClientRect().top-9-44<lo6+4); } }",
        " if(R6._d6!==dn6){ R6._d6=dn6; R6.classList.toggle('done6',dn6); PS.forEach(function(Z,k){ Z.wa7.tabIndex=dn6&&k===p?0:-1; }); }   /* 6.70: the button is on the video */")
d = rep(d, "html.walow.done6 #tp #pg>.pg-t{visibility:hidden!important}   /* 6.69: the step line stays, unless the button has to sit over it */", "")
d = rep(d, '</head>', CSS + '</head>')
out = put(src, 'hsi-doc', d)

rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[:2] == ['6.69', '6.68'], rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">6·69</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">22 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6·69): in How to sign in, Watch again sits on the video, in the same place on every step</span></span></div></li>')
out = out[:a] + ROW + out[a:]
n = out.count(OLD); out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace('6·69', OLD)
for o in ('preview/mockup-%s.html' % V, 'releases/GM_Early_Years_App_iPhone_v%s.html' % V):
    open(o, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
