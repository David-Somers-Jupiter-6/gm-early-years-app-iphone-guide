"""6.26 mock-up (from mock-up 6.25). After 6.25 the only box-shaped buttons left on the fixed pages are the buttons inside
the pages. Here they get round ends too, so every button in the guide is round-ended or round (the shape rule from the
bottom-navigation review): the solid blue buttons (`.pbtn`: Reset your password, settings.login.nhs.uk, Find your Health
Visiting team, NHS login Help Centre ...; 17 on 14 pages), the white Still stuck? buttons (`.sbtn`: Contact NHS login,
Get help; 12) and Open the guide in Safari (`.btn.ah-open`). Only the corners change: sizes, colours, words and places
stay. Cards and rows that open something (with an arrow) and the Settings choices stay rectangles, as in iPhone Settings.
Every look but Classic.
Writes preview/mockup-6.26.html and releases/GM_Early_Years_App_iPhone_v6.26.html. Trial and live stay 6.22.
usage: python3 scripts/make626.py releases/GM_Early_Years_App_iPhone_v6.25.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
OLD, V = '6.25', '6.26'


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
for d_id in re.findall(r'<script type="application/json" id="([a-z]+-doc)">', s):
    d = get(d_id)
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d)
    put(d_id, d)

CSS = """<style>/* 6.26 mock-up: the buttons inside the fixed pages have round ends, like every other button */
html:not([data-skin="classic"]) #app#app#app .stage>.screen :is(a.pbtn,a.sbtn,.btn.ah-open){border-radius:999px!important}
</style>
"""
rep('</head>', CSS + '</head>')

a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.25</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">19 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6.25): the buttons inside the pages (Reset your password, Contact NHS login, Get help ...) '
       'have round ends</span></span></div></li>')
s = s[:a] + ROW + s[a:]
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
