"""Build presentation mock-up 5.39 (David's own words).

A standalone, full-screen presentation of the first two parts of "Before you start":
  1. Your app account   2. Your NHS login
Heading, sub heading, points typed in with drawn icons and highlights, then a quick check.

Usage:  python3 scripts/make539.py
Writes: preview/mockup-5.39.html and releases/GM_Early_Years_App_iPhone_v5.39.html
The design lives in scripts/present539/template.html, the words in scripts/present539/words-X.XX.js
(make540.py builds the same design with rewritten words).
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def build(version):
    guide = (ROOT / 'preview' / 'index.html').read_text(encoding='utf-8')
    fonts = [f for f in re.findall(r'@font-face\s*\{[^}]*\}', guide)
             if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)]
    assert len(fonts) == 2, len(fonts)
    src = (ROOT / 'scripts' / 'present539' / 'template.html').read_text(encoding='utf-8')
    words = (ROOT / 'scripts' / 'present539' / f'words-{version}.js').read_text(encoding='utf-8')
    for mark in ('/*FONTS*/', '/*WORDS*/'):
        assert src.count(mark) == 1, mark
    assert src.count('{{VERSION}}') == 2
    out = (src.replace('/*FONTS*/', '\n'.join(fonts)).replace('/*WORDS*/', words)
              .replace('{{VERSION}}', version))
    for p in (ROOT / 'preview' / f'mockup-{version}.html',
              ROOT / 'releases' / f'GM_Early_Years_App_iPhone_v{version}.html'):
        p.write_text(out, encoding='utf-8')
        print('wrote', p.relative_to(ROOT), f'{len(out)/1024:.0f} KB')


if __name__ == '__main__':
    build('5.39')
