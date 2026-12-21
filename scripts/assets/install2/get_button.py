"""How to install the App: the results show a **Get** button next to GM Early Years, as a first-time carer sees it
(mock-up 6.50; David, 21 Dec 2026: "display Get ... make sure the highlights are around the box correctly").

David's recording shows a cloud-with-arrow there, because the App had been downloaded on that iPhone before. The recording
is not in the repository, so this works on the finished clips: it reads clips/g-inst2-2.mp4 and g-inst2-3.mp4 and writes
g-inst2-2g.mp4 and g-inst2-3g.mp4 (same length, same timings, same look; the old clips are left as they are for the trial).

- The Get button is the real one from the same screen (CBeebies Learn's, one row up), copied into GM Early Years' row.
- Step 2: the results fade in with Get; the last part (the row picked out in gold) is drawn again from the clean picture.
- Step 3: everything up to the tap is drawn again from the clean picture with a gold box that fits the whole button
  (GETBOX), and so is the end, where the button says Open. The tap and the spinner in between are the recording's frames.

- Step 4 (6.51): the gold box round Open at the start fits the whole button too (g-inst2-4g). The still part before the tap
  is drawn again from the clip's first frame; it is held for 0.2 s longer (to 1.60 s), while the old box would still have
  been fading over the recording's frames, so the App starts to open five frames into its own animation.

usage: python3 get_button.py CLIPS_DIR"""
import sys, os
import numpy as np, cv2
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'nhscheck'))
from fx import overlay, hands, Writer, FPS, SX, SY, W, H

CLIPS = sys.argv[1]


def frames(p):
    c = cv2.VideoCapture(p); out = []
    while True:
        ok, f = c.read()
        if not ok: break
        out.append(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))
    assert out and out[0].shape[:2] == (H, W), p
    return out


def bbox(m):
    ys, xs = np.where(m); assert len(xs), 'not found'
    return int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1


F2 = frames(os.path.join(CLIPS, 'g-inst2-2.mp4')); F3 = frames(os.path.join(CLIPS, 'g-inst2-3.mp4'))
RES = F2[int(15.2 * FPS)]                       # the results, clear: after they have faded in, before the row is picked out
assert RES[1011, 560].min() > 250 and RES[330, 560].min() > 250, 'the results picture is not clear'
r = RES.astype(int)
# CBeebies Learn's Get button (a light grey pill) and GM Early Years' cloud (blue), found in the right-hand part of the screen
w = r[280:400, 600:W]; px0, py0, px1, py1 = bbox((abs(w[..., 0] - w[..., 1]) < 6) & (w[..., 0] > 222) & (w[..., 0] < 250) & (w[..., 2] > 226))
px0 += 600; px1 += 600; py0 += 280; py1 += 280
w = r[940:1080, 600:W]; cx0, cy0, cx1, cy1 = bbox((w[..., 2] > 180) & (w[..., 0] < 120))
cx0 += 600; cx1 += 600; cy0 += 940; cy1 += 940
assert 150 < px1 - px0 < 185 and 60 < py1 - py0 < 80, ('Get pill', px0, py0, px1, py1)
assert 45 < cx1 - cx0 < 70 and 45 < cy1 - cy0 < 65, ('cloud', cx0, cy0, cx1, cy1)
dy = (cy0 + cy1) // 2 - (py0 + py1) // 2        # one row down
M = 4
WIN = (min(px0, cx0) - M - 2, min(py0 + dy, cy0) - M - 2, max(px1, cx1) + M + 2, max(py1 + dy, cy1) + M + 2)   # the part of the row that changes
x0, y0, x1, y1 = WIN
assert RES[y0:y1, x0 - 8:x0].min() > 245, 'something else is next to the button'


def with_get(a):
    """a clear picture of the results with Get in GM Early Years' row"""
    a = a.copy(); a[y0:y1, x0:x1] = 255
    a[py0 + dy - M:py1 + dy + M, px0 - M:px1 + M] = RES[py0 - M:py1 + M, px0 - M:px1 + M]
    return a


RESG = with_get(RES)
# the gold box round the whole button, in the recording's 750-wide measure (fx.overlay draws it): the pill and 10 px
GETBOX = (int(round((px0 - 10) / SX)), int(round((py0 + dy - 10) / SY)), int(round((px1 + 10) / SX)), int(round((py1 + dy + 10) / SY)))
print('Get pill', (px0, py0 + dy, px1, py1 + dy), 'cloud was', (cx0, cy0, cx1, cy1), 'gold box (750 measure)', GETBOX)
cloud = (RES[y0:y1, x0:x1].astype(int)[..., 0] < 120)            # where the cloud is dark in red


def write(name, fr):
    path = os.path.join(CLIPS, name + '.mp4'); wr = Writer(path)
    for a in fr: wr.put(a)
    t = wr.close(); Image.fromarray(fr[0]).save(os.path.join(CLIPS, name + '.jpg'), quality=82)
    print(name, f'{t:.2f} s', len(fr), 'frames')


