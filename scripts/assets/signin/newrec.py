"""David's 1 Dec recording (ScreenRecording_12-01-2026_08-18-11, 750 x 1624, 60 fps): helpers for the Signing in clips.
 - fix(a): the red status-bar time "08:19" -> the "21:19" of the 28 Nov recording (so the time is the same in every step);
           the real "ending in" number -> "0123" wherever it is on the screen (template match, page still or moving)
 - keyboard(a): on the NHS login code page the iPhone leaves the keyboard out of screen recordings. Put back the real keyboard from the
           msverify page of the same recording (93.6 s), its suggestion changed to this page's code (869496). It follows the bar above the
           keyboard (^ v and the tick), so it rises and falls with it.
Nothing from the recording that is private is kept: OCR-check every clip.
"""
import subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
def private(name):
    """The real words the recordings showed (used only to match their size on screen) are NOT kept in this repository.
    Put them in a JSON file outside it, {"email": ..., "mobile_end": last 4 digits, "mobile_mask": "XXX-XXX-" + last 5 digits},
    and name that file in the environment variable GMEY_PRIVATE before running this script."""
    import json, os
    return json.load(open(os.environ['GMEY_PRIVATE'], encoding='utf-8'))[name]
W, H = 750, 1624
SRC = None; R = None
PILL = PILLM = TPL = KB = KBM = None; KB_DY = 0
INTER = '/usr/share/fonts/opentype/inter/Inter-Regular.otf'

def grab(t):
    out = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', SRC, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(out, np.uint8).reshape(H, W, 3).copy()

def _pill_box(a):
    r = a[0:80, 0:260].astype(int); m = (r[..., 0] > 190) & (r[..., 1] < 90) & (r[..., 2] < 90)
    ys, xs = np.nonzero(m); return xs.min(), ys.min(), xs.max(), ys.max()

def _check_y(a):
    """bottom of the tick on the bar above the keyboard (None if there is no bar)."""
    band = a[700:1580, 640:700].astype(int).sum(2) < 200
    cnt = band.sum(1); rows = np.nonzero((cnt >= 2) & (cnt <= 22))[0]
    if len(rows) == 0: return None
    # the tick is a short dark mark: the topmost run of rows 12-40 px tall (keys of a real keyboard are lower down)
    runs = np.split(rows, np.nonzero(np.diff(rows) > 3)[0] + 1)
    for r in runs:
        if 12 <= len(r) <= 40 and r[-1] - r[0] <= 40:
            y = 700 + r[-1]
            if (a[y - 36:y + 4, 515:560].astype(int).sum(2) < 200).sum() > 15: continue   # Safari's own bar (reload button beside the tabs button)
            return y
    return None

