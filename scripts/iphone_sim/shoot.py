"""Screenshot every page of the guide in real Safari on Apple's iPhone/iPad Simulator.

Runs on a GitHub macOS runner (see .github/workflows/iphone-screenshots.yml). Uses only the
Python standard library plus Apple's own tools (xcrun simctl) and curl.

usage: python3 shoot.py SITE_URL OUT_DIR "Device A|Device B|..." [options]
  --pages all|id1,id2     which pages to shoot (default: all pages found in the site)
  --wait SECONDS          wait after opening each page before the screenshot (default 4)
  --first-wait SECONDS    wait after the very first page load (default 20)
  --appearance light|dark (default light)
  --expect-version X.XX   wait (up to 10 minutes) until the site shows "Version X.XX" first

  --fresh-every N         close and reopen Safari every N pages (default 5; 0 = never)

The device list is tried in order; the first device this Mac's Simulator can create is used.
Writes OUT_DIR/NN-pageid.png for every page, plus OUT_DIR/summary.md.

21 Dec 2026: on trial 6.43 no device finished. The iPhone 11 stopped at its 11th page and the iPad at its 8th with
"Timeout waiting for screen surfaces" from `simctl io screenshot`, and the other three hung until GitHub stopped them
after 50 minutes, so almost nothing was saved. Both stops came just after a presentation with videos had opened
(How to sign in, Check your NHS login). Every page is opened with `simctl openurl`, which leaves the pages before it
open in Safari as well, each with the whole guide and its videos loaded. So now:
 - every Simulator command has a time limit (nothing can hang a whole job);
 - Safari is closed and reopened every few pages, so the earlier pages are let go;
 - a screenshot that fails is tried again after reopening Safari, then after restarting the iPhone; if it still fails
   that one page is marked "not taken" and the rest carry on;
 - the summary is always written. The device only counts as failed if more than a third of its pages are missing.
"""
import argparse, json, re, signal, subprocess, sys, time, os


def run(cmd, check=True, quiet=False):
    """Run a command and return its output (text)."""
    if not quiet:
        print('$', ' '.join(cmd), flush=True)
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
    except subprocess.TimeoutExpired:
        if check: raise SystemExit(f'No answer after 10 minutes: {" ".join(cmd)}')
        return ''
    if check and p.returncode != 0:
        print(p.stdout, p.stderr, file=sys.stderr)
        raise SystemExit(f'Command failed: {" ".join(cmd)}')
    return p.stdout


def fetch(url):
    """Download the page's HTML with curl (cache-busted, so we see what is live now)."""
    sep = '&' if '?' in url else '?'
    return run(['curl', '-fsSL', '--retry', '3', url + sep + 'nocache=' + str(int(time.time()))], quiet=True)


def note(msg):
    """A line GitHub keeps even when the Mac is lost and the log with it (21 Dec 2026: the iPhone SE job was stopped
    after 50 minutes three times with no log at all, so nobody could see how far it had got). GitHub keeps about
    ten of these for a step, so they are used sparingly: read them on the run's page, or with
    gh api repos/OWNER/REPO/check-runs/JOB_ID/annotations"""
    print(f'::notice title=iPhone photographs::{time.strftime("%H:%M:%S", time.gmtime())} UTC {msg}', flush=True)


def sim(args, limit=60):
    """Run one Simulator command with a time limit. Returns (worked, last line of what it said)."""
    # its own process group, so that at the time limit the command AND anything it started are stopped
    # (stopping xcrun alone can leave simctl running, and waiting for its output would then never end)
    p = subprocess.Popen(['xcrun', 'simctl'] + args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, start_new_session=True)
    try:
        out, err = p.communicate(timeout=limit)
    except subprocess.TimeoutExpired:
        try: os.killpg(p.pid, signal.SIGKILL)
        except Exception: pass
        try: p.communicate(timeout=5)
        except Exception: pass
        return False, f'no answer after {limit} seconds'
    return p.returncode == 0, (err.strip().splitlines() or [''])[-1]


def open_url(udid, url, tries=4):
    """Open a web address in the simulated iPhone's Safari. A newly started Simulator can be slow,
    so try a few times, waiting longer each time. Returns True if it opened."""
    for t in range(tries):
        ok, said = sim(['openurl', udid, url], 90)
        if ok:
            return True
        print(f'  Safari did not open {url} (try {t + 1} of {tries}): {said}', flush=True)
        time.sleep(15 * (t + 1))
    return False


def fresh_safari(udid, settle=4):
    """Close Safari and start it again: the pages opened earlier are let go (they come back only if looked at)."""
    sim(['terminate', udid, 'com.apple.mobilesafari'], 30)
    time.sleep(2)
    sim(['launch', udid, 'com.apple.mobilesafari'], 60)
    time.sleep(settle)


