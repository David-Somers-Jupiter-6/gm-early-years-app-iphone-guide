"""6.14, 6.15 and 6.16 (three mock-ups for comparing, all from mock-up 6.13; not for the trial). David, 18 Dec 2026: "I like
the icons in the title bar. I'd like them to stay the same, but the icons ... in the body of some of the pages are a bit flat and
even difficult to see because they're colour and then with black. Previously, in the original guide, they were all the same
colour as the early years app colour with white, and they looked a bit more 3D. Could you create some mock-ups? Don't actually
put them in yet."

Only the body icons of the presentations change (the title rings do not): the points' signs (.ic), the choice cards' signs
(.hc-i), the way-forward tiles' signs (.tile .ci: call, Maps, team, email) and How to sign in's introduction (.pr-i).
Every one has a white sign, raised a little (a soft shadow under it and a faint light edge on top), in both looks:
 6.14  Original guide: rounded tiles, all in the GM Early Years App colour (#D4306C to #A3124F), as the old pages' icons.
       The way-forward tiles keep their own colours (green call, blue Maps) in the same rounded, raised style.
 6.15  Part colours, tiles: rounded tiles in each part's own colour, made deeper so the white sign stands out.
 6.16  Part colours, circles: as 6.15, but round, the same shape as the title ring.
Writes preview/mockup-6.14.html, -6.15.html, -6.16.html and the three releases. Trial 6.11, live 5.63.
usage: python3 scripts/make614.py releases/GM_Early_Years_App_iPhone_v6.13.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
BASE = open(sys.argv[1], encoding='utf-8').read()
OLD = '6.13'

LIFT = 'inset 0 1px 0 rgba(255,255,255,.34)'
DEEP = 'linear-gradient(160deg,rgba(255,255,255,.10),rgba(0,0,0,.36))'
COMMON = """
.ic svg,.pr-i svg{stroke-width:2!important}
.tile .ci{background-image:%(deep)s!important;color:#fff!important;box-shadow:0 3px 8px rgba(0,0,0,.22),%(lift)s!important;border-radius:%(r)s!important}
.tile .ci svg{stroke:currentColor}.call .ci svg{fill:#fff!important}
""" % {'deep': DEEP, 'lift': LIFT, 'r': '{R}'}
STYLES = {
    '6.14': ('Original guide: rounded tiles in the GM Early Years App colour, white signs, raised', '30%', """
.ic,.pr-i,.hc-i,html[data-skin="pro"] .ic,html[data-skin="pro"] .pr-i,html[data-skin="pro"] .hc-i{
 background:linear-gradient(160deg,#D4306C,#A3124F)!important;color:#fff!important;border-radius:30%!important;
 box-shadow:0 4px 10px rgba(163,18,79,.34),""" + LIFT + """!important}
.ic svg .x{stroke:#FFD45C}
"""),
    '6.15': ('Part colours: rounded tiles in each part\u2019s own colour, deeper, white signs, raised', '30%', """
.ic,.pr-i,html[data-skin="pro"] .ic,html[data-skin="pro"] .pr-i{background-color:rgb(var(--a-rgb))!important;background-image:""" + DEEP + """!important;
 color:#fff!important;border-radius:30%!important;box-shadow:0 4px 10px rgba(var(--a-rgb),.36),""" + LIFT + """!important}
.hc-i,html[data-skin="pro"] .hc-i{background-color:var(--c)!important;background-image:""" + DEEP + """!important;color:#fff!important;
 border-radius:30%!important;box-shadow:0 4px 10px rgba(0,0,0,.22),""" + LIFT + """!important}
"""),
    '6.16': ('Part colours: circles (the title ring\u2019s shape) in each part\u2019s own colour, deeper, white signs, raised', '50%', """
.ic,.pr-i,html[data-skin="pro"] .ic,html[data-skin="pro"] .pr-i{background-color:rgb(var(--a-rgb))!important;background-image:""" + DEEP + """!important;
 color:#fff!important;border-radius:50%!important;box-shadow:0 4px 10px rgba(var(--a-rgb),.36),""" + LIFT + """!important}
.hc-i,html[data-skin="pro"] .hc-i{background-color:var(--c)!important;background-image:""" + DEEP + """!important;color:#fff!important;
 border-radius:50%!important;box-shadow:0 4px 10px rgba(0,0,0,.22),""" + LIFT + """!important}
"""),
}

for V, (label, R, css) in STYLES.items():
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
    block = f'<style>/* {V} (icon mock-up): {label} */' + css + COMMON.replace('{R}', R) + '</style>\n'
    n = 0
    for d_id in re.findall(r'<script type="application/json" id="([a-z]+-doc)">', s):
        d = get(d_id)
        d = d.replace(f' · {OLD} · ', f' · {V} · ')
        d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d)
        if any(c in d for c in ('class="ic', 'hc-i', 'pr-i', 'class="ci')):
            assert d.count('</head>') == 1, d_id
            d = d.replace('</head>', block + '</head>'); n += 1
        put(d_id, d)
    assert n == 8, n
    a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.13</span>')
    ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">18 Dec 2026</span>'
           f'<span class="rv5-p">Icon mock-up (from 6.13): {label}</span></span></div></li>')
    s = s[:a] + ROW + s[a:]
    for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
        (ROOT / o).write_text(s, encoding='utf-8')
    print('written', V, f'{len(s)/1e6:.2f} MB')
