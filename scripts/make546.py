"""Build mock-up 5.46: How to sign in as a presentation, in the same design as Before you sign in (5.43 / 5.44).

David, 12 Dec 2026: "update the sign in section using the same video design as the Before you sign in section".
Six steps. Each step: its title, then its video in a phone frame with the tasks beside it, each task typed in
as the video reaches it (the guide's own words and timings), then "Do it on your phone" with a question:
Yes / No (with the right help pages) / Watch it again. Between steps, the list of steps with ticks; at the end,
the results. It remembers where you got to, so after doing a step on your phone you can carry on ("Welcome back").

Usage:  python3 scripts/make546.py
Writes: preview/mockup-5.46.html and releases/GM_Early_Years_App_iPhone_v5.46.html
Design: scripts/present546/template.html; words: scripts/present546/words.js
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSION = '5.46'

guide = (ROOT / 'preview' / 'index.html').read_text(encoding='utf-8')
fonts = [f for f in re.findall(r'@font-face\s*\{[^}]*\}', guide)
         if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)]
fonts = list(dict.fromkeys(fonts))[:2]          # the guide also holds a copy inside the Before you sign in presentation
assert len(fonts) == 2 and {'Montserrat', 'Source Sans 3'} <= {m for f in fonts for m in re.findall(r"Montserrat|Source Sans 3", f)}
src = (ROOT / 'scripts' / 'present546' / 'template.html').read_text(encoding='utf-8')
words = (ROOT / 'scripts' / 'present546' / 'words.js').read_text(encoding='utf-8')
for mark in ('/*FONTS*/', '/*WORDS*/', '/*CLIPS*/', '/*EMBED*/false'):
    assert src.count(mark) == 1, mark
assert src.count('{{VERSION}}') == 2
out = (src.replace('/*FONTS*/', '\n'.join(fonts)).replace('/*WORDS*/', words)
          .replace('/*CLIPS*/', '../clips/').replace('{{VERSION}}', VERSION))
for p in (ROOT / 'preview' / f'mockup-{VERSION}.html', ROOT / 'releases' / f'GM_Early_Years_App_iPhone_v{VERSION}.html'):
    p.write_text(out, encoding='utf-8')
    print('wrote', p.relative_to(ROOT), f'{len(out)/1024:.0f} KB')
