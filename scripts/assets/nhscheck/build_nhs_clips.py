"""Check your NHS login (mock-up 6.34): six step clips from David's recording of 19 Dec 2026
(ScreenRecording_12-19-2026_18-35-28_1.mp4: NHS login + contact details, Safari, iOS 26).
The recording is NOT in the repository: it shows David's real name, email, date of birth, NHS number, mobile number,
a password manager and his phone. Everything published uses the guide's made-up details:
  Charlotte Somers · c.somers@example.com · 14 March 1990 · NHS number 123 456 7890 · mobile ending 0123.
Step 3 (the security code) is the guide's own g-sign2-4 (the same NHS login page, already made-up), because this
recording has no keyboard on that page (iOS leaves it out of recordings there).

usage: python3 build_nhs_clips.py RECORDING.mp4 OUTDIR [1 2 3 4 5 6]
writes OUTDIR/g-nhs-N.mp4 and .jpg and OUTDIR/timings.json"""
import sys, os, json, subprocess
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fx import *

REC, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
ONLY = [int(x) for x in sys.argv[3:]] or [1, 2, 3, 4, 5, 6]
R = Src(REC)
BG = (237, 240, 242); INK = (30, 37, 44)
F35 = font(35); F37 = font(37); FB = font(35, 650)
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))

# ------------------------------------------------------------ made-up details
def code_page(a):
    """Enter the security code: "ending in …." (the real last four digits) -> "0123." (bold)"""
    a = fill(a, (516, 446, 610, 484), BG)
    return text(a, (521, 452 - FB.getbbox('0')[1]), '0123.', FB, INK)

def account(a):
    """Your NHS account: name, date of birth, NHS number"""
    a = fill(a, (30, 550, 330, 594), BG); a = fill(a, (30, 720, 330, 768), BG); a = fill(a, (30, 892, 330, 930), BG)
    top = F35.getbbox('H')[1]
    a = text(a, (35, 558 - top), 'Charlotte Somers', F35, INK)
    a = text(a, (34, 729 - top), '14 March 1990', F35, INK)
    a = text(a, (34, 899 - top), '123 456 7890', F35, INK)
    return a

def contact(a):
    """Contact details: email address, and the end of the mobile number"""
    a = fill(a, (30, 880, 520, 918), BG); a = fill(a, (158, 1144, 300, 1180), BG)
    top = F35.getbbox('H')[1]
    a = text(a, (34, 886 - F35.getbbox('d')[1]), 'c.somers@example.com', F35, INK)
    a = text(a, (162, 1151 - top), '0123', F35, INK)
    return a

def final(a750, fix=None):
    if fix: a750 = fix(a750)
    return status(up(a750))


def render(n, title, shots, hls, taps, extra=None):
    """shots: list of (duration in s, frame function(local t) -> 750 frame). Overlays use clip time."""
    path = os.path.join(OUT, f'g-nhs-{n}.mp4'); wr = Writer(path)
    t = 0.0; k = 0; poster = None
    for dur, fn in shots:
        nf = int(round(dur * FPS))
        for i in range(nf):
            ct = k / FPS
            a = fn(i / FPS, i)
            if extra: a = extra(a, ct)
            a = overlay(a, hls, ct); a = hands(a, taps, ct)
            wr.put(a); k += 1
            if poster is None: poster = a
    total = wr.close()
    Image.fromarray(poster).save(os.path.join(OUT, f'g-nhs-{n}.jpg'), quality=82)
    print(f'clip {n} {title}: {total:.2f} s')
    return total

def hold(a):        # a finished 836 frame
    return lambda lt, i: a
def play(a, b, fix=None, after=0.0):
    """the recording from a to b; fix (the made-up details) only on frames from the recording's second `after`"""
    it = R.run(a, b); cache = {}
    def fn(lt, i):
        if i not in cache:
            ts = a + i / FPS
            try: src = next(it); fn.last = src
            except StopIteration: src = fn.last          # one frame short after rounding: keep the last
            cache.clear(); cache[i] = final(src, fix if ts >= after else None)
        return cache[i]
    fn.last = None
    return fn

TIM = {}
tpath = os.path.join(OUT, 'timings.json')
if os.path.exists(tpath): TIM = json.load(open(tpath))

# ============================================================ clip 1: open NHS login in Safari
if 1 in ONLY:
    last = final(R.grab(35.95))
    first = final(R.grab(34.33))
    shots = [(0.4, hold(first)), (1.30, play(34.33, 35.63)), (4.8, hold(last))]
    hls = [dict(box=(22, 284, 566, 424), t0=2.3, t1=99)]
    TIM['1'] = {'total': render(1, 'Open NHS login', shots, hls, [])}

