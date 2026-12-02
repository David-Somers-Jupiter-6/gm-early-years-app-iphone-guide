"""Guide 4.16 (from 4.03; = 4.15 plus: nothing inside a screen's panel is squashed when the screen is short – in 4.15 the panel had a fixed height, so on the iPhone SE the title box of NHS login steps 2-7 shrank and its progress bars slid out of the top (David, 2 Dec); now everything keeps its 4.14 size and the panel scrolls instead. 4.15 = = 4.14 plus: the page itself never scrolls (fixed app frame, each screen's panel scrolls inside), so Safari never hides its bars and never adds its haze under the time (David, 2 Dec). 4.14 = = 4.13 without the grey gap above the GMCA strip – David: the gap is wrong, the top goes back to 4.08 (strip right under the time). 4.13 = = 4.12 plus option A (David, 1 Dec): a 32 px grey band above the GMCA strip on the cover, so Safari's haze under the time falls on grey, not the logos. 4.12 = = 4.11 plus: the app frame is the visible height (100dvh), so Safari never scrolls the page behind its bars, keeps them steady and does not fade the top (David, 1 Dec). 4.11 = = 4.10 without the slate behind the status bar on the cover – David saw the top of the guide faded in Safari. 4.10 = 4.09 plus: Installing the App and Signing in clips in version D – each action is said first, then the camera moves in, the item is boxed and pressed (David, 1 Dec); step 4 shows the keyboard with the code above it. 4.09 = cover bottom bar like the Simple guide – a big Start button with Contents beside it; slate behind the status bar on the cover only (David, 1 Dec). 4.08 = Signing in steps 2-8 in the same style as step 1; earlier, 4.07 = step 1 clip version C (dim, centre label, pop-out; steady sign-in label with one blue pulse);
numbers wait for the right frame before playing their part; play() interruptions no longer show the Play button). 4.06 notes: (from 4.03; = 4.05 plus step 1 of Signing in: Messages icon and label highlighted, zoom in with a "Tap Messages"
callout, tap ripple; step 1 part 2 box takes in the header (back arrow, GMCA, date) and the whole message). 4.05 notes: (from 4.03; = 4.04 plus David's 29 Nov changes: help line and hint removed; caption, play button and numbers in one
panel under the clip; one-line captions; "Action N of M" removed; bigger clip). 4.04 notes: – David, 28 Nov ("Please publish"): the guided clip format (prototypes compare/install-guided and
compare/signin-guided) built into the guide.
 - Installing the App: 4 guided steps (inst-1, inst-3, inst-4, inst-6); inst-5 and inst-7 removed
 - Signing in: 8 guided steps (step-2, 3, 5, 7, 8, 10, 12, 15); Restart your iPhone (step-1) and steps 4, 6, 9, 11, 13, 14 removed
 - each guided page: the guide's title box and navigation; caption card synced to the clip; clip in a phone frame sized to fit the
   screen; play/pause with a green progress ring per action; numbered parts (tap = play just that part); one help line (old tips)
 - clips in clips/g-inst-N.mp4 and clips/g-sign-N.mp4 (+ .jpg posters); --embed puts them in the file for the chat copy
 - page counters renumbered
usage: python3 make416.py v4.03.html v4.16.html [--embed]"""
import re, sys, os, json, base64
src, dst = sys.argv[1], sys.argv[2]; EMBED = '--embed' in sys.argv
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = open(src, encoding='utf-8').read()
def rep(x, y, n=1):
    global s
    assert s.count(x) == n, (x[:90], s.count(x)); s = s.replace(x, y)
def sec(pid):
    m = re.search(r'<section class="screen[^"]*" id="%s".*?</section>\n' % re.escape(pid), s, re.S); assert m, pid; return m

rep('content="Version 4.03. A screen-by-screen', 'content="Version 4.16. A screen-by-screen')
rep('>4.03 (iPhone edition)<', '>4.16 (iPhone edition)<')
rep('<span class="cv-ver">Version 4.03</span>', '<span class="cv-ver">Version 4.16</span>')
for ov in ('3.98', '3.99', '4.00', '4.01'):
    old = re.search(r'<div class="rr"><span class="rv">' + re.escape(ov) + r'</span>.*?</div>\n', s)
    if old: s = s.replace(old.group(0), '')
