#!/usr/bin/env python3
"""6.60 mock-up (from mock-up 6.59). Check your NHS login (`#cnl-doc`), step 1 only.

David, 21 Dec 2026: in 6.58/6.59 the step 1 video showed a screen the carer had not reached yet, and the instruction
spoke of a button they could not see ("the user has no idea what you're talking about"). He was right.
So the **Open NHS login button is on the step 1 video screen**, directly under the instruction that asks for it:
  * a task may carry `lk:[label, url]`: drawn as `li.t-li > a.t-lk` after the instruction, the full width of the list;
  * step 1's instruction: "Tap [Open NHS login]. It opens in Safari." with that button;
  * the video goes back to `g-nhs-1c` (6.5 s): it shows what they will see, the NHS login page;
  * the button is no longer on the question screen (one button, in one place).
g-nhs-1d / g-nhs-1e (the openings that showed the question screen) are no longer used; files kept for 6.58 / 6.59.
Writes preview/mockup-6.60.html and releases/GM_Early_Years_App_iPhone_v6.60.html. Trial (6.43) and live (6.22) untouched.
usage: python3 scripts/make660.py releases/GM_Early_Years_App_iPhone_v6.59.html"""
import json, re, sys
OLD, V = '6.59', '6.60'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:70], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(i):
    m = re.search(PAT % i, src, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)
CSS = r'''<style>/* 6.60 mock-up: a button under an instruction (step 1: Open NHS login) */
.vd .tsk li.t-li{list-style:none;display:block;grid-column:1/-1;margin:12px 0 0;padding:0}
.t-lk{display:flex;align-items:center;justify-content:center;gap:8px;width:100%;min-height:50px;padding:9px 12px;box-sizing:border-box;border-radius:16px;background:#005EB8;color:#fff;font:700 17px/1.15 "Source Sans 3",system-ui,sans-serif;text-align:center;text-decoration:none;box-shadow:0 4px 14px rgba(0,40,90,.30);-webkit-tap-highlight-color:transparent}
.t-lk:active{background:#004A93}
.t-lk svg{flex:none;width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
html.kb .t-lk:focus-visible{outline:3px solid #FFD84D;outline-offset:3px}
</style>'''
d = get('cnl-doc')
d = rep(d, "'</span></p>':'')+'</div></li>';",
        "'</span></p>':'')+'</div></li>'+(X.lk?'<li class=\"t-li\"><a class=\"t-lk\" href=\"'+esc(X.lk[1])+'\" target=\"_blank\" rel=\"noopener\">'+svg(EXT)+'<span>'+esc(X.lk[0])+'</span></a></li>':'');")
d = rep(d, """vid:'g-nhs-1e', total:8.83,
  tasks:[{s:0, t:'Next, you’ll tap [Open NHS login]. It opens in Safari.', arr:{t:'This is the NHS login page, [Log in to your NHS account].', ic:'nhs', at:4.75}}],
  qs:[{q:'Can you see the Log in to your NHS account page?', lk:['Open NHS login','https://settings.login.nhs.uk/'],""",
        """vid:'g-nhs-1c', total:6.5,
  tasks:[{s:0, t:'Tap [Open NHS login]. It opens in Safari.', lk:['Open NHS login','https://settings.login.nhs.uk/'], arr:{t:'This is the NHS login page, [Log in to your NHS account].', ic:'nhs', at:2.4}}],
  qs:[{q:'Can you see the Log in to your NHS account page?',""")
d = rep(d, '</head>', CSS + '</head>')
out = put(src, 'cnl-doc', d)
out = rep(out, 'Mock-up (from 6.59): Check your NHS login, step 1: the video opens with a real recording of Open NHS login being tapped',
          'Mock-up (from 6.59): Check your NHS login, step 1: the Open NHS login button is on the video screen, under its instruction')
n = out.count(OLD); out = out.replace(OLD, V)
open('preview/mockup-%s.html' % V, 'w', encoding='utf-8').write(out)
open('releases/GM_Early_Years_App_iPhone_v%s.html' % V, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
