#!/usr/bin/env python3
"""6.59 mock-up (from mock-up 6.58). Check your NHS login (`#cnl-doc`), step 1 only.

David sent a real recording of the tap on Open NHS login (21 Dec 2026) and asked for all the suggested changes.
1. Step 1 uses `g-nhs-1e` (`scripts/assets/nhscheck/build_nhs1e.py RECORDING`): the opening 2.35 s are now his
   recording of the guide's question screen in Safari (gold box and hand added), not the built picture of g-nhs-1d.
   Same length (8.83 s), so no timing changes.
2. The instruction is plainer: "Next, you'll tap [Open NHS login]. It opens in Safari."
   (was "On the next screen, tap [Open NHS login]. It opens in Safari.")
The Open NHS login button stays on the question screen (advice given to David; he asked for the suggested changes).
Writes preview/mockup-6.59.html and releases/GM_Early_Years_App_iPhone_v6.59.html. Trial (6.43) and live (6.22) untouched.
usage: python3 scripts/make659.py releases/GM_Early_Years_App_iPhone_v6.58.html"""
import json, os, re, subprocess, sys
OLD, V = '6.58', '6.59'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:70], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(i):
    m = re.search(PAT % i, src, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)
for ext in ('.mp4', '.jpg', '-end.jpg'): assert os.path.exists('clips/g-nhs-1e' + ext), ext
T = round(float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'clips/g-nhs-1e.mp4'], capture_output=True, text=True, check=True).stdout), 2)
d = get('cnl-doc')
d = rep(d, "vid:'g-nhs-1d', total:8.83,", "vid:'g-nhs-1e', total:%s," % T)
d = rep(d, "t:'On the next screen, tap [Open NHS login]. It opens in Safari.'", "t:'Next, you’ll tap [Open NHS login]. It opens in Safari.'")
out = put(src, 'cnl-doc', d)
out = rep(out, 'Mock-up (from 6.58): Check your NHS login, step 1: the video shows the Open NHS login button being tapped',
          'Mock-up (from 6.58): Check your NHS login, step 1: the video opens with a real recording of Open NHS login being tapped')
n = out.count(OLD); out = out.replace(OLD, V)
open('preview/mockup-%s.html' % V, 'w', encoding='utf-8').write(out)
open('releases/GM_Early_Years_App_iPhone_v%s.html' % V, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', T, 's', round(len(out.encode()) / 1e6, 2), 'MB')
