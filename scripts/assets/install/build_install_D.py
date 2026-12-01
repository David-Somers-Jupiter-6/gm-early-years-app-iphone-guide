"""Installing the App clips, version D (1 Dec, David: "more cinematic … say the action, give time to read it, then do it"): the same
'act' as the Signing in clips – the screen dims, a caption says the action, it fades, the camera moves in on the item, a green box pops
out, the item presses in with a blue ripple, then the camera pulls back and the real change plays. From David's 19:45 recording
(28 Nov, Get patched in: rec_19-45-28_Get.mp4, 60 fps). Replaces proto/build_proto.py (boxes only).
usage: python3 build_install_D.py rec_19-45-28_Get.mp4 OUTDIR [steps]"""
import sys, os, json, subprocess
import numpy as np
from PIL import Image, ImageDraw
SRC, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True); SRC2 = SRC
W, H, FPS = 750, 1624, 30
G = (181, 229, 29); DIM = 0.30
R = None
def grab(t):
    out = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', SRC, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(out, np.uint8).reshape(H, W, 3).copy()
def RED(key, a): return a
def GRAB(t, key=None): return grab(t)
STILL = {}
def actsrc(src): return grab(src[1])
B = dict(app=(42, 110, 189, 294), tab=(574, 1470, 678, 1570), field=(30, 186, 722, 304), search=(32, 96, 600, 210),
         key=(558, 1374, 742, 1475), row=(24, 236, 550, 386), get=(552, 284, 719, 369), ring=(636, 281, 724, 369),
         open=(552, 284, 719, 369), allow1=(376, 922, 645, 1014), allow2=(378, 926, 668, 1030), nhs=(40, 694, 709, 826))