# ------------------------------------------------------------ step 2: Search for the App
HOLD2 = int(round((2.00 + 2.00 + 2.00 + 5.65 + 1.50 + 1.83) * FPS))      # where the last still starts (build_install_clips.py)
HL2 = [dict(box=(22, 858, 728, 1028), t0=15.40, t1=99)]
out = []; faded = 0
for i, f in enumerate(F2):
    if i >= HOLD2:
        out.append(overlay(RESG, HL2, i / FPS)); continue
    win = f[y0:y1, x0:x1].astype(np.float32); res = RES[y0:y1, x0:x1].astype(np.float32)
    a = float(np.clip(((255 - win[..., 0])[cloud]).mean() / max(1.0, ((255 - res[..., 0])[cloud]).mean()), 0, 1))
    if a > 0.03 and np.abs(win - (255 * (1 - a) + res * a)).mean() < 6:      # the results fading in: fade Get in with them
        g = f.copy(); g[y0:y1, x0:x1] = np.clip(255 * (1 - a) + RESG[y0:y1, x0:x1].astype(np.float32) * a, 0, 255).astype(np.uint8)
        out.append(g); faded += 1
    else:
        assert not (i > HOLD2 - 6), ('a frame just before the still does not match the results', i)
        out.append(f)
assert len(out) == len(F2) and faded >= 3, faded
write('g-inst2-2g', out)

# ------------------------------------------------------------ step 3: Download the App
TAP = dict(x=638, y=908, t=3.90)
HL3 = [dict(box=GETBOX, t0=0.40, t1=4.10), dict(box=GETBOX, t0=8.00, t1=99)]
# the last frame that still shows the cloud (its top, clear of the hand): after it the recording shows the spinner
top = lambda f: int(((f[cy0:cy0 + 16, cx0:cx1].astype(int)[..., 2] > 150) & (f[cy0:cy0 + 16, cx0:cx1].astype(int)[..., 0] < 140)).sum())
last = max(i for i in range(int(3.5 * FPS), int(5.0 * FPS)) if top(F3[i]) > 12)
assert int(3.92 * FPS) <= last <= int(4.3 * FPS), last
END3 = int(round((3.92 + 3.07) * FPS))                                    # where the last still (Open) starts
OPEN = F3[int(7.5 * FPS)]; assert OPEN[1011, 560].min() > 250, 'the Open picture is not clear'
out = []
for i, f in enumerate(F3):
    t = i / FPS
    if i <= last: out.append(hands(overlay(RESG, HL3[:1], t), [TAP], t))
    elif i >= END3: out.append(overlay(OPEN, HL3[1:], t))
    else: out.append(f)
assert len(out) == len(F3)
print('step 3: Get until frame', last, f'({last / FPS:.2f} s), Open still from {END3 / FPS:.2f} s')
write('g-inst2-3g', out)

# ------------------------------------------------------------ step 4: Open the App (the gold box round Open at the start)
del F2, F3, out                          # the frames of a whole clip take a few GB: read step 4 one frame at a time
HL4 = [dict(box=GETBOX, t0=0.20, t1=1.60)]; TAP4 = dict(x=636, y=910, t=1.32)
HELD = int(round(1.60 * FPS))          # the old box has gone from the recording's frames by here
cap = cv2.VideoCapture(os.path.join(CLIPS, 'g-inst2-4.mp4')); wr = Writer(os.path.join(CLIPS, 'g-inst2-4g.mp4')); i = 0; BASE4 = None
while True:
    ok, f = cap.read()
    if not ok: break
    f = cv2.cvtColor(f, cv2.COLOR_BGR2RGB)
    if i == 0:
        BASE4 = f; assert BASE4[1011, 560].min() > 250, 'the first frame is not clear'
        w = BASE4.astype(int)[940:1080, 600:W]; ox0, oy0, ox1, oy1 = bbox((abs(w[..., 0] - w[..., 1]) < 6) & (w[..., 0] > 222) & (w[..., 0] < 250) & (w[..., 2] > 226))
        ox0 += 600; ox1 += 600; oy0 += 940; oy1 += 940
        assert abs(ox0 - px0) <= 2 and abs(ox1 - px1) <= 2 and abs(oy0 - (py0 + dy)) <= 3, ('Open pill', ox0, oy0, ox1, oy1)
    a = hands(overlay(BASE4, HL4, i / FPS), [TAP4], i / FPS) if i < HELD else f
    if i == 0: Image.fromarray(a).save(os.path.join(CLIPS, 'g-inst2-4g.jpg'), quality=82)
    wr.put(a); i += 1
print('g-inst2-4g', f'{wr.close():.2f} s', i, 'frames')
