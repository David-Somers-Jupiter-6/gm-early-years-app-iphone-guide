"""Check your NHS login clips (6.34): shared drawing helpers.
Frames are RGB uint8. Source frames are 750 x 1624 (David's 19 Dec recording); clips are 836 x 1808 at 30 fps,
the same size and look as clips/g-sign2-*: the page dims, a gold box picks out what to look at, a white hand taps it."""
import os, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W0, H0 = 750, 1624
W, H = 836, 1808
SX, SY = W / W0, H / H0
FPS = 30
SANS = '/usr/share/fonts/truetype/google-fonts/ofl/sourcesans3/SourceSans3[wght].ttf'
INTER = '/usr/share/fonts/opentype/inter/Inter-Regular.otf'
GOLD = (253, 205, 0)
DIMC = np.array([2, 17, 23], np.float32)     # measured from g-sign2-3: the dim is this colour at 54 %
DIMA = 0.54


def font(sz, wght=400, path=SANS):
    f = ImageFont.truetype(path, sz)
    try: f.set_variation_by_axes([wght])
    except Exception: pass
    return f


# ---------------------------------------------------------------- reading the recording
class Src:
    def __init__(s, path): s.path = path
    def grab(s, t):
        out = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', s.path, '-frames:v', '1', '-f', 'rawvideo',
                              '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
        return np.frombuffer(out, np.uint8).reshape(H0, W0, 3).copy()
    def run(s, a, b):
        """frames from a to b at 30 fps (the recording has a variable frame rate)"""
        n = int(round((b - a) * FPS))
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{a:.3f}', '-i', s.path, '-t', f'{(b - a) + 0.5:.3f}', '-vf', f'fps={FPS}',
                              '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        last = None
        for i in range(n):
            buf = p.stdout.read(W0 * H0 * 3)
            if len(buf) == W0 * H0 * 3: last = np.frombuffer(buf, np.uint8).reshape(H0, W0, 3).copy()
            yield last
        p.stdout.close(); p.wait()


# ---------------------------------------------------------------- text on the page
def text(a, xy, s, f, fill, spacing=0.0):
    im = Image.fromarray(a); d = ImageDraw.Draw(im)
    if not spacing: d.text(xy, s, font=f, fill=fill)
    else:
        x, y = xy
        for ch in s: d.text((x, y), ch, font=f, fill=fill); x += f.getlength(ch) + spacing
    return np.asarray(im).copy()

def text_w(s, f, spacing=0.0): return sum(f.getlength(c) for c in s) + spacing * len(s) if spacing else f.getlength(s)

def fill(a, box, col):
    x0, y0, x1, y1 = box; a = a.copy(); a[y0:y1, x0:x1] = col; return a


# ---------------------------------------------------------------- the clean status bar (9:41), as in g-sign2-*
_BAND = None
def band():
    global _BAND
    if _BAND is None:
        p = os.path.join(HERE, 'statusbar.png')
        _BAND = np.asarray(Image.open(p).convert('RGB')).astype(np.float32)
    return _BAND
def status(a):
    """a: 836-wide frame. The band's light grey (234,238,240) becomes the page's own colour under it."""
    B = band(); h = B.shape[0]
    bg = a[60, 6].astype(np.float32)
    g = B.mean(2, keepdims=True); d = np.clip((236.0 - g) / 236.0, 0, 1)
    out = bg * (1 - d) + B * d
    a = a.copy(); a[:h] = np.clip(out, 0, 255).astype(np.uint8); return a


# ---------------------------------------------------------------- highlight box, dim, hand
def ez(u): u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)
def pr(t, a, b): return 0.0 if t <= a else 1.0 if t >= b else (t - a) / (b - a)

def S(box):
    x0, y0, x1, y1 = box
    return (int(round(x0 * SX)), int(round(y0 * SY)), int(round(x1 * SX)), int(round(y1 * SY)))