STEPS = {
 'p1': ('Open the App Store', ['Find the App Store on your Home Screen.', 'Tap the App Store.', 'The App Store opens.'],
   [('play', 2.0, 3.2, 1, None, 0, None),
    ('act', ('t', 3.2, None), 'Find the App Store', 'app', None, 2.2, 0, {'cy': 900, 'hold': 1.4}),
    ('act', ('t', 3.2, None), 'Tap the App Store', 'app', (115, 185), 2.2, 1, {'cy': 900}),
    ('play', 4.05, 6.2, 1, None, 2, None),
    ('hold', 6.2, 2.6, None, 2, None, ('The App Store opens', 375, 1250, False, 'glow'))]),
 'p2': ('Search for the App', ['Tap Search at the bottom.', 'Tap the search box.', 'Type gm early years.', 'Tap search on the keyboard.',
        'Look for GM Early Years.'],
   [('play', 6.6, 7.0, 1, None, 0, None),
    ('act', ('t', 7.0, None), 'Tap Search at the bottom', 'tab', (626, 1505), 2.2, 0, {'cy': 760}),
    ('play', 8.5, 9.8, 1, None, 0, None),
    ('act', ('t', 9.8, None), 'Tap the search box', 'field', (376, 245), 1.0, 1, {'cy': 760}),
    ('play', 12.8, 13.7, 1, None, 1, None),
    ('act', ('t', 13.7, None), 'Type gm early years', 'search', None, 1.0, 2, {'cy': 760, 'hold': 0.3}),
    ('play', 13.7, 20.1, 1.5, 'search', 2, None), ('hold', 20.1, 0.8, 'search', 2, None),
    ('act', ('t', 20.1, None), 'Tap search on the keyboard', 'key', (650, 1424), 2.0, 3, {'cy': 760}),
    ('play', 22.6, 23.9, 1, None, 4, None),
    ('act', ('t', 23.9, None), 'Look for GM Early Years', 'row', None, 1.3, 4, {'cy': 1000, 'hold': 1.8})]),
 'p3': ('Download the App', ['Next to GM Early Years, tap Get.', 'Wait while it downloads.', 'When the button says Open, the App is installed.'],
   [('play', 23.9, 24.3, 1, None, 0, None),
    ('act', ('t', 24.3, None), 'Tap Get', 'get', (636, 326), 2.2, 0, {'cy': 760}),
    ('play', 27.6, 27.92, 1, None, 0, None),
    ('act', ('t', 27.92, None), 'Wait while it downloads', 'ring', None, 1.0, 1, {'cy': 760, 'hold': 0.2}),
    ('play', 27.92, 30.233, 1, 'ring', 1, None), ('play', 30.233, 30.9, 1, None, 1, None),
    ('act', ('t', 30.9, None), 'The button now says Open', 'open', None, 2.2, 2, {'cy': 760, 'hold': 1.4}),
    ('hold', 30.9, 2.6, None, 2, None, ('The App is installed', 375, 760, False, 'glow'))]),
 'p4': ('Open the App', ['Tap Open.', 'If you are asked about notifications, tap Allow.', 'The App opens on its sign-in screen.'],
   [('play', 30.9, 31.3, 1, None, 0, None),
    ('act', ('t', 31.3, None), 'Tap Open', 'open', (636, 326), 2.2, 0, {'cy': 760}),
    ('play', 34.0, 36.0, 1, None, 0, None), ('play', 36.6, 37.6, 1, None, 1, None),
    ('act', ('t', 37.6, None), 'Tap Allow', 'allow1', (510, 968), 1.8, 1, {'cy': 600}),
    ('play', 40.0, 41.5, 1, None, 1, None),
    ('act', ('t', 41.5, None), 'Tap Allow', 'allow2', (523, 978), 1.8, 1, {'cy': 600}),
    ('play', 44.7, 45.5, 1, None, 2, None),
    ('hold', 45.5, 3.0, None, 2, None, ('The sign-in screen opens', 375, 920, False, 'glow'))]),
}
class Src:
    """frames in order from a play range, redacted."""
    def __init__(s): s.p = None
    def range(s, a, b, sp, key):
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{a:.3f}', '-to', f'{b + 0.05:.3f}', '-i', SRC2 if (key and key.startswith('n')) else SRC, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        n = max(1, round((b - a) / sp * FPS)); idx = -1; cur = None
        for i in range(n):
            want = round(i * sp * 60)
            while idx < want:
                buf = p.stdout.read(W * H * 3)
                if len(buf) < W * H * 3: break
                cur = np.frombuffer(buf, np.uint8).reshape(H, W, 3); idx += 1
            yield RED(key, cur.copy())
        p.kill()

def first_raw(seg):
    if seg[0] == 'play': return RED(seg[6], GRAB(seg[1], seg[6]))
    if seg[0] == 'hold': return RED(seg[5], GRAB(seg[1], seg[5]))
    if seg[0] == 'act': return actsrc(seg[1])
    return STILL[seg[1]]()

def segframes(seg):
    """yield (raw frame, box, line)."""
    if seg[0] == 'play':
        _, a, b, sp, box, ln, key = seg
        for f in Src().range(a, b, sp, key): yield f, box, ln
    elif seg[0] == 'hold':
        _, t, d, box, ln, key = seg[:6]; f = RED(key, GRAB(t, key))
        for _ in range(round(d * FPS)): yield f, box, ln
    else:
        _, k, d, box, ln = seg[:5]; f = STILL[k]()
        for _ in range(round(d * FPS)): yield f, box, ln

import cv2
from PIL import ImageFont, ImageFilter
BOLD = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
def overlay_r(f, r, a, lw=7):
    if not r or a <= 0: return f
    x0, y0, x1, y1 = [int(round(v)) for v in r]; o = f.astype(np.float32)
    mask = np.ones(o.shape[:2], np.float32); mask[max(0, y0):y1 + 1, max(0, x0):x1 + 1] = 0
    o *= (1 - DIM * a * mask)[..., None]
    im = Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)).convert('RGBA'); L = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(L).rounded_rectangle((x0, y0, x1, y1), radius=10, outline=G + (int(255 * a),), width=lw)
    return np.asarray(Image.alpha_composite(im, L).convert('RGB'))
