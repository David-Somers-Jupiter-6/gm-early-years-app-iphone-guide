#!/usr/bin/env python3
"""Mock-up from the mock-up before it. **Check your NHS login in How to sign in's new design** (David: "use the new
format and design where it's not separate pages ... so that it looks in keeping with the other one").

`#cnl-doc` was a copy of How to sign in as it was in the summer of the 6.3x versions: a page per step that pushed in,
then a separate question page. It is now made again from today's `#hsi-doc`, so the two are one design:
- one page: the phone stays where it is, the words change, the title rolls;
- it always runs the troubleshooter's way (it is a check): at the end of each step the box says "Your turn" and asks,
  and waits; No opens one plain list (`TSQ`), each row a help page; Watch again and Watch slowly are in the box;
- step 1's box carries the button that opens the NHS login website (`TSQ[0].lk` -> `a.lk7`, in place of the line
  "Do step 1 on your iPhone."). Before, the button sat under the instruction and the video waited for Next.
  A step with a button may tighten its box (`k3`) and, only where there is still no room, leave out Watch slowly (`k4`);
- the questions are short enough for the box: "Does it show this screen?", "Did your security code work?",
  "Are your details right?";
- the place is kept for this visit only (sessionStorage), as in How to sign in; come to again after it was finished,
  it starts at its first screen.
The six videos, their instructions and tips are not changed.

The guide: Check your NHS login's end (`fin`) goes back to the page you came from; the lasting copy of its old answers
is removed; Search reads its new words (scripts/search_words.py).

Check: scripts/check_check_nhs_681.py URL   (must fail on the mock-up before)
Writes preview/mockup-V.html and releases/GM_Early_Years_App_iPhone_vV.html. The trial and live are untouched.
usage: python3 scripts/make681.py releases/GM_Early_Years_App_iPhone_v6.80.html"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from search_words import entries
OLD, V = '6.80', '6.81'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:110], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)
def between(s, a, b):
    i = s.index(a); j = s.index(b, i); return i, j
out = src
old = get(out, 'cnl-doc')          # for its own words: the six steps
c = get(out, 'hsi-doc')            # today's design

# ---------------------------------------------------------------------------------------------------------------------
# 1. its own names
# ---------------------------------------------------------------------------------------------------------------------
c = rep(c, '<title>How to sign in · mock-up 5.47 · GM Early Years App iPhone guide</title>', '<title>Check your NHS login · %s · GM Early Years App iPhone guide</title>' % OLD)
c = rep(c, "var VERSION='5.47';", "var VERSION='%s';" % OLD)
c = rep(c, "         app:{n:'GM Early Years App',a:['#EE5A92','238,90,146','214,46,108']}};",
        "         app:{n:'GM Early Years App',a:['#EE5A92','238,90,146','214,46,108']},\n         det:{n:'Your details',a:['#3CC08A','60,192,138','22,138,92']}};")
c = rep(c, "var KEY='gmey-how-to-sign-in';", "var KEY='gmey-check-nhs-login';")
c = rep(c, "function tell(m){ m.hsi=1;", "function tell(m){ m.cnl=1;")
c = rep(c, "var m=e.data||{}; if(!m.hsi) return;", "var m=e.data||{}; if(!m.cnl) return;")

# ---------------------------------------------------------------------------------------------------------------------
# 2. the six steps (as they are), and what the box asks after each
# ---------------------------------------------------------------------------------------------------------------------
i, j = between(old, 'var PARTS=[', '\n];'); parts = old[i:j + 3]
assert parts.count("vid:'g-nhs-") == 6
parts = rep(parts, " lk:['Open NHS login','https://settings.login.nhs.uk/'],", '')   # the button is in the box now
i, j = between(c, 'var PARTS=[', '\n];'); c = c[:i] + parts + c[j + 3:]
TSQ = """var TSQ=[
 {q:'Does it show this screen?', p:'Open NHS login should open this page in Safari.', lk:['Open NHS login','https://settings.login.nhs.uk/'],
  rows:[['I don’t have an NHS login yet','You have never set one up.','s4-setup'],
        ['None of these','NHS login Support can help.','s5-2']]},
 {q:'Does it show this screen?', p:'It is usually the email address or the password.',
  rows:[['I’ve forgotten my password','You are not sure of your password. You can reset it.','s4-pw'],
        ['NHS login shows an error','You typed both, but it won’t let you in.','s4-cannot'],
        ['None of these','NHS login Support can help.','s5-2']]},
 {q:'Did your security code work?', p:'NHS login sends the code by text to your mobile.',
  rows:[['No code arrived','You waited, but no text with a code came.','s4-code'],
        ['My mobile number has changed','Your number has changed, or you no longer have that phone.','s4-mobile'],
        ['None of these','NHS login Support can help.','s5-2']]},
 {q:'Does it show this screen?', p:'NHS login checks your details, then opens this page.',
  rows:[['Still need help?','NHS login Support can help. Tell them it was the step after the security code.','s5-2']]},
 {q:'Are your details right?', p:'Your App account must have the same name and NHS number.',
  rows:[['My name has changed','NHS login shows an old name.','s4-name'],
        ['They are different in the App','Your Health Visiting team can update your App account.','s4-problems']]},
 {q:'Are your details right?', p:'You can change them on the Contact details page.',
  rows:[['My mobile number has changed','Your number has changed, or you no longer have that phone.','s4-mobile'],
        ['I can’t open that email','You no longer use, or cannot open, that email address.','s4-email']]}
];
"""
i, j = between(c, 'var TSQ=[', '\n];'); c = c[:i] + TSQ.rstrip('\n') + c[j + 3:]
for pid in re.findall(r"'(s[45]-[a-z0-9-]+)'\]", TSQ): assert re.search(r'<section class="screen[^"]*" id="%s"' % pid, out), pid

# step 1: the button that opens NHS login, in the box
c = rep(c, """  '<div class="q7"><p class="q7a">Do step&nbsp;'+(p+1)+' on your iPhone.</p><p class="q7b">'+esc(T.q)+'</p>'+""",
        """  '<div class="q7">'+(T.lk?'<a class="lk7" tabindex="-1" href="'+esc(T.lk[1])+'" target="_blank" rel="noopener">'+svg(EXT)+'<span>'+esc(T.lk[0])+'</span></a>':'<p class="q7a">Do step&nbsp;'+(p+1)+' on your iPhone.</p>')+'<p class="q7b">'+esc(T.q)+'</p>'+""")
c = rep(c, "yn:$$('.a7',el),", "yn:$$('.a7,.lk7',el),")
c = rep(c, " P.in6.classList.remove('k1','k2'); if(TS&&!P.phn.classList.contains('big')){ var av=P.vd.offsetHeight; if(P.in6.offsetHeight>av) P.in6.classList.add('k1'); if(P.in6.offsetHeight>av) P.in6.classList.add('k2'); } }",
        " P.in6.classList.remove('k1','k2','k3','k4'); if(TS&&!P.phn.classList.contains('big')){ var av=P.vd.offsetHeight; ['k1','k2','k3','k4'].forEach(function(k7){ if(P.in6.offsetHeight>av) P.in6.classList.add(k7); }); } }   /* k3, k4: a step whose box has a button */")
c = rep(c, '</head>', """<style>/* Check your NHS login: the button in step 1's box that opens the NHS login website in Safari */
.lk7{display:flex;align-items:center;justify-content:center;gap:6px;min-height:46px;margin:0 0 11px;padding:6px 8px;box-sizing:border-box;border-radius:13px;background:#005EB8;color:#fff;font:700 16px/1.15 "Source Sans 3",system-ui,sans-serif;text-align:center;text-decoration:none;box-shadow:0 3px 10px rgba(0,40,90,.32);-webkit-tap-highlight-color:transparent}
.lk7:active{background:#004A93}
.lk7 svg{flex:none;width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
html.kb .lk7:focus-visible{outline:3px solid #FFD84D;outline-offset:2px}
.in6.o76.k3 .yt7{padding-top:7px;padding-bottom:6px}
html.ts7 .in6.o76.k3 .q7{padding-top:8px;padding-bottom:9px}
.in6.o76.k3 .q7b,.in6.o76.k3 .lk7{margin-bottom:7px}
.in6.o76.k3 .lk7{min-height:44px}
.in6.o76.k4 .rs7{display:none}
</style>
</head>""")

# ---------------------------------------------------------------------------------------------------------------------
# 3. its own words: the first screen, the last screen
# ---------------------------------------------------------------------------------------------------------------------
i, j = between(c, "var PRE={h:'How to sign in'", 'var PICO=')
c = c[:i] + """var PRE={h:'Check NHS login',s:'3 things to know',go:'When you’re ready, tap <b>Next</b> to start.',goPlain:'When you’re ready, tap Next to start.',
 pts:[['phone','Sign in to [NHS login] on its own website, then check your details.'],
      ['auto','Each step moves on by itself. Tap [Pause] if you need more time.'],
      ['key','Have ready: your NHS login [email and password]. They’re the same as for the App.']],
 ptsT:['ask','There are [6 short steps]. After each one, we ask if it worked.'],
 sub:{back:'Welcome back',res:'All 6 steps'}};
var AGT={ready:{h:'Your NHS login works',p:'Well done. You’ve checked your details too.'}};   /* every step answered Yes */
""" + c[j:]
i, j = between(c, "var AG={k:'You’re ready to sign in'", '/* ===================== icons')
c = c[:i] + """var AG={k:'Check your NHS login',h:'Check NHS login',p:'Sign in to NHS login on its own website, then check your details.',
 between:function(n,t){return 'Step '+n+' done. Next: '+t+'.'},
 back:{h:'Check NHS login',p:function(n,t){return 'You got to Step '+n+': '+t+'.'}},
 res:{ready:{h:'Your NHS login works',p:'Well done. You’ve checked your details too.'},
      issue:{h:'Let’s sort this out',p:'Tap Get help next to the step that didn’t work.'},
      todo:{h:'Nearly there',p:'Tap Answer next to any step you skipped.'}},
 sign:['Done',GUIDE+'#s4-nhs'], help:['Get help',GUIDE+'#s4-nhs']};


""" + c[j:]
c = rep(c, """'">Still can’t sign in? Get help'+svg(ARR)+'</a></div>'+""", """'">Something not right? Get help'+svg(ARR)+'</a></div>'+""")

# ---------------------------------------------------------------------------------------------------------------------
# 4. it always asks (it is a check); come to again after it was finished: its first screen
# ---------------------------------------------------------------------------------------------------------------------
c = rep(c, " var sv=REC?null:load();\n", " setMode(true);   /* Check your NHS login always asks after each step */\n var sv=REC?null:load();\n")
c = rep(c, "  if(m.ts!=null&&setMode(!!m.ts)){ modeStart(); return; }",
        "  if(m.act==='start'&&cur().k==='end'){ fresh(); return; }   /* finished before: the first screen again */")
out = put(out, 'cnl-doc', c)

# ---------------------------------------------------------------------------------------------------------------------
# 5. the guide: its end goes back to where you came from; old lasting answers are removed
# ---------------------------------------------------------------------------------------------------------------------
out = rep(out, "  else if(m.act==='close'){ close(); gmBack(from&&from!=='step-a'&&d.getElementById(from)?from:'s4-nhs'); }",
          "  else if(m.act==='close'||m.act==='fin'){ close(); gmBack(from&&from!=='step-a'&&d.getElementById(from)?from:'s4-nhs'); }")
out = rep(out, " if(location.hash==='#step-a') setTimeout(open,0);\n})();",
          " try{ localStorage.removeItem('gmey-check-nhs-login'); }catch(e){}   /* its place is kept for this visit only now */\n if(location.hash==='#step-a') setTimeout(open,0);\n})();")
out = rep(out, "  try{ sessionStorage.removeItem('gmey-stages'); sessionStorage.removeItem('gmey-how-to-sign-in'); }catch(e){}",
          "  try{ sessionStorage.removeItem('gmey-stages'); sessionStorage.removeItem('gmey-how-to-sign-in'); sessionStorage.removeItem('gmey-check-nhs-login'); }catch(e){}")

# Search reads the new words
PRESW = entries(out)
a = out.index('  var PRESW=['); b = out.index(';\n', a)
was = json.loads(out[a + len('  var PRESW='):b].replace('<\\/', '</'))
assert [e['id'] for e in was] == [e['id'] for e in PRESW]
out = out[:a] + '  var PRESW=' + json.dumps(PRESW, ensure_ascii=False).replace('</', '<\\/') + out[b:]
t = [e for e in PRESW if e['id'] == 'step-a'][0]['text']
assert 'Are your details right?' in t and 'I can’t open that email' in t and 'Can you see the Log in' not in t, t[:400]

# ---------------------------------------------------------------------------------------------------------------------
# the version, and its row in the revision history
# ---------------------------------------------------------------------------------------------------------------------
rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[:2] == ['6.80', '6.79'], rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">6·80</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">23 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6·80): Check your NHS login in How to sign in’s new design. One page: the phone stays, '
       'the words change. After each step the box asks if it worked and waits; No shows one plain list. '
       'The button that opens NHS login is in step 1’s box</span></span></div></li>')
out = out[:a] + ROW + out[a:]
n = out.count(OLD); out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace('6·80', OLD)
for o in ('preview/mockup-%s.html' % V, 'releases/GM_Early_Years_App_iPhone_v%s.html' % V):
    open(o, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
