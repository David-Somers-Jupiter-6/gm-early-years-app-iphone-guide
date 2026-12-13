"""Mock-up 5.73: from mock-up 5.72. David, 13 Dec 2026: "Support and contacts should be Support Contacts".

 - The page and presentation "Support and contacts" is called "Support Contacts" everywhere it is named: Contents, the
   cover list, the page's title box and stage line, the presentation's own heading and page title, the GM Early Years App
   Support presentation's title card and bar label, and the name a screen reader hears when it opens.
 - Earlier rows in the revision history keep the old name (they describe what happened then).
 - In capitals, SUPPORT CONTACTS is narrower than THE ACCOUNT HOLDER, so it now joins the headings that set the size
   (HEADS): it is on one line on every iPhone and no heading changes size.
The shared design and Who can help are rebuilt from scripts/present573 (words from present573, now the words' home;
Professional look from present573/pro.css); Before you sign in and How to sign in get the new heading list in place.
Writes preview/mockup-5.73.html and releases/GM_Early_Years_App_iPhone_v5.73.html.
usage: python3 scripts/make573.py releases/GM_Early_Years_App_iPhone_v5.72.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.73', '5.72'
OLDN, NEWN = 'Support and contacts', 'Support Contacts'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.72</span>.*?</li>', s).group(0)
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: Support Contacts is the new name for Support and contacts, everywhere it is named') + old_row)

# ---------- the guide's own pages ----------
rep(f'</span>{OLDN}</li>', f'</span>{NEWN}</li>')                                          # the cover's list
rep(f'<span class="ti">4 · {OLDN}</span>', f'<span class="ti">4 · {NEWN}</span>')          # Contents
rep(f'<b style="font-size:18px">4 · {OLDN}</b>', f'<b style="font-size:18px">4 · {NEWN}</b>')
rep(f'data-title="{OLDN}"', f'data-title="{NEWN}"')                                        # the page (s5)
rep(f'<span class="st-n">Stage 4 · </span>{OLDN}</span>', f'<span class="st-n">Stage 4 · </span>{NEWN}</span>', 5)
rep(f'<h1 class="eyt-h" tabindex="-1">{OLDN}</h1>', f'<h1 class="eyt-h" tabindex="-1">{NEWN}</h1>')
rep(f"label:'{OLDN}'", f"label:'{NEWN}'")                                                  # what a screen reader hears


def get(doc_id):
    tag = f'<script type="application/json" id="{doc_id}">'
    a = s.index(tag) + len(tag); b = s.index('</script>', a)
    return json.loads(s[a:b])


def put(doc_id, html):
    global s
    tag = f'<script type="application/json" id="{doc_id}">'
    a = s.index(tag) + len(tag); b = s.index('</script>', a)
    s = s[:a] + json.dumps(html, ensure_ascii=False).replace('</', '<\\/') + s[b:]


# ---------- every heading the guide shows: from 5.73 all of them ----------
WORDS = ROOT / 'scripts' / 'present573'
WSETS = {}
for words in ('welcome', 'troubleshooting', 'support', 'nhs', 'check', 'gmdp'):
    WSETS[words] = json.loads((WORDS / f'words-{words}.json').read_text(encoding='utf-8'))
heads = [P['title'] for w in WSETS.values() for P in w['parts']]
heads += ['Who can help', 'Your area', 'Your team']
for doc_id in ('bys-doc', 'hsi-doc'):
    d = get(doc_id)
    for m in re.finditer(r"\{title:'([^']+)'(?:, h:'([^']+)')?,", d):
        heads.append(m.group(2) or m.group(1))
HEADS = list(dict.fromkeys(heads))
assert NEWN in HEADS and OLDN not in HEADS and 'The account holder' in HEADS and len(HEADS) == 28, HEADS
OLD_HEADS = [h for h in HEADS if h != NEWN]


def change(doc_id, reps):
    d = get(doc_id)
    for a, b in reps:
        assert d.count(a) == 1, (doc_id, a[:90], d.count(a)); d = d.replace(a, b)
    put(doc_id, d)


for doc_id in ('bys-doc', 'hsi-doc'):
    change(doc_id, [('var HEADS=' + json.dumps(OLD_HEADS, ensure_ascii=False) + ';', 'var HEADS=' + json.dumps(HEADS, ensure_ascii=False) + ';'),
                    ("on one line in the heading's room */", "on one line in the heading's room (from 5.73 Support Contacts too) */")])

# ---------- the shared design (six) and Who can help: rebuilt, with the Professional look ----------
guide_fonts = list(dict.fromkeys(f for f in re.findall(r'@font-face\s*\{[^}]*\}', s) if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)))[:2]
assert len(guide_fonts) == 2
starts = [(m.start(), m.group(1)) for m in re.finditer(r'<section class="screen" id="([^"]+)"', s)]
def page(i):
    k = [n for n, (p, x) in enumerate(starts) if x == i][0]; return s[starts[k][0]:starts[k + 1][0]]
D = ROOT / 'scripts' / 'present573'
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

# ---------- nothing a carer sees still has the old name (the revision history and code notes aside) ----------
for doc_id in ('wel-doc', 'tsh-doc', 'sup-doc', 'nhs-doc', 'chk-doc', 'gmd-doc', 'hvt-doc', 'bys-doc', 'hsi-doc'):
    d = get(doc_id)
    left = [d[m.start() - 70:m.end()] for m in re.finditer(OLDN, d)]
    assert all('from 5.67' in x or '/*' in x for x in left), (doc_id, left)
doc_spans = [(m.start(), s.index('</script>', m.end())) for m in re.finditer(r'<script type="application/json" id="[a-z]+-doc">', s)]
for m in re.finditer(OLDN, s):
    if any(a <= m.start() < b for a, b in doc_spans): continue
    near = s[m.start() - 200:m.end() + 20]
    assert 'rv5-p' in near or '/*' in near, near
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB;', len(HEADS), 'headings')