rep('<div class="rr"><span class="rv">4.03</span>', '<div class="rr"><span class="rv">4.16</span><span class="rd">2 Dec 2026</span><p>Small iPhones: the progress bars stay inside the title box on the NHS login steps</p></div>\n<div class="rr"><span class="rv">4.15</span><span class="rd">2 Dec 2026</span><p>The page stays still and only its panel scrolls, so Safari keeps its bars and the top stays clear</p></div>\n<div class="rr"><span class="rv">4.14</span><span class="rd">2 Dec 2026</span><p>Cover: the top is back as it was – the GMCA strip right under the time, no gap</p></div>\n<div class="rr"><span class="rv">4.13</span><span class="rd">1 Dec 2026</span><p>Cover: a grey gap above the GMCA strip, so the logos stay clear under Safari\'s top bar</p></div>\n<div class="rr"><span class="rv">4.12</span><span class="rd">1 Dec 2026</span><p>Safari keeps its bars steady, so the top of each page stays clear</p></div>\n<div class="rr"><span class="rv">4.11</span><span class="rd">1 Dec 2026</span><p>Top of the cover back as it was (no slate behind the time)</p></div>\n<div class="rr"><span class="rv">4.10</span><span class="rd">1 Dec 2026</span><p>Installing and Signing in clips: each action is said first, then shown close up and tapped; the security code step shows the keyboard with the code above it</p></div>\n<div class="rr"><span class="rv">4.09</span><span class="rd">1 Dec 2026</span><p>Cover: a bigger Start button, with Contents beside it</p></div>\n<div class="rr"><span class="rv">4.08</span><span class="rd">29 Nov 2026</span><p>Signing in steps 2 to 8: the same clear labels and highlights as step 1</p></div>\n<div class="rr"><span class="rv">4.07</span><span class="rd">29 Nov 2026</span><p>Signing in step 1: clearer labels; numbered parts play reliably</p></div>\n<div class="rr"><span class="rv">4.06</span><span class="rd">29 Nov 2026</span><p>Signing in step 1: the clip zooms in on Messages</p></div>\n<div class="rr"><span class="rv">4.05</span><span class="rd">29 Nov 2026</span><p>Clips: bigger, with one control panel underneath</p></div>\n<div class="rr"><span class="rv">4.04</span><span class="rd">29 Nov 2026</span><p>Installing the App and Signing in: short clips that show each step</p></div>\n<div class="rr"><span class="rv">4.03</span>')

CUES = {}
SHORT = {'p1': ['Find the App Store.', 'Tap the App Store.', 'The App Store opens.'],
 'p2': ['Tap Search at the bottom.', 'Tap the search box.', 'Type gm early years.', 'Tap search on the keyboard.', 'Look for GM Early Years.'],
 'p3': ['Next to GM Early Years, tap Get.', 'Wait while it downloads.', 'The button changes to Open.'],
 'p4': ['Tap Open.', 'Tap Allow for notifications.', 'The sign-in screen opens.'],
 's1': ['Open the Messages app.', 'Find the GM Early Years text.', 'Tap the link in the text.', 'The sign-in page opens.'],
 's2': ['Tap Continue to NHS login.', 'Tap Accept all cookies.', 'The NHS login page opens.'],
 's3': ['Tap the Email address box.', 'Type your NHS login email.', 'Tap the Password box.', 'Type your password.', 'Tap Continue.'],
 's4': ['NHS login texts you a code.', 'Tap the Security code box.', 'Tap the code above the keyboard.', 'Tap Continue.'],
 's5': ['Tap Yes, trust this device.', 'Tap Continue.', 'NHS login checks your details.'],
 's6': ['Check the number is yours.', 'Tap Send Code.', 'msverify texts you a code.'],
 's7': ['Tap the code box.', 'Tap the code above the keyboard.', 'Tap Verify Code.', 'Wait while the App opens.'],
 's8': ['Assessment Forms? Tap Close.', 'Information? Tap OK.', 'Tap Close again if it shows.', 'You are signed in.']}
ci = json.load(open(os.path.join(ROOT, 'scripts/assets/install/proto/cues.json')))
cs = json.load(open(os.path.join(ROOT, 'scripts/assets/signin/cues.json')))
for _d in (ci, cs):
    for _k, _v in _d.items():
        if _k in SHORT: assert len(SHORT[_k]) == len(_v['lines']), _k; _v['lines'] = SHORT[_k]
HELP_AMBER = 'amber'
INST = [  # page id, clip, title, help
 ('inst-1', 'p1', 'Open the App Store', 'Cannot find it? Swipe down on your Home Screen and type <strong>App Store</strong>.'),
 ('inst-3', 'p2', 'Search for the App', 'Look for the <strong>GMCA</strong> logo next to <strong>GM Early Years</strong>.'),
 ('inst-4', 'p3', 'Download the App', '<b>Button shows a cloud?</b> You have had the App before. Tap the cloud.'),
 ('inst-6', 'p4', 'Open the App', 'Next, sign in to the App.')]
