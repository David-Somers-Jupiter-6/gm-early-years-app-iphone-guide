"""Sample (28 Nov): NHS login "Enter your email and password" with dummy details typed in, from David's 21:18 recording.
Frames used: 78.0 s (blank page) and 83.0 s (email box selected, keyboard). The keyboard's password-suggestion bar (David's real
email) is removed; c.somers@example.com is typed one letter at a time; the password shows as dots. Nothing real is shown.
usage: python3 sample_email.py rec_21-18-14.mp4 OUTDIR"""
import sys, os, json, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
SRC, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
W, H, FPS = 750, 1624, 30
EMAIL = 'c.somers@example.com'; NDOTS = 10
FONT = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/sourcesans3/SourceSans3[wght].ttf', 10)
def private(name):
    """The real words the recordings showed (used only to match their size on screen) are NOT kept in this repository.
    Put them in a JSON file outside it, {"email": ..., "mobile_end": last 4 digits, "mobile_mask": "XXX-XXX-" + last 5 digits},
    and name that file in the environment variable GMEY_PRIVATE before running this script."""
    import json, os
    return json.load(open(os.environ['GMEY_PRIVATE'], encoding='utf-8'))[name]
def fit_font():
    for sz in range(26, 48):
        f = ImageFont.truetype(FONT.path, sz)
        try: f.set_variation_by_axes([400])
        except Exception: pass
        if f.getlength(private('email')) >= 499: return f
FONT = fit_font()
def grab(t):
    p = os.path.join(OUT, f'_f{t}.png')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', SRC, '-frames:v', '1', p], check=True)
    return Image.open(p).convert('RGB')
A = grab(78.0); B = grab(83.0)
BG = (237, 240, 242); BORDER = (66, 86, 104); YEL = (255, 231, 50); BLK = (30, 37, 44); CARET = (0, 125, 254)
# clean the keyboard suggestion bar (real email) on B: blend each column between the rows above and below it
b = np.asarray(B).astype(np.float32).copy(); y0, y1 = 1098, 1196
for y in range(y0 + 1, y1):
    w = (y - y0) / (y1 - y0); b[y, 8:742] = b[y0, 8:742] * (1 - w) + b[y1, 8:742] * w
B = Image.fromarray(b.astype(np.uint8))
def field(d, box, focus):
    x0, y0, x1, y1 = box
    if focus:
        d.rectangle([x0 - 8, y0 - 8, x1 + 8, y1 + 8], fill=YEL); d.rectangle([x0, y0, x1, y1], fill=BLK); d.rectangle([x0 + 8, y0 + 8, x1 - 8, y1 - 8], fill=(255, 255, 255))
    else:
        d.rectangle([x0 - 8, y0 - 8, x1 + 8, y1 + 8], fill=BG); d.rectangle([x0, y0, x1, y1], fill=BORDER); d.rectangle([x0 + 4, y0 + 4, x1 - 4, y1 - 4], fill=(255, 255, 255))
def text(d, box, s, caret):
    x0, y0, x1, y1 = box; top = y0 + 33
    asc = FONT.getbbox('d')[1]; d.text((47, top - asc), s, font=FONT, fill=(11, 12, 12))
    if caret: cx = 47 + FONT.getlength(s) + 2; d.rectangle([cx, y0 + 20, cx + 2, y1 - 20], fill=CARET)
def dots(d, box, n, caret):
    x0, y0, x1, y1 = box; cy = (y0 + y1) / 2
    for i in range(n): cx = 48 + 7.5 + i * 23; d.ellipse([cx - 7.5, cy - 7.5, cx + 7.5, cy + 7.5], fill=(11, 12, 12))
    if caret: cx = 48 + n * 23 + 2; d.rectangle([cx, y0 + 20, cx + 2, y1 - 20], fill=CARET)
EA, PA = (32, 501, 717, 595), (32, 780, 511, 874)        # boxes on the page without the keyboard
EB, PB = (32, 449, 717, 543), (32, 728, 511, 822)        # with the keyboard (page moved up 52 px)
CONT = (24, 987, 725, 1115)
def page(kind, typed='', nd=0, caret=True):
    if kind == 'A': im = A.copy(); d = ImageDraw.Draw(im); field(d, EA, False); field(d, PA, False); text(d, EA, typed, False); dots(d, PA, nd, False); return im
    im = B.copy(); d = ImageDraw.Draw(im)
    if kind == 'email': field(d, EB, True); field(d, PB, False); text(d, EB, typed, caret); dots(d, PB, nd, False)
    else: field(d, EB, False); field(d, PB, True); text(d, EB, typed, False); dots(d, PB, nd, caret)
    return im