def setup(src, redact):
    global SRC, R, PILL, PILLM, TPL, KB, KBM, KB_DY
    SRC = src; R = redact
    # old recording's red time pill
    o = R.grab(116.2); x0, y0, x1, y1 = _pill_box(o)
    PILL = (x0, y0, x1, y1, o[y0:y1 + 1, x0:x1 + 1].copy())
    m = Image.new('L', (x1 - x0 + 1, y1 - y0 + 1), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, x1 - x0, y1 - y0), radius=(y1 - y0) // 2, fill=255)
    PILLM = np.asarray(m).astype(np.float32)[..., None] / 255
    # the real ending on the unscrolled code page (49.9 s)
    g = cv2.cvtColor(grab(49.9), cv2.COLOR_RGB2GRAY)
    ya, yb = 440, 485
    dark = (g[ya:yb, 300:700] < 110)
    cols = np.nonzero(dark.any(0))[0] + 300; gaps = np.nonzero(np.diff(cols) > 9)[0]
    xa = cols[gaps[-1] + 1]; xb = cols[-1]
    rows = np.nonzero((g[ya:yb, xa:xb + 1] < 110).any(1))[0] + ya
    TPL = (g[rows[0] - 3:rows[-1] + 4, xa - 3:xb + 4].copy(), 3)
    # the real keyboard from the msverify page
    k = grab(93.6); cy = _check_y(k)
    col = k[:, 375].astype(int).sum(1)
    top = cy + 10
    while top < H - 6 and not (col[top:top + 6] < 735).all(): top += 1   # first row of the keyboard's grey panel under the tick
    KB_DY = top - cy
    kb = k[top:].copy()
    # the panel has round top corners: everything joined to the top corners that is near white is the page, not the keyboard
    flood = np.zeros((kb.shape[0] + 2, kb.shape[1] + 2), np.uint8)
    img = kb.copy()
    for sx in (0, W - 1):
        cv2.floodFill(img, flood, (sx, 0), (255, 0, 255), (12, 12, 12), (12, 12, 12), flags=4 | cv2.FLOODFILL_FIXED_RANGE)
    KBM = (1 - (flood[1:-1, 1:-1] > 0)).astype(np.float32)[..., None]
    KBM = cv2.GaussianBlur(KBM, (3, 3), 0)[..., None] if KBM.ndim == 3 and KBM.shape[2] == 1 else KBM
    if KBM.ndim == 2: KBM = KBM[..., None]
    # suggestion "821590" -> "869496" (the code on the NHS login page)
    sy0, sy1 = 1030 - top, 1056 - top
    reg = kb[max(0, sy0 - 4):sy1 + 6, 250:500].astype(int).sum(2)
    ys, xs = np.nonzero(reg < 300)
    by0 = max(0, sy0 - 4) + ys.min(); by1 = max(0, sy0 - 4) + ys.max(); bx0 = 250 + xs.min(); bx1 = 250 + xs.max()
    bg = tuple(int(v) for v in np.median(kb[by0:by1 + 1, bx1 + 6:bx1 + 30].reshape(-1, 3), 0))
    fg = tuple(int(v) for v in kb[by0:by1 + 1, bx0:bx1 + 1].reshape(-1, 3)[kb[by0:by1 + 1, bx0:bx1 + 1].reshape(-1, 3).astype(int).sum(1).argmin()])
    kb[by0 - 2:by1 + 3, bx0 - 3:bx1 + 4] = bg
    hgt = by1 - by0 + 1; f = None
    for sz in range(14, 60):
        ff = ImageFont.truetype(INTER, sz)
        if ff.getbbox('8')[3] - ff.getbbox('8')[1] > hgt: break
        f = ff
    im = Image.fromarray(kb); d = ImageDraw.Draw(im); tw = f.getlength('869496')
    d.text(((bx0 + bx1) / 2 - tw / 2, by0 - f.getbbox('8')[1]), '869496', font=f, fill=fg)
    KB = np.asarray(im).copy()
    return dict(kb_top=top, dy=KB_DY, pill=PILL[:4], tpl=TPL[0].shape)

def fix(a):
    a = a.copy()
    # status time
    try:
        x0, y0, x1, y1 = _pill_box(a); ox0, oy0, ox1, oy1, p = PILL
        if abs(x0 - ox0) < 8 and abs(y0 - oy0) < 8:
            reg = a[oy0:oy1 + 1, ox0:ox1 + 1].astype(np.float32)
            a[oy0:oy1 + 1, ox0:ox1 + 1] = (reg * (1 - PILLM) + p.astype(np.float32) * PILLM).astype(np.uint8)
    except ValueError:
        pass
    # the real ending -> "0123."
    t, pad = TPL; g = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY)
    res = cv2.matchTemplate(g, t, cv2.TM_CCOEFF_NORMED)
    for _ in range(3):
        _, mv, _, (x, y) = cv2.minMaxLoc(res)
        if mv < 0.72: break
        th, tw = t.shape
        bg = tuple(int(v) for v in np.median(np.concatenate([a[y:y + th, max(0, x - 8):x].reshape(-1, 3), a[y:y + th, x + tw:x + tw + 8].reshape(-1, 3)]), 0))
        sub = a[y:y + th, x:x + tw].astype(int).sum(2); ink = a[y:y + th, x:x + tw].reshape(-1, 3)[sub.argmin()]
        a[y + 1:y + th - 1, x + 1:x + tw - 1] = bg
        f = R.fit(R.SANSB, private('mobile_end')+'.', tw - 2 * pad + 2, var=700)
        im = Image.fromarray(a); d = ImageDraw.Draw(im)
        d.text((x + pad, y + pad - f.getbbox('9')[1]), '0123.', font=f, fill=tuple(int(v) for v in ink)); a = np.asarray(im).copy()
        res[max(0, y - 10):y + 10, max(0, x - 20):x + 20] = -1
    return a

def keyboard(a):
    cy = _check_y(a)
    if cy is None: return a
    top = cy + KB_DY
    if top >= H: return a
    n = min(H - top, len(KB)); k = KB[:n].astype(np.float32); m = KBM[:n]
    a = a.copy(); a[top:top + n] = (a[top:top + n].astype(np.float32) * (1 - m) + k * m).astype(np.uint8)
    if top + n < H: a[top + n:] = KB[-1]
    return a
