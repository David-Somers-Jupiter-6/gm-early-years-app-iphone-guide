"""6.37 mock-up (from the 6.36 mock-up). David, 20 Dec 2026, with a new recording of installing the App: go straight to
the Search page as it was once he had moved the suggestions along (Runway: AI Image & Video); type the search and search;
"we don't want the CBeebies video to be running. Just leave a static picture"; install, Allow both notification questions,
the sign-in page; and end on the last time he leaves the App, "so it then displays just App Store, Messages and the
GM Early Years app … make the focus what I'm doing rather than where it's going to go … professional, polished, and easy
to follow".

How to install the App (`#ins-doc`) gets four new videos, clips/g-inst2-1 … 4, made from that recording by
scripts/assets/install2/build_install_clips.py in How to sign in's style (836 x 1808, 9:41, gold box, white hand). Each
clip is timed to its words, so every tap comes just after the line that asks for it has been typed. New words:
  1 Open the App Store   Find the App Store · Tap the App Store · Wait a moment         This is the App Store.
  2 Search for the App   Tap Search, then the search box · Type gm early years app, then search · Look for GM Early Years
                         (There may be an advert above it, as here.)                    This is the GM Early Years App in the results.
  3 Download the App     Tap Get (See a cloud instead? Tap the cloud, as here.) · Wait · the button says Open
                                                                                        The GM Early Years App is now installed.
  4 Open the App         Tap Open · Allow twice                                         This is the GM Early Years App sign-in page.
                         Go back to your Home Screen                                    The App is on your Home Screen, called Early Years.
                         Question: Can you see Early Years on your Home Screen?
The old videos g-inst-1 … 4 stay in clips/ (Classic's pages inst … inst-7-tip and the /v5/ archive use them).
Writes preview/mockup-6.37.html and releases/GM_Early_Years_App_iPhone_v6.37.html. Trial stays 6.35, live 6.22.
usage: python3 scripts/make637.py releases/GM_Early_Years_App_iPhone_v6.36.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
OLD, V = '6.36', '6.37'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


def get(i):
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); return json.loads(s[a:s.index('</script>', a)])


def put(i, h):
    global s
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); b = s.index('</script>', a)
    s = s[:a] + json.dumps(h, ensure_ascii=False).replace('</', '<\\/') + s[b:]


def between(t, a, b, new):
    assert t.count(a) == 1, a[:60]
    i = t.index(a); j = t.index(b, i)
    return t[:i] + new + t[j:]


rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 0, k; s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
for d_id in re.findall(r'<script type="application/json" id="([a-z]+-doc)">', s):
    d = get(d_id)
    if f' · {OLD} · ' not in d and f"'{OLD}'" not in d and f'mock-up {OLD} · ' not in d: continue
    d = d.replace(f' · {OLD} · ', f' · {V} · ').replace(f'mock-up {OLD} · ', f'mock-up {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d); put(d_id, d)

# ------------------------------------------------------------------ the install steps: new videos, times and words
TOT = json.load(open(ROOT / 'scripts/assets/install2/timings.json'))
T = {str(n): round(TOT[str(n)]["total"], 2) for n in (1, 2, 3, 4)}
PARTS = r"""var PARTS=[
 {title:'Open the App Store', h:'Open App Store', g:'store', vid:'g-inst2-1', total:%(1)s,
  tasks:[{s:0,    t:'Find the [App Store] on your Home Screen.', n:'It’s a blue square with a white letter A.'},
         {s:4.0,  t:'Tap the [App Store].'},
         {s:5.6,  t:'Wait a moment for it to open.', arr:{t:'This is the [App Store].', ic:'store', at:7.3}}],
  qs:[{q:'Is the App Store open on your iPhone?',
   o:[{t:'Yes, it’s open',r:'yes'},{t:'No, it isn’t',r:'no'},WATCH],
   r:{yes:{k:'ok',h:'Good',p:'Next, you’ll search for the App.',b:[['carry']]},
      no:{k:'wn',h:'Can’t find the App Store?',p:'Swipe down in the middle of your Home Screen, type App Store, then tap it.',b:[['again','Change answer'],['carry']]}}}]},
 {title:'Search for the App', h:'Find the App', g:'store', vid:'g-inst2-2', total:%(2)s,
  tasks:[{s:0,    t:'Tap [Search] at the bottom, then tap the [search box] at the top.'},
         {s:4.6,  t:'Type [gm early years app], then tap [search] on the keyboard.'},
         {s:13.6, t:'Look for [GM Early Years] in the results.', n:'There may be an advert above it, as here.',
          arr:{t:'This is the [GM Early Years App] in the results.', ic:'app', at:17.0}}],
  qs:[{q:'Can you see GM Early Years in the results?',
   o:[{t:'Yes, I can see it',r:'yes'},{t:'No, I can’t',r:'no'},WATCH],
   r:{yes:{k:'ok',h:'Good',p:'Next, you’ll download it.',b:[['carry']]},
      no:{k:'wn',h:'Not in the results?',p:'Check the spelling, gm early years app, then tap search again.',b:[['again','Change answer'],['carry']]}}}]},
 {title:'Download the App', h:'Get the App', g:'store', vid:'g-inst2-3', total:%(3)s,
  tasks:[{s:0,    t:'Next to [GM Early Years], tap [Get].', n:'See a cloud instead? Tap the cloud, as here.'},
         {s:4.0,  t:'Wait while the App [downloads].', n:'You may need Face ID or your Apple ID password.'},
         {s:7.4,  t:'When it’s ready, the button says [Open].', arr:{t:'The [GM Early Years App] is now installed.', ic:'app', at:9.6}}],
  qs:[{q:'Does the button next to GM Early Years say Open?',
   o:[{t:'Yes, it says Open',r:'yes'},{t:'No, it doesn’t',r:'no'},WATCH],
   r:{yes:{k:'ok',h:'Good',p:'The App is installed. Next, you’ll open it.',b:[['carry']]},
      no:{k:'wn',h:'Still downloading?',p:'Give it a little longer. Downloads need an internet connection.',b:[['link','Get help',GUIDE+'#s5-gmdp'],['again','Change answer'],['carry']]}}}]},
 {title:'Open the App', g:'app', vid:'g-inst2-4', total:%(4)s,
  tasks:[{s:0,    t:'Tap [Open].'},
         {s:2.6,  t:'When the App asks about notifications, tap [Allow].', n:'It asks twice. Tap Allow both times.',
          arr:{t:'This is the [GM Early Years App sign-in page].', ic:'app', at:9.8}},
         {s:11.3, t:'Go back to your [Home Screen].', n:'Swipe up from the bottom, or press the Home button.',
          arr:{t:'The App is on your Home Screen, called [Early Years].', ic:'app', at:15.0}}],
  qs:[{q:'Can you see Early Years on your Home Screen?',
   o:[{t:'Yes, I can see it',r:'yes'},{t:'No, I can’t',r:'no'},WATCH],
   r:{yes:{k:'ok',h:'Well done',p:'The App is installed and ready. Next, you can sign in.',b:[['carry']]},
      no:{k:'wn',h:'Can’t see it?',p:'Swipe down in the middle of your Home Screen and type Early Years.',b:[['link','Get help',GUIDE+'#s5-gmdp'],['again','Change answer'],['carry']]}}}]}
];
""" % T
c = get('ins-doc')
assert c.count("vid:'g-inst-") == 4
c = between(c, 'var PARTS=[', '/* 6.13: the introduction', PARTS)
assert "vid:'g-inst-" not in c and c.count("vid:'g-inst2-") == 4
put('ins-doc', c)
for n in (1, 2, 3, 4):
    assert (ROOT / f'clips/g-inst2-{n}.mp4').exists() and (ROOT / f'clips/g-inst2-{n}.jpg').exists(), n

# ------------------------------------------------------------------ revision history
a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.36</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">20 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6.36): How to install the App has four new videos from a new recording, in the same '
       'style as How to sign in, and ends on the Home Screen with the App on it</span></span></div></li>')
s = s[:a] + ROW + s[a:]
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB', T)
