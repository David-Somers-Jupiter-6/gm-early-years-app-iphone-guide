"""4.02: the six step screenshots from the 19:45 recording (Get patched in), box highlight only.
usage: python3 make_shots.py rec_19-45-28_Get.mp4 OUTDIR"""
import sys, os, subprocess
from PIL import Image, ImageDraw
SRC, OUT = sys.argv[1], sys.argv[2]
G = (181, 229, 29)
SHOTS = {'shot06g.png': (2.0, (42, 110, 189, 294)), 'shot10g.png': (25.0, (32, 96, 600, 210)), 'shot13g.png': (25.0, (552, 284, 719, 369)),
         'shot15g.png': (30.233, (636, 281, 724, 369)), 'shot17g.png': (31.5, (552, 284, 719, 369)), 'shot18g.png': (47.0, (40, 694, 709, 826))}
for fn, (t, box) in SHOTS.items():
    tmp = os.path.join(OUT, 'frame.png')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', SRC, '-frames:v', '1', tmp], check=True)
    im = Image.open(tmp).convert('RGB'); ImageDraw.Draw(im).rectangle(list(box), outline=G, width=7)
    im.resize((417, 902), Image.LANCZOS).save(os.path.join(OUT, fn)); print(fn)
os.remove(os.path.join(OUT, 'frame.png'))
