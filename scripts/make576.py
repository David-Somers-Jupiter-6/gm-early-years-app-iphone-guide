"""Mock-up 5.76: from mock-up 5.75. David, 13 Dec 2026: "the contents shortcut that's in the title bar. How about making that
just a hamburger, and making the hamburger a bit larger, but only large enough so that you can actually get the large titles.
How large could we get if we did that?"

 - The Contents button at the top right of every presentation is now the hamburger sign only (no word), 44 px square (the
   smallest comfortable size to tap), with a larger sign (24 px, was 19 px). It was 64 px wide with the word "Contents".
 - Before you sign in and How to sign in get the same button in place of Home (it opens Contents, as in the other seven).
 - Every heading keeps 8 px clear of the button, so the heading gets 20 px more room in the seven and 10 px more in
   Before you sign in and How to sign in. All nine now have exactly the same room, so they size from it directly.
 - Headings are still one size on every screen of every presentation on a given iPhone (the largest that keeps every heading
   on one line, at most 24 px). They become larger: about 20 px on iPhones 375 px wide (was 18.4), 22.4 px at 414 and 24 px
   at 430 and 440.
Every presentation is changed in place; scripts/present576 = present575 with the same change, for later builds.
Writes preview/mockup-5.76.html and releases/GM_Early_Years_App_iPhone_v5.76.html.
usage: python3 scripts/make576.py releases/GM_Early_Years_App_iPhone_v5.75.html"""
import json, re, sys, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.76', '5.75'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.75</span>.*?</li>', s).group(0)
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: the Contents button is a hamburger sign only, so every presentation heading is larger') + old_row)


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


HAM = '<path d="M4 6.5h16"/><path d="M4 12h16"/><path d="M4 17.5h16"/>'
# the seven built from the shared designs
SHARED = [
    ('html.embed #bx{width:64px;padding:1px 0 0}   /* the word Contents is 55 px at 11 px */',
     'html.embed #bx{width:44px;height:44px;padding:0;border-radius:13px;top:calc(env(safe-area-inset-top) + 10px)}   /* from 5.76: the hamburger sign only, 44 px */\n'
     'html.embed #bx svg{width:24px;height:24px;stroke-width:2.4}'),
    ('.embed .hd{right:calc(var(--pad) + 64px)}   /* 5.70: 8 px clear of Contents */',
     '.embed .hd{right:calc(var(--pad) + 44px)}   /* 5.76: 8 px clear of the Contents button (44 px) */'),
    ("bx.innerHTML=svg('" + HAM + "')+'<span>Contents</span>';", "bx.innerHTML=svg('" + HAM + "');"),
]
for doc_id in ('wel-doc', 'tsh-doc', 'sup-doc', 'nhs-doc', 'chk-doc', 'gmd-doc', 'hvt-doc'):
    change(doc_id, SHARED)

# Before you sign in and How to sign in: the same button, in place of Home, and the same room for the heading
STYLE = ('<style>/* from 5.76: the Contents button, as in every presentation: the hamburger sign only, 44 px */\n'
         'html.embed #bx{width:44px;height:44px;padding:0;border-radius:13px;top:calc(env(safe-area-inset-top) + 10px)} html.embed #bx svg{width:24px;height:24px;stroke-width:2.4}</style>\n')
HOME_SVG = ('bx.setAttribute(\'aria-label\',\'Home: the front of the guide\'); bx.innerHTML=\'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3.5 11.2 12 4l8.5 7.2"/>'
            '<path d="M6 9.4V20h12V9.4"/><path d="M10 20v-5.5h4V20"/></svg><span>Home</span>\';')
HAM_SVG = 'bx.setAttribute(\'aria-label\',\'Contents\'); bx.innerHTML=\'<svg viewBox="0 0 24 24" aria-hidden="true">' + HAM + '</svg>\';'
change('bys-doc', [
    ('.hd{right:calc(var(--pad) + 54px)}', '.hd{right:calc(var(--pad) + 44px)}'),
    (HOME_SVG, HAM_SVG),
    ("bx.addEventListener('click',function(){ setPlay(false); tell({act:'home'}); });", "bx.addEventListener('click',function(){ setPlay(false); tell({act:'contents'}); });"),
    ('Z.hsz=capSize(Z.hd.getBoundingClientRect().right-Z.hd.querySelector(".hx").getBoundingClientRect().left-10);',
     'Z.hsz=capSize(Z.hd.getBoundingClientRect().right-Z.hd.querySelector(".hx").getBoundingClientRect().left);   /* 5.76: the same room as every presentation */'),
    ('</head>', STYLE + '</head>'),
])
change('hsi-doc', [
    ('.hd{right:calc(var(--pad) + 54px)}', '.hd{right:calc(var(--pad) + 44px)}'),
    (HOME_SVG, HAM_SVG),
    ("bx.addEventListener('click',function(){ setPlay(false); tell({act:'go',id:'cover'}); });", "bx.addEventListener('click',function(){ setPlay(false); tell({act:'contents'}); });"),
    ('var common=capSize(avail0-10);', 'var common=capSize(avail0);   /* 5.76: the same room as every presentation */'),
    ('</head>', STYLE + '</head>'),
])

# the seven carry the guide's version in their own title and VERSION (they still said 5.73)
for doc_id in ('wel-doc', 'tsh-doc', 'sup-doc', 'nhs-doc', 'chk-doc', 'gmd-doc', 'hvt-doc'):
    d = get(doc_id); n1 = len(re.findall(r" · 5\.7\d · ", d)); n2 = len(re.findall(r"VERSION\s*=\s*'5\.7\d'", d)); assert n1 == 1 and n2 == 1, (doc_id, n1, n2)
    d = re.sub(r" · 5\.7\d · ", f" · {V} · ", d); d = re.sub(r"(VERSION\s*=\s*)'5\.7\d'", lambda m: m.group(1) + f"'{V}'", d); put(doc_id, d)

# the designs, for later builds
P6 = ROOT / 'scripts' / 'present576'
if P6.exists(): shutil.rmtree(P6)
shutil.copytree(ROOT / 'scripts' / 'present575', P6)
for name in ('choose.html', 'team.html'):
    f = P6 / name; x = f.read_text(encoding='utf-8')
    for a2, b2 in SHARED:
        assert x.count(a2) == 1, (name, a2[:60]); x = x.replace(a2, b2)
    f.write_text(x, encoding='utf-8')

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
