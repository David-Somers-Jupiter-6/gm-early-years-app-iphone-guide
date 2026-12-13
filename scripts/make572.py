"""Mock-up 5.72: from mock-up 5.71. David, 13 Dec 2026, on 5.70's sentence-case headings: "It doesn't look as good now that the
titles are not capitals."

 - Every heading in all nine presentations is in capitals again.
 - One size on every screen of every presentation on a given iPhone: the largest that keeps every heading in the guide on one
   line (capSize(room) over HEADS, at most 24 px): about 17.4 px on the smallest iPhones, 19.8 px on the iPhone 11 and 21.9 px
   on the largest. "Support and contacts" takes two lines where it must, with its room set aside (as in 5.70).
 - Everything else from 5.70 stays: the heading's room is the same on every screen (the line under it never moves), the
   shorter headings, "Enter credentials", and nothing touching the line under the heading or the Contents button.
 - Before you sign in and How to sign in have a narrower Home button, so their heading room is 10 px wider: they size from
   their room less 10 px, so the size is the same as in the other seven.
The shared design and Who can help are rebuilt from scripts/present572 (words from present567; Professional look from
present572/pro.css); Before you sign in and How to sign in are changed in place.
Writes preview/mockup-5.72.html and releases/GM_Early_Years_App_iPhone_v5.72.html.
usage: python3 scripts/make572.py releases/GM_Early_Years_App_iPhone_v5.71.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.72', '5.71'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.71</span>.*?</li>', s).group(0)
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: presentation headings in capitals again, one size on every screen, on one line') + old_row)


def get(doc_id):
    tag = f'<script type="application/json" id="{doc_id}">'
    a = s.index(tag) + len(tag); b = s.index('</script>', a)
    return json.loads(s[a:b])


def put(doc_id, html):
    global s
    tag = f'<script type="application/json" id="{doc_id}">'
    a = s.index(tag) + len(tag); b = s.index('</script>', a)
    s = s[:a] + json.dumps(html, ensure_ascii=False).replace('</', '<\\/') + s[b:]


# ---------- every heading the guide shows (Support and contacts aside, which may take two lines) ----------
WORDS = ROOT / 'scripts' / 'present567'
WSETS = {}
for words in ('welcome', 'troubleshooting', 'support', 'nhs', 'check', 'gmdp'):
    WSETS[words] = json.loads((WORDS / f'words-{words}.json').read_text(encoding='utf-8'))
heads = [P['title'] for w in WSETS.values() for P in w['parts']]
heads += ['Who can help', 'Your area', 'Your team']
for doc_id in ('bys-doc', 'hsi-doc'):
    d = get(doc_id)
    for m in re.finditer(r"\{title:'([^']+)'(?:, h:'([^']+)')?,", d):
        heads.append(m.group(2) or m.group(1))
HEADS = [h for h in dict.fromkeys(heads) if h != 'Support and contacts']
assert 'Enter credentials' in HEADS and 'Activation Link' in HEADS and 'The account holder' in HEADS and len(HEADS) >= 25, HEADS
CAPSIZE = ("<script>/* from 5.72: headings in capitals, one size on every screen of every presentation on this iPhone: the largest that keeps\n"
           "   every heading in the guide on one line in the heading's room */\n"
           "var HEADS=" + json.dumps(HEADS, ensure_ascii=False) + ";\n"
           "function capSize(room){ var m=document.createElement('span'); m.style.cssText='position:absolute;left:-9999px;top:0;visibility:hidden;white-space:nowrap;font:800 20px Montserrat,sans-serif;text-transform:uppercase;letter-spacing:0;padding:0 .02em';\n"
           " document.body.appendChild(m); var s=24; HEADS.forEach(function(t){ m.textContent=t; s=Math.min(s,Math.floor(20*(room-1)/m.getBoundingClientRect().width*10)/10); }); document.body.removeChild(m); return s; }\n"
           "</script>\n")


def change(doc_id, reps):
    d = get(doc_id)
    for a, b in reps:
        assert d.count(a) == 1, (doc_id, a[:90], d.count(a)); d = d.replace(a, b)
    put(doc_id, d)


# Before you sign in and How to sign in: capitals, the same size (their room, less the 10 px the narrower Home button gives)
change('bys-doc', [
    ('font:800 var(--hs,26px)/1.12 Montserrat,sans-serif;letter-spacing:0;white-space:nowrap;overflow:hidden;padding:0 .02em .06em}',
     'font:800 var(--hs,26px)/1.12 Montserrat,sans-serif;text-transform:uppercase;letter-spacing:0;white-space:nowrap;overflow:hidden;padding:0 .02em .06em}'),
    ('Z.hsz=Math.min(20,Math.min.apply(null,sizes));   /* from 5.70: 20 px in every part */',
     'Z.hsz=capSize(Z.hd.getBoundingClientRect().right-Z.hd.querySelector(".hx").getBoundingClientRect().left-10);   /* from 5.72: capitals, the same size as every presentation */'),
    ('</head>', CAPSIZE + '</head>'),
])
change('hsi-doc', [
    ('font:800 var(--hs,26px)/1.1 Montserrat,sans-serif;letter-spacing:0;padding:0 .02em}',
     'font:800 var(--hs,26px)/1.1 Montserrat,sans-serif;text-transform:uppercase;letter-spacing:0;padding:0 .02em}'),
    ('var common=20;   /* from 5.70: 20 px in every step */', 'var common=capSize(avail0-10);   /* from 5.72: capitals, the same size as every presentation */'),
    ('</head>', CAPSIZE + '</head>'),
])

# ---------- the shared design (six) and Who can help: rebuilt, with the Professional look ----------
guide_fonts = list(dict.fromkeys(f for f in re.findall(r'@font-face\s*\{[^}]*\}', s) if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)))[:2]
assert len(guide_fonts) == 2
starts = [(m.start(), m.group(1)) for m in re.finditer(r'<section class="screen" id="([^"]+)"', s)]
def page(i):
    k = [n for n, (p, x) in enumerate(starts) if x == i][0]; return s[starts[k][0]:starts[k + 1][0]]
D = ROOT / 'scripts' / 'present572'
PRO = (D / 'pro.css').read_text(encoding='utf-8')
LISTEN = ("<script>/* mock-up 5.68: the guide sets the look chosen in Settings */\n"
          "addEventListener('message',function(e){ var m=e.data||{}; if(e.source!==window.parent||m.act!=='skin') return;\n"
          " if(m.skin==='pro') document.documentElement.setAttribute('data-skin','pro'); else document.documentElement.removeAttribute('data-skin'); });\n"
          "</script>\n")
skin = lambda h: h.replace('</head>', '<style>\n' + PRO + '</style>\n' + LISTEN + '</head>')
H = json.dumps(HEADS, ensure_ascii=False)
CHOOSE = (D / 'choose.html').read_text(encoding='utf-8'); assert CHOOSE.count('/*HEADS*/[]') == 1
for doc_id, words in (('wel-doc', 'welcome'), ('tsh-doc', 'troubleshooting'), ('sup-doc', 'support'), ('nhs-doc', 'nhs'),
                      ('chk-doc', 'check'), ('gmd-doc', 'gmdp')):
    w = json.loads(json.dumps(WSETS[words]))
    for P in w['parts']:
        if P.get('shot'):
            m = re.search(r'<img class="shot" alt="([^"]*)" src="(data:image/[^"]+)"', page(P['shot'])); assert m, P['shot']
            P['alt'] = m.group(1).replace('&amp;', '&'); P['shot'] = m.group(2)
    put(doc_id, skin(CHOOSE.replace('/*FONTS*/', '\n'.join(guide_fonts)).replace('/*EMBED*/false', 'true').replace('{{VERSION}}', V)
                     .replace('{{TITLE}}', w['title']).replace('/*HEADS*/[]', H).replace('/*WORDS*/null', json.dumps(w, ensure_ascii=False))))
TEAM = (D / 'team.html').read_text(encoding='utf-8'); assert TEAM.count('/*HEADS*/[]') == 1
TEAMS = json.loads((ROOT / 'scripts' / 'present548' / 'teams.json').read_text(encoding='utf-8'))
put('hvt-doc', skin(TEAM.replace('/*FONTS*/', '\n'.join(guide_fonts)).replace('/*EMBED*/false', 'true').replace('{{VERSION}}', V)
                    .replace('/*HEADS*/[]', H).replace('/*TEAMS*/{}', json.dumps(TEAMS, ensure_ascii=False).replace('</', '<\\/'))))

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB;', len(HEADS), 'headings')