# ============================================================ clip 2: email, password, Continue
if 2 in ONLY:
    PG = R.grab(35.95)                       # the page, email box focused (no keyboard)
    Q = R.grab(44.50)                        # same page scrolled 58 px (only its Safari bar is not used)
    K = R.grab(39.50)                        # keyboard up, email focused, a password manager's bar
    # K: take away Safari's floating address pill over the Password label and box (page under it from PG)
    K[762:846, 210:545] = PG[762:846, 210:545]
    # K: the password manager's bar (David's email) -> plain glass, then "Passwords" as iOS shows it
    y0, y1 = 974, 1066
    for y in range(y0 + 1, y1):
        w = (y - y0) / (y1 - y0)
        K[y, 14:736] = (K[y0, 14:736].astype(np.float32) * (1 - w) + K[y1, 14:736].astype(np.float32) * w).astype(np.uint8)
    im = Image.fromarray(K); d = ImageDraw.Draw(im); fp = font(31, 400, INTER); col = (52, 55, 60)
    tw = fp.getlength('Passwords'); cx = 375; cy = 1019
    x = cx - (tw + 26) / 2
    d.ellipse([x, cy - 17, x + 16, cy - 1], outline=col, width=4); d.rectangle([x + 6, cy - 2, x + 10, cy + 17], fill=col)
    d.rectangle([x + 10, cy + 7, x + 15, cy + 10], fill=col); d.rectangle([x + 10, cy + 13, x + 14, cy + 16], fill=col)
    d.text((x + 26, cy - fp.getbbox('P')[1] - 11), 'Passwords', font=fp, fill=col)
    K = np.asarray(im).copy()

    EB, PB = (32, 548, 717, 632), (32, 807, 531, 891)      # email and password boxes (page not scrolled)
    def box(a, b, focus, dy=0):
        x0, y0, x1, y1 = b; y0 += dy; y1 += dy
        a[y0 - 8:y1 + 9, x0 - 8:x1 + 9] = BG
        if focus:
            a[y0 - 8:y1 + 9, x0 - 8:x1 + 9] = (255, 231, 51); a[y0:y1 + 1, x0:x1 + 1] = (30, 37, 44); a[y0 + 8:y1 - 7, x0 + 8:x1 - 7] = 255
        else:
            a[y0:y1 + 1, x0:x1 + 1] = (66, 87, 102); a[y0 + 4:y1 - 3, x0 + 4:x1 - 3] = 255
        return a
    EMAIL = 'c.somers@example.com'; SP = 0.0
    def fields(a, ef, en, pf, pn, caret, dy=0):
        a = box(a, EB, ef, dy); a = box(a, PB, pf, dy)
        top = F37.getbbox('d')[1]; ty = 577 + dy - top
        if en: a = text(a, (46, ty), EMAIL[:en], F37, (11, 12, 12))
        cy = (PB[1] + PB[3]) // 2 + dy
        im = Image.fromarray(a); d = ImageDraw.Draw(im)
        for i in range(pn): cx = 54 + i * 20.5; d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(11, 12, 12))
        if caret == 'e': x = 47 + (text_w(EMAIL[:en], F37) + 1 if en else 0); d.rectangle([x - 1, 568 + dy, x + 1, 611 + dy], fill=(0, 125, 254))
        if caret == 'p': x = 47 + pn * 20.5 + (1 if pn else 0); d.rectangle([x - 1, cy - 22, x + 1, cy + 21], fill=(0, 125, 254))
        return np.asarray(im).copy()

    # timeline (s)
    T_TAPE, T_KB, T_TYPE0, PER = 1.30, 1.40, 2.05, 0.145
    T_TAPP, T_DOT0, DPER = 6.20, 6.62, 0.17
    T_TICK, T_DOWN = 9.95, 10.02
    T_CONT = 11.55
    SCR = 58                                      # the page scrolls up as the keyboard rises, so both boxes stay above it

    def state(ct):
        en = max(0, min(len(EMAIL), int((ct - T_TYPE0) / PER) + 1)) if ct >= T_TYPE0 else 0
        pn = max(0, min(10, int((ct - T_DOT0) / DPER) + 1)) if ct >= T_DOT0 else 0
        if ct < T_TAPE + 0.1: return dict(ef=True, en=0, pf=False, pn=0, caret=None)
        if ct < T_TAPP + 0.05:
            blink = ct > T_TYPE0 + len(EMAIL) * PER and int(ct * 2) % 2
            return dict(ef=True, en=en, pf=False, pn=0, caret=None if blink else 'e')
        if ct < T_TICK + 0.05:
            blink = ct > T_DOT0 + 10 * DPER and int(ct * 2) % 2
            return dict(ef=False, en=len(EMAIL), pf=True, pn=pn, caret=None if blink else 'p')
        return dict(ef=False, en=len(EMAIL), pf=False, pn=10, caret=None)

    def kbpos(ct):          # 0 = keyboard up, 1 = down
        if ct < T_KB: return 1.0
        if ct < T_DOWN: return 1 - ez(pr(ct, T_KB, T_KB + 0.36))
        return ez(pr(ct, T_DOWN, T_DOWN + 0.36))

    def frame(ct):
        st = state(ct); o = kbpos(ct); s = int(round(SCR * (1 - o)))
        page = fields(PG.copy(), st['ef'], st['en'], st['pf'], st['pn'], st['caret'])
        if s:
            page[88:1624 - s] = page[88 + s:1624].copy()
        if o < 1:
            off = int(round(o * (1624 - 856)))
            kb = K
            page[856 + off:1624] = kb[856:1624 - off]
        return page

    # Continue: the pressed button and the spinner come from the recording (scrolled 58 px there); the boxes fade
    QF = [f.copy() for f in R.run(57.83, 59.33)]
    def cont(lt, i):
        a = fields(PG.copy(), False, len(EMAIL), False, 10, None)
        q = QF[min(i, len(QF) - 1)]
        a[1000:1118] = q[942:1060]
        if lt > 0.08:
            reg = a[530:905, 14:736].astype(np.float32); a[530:905, 14:736] = (reg * 0.55 + np.array(BG, np.float32) * 0.45).astype(np.uint8)
        return final(a)
    shots = [(T_CONT, lambda lt, i: final(frame(lt))),
             (1.50, cont),
             (2.45, play(59.36, 61.81, code_page)),
             (1.10, hold(final(R.grab(61.80), code_page)))]
    dy = -SCR
    hls = [dict(box=(22, 538, 727, 642), t0=0.25, t1=1.62),
           dict(box=(22, 538 + dy, 727, 642 + dy), t0=1.85, t1=5.45),
           dict(box=(22, 797 + dy, 541, 901 + dy), t0=5.35, t1=8.85),
           dict(box=(628, 864, 708, 946), t0=8.85, t1=10.25),
           dict(box=(24, 998, 725, 1116), t0=10.55, t1=11.95)]
    taps = [dict(x=380, y=592, t=T_TAPE), dict(x=280, y=849 + dy, t=T_TAPP), dict(x=667, y=905, t=T_TICK, **{'from': (120, 240)}),
            dict(x=470, y=1056, t=T_CONT)]
    TIM['2'] = {'total': render(2, 'Enter credentials', shots, hls, taps), 'code': T_CONT + 1.5}

