"""How to install the App (mock-up 6.37): four step clips from David's recording of 20 Dec 2026
(ScreenRecording_12-20-2026_07-20-52_1.mp4: Home Screen → App Store → Search → "Gm early years app" → the cloud → Open →
Allow twice → the App's sign-in page; later, the App closed back to a Home Screen with App Store, Messages and Early Years).
The recording is NOT in the repository (it shows David's own iPhone). Same look as How to sign in (clips/g-sign2-*):
836 x 1808, 30 fps, no sound, a 9:41 status bar, the page dims and a gold box picks out what to tap, a white hand taps it.
David's directions (20 Dec): go straight to the Search page as it is once he had moved the suggestions along (Runway: AI
Image & Video), not the first suggestions; type, search; the CBeebies video in the results stays still (one picture);
install, Allow both times, the sign-in page; end on the last time he leaves the App, so the Home Screen shows just
App Store, Messages and the GM Early Years App. The red "169" on Mail and the recording's red time pill are taken out.

usage: python3 build_install_clips.py RECORDING.mp4 OUTDIR [1 2 3 4]   -> OUTDIR/g-inst2-N.mp4, .jpg, timings.json"""
import sys, os, json
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'nhscheck'))
from fx import *          # Src, status, up, overlay, hands, hand_img, paste_rgba, Writer, ez, pr, SX, SY, W, H, FPS

REC, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
ONLY = [int(x) for x in sys.argv[3:]] or [1, 2, 3, 4]
R = Src(REC)

# ------------------------------------------------------------ tidy-ups on the 750 x 1624 frames
BADGE = (118, 1424, 201, 1472)          # Mail's red "169" in the dock
ICON_R, ICON_T, ICON_CX, SHIFT = 178, 1446, 115.5, 173   # Mail icon right/top edge, its centre, Mail → Phone
def no_badge(a):
    """the dock still: the icon's corner mirrored from its other side, the glass above it copied from above Phone"""
    a = a.copy(); x0, y0, x1, y1 = BADGE
    for y in range(y0, y1):
        for x in range(x0, x1):
            if x <= ICON_R and y >= ICON_T - 1:
                a[y, x] = a[y, int(round(2 * ICON_CX - x))]
            else:
                a[y, x] = a[y, x + SHIFT]
    return a

def no_red_pills(a):
    """moving frames (opening / closing an App): the recording's red time pill and Mail's red badge are painted out.
    Sharp pills anywhere (pill-shaped red patches); the blurred badge only near Mail in the dock."""
    f = a.astype(np.int16); r, g, b = f[..., 0], f[..., 1], f[..., 2]
    mask = np.zeros(a.shape[:2], np.uint8)
    def take(m, ok):
        n, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
        for i in range(1, n):
            x, y, w, h, ar = st[i]
            if ok(x, y, w, h, ar):
                cv2.rectangle(mask, (int(x) - 4, int(y) - 4), (int(x + w) + 4, int(y + h) + 4), 255, -1)
    take((r > 170) & (g < 120) & (b < 120) & (r - g > 90),
         lambda x, y, w, h, ar: 60 <= ar <= 6000 and 14 <= w <= 140 and 8 <= h <= 70
                                and 1.15 <= w / h <= 4.5 and ar / (w * h) > 0.62)
    dock = np.zeros_like(mask, bool); dock[1330:1530, 60:280] = True
    take(dock & (r > 140) & (r - g > 40) & (r - b > 40),
         lambda x, y, w, h, ar: 150 <= ar <= 6000 and w <= 170 and h <= 110 and ar / (w * h) > 0.45)
    if not mask.any(): return a
    return cv2.inpaint(np.ascontiguousarray(a), mask, 5, cv2.INPAINT_TELEA)

STILL = None
def cbeebies(a):
    """the results: the CBeebies Learn preview video stays one still picture"""
    a = a.copy(); a[440:762] = STILL[440:762]; return a

def final(a, fix=None):
    if fix: a = fix(a)
    return status(up(a))

def hold(a): return lambda lt, i: a
def play(a, b, fix=None, step=1, until=None, fix2=None):
    """the recording from a to b (every `step`-th frame: 2 = twice as fast); fix on frames before `until`, fix2 after"""
    it = R.run(a, b); cache = {}
    def fn(lt, i):
        if i not in cache:
            src = None
            for _ in range(step):
                try: src = next(it); fn.last = src
                except StopIteration: src = fn.last
            ts = a + i * step / FPS
            cache.clear(); cache[i] = final(src, fix if (until is None or ts < until) else fix2)
        return cache[i]
    fn.last = None
    return fn

def swipes(a, sw, t):
    """a hand that swipes up from the bottom (to leave the App)"""
    out = None
    for s in sw:
        lt = t - s['t0']; d = s['t1'] - s['t0']
        if lt < -0.35 or lt > d + 0.35: continue
        if out is None: out = a.astype(np.float32)
        u = ez(pr(lt, 0, d)); al = ez(pr(lt, -0.35, 0)) * (1 - ez(pr(lt, d, d + 0.35)))
        x = (s['x0'] + (s['x1'] - s['x0']) * u) * SX; y = (s['y0'] + (s['y1'] - s['y0']) * u) * SY
        img, (hx, hy) = hand_img()
        out = paste_rgba(out, img, x - hx, y - hy, al)
    return a if out is None else np.clip(out, 0, 255).astype(np.uint8)