def restart_iphone(udid):
    print('  restarting this iPhone', flush=True)
    sim(['shutdown', udid], 120); sim(['boot', udid], 120); sim(['bootstatus', udid, '-b'], 300)
    sim(['launch', udid, 'com.apple.mobilesafari'], 60); time.sleep(20)


RESTARTED = [False]   # the iPhone is restarted for a failed picture once per device only (it takes over a minute)


def screenshot(udid, path, url, wait):
    """Take the picture. If the Simulator cannot ("Timeout waiting for screen surfaces"), reopen Safari on this page
    and try again; then restart the iPhone and try once more. Returns '' if taken, else why not."""
    said = ''
    for attempt in range(3):
        if attempt == 1:
            print(f'  picture not taken ({said}): reopening Safari on this page', flush=True)
            fresh_safari(udid); open_url(udid, url, tries=2); time.sleep(wait + 4)
        if attempt == 2:
            print(f'  picture still not taken ({said})', flush=True)
            if RESTARTED[0]: break
            RESTARTED[0] = True; restart_iphone(udid); open_url(udid, url, tries=2); time.sleep(wait + 8)
        if os.path.exists(path): os.remove(path)
        ok, said = sim(['io', udid, 'screenshot', '--type=png', path], 45)
        if ok and os.path.exists(path) and os.path.getsize(path) > 2000:
            return ''
    return said or 'no picture was written'


def page_ids(html):
    return re.findall(r'<section class="screen[^"]*" id="([^"]+)"', html)


def site_version(html):
    m = re.search(r'Version (\d+\.\d+)', html)
    return m.group(1) if m else 'unknown'


def ios_runtimes():
    """Installed iOS runtimes, newest first."""
    data = json.loads(run(['xcrun', 'simctl', 'list', 'runtimes', '-j'], quiet=True))
    ios = [r for r in data['runtimes'] if r.get('platform', r.get('name', '')).startswith('iOS') and r.get('isAvailable')]
    if not ios:
        raise SystemExit('No iOS Simulator runtime is installed on this runner.')
    key = lambda r: [int(x) for x in re.findall(r'\d+', r['version'])]
    return sorted(ios, key=key, reverse=True)


