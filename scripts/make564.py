"""Mock-up 5.64: from 5.63. David, 13 Dec 2026: "Can you have a look at the troubleshooting pages? Can we turn those into
presentations as well? Can we start with NHS login?"

Help with NHS login (the page s4-nhs) is now a presentation, in place of the list page and the seven problem pages:
 - Part 1 NHS login / 3 things to know: "You use your NHS login to sign in to the GM Early Years App." "NHS login is run by the
   NHS. Only NHS login Support can see or change it." "Most NHS login problems are quick to fix. Let's find yours."
 - Part 2 What's happening? / Choose one: I can't sign in (then: forgotten password / security code hasn't come / something
   else), Something has changed (then: can't open my email / mobile number changed / name changed), I don't have an NHS login,
   Check my NHS login details (the existing step pages, for now).
 - Part 3 What to do: the problem's own advice (the same words as its page): a reassuring line, the steps, then tiles to tap:
   the NHS login website page (opens in Safari), NHS login Support's contact page, your Health Visiting team. Then Choose
   again (amber) and Done (green, back to Troubleshooting).
 - Coming back from a page opened from here (NHS login Support, your Health Visiting team, the check steps) opens it where you
   were. The design is present562's, extended (scripts/present564/choose.html): a question can have several sets, and a card
   can open another set or an answer.
Writes preview/mockup-5.64.html and releases/GM_Early_Years_App_iPhone_v5.64.html.
usage: python3 scripts/make564.py releases/GM_Early_Years_App_iPhone_v5.63.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.64', '5.63'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


# ---------- 1. version ----------
ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.63</span>.*?</li>', s).group(0)
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(f"var VERSION='{OLD}'", f"var VERSION='{V}'", 4)
for t in ('Your Health Visiting team', 'Welcome', 'Troubleshooting', 'Support and contacts'):
    rep(f'<title>{t} · {OLD} ·', f'<title>{t} · {V} ·')
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: Help with NHS login is a presentation: what’s happening, then what to do') + old_row)

# ---------- 2. the Help with NHS login presentation ----------
guide_fonts = list(dict.fromkeys(f for f in re.findall(r'@font-face\s*\{[^}]*\}', s) if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)))[:2]
assert len(guide_fonts) == 2
TPL = (ROOT / 'scripts' / 'present564' / 'choose.html').read_text(encoding='utf-8')
w = json.loads((ROOT / 'scripts' / 'present564' / 'words-nhs.json').read_text(encoding='utf-8'))
d = (TPL.replace('/*FONTS*/', '\n'.join(guide_fonts)).replace('/*EMBED*/false', 'true').replace('{{VERSION}}', V)
     .replace('{{TITLE}}', w['title']).replace('/*WORDS*/null', json.dumps(w, ensure_ascii=False)))
payload = json.dumps(d, ensure_ascii=False).replace('</', '<\\/')
rep('<script type="application/json" id="sup-doc">', '<script type="application/json" id="nhs-doc">' + payload + '</script><script type="application/json" id="sup-doc">')

# ---------- 3. the page s4-nhs is the presentation ----------
rep('html.tsh-pres #app #s4,html.sup-pres #app #s5{visibility:hidden!important}\n',
    'html.tsh-pres #app #s4,html.sup-pres #app #s5{visibility:hidden!important}\n'
    '/* mock-up 5.64: Help with NHS login is a presentation */\n'
    '#nhs-ov{position:fixed;left:0;right:0;top:0;height:100vh;height:100dvh;z-index:2147483000;display:none;background:#07111B;\n'
    '  padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left);box-sizing:border-box}\n'
    '#nhs-ov.on{display:block}\n#nhs-ov iframe{display:block;width:100%;height:100%;border:0;background:#07111B}\n'
    'html.nhs-ov-open,html.nhs-ov-open body{overflow:hidden!important}\nhtml.nhs-pres #app #s4-nhs{visibility:hidden!important}\n')
rep("""  chooser({sec:'s5',doc:'sup-doc',ov:'sup-ov',cls:'sup-pres',label:'Support and contacts',go:['s5-hv','s5-2','s5-gmdp','a11y']});""",
    """  chooser({sec:'s5',doc:'sup-doc',ov:'sup-ov',cls:'sup-pres',label:'Support and contacts',go:['s5-hv','s5-2','s5-gmdp','a11y']});
  // from 5.64: Help with NHS login (coming back from the check steps, NHS login Support or your Health Visiting team: where you were)
  chooser({sec:'s4-nhs',doc:'nhs-doc',ov:'nhs-ov',cls:'nhs-pres',label:'Help with NHS login',go:['step-a','s5-2','s5-hv'],
    back:['step-a','step-c','step-d','step-e','step-f','step-g','step-h','step-h-tip','s5-2','s5-hv']});""")
rep("""      send({act:'open',ctx:o.sec,n:opens,view:o.go.indexOf(lastOn)>=0?'end':'start'});""",
    """      send({act:'open',ctx:o.sec,n:opens,view:(o.back||o.go).indexOf(lastOn)>=0?'end':'start'});""")

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
