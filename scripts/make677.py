#!/usr/bin/env python3
"""6.77 mock-up (from mock-up 6.76). David asked whether How to sign in should remember where you were; agreed:
**for this visit only** (as the Done ticks on Let's sign in have been since 6.04).
- Same visit: leave part-way and come back, and it carries on where you were (not changed).
- A new visit (the guide closed and opened again): it opens at How to sign in, 3 things to know. Before, a place left
  part-way was kept on the iPhone for good and the carer met "Account sign in: Start again / Carry on" days later.
How: the saved place `gmey-how-to-sign-in` is kept in sessionStorage, not localStorage:
- `#hsi-doc`: `save()`, `load()`, `forget()`; `boot()` removes the old lasting copy.
- the guide: the opener's `saved()`; it removes the old lasting copy too; Clear my answers removes this visit's copy.
Not changed: Check your NHS login and How to install the App (they keep answers; their keys stay in localStorage).
Check: scripts/check_visit_677.py URL   (must fail on 6.76)
Writes preview/mockup-6.77.html and releases/GM_Early_Years_App_iPhone_v6.77.html. The trial (6.71) and live (6.22) untouched.
usage: python3 scripts/make677.py releases/GM_Early_Years_App_iPhone_v6.76.html"""
import json, re, sys
OLD, V = '6.76', '6.77'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)

d = get(src, 'hsi-doc')
d = rep(d, "if(S.b>0) localStorage.setItem(KEY,JSON.stringify({b:sb,res:S.res,v:3,", "if(S.b>0) sessionStorage.setItem(KEY,JSON.stringify({b:sb,res:S.res,v:3,")   # this visit only
d = rep(d, "function load(){ try{ var d=JSON.parse(localStorage.getItem(KEY)||'null');", "function load(){ try{ var d=JSON.parse(sessionStorage.getItem(KEY)||'null');")
d = rep(d, "function forget(){ try{ localStorage.removeItem(KEY) }catch(e){} }", "function forget(){ try{ sessionStorage.removeItem(KEY) }catch(e){} }")
d = rep(d, " var sv=REC?null:load();", " try{ localStorage.removeItem(KEY) }catch(e){}   /* the place is kept for this visit only; the lasting copy kept by earlier versions is removed */\n var sv=REC?null:load();")
assert 'localStorage.getItem(KEY)' not in d and 'localStorage.setItem(KEY' not in d
out = put(src, 'hsi-doc', d)
# the guide
out = rep(out, "  function saved(){ try{ var x=JSON.parse(localStorage.getItem('gmey-how-to-sign-in')||'null');",
          "  try{ localStorage.removeItem('gmey-how-to-sign-in'); }catch(e){}   /* this visit only: the lasting copy kept by earlier versions is removed */\n"
          "  function saved(){ try{ var x=JSON.parse(sessionStorage.getItem('gmey-how-to-sign-in')||'null');")
out = rep(out, "localStorage.removeItem(k); }); }catch(e){}\n  try{ sessionStorage.removeItem('gmey-stages'); }catch(e){}",
          "localStorage.removeItem(k); }); }catch(e){}\n  try{ sessionStorage.removeItem('gmey-stages'); sessionStorage.removeItem('gmey-how-to-sign-in'); }catch(e){}")

rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[:2] == ['6.76', '6.75'], rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">6·76</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">22 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6·76): How to sign in remembers where you were for this visit only. '
       'When the guide is opened again it starts at its first screen</span></span></div></li>')
out = out[:a] + ROW + out[a:]
n = out.count(OLD); out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace('6·76', OLD)
for o in ('preview/mockup-%s.html' % V, 'releases/GM_Early_Years_App_iPhone_v%s.html' % V):
    open(o, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