def ease(u): return u * u * (3 - 2 * u)
def zoomed(raw, cx, cy, z):
    w, h = W / z, H / z; x0 = min(max(cx - w / 2, 0), W - w); y0 = min(max(cy - h / 2, 0), H - h)
    M = np.float32([[z, 0, -x0 * z], [0, z, -y0 * z]])
    return cv2.warpAffine(raw, M, (W, H), flags=cv2.INTER_CUBIC), (x0, y0)
def callout(img, text, x, cy, a, dx=0):
    """white pill with a pointer on its left, like an iOS tip."""
    if a <= 0: return img
    f = ImageFont.truetype(BOLD, 36); tw = f.getlength(text); pw, ph = int(tw + 92), 80
    x = min(x, W - 24 - pw - 30)
    S = Image.new('RGBA', (pw + 60, ph + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
    d.rounded_rectangle((30 + 16, 36, 30 + pw, 36 + ph), radius=ph // 2, fill=(0, 0, 0, 70)); S = S.filter(ImageFilter.GaussianBlur(10))
    d = ImageDraw.Draw(S)
    d.rounded_rectangle((30 + 14, 30, 30 + pw, 30 + ph), radius=ph // 2, fill=(255, 255, 255, 255))
    d.polygon([(30, 30 + ph / 2), (30 + 26, 30 + ph / 2 - 18), (30 + 26, 30 + ph / 2 + 18)], fill=(255, 255, 255, 255))
    d.ellipse((30 + 40, 30 + ph / 2 - 9, 30 + 58, 30 + ph / 2 + 9), fill=(0, 132, 61, 255))
    d.text((30 + 72, 30 + ph / 2), text, font=f, fill=(22, 49, 79, 255), anchor='lm')
    al = np.asarray(S).astype(np.float32); al[..., 3] *= a; S = Image.fromarray(al.astype(np.uint8))
    im = Image.fromarray(img).convert('RGBA'); im.alpha_composite(S, (int(x - 30 + dx), int(cy - 30 - ph / 2)))
    return np.asarray(im.convert('RGB'))
def cine(t, key, bk, Z, label):
    """box fades in, the camera zooms in on it, a callout says what to tap, then zooms back out."""
    raw = RED(key, R.grab(t)); bx = B[bk]; cx, cy = (bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2
    A, I, Hd, O = round(0.45 * FPS), round(0.9 * FPS), round(2.4 * FPS), round(0.7 * FPS)
    if Z == 1: I, Hd, O = 0, round(2.6 * FPS), round(0.3 * FPS)
    for i in range(A + I + Hd + O):
        if i < A: z, a, ca = 1, min(1, (i + 1) / 9), 0
        elif i < A + I: z, a, ca = 1 + (Z - 1) * ease((i - A + 1) / I), 1, 0
        elif i < A + I + Hd: z, a, ca = Z, 1, min(1, (i - A - I + 1) / 9)
        else: u = (i - A - I - Hd + 1) / O; z, a, ca = Z + (1 - Z) * ease(u), 1, max(0, 1 - u * 3)
        img, (x0, y0) = zoomed(raw, cx, cy, z)
        r = ((bx[0] - x0) * z, (bx[1] - y0) * z, (bx[2] - x0) * z, (bx[3] - y0) * z)
        img = overlay_r(img, r, a, lw=int(round(7 * min(z, 1.4))))
        img = callout(img, label, r[2] + 22, (r[1] + r[3]) / 2, ca, dx=(1 - ca) * 14)
        yield img
def tap(t, key, bk, sec):
    """a soft ripple where the finger taps."""
    raw = RED(key, R.grab(t)); bx = B[bk]; cx, cy = (bx[0] + bx[2]) / 2, bx[1] + (bx[3] - bx[1]) * 0.4
    n = round(sec * FPS)
    for i in range(n):
        u = (i + 1) / n; img = overlay_r(raw, bx, 1)
        L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); r = 22 + 58 * ease(u)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(29, 111, 184, int(40 * (1 - u))), outline=(29, 111, 184, int(190 * (1 - u))), width=6)
        d.ellipse((cx - 18, cy - 18, cx + 18, cy + 18), fill=(29, 111, 184, int(130 * (1 - u * 0.6))))
        im = Image.fromarray(img).convert('RGBA'); im.alpha_composite(L); yield np.asarray(im.convert('RGB'))
def app_open(t_home, t_app, sec):
    """iOS-style app opening: the icon grows into the app window (re-created, so only the redacted message is ever shown)."""
    home = R.grab(t_home).astype(np.float32); app = R.sms(R.grab(t_app)).astype(np.float32)
    ix0, iy0, ix1, iy1 = 58, 308, 176, 428; icon = home[iy0:iy1, ix0:ix1].copy()
    n = round(sec * FPS); icx, icy = (ix0 + ix1) / 2, (iy0 + iy1) / 2
    for i in range(n):
        u = (i + 1) / n; e = 1 - (1 - u) ** 3                      # ease-out, like iOS
        s_bg = 1 + 0.06 * e                                           # the Home Screen pushes back
        M = np.float32([[s_bg, 0, icx * (1 - s_bg)], [0, s_bg, icy * (1 - s_bg)]])
        bg = cv2.warpAffine(home, M, (W, H), flags=cv2.INTER_LINEAR) * ((1 - DIM) * (1 - 0.12 * e))   # carries on from the dimmed screen
        x0 = ix0 * (1 - e); y0 = iy0 * (1 - e); x1 = ix1 + (W - ix1) * e; y1 = iy1 + (H - iy1) * e
        w, h = max(2, int(round(x1 - x0))), max(2, int(round(y1 - y0)))
        a_content = min(1, max(0, (e - 0.08) / 0.3))
        win = cv2.resize(app, (w, h), interpolation=cv2.INTER_AREA) * a_content + cv2.resize(icon, (w, h), interpolation=cv2.INTER_LINEAR) * (1 - a_content)
        rad = int(27 * (1 - e) * (w / 118) ** 0.5 + 2) if e < 0.98 else 0
        mask = Image.new('L', (w, h), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), radius=rad, fill=255)
        m = (np.asarray(mask).astype(np.float32) / 255)[..., None]
        X, Y = int(round(x0)), int(round(y0)); X2, Y2 = min(W, X + w), min(H, Y + h)
        out = bg.copy(); out[Y:Y2, X:X2] = out[Y:Y2, X:X2] * (1 - m[:Y2 - Y, :X2 - X]) + win[:Y2 - Y, :X2 - X] * m[:Y2 - Y, :X2 - X]
        yield np.clip(out, 0, 255).astype(np.uint8)
def link_tap(sec):
    """iOS grey press highlight on the link, re-created on the made-up message (shape taken from the real press at 10.15 s)."""
    sms = R.sms(R.grab(8.0)).astype(np.float32); real = R.grab(10.15).astype(int)
    m = (np.abs(real - [204, 203, 207]).sum(2) < 8); region = np.zeros(m.shape, bool)
    for y in range(798, 1064):
        xs = np.nonzero(m[y])[0]
        if len(xs): region[y, xs.min():xs.max() + 1] = True
    bub = np.array([230, 229, 231], np.float32); hl = np.array([204, 203, 207], np.float32)
    w = np.clip(1 - np.abs(sms - bub).sum(2) / 150, 0, 1)[..., None] * region[..., None]
    pressed = np.clip(sms - (bub - hl) * w, 0, 255).astype(np.uint8)
    n = round(sec * FPS); cx, cy = 250, 930
    for i in range(n):
        u = (i + 1) / n; L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); r = 22 + 58 * ease(u)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(29, 111, 184, int(40 * (1 - u))), outline=(29, 111, 184, int(170 * (1 - u))), width=6)
        d.ellipse((cx - 18, cy - 18, cx + 18, cy + 18), fill=(29, 111, 184, int(110 * (1 - u * 0.6))))
        im = Image.fromarray(pressed).convert('RGBA'); im.alpha_composite(L); yield np.asarray(im.convert('RGB'))
    global PRESSED; PRESSED = pressed