SIGN = [
 ('step-2', 's1', 'Open your Activation Link', 'Get started', '<b>Cannot find the text?</b> See <a href="#s4-activation">Activation Link not received</a>.'),
 ('step-3', 's2', 'Continue to NHS login', 'Get started', 'The buttons further down the sign-in page are for staff.'),
 ('step-5', 's3', 'Enter your email and password', 'NHS login', 'Forgotten your password? Tap <strong>Forgot password?</strong> on this page.'),
 ('step-7', 's4', 'Enter the security code', 'NHS login', '<b>Code not showing?</b> Type in the 6-digit code from the NHS login text message.'),
 ('step-8', 's5', 'Trust this device', 'NHS login', 'Not your own iPhone? Choose <strong>Not now</strong>.'),
 ('step-10', 's6', 'Get your App code', 'GM Early Years App', HELP_AMBER + '|<b>Not your number?</b> Do not tap Send Code. <a href="#hv">Contact your Health Visiting team</a>.'),
 ('step-12', 's7', 'Enter your App code', 'GM Early Years App', '<b>Code not showing?</b> Find the text from <strong>msverify</strong> in Messages and type in the code.'),
 ('step-15', 's8', 'You are signed in', 'GM Early Years App', 'Need help later? Tap <strong>Contents</strong>, then <strong>Support</strong>.')]

def stepper(cur, n):
    return '<div class="stepper" aria-hidden="true">' + ''.join(
        '<span class="d">✓</span>' if i < cur else ('<span class="c">%d</span>' % i if i == cur else '<span class="">%d</span>' % i) for i in range(1, n + 1)) + '</div>'
def player(clip, c, help):
    dots = ''.join('<button class="gp-dot" type="button" data-i="%d" aria-label="Play just part %d: %s">%d</button>' % (i, i + 1, l, i + 1) for i, l in enumerate(c['lines']))
    return ('<div class="gp" data-g="%s">\n' % clip +
      '<div class="gp-stage"><div class="gp-phone" role="group" aria-label="Clip of this step"><video muted playsinline preload="metadata" aria-hidden="true"></video>'
      '<div class="gp-ov"><button class="gp-big" type="button"><span class="gp-bi"></span><span class="gp-bl">Play</span></button></div></div></div>\n'
      '<div class="gp-dock">\n'
      '<div class="gp-cap" aria-live="polite"><span class="gp-n" aria-hidden="true">1</span><span class="gp-txt">%s</span><span class="vh gp-of">Part 1 of %d</span></div>\n' % (c['lines'][0], len(c['lines'])) +
      '<div class="gp-ctl"><button class="gp-tool gp-pause" type="button" aria-label="Play the whole step"><svg class="gp-ring" viewBox="0 0 48 48" aria-hidden="true">'
      '<circle class="tr" cx="24" cy="24" r="21.5"/><circle class="pr" cx="24" cy="24" r="21.5" stroke-dasharray="135.1" stroke-dashoffset="135.1"/></svg><span class="gp-ic"></span></button>'
      '<div class="gp-dots">%s</div><button class="gp-tool gp-fb" type="button" aria-label="Show the clip bigger"></button></div>\n</div>\n</div>\n' % dots)

def rebuild(pid, clip, c, title, kicker, n, total, help, vh_prefix):
    global s
    m = sec(pid); b = m.group(0)
    b = re.sub(r'data-title="[^"]*"', 'data-title="%s %d · %s"' % (vh_prefix, n, title), b, count=1)
    b = re.sub(r'aria-label="(Install step|Step) \d+"', 'aria-label="\\1 %d"' % n, b, count=1)
    b = b.replace('<section class="screen" id="%s"' % pid, '<section class="screen gp-screen" id="%s"' % pid, 1)
    b, k = re.subn(r'<div class="stepper" aria-hidden="true">.*?</div>', stepper(n, total), b, count=1, flags=re.S); assert k == 1
    b = re.sub(r'<span class="tp-n" aria-hidden="true">\d+</span>', '<span class="tp-n" aria-hidden="true">%d</span>' % n, b, count=1)
    b, k = re.subn(r'<div class="kicker part">[^<]*</div><h2 tabindex="-1"><span class="vh">[^<]*</span>[^<]*</h2>',
                   '<div class="kicker part">%s</div><h2 tabindex="-1"><span class="vh">Step %d of %d: </span>%s</h2>' % (kicker, n, total, title), b, count=1); assert k == 1, pid
    i = b.index('<div class="step-body'); j = b.index('<nav class="bnav"')
    b = b[:i] + player(clip, c, help) + '</div>\n' + b[j:]
    s = s[:m.start()] + b + s[m.end():]
    CUES[clip] = c

for n, (pid, clip, title, help) in enumerate(INST, 1):
    rebuild(pid, 'g-inst-%d' % n, ci[clip], title, 'Installing the App · Step %d of 4' % n, n, 4, help, 'Install step')
for n, (pid, clip, title, grp, help) in enumerate(SIGN, 1):
    c = dict(cs[clip]); rebuild(pid, 'g-sign-%d' % n, c, title, 'Step %d of 8 · %s' % (n, grp), n, 8, help, 'Step')

