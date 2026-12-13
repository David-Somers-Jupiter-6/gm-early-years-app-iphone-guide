"""Mock-up 5.65: from mock-up 5.64. David, 13 Dec 2026 ("Yes please", after "What should be next: the 'Check my NHS login
details' walkthrough, or Help with the App?" - taken as the walkthrough first, which finishes NHS login).

Check your NHS login (the page step-a, opened by Help with NHS login's "Check my NHS login details") is now a presentation,
in place of its eight step pages, in the How to sign in style:
 - Step 1 Open NHS login: why (the same given name, surname and NHS number), open settings.login.nhs.uk in Safari (a tile that
   opens it), sign in with the same email and password.
 - Steps 2 to 7, each with its picture of the NHS login screen on the right (tap it to see it bigger) and its instruction and
   tip typed on the left, in the same words as its page: Sign in, Security code (with "Not asked? Step 6"), Find the code,
   Enter the code, Wait a moment, Your details.
 - How did it go?: My details match / Something is different / I couldn't sign in, then What to do: How to sign in (opens its
   presentation) / your Health Visiting team / the NHS login Help Centre and NHS login Support.
 - Done goes back to Help with NHS login. The pictures are the step pages' own (copied in when it is built).
The design is 5.64's, extended (scripts/present565/choose.html): a step can have a picture, a link tile and a skip button.
Writes preview/mockup-5.65.html and releases/GM_Early_Years_App_iPhone_v5.65.html.
usage: python3 scripts/make565.py releases/GM_Early_Years_App_iPhone_v5.64.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.65', '5.64'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


# ---------- 1. version ----------
ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.64</span>.*?</li>', s).group(0)
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(f"var VERSION='{OLD}'", f"var VERSION='{V}'", 5)
for t in ('Your Health Visiting team', 'Welcome', 'Troubleshooting', 'Support and contacts', 'Help with NHS login'):
    rep(f'<title>{t} · {OLD} ·', f'<title>{t} · {V} ·')
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: Check your NHS login is a step-by-step presentation with the pictures') + old_row)

# ---------- 2. the Check your NHS login presentation, with the step pages' own pictures ----------
starts = [(m.start(), m.group(1)) for m in re.finditer(r'<section class="screen[^"]*" id="([^"]+)"', s)]
def page(i):
    k = [n for n, (p, x) in enumerate(starts) if x == i][0]; return s[starts[k][0]:starts[k + 1][0]]
w = json.loads((ROOT / 'scripts' / 'present565' / 'words-check.json').read_text(encoding='utf-8'))
for P in w['parts']:
    if P.get('shot'):
        m = re.search(r'<img class="shot" alt="([^"]*)" src="(data:image/[^"]+)"', page(P['shot']))
        assert m, P['shot']
        P['alt'] = m.group(1).replace('&amp;', '&'); P['shot'] = m.group(2)
guide_fonts = list(dict.fromkeys(f for f in re.findall(r'@font-face\s*\{[^}]*\}', s) if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)))[:2]
assert len(guide_fonts) == 2
TPL = (ROOT / 'scripts' / 'present565' / 'choose.html').read_text(encoding='utf-8')
d = (TPL.replace('/*FONTS*/', '\n'.join(guide_fonts)).replace('/*EMBED*/false', 'true').replace('{{VERSION}}', V)
     .replace('{{TITLE}}', w['title']).replace('/*WORDS*/null', json.dumps(w, ensure_ascii=False)))
payload = json.dumps(d, ensure_ascii=False).replace('</', '<\\/')
rep('<script type="application/json" id="sup-doc">', '<script type="application/json" id="chk-doc">' + payload + '</script><script type="application/json" id="sup-doc">')

# ---------- 3. the page step-a is the presentation ----------
rep('html.nhs-ov-open,html.nhs-ov-open body{overflow:hidden!important}\nhtml.nhs-pres #app #s4-nhs{visibility:hidden!important}\n',
    'html.nhs-ov-open,html.nhs-ov-open body{overflow:hidden!important}\nhtml.nhs-pres #app #s4-nhs{visibility:hidden!important}\n'
    '/* mock-up 5.65: Check your NHS login is a presentation */\n'
    '#chk-ov{position:fixed;left:0;right:0;top:0;height:100vh;height:100dvh;z-index:2147483000;display:none;background:#07111B;\n'
    '  padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left);box-sizing:border-box}\n'
    '#chk-ov.on{display:block}\n#chk-ov iframe{display:block;width:100%;height:100%;border:0;background:#07111B}\n'
    'html.chk-ov-open,html.chk-ov-open body{overflow:hidden!important}\nhtml.chk-pres #app #step-a{visibility:hidden!important}\n')
rep("""      else if(m.act==='go'&&o.go.indexOf(m.id)>=0) location.hash='#'+m.id;
      else if(m.act==='done') leaveBy('.bnav .nav-next');""",
    """      else if(m.act==='go'&&o.go.indexOf(m.id)>=0){
        if(m.id==='hsi'){ var hb=d.getElementById('hsi-begin'); location.hash='#s3'; if(hb) hb.click(); }   // from 5.65: the How to sign in presentation
        else location.hash='#'+m.id; }
      else if(m.act==='done'){ if(o.done) location.hash='#'+o.done; else leaveBy('.bnav .nav-next'); }""")
rep("""    back:['step-a','step-c','step-d','step-e','step-f','step-g','step-h','step-h-tip','s5-2','s5-hv']});""",
    """    back:['step-a','step-c','step-d','step-e','step-f','step-g','step-h','step-h-tip','s5-2','s5-hv']});
  // from 5.65: Check your NHS login (Done: back to Help with NHS login)
  chooser({sec:'step-a',doc:'chk-doc',ov:'chk-ov',cls:'chk-pres',label:'Check your NHS login',go:['s5-hv','s5-2','hsi'],done:'s4-nhs',
    back:['s5-hv','s5-2','s3']});""")

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
