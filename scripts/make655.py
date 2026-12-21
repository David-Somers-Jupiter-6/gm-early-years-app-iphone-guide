#!/usr/bin/env python3
"""6.55 mock-up (from mock-up 6.54). How to sign in (`#hsi-doc`) has SEVEN steps.

David, 21 Dec 2026 (question 4 of 5): split step 4. "Trust this device is not always shown."
Old step 4 (Security code, 24.4 s, four instructions over two screens) becomes
  step 4  Enter the security code  `g-sign2-4a` = g-sign2-4 from 0 to 16.45 s (three instructions; ends, clear, on Trust this device)
  step 5  Trust this device        `g-sign2-4b` = g-sign2-4 from 16.0 s to the end (one instruction; ends on Send Code)
Because NHS login does not always ask to trust the device:
  * step 4's question no longer asks about the next screen: "Did your security code work?"; its picture is titled
    "You may see this" (QSNAMES), and its reply says NHS login *may* ask;
  * step 5's instruction has the tip "Not asked to trust this device? That's fine. Tap Next.", and its question is the
    old one ("Can you see the Send Code button?"), which is right whether or not the page was shown.
App code is step 6, You are signed in step 7. Step 5 (App code) is NOT split: all on one screen, and a question in the
middle would interrupt the carer while a code is on its way.
"6 short steps"/"All six steps" -> seven in `#hsi-doc`; `#sig-doc` (Let's sign in) -> 7. Pages shared with the Classic look
(which still has the six fixed step pages) lose the number: Contents "Short video steps", the How-it-works card
"Short steps, each with a video." The whole-sign-in video and the Classic pages are not changed.
Saved progress from a six-step visit is ignored by load() (`res.length===NP`), so nobody resumes at the wrong step.
Clips, posters and -end.jpg stills are cut here with ffmpeg from clips/g-sign2-4.mp4 (kept for trial and live).
Writes preview/mockup-6.55.html and releases/GM_Early_Years_App_iPhone_v6.55.html. Trial (6.43) and live (6.22) untouched.
usage: python3 scripts/make655.py releases/GM_Early_Years_App_iPhone_v6.54.html"""
import json, os, re, subprocess, sys
OLD, V = '6.54', '6.55'
CUT_A, START_B, FULL = 16.45, 16.0, 24.4
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:70], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(i):
    m = re.search(PAT % i, src, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)
def ff(*a): subprocess.run(['ffmpeg', '-loglevel', 'error', '-y'] + list(a), check=True)
def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True, check=True).stdout)
ENC = ['-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', '26', '-pix_fmt', 'yuv420p', '-r', '30', '-movflags', '+faststart']
S = 'clips/g-sign2-4.mp4'
if not os.path.exists('clips/g-sign2-4a.mp4'): ff('-i', S, '-t', str(CUT_A), *ENC, 'clips/g-sign2-4a.mp4')
if not os.path.exists('clips/g-sign2-4b.mp4'): ff('-ss', str(START_B), '-i', S, *ENC, 'clips/g-sign2-4b.mp4')
for n in ('g-sign2-4a', 'g-sign2-4b'):
    m = 'clips/%s.mp4' % n
    if not os.path.exists('clips/%s.jpg' % n): ff('-i', m, '-frames:v', '1', '-q:v', '3', 'clips/%s.jpg' % n)
    if not os.path.exists('clips/%s-end.jpg' % n): ff('-sseof', '-0.2', '-i', m, '-frames:v', '1', '-vf', 'scale=418:-2', '-q:v', '3', 'clips/%s-end.jpg' % n)
TA, TB = round(dur('clips/g-sign2-4a.mp4'), 2), round(dur('clips/g-sign2-4b.mp4'), 2)
print('clips', TA, TB)