# remove the pages that are no longer needed
for pid in ['inst-5', 'inst-7', 'step-1', 'step-4', 'step-6', 'step-9', 'step-11', 'step-13', 'step-14']:
    m = sec(pid); s = s[:m.start()] + s[m.end():]
# chains
def chain(order, before, after):
    global s
    seq = [before] + order + [after]
    for k, pid in enumerate(order):
        m = sec(pid); b = m.group(0)
        b, k1 = re.subn(r'(<a class="nav-btn nav-back" href="#)[^"]+(")', r'\g<1>%s\2' % seq[k], b, count=1)
        if after: b, k2 = re.subn(r'(<a class="nav-btn nav-next[^"]*" href="#)[^"]+(")', r'\g<1>%s\2' % seq[k + 2], b, count=1)
        s = s[:m.start()] + b + s[m.end():]
chain(['inst-1', 'inst-3', 'inst-4', 'inst-6'], 'inst', 'inst-7-tip')
m = sec('inst-7-tip'); b = m.group(0).replace('<a class="nav-btn nav-back" href="#inst-7">', '<a class="nav-btn nav-back" href="#inst-6">')
b = re.sub(r'<div class="stepper" aria-hidden="true">.*?</div>', '<div class="stepper" aria-hidden="true">' + '<span class="d">✓</span>' * 4 + '</div>', b, count=1, flags=re.S)
b = re.sub(r'<span class="tp-n" aria-hidden="true">\d+</span>', '<span class="tp-n" aria-hidden="true">4</span>', b, count=1)
b = b.replace('Installation complete – Step 6 of 6: ', 'Installation complete – Step 4 of 4: ').replace('data-title="Install step 6 · Next step"', 'data-title="Install step 4 · Next step"').replace('aria-label="Install step 6, next step"', 'aria-label="Install step 4, next step"')
s = s[:m.start()] + b + s[m.end():]
chain(['step-2', 'step-3', 'step-5', 'step-7', 'step-8', 'step-10', 'step-12', 'step-15'], 's3', 's4')
rep('<a class="nav-btn nav-next nav-start" href="#step-1">', '<a class="nav-btn nav-next nav-start" href="#step-2">')
# introductions
rep('Install the GM Early Years App from the App Store in 6 steps. Follow them in order. Tap the picture on a step to watch a short clip of it.',
    'Install the GM Early Years App from the App Store in 4 steps. Each step has a short clip that shows you exactly what to tap.')
rep('<p>Follow the steps in order. Each step shows the screen you will see.</p>', '<p>Sign in in 8 steps. Each step has a short clip that shows you exactly what to tap.</p>')
rep('aria-label="15 steps, in three parts"', 'aria-label="8 steps, in three parts"')
rep('<b>Get started</b><small>Steps 1–3</small>', '<b>Get started</b><small>Steps 1–2</small>')
rep('<b>NHS login</b><small>Steps 4–9</small>', '<b>NHS login</b><small>Steps 3–5</small>')
rep('<b>GM Early Years App</b><small>Steps 10–15</small>', '<b>GM Early Years App</b><small>Steps 6–8</small>')

# renumber: Contents counter over all counted pages; "Page N of M" within each section
secs = [(m.group(1), m.start(), m.end()) for m in re.finditer(r'<section class="screen[^"]*" id="([^"]+)".*?</section>', s, re.S)]
counted = [pid for pid, a, b in secs if re.search(r'<span class="count">\d+ / \d+</span>', s[a:b])]
groups = {}
for pid, a, b in secs:
    if re.search(r'<span class="pos">Page \d+ of \d+</span>', s[a:b]):
        g = re.search(r'data-sec="([^"]+)"', s[a:b]).group(1); groups.setdefault(g, []).append(pid)
T = len(counted); out = []; last = 0
for pid, a, b in secs:
    blk = s[a:b]
    if pid in counted:
        k = counted.index(pid) + 1
        blk = re.sub(r'<span class="count">\d+ / \d+</span>', '<span class="count">%d / %d</span>' % (k, T), blk)
        blk = re.sub(r'aria-label="Contents \(page \d+ of \d+\)"', 'aria-label="Contents (page %d of %d)"' % (k, T), blk)
    for g, lst in groups.items():
        if pid in lst: blk = re.sub(r'<span class="pos">Page \d+ of \d+</span>', '<span class="pos">Page %d of %d</span>' % (lst.index(pid) + 1, len(lst)), blk)
    out.append(s[last:a]); out.append(blk); last = b
out.append(s[last:]); s = ''.join(out)

