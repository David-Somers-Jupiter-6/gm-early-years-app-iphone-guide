#!/usr/bin/env python3
"""Make a step video end clear (no dimming, no gold box). David, 21 Dec 2026: every step video should end clear.

Six finished clips ended with the screen dimmed and a gold box still showing. The recordings are not in the repository,
so each clip is fixed from itself: a clean frame of the same, still, final screen is taken from earlier in the clip
(CLEAN seconds), and over the last 0.9 s the dimmed picture fades to it (0.4 s) and holds (0.5 s). Same length, same
frame count, so no timing in the guide changes. Read and written one frame at a time (a whole clip in memory is a few GB).
Writes clips/<name>c.mp4, <name>c.jpg (the old poster) and <name>c-end.jpg.
usage: python3 scripts/assets/end_clear.py clips"""
import os, shutil, subprocess, sys
import numpy as np
W, H, FPS = 836, 1808, 30
CLEAN = {'g-nhs-1': 2.10, 'g-nhs-5': 0.20, 'g-nhs-6': 5.30, 'g-inst2-2g': 15.20, 'g-inst2-3g': 7.80, 'g-inst2-4g': 14.75}
FADE, HOLD = 12, 15
def grab(p, t):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-ss', '%.3f' % t, '-i', p, '-frames:v', '1', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 3)
def nframes(p):
    return int(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', p], capture_output=True, text=True, check=True).stdout)
def main(d):
    for n, tc in CLEAN.items():
        src, dst = '%s/%s.mp4' % (d, n), '%s/%sc.mp4' % (d, n)
        if os.path.exists(dst): continue
        N = nframes(src); clean = grab(src, tc).astype(np.float32)
        rd = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', src, '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
        wr = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                               '-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', '23', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', dst], stdin=subprocess.PIPE)
        a0 = N - FADE - HOLD
        for i in range(N):
            b = rd.stdout.read(W * H * 3)
            if len(b) < W * H * 3: break
            if i >= a0:
                k = min(1.0, (i - a0 + 1) / FADE); k = k * k * (3 - 2 * k)
                f = np.frombuffer(b, np.uint8).astype(np.float32)
                b = np.clip(f.reshape(H, W, 3) * (1 - k) + clean * k + .5, 0, 255).astype(np.uint8).tobytes()
            wr.stdin.write(b)
        wr.stdin.close(); wr.wait(); rd.wait()
        if os.path.exists('%s/%s.jpg' % (d, n)): shutil.copy('%s/%s.jpg' % (d, n), '%s/%sc.jpg' % (d, n))
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-sseof', '-0.2', '-i', dst, '-frames:v', '1', '-vf', 'scale=418:-2', '-q:v', '3', '%s/%sc-end.jpg' % (d, n)], check=True)
        print(n, 'frames', N, '->', nframes(dst), round(os.path.getsize(src) / 1e6, 2), '->', round(os.path.getsize(dst) / 1e6, 2), 'MB')
if __name__ == '__main__': main(sys.argv[1])
