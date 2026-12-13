"""Mock-up 5.69: from mock-up 5.68. The navigation review (Docs: "Moving round the guide: a navigation review", 13 Dec 2026)
recommended one bar on every screen; David: "Yes, please" to building it for seven presentations.

 - Seven presentations (the welcome, Troubleshooting, Support and contacts, Help with NHS login, Check your NHS login,
   GM Early Years App Support, Who can help) have one bar on every screen: Back · Pause or Contents · Next.
   The five media symbols have gone. The middle button is Pause (or Play) while something plays and Contents otherwise.
 - Back always goes back one screen; on a presentation's first screen it goes to the page you came from (the guide's
   own Back when there is none). Next always goes on one screen at once, even while the points are typing; after the
   last screen it goes to the guide's next page.
 - Moving on by itself stays: Next fills from the left as the screen counts down (it was the ring on Carry on), and Pause
   stops it. The Carry on buttons inside the screens have gone (Check your NHS login's Skip button stays).
 - Contents is at the top right of every one of the seven, in place of Home.
 - Choice cards and answers start on one fixed line under the heading and fade in at once (they were centred, and rose
   in one by one).
Before you sign in and How to sign in are unchanged here (mock-up 5.70).
The seven are rebuilt from scripts/present569 (choose.html, team.html; words from present567, teams from present548), and
get the Professional look again (present569/pro.css, the listener as in make568).
Writes preview/mockup-5.69.html and releases/GM_Early_Years_App_iPhone_v5.69.html.
usage: python3 scripts/make569.py releases/GM_Early_Years_App_iPhone_v5.68.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.69', '5.68'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


# ---------- 1. version ----------
ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.68</span>.*?</li>', s).group(0)
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: one bar on every screen of seven presentations: Back, Pause or Contents, Next') + old_row)

# ---------- 2. the seven presentations, rebuilt, with the Professional look ----------
guide_fonts = list(dict.fromkeys(f for f in re.findall(r'@font-face\s*\{[^}]*\}', s) if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)))[:2]
assert len(guide_fonts) == 2
starts = [(m.start(), m.group(1)) for m in re.finditer(r'<section class="screen" id="([^"]+)"', s)]
def page(i):
    k = [n for n, (p, x) in enumerate(starts) if x == i][0]; return s[starts[k][0]:starts[k + 1][0]]
D = ROOT / 'scripts' / 'present569'
WORDS = ROOT / 'scripts' / 'present567'
PRO = (D / 'pro.css').read_text(encoding='utf-8')
LISTEN = ("<script>/* mock-up 5.68: the guide sets the look chosen in Settings */\n"
          "addEventListener('message',function(e){ var m=e.data||{}; if(e.source!==window.parent||m.act!=='skin') return;\n"
          " if(m.skin==='pro') document.documentElement.setAttribute('data-skin','pro'); else document.documentElement.removeAttribute('data-skin'); });\n"
          "</script>\n")


def skin(h):
    assert h.count('</head>') == 1
    return h.replace('</head>', '<style>\n' + PRO + '</style>\n' + LISTEN + '</head>')


def put(doc_id, html):
    global s
    tag = f'<script type="application/json" id="{doc_id}">'
    a = s.index(tag) + len(tag); b = s.index('</script>', a)
    s = s[:a] + json.dumps(html, ensure_ascii=False).replace('</', '<\\/') + s[b:]


CHOOSE = (D / 'choose.html').read_text(encoding='utf-8')
for doc_id, words in (('wel-doc', 'welcome'), ('tsh-doc', 'troubleshooting'), ('sup-doc', 'support'), ('nhs-doc', 'nhs'),
                      ('chk-doc', 'check'), ('gmd-doc', 'gmdp')):
    w = json.loads((WORDS / f'words-{words}.json').read_text(encoding='utf-8'))
    for P in w['parts']:
        if P.get('shot'):
            m = re.search(r'<img class="shot" alt="([^"]*)" src="(data:image/[^"]+)"', page(P['shot'])); assert m, P['shot']
            P['alt'] = m.group(1).replace('&amp;', '&'); P['shot'] = m.group(2)
    put(doc_id, skin(CHOOSE.replace('/*FONTS*/', '\n'.join(guide_fonts)).replace('/*EMBED*/false', 'true').replace('{{VERSION}}', V)
                     .replace('{{TITLE}}', w['title']).replace('/*WORDS*/null', json.dumps(w, ensure_ascii=False))))
TEAM = (D / 'team.html').read_text(encoding='utf-8')
TEAMS = json.loads((ROOT / 'scripts' / 'present548' / 'teams.json').read_text(encoding='utf-8'))
for mark in ('/*FONTS*/', '/*EMBED*/false', '/*TEAMS*/{}'):
    assert TEAM.count(mark) == 1, mark
put('hvt-doc', skin(TEAM.replace('/*FONTS*/', '\n'.join(guide_fonts)).replace('/*EMBED*/false', 'true').replace('{{VERSION}}', V)
                    .replace('/*TEAMS*/{}', json.dumps(TEAMS, ensure_ascii=False).replace('</', '<\\/'))))

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
