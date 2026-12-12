"""Build presentation mock-up 5.43: 5.42 (David chose its words) with clearer choices after an answer.

After an answer, the reply card holds the message and any help link; under it the two choices sit side by
side as a clear back-or-forward choice: "Change answer" with a bold left arrow in a round badge, and
"Carry on" with a bold right arrow that nudges forward. When the presentation will carry on by itself,
a green ring fills around the Carry on arrow (it no longer fills on replies that wait for you).
On narrow screens where the two do not fit side by side, they sit one above the other.

Usage:  python3 scripts/make543.py
Writes: preview/mockup-5.43.html and releases/GM_Early_Years_App_iPhone_v5.43.html
Design: scripts/present543/template.html; words: scripts/present543/words-5.43.js (= 5.42 words)
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSION = '5.43'

guide = (ROOT / 'preview' / 'index.html').read_text(encoding='utf-8')
fonts = [f for f in re.findall(r'@font-face\s*\{[^}]*\}', guide)
         if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)]
assert len(fonts) == 2, len(fonts)
src = (ROOT / 'scripts' / 'present543' / 'template.html').read_text(encoding='utf-8')
words = (ROOT / 'scripts' / 'present543' / f'words-{VERSION}.js').read_text(encoding='utf-8')
for mark in ('/*FONTS*/', '/*WORDS*/'):
    assert src.count(mark) == 1, mark
assert src.count('{{VERSION}}') == 2
out = src.replace('/*FONTS*/', '\n'.join(fonts)).replace('/*WORDS*/', words).replace('{{VERSION}}', VERSION)
for p in (ROOT / 'preview' / f'mockup-{VERSION}.html', ROOT / 'releases' / f'GM_Early_Years_App_iPhone_v{VERSION}.html'):
    p.write_text(out, encoding='utf-8')
    print('wrote', p.relative_to(ROOT), f'{len(out)/1024:.0f} KB')
