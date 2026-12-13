"""Mock-up 5.71: from mock-up 5.70. David, 13 Dec 2026: "Review all icons so that they are clear".
All 50 icons in the nine presentations were drawn beside the words they go with (see CHANGELOG). Six were not clear:

 - The pause symbol inside the welcome's words ("Tap [pause] to pause") was invisible in the Professional look (a dark
   outline over its white bars): it is now white on the teal-blue circle, like the Pause button.
 - "Go at your own pace" (welcome): a pause sign in a rounded box (it read as a battery or a switch) -> a pause sign in a circle.
 - App (Help with the App, GM Early Years App Support, App Support's heading ring): a phone, the same as "My mobile number has
   changed" -> four app tiles, the sign for an app.
 - "Let's sort it out" (Troubleshooting's heading ring): crossed tools that read as tweezers -> one spanner.
 - "Contact someone" (welcome): a person with sound waves, which read as "speaking" -> a phone handset.
 - "Other formats" (large print, easy read, other languages): a page with a magnifying glass, which read as "search" -> the
   text-size sign (a large and a small A).
The other 44 are standard signs that match their words and are unchanged.
The shared design and Who can help are rebuilt from scripts/present571 (words from present567; the Professional look from
present571/pro.css). Before you sign in and How to sign in are unchanged.
Writes preview/mockup-5.71.html and releases/GM_Early_Years_App_iPhone_v5.71.html.
usage: python3 scripts/make571.py releases/GM_Early_Years_App_iPhone_v5.70.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.71', '5.70'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.70</span>.*?</li>', s).group(0)
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: clearer icons (app, spanner, phone, text size, pause) and a visible pause symbol in the Professional look') + old_row)


def put(doc_id, html):
    global s
    tag = f'<script type="application/json" id="{doc_id}">'
    a = s.index(tag) + len(tag); b = s.index('</script>', a)
    s = s[:a] + json.dumps(html, ensure_ascii=False).replace('</', '<\\/') + s[b:]


guide_fonts = list(dict.fromkeys(f for f in re.findall(r'@font-face\s*\{[^}]*\}', s) if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)))[:2]
assert len(guide_fonts) == 2
starts = [(m.start(), m.group(1)) for m in re.finditer(r'<section class="screen" id="([^"]+)"', s)]
def page(i):
    k = [n for n, (p, x) in enumerate(starts) if x == i][0]; return s[starts[k][0]:starts[k + 1][0]]
D = ROOT / 'scripts' / 'present571'
WORDS = ROOT / 'scripts' / 'present567'
PRO = (D / 'pro.css').read_text(encoding='utf-8')
LISTEN = ("<script>/* mock-up 5.68: the guide sets the look chosen in Settings */\n"
          "addEventListener('message',function(e){ var m=e.data||{}; if(e.source!==window.parent||m.act!=='skin') return;\n"
          " if(m.skin==='pro') document.documentElement.setAttribute('data-skin','pro'); else document.documentElement.removeAttribute('data-skin'); });\n"
          "</script>\n")
skin = lambda h: h.replace('</head>', '<style>\n' + PRO + '</style>\n' + LISTEN + '</head>')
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
put('hvt-doc', skin(TEAM.replace('/*FONTS*/', '\n'.join(guide_fonts)).replace('/*EMBED*/false', 'true').replace('{{VERSION}}', V)
                    .replace('/*TEAMS*/{}', json.dumps(TEAMS, ensure_ascii=False).replace('</', '<\\/'))))

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
