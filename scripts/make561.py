"""Mock-up 5.61: from trial 5.60. David, 13 Dec 2026: "After the introduction, what do you think about having a page which
just says, how can we help? And then you're given options of things like contact details for your health visiting team,
help with signing in, troubleshooting, contacts ... not ... the contents page. It's more along the lines of, what help do you
need?" He agreed to the proposal: "Perfect. Please do."

The welcome presentation (scripts/present561/welcome.html):
 - Part 1 Welcome (as before), Part 2 A handy tip (was Part 3), Part 3 How can we help? (new). "How it works" (the four
   stages) is gone: the three choices now do that job.
 - How can we help? / Choose one: three cards, each with an icon, a name and one line.
     Help me sign in (marked Start here): "We'll check you're ready, then show you each step." -> Before you sign in
     Something went wrong: "Tell us what happened and we'll find out why." -> Troubleshooting
     Contact someone: "Your Health Visiting team and other contacts." -> Support and contacts
   The question waits for an answer (nothing moves on by itself); Next goes with Help me sign in; Back goes to the tip.
 - The welcome no longer goes on to Who can help by itself: Contact someone leads there (Support and contacts lists the
   Health Visiting team first).
 - Coming back to the welcome from a page chosen here opens it at the question, waiting; How this guide works (the page)
   opens it at the question.
Writes preview/mockup-5.61.html and releases/GM_Early_Years_App_iPhone_v5.61.html.
usage: python3 scripts/make561.py releases/GM_Early_Years_App_iPhone_v5.60.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.61', '5.60'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


# ---------- 1. version ----------
ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.60</span>.*?</li>', s).group(0)
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(f"var VERSION='{OLD}'", f"var VERSION='{V}'", 2)
rep(f'<title>Your Health Visiting team · {OLD} ·', f'<title>Your Health Visiting team · {V} ·')
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: after the welcome, How can we help? Three choices: Help me sign in, Something went '
                                   'wrong, Contact someone') + old_row)

# ---------- 2. the welcome presentation, rebuilt from scripts/present561 ----------
guide_fonts = list(dict.fromkeys(f for f in re.findall(r'@font-face\s*\{[^}]*\}', s) if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)))[:2]
assert len(guide_fonts) == 2
tpl = (ROOT / 'scripts' / 'present561' / 'welcome.html').read_text(encoding='utf-8')
for mark in ('/*FONTS*/', '/*EMBED*/false'):
    assert tpl.count(mark) == 1, mark
doc = tpl.replace('/*FONTS*/', '\n'.join(guide_fonts)).replace('/*EMBED*/false', 'true').replace('{{VERSION}}', V)
payload = json.dumps(doc, ensure_ascii=False).replace('</', '<\\/')
a = s.index('<script type="application/json" id="wel-doc">'); b = s.index('</script>', a) + len('</script>')
s = s[:a] + '<script type="application/json" id="wel-doc">' + payload + '</script>' + s[b:]

# ---------- 3. the guide follows the chosen card; coming back opens the question ----------
# (only inside the guide's own welcome script: the same lines also appear inside the presentations)
a = s.index('/* mock-up 5.57: Start the guide opens the welcome presentation'); b = s.index('</script>', a)
g = s[a:b]
for x, y in (("""    send({act:'open',ctx:sec.id,n:opens,view:lastOn==='hv'?'end':'start'}); setTimeout(function(){ try{ fr.focus(); }catch(e){} },60); }""",
              """    send({act:'open',ctx:sec.id,n:opens,view:BACK.test(lastOn||'')?'end':'start'}); setTimeout(function(){ try{ fr.focus(); }catch(e){} },60); }
  // from 5.61: coming back from a page chosen on How can we help? (or from Who can help) opens the welcome at the question
  var BACK=/^(bys|s4|s5|hv|s5-hv)$/;"""),
             ("""var m=e.data||{}; if(!m.wel) return;""",
              """var m=e.data||{}; if(!m.wel) return;
    if(m.act==='go'&&/^(bys|s4|s5)$/.test(m.id||'')){ location.hash='#'+m.id; return; }     // from 5.61, How can we help?: the chosen page""")):
    assert g.count(x) == 1, (x[:80], g.count(x)); g = g.replace(x, y)
s = s[:a] + g + s[b:]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
