#!/usr/bin/env python3
"""Mock-up from the mock-up before it. **Check your NHS login: the three additions David agreed from the table**
(the table: read from the mock-up and from the NHS login website on 23 Dec 2026; David: "Create a mock-up with the new
ideas implemented").

Why. NHS login's sign-in page shows a box about cookies on a first visit, which the video does not show. And a carer
whom NHS login already knows never sees some of the steps: still signed in, Open NHS login goes straight to Your NHS
account; on an iPhone NHS login already trusts, no security code is asked for. "Does it show this screen?" then read as
a failure although nothing was wrong.

`#cnl-doc` only:
- step 1's instruction has the tip "See a box about cookies? [Accept all cookies] closes it." (a task's `n:`);
- steps 1 and 2: the first choice after No is **It shows Your NHS account** (`TSQ` row whose third item is `toN`, here
  `to4`): `tsPanel()` draws it as `a.wr7.ok7` (a tick before its name, a soft green band); tapping it (`tsOn(p,to)`)
  marks the steps it passes as done, closes the list and goes on to step N+1 (Your details). It opens no page.
- the list of choices is fitted to the room down to the bar, not to the height of the video: on the iPhone SE step 2's
  four choices keep their second lines.
The guide: Search reads the new words (scripts/search_words.py).

Check: scripts/check_check_nhs_683.py URL   (must fail on the mock-up before)
Writes preview/mockup-V.html and releases/GM_Early_Years_App_iPhone_vV.html. The trial and live are untouched.
usage: python3 scripts/make683.py releases/GM_Early_Years_App_iPhone_v6.82.html"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from search_words import entries
OLD, V = '6.82', '6.83'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:110], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)
out = src
c = get(out, 'cnl-doc')

# 1. step 1: the box about cookies
c = rep(c, "tasks:[{s:0, t:'Tap [Open NHS login]. It opens in Safari.', arr:",
        "tasks:[{s:0, t:'Tap [Open NHS login]. It opens in Safari.', n:'See a box about cookies? [Accept all cookies] closes it.', arr:")

# 2. steps 1 and 2: NHS login already knows this carer
c = rep(c, """  rows:[['I don’t have an NHS login yet','You have never set one up.','s4-setup'],""",
        """  rows:[['It shows Your NHS account','You are already signed in. Tap to go on to step 5.','to4'],
        ['I don’t have an NHS login yet','You have never set one up.','s4-setup'],""")
c = rep(c, """  rows:[['I’ve forgotten my password','You are not sure of your password. You can reset it.','s4-pw'],
        ['NHS login shows an error','You typed both, but it won’t let you in.','s4-cannot'],
        ['None of these','NHS login Support can help.','s5-2']]},""",
        """  rows:[['It shows Your NHS account','NHS login already trusts this iPhone. Tap to go on to step 5.','to4'],
        ['I’ve forgotten my password','You are not sure of your password. You can reset it.','s4-pw'],
        ['NHS login shows an error','You typed both, but it won’t let you in.','s4-cannot'],
        ['None of these','NHS login Support can help.','s5-2']]},""")
c = rep(c, """  T.rows.map(function(r){ return '<a class="wr7" tabindex="-1" href="'+GUIDE+'#'+r[2]+'"><b>'+esc(r[0])+'</b><small>'+esc(r[1])+'</small>'+svg('<path d="M9 5l7 7-7 7"/>')+'</a>'; }).join('')+'</div></div>'; }""",
        """  T.rows.map(function(r){ var to=/^to(\\d+)$/.exec(r[2]);   /* a choice that is good news: it goes on to a later step, and opens no page */
   if(to) return '<a class="wr7 ok7" tabindex="-1" href="#" role="button" data-p="'+p+'" data-to="'+to[1]+'"><b><i class="ok7-t" aria-hidden="true">'+svg(TICK)+'</i>'+esc(r[0])+'</b><small>'+esc(r[1])+'</small>'+svg('<path d="M9 5l7 7-7 7"/>')+'</a>';
   return '<a class="wr7" tabindex="-1" href="'+GUIDE+'#'+r[2]+'"><b>'+esc(r[0])+'</b><small>'+esc(r[1])+'</small>'+svg('<path d="M9 5l7 7-7 7"/>')+'</a>'; }).join('')+'</div></div>'; }""")
c = rep(c, "function tsNo(p){ var x=cur(); if(!TS||x.k!=='vd'||x.p!==p||!ASK7()) return;",
        """function tsOn(p,to){ var x=cur(); if(!TS||x.k!=='vd'||x.p!==p||!(to>p&&to<NP)) return; unlockAll();   /* NHS login already knows this carer: the steps passed are done; on to a later step */
 for(var q=p;q<to;q++) S.res[q]=S.res[q].map(function(){return 'ok'}); S.wh=-1; S.play=true; go(bi('ti',to),0,true); kick(); }
