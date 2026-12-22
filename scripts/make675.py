#!/usr/bin/env python3
"""6.75 mock-up (from mock-up 6.74). David: "If you've already read the How to sign in section, if you try to navigate to
that section again, it doesn't go to the How to sign in, 3 things to know."
Found: after the last screen had been reached, coming to How to sign in again showed the last screen again
("That's how to sign in"), in the same visit and after the guide had been closed. The guide sent the message `show`,
which the presentation does not know, and at start-up a saved place of `end` opened the last screen.
Fix (one change):
- `#hsi-doc`: `fresh()` = forget the saved place and go to the opening (3 things to know); message `{hsi:1,act:'fresh'}`
  calls it; at start-up a saved place of `end` is forgotten, so the opening shows.
- the guide: a finished How to sign in is opened with `fresh` (was `show`).
Not changed: left part-way, it still carries on where you were (same visit) or shows Account sign in with Start again /
Carry on (after the guide was closed). The Done tick on Let's sign in (`gmey-stages`) is not touched.
Check: scripts/check_reopen_675.py URL   (must fail on 6.74)
Writes preview/mockup-6.75.html and releases/GM_Early_Years_App_iPhone_v6.75.html. The trial (6.71) and live (6.22) untouched.
usage: python3 scripts/make675.py releases/GM_Early_Years_App_iPhone_v6.74.html"""
import json, re, sys
OLD, V = '6.74', '6.75'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)

d = get(src, 'hsi-doc')
d = rep(d, "function cont(){ var b=resumeAt(), r7=S.resume;",
        "function fresh(){ var x=cur(); if(x.k==='ag'&&!(S.resume>0)&&!S.rel) return; S.res=blankRes(); S.resume=-1; S.rep=-1; forget(); go(0,0,false); dirty=true; }   /* come to again after it was finished: the opening, 3 things to know */\n"
        "function cont(){ var b=resumeAt(), r7=S.resume;")
d = rep(d, "  else if(m.act==='restart'){ replay(); }", "  else if(m.act==='restart'){ replay(); }\n  else if(m.act==='fresh'){ fresh(); }")
d = rep(d, " if(sv){ S.res=sv.res; if(B[sv.b].k==='end'){ go(sv.b,B[sv.b].w,false); } else { S.resume=sv.b; go(0,0,false); } }",
        " if(sv&&B[sv.b].k==='end'){ forget(); sv=null; }   /* finished last time: start at the opening, not on the last screen */\n"
        " if(sv){ S.res=sv.res; S.resume=sv.b; go(0,0,false); }")
out = put(src, 'hsi-doc', d)
# the guide: a finished How to sign in opens at its opening
out = rep(out, "open({act:n.started?(n.end?'show':'resume'):'start'});", "open({act:n.started?(n.end?'fresh':'resume'):'start'});   /* 6.75: finished before = the opening again (was 'show', which did nothing) */")

rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[:2] == ['6.74', '6.73'], rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">6·74</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">22 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6·74): How to sign in opens at its first screen, 3 things to know, when you come to it again after finishing it. '
       'Before, it showed its last screen</span></span></div></li>')
out = out[:a] + ROW + out[a:]
n = out.count(OLD); out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace('6·74', OLD)
for o in ('preview/mockup-%s.html' % V, 'releases/GM_Early_Years_App_iPhone_v%s.html' % V):
    open(o, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
