"""Prototype (28 Nov): "guided" install clips – 4 steps, one clip each, from David's 19:45 recording (Get patched in).
Each action pauses on a freeze-frame with its box (rest dimmed); the player shows the matching caption, written to cues.json.
usage: python3 build_proto.py rec_19-45-28_Get.mp4 OUTDIR"""
import sys, os, json, subprocess
import numpy as np
from PIL import Image, ImageDraw
SRC, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
W, H, FPS = 750, 1624, 30
G = (181, 229, 29); LW = 7; DIM = 0.30; FADE_IN, FADE_OUT = 0.30, 0.15

def mark(box):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(im).rectangle(list(box), outline=G + (255,), width=LW)
    a = np.asarray(im).astype(np.float32)
    keep = np.zeros((H, W), np.float32); x0, y0, x1, y1 = box; keep[y0:y1 + 1, x0:x1 + 1] = 1
    return a[..., :3], a[..., 3:] / 255.0, keep[..., None]
BOX = dict(app=(42, 110, 189, 294), tab=(574, 1470, 678, 1570), field=(30, 186, 722, 304), search=(32, 96, 600, 210),
           key=(558, 1374, 742, 1475), row=(24, 236, 550, 386), get=(552, 284, 719, 369), ring=(636, 281, 724, 369),
           open=(552, 284, 719, 369), allow1=(376, 922, 645, 1014), allow2=(378, 926, 668, 1030), nhs=(40, 694, 709, 826))
M = {k: mark(v) for k, v in BOX.items()}

# step: (title, [action lines], segments); segment = ('play', from, to, speed, box, line) | ('hold', at, seconds, box, line)
STEPS = {
 'p1': ('Open the App Store', ['Find the App Store on your Home Screen.', 'Tap the App Store.', 'The App Store opens.'],
        [('play', 2.0, 3.2, 1, None, 0), ('hold', 3.2, 2.0, 'app', 0), ('hold', 3.2, 2.0, 'app', 1), ('play', 4.05, 4.25, 1, 'app', 1),
         ('play', 4.25, 6.2, 1, None, 2), ('hold', 6.2, 2.0, None, 2)]),
 'p2': ('Search for the App', ['Tap Search at the bottom.', 'Tap the search box.', 'Type gm early years.', 'Tap search on the keyboard.',
        'Look for GM Early Years.'],
        [('play', 6.6, 7.0, 1, None, 0), ('hold', 7.0, 2.2, 'tab', 0), ('play', 8.5, 8.75, 1, 'tab', 0), ('play', 8.75, 9.8, 1, None, 1),
         ('hold', 9.8, 2.0, 'field', 1), ('play', 12.8, 13.07, 1, 'field', 1), ('play', 13.07, 13.7, 1, None, 2),
         ('play', 13.7, 20.1, 1.5, 'search', 2), ('hold', 20.1, 1.5, 'search', 2), ('hold', 20.1, 2.2, 'key', 3),
         ('play', 22.6, 22.9, 1, 'key', 3), ('play', 22.9, 23.9, 1, None, 4), ('hold', 23.9, 2.6, 'row', 4)]),
 'p3': ('Download the App', ['Next to GM Early Years, tap Get.', 'Wait while it downloads.', 'When the button says Open, the App is installed.'],
        [('play', 23.9, 24.3, 1, None, 0), ('hold', 24.3, 2.4, 'get', 0), ('play', 27.6, 27.92, 1, 'get', 0),
         ('play', 27.92, 30.233, 1, 'ring', 1), ('hold', 30.233, 1.5, 'ring', 1), ('play', 30.233, 30.9, 1, None, 1),
         ('hold', 30.9, 2.6, 'open', 2)]),
 'p4': ('Open the App', ['Tap Open.', 'If you are asked about notifications, tap Allow.', 'The App opens on its sign-in screen.'],
        [('play', 30.9, 31.3, 1, None, 0), ('hold', 31.3, 2.2, 'open', 0), ('play', 34.0, 34.25, 1, 'open', 0), ('play', 34.25, 36.0, 1, None, 0),
         ('play', 36.6, 37.6, 1, None, 1), ('hold', 37.6, 2.0, 'allow1', 1), ('play', 40.0, 40.25, 1, 'allow1', 1),
         ('play', 40.25, 41.5, 1, None, 1), ('hold', 41.5, 2.0, 'allow2', 1), ('play', 44.7, 44.98, 1, 'allow2', 1),
         ('play', 44.98, 45.5, 1, None, 2), ('hold', 45.5, 3.0, 'nhs', 2)]),
}

def frames(segs):
    for s in segs:
        if s[0] == 'play':
            _, a, b, sp, hl, ln = s
            for i in range(max(1, round((b - a) / sp * FPS))): yield a + i * sp / FPS, hl, ln
        else:
            _, t, d, hl, ln = s
            for _ in range(round(d * FPS)): yield t, hl, ln

cues = {}
for name, (title, lines, segs) in STEPS.items():
    plan = list(frames(segs)); a0 = plan[0][0]; a1 = max(t for t, _, _ in plan) + 0.05
    # caption cues: [start, end, line] in output seconds
    cl = []
    for k, (_, _, ln) in enumerate(plan):
        if not cl or cl[-1][2] != ln: cl.append([k / FPS, (k + 1) / FPS, ln])
        else: cl[-1][1] = (k + 1) / FPS
    cues[name] = {'title': title, 'lines': lines, 'cues': [[round(a, 2), round(b, 2), ln] for a, b, ln in cl], 'duration': round(len(plan) / FPS, 2)}
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{a0:.3f}', '-to', f'{a1:.3f}', '-i', SRC, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    out = os.path.join(OUT, name + '.mp4')
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-vf', 'scale=418:904:flags=lanczos,format=yuv420p', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22',
                            '-profile:v', 'high', '-level', '4.0', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    cur, cur_t, idx, alpha, shown, dim = None, a0 - 1, 0, 0.0, None, 0.0
    holds = set()
    for t, hl, ln in plan:
        while cur is None or cur_t + 1e-6 < t - 1 / 120:
            buf = dec.stdout.read(W * H * 3)
            if len(buf) < W * H * 3: break
            cur = np.frombuffer(buf, np.uint8).reshape(H, W, 3); cur_t = a0 + idx / 60; idx += 1
        f = cur.astype(np.float32)
        if hl:
            if hl != shown: alpha = 0.0
            alpha = min(1.0, alpha + 1 / (FADE_IN * FPS)); shown = hl
        else: alpha = max(0.0, alpha - 1 / (FADE_OUT * FPS))
        if shown and alpha > 0:
            rgb, a, keep = M[shown]
            f = f * (1 - DIM * alpha * (1 - keep)); f = f * (1 - a * alpha) + rgb * a * alpha
        enc.stdin.write(np.clip(f, 0, 255).astype(np.uint8).tobytes())
    enc.stdin.close(); enc.wait(); dec.kill()
    print(name, cues[name]['duration'], 's', os.path.getsize(out))
    # poster: the first frame
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-frames:v', '1', '-q:v', '3', os.path.join(OUT, name + '.jpg')], check=True)
json.dump(cues, open(os.path.join(OUT, 'cues.json'), 'w'), indent=1)