PRESSED = None
def swipe(sec):
    """iOS hand-over from Messages to Safari: Messages shrinks and slides away left as Safari slides in from the right."""
    a = PRESSED.astype(np.float32); b = R.grab(10.75).astype(np.float32); BG = np.full((H, W, 3), 96, np.float32)
    n = round(sec * FPS)
    def card(img, sc, x):
        w, h = int(W * sc), int(H * sc); c = cv2.resize(img, (w, h), interpolation=cv2.INTER_AREA)
        mask = Image.new('L', (w, h), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), radius=int(46 * sc), fill=255)
        return c, (np.asarray(mask).astype(np.float32) / 255)[..., None], int(round(x + (W - w) / 2)), int(round((H - h) / 2))
    for i in range(n):
        u = (i + 1) / n; e = u * u * (3 - 2 * u); sc = 1 - 0.1 * np.sin(np.pi * u)
        out = BG.copy()
        for img, x in ((a, -e * (W * 1.04)), (b, (1 - e) * (W * 1.04))):
            c, m, X, Y = card(img, sc, x)
            x0, x1 = max(0, X), min(W, X + c.shape[1]); y0, y1 = max(0, Y), min(H, Y + c.shape[0])
            if x1 <= x0: continue
            cc = c[y0 - Y:y1 - Y, x0 - X:x1 - X]; mm = m[y0 - Y:y1 - Y, x0 - X:x1 - X]
            out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - mm) + cc * mm
        yield np.clip(out, 0, 255).astype(np.uint8)
