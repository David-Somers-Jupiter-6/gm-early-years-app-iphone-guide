#!/usr/bin/env python3
"""7.03 TRIAL (David, 29 Dec 2026: "Make 702 the trial ... have a look at that as a bug. So you can fix that when you add it
to the trial. That'll be 7.03"). Mock-up 7.02 with one fix. Not a milestone.

THE FAULT (David): on How can we help?, choose Your Health Visiting team, go Back before doing anything there, then choose
it again: nothing happens. Another choice still works; come back from that one and it is dead too. All three.

THE CAUSE: a choice made inside a presentation reaches the guide as a message, and the guide went to the page by changing
the address (`location.hash='#s5-hv'`); the page is shown by whatever hears the address change. Every time a page is shown,
`show()` rewrites the address to name it (`history.replaceState`). Where that rewrite is not allowed (the guide opened as a
file inside an app, as David opened mock-up 7.02 from the chat; any sandboxed viewer) it failed silently, so after Back the
address still named the page you had left. Choosing that page again set the address to what it already was: no change, no
event, nothing shown. On the website in Safari the rewrite works, which is why it never showed there. The fault is as old
as How can we help? (5.61); the trial 6.92 and live 6.22 have it too in such a viewer.

THE FIX (the guide's navigation script and the thirteen places that set the address; no presentation is touched):
1. `show()`: the address always names the page that is showing. If the rewrite fails, the address is set the plain way.
2. `window.gmGo(id)`: go to a page from a script. By its address, as before, where that changes it (so everything that
   listens for the address hears it, in the same order as before); straight to the page where the address already names
   it or cannot change. A tap is never lost to an address that did not change.
3. The thirteen `location.hash='#…'` moves (the Welcome's and the menus' choices, Contents from inside a presentation,
   How to sign in's and the other step guides' links, Before you sign in's end, Home) use `gmGo`.
On the website nothing behaves differently: the rewrite works there, so 1 never runs, and 2 takes its first path.

AS A TRIAL: the mock-up rows 6.93 to 7.02 of the revision history become one row; Search reads the presentations' words
again (scripts/search_words.py -> PRESW), as every trial build does.
Writes preview/index.html and releases/GM_Early_Years_App_iPhone_v7.03.html. The live guide (index.html) stays at 6.22.
usage: python3 scripts/make703.py preview/mockup-7.02.html
check: python3 scripts/check_choose_again_703.py URL   (must fail on 7.02)"""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from search_words import entries
OLD, V = '7.02', '7.03'
ROOT = pathlib.Path(__file__).resolve().parent.parent
out = open(sys.argv[1], encoding='utf-8').read()


def rep(a, b, n=1):
    global out
    assert out.count(a) == n, (a[:90], out.count(a), n)
    out = out.replace(a, b)


# the presentations are not touched: remember them, and compare at the end
DOCS = re.findall(r'<script type="application/json" id="([a-z]+-doc)">(.*?)</script>', out, re.S)

# ---------------------------------------------------------------- 1. the address always names the page that is showing
rep("""    try{ history.replaceState(null,'','#'+s.id); }catch(e){}
""", """    try{ history.replaceState(null,'','#'+s.id); }catch(e){}
    /* 7.03: the address must always name the page that is showing. A viewer that cannot rewrite the address (the guide opened
       as a file inside an app, a sandboxed page) left it naming the page you had just come back from; choosing that page again
       then changed nothing, and the tap did nothing. Where the rewrite fails, the address is set the plain way. */
    if(location.hash!=='#'+s.id){ try{ location.hash='#'+s.id; }catch(e){} window.scrollTo(0,0); if(se) se.scrollTop=0; }
""")

# ---------------------------------------------------------------- 2. gmGo: go to a page from a script
rep("""  window.gmBack=function(fallbackId){ goBack(fallbackId); };
""", """  window.gmBack=function(fallbackId){ goBack(fallbackId); };
  /* 7.03: go to a page from a script (a choice made inside a presentation). By its address where that changes it, so that
     everything that listens for the address hears it, as before; straight to the page where the address already names it
     but the page is not showing, or cannot change. A tap is never lost to an address that did not change. */
  window.gmGo=function(id){ var s=screenFor(id); if(!s) return false; if(s===cur) return true;
    var h='#'+s.id; if(location.hash!==h){ try{ location.hash=h; }catch(e){} if(location.hash===h) return true; }
    window.gmDir='fwd'; trail.push(s.id); show(s); return true; };
""")

