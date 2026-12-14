"""Mock-up 5.82: from mock-up 5.81. Fix: Contents from How to sign in.

Found while recording the transitions (13 Dec 2026): in How to sign in, the Contents button (top right, from 5.76) and Contents
in the bar (on its opening, quick checks and results, from 5.78) changed the guide's page to Contents but left the presentation
on top, so the screen went dark. They now close How to sign in first and then open Contents, as Finish does. (Before you sign
in was already right: its presentation closes when the page changes.)
How to sign in is changed in place. Writes preview/mockup-5.82.html and releases/GM_Early_Years_App_iPhone_v5.82.html.
usage: python3 scripts/make582.py releases/GM_Early_Years_App_iPhone_v5.81.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.82', '5.81'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.81</span>.*?</li>', s).group(0)
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: fix: Contents from How to sign in closes it and opens Contents') + old_row)

tag = '<script type="application/json" id="hsi-doc">'
a = s.index(tag) + len(tag); b = s.index('</script>', a); d = json.loads(s[a:b])
for x, y in (("bx.addEventListener('click',function(){ setPlay(false); tell({act:'contents'}); });",
              "bx.addEventListener('click',function(){ setPlay(false); tell({act:'go',id:'contents'}); });   // 5.82: close, then Contents"),
             ("nc.addEventListener('click',function(){ setPlay(false); tell({act:'contents'}); });",
              "nc.addEventListener('click',function(){ setPlay(false); tell({act:'go',id:'contents'}); });   // 5.82: close, then Contents")):
    assert d.count(x) == 1, x; d = d.replace(x, y)
s = s[:a] + json.dumps(d, ensure_ascii=False).replace('</', '<\\/') + s[b:]
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
