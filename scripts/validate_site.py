#!/usr/bin/env python3
"""Validate the GM Early Years App iPhone guide before it is published."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
html = (ROOT / 'index.html').read_text(encoding='utf-8')
# 3.90: the tab title no longer carries the version (point 19); read it from the cover
version = re.search(r'<span class="cv-ver">Version (\d+\.\d+)</span>', html)
version = version.group(1) if version else None
pages = re.findall(r'<section class="screen[^"]*" id="([^"]+)"', html)
ids = set(re.findall(r'\bid="([^"]+)"', html))
targets = set(re.findall(r'href="#([^"]+)"', html))
images = re.findall(r'<img\b[^>]*>', html)
external = set(re.findall(r'href="(https?://[^"]+)"', html))
release = ROOT / 'releases' / f'GM_Early_Years_App_iPhone_v{version}.html'

checks = {
    'HTML doctype': html.lstrip().lower().startswith('<!doctype html>'),
    'language set to en-GB': '<html lang="en-GB">' in html,
    'mobile viewport': 'name="viewport"' in html and 'width=device-width' in html,
    'version found on the cover': version is not None,
    'version shown on cover and document control': version is not None and html.count(f'Version {version}') >= 2,
    # 5.47: the six step pages and Did you get in? became the How to sign in presentation (53 pages)
    'guide pages present (50 or more)': len(pages) >= 50,
    'page ids are unique': len(pages) == len(set(pages)),
    # 5.44: the Sign-in check pages (ts ... tsum) became the "Before you sign in" presentation (bys)
    'cover, contents and the main sections present': {'cover', 'contents', 'how', 'hv', 's3', 's4', 's5', 's6'} <= set(pages) and ({'ts', 'tsum'} <= set(pages) or 'bys' in pages),
    'every internal link has a target': targets <= ids,
    'every image has alt text': all('alt=' in i for i in images),
    'external links use HTTPS': all(u.startswith('https://') for u in external),
    'external links go to NHS login, the NHS website log in page, Apple Maps, EASS or the guide website only': all(re.match(r'https://((help|settings)\.login\.nhs\.uk|www\.nhs\.uk/nhs-app/account/|maps\.apple\.com|www\.equalityadvisoryservice\.com)(/|$)|https://david-somers-jupiter-6\.github\.io/gm-early-years-app-iphone-guide/$', u) for u in external),
    'team maps load from Google Maps only, and only when opened': all(u.startswith('https://maps.google.com/maps?') for u in re.findall(r'data-map="([^"]+)"', html)) and not re.search(r'<iframe[^>]+\ssrc=', html, re.I),
    'self-contained: no external stylesheets': not re.search(r'<link[^>]+rel=["\']stylesheet', html, re.I),
    'self-contained: no remote JavaScript': not re.search(r'<script[^>]+src=', html, re.I),
    'self-contained: no remote images or fonts': not re.search(r'(src=|url\()["\']?https?://', html, re.I),
    'published guide matches the archived release': release.is_file() and release.read_bytes() == (ROOT / 'index.html').read_bytes(),
    '404 page present': (ROOT / '404.html').is_file(),
    'Home Screen: manifest, icons and offline worker present': all((ROOT / f).is_file() for f in ('manifest.webmanifest', 'sw.js', 'icons/icon-180.png', 'icons/icon-192.png', 'icons/icon-512.png', 'icons/icon-maskable-512.png')),
    'Home Screen: guide links the manifest and the iPhone icon': 'rel="manifest" href="manifest.webmanifest"' in html and 'rel="apple-touch-icon" href="icons/icon-180.png"' in html,
    'offline worker cache named for this version': version is not None and f"'ey-guide-v{version}'" in (ROOT / 'sw.js').read_text(encoding='utf-8'),
    'install clips present for every page that plays one (live and trial)': all((ROOT / 'clips' / (n + '.mp4')).is_file() for f in ('index.html', 'preview/index.html') if (ROOT / f).is_file() for n in re.findall(r'data-clip="([^"]+)"', (ROOT / f).read_text(encoding='utf-8'))),
    'guided clips and posters present for every guided page (live and trial)': all((ROOT / 'clips' / (n + e)).is_file() for f in ('index.html', 'preview/index.html') if (ROOT / f).is_file() for n in re.findall(r'data-g="([^"]+)"', (ROOT / f).read_text(encoding='utf-8')) for e in ('.mp4', '.jpg')),
    '.nojekyll present': (ROOT / '.nojekyll').is_file(),
    'file size under 5 MB': (ROOT / 'index.html').stat().st_size < 5_000_000,
}
for name, ok in checks.items():
    print(('PASS ' if ok else 'FAIL ') + name)
print(f'Guide version {version}, {len(pages)} pages, {len(images)} images, {len(external)} external links.')
assert all(checks.values()), 'Guide validation failed'
print(f'All {len(checks)} checks passed.')
