#!/usr/bin/env python3
"""6.56 mock-up (from mock-up 6.55). Check your NHS login (`#cnl-doc`) only.

David, 21 Dec 2026: yes, give Check your NHS login the same "Trust this device is not always shown" wording as
How to sign in got in 6.55. Words only; same videos, same six steps.
  step 3 (Security code): question "Can you see the Trust this device page?" -> "Did your security code work?"
          (Yes, it worked / No, it didn't); reply "Next, NHS login may ask you to trust this device.";
          the screen line -> "NHS login may now ask you to [Trust this device]." and the picture's title "You may see this".
  step 4 (Trust this device): the first instruction gets the tip "Not asked to trust this device? That's fine. Tap Next."
          Its question ("Can you see the Your NHS account page?") was already right either way.
Writes preview/mockup-6.56.html and releases/GM_Early_Years_App_iPhone_v6.56.html. Trial (6.43) and live (6.22) untouched.
usage: python3 scripts/make656.py releases/GM_Early_Years_App_iPhone_v6.55.html"""
import json, re, sys
OLD, V = '6.55', '6.56'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:70], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(i):
    m = re.search(PAT % i, src, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)
d = get('cnl-doc')
d = rep(d, "arr:{t:'This is the NHS login page, [Trust this device].', ic:'nhs', at:16.0}", "arr:{t:'NHS login may now ask you to [Trust this device].', ic:'nhs', at:16.0}")
d = rep(d, """qs:[{q:'Can you see the Trust this device page?',
   o:[{t:'Yes, I can see it',r:'yes'},{t:'No, I can’t',r:'no'},WATCH],
   r:{yes:{k:'ok',h:'Good',p:'Next, you’ll trust this device.',b:[['carry']]},""",
        """qs:[{q:'Did your security code work?',
   o:[{t:'Yes, it worked',r:'yes'},{t:'No, it didn’t',r:'no'},WATCH],
   r:{yes:{k:'ok',h:'Good',p:'Next, NHS login may ask you to trust this device.',b:[['carry']]},""")
d = rep(d, "{s:0,   t:'Tap [Yes, trust this device], then tap [Continue].'},\n         {s:4.2, t:'Wait while NHS login",
        "{s:0,   t:'Tap [Yes, trust this device], then tap [Continue].', n:'Not asked to trust this device? That’s fine. Tap Next.'},\n         {s:4.2, t:'Wait while NHS login")
d = rep(d, 'var QSNAMES={', 'var QSNAMES={"NHS login may now ask you to [Trust this device].": "You may see this", ')
out = put(src, 'cnl-doc', d)
out = rep(out, 'Mock-up (from 6.55): How to sign in has seven steps; Trust this device is a step of its own, and the guide says it is not always shown',
          'Mock-up (from 6.55): Check your NHS login also says that Trust this device is not always shown')
n = out.count(OLD); out = out.replace(OLD, V)
open('preview/mockup-%s.html' % V, 'w', encoding='utf-8').write(out)
open('releases/GM_Early_Years_App_iPhone_v%s.html' % V, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