CSS = '''
/* 4.04 guided clips (Installing the App, Signing in) */
.gp-screen .scroll{display:flex;flex-direction:column}
.gp{display:flex;flex-direction:column;gap:10px}
.gp-dock{background:#fff;border:1px solid var(--line);border-radius:16px;padding:9px 10px 8px;box-shadow:0 1px 4px rgba(22,49,79,.08);display:flex;flex-direction:column;gap:8px}
.gp-cap{display:flex;align-items:center;gap:10px;height:32px;padding:0 4px}
.gp-txt{flex:1;min-width:0;font:700 18px/1.2 var(--font-body);color:var(--ink);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}

.gp-n{flex:none;width:30px;height:30px;border-radius:50%;background:var(--accent);color:#fff;display:flex;align-items:center;justify-content:center;font:800 17px/1 var(--font-head);transition:background .25s}
.gp-cap.done .gp-n{background:#00843d}
.gp-txt.swap{animation:gpIn .3s ease-out}
@keyframes gpIn{from{opacity:0;transform:translateY(4px)}to{opacity:1;transform:none}}
.gp-stage{display:flex;justify-content:center}
.gp-phone{position:relative;height:420px;aspect-ratio:418/904;max-width:100%;border-radius:18px;overflow:hidden;background:#fff;box-shadow:0 0 0 5px #1c2430,0 6px 18px rgba(0,0,0,.18);cursor:pointer;margin:5px 0}
.gp-phone video{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;background:#fff}
.gp-ov{position:absolute;inset:0;display:none;align-items:center;justify-content:center;background:rgba(13,27,43,.35)}
.gp-ov.show{display:flex}
.gp-big{white-space:nowrap;display:flex;align-items:center;gap:8px;background:#fff;color:var(--accent2);border:0;border-radius:999px;padding:12px 20px;font:800 17px/1 var(--font-body);box-shadow:0 4px 14px rgba(0,0,0,.25);cursor:pointer;min-height:48px}
.gp-bi svg{display:block}
.gp-ctl{display:flex;align-items:center;justify-content:space-between;gap:8px}
.gp-fb{flex:none;width:44px;height:44px;border-radius:50%;border:1.5px solid var(--line);background:#fff;color:var(--accent2);display:flex;align-items:center;justify-content:center;cursor:pointer;padding:0}
.gp-fb svg{display:block}
.gp-screen.gpf .gp{position:fixed;inset:0;z-index:300;background:#0d1b2b;padding:max(10px,env(safe-area-inset-top)) 12px max(12px,env(safe-area-inset-bottom));gap:10px}
.gp-screen.gpf .gp-stage{flex:1;min-height:0}.gp-screen.gpf .gp-phone{height:100%!important;box-shadow:none}

.gp-dots{display:flex;justify-content:center;gap:6px;flex:1}
.gp-dot{height:30px;min-width:30px;padding:0 8px;border-radius:999px;border:1.5px solid var(--line);background:#fff;color:var(--sub);font:700 14px/1 var(--font-body);cursor:pointer}
.gp-dot.d{background:#e5f4ec;border-color:#00843d;color:#00843d}
.gp-dot.c{background:var(--accent);border-color:var(--accent);color:#fff}
.gp-pause{position:relative;flex:none;width:48px;height:48px;border-radius:50%;border:0;background:#fff;color:var(--accent2);cursor:pointer;padding:0}
.gp-ring{position:absolute;inset:0;width:48px;height:48px;transform:rotate(-90deg);pointer-events:none}
.gp-ring .tr{fill:none;stroke:var(--line);stroke-width:3}
.gp-ring .pr{fill:none;stroke:#00843d;stroke-width:3.5;stroke-linecap:round}
.gp-ic{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}
.gp-ic svg{display:block}
.gp-pause.hint{animation:gpGlow 1.6s ease-in-out 3}
.gp-big.hint{animation:gpGlowB 1.6s ease-in-out 3}
@keyframes gpGlow{0%,100%{box-shadow:0 0 0 0 rgba(0,132,61,0)}50%{box-shadow:0 0 0 8px rgba(0,132,61,.22)}}
@keyframes gpGlowB{0%,100%{box-shadow:0 4px 14px rgba(0,0,0,.25),0 0 0 0 rgba(255,255,255,0)}50%{box-shadow:0 4px 14px rgba(0,0,0,.25),0 0 0 8px rgba(255,255,255,.45)}}
.gp-small .gp-big{width:56px;height:56px;padding:0;justify-content:center;min-height:0}
.gp-small .gp-bl{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.gp-small .gp-dock{padding:7px 8px 6px;gap:6px}
.gp-small .gp{gap:6px}.gp-small .gp-phone{margin:2px 0}
@media (prefers-reduced-motion:reduce){.gp-txt.swap,.gp-pause.hint,.gp-big.hint{animation:none}}
@media screen and (prefers-color-scheme:dark){
.gp-dock,.gp-pause,.gp-fb{background:#182230}.gp-dot{background:#182230}.gp-dot.d{background:#10301f;border-color:#3fbf7a;color:#7fdca6}
.gp-cap.done .gp-n{background:#2e9e5e}.gp-ring .pr{stroke:#3fbf7a}}
'''
k = s.index('</style>'); s = s[:k] + CSS + s[k:]