_HL = {}
def hl_layers(box, r=14):
    """(keep mask, gold ring RGBA) for a box given in 750 coordinates; cached."""
    if box in _HL: return _HL[box]
    x0, y0, x1, y1 = S(box)
    keep = np.zeros((H, W), np.uint8)
    cv2.rectangle(keep, (x0 + r, y0), (x1 - r, y1), 255, -1); cv2.rectangle(keep, (x0, y0 + r), (x1, y1 - r), 255, -1)
    for cx, cy in ((x0 + r, y0 + r), (x1 - r, y0 + r), (x0 + r, y1 - r), (x1 - r, y1 - r)): cv2.circle(keep, (cx, cy), r, 255, -1, cv2.LINE_AA)
    keepf = cv2.GaussianBlur(keep, (0, 0), 1.2).astype(np.float32) / 255.0
    ring = np.zeros((H, W), np.uint8)
    def rr(img, pad, th):
        a0, b0, a1, b1 = x0 - pad, y0 - pad, x1 + pad, y1 + pad; R = r + pad
        cv2.line(img, (a0 + R, b0), (a1 - R, b0), 255, th, cv2.LINE_AA); cv2.line(img, (a0 + R, b1), (a1 - R, b1), 255, th, cv2.LINE_AA)
        cv2.line(img, (a0, b0 + R), (a0, b1 - R), 255, th, cv2.LINE_AA); cv2.line(img, (a1, b0 + R), (a1, b1 - R), 255, th, cv2.LINE_AA)
        for (cx, cy, s0) in ((a0 + R, b0 + R, 180), (a1 - R, b0 + R, 270), (a1 - R, b1 - R, 0), (a0 + R, b1 - R, 90)):
            cv2.ellipse(img, (cx, cy), (R, R), 0, s0, s0 + 90, 255, th, cv2.LINE_AA)
    rr(ring, 4, 8)
    glow = np.zeros((H // 4, W // 4), np.uint8)
    g2 = np.zeros((H, W), np.uint8); rr(g2, 4, 16)
    glow = cv2.resize(cv2.GaussianBlur(cv2.resize(g2, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 3.2), (W, H), interpolation=cv2.INTER_LINEAR)
    ga = np.maximum(ring.astype(np.float32) / 255.0, glow.astype(np.float32) / 255.0 * 0.75)
    _HL[box] = (keepf, ga)
    return _HL[box]

def overlay(a, hls, t):
    """hls: list of dict(box, t0, t1). Dims the page outside the boxes and draws their gold rings."""
    act = []
    for h in hls:
        k = ez(pr(t, h['t0'], h['t0'] + 0.35)) * (1 - ez(pr(t, h['t1'] - 0.3, h['t1'])))
        if k > 0.004: act.append((h, k))
    if not act: return a
    f = a.astype(np.float32)
    d = max(k for _, k in act) * DIMA * max(h.get('dim', 1.0) for h, _ in act)
    keep = np.zeros((H, W), np.float32)
    for h, k in act: keep = np.maximum(keep, hl_layers(h['box'])[0] * k)
    m = (d * (1 - keep))[..., None]
    f = f * (1 - m) + DIMC * m
    for h, k in act:
        ga = (hl_layers(h['box'])[1] * k)[..., None]
        f = f * (1 - ga) + np.array(GOLD, np.float32) * ga
    return np.clip(f, 0, 255).astype(np.uint8)

_HAND = None
def hand_img():
    global _HAND
    if _HAND is None:
        p = '/tmp/nhscheck_hand.png'
        subprocess.run(['rsvg-convert', '-w', '168', os.path.join(HERE, 'hand.svg'), '-o', p], check=True)
        im = np.asarray(Image.open(p).convert('RGBA')).astype(np.float32)
        _HAND = (im, (71.5, 14.3))     # the fingertip
    return _HAND

def paste_rgba(f, img, x, y, alpha):
    h, w = img.shape[:2]; x = int(round(x)); y = int(round(y))
    xa, ya, xb, yb = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if xa >= xb or ya >= yb: return f
    sub = img[ya - y:yb - y, xa - x:xb - x]
    al = sub[..., 3:4] / 255.0 * alpha
    f[ya:yb, xa:xb] = f[ya:yb, xa:xb] * (1 - al) + sub[..., :3] * al
    return f

def hands(a, taps, t):
    """taps: list of dict(x, y (750 coords), t). The hand slides in, taps (a blue ring spreads), and leaves."""
    out = None
    for tp in taps:
        t0 = tp['t']; lt = t - t0
        if lt < -0.8 or lt > 0.9: continue
        if out is None: out = a.astype(np.float32)
        X, Y = tp['x'] * SX, tp['y'] * SY
        img, (hx, hy) = hand_img()
        dx0, dy0 = tp.get('from', (150, 260))
        if lt < -0.1: u = ez(pr(lt, -0.8, -0.1)); ox, oy = dx0 * (1 - u), dy0 * (1 - u); al = ez(pr(lt, -0.8, -0.55))
        elif lt < 0.45: ox = oy = 0; al = 1.0
        else: u = ez(pr(lt, 0.45, 0.9)); ox, oy = 60 * u, 110 * u; al = 1 - u
        sc = 1.0 - 0.07 * (ez(pr(lt, -0.08, 0.0)) * (1 - ez(pr(lt, 0.1, 0.22))))
        im = img if sc > 0.999 else cv2.resize(img, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA)
        # the ring where the finger touches
        if 0 <= lt <= 0.55:
            u = lt / 0.55; R = 16 + 52 * ez(u); ra = 0.9 * (1 - u)
            ring = np.zeros((H, W), np.uint8); cv2.circle(ring, (int(X), int(Y)), int(R), 255, 6, cv2.LINE_AA)
            disc = np.zeros((H, W), np.uint8); cv2.circle(disc, (int(X), int(Y)), int(R), 255, -1, cv2.LINE_AA)
            m = (ring.astype(np.float32) / 255.0 * ra + disc.astype(np.float32) / 255.0 * ra * 0.18)[..., None]
            out = out * (1 - m) + np.array([110, 190, 255], np.float32) * m
        out = paste_rgba(out, im, X + ox - hx * sc, Y + oy - hy * sc, al)
    return a if out is None else np.clip(out, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------- writing a clip
class Writer:
    def __init__(s, path):
        s.path = path; s.n = 0
        s.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                                '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-profile:v', 'high', '-pix_fmt', 'yuv420p',
                                '-g', '60', '-movflags', '+faststart', path], stdin=subprocess.PIPE)
    def put(s, a): s.p.stdin.write(np.ascontiguousarray(a).tobytes()); s.n += 1
    def close(s): s.p.stdin.close(); s.p.wait(); return s.n / FPS

def up(a): return cv2.resize(a, (W, H), interpolation=cv2.INTER_CUBIC)
