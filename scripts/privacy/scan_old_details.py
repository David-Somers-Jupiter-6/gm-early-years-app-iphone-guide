#!/usr/bin/env python3
"""Find where the old real details (an email address and the end of a mobile number) still show in the repository.

Why: until 3.90 (25 Nov 2026) the guide's screenshots showed a real email address and the end of a real mobile
number. 3.90 put made-up details in the pictures, and 6.62 took the same values out of six old scripts. But the
saved copies of older versions still hold the old pictures, and the repository's history holds everything.
This script says exactly which present files are affected, so a clean-up can be planned and then proved.

It never prints, saves or needs to be told the details themselves:
  --from-commit SHA   read them at run time from the old scripts in that commit (be5059a is the last commit that
                      has them). This stops working once the history has been cleaned.
  --words FILE        or read them from a private file kept OUTSIDE the repository: one regular expression a line,
                      lower case. Use this after the history has been cleaned (ask David for the file).

What it reads:
  words     every tracked text file (pictures and fonts embedded in pages are left out of this pass)
  pictures  every picture file, and every picture embedded in a web page, one copy of each (by content), read
            with Tesseract (needs: tesseract, pip install pytesseract pillow)
  --videos  also every video, one frame a second (a first check only, not every frame; needs ffmpeg)

usage:  python3 scripts/privacy/scan_old_details.py --from-commit be5059a [--videos] [--only PATH ...] [--json OUT]
        python3 scripts/privacy/scan_old_details.py --from-commit be5059a --selftest
Run it from the top folder of the repository. Exit code 1 if anything is found.

--selftest proves the reading works before you trust a clean result: saved version 3.89 must show exactly the ten
pictures that 3.90 corrected (2 with the email address, 8 with the mobile ending), and 3.90 must show none.

Two false alarms cost time on 21 Dec 2026 and are now handled; keep them in mind if you change the matching:
 1. The old scripts hold the made-up replacement next to each real value (the ending 0123). Only the real one counts.
 2. The guide's example person has the same name as the first part of the old address, so the NAME alone is not a
    hit: the whole address, or its first part followed by @, or any address at a personal email provider, is
    (the guide's own made-up address is at example.com, so no such address belongs in a picture).
"""
import argparse, base64, collections, glob, hashlib, json, os, re, subprocess, sys, tempfile
from concurrent.futures import ProcessPoolExecutor

OLD_SCRIPTS = ['scripts/review390/example_details_images.py', 'scripts/assets/signin/sample_email.py',
               'scripts/assets/signin/redact.py', 'scripts/assets/signin/newrec.py']
EMAIL = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')
norm = lambda s: re.sub(r'[^a-z0-9@]', '', s.lower())
# personal email providers (a general list: it says nothing about which one the old address used)
PROVIDERS = ('hotmail', 'gmail', 'googlemail', 'outlook', 'yahoo', 'icloud', 'livecom', 'livecouk', 'msn', 'aol', 'btinternet', 'skycom', 'virginmedia', 'talktalk', 'ntlworld', 'mecom')
N = {'emails': [], 'locals': [], 'mask5': [], 'end4': [], 'extra': []}      # what to look for; filled by needles()


def needles(a):
    if a.words:
        N['extra'] = [l.strip() for l in open(a.words, encoding='utf-8') if l.strip() and not l.startswith('#')]
        assert N['extra'], 'the words file is empty'
        return
    src = ''.join(subprocess.run(['git', 'show', f'{a.from_commit}:{p}'], capture_output=True, text=True).stdout for p in OLD_SCRIPTS)
    em = set(m.lower() for m in EMAIL.findall(src) if not any(w in m.lower() for w in ('example', 'greatermanchester', 'nhs')))
    N['emails'] = [norm(e) for e in em]; N['locals'] = [norm(e.split('@')[0]) for e in em]
    N['mask5'] = sorted(set(x for x in re.findall(r'XXX-XXX-(\d{5})', src) if not x.endswith('0123')))
    N['end4'] = sorted(set(x for x in re.findall(r"'(\d{4})\.'", src) if x != '0123'))
    assert N['emails'] and len(N['mask5']) == 1 and len(N['end4']) == 1, \
        f'could not read the old details from commit {a.from_commit} (has the history been cleaned? then use --words)'


