"""Mock-up 5.55: from mock-up 5.54. David, 12 Dec 2026: "the [Health Visiting] team should have the transport as well, so that
you can do previous, next, back, forward. Also the telephone ... graphic doesn't look like it's center of the graphic ... it
doesn't tell you how to make a call, so maybe it needs to say tap below to make a call ... the timing of some of the first
page ... people need time to read ... not just the tick up at the bottom ... Think about the timing. Think about making it
professional."

The presentation (scripts/present555/template.html, from present554):
 - The transport of Before you sign in replaces the Back button: where you are and a bar for each part, then previous part,
   previous step, play/pause, next step, next part. Play/pause stops everything that moves (title cards, typing, the time
   to read, Carry on's ring). Previous / next step go point by point in Part 1, and question by question after it.
 - Time to read: each point in Part 1 stays on its own long enough to read (about 0.4 seconds a word, counted from when
   it starts being typed) before the next one starts. Carry on's ring (4 seconds) is drawn by the same clock, so it pauses.
 - Point 4 now says how to call: "You will then see their number and address. Tap the number to call." (its icon is
   a phone handset with sound waves).
 - The team's card says "Tap the number below to call them" above the number, and its phone sits in the middle of its
   green circle (a new, centred handset). The small area label above the team's name makes way for it.
Writes preview/mockup-5.55.html and releases/GM_Early_Years_App_iPhone_v5.55.html.
usage: python3 scripts/make555.py releases/GM_Early_Years_App_iPhone_v5.54.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = "5.55", "5.54"


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = ROW(OLD, '12 Dec 2026', 'Mock-up: Your Health Visiting team starts at once and explains first, then one question at a time')
assert s.count(old_row) == 1
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '12 Dec 2026', 'Mock-up: Your Health Visiting team has the presentation controls, time to read, and says how to call') + old_row)

TEAMS = json.loads((ROOT / 'scripts' / 'present548' / 'teams.json').read_text(encoding='utf-8'))
guide_fonts = list(dict.fromkeys(f for f in re.findall(r'@font-face\s*\{[^}]*\}', s) if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)))[:2]
assert len(guide_fonts) == 2
tpl = (ROOT / 'scripts' / 'present555' / 'template.html').read_text(encoding='utf-8')
for mark in ('/*FONTS*/', '/*TEAMS*/{}', '/*EMBED*/false'):
    assert tpl.count(mark) == 1, mark
tj = json.dumps(TEAMS, ensure_ascii=False).replace('</', '<\\/')
doc = tpl.replace('/*FONTS*/', '\n'.join(guide_fonts)).replace('/*TEAMS*/{}', tj).replace('/*EMBED*/false', 'true').replace('{{VERSION}}', V)
payload = json.dumps(doc, ensure_ascii=False).replace('</', '<\\/')
a = s.index('<script type="application/json" id="hvt-doc">')
b = s.index('</script>', a) + len('</script>')
s = s[:a] + '<script type="application/json" id="hvt-doc">' + payload + '</script>' + s[b:]
rep('/* mock-ups 5.51-5.54: reaching either Health Visiting team page', '/* mock-ups 5.51-5.55: reaching either Health Visiting team page')

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
