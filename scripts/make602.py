"""6.02 (mock-up, from mock-up 6.01). David, 15 Dec 2026, with a screenshot of the team's card on his iPhone:
"Can you make the map icon / image any clearer, or use less washed out colours".

The drawn map (across the top of the Maps tile, and the small square map on small iPhones) is redrawn in clearer, stronger
colours, like a real map: a yellow main road, white side roads with grey edges, green parks, a blue river and grey buildings,
all kept in the middle of the picture, so they still show when the picture is low (52 px). The pin is larger and a deeper red,
with a darker shadow; its pulse is now a red ring (it was a pale pink disc, which looked washed out).
The map sign beside "TAP TO OPEN IN MAPS" is a white, filled folded map on a stronger blue circle (it was a thin outline).
Nothing else changes.

Writes preview/mockup-6.02.html and releases/GM_Early_Years_App_iPhone_v6.02.html. Trial (5.98) and live (5.63) unchanged.
usage: python3 scripts/make602.py releases/GM_Early_Years_App_iPhone_v6.01.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '6.02', '6.01'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


def get(i):
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); return json.loads(s[a:s.index('</script>', a)])


def put(i, h):
    global s
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); b = s.index('</script>', a)
    s = s[:a] + json.dumps(h, ensure_ascii=False).replace('</', '<\\/') + s[b:]


def drep(d, a, b, n=1):
    assert d.count(a) == n, (a[:100], d.count(a)); return d.replace(a, b)


# ---------- version ----------
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 0, k; s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
n = 0
for d_id in re.findall(r'<script type="application/json" id="([a-z]+-doc)">', s):
    d = get(d_id)
    if f' · {OLD} · ' not in d and f"'{OLD}'" not in d: continue
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d); put(d_id, d); n += 1
assert n >= 9, n

# ---------- the map, in clearer colours ----------
LAND, PARK, WATER, BLDG = '#E4EADC', '#9FD497', '#6FB6EA', '#C9D1D9'
ROAD_A, ROAD_A_EDGE, ROAD, ROAD_EDGE, PIN = '#FFCF4D', '#DE9F2A', '#FFFFFF', '#B5C0CA', '#D7263D'
MAP = ('<svg viewBox="0 0 360 96" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
       f'<rect width="360" height="96" fill="{LAND}"/>'
       f'<g fill="{PARK}"><rect x="6" y="12" width="84" height="26" rx="6"/><rect x="252" y="54" width="100" height="24" rx="6"/>'
       '<rect x="200" y="14" width="34" height="22" rx="5"/></g>'
       f'<g fill="{BLDG}"><rect x="112" y="16" width="24" height="16" rx="3"/><rect x="262" y="18" width="20" height="16" rx="3"/>'
       '<rect x="294" y="18" width="40" height="16" rx="3"/><rect x="120" y="54" width="22" height="14" rx="3"/>'
       '<rect x="204" y="54" width="28" height="14" rx="3"/><rect x="44" y="76" width="30" height="12" rx="3"/></g>'
       f'<path d="M-10 64C20 56 52 70 84 62S122 70 140 106" fill="none" stroke="{WATER}" stroke-width="11" stroke-linecap="round"/>'
       '<g fill="none" stroke-linecap="round">'
       f'<g stroke="{ROAD_EDGE}" stroke-width="8.5"><path d="M98 -10C104 22 96 60 106 106"/><path d="M246 -10C240 30 256 64 248 106"/>'
       '<path d="M-10 24C50 28 110 20 150 26"/><path d="M190 80C240 76 300 84 372 78"/><path d="M154 -10 184 106"/></g>'
       f'<g stroke="{ROAD}" stroke-width="5.5"><path d="M98 -10C104 22 96 60 106 106"/><path d="M246 -10C240 30 256 64 248 106"/>'
       '<path d="M-10 24C50 28 110 20 150 26"/><path d="M190 80C240 76 300 84 372 78"/><path d="M154 -10 184 106"/></g>'
       f'<path d="M-10 45H372" stroke="{ROAD_A_EDGE}" stroke-width="12"/><path d="M-10 45H372" stroke="{ROAD_A}" stroke-width="8.5"/></g>'
       '<ellipse cx="180" cy="62.5" rx="10.5" ry="3.6" fill="rgba(20,28,40,.32)"/>'
       f'<circle class="pl" cx="180" cy="62" r="7" fill="none" stroke="{PIN}" stroke-width="2.2" vector-effect="non-scaling-stroke"/>'
       f'<g class="pn"><path d="M180 62c-1.9-7.6-13.4-13.5-13.4-23.6a13.4 13.4 0 0 1 26.8 0c0 10.1-11.5 16-13.4 23.6z" fill="{PIN}" stroke="#fff" stroke-width="2.4"/>'
       '<circle cx="180" cy="38.6" r="5.2" fill="#fff"/></g></svg>')
THUMB = ('<svg viewBox="0 0 48 48" aria-hidden="true">'
         f'<rect width="48" height="48" fill="{LAND}"/><rect x="-4" y="-4" width="20" height="17" rx="4" fill="{PARK}"/>'
         f'<rect x="31" y="3" width="13" height="10" rx="2" fill="{BLDG}"/><rect x="4" y="28" width="10" height="7" rx="2" fill="{BLDG}"/>'
         f'<path d="M-4 43C10 38 22 46 52 40" fill="none" stroke="{WATER}" stroke-width="6.5" stroke-linecap="round"/>'
         '<g fill="none" stroke-linecap="round">'
         f'<path d="M27 -4 34 52" stroke="{ROAD_EDGE}" stroke-width="6.5"/><path d="M27 -4 34 52" stroke="{ROAD}" stroke-width="4.2"/>'
         f'<path d="M-4 21H52" stroke="{ROAD_A_EDGE}" stroke-width="7.5"/><path d="M-4 21H52" stroke="{ROAD_A}" stroke-width="5.2"/></g>'
         '<ellipse cx="24" cy="38.4" rx="6.4" ry="2.3" fill="rgba(20,28,40,.32)"/>'
         f'<path d="M24 38c-1.2-5.1-9.2-9.2-9.2-16.3a9.2 9.2 0 0 1 18.4 0c0 7.1-8 11.2-9.2 16.3z" fill="{PIN}" stroke="#fff" stroke-width="1.9"/>'
         '<circle cx="24" cy="21.8" r="3.6" fill="#fff"/></svg>')
# a filled folded map, white on blue, with its folds in the blue (inline styles, so the tile's outline styles do not apply)
MAPSIGN = ('<path style="fill:#fff;stroke:#fff;stroke-width:1.4;stroke-linejoin:round" d="M3.4 6.6 9 4.3l6 2.4 5.6-2.3v13.3L15 20l-6-2.4-5.6 2.3z"/>'
           '<path style="fill:none;stroke:#1F78D1;stroke-width:1.7;stroke-linecap:round" d="M9 5.2v12M15 7.6V19"/>')

d = get('hvt-doc')
a = d.index('var MAPART='); b = d.index(';\nfunction svg(p,c){', a)
assert d.count('var MAPART=') == 1
d = d[:a] + 'var MAPART=' + json.dumps(MAP) + ', MAPSIGN=' + json.dumps(MAPSIGN) + ', THUMB=' + json.dumps(THUMB) + d[b:]   # 6.02: clearer colours
d = drep(d, "@keyframes mpP{0%{transform:scale(.5);opacity:.45}100%{transform:scale(3.2);opacity:0}}",
            "@keyframes mpP{0%{transform:scale(.6);opacity:.85}100%{transform:scale(3.4);opacity:0}}   /* 6.02: a red ring, not a pale disc */")
d = drep(d, ".maps .ci{background:#4FA6F2;color:#fff;margin-top:1px}",
            ".maps .ci{background:#1F78D1;color:#fff;margin-top:1px}   /* 6.02: a stronger blue */")
d = drep(d, ".maps .ci svg{width:23px;height:23px}", ".maps .ci svg{width:26px;height:26px}")
d = drep(d, ".maps .mp{display:block;height:var(--mh,84px);border-bottom:1px solid rgba(15,42,61,.08)}",
            ".maps .mp{display:block;height:var(--mh,84px);border-bottom:1px solid rgba(15,42,61,.14)}")
d = drep(d, ".maps .th{display:none;flex:none;width:52px;height:52px;border-radius:12px;overflow:hidden;box-shadow:inset 0 0 0 1px rgba(15,42,61,.1)}",
            ".maps .th{display:none;flex:none;width:52px;height:52px;border-radius:12px;overflow:hidden;box-shadow:0 0 0 1px rgba(15,42,61,.16)}")
put('hvt-doc', d)

# ---------- revision history: a mock-up row above the 6.01 row ----------
a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.01</span>')
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">15 Dec 2026</span>'
       '<span class="rv5-p">Mock-up: the map on the Health Visiting team’s card is clearer, in stronger colours (a yellow main '
       'road, green parks, a blue river, a larger red pin), and the map sign is a filled white map on a stronger blue</span></span></div></li>')
s = s[:a] + ROW + s[a:]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