def create_device(candidates, runtimes):
    """Create the first device in the list that an installed iOS version supports (newest iOS first).
    Returns (udid, device name, runtime)."""
    types = json.loads(run(['xcrun', 'simctl', 'list', 'devicetypes', '-j'], quiet=True))['devicetypes']
    by_name = {t['name']: t['identifier'] for t in types}
    for name in candidates:
        tid = by_name.get(name)
        if not tid:
            print(f'  {name}: not offered by this Simulator, trying the next one', flush=True)
            continue
        for rt in runtimes:
            supported = {t['identifier'] for t in rt.get('supportedDeviceTypes', [])}
            if supported and tid not in supported:
                continue
            p = subprocess.run(['xcrun', 'simctl', 'create', 'Shot ' + name, tid, rt['identifier']],
                               capture_output=True, text=True)
            if p.returncode == 0:
                return p.stdout.strip(), name, rt
            print(f'  {name} on iOS {rt["version"]}: could not be created ({p.stderr.strip()})', flush=True)
        print(f'  {name}: no installed iOS version supports it, trying the next one', flush=True)
    raise SystemExit('None of these devices could be created: ' + ', '.join(candidates))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('url'); ap.add_argument('out'); ap.add_argument('devices')
    ap.add_argument('--pages', default='all')
    ap.add_argument('--wait', type=float, default=4)
    ap.add_argument('--first-wait', type=float, default=20)
    ap.add_argument('--appearance', default='light', choices=['light', 'dark'])
    ap.add_argument('--expect-version', default='')
    ap.add_argument('--fresh-every', type=int, default=5)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)

    # 1. Read the site: which version is live, and which pages it has
    html = fetch(a.url)
    if a.expect_version:
        deadline = time.time() + 600
        while site_version(html) != a.expect_version and time.time() < deadline:
            print(f'Site shows {site_version(html)}, waiting for {a.expect_version}...', flush=True)
            time.sleep(30); html = fetch(a.url)
    version = site_version(html)
    ids = page_ids(html)
    if not ids:
        raise SystemExit('No guide pages (<section class="screen" id="...">) found at ' + a.url)
    if a.pages.strip().lower() != 'all':
        wanted = [p.strip() for p in a.pages.split(',') if p.strip()]
        missing = [p for p in wanted if p not in ids]
        if missing:
            print('Warning: these pages are not in the site and will be skipped:', ', '.join(missing), flush=True)
        ids = [p for p in wanted if p in ids]
    print(f'Site version {version}, {len(ids)} pages to shoot', flush=True)

    # 2. Create and start the simulated iPhone
    udid, device, runtime = create_device([d.strip() for d in a.devices.split('|') if d.strip()], ios_runtimes())
    print(f'Using {device}, iOS {runtime["version"]} ({udid})', flush=True)
    note(f'{device}, iOS {runtime["version"]}: made, starting it')
    ok, said = sim(['boot', udid], 180)
    if not ok: raise SystemExit(f'This iPhone would not start: {said}')
    ok, said = sim(['bootstatus', udid, '-b'], 420)
    if not ok: note(f'{device}: slow to start ({said}), carrying on')
    sim(['ui', udid, 'appearance', a.appearance], 60)
    # A tidy status bar (9:41, full battery), like Apple's own screenshots
    sim(['status_bar', udid, 'override', '--time', '9:41', '--batteryState', 'charged',
         '--batteryLevel', '100', '--wifiBars', '3', '--cellularBars', '4'], 60)

    # 3. Open the guide in Safari, then each page in turn, and take a screenshot
    note(f'{device}: started, opening Safari')
    time.sleep(10)  # let the newly started iPhone settle
    sim(['launch', udid, 'com.apple.mobilesafari'], 120)
    time.sleep(15)  # Safari's first start on a new iPhone is slow
    # Warm-up: Safari shows a one-time tip on its first page, which goes once you move on.
    # So open a different page first, then the first page we photograph.
    warm = a.url + '#' + (ids[1] if len(ids) > 1 else ids[0])
    if not open_url(udid, warm):
        raise SystemExit('Safari would not open the guide on this device.')
    time.sleep(a.first_wait)
    open_url(udid, a.url + '#' + ids[0])
    time.sleep(a.wait + 2)
    rows = []; missed = []
    note(f'{device}: Safari has the guide open, {len(ids)} pages to photograph')
    in_row = 0; restarted = False; gave_up = False; shot_fails = 0
    for n, pid in enumerate(ids, 1):
        fname = f'{n:02d}-{pid}.png'
        if gave_up:
            missed.append(pid); rows.append(f'| {n} | `{pid}` | not taken (the Simulator stopped answering) |'); continue
        if n > 1:
            fresh = bool(a.fresh_every) and (n - 1) % a.fresh_every == 0
            if fresh:
                fresh_safari(udid)
            if not open_url(udid, a.url + '#' + pid, tries=3):
                missed.append(pid); rows.append(f'| {n} | `{pid}` | not taken (Safari did not open it) |')
                in_row += 1
                # 15 Dec 2026: on GitHub's Intel Mac a Simulator can stop answering, and every page after that waited
                # about 2.5 minutes for nothing, until the whole job ran out of time and no screenshots were kept at all.
                # So after 3 pages in a row: restart this iPhone once; if it still does not answer, go on to the next device.
                if in_row >= 3 and not restarted:
                    print('  Safari stopped answering: restarting this iPhone once', flush=True)
                    restarted = True; in_row = 0
                    restart_iphone(udid)
                elif in_row >= 3:
                    print('  Safari still does not answer: leaving this device', flush=True)
                    gave_up = True
                continue
            in_row = 0
            time.sleep(a.wait + (4 if fresh else 0))   # a newly opened Safari loads the whole guide again
        why = screenshot(udid, os.path.join(a.out, fname), a.url + '#' + pid, a.wait)
        if why:
            print(f'  {fname}: NOT TAKEN ({why})', flush=True)
            missed.append(pid); rows.append(f'| {n} | `{pid}` | not taken (the Simulator could not take the picture) |'); shot_fails += 1
            if shot_fails >= 4 and shot_fails > n / 2:
                print('  most pictures are failing: leaving this device', flush=True); gave_up = True
            continue
        print(f'  {fname}', flush=True)
        rows.append(f'| {n} | `{pid}` | {fname} |')
        if n % 10 == 0: note(f'{device}: page {n} of {len(ids)} done ({len(missed)} not taken)')

    sim(['shutdown', udid], 120)
    sim(['delete', udid], 120)

    # 4. Summary (shown on the workflow run page and saved with the screenshots)
    with open(os.path.join(a.out, 'summary.md'), 'w', encoding='utf-8') as f:
        f.write(f'### {device} – iOS {runtime["version"]} – Safari – {a.appearance}\n\n')
        f.write(f'Site: {a.url}  \nGuide version on the site: **{version}**  \nPages: {len(ids)}\n\n')
        if missed:
            f.write(f'**Not taken:** {", ".join(missed)}\n\n')
        f.write('| # | Page id | Screenshot |\n|---|---|---|\n' + '\n'.join(rows) + '\n')
    print('Done.', flush=True)
    note(f'{device}: finished, {len(ids) - len(missed)} of {len(ids)} pages photographed')
    if len(missed) * 3 > len(ids):
        raise SystemExit(f'{len(missed)} of {len(ids)} pages were not photographed on {device}')


if __name__ == '__main__':
    main()