# ---------------------------------------------------------------- 3. the thirteen moves by address use it
n0 = len(re.findall(r"location\.hash\s*=(?!=)", re.sub(r'<script type="application/json" id="[a-z]+-doc">.*?</script>', '', out, flags=re.S)))
assert n0 == 13 + 2, n0     # the thirteen, and the two inside show() and gmGo
rep("else if(m.act==='close'){ close(); if(location.hash==='#s3') location.hash='#bys'; }", "else if(m.act==='close'){ close(); if(location.hash==='#s3') gmGo('bys'); }")
rep("else if(m.act==='go'){ close(); if(!gmBackTo(m.id)) location.hash='#'+m.id; }   /* 7.02 */", "else if(m.act==='go'){ close(); if(!gmBackTo(m.id)) gmGo(m.id); }   /* 7.02 */")
rep("else if(m.act==='go'){ close(); if(location.hash!=='#'+m.id) location.hash='#'+m.id; }", "else if(m.act==='go'){ close(); gmGo(m.id); }", 2)        # How to sign in; Find your team
rep("function fin(ts){ if(ts){ if(!gmBackTo('signin')) location.hash='#signin'; return; }", "function fin(ts){ if(ts){ if(!gmBackTo('signin')) gmGo('signin'); return; }")
rep("if(m.act==='go'&&/^(bys|s3|s4|s5|s5-hv|search)$/.test(m.id||'')){ location.hash='#'+m.id; return; }", "if(m.act==='go'&&/^(bys|s3|s4|s5|s5-hv|search)$/.test(m.id||'')){ gmGo(m.id); return; }")   # the Welcome: How can we help?
rep("if(!mine) return;\n  location.hash='#cover'; });", "if(!mine) return;\n  gmGo('cover'); });")
rep("if(m.id==='hsi'){ var hb=d.getElementById('hsi-begin'); location.hash='#s3'; if(hb) hb.click(); }", "if(m.id==='hsi'){ var hb=d.getElementById('hsi-begin'); gmGo('s3'); if(hb) hb.click(); }")
rep("        else location.hash='#'+m.id; }\n", "        else gmGo(m.id); }\n")                                             # the menus made from choose.html
rep("else if(o.next) location.hash='#'+o.next; else leaveBy('.bnav .nav-next'); }", "else if(o.next) gmGo(o.next); else leaveBy('.bnav .nav-next'); }")
rep("if(m.act==='contents') location.hash='#contents';", "if(m.act==='contents') gmGo('contents');")
rep("else if(m.act==='go'){ trip=m.id; close(); if(location.hash!=='#'+m.id) location.hash='#'+m.id; }", "else if(m.act==='go'){ trip=m.id; close(); gmGo(m.id); }", 2)   # Check your NHS login; Install the App
guide = re.sub(r'<script type="application/json" id="[a-z]+-doc">.*?</script>', '', out, flags=re.S)
assert len(re.findall(r"location\.hash\s*=(?!=)", guide)) == 2, re.findall(r".{60}location\.hash\s*=(?!=).{30}", guide)
assert guide.count('gmGo(') == 13 and guide.count('window.gmGo=') == 1, guide.count('gmGo(')

# ---------------------------------------------------------------- Search: the words inside the presentations, made again
PRESW = entries(out)
for e in PRESW: assert re.search(r'<section class="screen[^"]*" id="%s"' % re.escape(e['id']), out), e['id']
a = out.index('  var PRESW=['); b = out.index(';\n', a)
old = json.loads(out[a + len('  var PRESW='):b].replace('<\\/', '</'))
assert [e['id'] for e in old] == [e['id'] for e in PRESW]
same_words = old == PRESW
out = out[:a] + '  var PRESW=' + json.dumps(PRESW, ensure_ascii=False).replace('</', '<\\/') + out[b:]

# ---------------------------------------------------------------- revision history: one row in place of the mock-up rows
MOCK = '7.02 7.00 6.99 6.96 6.95 6.94 6.93'.split()
rows = list(re.finditer(r'<li><div class="li cmp rv5"><span class="rv5-v">(?:%s)</span>.*?</li>' % '|'.join(re.escape(x) for x in MOCK), out)); assert len(rows) == len(MOCK), len(rows)
assert out[rows[0].start():rows[-1].end()] == ''.join(m.group(0) for m in rows)
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">29 Dec 2026</span>'
       '<span class="rv5-p">Trial, with mock-ups 6.93 to 7.02. In the Professional look nothing is highlighted with a box: what matters is in bold, and on '
       'How to sign in’s first screen and the Welcome each point starts with the thing to know, with the detail under it. How to sign in types each '
       'instruction first, then plays that part of the video. The Welcome has three parts, with A handy tip from See examples and a Skip the introduction box. '
       'Check your NHS login starts with the Open NHS login button. The call button on your Health Visiting team’s card is green with a white handset. '
       'A fourth look in Settings, Calm. Fixed: on How can we help?, a choice you had come back from could not be chosen again when the guide was opened '
       'as a file</span></span></div></li>')
out = out[:rows[0].start()] + '@@ROW@@' + out[rows[-1].end():]
n = len(re.findall(r'(?<![\d.])7\.02(?!\d)', out)); assert n == out.count(OLD), (n, out.count(OLD))
out = out.replace(OLD, V)
assert out.count('@@ROW@@') == 1; out = out.replace('@@ROW@@', ROW)
got = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out)[:3]; assert got == ['7.03', '6.92', '6.79'], got

# ---------------------------------------------------------------- the presentations are as they were, but for the version they show
NEW = re.findall(r'<script type="application/json" id="([a-z]+-doc)">(.*?)</script>', out, re.S)
assert [k for k, _ in NEW] == [k for k, _ in DOCS]
for (k, was), (_, now) in zip(DOCS, NEW): assert was.replace(OLD, V) == now, k

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', 'preview/index.html'):
    (ROOT / o).write_text(out, encoding='utf-8')
print('written', V, n, 'version strings', f'{len(out.encode())/1e6:.2f} MB', len(PRESW), 'search entries', '(the same words as 7.02)' if same_words else '(words changed)')
