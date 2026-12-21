#!/usr/bin/env python3
"""6.61 mock-up (from mock-up 6.60). Check your NHS login (`#cnl-doc`), step 1 only.

David, 21 Dec 2026: on step 1 a new reader is "kicked to the next screen before they even understand what they're
expected to do". Measured: the screen moved on by itself 9 s after it opened (video 6.5 s + 1.7 s hold).
A video screen whose instruction carries a button (`lk`) now **waits**: block `wt:true`; `vidTick` holds at `x.d-.05`
instead of calling next(); the line above the bar reads "No rush · Tap Next when you're ready" and Next gets the yellow
ring (`html.lkw`, same look as `html.cue`); the countdown tint on Next is hidden. Next then goes to the question.
Other steps are unchanged: they still move on to their question after the video (nothing to do on those screens).
Writes preview/mockup-6.61.html and releases/GM_Early_Years_App_iPhone_v6.61.html. Trial (6.43) and live (6.22) untouched.
usage: python3 scripts/make661.py releases/GM_Early_Years_App_iPhone_v6.60.html"""
import json, re, sys
OLD, V = '6.60', '6.61'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:70], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(i):
    m = re.search(PAT % i, src, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)
CSS = r'''<style>/* 6.61 mock-up: a video screen with a button waits for Next */
html.lkw #nn{outline:3px solid var(--hl);outline-offset:4px;animation:cueP 1.8s ease-in-out infinite}
html[data-skin="pro"].lkw #nn{outline-color:#E8A400}
html.lkw #nn .nf{display:none}
@media (prefers-reduced-motion:reduce){html.lkw #nn{animation:none}}
</style>'''
d = get('cnl-doc')
d = rep(d, "B.push({k:'vd',p:p,d:VL+P.total+HOLD});", "B.push({k:'vd',p:p,d:VL+P.total+HOLD,wt:P.tasks.some(function(X){return !!X.lk})});   /* 6.61: wt = wait for Next */")
d = rep(d, " S.t+=dt; dirty=true; if(S.t>=x.d) next(true); return true;\n}", " if(x.wt&&S.t+dt>=x.d-.05){ if(S.t<x.d-.05){S.t=x.d-.05;dirty=true} return true; }   /* 6.61: wait for Next */\n S.t+=dt; dirty=true; if(S.t>=x.d) next(true); return true;\n}")
d = rep(d, "else lab='<b>Step '+(p+1)+' of '+NP+'</b>'+esc(PARTS[p].title);",
        "else lab='<b>Step '+(p+1)+' of '+NP+'</b>'+esc(PARTS[p].title);  var lkw=x.k==='vd'&&!!x.wt&&t>=x.d-.06; if(lkw) lab='<b>No rush</b>Tap Next when you’re ready'; if(PGE._w!==lkw){ PGE._w=lkw; D.documentElement.classList.toggle('lkw',lkw); }   /* 6.61 */")
d = rep(d, '</head>', CSS + '</head>')
out = put(src, 'cnl-doc', d)
out = rep(out, 'Mock-up (from 6.60): Check your NHS login, step 1: the Open NHS login button is on the video screen, under its instruction',
          'Mock-up (from 6.60): Check your NHS login, step 1 waits for Next and no longer moves on by itself')
n = out.count(OLD); out = out.replace(OLD, V)
open('preview/mockup-%s.html' % V, 'w', encoding='utf-8').write(out)
open('releases/GM_Early_Years_App_iPhone_v%s.html' % V, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
