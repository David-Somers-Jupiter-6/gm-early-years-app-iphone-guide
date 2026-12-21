#!/usr/bin/env python3
"""6.57 mock-up (from mock-up 6.56). Check your NHS login (`#cnl-doc`) and How to install the App (`#ins-doc`).

David, 21 Dec 2026 (question 5 of 5): yes, every step video should end clear (no dimming, no gold box).
Six clips ended dimmed; `scripts/assets/end_clear.py clips` makes a copy of each that fades to a clean frame of the
same screen over its last 0.9 s (same length, so no timing changes):
  cnl: g-nhs-1 -> g-nhs-1c, g-nhs-5 -> g-nhs-5c, g-nhs-6 -> g-nhs-6c
  ins: g-inst2-2g -> g-inst2-2gc, g-inst2-3g -> g-inst2-3gc, g-inst2-4g -> g-inst2-4gc
The picture on each question is the video's last frame (`<vid>-end.jpg`), so those six pictures are now clear too.
Old clips kept (trial and earlier mock-ups use them). Run end_clear.py first.
Writes preview/mockup-6.57.html and releases/GM_Early_Years_App_iPhone_v6.57.html. Trial (6.43) and live (6.22) untouched.
usage: python3 scripts/make657.py releases/GM_Early_Years_App_iPhone_v6.56.html"""
import json, os, re, sys
OLD, V = '6.56', '6.57'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:70], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(i):
    m = re.search(PAT % i, src, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)
out = src
for doc, vids in (('cnl-doc', ('g-nhs-1', 'g-nhs-5', 'g-nhs-6')), ('ins-doc', ('g-inst2-2g', 'g-inst2-3g', 'g-inst2-4g'))):
    d = get(doc)
    for v in vids:
        for ext in ('.mp4', '.jpg', '-end.jpg'): assert os.path.exists('clips/%sc%s' % (v, ext)), (v, ext)
        d = rep(d, "vid:'%s'," % v, "vid:'%sc'," % v)
    out = put(out, doc, d)
out = rep(out, 'Mock-up (from 6.56): Check your NHS login also says that Trust this device is not always shown',
          'Mock-up (from 6.56): every step video ends clear, with no dimming and no gold box')
n = out.count(OLD); out = out.replace(OLD, V)
open('preview/mockup-%s.html' % V, 'w', encoding='utf-8').write(out)
open('releases/GM_Early_Years_App_iPhone_v%s.html' % V, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
