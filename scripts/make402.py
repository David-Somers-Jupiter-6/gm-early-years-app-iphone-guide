"""Guide 4.02 (from 4.01) – David, 28 Nov: all six install clips and screenshots from his 19:45 recording (the App Store opening on
Apps, tap Search, tap the search box, type, results, Get, download, Open, pop-ups, sign-in screen). Get patched in for the cloud
(scripts/assets/install/v402/patch_get.py); clips by v402/build_clips.py; screenshots by v402/make_shots.py. Box highlights, same places.
usage: python3 make402.py v4.01.html v4.02.html"""
import re, sys, os, io, base64
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'install', 'v402')
s = open(src, encoding='utf-8').read()
def rep(x, y, n=1):
    global s
    assert s.count(x) == n, (x[:90], s.count(x)); s = s.replace(x, y)
rep('content="Version 4.01. A screen-by-screen', 'content="Version 4.02. A screen-by-screen')
rep('>4.01 (iPhone edition)<', '>4.02 (iPhone edition)<')
rep('<span class="cv-ver">Version 4.01</span>', '<span class="cv-ver">Version 4.02</span>')
old = re.search(r'<div class="rr"><span class="rv">3\.96</span>.*?</div>\n', s)
if old: s = s.replace(old.group(0), '')
rep('<div class="rr"><span class="rv">4.01</span>', '<div class="rr"><span class="rv">4.02</span><span class="rd">28 Nov 2026</span><p>Installing the App: all clips and screenshots from the new recording</p></div>\n<div class="rr"><span class="rv">4.01</span>')
rep("return base()+n+'.mp4?v=4.01';", "return base()+n+'.mp4?v=4.02';")
for zid, fn in {'z-in06': 'shot06g.png', 'z-in10': 'shot10g.png', 'z-in13': 'shot13g.png', 'z-in15': 'shot15g.png', 'z-in17': 'shot17g.png', 'z-in18': 'shot18g.png'}.items():
    im = Image.open(os.path.join(A, fn)).convert('RGB'); assert im.size == (417, 902)
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=84, optimize=True, progressive=True); b64 = base64.b64encode(buf.getvalue()).decode()
    i = s.index(f'<label class="shot has-clip" for="{zid}"'); j = s.index('</label>', i); blk = s[i:j]
    blk, n = re.subn(r'src="data:image/jpeg;base64,[^"]+" width="417" height="902"', f'src="data:image/jpeg;base64,{b64}" width="417" height="902"', blk); assert n == 1, zid
    s = s[:i] + blk + s[j:]
open(dst, 'w', encoding='utf-8').write(s); print('written', dst, len(s))
