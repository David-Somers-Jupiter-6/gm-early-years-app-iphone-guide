#!/usr/bin/env python3
"""6.54 mock-up (from mock-up 6.53). How to sign in, Check your NHS login, How to install the App
(`#hsi-doc`, `#cnl-doc`, `#ins-doc`).

David, 21 Dec 2026 (question 3 of 5): yes, show Skip on a question that is waiting for an answer.
While `html.q-ask` (6.52: a visible question whose options are still waiting), the bar's Next button (`#nn`) reads
**Skip** (`html.q-skip`, its `<span>` text swapped; `aria-label` "Skip this question") and, in the Professional look,
is drawn as a quiet outlined button like Back, so the answers are the main thing to tap. Once answered it is Next again.
What a skip does is NOT changed: the guide already left a skipped step unanswered ("Nearly there. Tap Answer next to
any step you skipped." on the results). Only the label is new. One style block and one script per doc.
Writes preview/mockup-6.54.html and releases/GM_Early_Years_App_iPhone_v6.54.html. Trial (6.43) and live (6.22) untouched.
usage: python3 scripts/make654.py releases/GM_Early_Years_App_iPhone_v6.53.html"""
import json, re, sys
OLD, V = '6.53', '6.54'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:70], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(i):
    m = re.search(PAT % i, src, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)
CSS = r'''<style>/* 6.54 mock-up: Next reads Skip while a question waits */
html[data-skin="pro"].q-skip #nv #nn{background:#fff!important;color:#0E6185!important;box-shadow:inset 0 0 0 1.5px rgba(14,97,133,.45),0 2px 6px rgba(15,42,61,.10)!important}
html[data-skin="pro"].q-skip #nv #nn svg path{stroke:#0E6185!important}
html.q-skip #nv #nn .nf{display:none}
</style>'''
JS = r'''<script>/* 6.54 mock-up: Next reads Skip while a question waits (html.q-ask, set by the 6.52 script) */
(function(){ var R=document.documentElement;
 function tick(){ var nn=document.getElementById('nn'), sp=nn&&nn.querySelector('span');
  if(sp){ var ask=R.classList.contains('q-ask'), t=sp.textContent;
   if(ask&&t==='Next'){ sp.textContent='Skip'; nn.setAttribute('aria-label','Skip this question'); R.classList.add('q-skip'); }
   else if(!ask&&R.classList.contains('q-skip')){ if(sp.textContent==='Skip') sp.textContent='Next'; nn.removeAttribute('aria-label'); R.classList.remove('q-skip'); } }
  requestAnimationFrame(tick); }
 requestAnimationFrame(tick); })();</script>'''
out = src
for d_id in ('hsi-doc', 'cnl-doc', 'ins-doc'):
    d = get(d_id)
    d = rep(d, '</head>', CSS + '</head>'); d = rep(d, '</body>', JS + '</body>')
    d = d.replace("VERSION='%s'" % OLD, "VERSION='%s'" % V)
    out = put(out, d_id, d)
out = rep(out, 'Mock-up (from 6.51): Bigger and Smaller on the bottom edge of the step videos, with the Back, Pause and Next bar kept; “Tap your answer” on the questions',
          'Mock-up (from 6.53): on a question that is waiting for an answer, Next reads Skip')
n = out.count(OLD); out = out.replace(OLD, V)
open('preview/mockup-%s.html' % V, 'w', encoding='utf-8').write(out)
open('releases/GM_Early_Years_App_iPhone_v%s.html' % V, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