def label(img, text, cx, top, a, up=True, glow=0.0):
    """centred white pill with a pointer up towards the box (same style as "Tap Messages")."""
    if a <= 0: return img
    a = min(1.0, a)
    f = ImageFont.truetype(BOLD, 36); tw = f.getlength(text); pw, ph = int(tw + 92), 80
    x0 = int(min(max(cx - pw / 2, 24), W - 24 - pw)); y0 = int(top + (22 if up else 0) + (0 if glow >= 0 and not up else (1 - a) * 10))
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((x0, y0 + 6, x0 + pw, y0 + ph + 6), radius=ph // 2, fill=(0, 0, 0, int(80 * (1 - glow))))
    if glow > 0: d.rounded_rectangle((x0 - 10, y0 - 10, x0 + pw + 10, y0 + ph + 10), radius=ph // 2 + 10, fill=(0, 122, 255, int(255 * glow)))
    L = L.filter(ImageFilter.GaussianBlur(10 + 6 * glow)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((x0, y0, x0 + pw, y0 + ph), radius=ph // 2, fill=(255, 255, 255, 255), outline=(208, 218, 228, 255), width=2)
    if up:
        px = min(max(cx, x0 + 50), x0 + pw - 50); d.polygon([(px, y0 - 18), (px - 20, y0 + 2), (px + 20, y0 + 2)], fill=(255, 255, 255, 255))
    d.ellipse((x0 + 26, y0 + ph / 2 - 9, x0 + 44, y0 + ph / 2 + 9), fill=(0, 132, 61, 255))
    d.text((x0 + 58, y0 + ph / 2), text, font=f, fill=(22, 49, 79, 255), anchor='lm')
    al = np.asarray(L).astype(np.float32); al[..., 3] *= min(1.0, a)
    im = Image.fromarray(img).convert('RGBA'); im.alpha_composite(Image.fromarray(np.clip(al, 0, 255).astype(np.uint8))); return np.asarray(im.convert('RGB'))
def tapx(src, cx, cy, sec):
    img = actsrc(src)
    n = round(sec * FPS)
    for i in range(n):
        u = (i + 1) / n; L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); r = 22 + 58 * ease(u)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(29, 111, 184, int(40 * (1 - u))), outline=(29, 111, 184, int(190 * (1 - u))), width=6)
        d.ellipse((cx - 18, cy - 18, cx + 18, cy + 18), fill=(29, 111, 184, int(130 * (1 - u * 0.6))))
        im = Image.fromarray(np.ascontiguousarray(img)).convert('RGBA'); im.alpha_composite(L); yield np.asarray(im.convert('RGB'))
def overlay(f, box, a):
    if not box or a <= 0: return f
    if box == 'dimall': return np.clip(f.astype(np.float32) * (1 - DIM * a), 0, 255).astype(np.uint8)
    x0, y0, x1, y1 = B[box]; o = f.astype(np.float32)
    mask = np.ones(o.shape[:2], np.float32); mask[y0:y1 + 1, x0:x1 + 1] = 0
    o *= (1 - DIM * a * mask)[..., None]
    im = Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)).convert('RGBA'); L = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(L).rectangle((x0, y0, x1, y1), outline=G + (int(255 * a),), width=7)
    return np.asarray(Image.alpha_composite(im, L).convert('RGB'))


