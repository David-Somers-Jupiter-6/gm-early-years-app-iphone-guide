"""Mock-up 5.66: from mock-up 5.65. David, 13 Dec 2026: "From the get in touch page, update and rename GMDP support team to GM
Early Years App Support. On navigation to the page update with the new design. Update the page with something professional
like... Title: GM Early Years App Support. Body: For problems with the GM Early Years App please contact the Greater
Manchester Digital Platform (GMDP) Support Team, by select an option below. Selections including: Unable to sign in to an
account / Contact details incorrect or changed / Something else?"

 - The page s5-gmdp is renamed GM Early Years App Support (its title, its card on Get in touch, its row on the Support and
   contacts page). Places that name the team itself ("Email the GMDP Support Team", the guide's owner) are unchanged.
 - The page is now a presentation (scripts/present566/choose.html, words-gmdp.json): title card (Support and contacts ·
   App Support · GM Early Years App), then "For problems with the GM Early Years App, contact the Greater Manchester Digital
   Platform (GMDP) Support Team. Choose an option below." and three cards: Unable to sign in to an account / Contact details
   incorrect or changed / Something else?. Each leads to What to do: email the GMDP Support Team and what to tell them, the
   page's own "don't send passwords, security codes or NHS numbers", and an Email GMDP Support tile (the email app opens with
   the address and a subject line). Unable to sign in also has "Problem with NHS login?" (the page says GMDP cannot set up or
   troubleshoot NHS login accounts). Done goes back to Get in touch.
Writes preview/mockup-5.66.html and releases/GM_Early_Years_App_iPhone_v5.66.html.
usage: python3 scripts/make566.py releases/GM_Early_Years_App_iPhone_v5.65.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.66', '5.65'
NAME = 'GM Early Years App Support'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


# ---------- 1. version ----------
ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.65</span>.*?</li>', s).group(0)
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(f"var VERSION='{OLD}'", f"var VERSION='{V}'", 6)
for t in ('Your Health Visiting team', 'Welcome', 'Troubleshooting', 'Support and contacts', 'Help with NHS login', 'Check your NHS login'):
    rep(f'<title>{t} · {OLD} ·', f'<title>{t} · {V} ·')
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: GMDP Support Team renamed GM Early Years App Support, as a presentation with three choices') + old_row)

# ---------- 2. the name: the page's own title, its row on Support and contacts, its card on Get in touch ----------
starts = [(m.start(), m.group(1)) for m in re.finditer(r'<section class="screen[^"]*" id="([^"]+)"', s)]
def span(i):
    k = [n for n, (p, x) in enumerate(starts) if x == i][0]; return starts[k][0], starts[k + 1][0]
a, b = span('s5-gmdp'); pg = s[a:b]
for x, y in (('data-title="GMDP Support Team" aria-label="GMDP Support Team"', f'data-title="{NAME}" aria-label="{NAME}"'),
             ('<h1 class="eyt-h" tabindex="-1">GMDP Support Team</h1>', f'<h1 class="eyt-h" tabindex="-1">{NAME}</h1>')):
    assert pg.count(x) == 1, x; pg = pg.replace(x, y)
s = s[:a] + pg + s[b:]
a, b = span('s5'); pg = s[a:b]
x = '<span class="tx"><span class="ti">GMDP Support Team</span>'
assert pg.count(x) == 1 and pg.index(x) > pg.index('href="#s5-gmdp"'); pg = pg.replace(x, f'<span class="tx"><span class="ti">{NAME}</span>')
s = s[:a] + pg + s[b:]
tag = '<script type="application/json" id="sup-doc">'
a = s.index(tag) + len(tag); b = s.index('</script>', a)
d = json.loads(s[a:b].replace('<\\/', '</'))
x = '"t": "GMDP Support Team", "d": "Help with the App, once NHS login works."'
assert d.count(x) == 1; d = d.replace(x, f'"t": "{NAME}", "d": "Help with the App, once NHS login works."')
s = s[:a] + json.dumps(d, ensure_ascii=False).replace('</', '<\\/') + s[b:]

# ---------- 3. the page is a presentation ----------
guide_fonts = list(dict.fromkeys(f for f in re.findall(r'@font-face\s*\{[^}]*\}', s) if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)))[:2]
assert len(guide_fonts) == 2
TPL = (ROOT / 'scripts' / 'present566' / 'choose.html').read_text(encoding='utf-8')
w = json.loads((ROOT / 'scripts' / 'present566' / 'words-gmdp.json').read_text(encoding='utf-8'))
doc = (TPL.replace('/*FONTS*/', '\n'.join(guide_fonts)).replace('/*EMBED*/false', 'true').replace('{{VERSION}}', V)
       .replace('{{TITLE}}', w['title']).replace('/*WORDS*/null', json.dumps(w, ensure_ascii=False)))
rep(tag, '<script type="application/json" id="gmd-doc">' + json.dumps(doc, ensure_ascii=False).replace('</', '<\\/') + '</script>' + tag)
rep('html.chk-ov-open,html.chk-ov-open body{overflow:hidden!important}\nhtml.chk-pres #app #step-a{visibility:hidden!important}\n',
    'html.chk-ov-open,html.chk-ov-open body{overflow:hidden!important}\nhtml.chk-pres #app #step-a{visibility:hidden!important}\n'
    '/* mock-up 5.66: GM Early Years App Support is a presentation */\n'
    '#gmd-ov{position:fixed;left:0;right:0;top:0;height:100vh;height:100dvh;z-index:2147483000;display:none;background:#07111B;\n'
    '  padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left);box-sizing:border-box}\n'
    '#gmd-ov.on{display:block}\n#gmd-ov iframe{display:block;width:100%;height:100%;border:0;background:#07111B}\n'
    'html.gmd-ov-open,html.gmd-ov-open body{overflow:hidden!important}\nhtml.gmd-pres #app #s5-gmdp{visibility:hidden!important}\n')
rep("""    back:['s5-hv','s5-2','s3']});""",
    """    back:['s5-hv','s5-2','s3']});
  // from 5.66: GM Early Years App Support (Done: back to Get in touch)
  chooser({sec:'s5-gmdp',doc:'gmd-doc',ov:'gmd-ov',cls:'gmd-pres',label:'"""+NAME+"""',go:['s5-2'],done:'s5',back:['s5-2']});""")

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
