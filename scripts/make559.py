"""Mock-up 5.59: from mock-up 5.58. David, 13 Dec 2026: "The carry on button doesn't take you to the sign in presentation.
Instead it takes you to the sign in launch page. Can it take you to the sign in presentation instead? Also, the final stage
there it says continue, but it's on the left hand side. It needs to be on the right hand side, and ... the restart option
button needs to be on the left hand side. It's just an icon at the moment. It needs to be text that you can understand."

Before you sign in's last screen ("You're ready to sign in"):
 - The buttons swap sides: "Watch again" (with its icon, now in words) on the left; the green button on the right.
 - The green button says "Carry on" (it said "Start signing in"), so that both fit side by side, in words, on every iPhone.
 - It now opens the How to sign in presentation itself (as the How to sign in page's Begin does: from the start, or where
   you left off), not the How to sign in page. The page is underneath, so closing the presentation shows it as before.
Writes preview/mockup-5.59.html and releases/GM_Early_Years_App_iPhone_v5.59.html.
usage: python3 scripts/make559.py releases/GM_Early_Years_App_iPhone_v5.58.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.59', '5.58'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


# ---------- 1. version ----------
ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = ROW(OLD, '13 Dec 2026', 'Mock-up: three things on the cover; the welcome shows the controls; Your team card with call and '
                                   'address tiles; Next never stops; Home instead of the cross')
assert s.count(old_row) == 1
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
s = s.replace(f"var VERSION='{OLD}'", f"var VERSION='{V}'")
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: Before you sign in ends with Watch again on the left and Carry on on the right, '
                                   'which opens the How to sign in presentation') + old_row)

# ---------- 2. Before you sign in's last screen ----------
tag = '<script type="application/json" id="bys-doc">'
a = s.index(tag) + len(tag); b = s.index('</script>', a)
d = json.loads(s[a:b].replace('<\\/', '</'))
for x, y in (
    # Watch again (in words) on the left, the green button on the right
    ("""'<div class="ag-e e1"><a class="go sign" href="'+esc(AG.sign[1])+'">'+esc(AG.sign[0])+svg(ARR)+'</a><button type="button" class="go ri" aria-label="Watch again">'+svg(REPLAY)+'</button></div>'""",
     """'<div class="ag-e e1"><button type="button" class="go ri">'+svg(REPLAY)+'Watch again</button><a class="go sign" href="'+esc(AG.sign[1])+'">'+esc(AG.sign[0])+svg(ARR)+'</a></div>'"""),
    ("""sign:['Start signing in',GUIDE+'#s3']""", """sign:['Carry on',GUIDE+'#s3']"""),
    # the pair fills the row: Watch again as wide as its words, Carry on takes the rest
    (""".ag-e{display:flex;gap:10px;align-items:center}""",
     """.ag-e{display:flex;gap:10px;align-items:center}
#ag .ag-e.e1{justify-self:stretch}
#ag .ag-e.e1 .go{font-size:17px;gap:9px}
#ag .ag-e.e1 .go.ri{width:auto;flex:0 0 auto;padding:0 19px 0 15px}
#ag .ag-e.e1 .go.sign{flex:1 1 auto;justify-content:center;padding:0 18px 0 22px}"""),
):
    assert d.count(x) == 1, (x[:80], d.count(x)); d = d.replace(x, y)
s = s[:a] + json.dumps(d, ensure_ascii=False).replace('</', '<\\/') + s[b:]

# ---------- 3. Carry on opens the How to sign in presentation ----------
JS = '''<script>
/* mock-up 5.59: Before you sign in's last button (Carry on) opens the How to sign in presentation itself, as the How to sign
   in page's Begin does (from the start, or where you left off). The guide still goes to the How to sign in page underneath,
   so closing the presentation shows that page as before. */
window.addEventListener('message',function(e){ var m=e.data||{}; if(!m.bys||m.act!=='go'||m.id!=='s3') return;
  var f=document.querySelector('#bys-ov iframe'); if(!f||e.source!==f.contentWindow) return;
  var beg=document.getElementById('hsi-begin'); if(beg) beg.click(); });
</script>
'''
rep('</body>', JS + '</body>')

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