JS = r'''<script>
/* 4.04 guided clips: caption synced to the clip, progress ring per action, numbers play just their part */
(function(){
  var d=document, pages=d.querySelectorAll('.gp-screen');
  if(!pages.length) return;
  var CUES=__CUES__, still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches, emb=null;
  var PLAY='<svg width="18" height="18" viewBox="0 0 20 20" aria-hidden="true"><path d="M6 3.8v12.4L16 10z" fill="currentColor"/></svg>';
  var PAUSE='<svg width="16" height="16" viewBox="0 0 20 20" aria-hidden="true"><path d="M5 3h3.5v14H5zM11.5 3H15v14h-3.5z" fill="currentColor"/></svg>';
  var AGAIN='<svg width="22" height="22" viewBox="0 0 20 20" aria-hidden="true"><path d="M4.5 10a5.5 5.5 0 1 0 1.8-4.1" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/><path d="M5.6 2.8v3.6h3.6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  function base(){ return /\/preview\/(index\.html)?$/.test(location.pathname)?'../clips/':'clips/'; }
  function url(n,ext,type){
    if(emb===null){ var e=d.getElementById('gp-data'); try{ emb=e?JSON.parse(e.textContent):{}; }catch(x){ emb={}; } }
    var k=n+ext; if(emb[k]){ var b=atob(emb[k]), a=new Uint8Array(b.length); for(var i=0;i<b.length;i++) a[i]=b.charCodeAt(i); return URL.createObjectURL(new Blob([a],{type:type})); }
    return base()+n+ext+'?v=4.16';
  }
  function visH(){ var H=window.innerHeight, vv=window.visualViewport; if(vv&&vv.height>200&&Math.abs((vv.scale||1)-1)<0.01) H=Math.min(H,vv.height); return H; }
  Array.prototype.forEach.call(pages,function(s){
    var g=s.querySelector('.gp'), name=g.getAttribute('data-g'), c=CUES[name];
    var v=g.querySelector('video'), cap=g.querySelector('.gp-cap'), num=cap.querySelector('.gp-n'), of=cap.querySelector('.gp-of'), txt=cap.querySelector('.gp-txt'),
        phone=g.querySelector('.gp-phone'), ov=g.querySelector('.gp-ov'), big=g.querySelector('.gp-big'), bp=g.querySelector('.gp-pause'), ic=bp.querySelector('.gp-ic'),
        pr=bp.querySelector('.pr'), dl=g.querySelectorAll('.gp-dot'), C=135.1, raf=0, stopAt=0, shown=-1, loaded=false, ended=false;
    ic.innerHTML=PLAY;
    var fb=g.querySelector('.gp-fb'), BIG='<svg width="18" height="18" viewBox="0 0 20 20" aria-hidden="true"><path d="M3 8V3h5M17 8V3h-5M3 12v5h5M17 12v5h-5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
        SMALL='<svg width="18" height="18" viewBox="0 0 20 20" aria-hidden="true"><path d="M8 3v5H3M12 3v5h5M8 17v-5H3M12 17v-5h5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
    fb.innerHTML=BIG;
    function full(on){ s.classList.toggle('gpf',on); fb.innerHTML=on?SMALL:BIG; fb.setAttribute('aria-label',on?'Show the clip smaller':'Show the clip bigger'); if(!on) fit(); }
    fb.addEventListener('click',function(e){ e.stopPropagation(); full(!s.classList.contains('gpf')); });
    d.addEventListener('keydown',function(e){ if(e.key==='Escape'&&s.classList.contains('gpf')) full(false); });
    function load(){ if(loaded) return; loaded=true; v.poster=url(name,'.jpg','image/jpeg'); v.src=url(name,'.mp4','video/mp4'); }
    function fit1(){
      if(s.classList.contains('gpf')) return;
      var se=d.scrollingElement||d.documentElement, h=phone.getBoundingClientRect().height, avail=visH(), nav=s.querySelector('.bnav');
      var delta=se.scrollHeight>avail+1 ? avail-se.scrollHeight-2 : (nav?nav.getBoundingClientRect().top-g.getBoundingClientRect().bottom-16:0);
      var nh=Math.max(150,Math.min(820,Math.floor(h+delta))); phone.style.height=nh+'px';
      s.classList.toggle('gp-small',avail<640); }
    function fit(){ fit1(); fit1(); fitTxt(); }   /* the phone takes the height left on the screen, so the page does not scroll */
    function fitTxt(){ txt.style.fontSize=''; for(var f=18;f>14&&txt.scrollWidth>txt.clientWidth+1;f--) txt.style.fontSize=(f-1)+'px'; }
    function lineAt(t){ for(var i=c.cues.length-1;i>=0;i--) if(t>=c.cues[i][0]-0.01) return c.cues[i][2]; return 0; }
    function show(i,end){
      if(i!==shown){ shown=i; num.textContent=i+1; of.textContent='Part '+(i+1)+' of '+c.lines.length; txt.textContent=c.lines[i]; fitTxt();
        txt.classList.remove('swap'); void txt.offsetWidth; txt.classList.add('swap'); }
      cap.classList.toggle('done',!!end);
      for(var j=0;j<dl.length;j++) dl[j].className='gp-dot'+(end||j<i?' d':j===i?' c':''); }
    function ring(){ var t=v.currentTime, f=0;
      if(ended) f=1; else for(var q=0;q<c.cues.length;q++){ var a=c.cues[q][0], b=c.cues[q][1]; if(t>=a-0.01&&t<b){ f=(t-a)/Math.max(0.1,b-a); break; } }
      pr.setAttribute('stroke-dashoffset',(C*(1-Math.min(1,Math.max(0,f)))).toFixed(2)); }
    function hint(){ bp.classList.remove('hint'); big.classList.remove('hint'); void bp.offsetWidth; bp.classList.add('hint'); big.classList.add('hint'); }
    function overlay(label,icon){ big.querySelector('.gp-bi').innerHTML=icon; big.querySelector('.gp-bl').textContent=label; big.setAttribute('aria-label',label); ov.classList.add('show'); }
    function loop(){ if(stopAt&&v.currentTime>=stopAt-0.06){ var e=stopAt; stopAt=0; v.pause(); try{ v.currentTime=e-0.05; }catch(x){} ring(); hint(); return; }
      ring(); if(!v.paused&&!v.ended) raf=requestAnimationFrame(loop); }
    var tok=0;
    function part(from,end){   /* jump to a part, show its first frame for a moment, then play to its end */
      var my=++tok; load(); stopAt=0; ended=false; ov.classList.remove('show'); try{ v.pause(); }catch(e){}
      cancelAnimationFrame(raf); show(lineAt(from)); pr.setAttribute('stroke-dashoffset',C);
      var go=function(){ if(my!==tok) return; setTimeout(function(){ if(my!==tok) return; stopAt=end; var p=v.play(); if(p&&p.catch) p.catch(function(e){ if(e&&e.name==='AbortError') return; if(v.paused) overlay('Play',PLAY); }); },350); };
      if(Math.abs(v.currentTime-from)<0.02&&v.readyState>=2) go(); else { v.addEventListener('seeked',go,{once:true}); try{ v.currentTime=from; }catch(e){ go(); } } }
    function play(from){ ++tok; load(); ended=false; ov.classList.remove('show'); if(from!=null){ try{ v.currentTime=from; }catch(e){} }
      var p=v.play(); if(p&&p.catch) p.catch(function(e){ if(e&&e.name==='AbortError') return; if(v.paused) overlay('Play',PLAY); }); }
    v.addEventListener('timeupdate',function(){ if(!ended) show(lineAt(v.currentTime)); });
    v.addEventListener('seeked',function(){ if(!ended) show(lineAt(v.currentTime)); ring(); });
    v.addEventListener('playing',function(){ cancelAnimationFrame(raf); loop(); });
    v.addEventListener('play',function(){ bp.classList.remove('hint'); big.classList.remove('hint'); ic.innerHTML=PAUSE; bp.setAttribute('aria-label','Pause'); });
    v.addEventListener('pause',function(){ ic.innerHTML=PLAY; bp.setAttribute('aria-label','Play the whole step'); ring(); });
    v.addEventListener('ended',function(){ ended=true; show(c.lines.length-1,true); ring(); overlay('Watch again',AGAIN); hint(); });
    v.addEventListener('error',function(){ overlay('Clip not available',''); });
    big.addEventListener('click',function(e){ e.stopPropagation(); stopAt=0; if(ended||v.ended) play(0); else play(); });
    bp.addEventListener('click',function(e){ e.stopPropagation(); stopAt=0; if(v.paused){ if(ended||v.ended) play(0); else play(); } else v.pause(); });
    phone.addEventListener('click',function(){ if(v.paused){ if(!ov.classList.contains('show')) play(); } else v.pause(); });
    Array.prototype.forEach.call(dl,function(b){ b.addEventListener('click',function(){ var i=+b.getAttribute('data-i');
      for(var k=0;k<c.cues.length;k++) if(c.cues[k][2]===i){ part(c.cues[k][0]+0.01, k<c.cues.length-1?c.cues[k][1]:0); break; } }); });
    function enter(){ load(); stopAt=0; shown=-1; ended=false; show(0); ring(); ov.classList.remove('show'); fit(); setTimeout(fit,120); setTimeout(fit,600);
      try{ v.currentTime=0; }catch(e){} if(still) overlay('Play',PLAY); else play(); }
    function leave(){ try{ v.pause(); }catch(e){} stopAt=0; if(s.classList.contains('gpf')) full(false); }
    var on=s.classList.contains('on');
    new MutationObserver(function(){ var now=s.classList.contains('on'); if(now&&!on) enter(); else if(!now&&on) leave(); on=now; }).observe(s,{attributes:true,attributeFilter:['class']});
    if(on) setTimeout(enter,80);
    window.addEventListener('resize',function(){ if(s.classList.contains('on')) fit(); });
    if(window.visualViewport) visualViewport.addEventListener('resize',function(){ if(s.classList.contains('on')) fit(); });
  });
})();
</script>
'''.replace('__CUES__', json.dumps(CUES, separators=(',', ':')))

