"""6.21 mock-up (from the 6.20 trial). David, 18 Dec 2026, on whether Back and Next should be square: "I'm more prepared to go
with what you think". Claude's view: keep them round-ended (capsules, as iPhone's own large buttons are); the fixed pages'
Back / Next / Done were only slightly rounded (14 px corners) while the presentations' are capsules. David: "Yes, please"
to a mock-up that makes the fixed pages' buttons match.

Only the shape changes (corners fully round), on every fixed page's bottom bar:
 - Back, Next, Done and Start the guide (`.nav-btn` in `nav.bnav`);
 - on the cover, the Contents button beside Start the guide (the other pages' Contents is a sign and a word, not a box).
Sizes, colours, places and words stay as they are. The presentations are not changed.
Writes preview/mockup-6.21.html and releases/GM_Early_Years_App_iPhone_v6.21.html. Trial 6.20, live 5.63.
usage: python3 scripts/make621.py releases/GM_Early_Years_App_iPhone_v6.20.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
OLD, V = '6.20', '6.21'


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
    if f' · {OLD} · ' not in d and f"'{OLD}'" not in d: continue
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d); put(d_id, d)

CSS = """<style>/* 6.21: the fixed pages' Back, Next, Done and Start the guide (and the cover's Contents) have fully round ends,
as the presentations' buttons and iPhone's own large buttons do */
#app#app#app .stage>.screen>nav.bnav .nav-btn,
#app#app#app #cover.screen>nav.bnav .menu-btn{border-radius:999px!important}
</style>
"""
rep('</head>', CSS + '</head>')

a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.20</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">18 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6.20): the pages’ Back, Next, Done and Start the guide buttons have fully round ends, '
       'like the presentations’ buttons</span></span></div></li>')
s = s[:a] + ROW + s[a:]
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
