#!/usr/bin/env python3
"""Check your NHS login, step 1: the opening from a REAL recording (replaces the built picture of g-nhs-1d).

David recorded his iPhone on 21 Dec 2026: the guide's step 1 question screen in Safari, then a tap on Open NHS login.
This clip plays 2.35 s of that recording up to the tap (the question screen, with the gold box and the hand on the
button), then goes into g-nhs-1c (the login page loading, as before). Only those 2.35 s of the recording are used:
they show the guide and nothing else. **The recording is not in the repository and must not be** (later in it there
are real personal details); pass its path. The status bar is replaced with the usual 9:41 one, in white, on the
guide's dark top band. Writes clips/g-nhs-1e.mp4, .jpg and -end.jpg; prints the length.
usage: python3 scripts/assets/nhscheck/build_nhs1e.py RECORDING"""
import subprocess, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import fx
from fx import W, H, FPS
CL = HERE.parents[2] / 'clips'
SRC = CL / 'g-nhs-1c.mp4'
TAP_AT = 41.03                 # the recording's second when Safari leaves the guide
LEAD, XF = 2.35, 3             # seconds of the recording used; frames of blend into g-nhs-1c
BOX = (28, 314, 722, 433)      # Open NHS login in the recording (750 coordinates), with a little room
TAP = (375, 376)

def status_white(a):
    """the 9:41 band drawn in white on the page's own (dark) colour"""
    B = fx.band(); h = B.shape[0]
    bg = a[h - 6, 6].astype(np.float32)
    d = np.clip((236.0 - B.mean(2, keepdims=True)) / 236.0, 0, 1)
    a = a.copy(); a[:h] = np.clip(bg * (1 - d) + 255.0 * d, 0, 255).astype(np.uint8); return a

def main(rec):
    R = fx.Src(rec)
    hls = [dict(box=BOX, t0=0.45, t1=LEAD - 0.02)]
    taps = [dict(x=TAP[0], y=TAP[1], t=LEAD - 0.5)]
    out = CL / 'g-nhs-1e.mp4'
    wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-an',
                           '-c:v', 'libx264', '-preset', 'slow', '-crf', '22', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-g', '60', '-movflags', '+faststart', str(out)], stdin=subprocess.PIPE)
    n = 0; last = None
    for i, fr in enumerate(R.run(TAP_AT - LEAD, TAP_AT - 0.02)):
        t = i / FPS; a = status_white(fx.up(fr)); last = a
        wr.stdin.write(fx.hands(fx.overlay(a, hls, t), taps, t).tobytes()); n += 1
    rd = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', str(SRC), '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
    i = 0; lf = last.astype(np.float32)
    while True:
        b = rd.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        if i < XF:
            k = (i + 1) / (XF + 1); f = np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32)
            b = np.clip(lf * (1 - k) + f * k + .5, 0, 255).astype(np.uint8).tobytes()
        wr.stdin.write(b); n += 1; i += 1
    wr.stdin.close(); wr.wait(); rd.wait()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(out), '-frames:v', '1', '-q:v', '3', str(CL / 'g-nhs-1e.jpg')], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-sseof', '-0.2', '-i', str(out), '-frames:v', '1', '-vf', 'scale=418:-2', '-q:v', '3', str(CL / 'g-nhs-1e-end.jpg')], check=True)
    print('g-nhs-1e', round(n / FPS, 2), 's', out.stat().st_size, 'bytes')
if __name__ == '__main__': main(sys.argv[1])
