"""Build presentation mock-ups 5.41 and 5.42: the whole Sign-in check as a cinematic presentation.

Five parts (your app account, NHS login, details, Activation Link, what you'll need), each with
typed points, an example graphic where it helps (details side by side, the text message),
quick-check questions, and a results screen at the end (ready / sort these out / not finished).
  5.41: the guide's own words (parts 1 and 2: David's words, as in 5.39)
  5.42: rewritten words (parts 1 and 2 as in 5.40)

Usage:  python3 scripts/make541.py
Writes: preview/mockup-5.41.html, preview/mockup-5.42.html and their copies in releases/
Design: scripts/present541/template.html; words: scripts/present541/words-5.41.js, words-5.42.js
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def build(version):
    guide = (ROOT / 'preview' / 'index.html').read_text(encoding='utf-8')
    fonts = [f for f in re.findall(r'@font-face\s*\{[^}]*\}', guide)
             if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)]
    assert len(fonts) == 2, len(fonts)
    src = (ROOT / 'scripts' / 'present541' / 'template.html').read_text(encoding='utf-8')
    words = (ROOT / 'scripts' / 'present541' / f'words-{version}.js').read_text(encoding='utf-8')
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
    build('5.41')
    build('5.42')
