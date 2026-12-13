"""Mock-up 5.70: from mock-up 5.69. David, 13 Dec 2026, with screenshots from his iPhone 11 (How can we help? on two lines, the line
under it running through CHOOSE ONE): "Reviewing all titles". Then: "Should all titles be a single line or two?" - he chose
"One line, sentence case" with shorter headings for the long ones. Then: "Instead of enter email and password, change that to
enter credentials. Check whether it's referred to anywhere else and update there also."

 - Every presentation heading (all nine presentations) is 20 px, in sentence case (was capitals, sized per presentation from
   19 to 27 px), on one line. Only a heading too long for one line goes onto two (Support and contacts, on the smallest iPhones).
 - The heading's room is the same on every screen of a presentation (as tall as its tallest heading), so the line under it never
   moves and never runs through the heading (it did when a later part had a two-line heading).
 - Shorter headings (the full names stay in the step lists and progress labels):
   How to sign in: Activation Link, NHS login, Security code, App code; Before you sign in: Activation Link, Your NHS login.
 - How to sign in's step 3 and Check your NHS login's step 2 are "Enter credentials" everywhere they are named (the step,
   the How to sign in page's step data and list, the whole-sign-in video, the step page and its picture label). Sentences that say
   what to type (your NHS login email address and password) are unchanged.
The shared design and Who can help are rebuilt from scripts/present570 (words from present567; the Professional look from
present570/pro.css); Before you sign in and How to sign in are changed in place.
Writes preview/mockup-5.70.html and releases/GM_Early_Years_App_iPhone_v5.70.html.
usage: python3 scripts/make570.py releases/GM_Early_Years_App_iPhone_v5.69.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.70', '5.69'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


# ---------- 1. version ----------
ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.69</span>.*?</li>', s).group(0)
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: every presentation heading 20 px, in sentence case, on one line; Enter credentials') + old_row)

# ---------- 2. "Enter credentials", everywhere the step is named (outside the presentations) ----------
rep('data-title="Step 2 · Enter email and password"', 'data-title="Step 2 · Enter credentials"')
rep('<span class="vh">Step 2 of 7: </span>Enter email and password</h1>', '<span class="vh">Step 2 of 7: </span>Enter credentials</h1>')
rep('<b>NHS login · Step 2 of 7</b><span>Email and password</span>', '<b>NHS login · Step 2 of 7</b><span>Enter credentials</span>')
rep('aria-label="Step 3: Enter your email and password"', 'aria-label="Step 3: Enter credentials"')
rep('"title": "Enter your email and password", "id": "step-5"', '"title": "Enter credentials", "id": "step-5"')
rep('{"t": "Enter your email and password", "s": 24.5', '{"t": "Enter credentials", "s": 24.5')
rep('"title": "Enter email and password", "label": "Step 3 of 6: Enter email and password, 3 tasks", "vlabel": "Video of step 3 of 6: Enter email and password"',
    '"title": "Enter credentials", "label": "Step 3 of 6: Enter credentials, 3 tasks", "vlabel": "Video of step 3 of 6: Enter credentials"')
rep('"Sign in with NHS login", "Enter email and password", "Enter the security code"', '"Sign in with NHS login", "Enter credentials", "Enter the security code"')


# ---------- 3. the presentations ----------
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


# Before you sign in: sentence case, 20 px (the same in every part), two shorter headings
change('bys-doc', [
    ('font:800 var(--hs,26px)/1.12 Montserrat,sans-serif;text-transform:uppercase;letter-spacing:.012em;white-space:nowrap;overflow:hidden;padding:0 .02em .06em}',
     'font:800 var(--hs,26px)/1.12 Montserrat,sans-serif;letter-spacing:0;white-space:nowrap;overflow:hidden;padding:0 .02em .06em}'),
    ('Z.hsz=Math.max(18,Math.min(common,sizes[p]));', 'Z.hsz=Math.min(20,Math.min.apply(null,sizes));   /* from 5.70: 20 px in every part */'),
    ("var letters=P.title.split(' ')", "var letters=(P.h||P.title).split(' ')"),
    ("<span class=\"vh\">Part '+(p+1)+': '+esc(P.title)+'</span>", "<span class=\"vh\">Part '+(p+1)+': '+esc(P.h||P.title)+'</span>"),
    ("{title:'Your own NHS login',", "{title:'Your own NHS login', h:'Your NHS login',"),
    ("{title:'Your Activation Link',", "{title:'Your Activation Link', h:'Activation Link',"),
])
# How to sign in: the same, four shorter headings, and step 3 is Enter credentials
change('hsi-doc', [
    ('font:800 var(--hs,26px)/1.1 Montserrat,sans-serif;text-transform:uppercase;letter-spacing:.012em;padding:0 .02em}',
     'font:800 var(--hs,26px)/1.1 Montserrat,sans-serif;letter-spacing:0;padding:0 .02em}'),
    ('var common=Math.max(19,Math.floor(Math.min.apply(null,plan.map(function(x){return x.size}))*10)/10);', 'var common=20;   /* from 5.70: 20 px in every step */'),
    ("var words=P.title.split(' ');", "var words=(P.h||P.title).split(' ');"),
    ("<span class=\"vh\">Step '+(p+1)+': '+esc(P.title)+'</span>", "<span class=\"vh\">Step '+(p+1)+': '+esc(P.h||P.title)+'</span>"),
    ("{title:'Open your Activation Link',", "{title:'Open your Activation Link', h:'Activation Link',"),
    ("{title:'Sign in with NHS login',", "{title:'Sign in with NHS login', h:'NHS login',"),
    ("{title:'Enter email and password',", "{title:'Enter credentials',"),
    ("{title:'Enter the security code',", "{title:'Enter the security code', h:'Security code',"),
    ("{title:'Enter your App code',", "{title:'Enter your App code', h:'App code',"),
])

# the shared design (six) and Who can help: rebuilt, with the Professional look
guide_fonts = list(dict.fromkeys(f for f in re.findall(r'@font-face\s*\{[^}]*\}', s) if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)))[:2]
assert len(guide_fonts) == 2
starts = [(m.start(), m.group(1)) for m in re.finditer(r'<section class="screen" id="([^"]+)"', s)]
def page(i):
    k = [n for n, (p, x) in enumerate(starts) if x == i][0]; return s[starts[k][0]:starts[k + 1][0]]
D = ROOT / 'scripts' / 'present570'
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

assert 'nter email and password' not in s and 'nter your email and password' not in s
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
