"""Guide 4.00 (from 3.99) – David, 28 Nov: "remove the arrows from the highlights – the highlighted boxes are better";
Download the App clip goes on through the download and holds on Open highlighted (plays twice, as all clips).
 - screenshots for steps 2, 3, 4, 5 (z-in10, z-in13, z-in15, z-in17): box only (scripts/assets/install/v400/shot*d.png); --eb = box bottom
 - clips inst-4, inst-5, inst-6 rebuilt without arrows by scripts/assets/install/v400/build_clips.py; clip address ?v=4.00
usage: python3 make400.py v3.99.html v4.00.html"""
import re, sys, os, io, base64
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'install', 'v400')
s = open(src, encoding='utf-8').read()
def rep(x, y, n=1):
    global s
    assert s.count(x) == n, (x[:90], s.count(x)); s = s.replace(x, y)
rep('content="Version 3.99. A screen-by-screen', 'content="Version 4.00. A screen-by-screen')
rep('>3.99 (iPhone edition)<', '>4.00 (iPhone edition)<')
rep('<span class="cv-ver">Version 3.99</span>', '<span class="cv-ver">Version 4.00</span>')
old = re.search(r'<div class="rr"><span class="rv">3\.94</span>.*?</div>\n', s)
if old: s = s.replace(old.group(0), '')
rep('<div class="rr"><span class="rv">3.99</span>', '<div class="rr"><span class="rv">4.00</span><span class="rd">28 Nov 2026</span><p>Installing the App: highlight boxes without arrows; Download clip shows Open</p></div>\n<div class="rr"><span class="rv">3.99</span>')
rep("return base()+n+'.mp4?v=3.99';", "return base()+n+'.mp4?v=4.00';")
SHOTS = {'z-in10': ('shot10d.png', 30, 53, 117, 600), 'z-in13': ('shot13d.png', 0, 158, 205, 370),
         'z-in15': ('shot15d.png', 0, 156, 205, 370), 'z-in17': ('shot17d.png', 0, 158, 205, 370)}
for zid, (fn, y, et, eb, pb) in SHOTS.items():
    im = Image.open(os.path.join(A, fn)).convert('RGB'); w, h = im.size; assert (w, h) == (417, 902)
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=84, optimize=True, progressive=True)
    b64 = base64.b64encode(buf.getvalue()).decode()
    i = s.index(f'<label class="shot has-clip" for="{zid}"'); j = s.index('</label>', i); blk = s[i:j]
    blk, n1 = re.subn(r'style="--cw:417;--ch:\d+;--fw:417;--x:0;--y:\d+;--et:\d+;--eb:\d+;--pb:\d+;--ih:\d+"',
                      f'style="--cw:417;--ch:{pb - y};--fw:417;--x:0;--y:{y};--et:{et};--eb:{eb};--pb:{pb};--ih:{h}"', blk)
    blk, n2 = re.subn(r'src="data:image/jpeg;base64,[^"]+" width="417" height="\d+"', f'src="data:image/jpeg;base64,{b64}" width="417" height="{h}"', blk)
    assert n1 == 1 and n2 == 1, zid
    s = s[:i] + blk + s[j:]
open(dst, 'w', encoding='utf-8').write(s); print('written', dst, len(s))
