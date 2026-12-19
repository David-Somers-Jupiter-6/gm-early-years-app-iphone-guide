"""6.23 mock-up (from the 6.22 trial). David, 18 Dec 2026, after the bottom-navigation review: keep the media-player
transport (Back · Pause · Next) and put Contents beside the title ("having been able to go from the title and go, oh, wait,
I don't want to be there"). A greyed-out button would only make people ask why, so when nothing can be paused the middle is
empty. "If the contents button causes a problem for some of the pages ... let's create mock-ups so we understand what would
be the problem, what would be the impact."

What changes (every look; the cover keeps its own Contents button):
 - Fixed pages: a round Contents button with the word Contents under it, at the top right of the title box
   (`header.eyt .eyt-cnt`, a link to #contents like the old one). The title box keeps room for it on the right.
   The bottom bar's middle Contents (`.menu-btn`) is hidden but keeps its place, so Back and Next do not move.
   Not on the Contents page itself (you are already there; Settings and Search stay as they are).
 - Presentations: the top-right Contents (`#bx`) is round, with the word Contents under it. The bottom bar's middle
   Contents (`#nc`, shown on screens where nothing plays) is hidden but keeps its place, so the middle is Pause only
   while something plays, and empty otherwise.
Nothing else changes: sizes, colours, words and the Next / Done buttons are as in 6.22.
Writes preview/mockup-6.23.html and releases/GM_Early_Years_App_iPhone_v6.23.html. Trial and live stay 6.22.
usage: python3 scripts/make623.py releases/GM_Early_Years_App_iPhone_v6.22.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
OLD, V = '6.22', '6.23'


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

# ---- presentations: round Contents with its word at the top right; no Contents in the middle of the bottom bar
PCSS = """<style>/* 6.23 mock-up: Contents at the top right only, round, with its word under it; the bottom bar's middle is Pause
while something plays and empty otherwise */
html.embed #bx{border-radius:50%!important;overflow:visible!important}
html.embed #bx::after{content:'Contents';position:absolute;left:50%;top:calc(100% + 3px);transform:translateX(-50%);
 font:700 12px/1 Montserrat,sans-serif;letter-spacing:.02em;color:inherit;white-space:nowrap;pointer-events:none}
html.embed:not([data-skin]) #bx::after{color:#fff}
#nv #nc{visibility:hidden!important;pointer-events:none!important}
</style>
"""
n = 0
for d_id in re.findall(r'<script type="application/json" id="([a-z]+-doc)">', s):
    d = get(d_id)
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d)
    assert d.count('</head>') == 1, d_id
    d = d.replace('</head>', PCSS + '</head>'); n += 1
    put(d_id, d)
assert n == 8, n

# ---- fixed pages: the Contents button goes into the title box
BTN = ('<a class="eyt-cnt" href="#contents" aria-label="Contents"><i aria-hidden="true"><svg width="22" height="22" viewBox="0 0 24 24" '
       'fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M4 6.5h16M4 12h16M4 17.5h16"/></svg></i>'
       '<b>Contents</b></a>')
done = []
for m in list(re.finditer(r'<section class="screen[^"]*" id="([^"]+)"', s)):
    pass
ids = re.findall(r'<section class="screen[^"]*" id="([^"]+)"[^>]*>\s*<header class="eyt', s)
assert len(ids) == 54, len(ids)
for sid in ids:
    if sid == 'contents': continue
    a = s.index(f'id="{sid}"'); h = s.index('<header class="eyt', a); e = s.index('</header>', h)
    assert s.index('</section>', a) > e, sid
    s = s[:e] + BTN + s[e:]; done.append(sid)
assert len(done) == 53, len(done)

CSS = """<style>/* 6.23 mock-up: Contents at the top right of every page's title box (round, with its word under it); the bottom
bar's middle Contents is hidden but keeps its place, so Back and Next do not move. The cover keeps its own Contents. */
#app#app#app .stage>.screen:not(#cover)>nav.bnav .menu-btn{visibility:hidden!important;pointer-events:none!important}
#app#app#app .stage>.screen>header.eyt .eyt-cnt{position:absolute;top:9px;right:10px;z-index:3;width:62px;display:flex;
 flex-direction:column;align-items:center;gap:3px;text-decoration:none;color:var(--c-accent);-webkit-tap-highlight-color:transparent}
#app#app#app .stage>.screen>header.eyt .eyt-cnt i{width:44px;height:44px;border-radius:50%;display:grid;place-items:center;
 background:rgba(var(--rgb-surface),.96);box-shadow:inset 0 0 0 2px rgba(var(--rgb-accent),.32),0 4px 14px rgba(var(--rgb-accent),.12)}
#app#app#app .stage>.screen>header.eyt .eyt-cnt b{font:700 12px/1 Montserrat,sans-serif;letter-spacing:.02em;white-space:nowrap}
#app#app#app .stage>.screen>header.eyt .eyt-cnt:active i{background:rgba(var(--rgb-accent),.12)}
#app#app#app .stage>.screen>header.eyt:has(.eyt-cnt) .eyt-r1,
#app#app#app .stage>.screen>header.eyt:has(.eyt-cnt) .eyt-r2{padding-right:58px}
@media (max-height:700px){#app#app#app .stage>.screen>header.eyt .eyt-cnt{top:6px}}
</style>
"""
rep('</head>', CSS + '</head>')

a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.22</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">19 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6.22): Contents at the top right of every page, beside the title; the bottom bar is '
       'Back, Pause (only while something plays) and Next</span></span></div></li>')
s = s[:a] + ROW + s[a:]
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB', 'title boxes with Contents:', len(done))
