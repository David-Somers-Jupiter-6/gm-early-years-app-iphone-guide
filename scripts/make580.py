"""Mock-up 5.80: from mock-up 5.79. David, 13 Dec 2026: "On the welcome back, I don't know whether it should say welcome back.
This is the early years sign-in page. It's not a welcome back. So maybe it should be the signing into the early years app, or
signing into your account, or account sign in ... Let's put something professional."

How to sign in, when you come back to it part-way: the heading is "Account sign in" (it was "Welcome back"), under
"GM Early Years App". The line under it ("You got to Step 3: Enter credentials.") and Carry on / Start again are unchanged. The
small label above the bar says "6 steps · How to sign in", as on a first visit (it said "Welcome back"). Start again is now on
the left and Carry on on the right (the way forward on the right, as on the results screens; it was the other way round).
How to sign in is changed in place. Writes preview/mockup-5.80.html and releases/GM_Early_Years_App_iPhone_v5.80.html.
usage: python3 scripts/make580.py releases/GM_Early_Years_App_iPhone_v5.79.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.80', '5.79'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.79</span>.*?</li>', s).group(0)
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: coming back to How to sign in, the heading is Account sign in') + old_row)

tag = '<script type="application/json" id="hsi-doc">'
a = s.index(tag) + len(tag); b = s.index('</script>', a); d = json.loads(s[a:b])
for x, y in (("back:{h:'Welcome back',", "back:{h:'Account sign in',   /* 5.80: renamed */"),
             # 5.80: the way forward on the right, as on the results screens: Start again (left), Carry on (right)
             ("'<div class=\"ag-e e0\"><button type=\"button\" class=\"go cont\">'+svg('<path d=\"M7.5 4.8v14.4L19 12z\"/>')+'Carry on</button><button type=\"button\" class=\"go anew\">'+svg(REPLAY)+'Start again</button></div>'+",
              "'<div class=\"ag-e e0\"><button type=\"button\" class=\"go anew\">'+svg(REPLAY)+'Start again</button><button type=\"button\" class=\"go cont\">'+svg('<path d=\"M7.5 4.8v14.4L19 12z\"/>')+'Carry on</button></div>'+"),
             ("lab=S.resume>0?'<b>Welcome back</b>'+esc(AG.h):'<b>'+NP+' steps</b>'+esc(AG.h);", "lab='<b>'+NP+' steps</b>'+esc(AG.h);"),
             ("/* coming back: Welcome back shows Carry on and Start again */", "/* coming back: Account sign in shows Carry on and Start again */")):
    assert d.count(x) == 1, x; d = d.replace(x, y)
assert 'Welcome back' not in d
s = s[:a] + json.dumps(d, ensure_ascii=False).replace('</', '<\\/') + s[b:]
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