def hits_in(text):
    """Which kinds of old detail this text shows. Never returns the text itself."""
    n, tl, out = norm(text), text.lower(), []
    if any(e in n for e in N['emails']) or any(l + '@' in n for l in N['locals']) or (N['emails'] and any('@' + p in n or (len(p) >= 7 and p in n) for p in PROVIDERS)): out.append('email')   # a long provider name counts even if the @ was misread
    if any(x in n for x in N['mask5']): out.append('mobile (masked number)')
    if any(re.search(r'(ending in|ends in|xxx-xxx-|xxx xxx)\W{0,3}\w?' + x, tl) or re.search(r'\b' + x + r'\.', tl) for x in N['end4']): out.append('mobile ending')
    if any(re.search(r, tl) or re.search(r, n) for r in N['extra']): out.append('private word')
    return out


def tracked(only):
    fs = [f for f in subprocess.run(['git', 'ls-files'], capture_output=True, text=True).stdout.split('\n') if f]
    return [f for f in fs if not only or any(f == o or f.startswith(o.rstrip('/') + '/') for o in only)]


def scan_words(files):
    b64 = re.compile(r'base64,[A-Za-z0-9+/=]{200,}'); found = collections.defaultdict(list); n = 0
    for f in files:
        if re.search(r'\.(png|jpe?g|gif|webp|mp4|mov|ico|woff2?|ttf|otf|pdf|zip)$', f, re.I): continue
        if f == 'scripts/privacy/scan_old_details.py': continue      # this file lists provider names, which would count as a hit
        try: s = open(f, encoding='utf-8', errors='replace').read()
        except Exception: continue
        n += 1
        for k in hits_in(b64.sub('base64,', s)): found[k].append(f)
    return n, found


def ocr_picture(a):
    key, path = a
    from PIL import Image
    import pytesseract
    try:
        im = Image.open(path).convert('L')
        if im.width < 500: im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
        t = ''.join(' ' + pytesseract.image_to_string(im, config='--psm ' + p) for p in ('11', '6'))
    except Exception:
        return key, ['unreadable']
    return key, hits_in(t)


def scan_pictures(files, tmp):
    pat = re.compile(r'data:image/(png|jpe?g|webp|gif);base64,([A-Za-z0-9+/=]+)'); uniq = {}; copies = 0
    for f in files:
        if f.endswith('.html'):
            for m in pat.finditer(open(f, encoding='utf-8', errors='replace').read()):
                copies += 1; h = hashlib.sha1(m.group(2).encode()).hexdigest()[:16]
                if h not in uniq:
                    try: raw = base64.b64decode(m.group(2))
                    except Exception: continue
                    if len(raw) < 3000: continue                     # icons: too small to show an address
                    uniq[h] = {'path': os.path.join(tmp, f'{h}.{m.group(1)}'), 'where': []}
                    open(uniq[h]['path'], 'wb').write(raw)
                if h in uniq and f not in uniq[h]['where']: uniq[h]['where'].append(f)
        elif re.search(r'\.(png|jpe?g|webp|gif)$', f, re.I):
            raw = open(f, 'rb').read()
            if len(raw) < 3000: continue
            h = hashlib.sha1(raw).hexdigest()[:16]; uniq.setdefault(h, {'path': f, 'where': []})['where'].append(f)
    res = {}
    with ProcessPoolExecutor(2) as ex:
        for key, hits in ex.map(ocr_picture, [(h, u['path']) for h, u in uniq.items()], chunksize=4): res[key] = hits
    return copies, uniq, res


def ocr_frame(a):
    vid, sec, path = a
    from PIL import Image
    import pytesseract
    try: t = pytesseract.image_to_string(Image.open(path).convert('L'), config='--psm 11')
    except Exception: return vid, sec, ['unreadable']
    return vid, sec, hits_in(t)


