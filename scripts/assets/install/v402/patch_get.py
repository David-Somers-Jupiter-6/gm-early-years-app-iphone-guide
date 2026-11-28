"""4.02: show Get (not the cloud) next to GM Early Years in David's 19:45 recording, as he asked for the first recording.
The row is taken from the recording's own "Open" frame, with the real Get button copied from Early Years Training below it;
it is blended in on every frame that shows the cloud (including the fade-in of the results).
usage: python3 patch_get.py SOURCE.mov CLOUD_FRAME.png OPEN_FRAME.png FROM_S TO_S OUT.mp4"""
import sys, subprocess, numpy as np
from PIL import Image
SRC, CL, OP, T0, T1, OUT = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5]), sys.argv[6]
W, H = 750, 1624
C = np.asarray(Image.open(CL).convert('RGB'), dtype=np.float32)
O = np.asarray(Image.open(OP).convert('RGB'), dtype=np.float32).copy()
O[287:367, 555:717] = O[1052:1132, 555:717]                 # Get button from the row below
y0, y1, x0, x1 = 280, 380, 170, 715
Cr = C[y0:y1, x0:x1]; G = O[y0:y1, x0:x1]; bg = np.full_like(Cr, 255)
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', SRC, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '60', '-i', '-',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
i = n = 0
while True:
    b = dec.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    f = np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32).copy()
    if T0 * 60 <= i <= T1 * 60:
        r = f[y0:y1, x0:x1]; v = (Cr - bg).ravel(); a = float(np.dot((r - bg).ravel(), v) / np.dot(v, v))
        rb = np.abs(r[7:87, 385:547] - (bg[7:87, 385:547] + a * (Cr[7:87, 385:547] - bg[7:87, 385:547]))).mean()
        if a > 0.03 and rb < 3:
            f[y0:y1, x0:x1] = np.clip(bg + min(a, 1.0) * (G - bg), 0, 255); n += 1
    enc.stdin.write(f.astype(np.uint8).tobytes()); i += 1
enc.stdin.close(); enc.wait(); print('frames', i, 'patched', n)