def render(n, title, shots, hls, taps, sw=()):
    path = os.path.join(OUT, f'g-inst2-{n}.mp4'); wr = Writer(path); k = 0; poster = None
    for dur, fn in shots:
        for i in range(int(round(dur * FPS))):
            ct = k / FPS; a = fn(i / FPS, i)
            a = overlay(a, hls, ct); a = hands(a, taps, ct); a = swipes(a, sw, ct)
            wr.put(a); k += 1
            if poster is None: poster = a
    total = wr.close(); Image.fromarray(poster).save(os.path.join(OUT, f'g-inst2-{n}.jpg'), quality=82)
    print(f'clip {n} {title}: {total:.2f} s'); return total

TIM = {}
tp = os.path.join(OUT, 'timings.json')
if os.path.exists(tp): TIM = json.load(open(tp))
STILL = R.grab(36.50)

# Each clip is timed to its words in the guide (make637.py, #ins-doc PARTS): the words are typed at 30 letters a second
# from VL + s, so every tap waits until the line that asks for it has been read.
# ============================================================ 1 Open the App Store
if 1 in ONLY:
    home = final(R.grab(0.50), no_badge)
    shots = [(5.32, hold(home)),
             (0.85, play(4.60, 5.45, no_red_pills)),
             (3.00, play(6.55, 9.55)),
             (1.60, hold(final(R.grab(9.00))))]
    hls = [dict(box=(44, 106, 188, 292), t0=0.45, t1=5.45)]
    taps = [dict(x=116, y=180, t=5.30)]
    TIM['1'] = {'total': render(1, 'Open the App Store', shots, hls, taps)}

# ============================================================ 2 Search for the App
if 2 in ONLY:
    shots = [(2.00, hold(final(R.grab(9.00)))),
             (2.00, hold(final(R.grab(19.50)))),
             (2.00, play(21.25, 23.25)),
             (5.65, play(23.25, 34.55, step=2)),
             (1.50, hold(final(R.grab(34.55)))),
             (1.83, play(34.62, 36.45)),
             (4.92, hold(final(R.grab(36.50), cbeebies)))]
    hls = [dict(box=(556, 1466, 690, 1576), t0=0.30, t1=2.10),
           dict(box=(30, 204, 690, 264), t0=2.20, t1=3.95),
           dict(box=(30, 104, 630, 182), t0=6.30, t1=11.55),
           dict(box=(568, 1404, 736, 1490), t0=11.50, t1=13.25),
           dict(box=(22, 858, 728, 1028), t0=15.40, t1=99)]
    taps = [dict(x=619, y=1505, t=1.90), dict(x=300, y=232, t=3.80), dict(x=652, y=1447, t=12.95)]
    TIM['2'] = {'total': render(2, 'Search for the App', shots, hls, taps)}

# ============================================================ 3 Download the App
if 3 in ONLY:
    shots = [(3.92, hold(final(R.grab(36.50), cbeebies))),
             (3.07, play(40.68, 43.75, cbeebies)),
             (5.21, hold(final(R.grab(44.60), cbeebies)))]
    hls = [dict(box=(574, 866, 702, 950), t0=0.40, t1=4.10), dict(box=(574, 866, 702, 950), t0=8.00, t1=99)]
    taps = [dict(x=638, y=908, t=3.90)]
    TIM['3'] = {'total': render(3, 'Download the App', shots, hls, taps)}

# ============================================================ 4 Open the App, Allow twice, the sign-in page, back to the Home Screen
if 4 in ONLY:
    signin = final(R.grab(58.50))
    shots = [(1.40, hold(final(R.grab(46.00), cbeebies))),
             (1.30, play(47.40, 48.70, cbeebies, until=47.43, fix2=no_red_pills)),
             (1.88, play(50.10, 51.98)),
             (1.50, hold(final(R.grab(52.60)))),
             (0.98, play(53.62, 54.60)),
             (1.60, hold(final(R.grab(55.50)))),
             (0.75, play(56.65, 57.40)),
             (4.34, hold(signin)),
             (0.70, play(89.55, 90.25, no_red_pills)),          # cut while the App is already shrinking: the two takes'
             (3.35, hold(final(R.grab(91.50), no_badge)))]     # sign-in pages sit a little differently
    hls = [dict(box=(574, 866, 702, 950), t0=0.20, t1=1.60),
           dict(box=(376, 896, 626, 966), t0=4.70, t1=6.20),
           dict(box=(376, 910, 670, 1008), t0=7.20, t1=8.80),
           dict(box=(44, 484, 188, 664), t0=14.90, t1=99)]
    taps = [dict(x=636, y=910, t=1.32), dict(x=512, y=937, t=5.98), dict(x=522, y=957, t=8.60)]
    sw = [dict(x0=375, y0=1596, x1=375, y1=1240, t0=13.55, t1=14.05)]
    TIM['4'] = {'total': render(4, 'Open the App', shots, hls, taps, sw)}

json.dump(TIM, open(tp, 'w'), indent=1)
