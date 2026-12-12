"""Mock-up 5.54: from mock-up 5.53. David, 12 Dec 2026: "when you navigate to the page ... I want it to automatically start
the presentation. So the presentation is the page ... The page starts, and the presentation starts by showing the
information, explaining the information. Just how the other presentations begin ... [Before you sign in] comes up with
the part 1 account holder, 4 things to know, then does the fancy animation, and then begins ... producing the information
that you need to know ... it needs to say something along the lines of, you need to select first the area, then your
team, and then it will display your team's information ... Select your area, one step at a time ... when you go to
something like [the Health Visiting team] and start it, it needs to start right at the beginning ... for the start, I'd
rather you went through the process of selecting rather than presetting."

The presentation (scripts/present554/template.html, from present553):
 - Reaching the page starts it at once, from the beginning, every time (nothing is remembered between visits, so there is
   no preset team and no Clear):
   Part 1 "Who can help" (4 things to know): title card, then four points typed one by one with their icons drawing
     themselves and key words highlighted - who the team are, what they can do, how this works (area, then team), and
     what you will see. Then Carry on, whose ring fills (about 4 seconds) before Part 2 begins by itself.
   Part 2 "Your area" (3 areas): title card, then "Which area are you in?".
   Part 3 "Your team" (e.g. Stockport · 12 teams): title card, then "Which is your team?" with the area's note.
   Then "Ready to call": title card, then the team's card (Change team / Done).
 - The bottom bar says "Part 1 of 3 ..." as Before you sign in.
The guide side is unchanged from 5.53 (the page is never seen; the presentation covers the screen at once).
Writes preview/mockup-5.54.html and releases/GM_Early_Years_App_iPhone_v5.54.html.
usage: python3 scripts/make554.py releases/GM_Early_Years_App_iPhone_v5.53.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.54', '5.53'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = ROW(OLD, '12 Dec 2026', 'Mock-up: Your Health Visiting team in the same cinematic style as Before you sign in')
assert s.count(old_row) == 1
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '12 Dec 2026', 'Mock-up: Your Health Visiting team starts at once and explains first, then one question at a time') + old_row)

TEAMS = json.loads((ROOT / 'scripts' / 'present548' / 'teams.json').read_text(encoding='utf-8'))
guide_fonts = list(dict.fromkeys(f for f in re.findall(r'@font-face\s*\{[^}]*\}', s) if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)))[:2]
assert len(guide_fonts) == 2
tpl = (ROOT / 'scripts' / 'present554' / 'template.html').read_text(encoding='utf-8')
for mark in ('/*FONTS*/', '/*TEAMS*/{}', '/*EMBED*/false'):
    assert tpl.count(mark) == 1, mark
tj = json.dumps(TEAMS, ensure_ascii=False).replace('</', '<\\/')
doc = tpl.replace('/*FONTS*/', '\n'.join(guide_fonts)).replace('/*TEAMS*/{}', tj).replace('/*EMBED*/false', 'true').replace('{{VERSION}}', V)
payload = json.dumps(doc, ensure_ascii=False).replace('</', '<\\/')
a = s.index('<script type="application/json" id="hvt-doc">')
b = s.index('</script>', a) + len('</script>')
s = s[:a] + '<script type="application/json" id="hvt-doc">' + payload + '</script>' + s[b:]
rep('/* mock-ups 5.51-5.53: reaching either Health Visiting team page', '/* mock-ups 5.51-5.54: reaching either Health Visiting team page')

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