# 4.09 – cover bottom bar like the Simple guide: Contents (icon + word) on the left, one big Start button filling the rest
CSS409 = """<style id="cover-bar-409">
#app #cover.screen .bnav{display:flex;align-items:center;gap:10px;padding-left:14px;padding-right:14px}
#app #cover.screen .bnav .cv-noback{display:none}
#app #cover.screen .bnav .menu-btn{flex:0 0 auto;min-width:92px}
.app{min-height:100vh;min-height:100dvh} /* 4.12: visible height, not the height with Safari's bars hidden */
/* 4.15: the page never scrolls – Safari hides its bars (and hazes the top) only when the whole page scrolls; each screen's panel scrolls instead */
html.jsnav,html.jsnav body{height:100%;overflow:hidden;overscroll-behavior:none}
html.jsnav #app.app{position:fixed;top:0;bottom:0;left:0;right:0;margin:0 auto;min-height:0}
html.jsnav #app .stage,html.jsnav #app .stage>.screen.on{min-height:0}
html.jsnav #app .stage>.screen.on>.scroll{min-height:0;overflow-y:auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch}
/* 4.16: the panel's height is now fixed, so stop it squashing what is inside (the title box shrank on short screens and its progress bars slid out of the top); everything keeps its 4.14 size and the panel scrolls instead */
html.jsnav #app .stage>.screen.on>.scroll>*{flex-shrink:0}
#app #cover.screen .bnav .menu-btn .count{display:none}
#app #cover.screen .bnav .nav-start{flex:1 1 auto;min-height:54px;font-size:19px;gap:8px;justify-content:center;padding:10px 16px}
@media (max-height:600px){#app #cover.screen .bnav .nav-start{min-height:48px}}
</style>
"""
k = s.index('</head>'); s = s[:k] + CSS409 + s[k:]

