"""Guide 4.01 (from 4.00) – David, 28 Nov: step 1 clip from his new recording (ScreenRecording_11-28-2026_18-40-32): tap the App Store
icon (highlighted, held 2.2 s), it opens on its Search page without the keyboard, then holds 2.2 s. Plays twice.
Step 1 screenshot from the same recording (same box). Clip: scripts/assets/install/v401/build_clip_open.py; clip address ?v=4.01
usage: python3 make401.py v4.00.html v4.01.html"""
import re, sys, os, io, base64
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'install', 'v401')
s = open(src, encoding='utf-8').read()
def rep(x, y, n=1):
    global s
    assert s.count(x) == n, (x[:90], s.count(x)); s = s.replace(x, y)
rep('content="Version 4.00. A screen-by-screen', 'content="Version 4.01. A screen-by-screen')
rep('>4.00 (iPhone edition)<', '>4.01 (iPhone edition)<')
rep('<span class="cv-ver">Version 4.00</span>', '<span class="cv-ver">Version 4.01</span>')
old = re.search(r'<div class="rr"><span class="rv">3\.95</span>.*?</div>\n', s)
if old: s = s.replace(old.group(0), '')
rep('<div class="rr"><span class="rv">4.00</span>', '<div class="rr"><span class="rv">4.01</span><span class="rd">28 Nov 2026</span><p>Installing the App: new step 1 clip – the App Store opening</p></div>\n<div class="rr"><span class="rv">4.00</span>')
rep("return base()+n+'.mp4?v=4.00';", "return base()+n+'.mp4?v=4.01';")
im = Image.open(os.path.join(A, 'shot06e.png')).convert('RGB'); assert im.size == (417, 902)
buf = io.BytesIO(); im.save(buf, 'JPEG', quality=84, optimize=True, progressive=True); b64 = base64.b64encode(buf.getvalue()).decode()
i = s.index('<label class="shot has-clip" for="z-in06"'); j = s.index('</label>', i); blk = s[i:j]
blk, n = re.subn(r'src="data:image/jpeg;base64,[^"]+" width="417" height="902"', f'src="data:image/jpeg;base64,{b64}" width="417" height="902"', blk); assert n == 1
s = s[:i] + blk + s[j:]
open(dst, 'w', encoding='utf-8').write(s); print('written', dst, len(s))