# ============================================================ clip 3: the guide's own security code clip, up to Trust this device
if 3 in ONLY:
    src = os.path.join(REPO, 'clips', 'g-sign2-4.mp4')
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-t', '16.45', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    fr = np.frombuffer(p, np.uint8).reshape(-1, H, W, 3)
    wr = Writer(os.path.join(OUT, 'g-nhs-3.mp4'))
    for f in fr: wr.put(f)
    for _ in range(int(round(1.75 * FPS))): wr.put(fr[-1])
    total = wr.close(); Image.fromarray(fr[0]).save(os.path.join(OUT, 'g-nhs-3.jpg'), quality=82)
    print(f'clip 3 Enter the security code: {total:.2f} s'); TIM['3'] = {'total': total}

# ============================================================ clip 4: Trust this device (Not now), then the check
if 4 in ONLY:
    trust = final(R.grab(69.40)); chosen = final(R.grab(74.40))
    shots = [(1.55, hold(trust)), (1.85, hold(chosen)), (3.40, play(77.20, 80.60, account, 80.22)), (2.2, hold(final(R.grab(80.70), account)))]
    hls = [dict(box=(22, 786, 302, 892), t0=0.30, t1=1.80), dict(box=(24, 954, 726, 1072), t0=1.95, t1=3.45)]
    taps = [dict(x=75, y=838, t=1.50), dict(x=470, y=1012, t=3.38)]
    TIM['4'] = {'total': render(4, 'Trust this device', shots, hls, taps)}

# ============================================================ clip 5: your details
if 5 in ONLY:
    acc = final(R.grab(84.00), account)
    shots = [(8.6, hold(acc))]
    hls = [dict(box=(22, 492, 728, 612), t0=0.40, t1=3.05), dict(box=(22, 660, 728, 782), t0=2.95, t1=5.55),
           dict(box=(22, 830, 728, 952), t0=5.45, t1=99)]
    TIM['5'] = {'total': render(5, 'Check your details', shots, hls, [])}

# ============================================================ clip 6: contact details
if 6 in ONLY:
    acc = final(R.grab(88.60), account)
    page = final(R.grab(95.00), contact)
    shots = [(1.30, hold(acc)), (0.80, play(88.77, 89.57, account)), (2.85, play(90.90, 93.75, contact, 93.45)), (6.05, hold(page))]
    hls = [dict(box=(30, 1030, 722, 1376), t0=0.20, t1=1.45), dict(box=(22, 795, 728, 925), t0=5.55, t1=8.15),
           dict(box=(22, 1060, 728, 1192), t0=8.05, t1=99)]
    taps = [dict(x=236, y=1112, t=1.25)]
    TIM['6'] = {'total': render(6, 'Your contact details', shots, hls, taps)}

json.dump(TIM, open(tpath, 'w'), indent=1)
