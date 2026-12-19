"""6.25 mock-up (from mock-up 6.24). David, 19 Dec 2026: "The mockup is great. However, there is still a combination of pill
and box navigation buttons. Does this look professional?" Claude: no; the fixed pages' bottom bar should be the presentations'.

The fixed pages' bottom bar (every look but Classic) is made the same as the presentations' bar, measured from them:
 - Back, Next, Done and Begin are the presentations' buttons: round ends, 112 x 50 px (46 px high on the iPhone SE in
   Safari), Montserrat extra bold 17 px; Back white with a soft ring, Next / Done / Begin blue;
 - the same places: 16 px from the bottom (9 px on the iPhone SE in Safari), 18 px from the sides (22 px from 414 px wide),
   at most 380 px across, centred;
 - no frosted panel; the hint ("Tap Done to go back to the list") sits where the presentations have their part line,
   left-aligned, without its "i" sign; it is still left out on short screens, as before;
 - the middle stays empty (from 6.23).
The cover's Contents and Start the guide get round ends (their lettering stays: Start the guide is too wide in Montserrat).
 - 12 px is kept clear between the page and the bar, as the panel did. Nothing else changes.
Writes preview/mockup-6.25.html and releases/GM_Early_Years_App_iPhone_v6.25.html. Trial and live stay 6.22.
usage: python3 scripts/make625.py releases/GM_Early_Years_App_iPhone_v6.24.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
OLD, V = '6.24', '6.25'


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

N = 'html:not([data-skin="classic"]) #app#app#app .stage>.screen:not(#cover)>nav.bnav'
C = 'html:not([data-skin="classic"]) #app#app#app #cover.screen>nav.bnav'
CSS = f"""<style>/* 6.25 mock-up: the fixed pages' bottom bar is the presentations' bar (sizes and places measured from them) */
{N}{{--bp:18px;--bh:50px;--bb:16px;display:grid!important;grid-template-columns:112px 1fr 112px;grid-template-areas:"h h h" "b m n";align-items:end;
 width:min(calc(100% - 2 * var(--bp)),380px)!important;max-width:none!important;box-sizing:border-box;margin:0 auto var(--bb)!important;padding:12px 0 0!important;
 background:none!important;border:0!important;border-radius:0!important;box-shadow:none!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important;gap:0!important;flex:none!important}}
@media (min-width:400px){{{N}{{--bp:22px}}}}
@media (max-width:389px) and (max-height:570px){{{N}{{--bh:46px;--bb:9px}}}}
html.home-ind {N}{{margin-bottom:33px!important}}
{N}>.eyt-hint{{grid-area:h;position:static!important;margin:0 0 18px!important;padding:0!important;height:19px!important;justify-content:flex-start!important;text-align:left!important;
 font:600 16px/20px "Source Sans 3",system-ui,sans-serif!important;color:#0F2A3D!important;letter-spacing:0!important;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
{N}>.eyt-hint svg{{display:none!important}}
{N}>.nav-back{{grid-area:b}}
{N}>.menu-btn{{grid-area:m;height:var(--bh)!important;min-height:0!important;padding:0!important}}
{N}>.nav-next,{N}>.nx{{grid-area:n}}
{N} .nav-btn{{width:112px!important;min-width:0!important;max-width:none!important;height:var(--bh)!important;min-height:0!important;padding:0 12px!important;margin:0!important;white-space:nowrap!important;
 border:0!important;border-radius:999px!important;display:flex!important;align-items:center;justify-content:center;gap:8px;
 font:800 17px/1 Montserrat,sans-serif!important;letter-spacing:0!important;flex:none!important}}
{N} .nav-btn svg{{width:20px!important;height:20px!important}}
{N} .nav-back{{background:#fff!important;color:#0E6185!important;box-shadow:0 2px 8px rgba(15,42,61,.1),inset 0 0 0 1.5px rgba(14,97,133,.32)!important}}
{N} .nav-next{{background:linear-gradient(180deg,#1A86AB,#0E6185)!important;color:#fff!important;box-shadow:0 4px 14px rgba(14,97,133,.32)!important}}
{N} .nav-back:active{{background:#EEF4F8!important}}
{C} :is(.menu-btn,.nav-start){{border-radius:999px!important}}
</style>
"""
rep('</head>', CSS + '</head>')

a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.24</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">19 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6.24): the pages\u2019 Back, Next and Done are the presentations\u2019 buttons, in the same places, '
       'without the panel</span></span></div></li>')
s = s[:a] + ROW + s[a:]
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