# ---------- version D: the 'act' (1 Dec) ----------
def caption(img, text, cy, a):
    """the action, said first: a big white card in the middle of the dimmed screen."""
    if a <= 0: return img
    f = ImageFont.truetype(BOLD, 42); words = text.split(); lines = [text]
    if f.getlength(text) > W - 150:
        best = None
        for i in range(1, len(words)):
            l1, l2 = ' '.join(words[:i]), ' '.join(words[i:]); m = max(f.getlength(l1), f.getlength(l2))
            if best is None or m < best[0]: best = (m, [l1, l2])
        lines = best[1]
    tw = max(f.getlength(l) for l in lines); lh = 54; pw, ph = int(tw + 112), int(36 + lh * len(lines))
    x0 = int(W / 2 - pw / 2); y0 = int(cy - ph / 2 + (1 - a) * 12)
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((x0, y0 + 8, x0 + pw, y0 + ph + 8), radius=30, fill=(0, 0, 0, 90)); L = L.filter(ImageFilter.GaussianBlur(14)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((x0, y0, x0 + pw, y0 + ph), radius=30, fill=(255, 255, 255, 255), outline=(208, 218, 228, 255), width=2)
    d.ellipse((x0 + 30, y0 + ph / 2 - 11, x0 + 52, y0 + ph / 2 + 11), fill=(0, 132, 61, 255))
    for i, l in enumerate(lines): d.text((x0 + 70, y0 + 18 + lh * i + lh / 2), l, font=f, fill=(22, 49, 79, 255), anchor='lm')
    al = np.asarray(L).astype(np.float32); al[..., 3] *= min(1.0, a)
    im = Image.fromarray(img).convert('RGBA'); im.alpha_composite(Image.fromarray(np.clip(al, 0, 255).astype(np.uint8))); return np.asarray(im.convert('RGB'))

def act_frame(raw, bx, z, d, ba, pop=0.0, press=0.0, rip=None, cap=None, lw=7):
    """camera zoom z on the box bx; whole screen dimmed by d, the box lit by ba (its green outline fades in with ba, 'popping' from +pop px);
    press darkens the box (the tap); rip=(x, y, u) a ripple in screen coordinates; cap=(text, cy, a)."""
    cx, cy = (bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2
    img, (x0, y0) = zoomed(raw, cx, cy, z) if z > 1.001 else (raw, (0, 0))
    r = [(bx[0] - x0) * z, (bx[1] - y0) * z, (bx[2] - x0) * z, (bx[3] - y0) * z]
    o = img.astype(np.float32); m = np.ones(o.shape[:2], np.float32)
    ix0, iy0, ix1, iy1 = int(max(0, r[0])), int(max(0, r[1])), int(min(W, r[2] + 1)), int(min(H, r[3] + 1))
    m[iy0:iy1, ix0:ix1] = 1 - ba
    o *= (1 - DIM * d * m)[..., None]
    if press > 0: o[iy0:iy1, ix0:ix1] *= (1 - 0.16 * press)
    im = Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)).convert('RGBA')
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(L)
    if ba > 0:
        q = pop
        dr.rounded_rectangle((r[0] - q, r[1] - q, r[2] + q, r[3] + q), radius=14, outline=G + (int(255 * ba),), width=lw)
    if rip:
        tx, ty, u = rip; tx = (tx - x0) * z; ty = (ty - y0) * z; rr = 24 + 62 * ease(u)
        dr.ellipse((tx - rr, ty - rr, tx + rr, ty + rr), fill=(29, 111, 184, int(40 * (1 - u))), outline=(29, 111, 184, int(190 * (1 - u))), width=6)
        dr.ellipse((tx - 20, ty - 20, tx + 20, ty + 20), fill=(29, 111, 184, int(140 * (1 - u * 0.6))))
    im.alpha_composite(L); out = np.asarray(im.convert('RGB'))
    if cap: out = caption(out, cap[0], cap[1], cap[2])
    return out

