"""Signing in clips (28 Nov): replace David's real details in frames of his 21:18 recording with the guide's made-up ones.
Every function takes and returns a 750 x 1624 RGB numpy array (uint8). Nothing real may reach a published clip:
 - SMS (6.1-10.1 s): "Dear David A," -> "Dear Charlotte,"; the private part of the Activation Link -> a made-up code
 - NHS login code pages: the real "ending in" number -> "0123"; on scrolled pages the top line is replaced by a clean status bar
 - App code pages: the real masked number -> "XXX-XXX-00123" (found by template matching, any zoom)
 - My details page and the dialogs over it: the guide's own Charlotte Somers screenshot (step 15) pasted over the details
"""
import os, io, re, base64, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
def private(name):
    """The real words the recordings showed (used only to match their size on screen) are NOT kept in this repository.
    Put them in a JSON file outside it, {"email": ..., "mobile_end": last 4 digits, "mobile_mask": "XXX-XXX-" + last 5 digits},
    and name that file in the environment variable GMEY_PRIVATE before running this script."""
    import json, os
    return json.load(open(os.environ['GMEY_PRIVATE'], encoding='utf-8'))[name]
HERE = os.path.dirname(os.path.abspath(__file__))
INTER = '/usr/share/fonts/opentype/inter/Inter-Regular.otf'
ARIAL = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
SANSB = '/usr/share/fonts/truetype/google-fonts/ofl/sourcesans3/SourceSans3[wght].ttf'
SRC = None

def grab(t):
    out = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', SRC, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(out, np.uint8).reshape(1624, 750, 3).copy()

def fit(path, text, width, lo=10, hi=80, var=None):
    best = None
    for sz in range(lo, hi):
        f = ImageFont.truetype(path, sz)
        if var:
            try: f.set_variation_by_axes([var])
            except Exception: pass
        if f.getlength(text) <= width: best = f
        else: break
    return best

def draw_text(a, xy, text, font, fill):
    im = Image.fromarray(a); ImageDraw.Draw(im).text(xy, text, font=font, fill=fill); return np.asarray(im).copy()

# ---------- SMS ----------
def sms(a):
    a = a.copy(); BG = tuple(int(v) for v in a[1100, 520])           # bubble grey
    blue = tuple(int(v) for v in np.median(a[1030:1050, 70:260][(a[1030:1050, 70:260, 2] > 200) & (a[1030:1050, 70:260, 0] < 90)], 0))
    f = fit(INTER, 'Dear David A,', 222)
    a[360:405, 55:300] = BG
    a = draw_text(a, (63, 367 - f.getbbox('D')[1]), 'Dear Charlotte,', f, (0, 0, 0))
    # link lines 983-1009 (+underline 1014) and 1027-1053 (+1058)
    a[978:1064, 55:520] = BG
    fl = fit(INTER, '01M5A5RZC7Y7XP8FM-', 477 - 63)
    for y, s, end in ((983, 'AB12CD34EF56GH78JK-', False), (1027, 'LM90NP12Q', True)):
        a = draw_text(a, (63, y - fl.getbbox('A')[1]), s, fl, blue)
        w = fl.getlength(s); a[y + 31:y + 33, 61:int(63 + w)] = blue
        if end: a = draw_text(a, (63 + w + 1, y - fl.getbbox('A')[1]), '.', fl, (0, 0, 0))
    return a

# ---------- NHS login the real "ending in" number ----------
def _last_word(a, y0, y1, x0=20, x1=740):
    dark = (a[y0:y1, x0:x1].astype(int).sum(2) < 330).any(0); xs = np.nonzero(dark)[0]
    gaps = np.nonzero(np.diff(xs) > 9)[0]
    return x0 + xs[gaps[-1] + 1], x0 + xs[-1]
