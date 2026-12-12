"""Build mock-up 5.48: Your Health Visiting team as a presentation, in the same design as the other presentations.

David, 12 Dec 2026: "we're going to replace the health visitor page so it looks the presentation like the videos ...
it comes up with the same kind of style and asks questions in the same kind of way." ... "Yes, please."
A short title (Find your team), then "Which area are you in?", then "Which is your team?" (with the area's note),
then the team's card: tap-to-call number with its hours, what to say, the address with Open in Maps, and
"You do not need to call them now ...". Change team / Done. It remembers the team on the phone.
The team details are the guide's own (scripts/present548/teams.json, taken from the page hv of 5.47).

Usage:  python3 scripts/make548.py
Writes: preview/mockup-5.48.html and releases/GM_Early_Years_App_iPhone_v5.48.html
"""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSION = '5.48'
guide = (ROOT / 'preview' / 'index.html').read_text(encoding='utf-8')
fonts = list(dict.fromkeys(f for f in re.findall(r'@font-face\s*\{[^}]*\}', guide)
                           if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)))[:2]
assert len(fonts) == 2
teams = json.loads((ROOT / 'scripts' / 'present548' / 'teams.json').read_text(encoding='utf-8'))
assert [len(teams[a]['teams']) for a in ('Bury', 'Rochdale', 'Stockport')] == [6, 5, 12]
src = (ROOT / 'scripts' / 'present548' / 'template.html').read_text(encoding='utf-8')
for mark in ('/*FONTS*/', '/*TEAMS*/{}', '/*EMBED*/false'):
    assert src.count(mark) == 1, mark
out = (src.replace('/*FONTS*/', '\n'.join(fonts)).replace('/*TEAMS*/{}', json.dumps(teams, ensure_ascii=False).replace('</', '<\\/'))
          .replace('{{VERSION}}', VERSION))
for p in (ROOT / 'preview' / f'mockup-{VERSION}.html', ROOT / 'releases' / f'GM_Early_Years_App_iPhone_v{VERSION}.html'):
    p.write_text(out, encoding='utf-8')
    print('wrote', p.relative_to(ROOT), f'{len(out)/1024:.0f} KB')
