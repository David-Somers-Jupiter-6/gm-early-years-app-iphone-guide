"""4.02 (David, 28 Nov): every install clip from his 19:45 recording (rec_19-45-28_Get.mp4 = the recording with Get patched in by
patch_get.py). Box highlights only; before each tap the clip pauses on a freeze-frame with the box, rest of the screen dimmed.
usage: python3 build_clips.py rec_19-45-28_Get.mp4 OUTDIR [clip names]"""
import sys, os, subprocess
import numpy as np
from PIL import Image, ImageDraw
SRC, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
W, H, FPS = 750, 1624, 30
G = (181, 229, 29); LW = 7; DIM = 0.30          # dim the rest of the screen by up to 30 % while a highlight shows
FADE_IN, FADE_OUT = 0.30, 0.15

def mark(box, arrow=None, sl=46):
    """RGBA layer with the box (and arrow) plus the region kept bright."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = box; d.rectangle([x0, y0, x1, y1], outline=G + (255,), width=LW)
    if arrow:
        cx, top, hh, hw, sw = arrow, y1 + (8 if sl < 46 else 10), 40, 94, 54
        d.polygon([(cx, top), (cx - hw / 2, top + hh), (cx + hw / 2, top + hh)], fill=G + (255,))
        d.rectangle([cx - sw / 2, top + hh - 1, cx + sw / 2, top + hh + sl], fill=G + (255,))
    a = np.asarray(im).astype(np.float32)
    keep = np.zeros((H, W), np.float32); keep[max(0, y0):y1 + 1, max(0, x0):x1 + 1] = 1   # inside the box stays bright
    return a[..., :3], a[..., 3:] / 255.0, keep[..., None]

APP = (42, 110, 189, 294); TAB = (574, 1470, 678, 1570); FIELD = (30, 186, 722, 304); SEARCH = (32, 96, 600, 210)
ROW = (24, 236, 550, 386); GET = (552, 284, 719, 369); RING = (636, 281, 724, 369); NHS = (40, 694, 709, 826)
M = {k: mark(v) for k, v in dict(app=APP, tab=TAB, field=FIELD, search=SEARCH, row=ROW, get=GET, ring=RING, open=GET, nhs=NHS).items()}

# segments: ('play', from, to, speed, highlight) or ('hold', at, seconds, highlight); times are seconds in the 19:45 recording
# (taps: App Store 4.25, Search 8.75, search box 13.07, search 22.9, Get 27.92, Open shows 30.6, Open 34.25, pop-ups 40.25 and 44.98)
CLIPS = {
 'inst-1': [('play', 2.0, 4.1, 1, None), ('hold', 4.1, 2.2, 'app'), ('play', 4.1, 4.25, 1, 'app'), ('play', 4.25, 6.2, 1, None), ('hold', 6.2, 2.2, None)],
 'inst-3': [('play', 6.6, 7.0, 1, None), ('hold', 7.0, 2.2, 'tab'), ('play', 8.5, 8.75, 1, 'tab'), ('play', 8.75, 9.8, 1, None),
            ('hold', 9.8, 2.0, 'field'), ('play', 12.8, 13.07, 1, 'field'), ('play', 13.07, 13.7, 1, None),
            ('play', 13.7, 20.1, 1.5, 'search'), ('hold', 20.1, 1.5, 'search'), ('play', 22.7, 23.9, 1, None), ('hold', 23.9, 2.3, 'row')],
 'inst-4': [('play', 23.9, 24.3, 1, None), ('hold', 24.3, 2.4, 'get'), ('play', 27.6, 27.92, 1, 'get'), ('play', 27.92, 30.9, 1, None), ('hold', 30.9, 2.4, 'open')],
 'inst-5': [('play', 27.8, 28.1, 1, None), ('play', 28.1, 30.233, 1, 'ring'), ('hold', 30.233, 2.0, 'ring'), ('play', 30.233, 30.55, 1, 'ring'), ('play', 30.55, 31.3, 1, None)],
 'inst-6': [('play', 30.9, 31.3, 1, None), ('hold', 31.3, 2.4, 'open'), ('play', 34.0, 34.25, 1, 'open'), ('play', 34.25, 35.7, 1, None)],
 'inst-7': [('play', 35.7, 39.3, 1, None), ('play', 39.8, 41.4, 1, None), ('play', 41.4, 43.4, 1, None), ('play', 44.6, 45.5, 1, None), ('hold', 45.5, 3.0, 'nhs')],
}

def frames(segs):
    """yield (source time, highlight) for every output frame."""
    for s in segs:
        if s[0] == 'play':
            _, a, b, sp, hl = s; n = max(1, round((b - a) / sp * FPS))
            for i in range(n): yield a + i * sp / FPS, hl
        else:
            _, t, dur, hl = s
            for i in range(round(dur * FPS)): yield t, hl

for name, segs in [(k,v) for k,v in CLIPS.items() if k in (sys.argv[3:] or CLIPS)]:
    plan = list(frames(segs))
    a0 = plan[0][0]; a1 = max(t for t, _ in plan) + 0.05
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{a0:.3f}', '-to', f'{a1:.3f}', '-i', SRC, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-vf', 'scale=418:904:flags=lanczos,format=yuv420p', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22',
                            '-profile:v', 'high', '-level', '4.0', '-movflags', '+faststart', os.path.join(OUT, name + '.mp4')], stdin=subprocess.PIPE)
    cur, cur_t, idx = None, a0 - 1, 0
    alpha, shown = 0.0, None
    for t, hl in plan:
        while cur_t + 1e-6 < t - (1 / 120):                       # advance the decoder to the frame for time t (60 fps source)
            buf = dec.stdout.read(W * H * 3)
            if len(buf) < W * H * 3: break
            cur = np.frombuffer(buf, np.uint8).reshape(H, W, 3); cur_t = a0 + idx / 60; idx += 1
        f = cur.astype(np.float32)
        if hl: alpha = min(1.0, alpha + 1 / (FADE_IN * FPS)); shown = hl
        else: alpha = max(0.0, alpha - 1 / (FADE_OUT * FPS))
        if shown and alpha > 0:
            rgb, a, keep = M[shown]
            f = f * (1 - DIM * alpha * (1 - keep))                  # dim outside the box
            f = f * (1 - a * alpha) + rgb * a * alpha                # box and arrow
        enc.stdin.write(np.clip(f, 0, 255).astype(np.uint8).tobytes())
    enc.stdin.close(); enc.wait(); dec.kill()
    out = os.path.join(OUT, name + '.mp4'); print(name, f'{len(plan) / FPS:.1f}s', os.path.getsize(out))
