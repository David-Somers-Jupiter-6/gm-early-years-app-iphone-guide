"""Privacy check for the Check your NHS login clips: OCR every second frame and look for real personal details.
The details to look for are NOT kept in the repository (they would publish them): give a text file kept outside it,
one regular expression per line (lower case), e.g. the real email, name, NHS number and the last digits of the mobile.
usage: python3 ocr_check.py OUTDIR PRIVATE_WORDS.txt [PATTERN, default g-nhs-*.mp4]  -> prints any frame that shows one (exit 1), else 'clean'"""
import sys, os, glob, subprocess, re
import numpy as np, pytesseract
from concurrent.futures import ProcessPoolExecutor
W, H = 836, 1808
BAD = []   # filled from the private words file
def frames(p):
    out = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', 'select=not(mod(n\\,2))', '-vsync', '0', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(out, np.uint8).reshape(-1, H, W)
def ocr(args):
    name, i, f, bad = args
    t = pytesseract.image_to_string(f, config='--psm 11').lower()
    hits = [b for b in bad if re.search(b, t)]
    return (name, i * 2, hits, t if hits else '')
if __name__ == '__main__':
    BAD[:] = [l.strip() for l in open(sys.argv[2], encoding='utf-8') if l.strip() and not l.startswith('#')]
    assert BAD, 'no words to look for'
    jobs = []
    for p in sorted(glob.glob(os.path.join(sys.argv[1], sys.argv[3] if len(sys.argv) > 3 else 'g-nhs-*.mp4'))):
        fr = frames(p); jobs += [(os.path.basename(p), i, f, BAD) for i, f in enumerate(fr)]
    bad = 0
    with ProcessPoolExecutor(2) as ex:
        for name, n, hits, t in ex.map(ocr, jobs, chunksize=8):
            if hits: bad += 1; print('FOUND', name, 'frame', n, f'({n/30:.2f} s)', hits)
    print(f'{len(jobs)} frames read;', 'clean' if not bad else f'{bad} frames with real details')
    sys.exit(1 if bad else 0)
