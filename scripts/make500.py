"""Guide 5.00 (from 4.16): the new design, step 1 of 7 – Foundation (handover/early-years-v17, HANDOVER.md section 7 "4.17").
David (8 Dec 2026): the new design is "version 5"; build it one step at a time, starting with the Foundation.

What 5.00 changes, on all 68 pages:
 - the pale "ice" background on the app frame (light and Dark Mode, tokens from styles/tokens.css);
 - a new glass title box of fixed size, OUTSIDE the scrolling panel, so it never moves: stage label, count pill,
   tile, title (h1, keeps tabindex="-1" and 4.16's hidden "Step N of M:" words), progress bars on sequences.
   Words, tiles and bars come from each page's reference page (reference/pages/NN-id.html). The video pages
   keep 4.16's eight Signing in steps until the Stage 2 version (titles, "Step N of 8", bars 2 · 3 · 3);
 - the button panel restyled as glass on the same markup (nav.bnav, .nav-back, .menu-btn, .nav-next ...);
   Next always looks like Next (never greyed); a hidden button keeps its space (Contents on Contents, Next on Search);
 - the size tiers (base, T1, T2, T3) from FRAME.md / components.css, so the frame sits at the pixels in FRAME.md 3;
 - Montserrat 700–800 embedded for the title box (no request to another website).
What does not change: every page body (4.16's own look until its version), ids, links, inputs, scripts, the cover's
top (its panel is restyled), the 4.15 fixed frame. The old title boxes (.pbox / .tp-card) and the .strip line are removed.

usage: py scripts/make500.py releases/GM_Early_Years_App_iPhone_v4.16.html releases/GM_Early_Years_App_iPhone_v5.00.html"""
import re, sys, os, base64, html
src, dst = sys.argv[1], sys.argv[2]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HO = os.path.join(ROOT, 'handover', 'early-years-v17')
s = open(src, encoding='utf-8').read()

def rep(x, y, n=1):
    global s
    assert s.count(x) == n, (x[:90], s.count(x)); s = s.replace(x, y)

def b64(path):
    return base64.b64encode(open(os.path.join(HO, path), 'rb').read()).decode()

def take_div(t, start):
    """the balanced <div ...>...</div> that starts at index start of t"""
    assert t.startswith('<div', start), t[start:start + 40]
    depth, i = 0, start
    for m in re.finditer(r'<div\b|</div>', t[start:]):
        depth += 1 if m.group(0) == '<div' else -1
        if depth == 0:
            return start, start + m.end()
    raise AssertionError('unbalanced div')

# ---------------------------------------------------------------- versions
rep('content="Version 4.16. A screen-by-screen', 'content="Version 5.00. A screen-by-screen')
rep('>4.16 (iPhone edition)<', '>5.00 (iPhone edition)<')
rep('<span class="cv-ver">Version 4.16</span>', '<span class="cv-ver">Version 5.00</span>')
rep('<div class="rr"><span class="rv">4.16</span>',
    '<div class="rr"><span class="rv">5.00</span><span class="rd">8 Dec 2026</span><p>New design, step 1: a new title box and buttons on every page, in light and Dark Mode</p></div>\n'
    '<div class="rr"><span class="rv">4.16</span>')

# ---------------------------------------------------------------- title box data
ICON = {  # the prototypes' tile icons (reference/prototype*/index.html)
 'LINK': '<path d="M9.5 14.5l5-5"/><path d="M11 6.5l1.6-1.6a4.2 4.2 0 0 1 6 6L17 12.5"/><path d="M13 17.5l-1.6 1.6a4.2 4.2 0 0 1-6-6L7 11.5"/>',
 'SIGNIN': '<path d="M10 17l5-5-5-5M15 12H3M14 3h5a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-5"/>',
 'KEYI': '<rect x="4" y="10.5" width="16" height="10" rx="2.5"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3"/><path d="M12 14.5v2.5"/>',
 'CODEI': '<rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M9 7h.01M12 7h.01M15 7h.01M9 10.5h.01M12 10.5h.01M15 10.5h.01"/><path d="M10.5 18h3"/>',
 'TRUSTI': '<path d="M12 3l7 3v5.5c0 4.4-3 8.2-7 9.5-4-1.3-7-5.1-7-9.5V6z"/><path d="M8.8 12.2l2.3 2.3 4.3-4.6"/>',
 'APPKEY': '<circle cx="8" cy="15" r="4.5"/><path d="M11.2 11.8L20 3M16.5 6.5l2.5 2.5M14 9l2 2"/>',
 'DONEI': '<circle cx="12" cy="12" r="9"/><path d="M8 12.3l2.7 2.7L16.2 9.3"/>',
 'DL': '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
 'PHONE': '<rect x="6" y="2.5" width="12" height="19" rx="2.5"/><path d="M10 6h4M12 10v5M9.5 12.5L12 15l2.5-2.5"/>'}
