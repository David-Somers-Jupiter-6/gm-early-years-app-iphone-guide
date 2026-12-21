#!/usr/bin/env python3
"""6.69 mock-up (from mock-up 6.68). David, 21 Dec 2026: "Watch step n again" must not sit over the step line
(the line above the small bars, "Step 1 of 7 · Open your Activation Link"), and that line must not go missing on the
next page. Things stay in the same place on every page.
Only `#hsi-doc` changes:
1. The step line shows all the time: before a step (the card), while it plays, and after it.
2. "Watch step n again" sits just above that line, in the gap under the phone (`.wa6`: `bottom:calc(100% + 9px)` of `#pg`).
   On an iPhone 11 the gap is 71 px and the button is 44 px.
3. Where there is no room for it there (smaller iPhones; the video made Bigger), it goes back to where it was in 6.68,
   over the line (`html.walow`, measured each time a step ends). Not yet looked at on those sizes.
Check: scripts/check_demo_669.py URL   (iPhone 11 sizes only)
Writes preview/mockup-6.69.html and releases/GM_Early_Years_App_iPhone_v6.69.html. Trial (6.62) and live (6.22) untouched.
usage: python3 scripts/make669.py releases/GM_Early_Years_App_iPhone_v6.68.html"""
import json, re, sys
OLD, V = '6.68', '6.69'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)

d = get(src, 'hsi-doc')
d = rep(d, "html.in6s #tp #pg>.pg-t,html.done6 #tp #pg>.pg-t{visibility:hidden!important}",
        "html.walow.done6 #tp #pg>.pg-t{visibility:hidden!important}   /* 6.69: the step line stays, unless the button has to sit over it */")
d = rep(d, ".wa6{position:absolute;left:0;right:0;bottom:14px;z-index:3;display:flex;align-items:center;justify-content:center;gap:9px;min-height:46px;",
        ".wa6{position:absolute;left:0;right:0;bottom:calc(100% + 9px);z-index:3;display:flex;align-items:center;justify-content:center;gap:9px;min-height:44px;")
d = rep(d, "html.done6 .wa6{opacity:1;visibility:visible;transition:opacity .25s}",
        "html.done6 .wa6{opacity:1;visibility:visible;transition:opacity .25s}\nhtml.walow .wa6{bottom:14px;min-height:46px}")
d = rep(d, " if(R6._d6!==dn6){ R6._d6=dn6; R6.classList.toggle('done6',dn6); }",
        " if(R6._d6!==dn6){ R6._d6=dn6; R6.classList.toggle('done6',dn6);\n"
        "  if(dn6){ var Z6=PS[p], lo6=0, bg6=Z6.phn.querySelector('.bgb'); Z6.rows.forEach(function(r){ lo6=Math.max(lo6,r.li.getBoundingClientRect().bottom); });   /* 6.69: is there room above the step line? */\n"
        "   if(bg6) lo6=Math.max(lo6,bg6.getBoundingClientRect().bottom); R6.classList.toggle('walow',PGE.getBoundingClientRect().top-9-44<lo6+4); } }")
out = put(src, 'hsi-doc', d)

# revision history: a row for the mock-up; earlier rows keep their numbers
rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[:2] == ['6.68', '6.65'], rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">6·68</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">21 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6·68): in How to sign in the step line always shows, and Watch again sits just above it</span></span></div></li>')
out = out[:a] + ROW + out[a:]
n = out.count(OLD); out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace('6·68', OLD)
for o in ('preview/mockup-%s.html' % V, 'releases/GM_Early_Years_App_iPhone_v%s.html' % V):
    open(o, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
