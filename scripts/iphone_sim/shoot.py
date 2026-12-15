"""Screenshot every page of the guide in real Safari on Apple's iPhone/iPad Simulator.

Runs on a GitHub macOS runner (see .github/workflows/iphone-screenshots.yml). Uses only the
Python standard library plus Apple's own tools (xcrun simctl) and curl.

usage: python3 shoot.py SITE_URL OUT_DIR "Device A|Device B|..." [options]
  --pages all|id1,id2     which pages to shoot (default: all pages found in the site)
  --wait SECONDS          wait after opening each page before the screenshot (default 4)
  --first-wait SECONDS    wait after the very first page load (default 20)
  --appearance light|dark (default light)
  --expect-version X.XX   wait (up to 10 minutes) until the site shows "Version X.XX" first

The device list is tried in order; the first device this Mac's Simulator can create is used.
Writes OUT_DIR/NN-pageid.png for every page, plus OUT_DIR/summary.md.
"""
import argparse, json, re, subprocess, sys, time, os


def run(cmd, check=True, quiet=False):
    """Run a command and return its output (text)."""
    if not quiet:
        print('$', ' '.join(cmd), flush=True)
    p = subprocess.run(cmd, capture_output=True, text=True)
    if check and p.returncode != 0:
        print(p.stdout, p.stderr, file=sys.stderr)
        raise SystemExit(f'Command failed: {" ".join(cmd)}')
    return p.stdout


def fetch(url):
    """Download the page's HTML with curl (cache-busted, so we see what is live now)."""
    sep = '&' if '?' in url else '?'
    return run(['curl', '-fsSL', '--retry', '3', url + sep + 'nocache=' + str(int(time.time()))], quiet=True)


def open_url(udid, url, tries=4):
    """Open a web address in the simulated iPhone's Safari. A newly started Simulator can be slow,
    so try a few times, waiting longer each time. Returns True if it opened."""
    for t in range(tries):
        p = subprocess.run(['xcrun', 'simctl', 'openurl', udid, url], capture_output=True, text=True)
        if p.returncode == 0:
            return True
        print(f'  Safari did not open {url} (try {t + 1} of {tries}): {p.stderr.strip().splitlines()[-1:]}', flush=True)
        time.sleep(15 * (t + 1))
    return False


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
    run(['xcrun', 'simctl', 'boot', udid])
    run(['xcrun', 'simctl', 'bootstatus', udid, '-b'])
    run(['xcrun', 'simctl', 'ui', udid, 'appearance', a.appearance], check=False)
    # A tidy status bar (9:41, full battery), like Apple's own screenshots
    run(['xcrun', 'simctl', 'status_bar', udid, 'override', '--time', '9:41', '--batteryState', 'charged',
         '--batteryLevel', '100', '--wifiBars', '3', '--cellularBars', '4'], check=False)

    # 3. Open the guide in Safari, then each page in turn, and take a screenshot
    time.sleep(10)  # let the newly started iPhone settle
    run(['xcrun', 'simctl', 'launch', udid, 'com.apple.mobilesafari'], check=False)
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
    in_row = 0; restarted = False; gave_up = False
    for n, pid in enumerate(ids, 1):
        fname = f'{n:02d}-{pid}.png'
        if gave_up:
            missed.append(pid); rows.append(f'| {n} | `{pid}` | not taken (the Simulator stopped answering) |'); continue
        if n > 1:
            if not open_url(udid, a.url + '#' + pid, tries=3):
                missed.append(pid); rows.append(f'| {n} | `{pid}` | not taken (Safari did not open it) |')
                in_row += 1
                # 15 Dec 2026: on GitHub's Intel Mac a Simulator can stop answering, and every page after that waited
                # about 2.5 minutes for nothing, until the whole job ran out of time and no screenshots were kept at all.
                # So after 3 pages in a row: restart this iPhone once; if it still does not answer, go on to the next device.
                if in_row >= 3 and not restarted:
                    print('  Safari stopped answering: restarting this iPhone once', flush=True)
                    restarted = True; in_row = 0
                    run(['xcrun', 'simctl', 'shutdown', udid], check=False)
                    run(['xcrun', 'simctl', 'boot', udid], check=False)
                    run(['xcrun', 'simctl', 'bootstatus', udid, '-b'], check=False)
                    run(['xcrun', 'simctl', 'launch', udid, 'com.apple.mobilesafari'], check=False)
                    time.sleep(20)
                elif in_row >= 3:
                    print('  Safari still does not answer: leaving this device', flush=True)
                    gave_up = True
                continue
            in_row = 0
            time.sleep(a.wait)
        run(['xcrun', 'simctl', 'io', udid, 'screenshot', '--type=png', os.path.join(a.out, fname)], quiet=True)
        print(f'  {fname}', flush=True)
        rows.append(f'| {n} | `{pid}` | {fname} |')

    run(['xcrun', 'simctl', 'shutdown', udid], check=False)
    run(['xcrun', 'simctl', 'delete', udid], check=False)

    # 4. Summary (shown on the workflow run page and saved with the screenshots)
    with open(os.path.join(a.out, 'summary.md'), 'w', encoding='utf-8') as f:
        f.write(f'### {device} – iOS {runtime["version"]} – Safari – {a.appearance}\n\n')
        f.write(f'Site: {a.url}  \nGuide version on the site: **{version}**  \nPages: {len(ids)}\n\n')
        if missed:
            f.write(f'**Not taken:** {", ".join(missed)}\n\n')
        f.write('| # | Page id | Screenshot |\n|---|---|---|\n' + '\n'.join(rows) + '\n')
    print('Done.', flush=True)


if __name__ == '__main__':
    main()