def svg(name):
    return ('<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" '
            'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">' + ICON[name] + '</svg>')

# The video pages: 4.16 still has 8 Signing in steps (the Stage 2 version makes them 6), so keep 4.16's titles and count.
G8 = [2, 3, 3]   # 4.16's parts: Get started 2, NHS login 3, GM Early Years App 3
VIDEO = {
 's3':      ('Stage 2 of 3 · How to sign in', '8 steps', 'PHONE', 'Signing in to the<br>GM Early Years App', None, G8, -1),
 'step-2':  ('Stage 2 · Get started', 'Step 1 of 8', 'LINK', 'Open your Activation Link', None, G8, 0),
 'step-3':  ('Stage 2 · Get started', 'Step 2 of 8', 'SIGNIN', 'Continue to NHS login', None, G8, 1),
 'step-5':  ('Stage 2 · NHS login', 'Step 3 of 8', 'KEYI', 'Enter your email and password', None, G8, 2),
 'step-7':  ('Stage 2 · NHS login', 'Step 4 of 8', 'CODEI', 'Enter the security code', None, G8, 3),
 'step-8':  ('Stage 2 · NHS login', 'Step 5 of 8', 'TRUSTI', 'Trust this device', None, G8, 4),
 'step-10': ('Stage 2 · GM Early Years App', 'Step 6 of 8', 'APPKEY', 'Get your App code', None, G8, 5),
 'step-12': ('Stage 2 · GM Early Years App', 'Step 7 of 8', 'APPKEY', 'Enter your App code', None, G8, 6),
 'step-15': ('Stage 2 · GM Early Years App', 'Step 8 of 8', 'DONEI', 'You are signed in', None, G8, 7),
 'inst-1':  ('Installing the App', 'Step 1 of 4', 'DL', 'Open the App Store', None, [4], 0),
 'inst-3':  ('Installing the App', 'Step 2 of 4', 'DL', 'Search for the App', None, [4], 1),
 'inst-4':  ('Installing the App', 'Step 3 of 4', 'DL', 'Download the App', None, [4], 2),
 'inst-6':  ('Installing the App', 'Step 4 of 4', 'DL', 'Open the App', None, [4], 3)}

CHK = {'ts1', 'ts1b', 'ts2', 'ts3', 'ts4', 'ts5', 'tsum'}   # the Sign-in check script paints these bars (.chk-steps children)
SRCH = ('<a class="eyt-srch tap44" href="#search" aria-label="Search this guide"><svg aria-hidden="true" width="20" height="20" '
        'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
        '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg></a>')

def ref_header(pid):
    """stage, pill, tiles html, title html, bar classes, search? – from reference/pages/NN-<pid>.html"""
    d = os.path.join(HO, 'reference', 'pages')
    f = [x for x in os.listdir(d) if re.fullmatch(r'\d\d-' + re.escape(pid) + r'\.html', x)]
    assert len(f) == 1, pid
    t = open(os.path.join(d, f[0]), encoding='utf-8').read()
    h = re.search(r'<header class="tb">(.*?)</header>', t, re.S).group(1)
    st = re.search(r'<span class="st">(.*?)</span>', h).group(1)
    pill = re.search(r'<span class="pill">(.*?)</span>', h)
    r2 = re.search(r'<div class="r2"><span style="display:flex;gap:6px">(.*?)</span><h1>(.*?)</h1></div>', h, re.S)
    tiles, title = r2.group(1), r2.group(2)
    tiles = re.sub(r'<img src="\.\./\.\./images/nhs-mark-256\.png" alt="">', '<span class="eyt-nhsmark"></span>', tiles)
    tiles = re.sub(r'<img class="appi" src="\.\./\.\./images/app-icon\.png" alt="" style="[^"]*">', '<span class="eyt-appi"></span>', tiles)
    tiles = re.sub(r'class="t t42( (nhs|teal|green|amber|logo))?"', lambda m: 'class="eyt-t' + (' eyt-t--' + m.group(2) if m.group(2) else '') + '"', tiles)
    tiles = tiles.replace(' style="flex-shrink:0"', '')
    assert '<img' not in tiles and 'class="t ' not in tiles, (pid, tiles[:200])
    prog = re.search(r'<div class="prog"[^>]*>(.*?)</div>', h, re.S)
    bars = re.findall(r'<span class="([^"]*)"></span>', prog.group(1)) if prog else None
    return st, (pill.group(1) if pill else None), tiles, title, bars, '<span class="srch"' in h