def scan_videos(files, tmp):
    vids = [f for f in files if f.endswith('.mp4')]; jobs = []
    for k, v in enumerate(vids):
        d = os.path.join(tmp, f'v{k}'); os.makedirs(d)
        subprocess.run(['ffmpeg', '-v', 'error', '-i', v, '-vf', 'fps=1', '-q:v', '3', os.path.join(d, '%03d.jpg')])
        jobs += [(v, int(os.path.basename(p)[:3]), p) for p in sorted(glob.glob(d + '/*.jpg'))]
    found = collections.defaultdict(list)
    with ProcessPoolExecutor(2) as ex:
        for vid, sec, hits in ex.map(ocr_frame, jobs, chunksize=6):
            if hits: found[vid].append((sec, hits))
    return len(vids), len(jobs), found


def ver(f):
    m = re.search(r'_v(\d+)\.(\d+)\.html', f); return (int(m.group(1)), int(m.group(2))) if m else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--from-commit'); ap.add_argument('--words'); ap.add_argument('--videos', action='store_true')
    ap.add_argument('--only', nargs='*', default=[]); ap.add_argument('--json'); ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    assert a.from_commit or a.words, 'give --from-commit SHA or --words FILE'
    needles(a); tmp = tempfile.mkdtemp()
    if a.selftest:
        bad, good = 'releases/GM_Early_Years_App_iPhone_v3.89.html', 'releases/GM_Early_Years_App_iPhone_v3.90.html'
        _, _, r1 = scan_pictures([bad], tmp); _, _, r2 = scan_pictures([good], tmp)
        k = collections.Counter('email' if 'email' in h else 'mobile' for h in r1.values() if h)
        ok = k == {'email': 2, 'mobile': 8} and not any(r2.values())
        print(f'3.89: {dict(k)} (expected 2 email, 8 mobile); 3.90: {sum(1 for h in r2.values() if h)} (expected 0) ->', 'the reading works' if ok else 'THE READING DOES NOT WORK: do not trust a clean result')
        sys.exit(0 if ok else 1)
    files = tracked(a.only); total = 0; report = {}
    n, words = scan_words(files); total += sum(len(v) for v in words.values())
    print(f'WORDS: {n} text files read;', 'none of the old details appear as words' if not words else {k: len(v) for k, v in words.items()})
    for k, v in words.items(): print('   ', k, '->', sorted(v)[:12])
    copies, uniq, res = scan_pictures(files, tmp); bad = {h: r for h, r in res.items() if r}
    aff = collections.defaultdict(set)
    for h in bad:
        for f in uniq[h]['where']: aff[f].add(h)
    total += len(bad)
    print(f'PICTURES: {len(uniq)} different pictures ({copies} embedded copies) read; {len(bad)} show the old details:',
          dict(collections.Counter(', '.join(r) for r in bad.values())))
    groups = collections.defaultdict(list)
    for f in aff: groups[('releases (saved versions)' if f.startswith('releases/') else f.split('/')[0] + '/' if '/' in f else f)].append(f)
    for g, fs in sorted(groups.items()):
        vs = sorted(v for v in map(ver, fs) if v)
        print(f'    {g}: {len(fs)} files' + (f', versions {vs[0][0]}.{vs[0][1]:02d} to {vs[-1][0]}.{vs[-1][1]:02d}' if vs and g.startswith('releases') else ': ' + ', '.join(sorted(fs)[:10])))
    published = sorted(f for f in aff if f in ('index.html', '404.html') or f.split('/')[0] in ('preview', 'compare', 'simple', 'clips', 'icons', 'v4', 'v5'))
    print('    on the published website:', published if published else 'none (releases/ and notes/ are not published; they are in the public repository)')
    report.update(words={k: sorted(v) for k, v in words.items()}, pictures={h: {'kinds': r, 'files': uniq[h]['where']} for h, r in bad.items()})
    if a.videos:
        nv, nf, vf = scan_videos(files, tmp); total += len(vf)
        print(f'VIDEOS: {nv} videos, {nf} frames read (one a second);', 'none show the old details' if not vf else f'{len(vf)} to look at:')
        for v, h in sorted(vf.items()): print('   ', v, h[:6])
        report['videos'] = {v: h for v, h in vf.items()}
    if a.json: json.dump(report, open(a.json, 'w'), indent=1)
    sys.exit(1 if total else 0)


if __name__ == '__main__':
    main()
