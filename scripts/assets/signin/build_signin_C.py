"""Version C of step 1 (29 Nov): zoom in on Messages with "Tap Messages", zoom out, then (as B) real press of the Messages icon, then the app opening re-created from the redacted message
(the real opening frames show David's details), then a pause on the message.
Signing in prototype (28 Nov): 8 guided clips from David's 21:18 recording (Safari sign-in), his real details replaced (redact.py).
Step 3 (email and password) is sample_email.py's clip. Each action pauses with a green box (rest dimmed); captions -> cues.json.
usage: python3 build_signin.py rec_21-18-14.mp4 GUIDE.html OUTDIR SAMPLE_DIR"""
import sys, os, json, shutil, subprocess
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import redact as R
SRC, GUIDE, OUT, SAMPLE = sys.argv[1:5]; os.makedirs(OUT, exist_ok=True)
R.setup(SRC, GUIDE)
W, H, FPS = 750, 1624, 30
G = (181, 229, 29); DIM = 0.30
COOKIE = np.asarray(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cookies_clean.png')).convert('RGB')).copy()
DET = R.details(R.grab(190.0))
def RED(key, a):
    if key is None: return a
    if key == 'sms': return R.sms(a)
    if key == 'code': return R.nhs_code_page(a)
    if key == 'top': return R.nhs_top_band(a)
    if key == 'topbtn':   # the iPhone presses Continue itself once the code is filled in: show the button as it was a moment before
        a = R.nhs_top_band(a); g = R.grab(113.6); a[690:812] = g[1220:1342]; return a
    if key == 'app': return R.app_phone(a)[0]
    raise KeyError(key)
STILL = {'cookie': lambda: COOKIE, 'det': lambda: DET, 'dlgA': lambda: R.dialog(R.grab(186.0), DET), 'dlgI': lambda: R.dialog(R.grab(170.0), DET)}

B = dict(banner2=(12, 50, 738, 212), msg=(36, 292, 200, 486), bubble=(20, 82, 556, 1476), link=(52, 798, 500, 1068), nhsbtn=(42, 634, 707, 761),
         cookie=(18, 584, 732, 722), banner=(14, 82, 736, 250), field=(24, 932, 726, 1040), filled=(24, 405, 726, 505),
         cont4=(24, 690, 726, 815), yes=(22, 688, 730, 880), cont5=(24, 1018, 726, 1140), phone=(270, 1004, 530, 1084),
         send=(52, 1096, 747, 1211), msban=(14, 78, 738, 255), field7=(60, 358, 748, 485), sugg=(170, 955, 580, 1055),
         verify=(60, 1150, 748, 1278), close=(95, 848, 278, 958), ok=(95, 788, 652, 898))
# segments: ('play', from, to, speed, box, line, redact) | ('hold', t, sec, box, line, redact) | ('still', key, sec, box, line) | ('xf', sec)
STEPS = {
 's1': ('Open your Activation Link', ['Open the Messages app.', 'Find the text about your GM Early Years App account.', 'Tap the link in the text.',
        'The sign-in page opens in Safari.'],
   [('play', 3.6, 5.3, 1, None, 0, None), ('cine', 5.3, None, 'msg', 0, 1.7, 'Tap Messages'),
    ('tap', 5.3, None, 'msg', 0, 0.55), ('play', 5.42, 5.55, 1, 'msg', 0, None), ('open', 5.3, 8.0, 0, 0.45), ('hold', 8.0, 1.6, None, 0, 'sms'),
    ('hold', 8.0, 1.6, 'dimall', 1, 'sms', ('Find the GM Early Years text', 375, 772, False)),
    ('hold', 8.0, 2.4, 'bubble', 1, 'sms'), ('hold', 8.0, 0.6, None, 1, 'sms'),
    ('hold', 8.0, 1.4, 'dimall', 2, 'sms', ('Tap the link', 375, 772, False)),
    ('hold', 8.0, 2.0, 'link', 2, 'sms'), ('hold', 8.0, 0.6, None, 2, 'sms'),
    ('linktap', 2, 0.6), ('swipe', 3, 0.5), ('play', 10.75, 13.2, 1, None, 3, None),
    ('hold', 13.2, 2.8, None, 3, None, ('The sign-in page opens', 375, 1352, False, 'glow'))]),
 's2': ('Continue to NHS login', ['Tap Continue to NHS login.', 'If you see a message about cookies, tap Accept all cookies.', 'The NHS login page opens.'],
   [('hold', 13.2, 0.8, None, 0, None), ('hold', 13.2, 1.6, 'dimall', 0, None, ('Tap Continue to NHS login', 375, 880, False)),
    ('hold', 13.2, 2.0, 'nhsbtn', 0, None), ('hold', 13.2, 0.5, None, 0, None), ('tapx', ('t', 13.2, None), 375, 697, 0, 0.6),
    ('play', 16.25, 17.45, 1, None, 0, None), ('xf', 0.35),
    ('still', 'cookie', 0.8, None, 1), ('still', 'cookie', 1.6, 'dimall', 1, ('Tap Accept all cookies', 375, 900, False)),
    ('still', 'cookie', 2.0, 'cookie', 1), ('still', 'cookie', 0.5, None, 1), ('tapx', ('s', 'cookie'), 375, 653, 1, 0.6), ('xf', 0.35),
    ('hold', 18.25, 3.0, None, 2, None, ('The NHS login page opens', 375, 1250, False, 'glow'))]),
 's4': ('Enter the security code', ['NHS login texts a 6-digit security code to your mobile.', 'Tap the Security code box.',
        'Add the code from the text message.', 'Tap Continue.'],
   [('hold', 110.5, 1.0, None, 0, 'code'), ('play', 111.4, 113.6, 1, None, 0, 'code'),
    ('hold', 113.6, 1.5, 'dimall', 0, 'code', ('NHS login texts you a code', 375, 560, False)), ('hold', 113.6, 2.2, 'banner', 0, 'code'), ('hold', 113.6, 0.4, None, 0, 'code'),
    ('hold', 113.6, 1.5, 'dimall', 1, 'code', ('Tap the Security code box', 375, 700, False)), ('hold', 113.6, 1.8, 'field', 1, 'code'), ('hold', 113.6, 0.4, None, 1, 'code'),
    ('tapx', ('t', 113.6, 'code'), 375, 986, 1, 0.6), ('xf', 0.35),
    ('hold', 116.2, 0.6, None, 2, 'top'), ('hold', 116.2, 1.5, 'dimall', 2, 'top', ('Add the code from the text', 375, 700, False)), ('hold', 116.2, 2.0, 'banner2', 2, 'top'),
    ('xf', 0.35), ('hold', 118.6, 1.6, 'filled', 2, 'topbtn'), ('hold', 118.6, 0.4, None, 2, 'topbtn'),
    ('hold', 118.6, 1.5, 'dimall', 3, 'topbtn', ('Tap Continue', 375, 1100, False)), ('hold', 118.6, 1.8, 'cont4', 3, 'topbtn'), ('hold', 118.6, 0.4, None, 3, 'topbtn'),
    ('tapx', ('t', 118.6, 'topbtn'), 375, 752, 3, 0.6), ('hold', 118.6, 0.4, None, 3, 'topbtn')]),
 's5': ('Trust this device', ['If this is your own iPhone, tap Yes, trust this device.', 'Tap Continue.', 'Wait while NHS login checks your details.'],
   [('hold', 125.0, 0.8, None, 0, None), ('hold', 125.0, 1.5, 'dimall', 0, None, ('Tap Yes, trust this device', 375, 1210, False)),
    ('hold', 125.0, 2.0, 'yes', 0, None), ('hold', 125.0, 0.4, None, 0, None), ('tapx', ('t', 125.0, None), 376, 745, 0, 0.6), ('xf', 0.25),
    ('hold', 133.0, 0.6, None, 1, None), ('hold', 133.0, 1.5, 'dimall', 1, None, ('Tap Continue', 375, 500, False)),
    ('hold', 133.0, 1.8, 'cont5', 1, None), ('hold', 133.0, 0.4, None, 1, None), ('tapx', ('t', 133.0, None), 375, 1079, 1, 0.6),
    ('play', 134.3, 137.3, 1, None, 2, None), ('hold', 137.3, 2.8, None, 2, None, ('NHS login checks your details', 375, 1150, False, 'glow'))]),
 's6': ('Get your App code', ['Check these are the last digits of your mobile number.', 'Tap Send Code.', 'The App texts you a code from msverify.'],
   [('hold', 141.0, 0.8, None, 0, 'app'), ('hold', 141.0, 1.5, 'dimall', 0, 'app', ('Check the number is yours', 375, 760, False)),
    ('hold', 141.0, 2.4, 'phone', 0, 'app'), ('hold', 141.0, 0.4, None, 0, 'app'),
    ('hold', 141.0, 1.5, 'dimall', 1, 'app', ('Tap Send Code', 375, 760, False)), ('hold', 141.0, 1.8, 'send', 1, 'app'), ('hold', 141.0, 0.4, None, 1, 'app'),
    ('tapx', ('t', 141.0, 'app'), 400, 1153, 1, 0.6), ('play', 145.2, 146.3, 1, None, 1, 'app'), ('xf', 0.4),
    ('hold', 151.6, 0.6, None, 2, 'app'), ('hold', 151.6, 1.5, 'dimall', 2, 'app', ('msverify texts you a code', 375, 700, False)),
    ('hold', 151.6, 2.6, 'msban', 2, 'app')]),
 's7': ('Enter your App code', ['Tap the code box.', 'Tap the code shown above the keyboard.', 'Tap Verify Code.', 'Wait while the App opens.'],
   [('hold', 152.2, 0.6, None, 0, 'app'), ('hold', 152.2, 1.5, 'dimall', 0, 'app', ('Tap the code box', 375, 640, False)),
    ('hold', 152.2, 1.8, 'field7', 0, 'app'), ('hold', 152.2, 0.4, None, 0, 'app'), ('tapx', ('t', 152.2, 'app'), 404, 421, 0, 0.6),
    ('hold', 152.2, 1.5, 'dimall', 1, 'app', ('Tap the code above the keyboard', 375, 640, False)), ('hold', 152.2, 1.8, 'sugg', 1, 'app'), ('hold', 152.2, 0.4, None, 1, 'app'),
    ('tapx', ('t', 152.2, 'app'), 375, 1005, 1, 0.6), ('xf', 0.3), ('hold', 155.6, 0.8, None, 1, 'app'), ('xf', 0.3),
    ('hold', 158.6, 0.6, None, 2, 'app'), ('hold', 158.6, 1.5, 'dimall', 2, 'app', ('Tap Verify Code', 375, 1310, False)),
    ('hold', 158.6, 1.8, 'verify', 2, 'app'), ('hold', 158.6, 0.4, None, 2, 'app'), ('tapx', ('t', 158.6, 'app'), 404, 1214, 2, 0.6),
    ('play', 159.0, 160.4, 1, None, 3, 'app'), ('play', 160.4, 162.9, 3, None, 3, None),
    ('hold', 162.9, 2.6, None, 3, None, ('Wait while the App opens', 375, 760, False, 'glow'))]),
 's8': ('You are signed in', ['If you see Assessment Forms Status, tap Close.', 'If you see Information, tap OK.',
        'If Assessment Forms Status shows again, tap Close.', 'Your details show. You are signed in.'],
   [('still', 'dlgA', 0.8, None, 0), ('still', 'dlgA', 1.5, 'dimall', 0, ('Tap Close', 375, 1030, False)), ('still', 'dlgA', 1.8, 'close', 0),
    ('still', 'dlgA', 0.4, None, 0), ('tapx', ('s', 'dlgA'), 186, 903, 0, 0.6), ('xf', 0.3),
    ('still', 'dlgI', 0.6, None, 1), ('still', 'dlgI', 1.5, 'dimall', 1, ('Tap OK', 375, 1030, False)), ('still', 'dlgI', 1.8, 'ok', 1),
    ('still', 'dlgI', 0.4, None, 1), ('tapx', ('s', 'dlgI'), 373, 843, 1, 0.6), ('xf', 0.3),
    ('still', 'dlgA', 0.6, None, 2), ('still', 'dlgA', 1.5, 'dimall', 2, ('Tap Close again', 375, 1030, False)), ('still', 'dlgA', 1.8, 'close', 2),
    ('still', 'dlgA', 0.4, None, 2), ('tapx', ('s', 'dlgA'), 186, 903, 2, 0.6), ('xf', 0.35),
    ('still', 'det', 3.0, None, 3, ('You are signed in', 375, 1410, False, 'glow'))]),
}

class Src:
    """frames in order from a play range, redacted."""
    def __init__(s): s.p = None
    def range(s, a, b, sp, key):
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{a:.3f}', '-to', f'{b + 0.05:.3f}', '-i', SRC, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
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
    if seg[0] == 'play': return RED(seg[6], R.grab(seg[1]))
    if seg[0] == 'hold': return RED(seg[5], R.grab(seg[1]))
    return STILL[seg[1]]()

def segframes(seg):
    """yield (raw frame, box, line)."""
    if seg[0] == 'play':
        _, a, b, sp, box, ln, key = seg
        for f in Src().range(a, b, sp, key): yield f, box, ln
    elif seg[0] == 'hold':
        _, t, d, box, ln, key = seg[:6]; f = RED(key, R.grab(t))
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
    img = RED(src[2], R.grab(src[1])) if src[0] == 't' else STILL[src[1]]()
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

cues = json.load(open(os.path.join(OUT, 'cues.json'))) if os.path.exists(os.path.join(OUT, 'cues.json')) else {}
only = sys.argv[5:]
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
# step 3: the email and password sample
shutil.copy(os.path.join(SAMPLE, 'sample_email.mp4'), os.path.join(OUT, 's3.mp4'))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(OUT, 's3.mp4'), '-frames:v', '1', '-q:v', '3', os.path.join(OUT, 's3.jpg')], check=True)
c3 = json.load(open(os.path.join(SAMPLE, 'sample_cues.json'))); c3['title'] = 'Enter your email and password'; cues['s3'] = c3
json.dump(cues, open(os.path.join(OUT, 'cues.json'), 'w'), indent=1)