def bars_html(groups, cur, chk):
    k, out = 0, []
    for g in groups:
        cells = []
        for _ in range(g):
            c = 'd' if (cur >= 0 and k < cur) else 'c' if k == cur else ''
            cells.append('<span class="%s"></span>' % c); k += 1
        out.append(cells)
    if len(groups) == 1:
        return '<div class="eyt-prog%s" aria-hidden="true" style="--n:%d">%s</div>' % (' chk-steps' if chk else '', groups[0], ''.join(out[0]))
    return '<div class="eyt-prog eyt-prog--g" aria-hidden="true">' + ''.join(
        '<span class="eyt-g" style="--n:%d">%s</span>' % (g, ''.join(c)) for g, c in zip(groups, out)) + '</div>'

def header(pid, old_h2):
    m = re.match(r'<h2([^>]*)>(.*?)</h2>$', old_h2, re.S); assert m, (pid, old_h2[:80])
    hid = re.search(r'\bid="([^"]+)"', m.group(1))
    vh = re.match(r'(<span class="vh">[^<]*</span>)', m.group(2))
    if pid in VIDEO:
        st, pill, icon, title, _, groups, cur = VIDEO[pid]
        tiles = '<span class="eyt-t">' + svg(icon) + '</span>'
        prog = bars_html(groups, cur, False)
        srch = False
    else:
        st, pill, tiles, title, bars, srch = ref_header(pid)
        if bars is None: prog = ''
        else:
            n = len(bars)   # current bar; tsum: all done; inst start page: all empty (a preview)
            cur = bars.index('c') if 'c' in bars else n if all(x == 'd' for x in bars) else -1
            prog = bars_html([n], cur, pid in CHK)
            assert [x or '' for x in re.findall(r'<span class="([^"]*)">', prog)] == bars, (pid, bars)
    h1 = '<h1 class="eyt-h" tabindex="-1"%s>%s%s</h1>' % (' id="%s"' % hid.group(1) if hid else '', vh.group(1) if vh else '', title)
    return ('<header class="eyt">'
            '<div class="eyt-r1"><span class="eyt-st">%s</span>%s</div>' % (st, '<span class="eyt-pill">%s</span>' % pill if pill else '') +
            '<div class="eyt-r2"><span class="eyt-tiles" aria-hidden="true">%s</span>%s</div>' % (tiles, h1) +
            prog + (SRCH if srch else '') + '</header>\n')

# ---------------------------------------------------------------- every page: new title box above the panel, old one out
count = 0
for m in list(re.finditer(r'<section class="screen[^"]*" id="([^"]+)"[^>]*>\n', s)):
    pass
pids = re.findall(r'<section class="screen[^"]*" id="([^"]+)"', s)
assert len(pids) == 68, len(pids)
for pid in pids:
    if pid == 'cover': continue          # the cover has its own top (template A, rebuilt with its page)
    m = re.search(r'<section class="screen[^"]*" id="%s".*?</section>\n' % re.escape(pid), s, re.S); assert m, pid
    t = m.group(0)
    sc = t.index('<div class="scroll">\n'); body0 = sc + len('<div class="scroll">\n')
    tb = re.compile(r'<div class="(pbox[^"]*|tp-card)"').match(t, body0)
    assert tb, (pid, t[body0:body0 + 80])
    a, b = take_div(t, body0)
    old = t[a:b]
    h2s = re.findall(r'<h2[^>]*>.*?</h2>', old, re.S); assert len(h2s) == 1, (pid, len(h2s))
    # nothing a script or a person needs may go with the old title box
    assert '<input' not in old and '<form' not in old, pid
    ids = re.findall(r'\bid="([^"]+)"', old)
    assert all(i.startswith('ts-q') for i in ids), (pid, ids)
    if pid != 'contents': assert '<a ' not in old, pid
    rest = t[b:]
    rest = rest.lstrip('\n')
    st = re.compile(r'<div class="strip" aria-hidden="true">').match(rest)
    assert st, (pid, rest[:80])
    sa, sb = take_div(rest, 0)
    rest = rest[sb:].lstrip('\n')
    new = t[:sc] + header(pid, h2s[0]) + t[sc:body0] + rest
    s = s[:m.start()] + new + s[m.end():]; count += 1