function tsNo(p){ var x=cur(); if(!TS||x.k!=='vd'||x.p!==p||!ASK7()) return;""")
c = rep(c, "  if(a.classList.contains('sign')&&a.closest('.ag-e')){ e.preventDefault(); e.stopPropagation();   /* the end's way forward */",
        "  if(a.classList.contains('ok7')){ e.preventDefault(); e.stopPropagation(); tsOn(+a.getAttribute('data-p'),+a.getAttribute('data-to')); return; }\n"
        "  if(a.classList.contains('sign')&&a.closest('.ag-e')){ e.preventDefault(); e.stopPropagation();   /* the end's way forward */")
c = rep(c, '</head>', """<style>/* a choice that is good news (It shows Your NHS account): a tick before its name, a soft green band */
.wr7.ok7{background:linear-gradient(90deg,rgba(54,200,145,.2),rgba(54,200,145,.07))}
.wr7.ok7 b{color:#9BEBC6}
.wr7.ok7 svg{color:#9BEBC6}
.ok7-t{display:inline-block;vertical-align:-3px;width:20px;height:20px;margin-right:7px;border-radius:50%;background:#36C891;box-shadow:inset 0 1px 0 rgba(255,255,255,.35),0 1px 3px rgba(0,0,0,.25)}
.wr7.ok7 .ok7-t svg{position:static;display:block;width:12px;height:12px;margin:4px;color:#06281B;stroke-width:3.4;opacity:1}
.wr7.ok7:active{background:rgba(54,200,145,.28)}
html[data-skin="pro"] .wr7.ok7{background:linear-gradient(90deg,#E3F6EC,#F4FBF7)}
html[data-skin="pro"] .wr7.ok7 b,html[data-skin="pro"] .wr7.ok7 svg{color:#0E6B45}
html[data-skin="pro"] .ok7-t{background:#17A56B;box-shadow:inset 0 1px 0 rgba(255,255,255,.4),0 1px 3px rgba(14,107,69,.3)}
html[data-skin="pro"] .wr7.ok7 .ok7-t svg{color:#fff}
html[data-skin="pro"] .wr7.ok7:active{background:#D5F0E2}
</style>
</head>""")
assert 'var TICK=' in c
# 3. the list of choices is fitted to the room down to the bar (it was fitted to the height of the video, which on the
#    iPhone SE left four choices without their second lines although there was room for them)
c = rep(c, "['t1','t2','t3'].forEach(function(c7){ if(P.wh.offsetHeight>P.vd.offsetHeight) P.wh.classList.add(c7); }); }",
        "var op7=P.vd.offsetParent, av7=Math.max(P.vd.offsetHeight,$('#tp').getBoundingClientRect().top-(op7?op7.getBoundingClientRect().top:0)-P.vd.offsetTop-12);\n"
        "   ['t1','t2','t3'].forEach(function(c7){ if(P.wh.offsetHeight>av7) P.wh.classList.add(c7); }); }")
out = put(out, 'cnl-doc', c)

# Search reads the new words
PRESW = entries(out)
a = out.index('  var PRESW=['); b = out.index(';\n', a)
was = json.loads(out[a + len('  var PRESW='):b].replace('<\\/', '</'))
assert [e['id'] for e in was] == [e['id'] for e in PRESW]
out = out[:a] + '  var PRESW=' + json.dumps(PRESW, ensure_ascii=False).replace('</', '<\\/') + out[b:]
t = [e for e in PRESW if e['id'] == 'step-a'][0]['text']
assert 'It shows Your NHS account' in t and 'box about cookies' in t, t[:500]

# the version, and its row in the revision history
rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[:2] == ['6.82', '6.81'], rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">6·82</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">23 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6·82): Check your NHS login, the additions agreed from the table. Step 1 has a tip for '
       'NHS login’s box about cookies. Steps 1 and 2 have a first choice after No, It shows Your NHS account, for a carer '
       'who is already signed in or whose iPhone NHS login trusts: it goes on to step 5</span></span></div></li>')
out = out[:a] + ROW + out[a:]
n = out.count(OLD); out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace('6·82', OLD)
for o in ('preview/mockup-%s.html' % V, 'releases/GM_Early_Years_App_iPhone_v%s.html' % V):
    open(o, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
