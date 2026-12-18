"""6.18 and 6.19: two mock-ups for comparing, both from mock-up 6.17 (not for the trial). David, 18 Dec 2026, on 6.17:
"icons look better. Also, the format looks better. In the contact page, [should they] not [be] the same size, rather than
different size boxes. Also, the troubleshooting page, I actually think that looks a lot better now. Perhaps the troubleshooting
page could be actually a bit bigger ... To maybe match other areas and other icons ... do you think the square icons would look
more professional than the round ones? And if that's the case, would it be better to update other areas with square icons and
just leave the title section, the title box with round icons? ... Create a mock-up of your way which you think is most
professional, or 2 mock-ups ..."

Both mock-ups:
 - Support Contacts: the four boxes are the same size (the size of the biggest).
 - Troubleshooting (page s4): bigger, like Support Contacts: four separate boxes the same size, 48 px icons, larger words.
6.18 Squares (the recommended one): every icon in the body is a rounded square, as on the guide's own pages and in iPhone's
     Settings; in the presentations they keep their part colours, white signs and the raised look (no ring). The title ring stays
     round, and so do buttons and the numbered step markers.
6.19 Circles: every icon in the body is round: the presentations as in 6.17 (with the fine ring), and the icons on the guide's
     own pages (Troubleshooting, NHS login problems, GM Early Years App, Contents, ...) become round too. The pages' title boxes
     keep their square icon.
Writes preview/mockup-6.18.html, preview/mockup-6.19.html and both releases. Trial 6.11, live 5.63.
usage: python3 scripts/make618.py releases/GM_Early_Years_App_iPhone_v6.17.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
BASE = open(sys.argv[1], encoding='utf-8').read()
OLD = '6.17'

S4 = '#app#app#app .stage>#s4.screen .v5'
TROUBLE = f"""
/* {{V}}: Troubleshooting bigger, like Support Contacts: four separate boxes the same size, larger icons and words */
{S4} nav.card{{background:none!important;border:0!important;box-shadow:none!important;border-radius:0!important}}
{S4} .list{{display:grid;grid-auto-rows:1fr;gap:12px}}
{S4} .list li>.li{{height:100%;min-height:84px;padding:12px 14px;gap:14px!important;border-radius:20px;
 background:rgba(var(--rgb-surface),.94);border:1px solid rgba(var(--rgb-line),.07);box-shadow:0 8px 24px rgba(var(--rgb-shadow),.08),inset 0 1px 0 rgb(var(--rgb-hl))}}
{S4} .list li+li>.li::before{{display:none}}
{S4} .li>.t.t34:first-child{{width:48px;height:48px;border-radius:14px;margin:0}}
{S4} .t34 svg{{width:26px;height:26px}}
{S4} .t34 .v5-nhs{{max-width:36px;max-height:15px}}
{S4} .li .ti{{font-size:19px;line-height:1.22}}
{S4} .li .de{{font-size:17px;line-height:1.3;margin-top:3px}}
@media (max-height:700px){{ {S4} .list li>.li{{min-height:74px;padding:9px 12px}} {S4} .li .de{{font-size:16px;margin-top:2px}} {S4} .list{{gap:10px}} }}
@media (max-height:600px){{ {S4} .list li>.li{{min-height:0;padding:5px 12px}} {S4} .li>.t.t34:first-child{{width:42px;height:42px;border-radius:12px}}
 {S4} .t34 svg{{width:23px;height:23px}} {S4} .li .ti{{font-size:18px}} {S4} .li .de{{font-size:15px}} {S4} .list{{gap:7px}} }}
"""
# Support Contacts: the four boxes the same size
SAME = '\n/* {V}: Support Contacts: the boxes are all the same size */\n.hcs{display:grid;grid-auto-rows:1fr}\n'
# 6.18: rounded squares in the presentations (no ring; the raised look and colours stay)
SQUARE = """
/* 6.18: every icon in the body is a rounded square, as on the guide's own pages; the title ring stays round */
.ic,.pr-i,.hc-i,html[data-skin="pro"] .ic,html[data-skin="pro"] .pr-i,html[data-skin="pro"] .hc-i{border-radius:29%!important}
.ic::after,.pr-i::after,.hc-i::after{display:none}
.tile .ci{border-radius:29%!important}
"""
# 6.19: round icons on the guide's own pages too (not the title boxes' icons)
ROUND = """
/* 6.19: every icon in the body is round, on the guide's own pages too; the pages' title boxes keep their square icon */
#app#app#app .v5 .t,#app#app#app .stage>.screen .v5 .t,#app#app #cover .cvx-pts .t{border-radius:50%!important}
"""

for V, label, shape in (('6.18', 'Squares: every icon in the body a rounded square, the title ring round', 'square'),
                        ('6.19', 'Circles: every icon in the body round, on the guide’s own pages too', 'round')):
    s = BASE

    def rep(a, b, n=1):
        global s
        assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)

    def get(i):
        t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); return json.loads(s[a:s.index('</script>', a)])

    def put(i, h):
        global s
        t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); b = s.index('</script>', a)
        s = s[:a] + json.dumps(h, ensure_ascii=False).replace('</', '<\\/') + s[b:]

    rep('Version ' + OLD, 'Version ' + V, 2)
    k = s.count('?v=' + OLD); assert k > 0, k; s = s.replace('?v=' + OLD, '?v=' + V)
    rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
    n = 0
    for d_id in re.findall(r'<script type="application/json" id="([a-z]+-doc)">', s):
        d = get(d_id)
        d = d.replace(f' · {OLD} · ', f' · {V} · ')
        d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d)
        css = (SAME.replace('{V}', V) if d_id == 'sup-doc' else '') + (SQUARE if shape == 'square' else '')
        if css:
            assert d.count('</head>') == 1, d_id
            d = d.replace('</head>', f'<style>/* {V} */' + css + '</style>\n</head>'); n += 1
        put(d_id, d)
    assert n == (8 if shape == 'square' else 1), n
    guide = TROUBLE.replace('{V}', V) + (ROUND if shape == 'round' else '')
    rep('</head>', f'<style>/* {V} */' + guide + '</style>\n</head>')
    a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.17</span>')
    ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">18 Dec 2026</span>'
           '<span class="rv5-p">Mock-up (from 6.17): ' + label + '; Support Contacts’ boxes the same size; Troubleshooting bigger</span></span></div></li>')
    s = s[:a] + ROW + s[a:]
    for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
        (ROOT / o).write_text(s, encoding='utf-8')
    print('written', V, f'{len(s)/1e6:.2f} MB')