# highlight box + dim (same style as the install clips)
G = (181, 229, 29)
def lay(im, box, a):
    if not box or a <= 0: return im
    f = np.asarray(im).astype(np.float32); keep = np.zeros(f.shape[:2] + (1,), np.float32); x0, y0, x1, y1 = box; keep[y0:y1 + 1, x0:x1 + 1] = 1
    f = f * (1 - 0.30 * a * (1 - keep)); out = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8))
    o = Image.new('RGBA', out.size, (0, 0, 0, 0)); ImageDraw.Draw(o).rectangle(list(box), outline=G + (int(255 * a),), width=7)
    return Image.alpha_composite(out.convert('RGBA'), o).convert('RGB')
lines = ['Tap the Email address box.', 'Type your NHS login email address.', 'Tap the Password box.', 'Type your password.', 'Tap Continue.']
# 4.08 style (as step 1): show the screen, dim it, label in the middle, the item pops out boxed, box goes, blue tap
BOLD = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
from PIL import ImageFilter
def label(img, text, cy, a):
    """1 Dec (version D): the same big caption card as the other Signing in clips, said before the action."""
    if a <= 0: return img
    a = min(1.0, a); f = ImageFont.truetype(BOLD, 42); pw, ph = int(f.getlength(text) + 112), 90
    x0 = int((W - pw) / 2); y0 = int(cy - ph / 2 + (1 - a) * 12)
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((x0, y0 + 8, x0 + pw, y0 + ph + 8), radius=30, fill=(0, 0, 0, 90)); L = L.filter(ImageFilter.GaussianBlur(14)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((x0, y0, x0 + pw, y0 + ph), radius=30, fill=(255, 255, 255, 255), outline=(208, 218, 228, 255), width=2)
    d.ellipse((x0 + 30, y0 + ph / 2 - 11, x0 + 52, y0 + ph / 2 + 11), fill=(0, 132, 61, 255))
    d.text((x0 + 70, y0 + ph / 2), text, font=f, fill=(22, 49, 79, 255), anchor='lm')
    al = np.asarray(L).astype(np.float32); al[..., 3] *= a
    im = img.convert('RGBA'); im.alpha_composite(Image.fromarray(np.clip(al, 0, 255).astype(np.uint8))); return im.convert('RGB')
def ripple(img, cx, cy, u):
    e = u * u * (3 - 2 * u); L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); r = 22 + 58 * e
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(29, 111, 184, int(40 * (1 - u))), outline=(29, 111, 184, int(190 * (1 - u))), width=6)
    d.ellipse((cx - 18, cy - 18, cx + 18, cy + 18), fill=(29, 111, 184, int(130 * (1 - u * 0.6))))
    im = img.convert('RGBA'); im.alpha_composite(L); return im.convert('RGB')
DIMALL = 'dimall'
def lay(im, box, a):
    if not box or a <= 0: return im
    f = np.asarray(im).astype(np.float32)
    if box == DIMALL: return Image.fromarray(np.clip(f * (1 - 0.30 * a), 0, 255).astype(np.uint8))
    keep = np.zeros(f.shape[:2] + (1,), np.float32); x0, y0, x1, y1 = box; keep[y0:y1 + 1, x0:x1 + 1] = 1
    f = f * (1 - 0.30 * a * (1 - keep)); out = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8))
    o = Image.new('RGBA', out.size, (0, 0, 0, 0)); ImageDraw.Draw(o).rectangle(list(box), outline=G + (int(255 * a),), width=7)
    return Image.alpha_composite(out.convert('RGBA'), o).convert('RGB')
plan = []   # (image function, box, line, label, tap)
def hold(fn, sec, box=None, line=0, lab=None, tap=None):
    n = round(sec * FPS)
    for i in range(n): plan.append((fn, box, line, lab, (tap, (i + 1) / n) if tap else None))
