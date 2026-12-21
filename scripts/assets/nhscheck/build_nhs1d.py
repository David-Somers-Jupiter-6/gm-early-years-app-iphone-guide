#!/usr/bin/env python3
"""Check your NHS login, step 1, showing HOW to get to NHS login (David, 21 Dec 2026: yes, show it in the video).

The first video (g-nhs-1c) started on a blank Safari page; the login page simply appeared. This one starts 2.35 s earlier,
on the guide's own question screen, where the gold box and the hand show the "Open NHS login" button being tapped, then
it cross-fades (0.25 s) into g-nhs-1c from its start. Nothing is recorded for the opening: it is a picture of the guide
(`open1/guide-question.png`, the step 1 question of mock-up 6.57 at 418 x 765, 2x, Professional look) placed in the
iPhone screen, with the status bar and Safari's Back and Tabs buttons taken from g-nhs-1c's own first frame and an
address pill drawn here. **If the question screen's design changes, take the picture again** (see the end of this file).
Read and written one frame at a time. Writes clips/g-nhs-1d.mp4, .jpg and -end.jpg; prints the length.
usage: python3 scripts/assets/nhscheck/build_nhs1d.py"""
import subprocess, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import fx
from fx import W, H, FPS, SX, SY
CL = HERE.parents[2] / 'clips'
SRC = CL / 'g-nhs-1c.mp4'
TOP, BOT = 94, 1624                     # the page shows between these rows; Safari's floating bar sits below
BTN = (22, 120, 396, 170)               # the Open NHS login button in the picture, CSS px (left, top, right, bottom)
LEAD, XF = 2.35, 0.25
HOST = 'david-somers-jupiter-6.github.io'

def first_frame():
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(SRC), '-frames:v', '1', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 3)

def still():
    g = np.asarray(Image.open(HERE / 'open1' / 'guide-question.png').convert('RGB'))
    assert g.shape == (BOT - TOP, W, 3), g.shape
    a = np.zeros((H, W, 3), np.uint8)
    a[TOP:BOT] = g; a[:TOP] = g[0:1]; a[BOT:] = g[-1:]
    blank = first_frame().astype(np.float32) / 255.0          # white page: dark status bar signs, glass Back and Tabs buttons
    f = a.astype(np.float32)
    f[:TOP] *= blank[:TOP]                                   # status bar (9:41, signal, battery)
    for x0, x1 in ((40, 182), (654, 796)): f[1620:1770, x0:x1] *= blank[1620:1770, x0:x1]
    im = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)).convert('RGBA')
    # the address pill, drawn: glass, the page-menu sign, the address (cut at the left, as Safari does), reload
    S = 3; x0, y0, x1, y1 = 186, 1640, 650, 1744; pw, ph = (x1 - x0) * S, (y1 - y0) * S
    sh = Image.new('L', (pw + 120 * S, ph + 120 * S), 0); ImageDraw.Draw(sh).rounded_rectangle((60 * S, 66 * S, 60 * S + pw, 66 * S + ph), ph // 2, fill=46)
    sh = sh.resize((sh.width // S, sh.height // S), Image.LANCZOS); sh = Image.fromarray(cv2.GaussianBlur(np.asarray(sh), (0, 0), 9))
    im.paste(Image.new('RGBA', sh.size, (20, 40, 60, 255)), (x0 - 60, y0 - 60), sh)
    p = Image.new('RGBA', (pw, ph), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
    d.rounded_rectangle((0, 0, pw - 1, ph - 1), ph // 2, fill=(250, 251, 252, 205), outline=(255, 255, 255, 255), width=2 * S)
    ink = (22, 24, 28, 255); cy = ph // 2
    for k, wd in ((-1, 38), (0, 38), (1, 26)): d.rounded_rectangle((36 * S, cy + k * 12 * S - 2 * S, (36 + wd) * S, cy + k * 12 * S + 2 * S), 2 * S, fill=ink)
    rc = (pw - 52 * S, cy + 1 * S); R = 14 * S                # reload: most of a circle and an arrow head
    d.arc((rc[0] - R, rc[1] - R, rc[0] + R, rc[1] + R), -55, 255, fill=ink, width=int(3.4 * S))
    hx, hy = rc[0] + int(R * 0.57), rc[1] - int(R * 0.82)
    d.polygon([(hx - 9 * S, hy - 9 * S), (hx + 5 * S, hy - 2 * S), (hx - 6 * S, hy + 8 * S)], fill=ink)
    ft = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf', 29 * S)
    tx1 = pw - 86 * S; tw = int(ft.getlength(HOST)); tx0 = 96 * S
    t = Image.new('RGBA', (pw, ph), (0, 0, 0, 0)); ImageDraw.Draw(t).text((tx1 - tw, cy), HOST, font=ft, fill=ink, anchor='lm')
    m = np.zeros((ph, pw), np.float32); m[:, tx0:] = 1.0; m[:, tx0:tx0 + 16 * S] = np.linspace(0, 1, 16 * S)[None, :]
    ta = np.asarray(t).copy(); ta[..., 3] = (ta[..., 3] * m).astype(np.uint8)
    p = Image.alpha_composite(p, Image.fromarray(ta)).resize((x1 - x0, y1 - y0), Image.LANCZOS)
    im.alpha_composite(p, (x0, y0))
    return np.asarray(im.convert('RGB')).copy()

def main():
    base = still()
    bx = (BTN[0] * 2 - 8, BTN[1] * 2 + TOP - 8, BTN[2] * 2 + 8, BTN[3] * 2 + TOP + 8)
    box = tuple(int(round(v / s)) for v, s in zip(bx, (SX, SY, SX, SY)))
    hls = [dict(box=box, t0=0.45, t1=LEAD - 0.05)]
    taps = [dict(x=(BTN[0] + BTN[2]) / SX, y=((BTN[1] + BTN[3]) + TOP) / SY, t=1.75)]
    out = CL / 'g-nhs-1d.mp4'
    wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-an',
                           '-c:v', 'libx264', '-preset', 'slow', '-crf', '22', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-g', '60', '-movflags', '+faststart', str(out)], stdin=subprocess.PIPE)
    n = 0; nl = int(round(LEAD * FPS)); nx = int(round(XF * FPS)); last = None
    for i in range(nl):
        t = i / FPS; last = fx.hands(fx.overlay(base, hls, t), taps, t); wr.stdin.write(last.tobytes()); n += 1
    rd = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', str(SRC), '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
    i = 0; lf = last.astype(np.float32)
    while True:
        b = rd.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        if i < nx:
            k = fx.ez((i + 1) / (nx + 1)); f = np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32)
            b = np.clip(lf * (1 - k) + f * k + .5, 0, 255).astype(np.uint8).tobytes()
        wr.stdin.write(b); n += 1; i += 1
    wr.stdin.close(); wr.wait(); rd.wait()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(out), '-frames:v', '1', '-q:v', '3', str(CL / 'g-nhs-1d.jpg')], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-sseof', '-0.2', '-i', str(out), '-frames:v', '1', '-vf', 'scale=418:-2', '-q:v', '3', str(CL / 'g-nhs-1d-end.jpg')], check=True)
    print('g-nhs-1d', round(n / FPS, 2), 's', out.stat().st_size, 'bytes')
if __name__ == '__main__': main()
# To take the picture again: open the mock-up at 418 x 765 CSS px, device scale 2, go to #step-a, PRES.go(3,99,null,false)
# in the #cnl-ov frame, wait 1.8 s, screenshot the page, and set BTN to the .q-lk button's rectangle.