def act(seg):
    """('act', src, caption, box, tap or None, Z, line[, opts]): say it, let it be read, fade it, move in, box, press, pull back."""
    src, text, bk, tp, Z = seg[1], seg[2], seg[3], seg[4], seg[5]; o = seg[7] if len(seg) > 7 else {}
    raw = actsrc(src); bx = B[bk]; cy = o.get('cy', 800)
    bw, bh = bx[2] - bx[0], bx[3] - bx[1]; Z = max(1.0, min(Z, (W - 40) / (bw + 30), (H - 120) / (bh + 30)))   # never crop the item itself
    read = o.get('read', min(2.8, max(1.6, 0.9 + 0.055 * len(text))))
    FA, FC, FD, FG = 9, 9, 22, 16
    hold = round(o.get('hold', 0.7 if tp else 1.5) * FPS)
    for i in range(FA): u = ease((i + 1) / FA); yield act_frame(raw, bx, 1, u, 0, cap=(text, cy, u))
    for i in range(round(read * FPS)): yield act_frame(raw, bx, 1, 1, 0, cap=(text, cy, 1))
    for i in range(FC): u = 1 - ease((i + 1) / FC); yield act_frame(raw, bx, 1, 1, 0, cap=(text, cy, u))
    lw = lambda z: int(round(7 * min(z, 1.5)))
    for i in range(FD):
        u = ease((i + 1) / FD); z = 1 + (Z - 1) * u
        yield act_frame(raw, bx, z, 1, u, pop=(1 - u) * 22, lw=lw(z))
    for i in range(hold):   # one slow breath of the box while it waits
        b = float(np.sin(np.pi * i / max(1, hold - 1))) if hold > 1 else 0
        yield act_frame(raw, bx, Z, 1, 1, pop=b * 5, lw=lw(Z))
    if tp:
        n = 20
        for i in range(n):
            u = (i + 1) / n; pr = min(1, (i + 1) / 4) if i < 8 else max(0, 1 - (i - 7) / 6)
            yield act_frame(raw, bx, Z, 1, 1, press=pr, rip=(tp[0], tp[1], u), lw=lw(Z))
    for i in range(FG):
        u = ease((i + 1) / FG); z = Z + (1 - Z) * u
        yield act_frame(raw, bx, z, 1 - u, 1 - u, lw=lw(z))

