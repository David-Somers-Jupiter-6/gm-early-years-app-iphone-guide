"""Mock-up 5.74: from mock-up 5.73. David, 13 Dec 2026, on Before you sign in, Part 3 Matching details: "For match details,
the first example should be when the details do not match, then when they do."

The example (two sets of details, NHS login and the GM Early Years App) now plays the other way round:
 1. The rows are checked one by one. Name, NHS number and email get a tick; the mobile number in the App is different
    (in orange), so that row gets a cross on both sides and stays outlined in orange.
 2. The sign between the two sets becomes "≠" and the note "One thing different? You can't sign in." appears.
 3. The App's mobile number then changes to match NHS login: the crosses turn to ticks, the outline turns green, the sign
    becomes a green "=" and the note becomes "Same in both: you can sign in." This is how it ends.
Same timings, same words, same layout; only the order is reversed. The description a screen reader hears follows the new order.
Before you sign in is changed in place (it has no template).
Writes preview/mockup-5.74.html and releases/GM_Early_Years_App_iPhone_v5.74.html.
usage: python3 scripts/make574.py releases/GM_Early_Years_App_iPhone_v5.73.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.74', '5.73'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.73</span>.*?</li>', s).group(0)
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: Matching details example shows different details first, then matching ones') + old_row)


def get(doc_id):
    tag = f'<script type="application/json" id="{doc_id}">'
    a = s.index(tag) + len(tag); b = s.index('</script>', a)
    return json.loads(s[a:b])


def put(doc_id, html):
    global s
    tag = f'<script type="application/json" id="{doc_id}">'
    a = s.index(tag) + len(tag); b = s.index('</script>', a)
    s = s[:a] + json.dumps(html, ensure_ascii=False).replace('</', '<\\/') + s[b:]


def change(doc_id, reps):
    d = get(doc_id)
    for a, b in reps:
        assert d.count(a) == 1, (doc_id, a[:90], d.count(a)); d = d.replace(a, b)
    put(doc_id, d)


OLD_PLAY = """  var bad=D2.bad?D2.bad[0]:-1, mm=ez(pr(a,6.2,6.7));
  for(var r=0;r<D2.rows.length;r++){ var s=1+r*.75, on=pr(a,s,s+.2)*(1-pr(a,s+.75,s+.95)), tk=bk(pr(a,s+.3,s+.6));
   [0,1].forEach(function(side){ var R=G.rows[side][r], isBad=r===bad, m=isBad?mm:0;
    op(R.hl,Math.max(on,isBad?ez(pr(a,6.2,6.5)):0)); var hc=isBad&&a>6.1?'#F09A2A':'#F8C800'; if(R.hl._hc!==hc){R.hl._hc=hc;R.hl.style.setProperty('--hc',hc)}
    fx(R.ok,tk*(1-m),0,0,lerp(.4,1,tk),0); fx(R.no,m,0,0,lerp(.4,1,bk(pr(a,6.3,6.7))),0);
    if(side===1&&R.v2){ fx(R.v1,1-m,0,-10*m,1,0); fx(R.v2,m,0,10*(1-m),1,0); }
   });
  }
  var ok=ez(pr(a,4.1,4.5)), no=ez(pr(a,6.5,6.9));
  fx(G.e1,1-no,0,0,1+.15*Math.sin(Math.PI*pr(a,4.0,4.5)),0); fx(G.ne,no,0,0,1,0);
  sty(G.e1,'color',a>4.0?'#36C891':'#fff');
  fx(G.bn[0],ok*(1-no),0,8*(1-ok),1,0); fx(G.bn[1],no,0,8*(1-no),1,0);
"""
NEW_PLAY = """  /* from 5.74: the different details come first (a cross, ≠, "One thing different? You can't sign in."), then the App's
     mobile number changes to match (a tick, a green =, "Same in both: you can sign in."), and it ends there */
  var bad=D2.bad?D2.bad[0]:-1, fix=ez(pr(a,6.2,6.7));
  for(var r=0;r<D2.rows.length;r++){ var s=1+r*.75, on=pr(a,s,s+.2)*(1-pr(a,s+.75,s+.95)), tk=bk(pr(a,s+.3,s+.6));
   [0,1].forEach(function(side){ var R=G.rows[side][r], isBad=r===bad, m=isBad?1-fix:0;
    op(R.hl,isBad?pr(a,s,s+.2):on); var hc=isBad?(a>6.2?'#36C891':'#F09A2A'):'#F8C800'; if(R.hl._hc!==hc){R.hl._hc=hc;R.hl.style.setProperty('--hc',hc)}
    if(isBad){ fx(R.no,tk*(1-fix),0,0,lerp(.4,1,tk),0); fx(R.ok,fix,0,0,lerp(.4,1,bk(pr(a,6.3,6.7))),0); }
    else { fx(R.ok,tk,0,0,lerp(.4,1,tk),0); fx(R.no,0,0,0,1,0); }
    if(side===1&&R.v2){ fx(R.v2,m,0,-10*(1-m),1,0); fx(R.v1,1-m,0,10*m,1,0); }
   });
  }
  var no=ez(pr(a,4.1,4.5)), ok=ez(pr(a,6.5,6.9));
  fx(G.ne,no*(1-ok),0,0,1+.15*Math.sin(Math.PI*pr(a,4.0,4.5)),0); fx(G.e1,1-no*(1-ok),0,0,1+.15*Math.sin(Math.PI*pr(a,6.5,7.0)),0);
  sty(G.e1,'color',a>6.4?'#36C891':'#fff');
  fx(G.bn[1],no*(1-ok),0,8*(1-no),1,0); fx(G.bn[0],ok,0,8*(1-ok),1,0);
"""
change('bys-doc', [
    (OLD_PLAY, NEW_PLAY),
    ("alt:'Example: the same name, NHS number, mobile and email in NHS login and in the GM Early Years App. Then the mobile number is different, so you cannot sign in.'",
     "alt:'Example: the mobile number in the GM Early Years App is different from the one in NHS login, so you cannot sign in. Then the mobile number is changed to match, so the name, NHS number, mobile and email are the same in both and you can sign in.'"),
])

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