blink = lambda k: (k // 15) % 2 == 0
EA_B, PA_B, EB_B, PB_B = (24, 493, 725, 603), (24, 772, 519, 882), (24, 441, 725, 551), (24, 720, 519, 830)
# part 1: tap the Email address box
hold(lambda k: page('A'), 0.8, None, 0)
hold(lambda k: page('A'), 2.1, DIMALL, 0, ('Tap the Email address box', 688))
hold(lambda k: page('A'), 1.8, EA_B, 0); hold(lambda k: page('A'), 0.4, None, 0)
hold(lambda k: page('A'), 0.6, None, 0, None, (375, 548))
# part 2: type the email address (typed inside the popped-out box)
hold(lambda k: page('email', '', 0, blink(k)), 0.6, None, 1)
hold(lambda k: page('email', '', 0, blink(k)), 2.1, DIMALL, 1, ('Type your NHS login email', 636))
for i in range(1, len(EMAIL) + 1): hold(lambda k, i=i: page('email', EMAIL[:i]), 0.13, EB_B, 1)
hold(lambda k: page('email', EMAIL, 0, blink(k)), 1.0, EB_B, 1); hold(lambda k: page('email', EMAIL, 0, False), 0.4, None, 1)
# part 3: tap the Password box
hold(lambda k: page('email', EMAIL, 0, False), 2.1, DIMALL, 2, ('Tap the Password box', 636))
hold(lambda k: page('email', EMAIL, 0, False), 1.8, PB_B, 2); hold(lambda k: page('email', EMAIL, 0, False), 0.4, None, 2)
hold(lambda k: page('email', EMAIL, 0, False), 0.6, None, 2, None, (160, 775))
# part 4: type the password (dots)
hold(lambda k: page('pw', EMAIL, 0, blink(k)), 0.5, None, 3)
hold(lambda k: page('pw', EMAIL, 0, blink(k)), 2.1, DIMALL, 3, ('Type your password', 636))
for n in range(1, NDOTS + 1): hold(lambda k, n=n: page('pw', EMAIL, n), 0.18, PB_B, 3)
hold(lambda k: page('pw', EMAIL, NDOTS, blink(k)), 1.0, PB_B, 3); hold(lambda k: page('pw', EMAIL, NDOTS, False), 0.4, None, 3)
# part 5: tap Continue
hold(lambda k: page('A', EMAIL, NDOTS), 0.6, None, 4)
hold(lambda k: page('A', EMAIL, NDOTS), 2.1, DIMALL, 4, ('Tap Continue', 688))
hold(lambda k: page('A', EMAIL, NDOTS), 1.8, CONT, 4); hold(lambda k: page('A', EMAIL, NDOTS), 0.4, None, 4)
hold(lambda k: page('A', EMAIL, NDOTS), 0.7, None, 4, None, (375, 1050))
hold(lambda k: page('A', EMAIL, NDOTS), 0.5, None, 4)
# label runs: fade in at the start of a run, out at its end
runs = {}; k = 0
while k < len(plan):
    lab = plan[k][3]; e = k
    while e + 1 < len(plan) and plan[e + 1][3] == lab: e += 1
    for q in range(k, e + 1): runs[q] = (k, e)
    k = e + 1
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-vf', 'scale=418:904:flags=lanczos,format=yuv420p', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22',
                        '-profile:v', 'high', '-level', '4.0', '-movflags', '+faststart', os.path.join(OUT, 'sample_email.mp4')], stdin=subprocess.PIPE)
alpha, shown, cues = 0.0, None, []
for k, (fn, box, ln, lab, tap) in enumerate(plan):
    if box:
        if box != shown and shown != DIMALL: alpha = 0.0
        alpha = min(1, alpha + 1 / 9); shown = box
    else: alpha = max(0, alpha - 1 / 5)
    img = lay(fn(k), shown, alpha)
    if lab: a, e = runs[k]; img = label(img, lab[0], lab[1], min(1, (k - a + 1) / 9, (e - k + 1) / 5))
    if tap: img = ripple(img, tap[0][0], tap[0][1], tap[1])
    enc.stdin.write(np.asarray(img).tobytes())
    if not cues or cues[-1][2] != ln: cues.append([round(k / FPS, 2), round((k + 1) / FPS, 2), ln])
    else: cues[-1][1] = round((k + 1) / FPS, 2)
enc.stdin.close(); enc.wait()
json.dump({'title': 'Enter your email and password', 'lines': lines, 'cues': cues, 'duration': round(len(plan) / FPS, 2)}, open(os.path.join(OUT, 'sample_cues.json'), 'w'))
for t in (78.0, 83.0): os.remove(os.path.join(OUT, f'_f{t}.png'))
print('done', round(len(plan) / FPS, 1), 's; font size', FONT.size)