cues = json.load(open(os.path.join(OUT, 'cues.json'))) if os.path.exists(os.path.join(OUT, 'cues.json')) else {}
only = sys.argv[3:]
for name, (title, lines, segs) in STEPS.items():
    if only and name not in only: continue
    out = os.path.join(OUT, name + '.mp4')
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-vf', 'scale=418:904:flags=lanczos,format=yuv420p', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22',
                           '-profile:v', 'high', '-level', '4.0', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    k = 0; cl = []; alpha = 0.0; shown = None; last = None; lastln = 0
    def emit(img, ln):
        global k
        enc.stdin.write(np.ascontiguousarray(img).tobytes())
        if not cl or cl[-1][2] != ln: cl.append([k / FPS, (k + 1) / FPS, ln])
        else: cl[-1][1] = (k + 1) / FPS
        k += 1
    prevlab = None
    for i, seg in enumerate(segs):
        if seg[0] == 'xf':
            nxt = first_raw(segs[i + 1]); n = round(seg[1] * FPS)
            for j in range(n):
                m = (j + 1) / (n + 1); alpha = max(0, alpha - 1 / 5)
                emit(overlay((last.astype(np.float32) * (1 - m) + nxt.astype(np.float32) * m).astype(np.uint8), shown, alpha), lastln)
            continue
        if seg[0] == 'act':
            for img in act(seg): emit(img, seg[6])
            last = actsrc(seg[1]); shown = None; alpha = 0.0; lastln = seg[6]; continue
        if seg[0] == 'tapx':
            for img in tapx(seg[1], seg[2], seg[3], seg[5]): emit(img, seg[4]); last = img
            shown = None; alpha = 0.0; lastln = seg[4]; continue
        if seg[0] in ('linktap', 'swipe'):
            gen = link_tap(seg[2]) if seg[0] == 'linktap' else swipe(seg[2])
            for img in gen: emit(img, seg[1]); last = img
            shown = None; alpha = 0.0; lastln = seg[1]; continue
        if seg[0] == 'open':
            for img in app_open(seg[1], seg[2], seg[4]): emit(img, seg[3])
            last = R.sms(R.grab(seg[2])); shown = None; alpha = 0.0; lastln = seg[3]; continue
        if seg[0] in ('cine', 'tap'):
            gen = cine(seg[1], seg[2], seg[3], seg[5], seg[6]) if seg[0] == 'cine' else tap(seg[1], seg[2], seg[3], seg[5])
            for img in gen: emit(img, seg[4])
            last = RED(seg[2], R.grab(seg[1]))
            shown = seg[3]; alpha = 1.0; lastln = seg[4]; continue
        lab = seg[6] if seg[0] == 'hold' and len(seg) > 6 else (seg[5] if seg[0] == 'still' and len(seg) > 5 else None)
        nxt = segs[i + 1] if i + 1 < len(segs) else None
        nlab = (nxt[6] if nxt[0] == 'hold' and len(nxt) > 6 else (nxt[5] if nxt[0] == 'still' and len(nxt) > 5 else None)) if nxt else None
        keep_on = bool(lab and nlab == lab)
        cont = bool(lab and prevlab == lab); prevlab = lab
        nseg = round(seg[2] * FPS) if lab else 0; j = 0
        for f, box, ln in segframes(seg):
            if box:
                if box != shown and shown != 'dimall': alpha = 0.0   # from a dimmed screen the box just pops out
                alpha = min(1.0, alpha + 1 / 9); shown = box
            else: alpha = max(0.0, alpha - 1 / 5)
            img = overlay(f, shown, alpha)
            if lab:
                j += 1; steady = len(lab) > 4 and lab[4] == 'glow'
                gl = float(np.sin(np.pi * min(1, max(0, (j / FPS - 0.5) / 1.2))) ** 2) if steady else 0.0
                img = label(img, lab[0], lab[1], lab[2], min(1 if cont else j / 9, 1 if (keep_on or steady) else (nseg - j + 1) / 5), lab[3], gl)
            emit(img, ln); last = f; lastln = ln
    enc.stdin.close(); enc.wait()
    cues[name] = {'title': title, 'lines': lines, 'cues': [[round(a, 2), round(b, 2), l] for a, b, l in cl], 'duration': round(k / FPS, 2)}
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-frames:v', '1', '-q:v', '3', os.path.join(OUT, name + '.jpg')], check=True)
    print(name, cues[name]['duration'], 's', os.path.getsize(out))
json.dump(cues, open(os.path.join(OUT, 'cues.json'), 'w'), indent=1)
