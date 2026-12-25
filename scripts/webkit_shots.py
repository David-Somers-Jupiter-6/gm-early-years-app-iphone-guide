#!/usr/bin/env python3
"""Pictures of every page in WebKit (the engine inside Safari) at iPhone sizes, on an ordinary Linux machine.

Why (23 Dec 2026): the real-Safari photographs need one of GitHub's free Macs, and often there is none ("The job was not
acquired by Runner"), so a trial could go days without any Safari-engine picture. GitHub's Linux machines are always
there. WebKit on Linux lays words out the way Safari does (line breaks, text widths), which is where Chromium and Safari
differ most. It does NOT show Safari's own bars or the iPhone's status bar: for those the real-Safari photographs are
still needed, at milestones.

usage: python3 scripts/webkit_shots.py SITE_URL OUT_DIR [--browser webkit|chromium] [--pages all|id1,id2] [--site NAME]
Writes OUT_DIR/shots-NAME-DEVICE/NN-pageid.png and summary.md for each size (the layout scripts/iphone_sim/publish.sh
reads), and exits 1 if a fixed page's content does not fit its screen."""
import argparse, os, re, sys, time, urllib.request
from playwright.sync_api import sync_playwright
# name | width x height of the page as Safari shows it (the same sizes the other checks use)
SIZES = [('1-iPhone-SE-Safari', 375, 548), ('2-iPhone-11-Display-Zoom-Davids-phone', 375, 676), ('3-iPhone-11-Safari', 414, 715),
         ('4-iPhone-11-Home-Screen', 414, 848), ('5-iPhone-Pro-Max-Safari', 440, 796)]
UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1'
PRES = ['intro', 'how', 'hv', 'signin', 's5-hv', 's5-gmdp', 's5-2', 'bys', 'step-a', 'inst', 's3']   # open a presentation: given longer

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('url'); ap.add_argument('out')
    ap.add_argument('--browser', default='webkit'); ap.add_argument('--pages', default='all'); ap.add_argument('--site', default='webkit-trial')
    a = ap.parse_args()
    html = urllib.request.urlopen(a.url + ('&' if '?' in a.url else '?') + 'nocache=' + str(int(time.time())), timeout=60).read().decode('utf-8', 'replace')
    ids = re.findall(r'<section class="screen[^"]*" id="([^"]+)"', html)
    m = re.search(r'Version (\d+\.\d+)', html); version = m.group(1) if m else 'unknown'
    if a.pages != 'all': ids = [p for p in a.pages.split(',') if p in ids]
    print(f'Site version {version}, {len(ids)} pages, {a.browser}', flush=True)
    bad = []
    with sync_playwright() as p:
        b = getattr(p, a.browser).launch()
        for name, W, H in SIZES:
            out = os.path.join(a.out, f'shots-{a.site}-{name}'); os.makedirs(out, exist_ok=True); rows = []; errs = []
            c = b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, is_mobile=a.browser != 'firefox', has_touch=True, user_agent=UA)
            pg = c.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)[:160]))
            pg.goto(a.url + '#cover', wait_until='load', timeout=90000); pg.wait_for_timeout(2500)
            for n, pid in enumerate(ids, 1):
                fname = f'{n:02d}-{pid}.png'
                try:
                    pg.evaluate("(h)=>{location.hash='#'+h}", pid); pg.wait_for_timeout(3500 if pid in PRES else 1100)
                    fit = pg.evaluate("""()=>{ var s=document.querySelector('.stage>.screen.on'); if(!s) return 'no page shown';
                      var open=[...document.querySelectorAll('[id$="-ov"]')].some(function(o){return o.classList.contains('on')||o.classList.contains('gm-shown')}); if(open) return '';
                      var sc=s.querySelector('.scroll,.v5m,.v5,main')||s, over=sc.scrollHeight-sc.clientHeight; return over>2?('content is '+over+' px taller than its room'):''; }""")
                    # 25 Dec 2026: wait for the cover between presentations to lift. The iPhone SE's Contents picture came out as the
                    # cover's flat colour: it was taken 1.1 s after leaving the Welcome, on the first (cold) device of the run.
                    # A cover still down after 4 s is reported as a problem, on any page.
                    try: pg.wait_for_function("()=>{var c=document.getElementById('gm-curtain'); return !c||(!c.classList.contains('on')&&parseFloat(getComputedStyle(c).opacity)<.02)}", timeout=4000)
                    except Exception: bad.append(f'{name} {pid}: the cover between presentations had not lifted after 4 s')
                    pg.screenshot(path=os.path.join(out, fname))
                    if fit and pid not in PRES: bad.append(f'{name} {pid}: {fit}')
                    rows.append(f'| {n} | `{pid}` | {fname}{" – " + fit if fit and pid not in PRES else ""} |')
                except Exception as e:
                    rows.append(f'| {n} | `{pid}` | not taken ({str(e)[:80]}) |'); bad.append(f'{name} {pid}: not taken')
            c.close()
            with open(os.path.join(out, 'summary.md'), 'w', encoding='utf-8') as f:
                f.write(f'### {name} – {a.browser} {b.version} on Linux (Safari\'s engine, not Safari itself) – {W}x{H}\n\n')
                f.write(f'Site: {a.url}  \nGuide version on the site: **{version}**  \nPages: {len(ids)}\n\n')
                if errs: f.write('**Script errors:** ' + '; '.join(sorted(set(errs))[:5]) + '\n\n')
                f.write('| # | Page id | Picture |\n|---|---|---|\n' + '\n'.join(rows) + '\n')
            print(f'  {name}: {len(rows)} pages, {len(errs)} script errors', flush=True)
            if errs: bad.append(f'{name}: script errors: ' + '; '.join(sorted(set(errs))[:3]))
        b.close()
    if bad:
        print('PROBLEMS:\n  ' + '\n  '.join(bad[:60])); sys.exit(1)
    print('No problems found.')
main()