def nhs_code_page(a, y0=551, y1=587):
    a = a.copy(); xa, xb = _last_word(a, y0, y1)
    BG = tuple(int(v) for v in a[y0 - 6, 700]); a[y0 - 2:y1 + 3, xa - 2:xb + 4] = BG
    f = ImageFont.truetype(SANSB, 36); f.set_variation_by_axes([700])
    f = fit(SANSB, private('mobile_end')+'.', xb - xa + 2, var=700) or f
    return draw_text(a, (xa, y0 - f.getbbox('9')[1]), '0123.', f, (33, 43, 50))
CLEAN_TOP = None
def nhs_top_band(a):
    """scrolled code page: the line under the status bar shows the number - replace the band with a clean status bar."""
    a = a.copy(); band = CLEAN_TOP.copy(); a[0:66] = band; return a

# ---------- App code page the real masked number ----------
TPL = None
def app_phone(a):
    a = a.copy(); g = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY)
    best = (0, None)
    for s in np.arange(0.9, 1.45, 0.025):
        t = cv2.resize(TPL, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        if t.shape[0] >= g.shape[0] or t.shape[1] >= g.shape[1]: continue
        r = cv2.matchTemplate(g, t, cv2.TM_CCOEFF_NORMED); _, mv, _, ml = cv2.minMaxLoc(r)
        if mv > best[0]: best = (mv, (ml, s, t.shape))
    if best[0] < 0.55: return a, best[0]
    (x, y), s, (h, w) = best[1]
    a[y - 3:y + h + 3, x - 4:x + w + 4] = 255
    f = fit(ARIAL, private('mobile_mask'), w)
    cx = x + w / 2; tw = f.getlength('XXX-XXX-00123')
    return draw_text(a, (cx - tw / 2, y - f.getbbox('X')[1] + 1), 'XXX-XXX-00123', f, (34, 34, 34)), best[0]

# ---------- My details ----------
GUIDE15 = None
def details(a):
    """the redacted part of the page (rows 610-1300) comes from the guide's step 15 screenshot (Charlotte Somers)."""
    a = a.copy(); a[610:1300] = GUIDE15[610:1300]; return a
def dialog(a, R):
    """a dialog over the dimmed details page: outside the dialog, show the redacted page R dimmed the same amount."""
    a = a.copy(); br = a.astype(int).sum(2)
    m = (br > 735); ys, xs = np.nonzero(m[300:1400]); y0, y1 = ys.min() + 300, ys.max() + 300; x0, x1 = xs.min(), xs.max()
    fac = a[1100, 20].astype(float) / np.maximum(R[1100, 20].astype(float), 1)
    out = np.clip(R.astype(float) * fac, 0, 255).astype(np.uint8)
    out[0:610] = a[0:610]; out[1300:] = a[1300:]                       # unchanged top and bottom
    out[y0 - 6:y1 + 7, x0 - 6:x1 + 7] = a[y0 - 6:y1 + 7, x0 - 6:x1 + 7]  # the dialog itself
    return out

def setup(src, guide_html):
    global SRC, TPL, GUIDE15, CLEAN_TOP
    SRC = src
    f = grab(141.0); g = cv2.cvtColor(f, cv2.COLOR_RGB2GRAY)
    # locate the real masked number: the dark text line just above the Send Code button
    ya, yb = 1054, 1073                                     # the real masked number line (under "Phone Number") at 141 s
    xs = np.nonzero((g[ya:yb + 1, 100:650] < 120).any(0))[0] + 100
    TPL = g[ya - 2:yb + 3, xs[0] - 2:xs[-1] + 3].copy()
    s = open(guide_html, encoding='utf-8').read()
    m = re.search(r'<section class="screen[^"]*" id="step-15".*?</section>', s, re.S).group(0)
    b = re.findall(r'src="data:image/jpeg;base64,([^"]+)"', m)[0]
    GUIDE15 = np.asarray(Image.open(io.BytesIO(base64.b64decode(b))).convert('RGB').resize((750, 1624), Image.LANCZOS)).copy()
    # clean status bar on the grey NHS page: from 125 s (NHS login page top), with the grey page colour under it
    c = grab(125.0)[0:66].copy(); c[c.astype(int).sum(2) > 690] = (237, 240, 242); CLEAN_TOP = c
    return (ya, yb, xs[0], xs[-1])