# 4.15: the reply nudge scrolls the screen's panel, not the page
old_js = "if(low>navTop-6) window.scrollBy({top:low-navTop+10, behavior: sc ? 'auto' : 'smooth'});"
assert s.count(old_js) == 1
s = s.replace(old_js, "if(low>navTop-6){ var bx=on.querySelector(':scope > .scroll'); (bx && bx.scrollHeight>bx.clientHeight ? bx : window).scrollBy({top:low-navTop+10, behavior: sc ? 'auto' : 'smooth'}); }")

# 4.15: the sizing code measured how far the whole page overflowed; the page is now fixed, so count the open screen's panel overflow too
n_se = s.count('se.scrollHeight'); assert n_se >= 5, n_se
s = s.replace('se.scrollHeight', '__docH()')
helper = ('<script>/* 4.15: page height as it would be if the page scrolled: the page plus whatever the open screen\'s panel holds below its edge */'
          'window.__docH=function(){var d=document,se=d.scrollingElement||d.documentElement,on=d.querySelector(".stage>.screen.on"),'
          'sc=on&&on.querySelector(":scope > .scroll");return se.scrollHeight+(sc?Math.max(0,sc.scrollHeight-sc.clientHeight):0);};</script>\n')
k0 = s.index('<meta charset="utf-8"/>') + len('<meta charset="utf-8"/>')
s = s[:k0] + '\n' + helper + s[k0:]
k = s.rindex('</body>')
data = ''
if EMBED:
    m = {}
    for n in CUES:
        for ext in ('.mp4', '.jpg'): m[n + ext] = base64.b64encode(open(os.path.join(ROOT, 'clips', n + ext), 'rb').read()).decode()
    data = '<script type="application/json" id="gp-data">' + json.dumps(m) + '</script>\n'
s = s[:k] + data + JS + s[k:]
assert not re.search(r'href="#(step-(1|4|6|9|11|13|14)|inst-5|inst-7)"', s)
open(dst, 'w', encoding='utf-8').write(s); print('written', dst, len(s), 'pages', len(secs), 'contents', T, {g: len(l) for g, l in groups.items()})