assert count == 67, count
assert s.count('<header class="eyt">') == 67

# ---------------------------------------------------------------- CSS: Montserrat and the new frame, one layer, last
FONT = ("@font-face{font-family:'Montserrat';font-style:normal;font-weight:700 800;font-display:swap;"
        "src:url(data:font/woff2;base64," + b64('fonts/Montserrat-700-800-latin.woff2') + ") format('woff2')}\n")
NHS = 'data:image/png;base64,' + b64('images/nhs-mark-256.png')
APP = 'data:image/png;base64,' + b64('images/app-icon.png')
P = '#app#app#app'            # three ids: wins over every older rule aimed at the same parts
SCR = P + ' .stage>.screen'
CSS = r"""
/* ===== 5.00 new design, step 1: Foundation (handover/early-years-v17). Tokens: styles/tokens.css; frame: FRAME.md; one layer, last. ===== */
:root{--c-bg-1:#E6F3FA;--c-bg-2:#F5FAFD;--c-bg-3:#EAF4FA;--c-glow-1:rgba(150,212,236,.7);--c-glow-2:rgba(246,196,214,.5);--c-glow-3:rgba(176,224,242,.85);
 --rgb-surface:255,255,255;--rgb-hl:255,255,255;--rgb-edge:255,255,255;--c-surface-solid:#FFFFFF;--c-sunk:#EEF4F8;--c-sunk-2:#E7F1F6;--c-tint-app:#FBE7EE;--c-tint-nhs:#E7F0FA;--c-glass-solid:#F3F8FB;
 --rgb-line:15,42,61;--rgb-shadow:15,42,61;--c-ink:#0F2A3D;--c-text:#1B2B36;--c-text-2:#3D4D59;--c-text-3:#5B6B78;--c-chev:#7A8A96;--c-label:#2D5161;
 --c-accent:#0E6185;--rgb-accent:14,97,133;--c-btn-top:#1A86AB;--c-btn-bottom:#0E6185;--c-on-accent:#FFFFFF;
 --c-app-ink:#A3124F;--c-app-ink-2:#9A0F44;--c-app-current:#B8124A;--rgb-app-line:184,18,74;--c-nhs-ink:#004A93;--rgb-nhs-line:0,94,184;--c-teal-ink:#0F6670;
 --c-green-ink:#1E7A46;--rgb-green-line:30,122,70;--c-amber-ink:#6B4400;--c-amber-icon:#8A5A00;--rgb-amber-line:160,105,0;--c-error:#B3261E;--c-note-bg:#FFF6DB;--c-good-bg:#E6F5EC;
 --glass-blur:blur(24px) saturate(180%);--ey-head:'Montserrat',system-ui,sans-serif;--ey-body:'Source Sans 3',system-ui,sans-serif;
 --dur-fast:.2s;--dur-card:.35s;--dur-in:.45s;--delay-in:.5s;--dur-dim:.6s;--ease:ease;--ease-dim:ease-in-out;
 --ey-ice:radial-gradient(circle at 8% 18%,var(--c-glow-1),transparent 40%),radial-gradient(circle at 96% 46%,var(--c-glow-2),transparent 36%),radial-gradient(circle at 18% 96%,var(--c-glow-3),transparent 44%),linear-gradient(175deg,var(--c-bg-1) 0%,var(--c-bg-2) 55%,var(--c-bg-3) 100%)}
@media (prefers-color-scheme:dark){:root{--c-bg-1:#0B1A24;--c-bg-2:#0F2230;--c-bg-3:#0C1C27;--c-glow-1:rgba(26,134,171,.30);--c-glow-2:rgba(184,18,74,.16);--c-glow-3:rgba(26,134,171,.22);
 --rgb-surface:21,42,55;--rgb-hl:52,82,100;--rgb-edge:62,98,118;--c-surface-solid:#1A3240;--c-sunk:#0F212C;--c-sunk-2:#122634;--c-tint-app:#3A1828;--c-tint-nhs:#12263A;--c-glass-solid:#183040;
 --rgb-line:200,225,240;--rgb-shadow:0,0,0;--c-ink:#F2F7FA;--c-text:#DCE7EE;--c-text-2:#AEBFCA;--c-text-3:#8EA1AE;--c-chev:#8297A4;--c-label:#9CC3D3;
 --c-accent:#6CC4E6;--rgb-accent:108,196,230;--c-app-ink:#FF8DB8;--c-app-ink-2:#FF9FC3;--c-app-current:#FF5C99;--rgb-app-line:255,120,170;--c-nhs-ink:#8CC2F5;--rgb-nhs-line:120,180,240;--c-teal-ink:#6FD3DD;
 --c-green-ink:#6CD69A;--rgb-green-line:108,214,154;--c-amber-ink:#FFD98A;--c-amber-icon:#FFC24D;--rgb-amber-line:255,201,51;--c-error:#FF8A80;--c-note-bg:#3A2F12;--c-good-bg:#11301F}}

/* background: ice on the app frame; the pages are see-through; wider screens get the gradient at the sides */
html>body{background:linear-gradient(175deg,var(--c-bg-1),var(--c-bg-2) 55%,var(--c-bg-3))}
P.app{background:var(--ey-ice);box-shadow:none}
SCR{background:transparent}

/* ---- title box (COMPONENTS.md 1; FRAME.md 3.1) ---- */
SCR>header.eyt{position:relative;z-index:3;flex:0 0 auto;box-sizing:border-box;height:118px;margin:12px 12px 0;padding:14px 18px 0;border-radius:26px;display:flex;flex-direction:column;gap:8px;
 background:linear-gradient(135deg,rgba(var(--rgb-surface),.80),rgba(var(--rgb-surface),.46));border:1px solid rgba(var(--rgb-edge),.92);
 box-shadow:0 14px 36px rgba(var(--rgb-shadow),.11),inset 0 1px 0 rgb(var(--rgb-hl)),inset 0 -1px 0 rgba(var(--rgb-accent),.06);
 -webkit-backdrop-filter:var(--glass-blur);backdrop-filter:var(--glass-blur);color:var(--c-ink);font-family:var(--ey-body);text-align:left}
SCR>header.eyt .eyt-r1{height:24px;display:flex;align-items:center;justify-content:space-between;gap:12px;margin:0}
SCR>header.eyt .eyt-st{font-size:15px;line-height:1.2;font-weight:700;color:var(--c-app-ink);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;letter-spacing:0;text-transform:none}
SCR>header.eyt .eyt-pill{padding:3px 11px;border-radius:999px;background:rgba(var(--rgb-surface),.8);border:1px solid rgba(var(--rgb-accent),.22);font-size:14px;line-height:1.2;font-weight:700;color:var(--c-ink);white-space:nowrap}
SCR>header.eyt .eyt-r2{height:50px;display:flex;align-items:center;gap:12px}
SCR>header.eyt .eyt-tiles{display:flex;gap:6px;flex-shrink:0}
SCR>header.eyt h1.eyt-h{margin:0;padding:0;font-family:var(--ey-head);font-weight:800;font-size:21px;line-height:1.15;letter-spacing:-.01em;color:var(--c-ink);text-wrap:wrap;
 display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;outline:none;text-transform:none;text-align:left}
SCR>header.eyt .eyt-t{width:42px;height:42px;border-radius:13px;display:flex;align-items:center;justify-content:center;flex-shrink:0;box-sizing:border-box;border:1px solid transparent;
 background:linear-gradient(160deg,#CC2A63,#A3124F);box-shadow:0 3px 8px rgba(184,18,74,.28),inset 0 1px 0 rgba(255,255,255,.28)}
SCR>header.eyt .eyt-t svg{width:24px;height:24px;display:block}
SCR>header.eyt .eyt-t--nhs{background:linear-gradient(160deg,#1F7BD6,#005EB8);box-shadow:0 3px 8px rgba(0,94,184,.28),inset 0 1px 0 rgba(255,255,255,.28)}
SCR>header.eyt .eyt-t--teal{background:linear-gradient(160deg,#47707F,#2D5161);box-shadow:0 3px 8px rgba(45,81,97,.28),inset 0 1px 0 rgba(255,255,255,.28)}
SCR>header.eyt .eyt-t--green{background:linear-gradient(160deg,#2C9A5C,#1E7A46);box-shadow:0 3px 8px rgba(30,122,70,.28),inset 0 1px 0 rgba(255,255,255,.28)}
SCR>header.eyt .eyt-t--amber{background:linear-gradient(160deg,#FFC933,#F5B000);box-shadow:0 3px 8px rgba(160,105,0,.25)}
SCR>header.eyt .eyt-t--logo{background:#fff;border:1px solid rgba(0,94,184,.22);box-shadow:0 2px 6px rgba(var(--rgb-shadow),.10)}
SCR>header.eyt .eyt-nhsmark{display:block;width:32px;height:13px;background:url(NHSMARK) center/contain no-repeat}
SCR>header.eyt .eyt-appi{display:block;flex-shrink:0;width:42px;height:42px;border-radius:12px;background:url(APPICON) center/cover no-repeat;box-shadow:0 2px 6px rgba(var(--rgb-shadow),.15)}
SCR>header.eyt .eyt-prog{position:absolute;left:18px;right:18px;bottom:11px;display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:5px;align-items:center;margin:0;padding:0;height:auto}
SCR>header.eyt .eyt-prog--g{display:flex;gap:12px}
SCR>header.eyt .eyt-g{flex:var(--n) 1 0;display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:5px;align-items:center}
SCR>header.eyt .eyt-prog span:not(.eyt-g){display:block;height:5px;width:auto;margin:0;border:0;border-radius:3px;background:rgba(var(--rgb-accent),.16);box-shadow:none;transform:none;font-size:0;color:transparent}
SCR>header.eyt .eyt-prog span.d,SCR>header.eyt .eyt-prog span.bad{background:var(--c-accent)}
SCR>header.eyt .eyt-prog span.c{height:7px;border-radius:4px;background:var(--c-app-current);box-shadow:0 0 0 3px rgba(184,18,74,.15)}
SCR>header.eyt .eyt-srch{position:absolute;top:12px;right:14px;width:40px;height:40px;border-radius:20px;display:grid;place-items:center;background:rgba(var(--rgb-accent),.1);color:var(--c-accent)}
.tap44{position:relative}
.tap44::after{content:"";position:absolute;left:50%;top:50%;width:max(100%,44px);height:max(100%,44px);transform:translate(-50%,-50%)}

/* ---- button panel (COMPONENTS.md 2; FRAME.md 3.2) – on 4.16's markup ---- */
SCR>nav.bnav{position:relative;z-index:3;flex:0 0 auto;box-sizing:border-box;display:flex;align-items:center;gap:8px;margin:12px;padding:10px 12px 12px;border-radius:24px;
 background:rgba(var(--rgb-surface),.6);border:1px solid rgba(var(--rgb-edge),.9);box-shadow:0 10px 30px rgba(var(--rgb-shadow),.08),inset 0 1px 0 rgba(var(--rgb-hl),.95);
 -webkit-backdrop-filter:var(--glass-blur);backdrop-filter:var(--glass-blur);grid-template-columns:none}
SCR>nav.bnav .nav-btn{flex:1 1 50%;min-width:0;box-sizing:border-box;height:54px;min-height:0;margin:0;padding:0 8px;border-radius:14px;gap:8px;align-items:center;justify-content:center;
 font-family:var(--ey-body);font-weight:700;font-size:17px;line-height:1;letter-spacing:0;text-decoration:none;opacity:1;transition:background-color var(--dur-fast) var(--ease),opacity var(--dur-fast) var(--ease)}
SCR>nav.bnav .nav-btn svg{width:20px;height:20px;flex-shrink:0}
SCR>nav.bnav .nav-back{border:1.5px solid rgba(var(--rgb-accent),.45);background:rgba(var(--rgb-surface),.65);color:var(--c-accent);box-shadow:inset 0 1px 0 rgb(var(--rgb-hl))}
SCR>nav.bnav .nav-back span,SCR>nav.bnav .nav-back svg{color:var(--c-accent)}
SCR>nav.bnav .nav-next{border:0!important;background:linear-gradient(180deg,#1A86AB,#0E6185)!important;color:#fff!important;font-size:18px;
 box-shadow:0 8px 20px rgba(var(--rgb-accent),.3),inset 0 1px 0 rgba(255,255,255,.35)!important}
SCR>nav.bnav .nav-next span,SCR>nav.bnav .nav-next svg{color:#fff!important}
SCR>nav.bnav .menu-btn{flex:0 0 70px;width:70px;box-sizing:border-box;height:54px;min-height:0;margin:0;padding:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;
 background:none;border:0;box-shadow:none;color:var(--c-accent);font-family:var(--ey-body);font-weight:700;font-size:13px;line-height:1;text-decoration:none}
SCR>nav.bnav .menu-btn svg{width:22px;height:22px}
SCR>nav.bnav .menu-btn .ml{font-size:13px;font-weight:700;line-height:1;color:var(--c-accent)}
SCR>nav.bnav .menu-btn .count{display:none}
/* video pages: the player's script leaves 16 px above the panel's top edge, so padding below + panel margin must not pass 16 */
SCR.gp-screen>.scroll{padding-bottom:4px}
@media (max-height:690px){SCR.gp-screen>.scroll{padding-bottom:8px}}
@media (max-height:600px){SCR.gp-screen>.scroll{padding-bottom:10px}}
/* Contents (body unchanged until its own version): when short of room, the three welcome tiles go first; rows shrink, never grow */
SCR#contents.tight .toc-tiles{display:none!important}
@media (max-height:600px){SCR#contents.tight .toc-row{min-height:36px!important;padding-top:2px!important;padding-bottom:2px!important}}
/* Sign-in check overview (template E squeeze): "Who should answer" hides at tier 1 and below; tighter gaps when short of room */
@media (max-height:749px), (max-width:380px) and (max-height:800px){SCR#ts .tsp-who{display:none!important}}
SCR#ts.tight .tsp-lead{margin-bottom:8px!important}SCR#ts.tight .tsp-gh{margin-top:6px!important}
SCR#ts.tighter .tsp-who{display:none!important}
/* NHS login help list: lead line hides at tier 3 (FRAME.md 4, .fo); help topics: boxes closer when short of room at tier 3 */
@media (max-height:600px){SCR#s4-nhs .info-lead{display:none!important}
 SCR[id^="s4-"].tight .abc{margin-bottom:4px!important}SCR[id^="s4-"].tight .abc-row{margin-bottom:2px!important}SCR[id^="s4-"].tight .stuck{padding-top:1px!important;padding-bottom:1px!important}}
SCR>nav.bnav>.nx{flex:1 1 50%;min-width:0;display:grid;align-items:center}
SCR>nav.bnav>.nx>.nav-btn{grid-area:1/1;width:100%}
SCR>nav.bnav .off:not(.go-wait){visibility:hidden}
SCR>nav.bnav .nav-next.go-wait{pointer-events:auto}
SCR>nav.bnav .nav-back:active{background:rgba(var(--rgb-accent),.12);transform:scale(.98)}
SCR>nav.bnav .nav-next:active{background:linear-gradient(180deg,#0E6185,#0B4F6C)!important;box-shadow:0 3px 8px rgba(var(--rgb-accent),.25)!important;transform:scale(.98)}
SCR>nav.bnav .menu-btn:active{opacity:.65}
SCR>nav.bnav a:focus-visible,SCR>nav.bnav label:focus-visible,SCR>header.eyt a:focus-visible{outline:3px solid var(--c-accent);outline-offset:3px}
/* cover: Contents (outlined, icon and word side by side) | Start */
P #cover.screen>nav.bnav .menu-btn{flex:1 1 50%;width:auto;min-width:0;flex-direction:row;gap:8px;border:1.5px solid rgba(var(--rgb-accent),.45);background:rgba(var(--rgb-surface),.65);border-radius:14px;font-size:17px}
P #cover.screen>nav.bnav .menu-btn .ml{font-size:17px}
P #cover.screen>nav.bnav .nav-start{flex:1 1 50%;min-height:0;font-size:17px;padding:0 8px}

/* glass: solid where blur is not there, or with Reduce Transparency / Increase Contrast */
@supports not ((backdrop-filter:blur(1px)) or (-webkit-backdrop-filter:blur(1px))){SCR>header.eyt,SCR>nav.bnav{background:var(--c-glass-solid)}}
@media (prefers-reduced-transparency:reduce){SCR>header.eyt,SCR>nav.bnav{background:var(--c-glass-solid)!important;-webkit-backdrop-filter:none;backdrop-filter:none}}
@media (prefers-contrast:more){SCR>header.eyt,SCR>nav.bnav{background:var(--c-glass-solid)!important;border-color:rgba(var(--rgb-line),.45)!important}}
@media (prefers-reduced-motion:reduce){SCR>nav.bnav .nav-btn:active{transform:none}}

/* ---- size tiers (FRAME.md 2): one set of values per height, the same on every page ---- */
@media (max-height:749px), (max-width:380px) and (max-height:800px){
 SCR>header.eyt{height:106px;padding:12px 16px 0;gap:6px}
 SCR>header.eyt .eyt-r2{height:46px}SCR>header.eyt h1.eyt-h{font-size:20px}
 SCR>header.eyt .eyt-t{width:40px;height:40px;border-radius:12px}SCR>header.eyt .eyt-appi{width:40px;height:40px}
 SCR>header.eyt .eyt-prog{bottom:9px}
 SCR>nav.bnav{padding:8px 12px 10px}
 SCR>nav.bnav .nav-btn,SCR>nav.bnav .menu-btn{height:50px}
}
@media (max-height:690px){
 SCR>header.eyt{height:94px;padding:10px 16px 0;gap:4px;border-radius:22px}
 SCR>header.eyt .eyt-r1{height:20px}SCR>header.eyt .eyt-st{font-size:14px}SCR>header.eyt .eyt-pill{font-size:13px;padding:2px 9px}
 SCR>header.eyt .eyt-r2{height:42px;gap:10px}SCR>header.eyt h1.eyt-h{font-size:18.5px}
 SCR>header.eyt .eyt-t{width:36px;height:36px;border-radius:11px}SCR>header.eyt .eyt-t svg{width:21px;height:21px}SCR>header.eyt .eyt-nhsmark{width:28px;height:11.4px}
 SCR>header.eyt .eyt-appi{width:36px;height:36px;border-radius:10px}
 SCR>header.eyt .eyt-prog{bottom:8px}
 SCR>nav.bnav{margin:8px 12px 10px;padding:8px 10px 8px;border-radius:20px}
 SCR>nav.bnav .nav-btn,SCR>nav.bnav .menu-btn{height:46px}SCR>nav.bnav .nav-next{font-size:17px}
}
@media (max-height:600px){
 SCR>header.eyt{height:84px;margin-top:8px;padding:8px 14px 0;gap:2px}
 SCR>header.eyt .eyt-r1{height:18px}SCR>header.eyt .eyt-st{font-size:13px}SCR>header.eyt .eyt-pill{font-size:12.5px;padding:1px 8px}
 SCR>header.eyt .eyt-r2{height:42px}SCR>header.eyt h1.eyt-h{font-size:17.5px}
 SCR>header.eyt .eyt-t{width:32px;height:32px;border-radius:10px}SCR>header.eyt .eyt-t svg{width:19px;height:19px}SCR>header.eyt .eyt-nhsmark{width:25px;height:10.2px}
 SCR>header.eyt .eyt-appi{width:32px;height:32px;border-radius:9px}
 SCR>header.eyt .eyt-prog{bottom:7px}SCR>header.eyt .eyt-prog span:not(.eyt-g){height:4px}SCR>header.eyt .eyt-prog span.c{height:5px}
 SCR>nav.bnav{margin:6px 10px 8px;padding:6px 8px 6px}
 SCR>nav.bnav .nav-btn,SCR>nav.bnav .menu-btn{height:44px}
}
/* Home Screen app on iPhones with a Home indicator (html.home-ind, as 4.16): 21 px more below the panel */
html.home-ind SCR>nav.bnav{margin-bottom:33px;padding-bottom:12px!important}
@media (max-height:749px), (max-width:380px) and (max-height:800px){html.home-ind SCR>nav.bnav{padding-bottom:10px!important}}
@media (max-height:690px){html.home-ind SCR>nav.bnav{margin-bottom:31px;padding-bottom:8px!important}}
@media (max-height:600px){html.home-ind SCR>nav.bnav{padding-bottom:6px!important}}
""".replace('SCR', SCR).replace('P.app', P + '.app').replace('P #cover', P + ' #cover').replace('NHSMARK', NHS).replace('APPICON', APP)

i = s.rindex('</style>')
s = s[:i] + FONT + CSS + s[i:]

open(dst, 'w', encoding='utf-8', newline='\n').write(s)
print('ok', dst, len(s), 'title boxes', count)
