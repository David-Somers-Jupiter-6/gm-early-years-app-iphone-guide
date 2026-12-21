#!/usr/bin/env python3
"""6.58 mock-up (from mock-up 6.57). Check your NHS login (`#cnl-doc`), step 1 only.

David, 21 Dec 2026: yes, the video should show how to get to NHS login. Step 1 uses `g-nhs-1d`
(`scripts/assets/nhscheck/build_nhs1d.py`): it opens on the guide's own question screen, the gold box and the hand show
the Open NHS login button being tapped, then the login page loads as before (2.35 s longer, 8.83 s).
The instruction says where the button is: "On the next screen, tap [Open NHS login]. It opens in Safari."
The line naming the screen reached moves from 2.4 s to 4.75 s. Run build_nhs1d.py first.
Writes preview/mockup-6.58.html and releases/GM_Early_Years_App_iPhone_v6.58.html. Trial (6.43) and live (6.22) untouched.
usage: python3 scripts/make658.py releases/GM_Early_Years_App_iPhone_v6.57.html"""
import json, os, re, subprocess, sys
OLD, V = '6.57', '6.58'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:70], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(i):
    m = re.search(PAT % i, src, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)
for ext in ('.mp4', '.jpg', '-end.jpg'): assert os.path.exists('clips/g-nhs-1d' + ext), ext
T = round(float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'clips/g-nhs-1d.mp4'], capture_output=True, text=True, check=True).stdout), 2)
d = get('cnl-doc')
d = rep(d, """vid:'g-nhs-1c', total:6.5,
  tasks:[{s:0, t:'Open the [NHS login] website in Safari.', arr:{t:'This is the NHS login page, [Log in to your NHS account].', ic:'nhs', at:2.4}}],""",
        """vid:'g-nhs-1d', total:%s,
  tasks:[{s:0, t:'On the next screen, tap [Open NHS login]. It opens in Safari.', arr:{t:'This is the NHS login page, [Log in to your NHS account].', ic:'nhs', at:4.75}}],""" % T)
out = put(src, 'cnl-doc', d)
out = rep(out, 'Mock-up (from 6.57): every step video ends clear, with no dimming and no gold box',
          'Mock-up (from 6.57): Check your NHS login, step 1: the video shows the Open NHS login button being tapped')
n = out.count(OLD); out = out.replace(OLD, V)
open('preview/mockup-%s.html' % V, 'w', encoding='utf-8').write(out)
open('releases/GM_Early_Years_App_iPhone_v%s.html' % V, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', T, 's', round(len(out.encode()) / 1e6, 2), 'MB')