d = get('hsi-doc')
old = """ {title:'Enter the security code', h:'Security code', g:'nhs', vid:'g-sign2-4', total:24.4,
  tasks:[{s:0,   t:'Wait for a [text] with your security code.'},
         {s:5.0, t:'Tap the [Security code] box, then tap the code shown above the keyboard.'},
         {s:11.2,t:'Tap [✓] above the keyboard, then tap [Continue].', arr:{t:'This is the NHS login page, [Trust this device].', ic:'nhs', at:16.7}},
         {s:16.2,t:'Tap [Yes, trust this device], then tap [Continue].', arr:{t:'This is the GM Early Years App, with [Send Code].', ic:'app', at:23.1}}],
  qs:[{q:'Can you see the Send Code button?',
   o:[{t:'Yes, I can see it',r:'yes'},{t:'No, I can’t',r:'no'},WATCH],
   r:{yes:{k:'ok',h:'Good',p:'Next, you’ll enter your App code.',b:[['carry']]},
      no:{k:'wn',h:'What happened?',b:[['link','No code arrived',GUIDE+'#s4-code'],['link','My mobile number has changed',GUIDE+'#s4-mobile'],['again','Change answer'],['carry']]}}}]},
"""
new = """ {title:'Enter the security code', h:'Security code', g:'nhs', vid:'g-sign2-4a', total:%s,
  tasks:[{s:0,   t:'Wait for a [text] with your security code.'},
         {s:5.0, t:'Tap the [Security code] box, then tap the code shown above the keyboard.'},
         {s:11.2,t:'Tap [✓] above the keyboard, then tap [Continue].', arr:{t:'NHS login may now ask you to [Trust this device].', ic:'nhs', at:15.9}}],
  qs:[{q:'Did your security code work?',
   o:[{t:'Yes, it worked',r:'yes'},{t:'No, it didn’t',r:'no'},WATCH],
   r:{yes:{k:'ok',h:'Good',p:'Next, NHS login may ask you to trust this device.',b:[['carry']]},
      no:{k:'wn',h:'What happened?',b:[['link','No code arrived',GUIDE+'#s4-code'],['link','My mobile number has changed',GUIDE+'#s4-mobile'],['again','Change answer'],['carry']]}}}]},
 {title:'Trust this device', g:'nhs', vid:'g-sign2-4b', total:%s,
  tasks:[{s:0,   t:'Tap [Yes, trust this device], then tap [Continue].', n:'Not asked to trust this device? That’s fine. Tap Next.', arr:{t:'This is the GM Early Years App, with [Send Code].', ic:'app', at:%s}}],
  qs:[{q:'Can you see the Send Code button?',
   o:[{t:'Yes, I can see it',r:'yes'},{t:'No, I can’t',r:'no'},WATCH],
   r:{yes:{k:'ok',h:'Good',p:'Next, you’ll enter your App code.',b:[['carry']]},
      no:{k:'wn',h:'What happened?',b:[['link','It won’t move on',GUIDE+'#s5-2'],['link','Something else',GUIDE+'#s4-help'],['again','Change answer'],['carry']]}}}]},
""" % (TA, TB, round(23.1 - START_B, 1))
d = rep(d, old, new)
d = rep(d, 'There are [6 short steps]. Each one has a short video.', 'There are [7 short steps]. Each one has a short video.')
d = rep(d, 'Well done. All six steps worked.', 'Well done. All seven steps worked.')
# seven rows on the results screen: one more fitting level for the iPhone SE in Safari
d = rep(d, "AGE.el.classList.remove('tight','tighter','tightest','tightest2'); AGE.el.classList.add('res');", "AGE.el.classList.remove('tight','tighter','tightest','tightest2','tightest3'); AGE.el.classList.add('res');")
d = rep(d, "if(agNeed()>H) AGE.el.classList.add('tightest2');", "if(agNeed()>H) AGE.el.classList.add('tightest2'); if(agNeed()>H) AGE.el.classList.add('tightest3');   /* 6.55: seven steps */")
d = rep(d, '</head>', """<style>/* 6.55: results with seven steps on the smallest iPhone */
#ag.tightest3 .ag-h{font-size:19px;margin:0!important}
#ag.tightest3 .ag-p{font-size:15.5px;line-height:1.2}
#ag.tightest3 .ag-l{margin-top:4px;gap:1px}
#ag.tightest3 .ag-i{min-height:35px!important;padding-top:0!important;padding-bottom:0!important}
#ag.tightest3 .ag-n,#ag.tightest3 .ag-n>*{width:28px!important;height:28px!important}
#ag.tightest3 .ag-e .go{height:44px!important;min-height:0!important}
#ag.tightest3 .ag-t{font-size:15.5px;line-height:1.08}
#ag.tightest3 .ag-n{width:28px;height:28px}
#ag.tightest3 .ag-i .pill{height:32px;min-height:0;position:relative}
#ag.tightest3 .ag-i .pill::after{content:'';position:absolute;inset:-6px 0}
#ag.tightest3 .ag-b{margin-top:4px}
</style></head>""")
d = rep(d, 'var QSNAMES={', 'var QSNAMES={"NHS login may now ask you to [Trust this device].": "You may see this", ')
out = put(src, 'hsi-doc', d)
s = get('sig-doc')
s = rep(s, '6 short steps. Watch each one, then do the same.', '7 short steps. Watch each one, then do the same.')
s = rep(s, 'All 6 steps done. Tap to watch them again.', 'All 7 steps done. Tap to watch them again.')
out = put(out, 'sig-doc', s)
out = rep(out, '<span class="de">Six short video steps</span>', '<span class="de">Short video steps</span>')
out = rep(out, 'Six short steps, each with a video.', 'Short steps, each with a video.')
out = rep(out, 'Mock-up (from 6.54): on a question that is waiting for an answer, Next reads Skip',
          'Mock-up (from 6.54): How to sign in has seven steps; Trust this device is a step of its own, and the guide says it is not always shown')
n = out.count(OLD); out = out.replace(OLD, V)
open('preview/mockup-%s.html' % V, 'w', encoding='utf-8').write(out)
open('releases/GM_Early_Years_App_iPhone_v%s.html' % V, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
