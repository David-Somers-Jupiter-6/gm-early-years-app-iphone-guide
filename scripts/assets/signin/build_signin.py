"""Signing in prototype (28 Nov): 8 guided clips from David's 21:18 recording (Safari sign-in), his real details replaced (redact.py).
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
    if key == 'app': return R.app_phone(a)[0]
    raise KeyError(key)
STILL = {'cookie': lambda: COOKIE, 'det': lambda: DET, 'dlgA': lambda: R.dialog(R.grab(186.0), DET), 'dlgI': lambda: R.dialog(R.grab(170.0), DET)}

B = dict(msg=(50, 302, 184, 435), bubble=(14, 345, 545, 1110), link=(52, 798, 500, 1068), nhsbtn=(42, 634, 707, 761),
         cookie=(18, 584, 732, 722), banner=(14, 82, 736, 250), field=(24, 932, 726, 1040), filled=(24, 405, 726, 505),
         cont4=(24, 690, 726, 815), yes=(22, 688, 730, 880), cont5=(24, 1018, 726, 1140), phone=(270, 1004, 530, 1084),
         send=(52, 1096, 747, 1211), msban=(14, 78, 738, 255), field7=(60, 358, 748, 485), sugg=(170, 955, 580, 1055),
         verify=(60, 1150, 748, 1278), close=(95, 848, 278, 958), ok=(95, 788, 652, 898))
# segments: ('play', from, to, speed, box, line, redact) | ('hold', t, sec, box, line, redact) | ('still', key, sec, box, line) | ('xf', sec)
STEPS = {
 's1': ('Open your Activation Link', ['Open the Messages app.', 'Find the text about your GM Early Years App account.', 'Tap the link in the text.',
        'The sign-in page opens in Safari.'],
   [('play', 3.6, 5.3, 1, None, 0, None), ('hold', 5.3, 2.2, 'msg', 0, None), ('play', 5.3, 5.42, 1, 'msg', 0, None), ('xf', 0.45),
    ('hold', 8.0, 2.6, 'bubble', 1, 'sms'), ('hold', 8.0, 2.4, 'link', 2, 'sms'), ('xf', 0.4),
    ('play', 11.1, 13.2, 1, None, 3, None), ('hold', 13.2, 1.6, None, 3, None)]),
 's2': ('Continue to NHS login', ['Tap Continue to NHS login.', 'If you see a message about cookies, tap Accept all cookies.', 'The NHS login page opens.'],
   [('hold', 13.2, 0.4, None, 0, None), ('hold', 13.2, 2.4, 'nhsbtn', 0, None), ('play', 16.0, 16.4, 1, 'nhsbtn', 0, None),
    ('play', 16.4, 17.45, 1, None, 0, None), ('xf', 0.35), ('still', 'cookie', 2.8, 'cookie', 1), ('xf', 0.35),
    ('hold', 18.25, 2.2, None, 2, None)]),
 's4': ('Enter the security code', ['NHS login texts a 6-digit security code to your mobile.', 'Tap the Security code box.',
        'Add the code from the text message.', 'Tap Continue.'],
   [('hold', 110.5, 1.2, None, 0, 'code'), ('play', 111.4, 113.6, 1, None, 0, 'code'), ('hold', 113.6, 2.4, 'banner', 0, 'code'),
    ('hold', 113.6, 2.2, 'field', 1, 'code'), ('xf', 0.4), ('hold', 116.2, 0.8, None, 2, 'top'), ('xf', 0.3),
    ('hold', 118.6, 2.0, 'filled', 2, 'top'), ('hold', 118.6, 2.0, 'cont4', 3, 'top')]),
 's5': ('Trust this device', ['If this is your own iPhone, tap Yes, trust this device.', 'Tap Continue.', 'Wait while NHS login checks your details.'],
   [('hold', 125.0, 0.5, None, 0, None), ('hold', 125.0, 2.4, 'yes', 0, None), ('xf', 0.25), ('hold', 133.0, 1.0, 'yes', 0, None),
    ('hold', 133.0, 2.2, 'cont5', 1, None), ('play', 134.3, 137.3, 1, None, 2, None), ('hold', 137.3, 1.2, None, 2, None)]),
 's6': ('Get your App code', ['Check these are the last digits of your mobile number.', 'Tap Send Code.', 'The App texts you a code from msverify.'],
   [('hold', 141.0, 0.5, None, 0, 'app'), ('hold', 141.0, 2.6, 'phone', 0, 'app'), ('hold', 141.0, 2.2, 'send', 1, 'app'),
    ('play', 145.0, 145.2, 1, 'send', 1, 'app'), ('play', 145.2, 146.3, 1, None, 1, 'app'), ('xf', 0.4),
    ('hold', 151.6, 2.8, 'msban', 2, 'app')]),
 's7': ('Enter your App code', ['Tap the code box.', 'Tap the code shown above the keyboard.', 'Tap Verify Code.', 'Wait while the App opens.'],
   [('hold', 152.2, 0.4, None, 0, 'app'), ('hold', 152.2, 2.2, 'field7', 0, 'app'), ('hold', 152.2, 2.4, 'sugg', 1, 'app'), ('xf', 0.4),
    ('hold', 155.6, 1.0, None, 1, 'app'), ('xf', 0.3), ('hold', 158.6, 2.2, 'verify', 2, 'app'), ('play', 159.0, 160.4, 1, None, 3, 'app'),
    ('play', 160.4, 162.9, 3, None, 3, None)]),
 's8': ('You are signed in', ['If you see Assessment Forms Status, tap Close.', 'If you see Information, tap OK.',
        'If Assessment Forms Status shows again, tap Close.', 'Your details show. You are signed in.'],
   [('still', 'dlgA', 0.6, None, 0), ('still', 'dlgA', 2.4, 'close', 0), ('xf', 0.3), ('still', 'dlgI', 2.6, 'ok', 1), ('xf', 0.3),
    ('still', 'dlgA', 2.2, 'close', 2), ('xf', 0.35), ('still', 'det', 3.0, None, 3)]),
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
        _, t, d, box, ln, key = seg; f = RED(key, R.grab(t))
        for _ in range(round(d * FPS)): yield f, box, ln
    else:
        _, k, d, box, ln = seg; f = STILL[k]()
        for _ in range(round(d * FPS)): yield f, box, ln

def overlay(f, box, a):
    if not box or a <= 0: return f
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
    for i, seg in enumerate(segs):
        if seg[0] == 'xf':
            nxt = first_raw(segs[i + 1]); n = round(seg[1] * FPS)
            for j in range(n):
                m = (j + 1) / (n + 1); alpha = max(0, alpha - 1 / 5)
                emit(overlay((last.astype(np.float32) * (1 - m) + nxt.astype(np.float32) * m).astype(np.uint8), shown, alpha), lastln)
            continue
        for f, box, ln in segframes(seg):
            if box:
                if box != shown: alpha = 0.0
                alpha = min(1.0, alpha + 1 / 9); shown = box
            else: alpha = max(0.0, alpha - 1 / 5)
            emit(overlay(f, shown, alpha), ln); last = f; lastln = ln
    enc.stdin.close(); enc.wait()
    cues[name] = {'title': title, 'lines': lines, 'cues': [[round(a, 2), round(b, 2), l] for a, b, l in cl], 'duration': round(k / FPS, 2)}
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-frames:v', '1', '-q:v', '3', os.path.join(OUT, name + '.jpg')], check=True)
    print(name, cues[name]['duration'], 's', os.path.getsize(out))
# step 3: the email and password sample
shutil.copy(os.path.join(SAMPLE, 'sample_email.mp4'), os.path.join(OUT, 's3.mp4'))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(OUT, 's3.mp4'), '-frames:v', '1', '-q:v', '3', os.path.join(OUT, 's3.jpg')], check=True)
c3 = json.load(open(os.path.join(SAMPLE, 'sample_cues.json'))); c3['title'] = 'Enter your email and password'; cues['s3'] = c3
json.dump(cues, open(os.path.join(OUT, 'cues.json'), 'w'), indent=1)
