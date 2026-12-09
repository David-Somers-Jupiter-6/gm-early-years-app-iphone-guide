"""Guide 5.01 (from 5.00): the new design on every page (handover/early-years-v17), in one version.
David (9 Dec 2026): "Create version 5.01 using the latest designs and use the latest videos for the how to sign in.
Wherever possible, use high definition images and icons. Make it look as good as it can. Save this as the trial version."

5.00 put the new title box and button panel on every page. 5.01 rebuilds every page BODY from the handover's
reference pages (reference/pages/NN-id.html and states/), keeping the plumbing (BUILD-NOTES.md Part 1):
 - every page id, data-* attribute, input, name, link target and script hook stays;
 - static pages: the reference page's <main> becomes the page's .scroll content; every tappable part of the
   reference (rows, buttons, chips, "?" buttons, text links) becomes a real link with the target the page's 5.00 link had
   (matched by its words; checked: no 5.00 link is lost);
 - the six questions, the results, the team finder, search, the picture pages and Add to Home Screen keep their
   working parts (inputs, ids, classes the scripts use) inside the new layout;
 - Stage 2 (Signing in) becomes the six-step video section with the new player and the new clips (g-sign2-1..6);
   step-8 and step-12 retire (#step-8 -> #step-7, #step-12 -> #step-10). Installing the App uses the same player.
 - the hint line above the buttons, where the reference page has one (base and tier 1 only; the buttons never move).

usage: python3 scripts/make501.py releases/GM_Early_Years_App_iPhone_v5.00.html releases/GM_Early_Years_App_iPhone_v5.01.html"""
import re, sys, os, base64, html, json, io
src, dst = sys.argv[1], sys.argv[2]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HO = os.path.join(ROOT, 'handover', 'early-years-v17')
REF = os.path.join(HO, 'reference', 'pages')
s = open(src, encoding='utf-8').read()
V = '5.01'

def rep(x, y, n=1):
    global s
    assert s.count(x) == n, (x[:90], s.count(x)); s = s.replace(x, y)

def b64(path):
    return base64.b64encode(open(os.path.join(HO, path), 'rb').read()).decode()

def take(t, start, tag='div'):
    """the balanced <tag ...>...</tag> that starts at index start of t -> (start, end)"""
    assert t.startswith('<' + tag, start), t[start:start + 60]
    depth = 0
    for m in re.finditer(r'<%s\b|</%s>' % (tag, tag), t[start:]):
        depth += 1 if m.group(0) != '</%s>' % tag else -1
        if depth == 0:
            return start, start + m.end()
    raise AssertionError('unbalanced ' + tag)

def txt(x):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()

# ---------------------------------------------------------------- pages
def sec_span(pid):
    m = re.search(r'<section class="screen[^"]*" id="%s"[^>]*>\n.*?</section>\n' % re.escape(pid), s, re.S)
    assert m, pid
    return m.start(), m.end()
def get(pid):
    a, b = sec_span(pid); return s[a:b]
def put(pid, new):
    global s
    a, b = sec_span(pid); s = s[:a] + new + s[b:]

def scroll_parts(t):
    """(before, scroll_open_tag, inner, after) of a page's <div class="scroll">"""
    i = t.index('<div class="scroll')
    a, b = take(t, i)
    o = t.index('>', i) + 1
    return t[:i], t[i:o], t[o:b - 6], t[b:]

# ---------------------------------------------------------------- reference pages
def ref_file(pid, state=None):
    d = REF if state is None else os.path.join(REF, 'states')
    pat = r'\d\d-' + re.escape(pid) + (r'\.html' if state is None else '-' + re.escape(state) + r'\.html')
    f = [x for x in os.listdir(d) if re.fullmatch(pat, x)]
    assert len(f) == 1, (pid, state, f)
    return open(os.path.join(d, f[0]), encoding='utf-8').read()

def ref_main(pid, state=None):
    """(main attributes, main inner html, hint text or None) of a reference page"""
    r = ref_file(pid, state)
    m = re.search(r'<main([^>]*)>(.*?)</main>', r, re.S); assert m, pid
    hint = re.search(r'<p class="hint">.*?<span>(.*?)</span></p>', r, re.S)
    return m.group(1), m.group(2), (hint.group(1) if hint else None)

IMG_NHS = re.compile(r'<img src="(?:\.\./)+images/nhs-mark-256\.png" alt="">')
IMG_APP = re.compile(r'<img class="appi" src="(?:\.\./)+images/app-icon\.png" alt=""( style="[^"]*")?>')
def clean_ref(inner):
    inner = IMG_NHS.sub('<span class="v5-nhs" aria-hidden="true"></span>', inner)
    inner = IMG_APP.sub(lambda m: '<span class="v5-appi" aria-hidden="true"%s></span>' % (m.group(1) or ''), inner)
    inner = re.sub(r'<svg aria-hidden="true"', '<svg aria-hidden="true" focusable="false"', inner)
    return inner

# ---------------------------------------------------------------- turning the reference's tappable parts into links
CAND = re.compile(r'<(div|span|p|b) (?:class="(li[ "]|pbtn|sbtn|chip|tel|qmark|cbtn|exrow|st"|stuck")|(style="color:var\(--c-accent\)"))')
def words(x):
    return set(re.findall(r'[a-z0-9@.]+', x.lower().replace('’', "'"))) - {'the', 'a', 'to', 'your', 'of', 'and', 'or', 'in', 'on', 'for'}

def old_links(body):
    out = []
    for a in re.finditer(r'<a ([^>]*)>(.*?)</a>', body, re.S):
        attrs = a.group(1); href = re.search(r'href="([^"]+)"', attrs).group(1)
        extra = ' '.join(x for x in re.findall(r'\b(?:target|rel)="[^"]*"', attrs))
        out.append(dict(href=href, text=txt(a.group(2)), extra=extra, used=False))
    return out

def linkify(inner, links, pid, force=None):
    """replace each tappable element of the reference with <a href> taken from the page's 5.00 links"""
    force = force or {}
    res, pos = [], 0
    cands = []
    for m in CAND.finditer(inner):
        tag = m.group(1)
        if m.start() < pos: continue
        if tag == 'span' and m.group(2) == 'st"' and 'start-tiles' not in inner[max(0, m.start() - 3000):m.start()]: continue
        a, b = take(inner, m.start(), tag)
        if m.group(2) == 'stuck"' and 'sbtn' in inner[a:b]: continue
        cands.append((a, b, tag)); pos = b
    # also the Contents text links: <div class="tlinks"><span>Cover page</span>·...
    for m in re.finditer(r'<div class="tlinks">(.*?)</div>', inner, re.S):
        for sp in re.finditer(r'<span>(.*?)</span>', m.group(1)):
            a = m.start(1) + sp.start(); cands.append((a, a + len(sp.group(0)), 'span'))
    cands.sort()
    out, last = [], 0
    for a, b, tag in cands:
        el = inner[a:b]
        t = txt(el)
        href = extra = None
        dh = re.search(r'data-href="([^"]+)"', el[:200])
        if t in force:
            href = force[t]
        elif dh:
            href = dh.group(1)
        if href:
            for L in links:
                if L['href'] == href and not L['used']: L['used'] = True; extra = L['extra']; break
        else:
            best, bs = None, 0
            if '@' in t: best, bs = next((L for L in links if not L['used'] and L['href'].startswith('mailto:')), None), 1
            for L in ([] if best else links):
                if L['used']: continue
                w1, w2 = words(t), words(L['text'])
                sc = len(w1 & w2) / max(1, len(w1 | w2)) if w1 and w2 else 0
                if t and L['text'] and (t.lower() in L['text'].lower() or L['text'].lower() in t.lower()): sc += .5
                if sc > bs: best, bs = L, sc
            if best is None or bs < .2:
                best = next((L for L in links if not L['used'] and (L['text'] in ('', '?') or not words(L['text']) & words(t))), None)
                if best is None or t not in ('', '?'):
                    best = best if (best and t in ('', '?')) else None
            if best is None:
                continue          # not a link in 5.00 either (a picture of a button, for example)
            best['used'] = True; href, extra = best['href'], best['extra']
        if href.startswith('http') and 'target=' not in (extra or ''):
            extra = ((extra or '') + ' target="_blank" rel="noopener"').strip()
        open_tag = re.match(r'<%s([^>]*)>' % tag, el).group(1)
        open_tag = re.sub(r' data-href="[^"]*"', '', open_tag)
        new = '<a%s href="%s"%s>%s</a>' % (open_tag, html.escape(href, quote=True), (' ' + extra) if extra else '', el[el.index('>') + 1:-len('</%s>' % tag)])
        out.append(inner[last:a]); out.append(new); last = b
    out.append(inner[last:])
    return ''.join(out)

SCRL = '<div class="scroll v5"><i class="fit-opt fit-opt2" style="display:none" aria-hidden="true"></i>'   # fit() looks for .fit-opt / .fit-opt2 to know it may squeeze (.tight / .tighter)
def body_from_ref(pid, main_attrs, inner, extra_cls=''):
    cls = re.search(r'class="([^"]*)"', main_attrs)
    sty = re.search(r'style="([^"]*)"', main_attrs)
    return '<div class="v5m%s%s"%s>%s</div>' % ((' ' + cls.group(1)) if cls else '', extra_cls,
                                               (' style="%s"' % sty.group(1)) if sty else '', inner)

HINT_I = ('<svg aria-hidden="true" focusable="false" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" '
          'stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"></circle><path d="M12 11v6M12 7.5v.5"></path></svg>')
def add_hint(t, hint, pid):
    if not hint: return t
    assert '<nav class="bnav" aria-label="Page navigation">' in t, pid
    return t.replace('<nav class="bnav" aria-label="Page navigation">',
                     '<nav class="bnav has-hint" aria-label="Page navigation"><p class="eyt-hint" aria-hidden="true">%s<span>%s</span></p>' % (HINT_I, hint), 1)

REPORT = []
def rebuild(pid, force=None, state=None, keep=None, post=None):
    """the static page: reference <main> -> .scroll, with 5.00's links"""
    t = get(pid)
    before, so, inner0, after = scroll_parts(t)
    ma, inner, hint = ref_main(pid, state)
    links = old_links(inner0)
    inner = linkify(clean_ref(inner), links, pid, force)
    lost = [(L['text'], L['href']) for L in links if not L['used']]
    if post: inner = post(inner)
    kept = ''
    if keep: kept = keep(inner0)
    REPORT.append((pid, len(links), lost))
    t = before + SCRL + body_from_ref(pid, ma, inner) + kept + '</div>' + after
    t = add_hint(t, hint, pid)
    put(pid, t)
    return lost

# ================================================================ static pages
STATIC = ['intro', 'how', 'contents', 'ts', 's4', 's4-nhs', 'step-a', 'step-h-tip', 's4-setup', 's4-cannot', 's4-pw', 's4-code',
          's4-email', 's4-mobile', 's4-name', 's4-gm', 's4-activation', 's4-activation-2', 'inst', 'inst-7-tip', 's4-who',
          's4-problems', 's4-1b', 's4-2', 's4-help', 's5', 's5-2', 's5-gmdp', 'a11y', 's6', 'doc-control', 'a11y-stmt',
          'a11y-stmt-2', 'a11y-stmt-3', 'a11y-stmt-4', 'privacy']
# ================================================================ CSS: components.css for the page bodies, scoped to .v5
P = '#app#app#app'       # three ids, as 5.00: wins over every older rule aimed at the same parts
DROP = re.compile(r'^(\*|html|body|b,strong|\.scr|\.tb|\.panel|\.nav|\.nb|\.nc|\.nn|\.nsp|\.hint|\.prog|html\.home-ind|:focus-visible|\.is-focus)\b')
def scope_sel(x, root):
    x = x.strip()
    if not x: return None
    first = re.split(r'[\s>+~]', x)[0]
    if re.match(r'^(\*|html|body|b|strong)$', first) or re.match(r'^\.(scr|tb|panel|nav|nb|nc|nn|nsp|hint|prog)\b', first) \
       or first.startswith(':focus') or first.startswith('.is-focus') or first.startswith(':root'):
        return None
    for k in ('.tighter', '.tight'):
        if first == k:
            rest = x[len(k):].strip()
            rest = re.sub(r'^main\b', '.v5m', rest)
            return '%s .stage>.screen%s %s %s' % (P, k, root, rest) if rest else None
    x = re.sub(r'(^|[\s>+~(,])main\b', r'\1.v5m', x)
    return '%s %s %s' % (P, root, x)
def scope_css(css, root='.v5'):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    out, i = [], 0
    def rules(block):
        res = []
        for m in re.finditer(r'([^{}]+)\{([^{}]*)\}', block):
            sels = [scope_sel(x, root) for x in m.group(1).split(',')]
            sels = [x for x in sels if x]
            if sels: res.append(','.join(sels) + '{' + m.group(2).strip() + '}')
        return res
    while i < len(css):
        j = css.find('@', i)
        if j < 0: out += rules(css[i:]); break
        out += rules(css[i:j])
        k = css.index('{', j); head = css[j:k].strip()
        depth, e = 0, k
        while True:
            if css[e] == '{': depth += 1
            elif css[e] == '}':
                depth -= 1
                if depth == 0: break
            e += 1
        inner = css[k + 1:e]
        if head.startswith('@keyframes') or head.startswith('@font-face'): out.append(css[j:e + 1])
        else:
            r = rules(inner)
            if r: out.append(head + '{' + '\n'.join(r) + '}')
        i = e + 1
    return '\n'.join(out)

COMP = open(os.path.join(HO, 'styles', 'components.css'), encoding='utf-8').read()
COMP = COMP.replace('url(../images/header-logos.png)', 'none').replace('span.st', ':is(span,a).st')
V5CSS = scope_css(COMP)
NHS = 'data:image/png;base64,' + b64('images/nhs-mark-256.png')
APP = 'data:image/png;base64,' + base64.b64encode(open(os.path.join(ROOT, 'scripts', 'assets', 'app-icon-cover.png'), 'rb').read()).decode()
BASE = r"""
/* ===== 5.01 page bodies (handover/early-years-v17 components.css, scoped to .v5) ===== */
P .stage>.screen>.scroll.v5{display:flex;flex-direction:column;padding:0!important;margin:0!important;gap:0;background:none;border:0;box-shadow:none;
 font-family:'Source Sans 3',system-ui,sans-serif;font-size:16px;line-height:normal;font-weight:400;color:var(--c-text);text-align:left;-webkit-text-size-adjust:100%}
P .v5 *,P .v5 *::before,P .v5 *::after{box-sizing:border-box;min-width:0}
P .v5 .vh{position:absolute!important;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}
P .v5 button{font:inherit;color:inherit;cursor:pointer}
P .v5 img{max-width:100%}
P .v5 .v5m{flex:1 0 auto;min-height:0;padding:16px 12px 0;display:flex;flex-direction:column;gap:12px}
P .v5 p,P .v5 h1,P .v5 h2,P .v5 h3,P .v5 ul,P .v5 ol{font-family:inherit;text-transform:none;letter-spacing:normal}
P .v5 :is(b,strong){font-weight:700;color:var(--c-ink)}
P .v5 a{color:inherit;font-weight:inherit;text-decoration:none;overflow-wrap:normal;-webkit-tap-highlight-color:transparent}
P .v5 a::after{content:none}
P .v5 a.li,P .v5 a.pbtn,P .v5 a.sbtn,P .v5 a.chip,P .v5 a.tel,P .v5 a.qmark,P .v5 a.cbtn,P .v5 a.exrow,P .v5 a.stuck,P .v5 a.st{cursor:pointer}
P .v5 a.pbtn,P .v5 a.tel{color:#fff}
P .v5 a.sbtn,P .v5 a.chip{color:var(--c-accent)}
P .v5 .tlinks a{padding:0 10px;min-height:40px;display:flex;align-items:center}
P .v5 b[style] a,P .v5 a[style*="--c-accent"],P .v5 a b{color:var(--c-accent)}
P .v5 p a,P .v5 .sl a{color:var(--c-accent);font-weight:700;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px}
P .v5 .v5-nhs{display:block;width:100%;height:100%;max-width:26px;max-height:11px;background:url(NHSMARK) center/contain no-repeat}
P .v5 .t42 .v5-nhs{max-width:32px;max-height:13px}P .v5 .t34 .v5-nhs{max-width:26px;max-height:11px}P .v5 .t30 .v5-nhs{max-width:23px;max-height:9.4px}P .v5 .t26 .v5-nhs{max-width:20px;max-height:8px}
P .v5 .v5-appi{display:block;flex-shrink:0;width:42px;height:42px;border-radius:12px;background:url(APPICON) center/cover no-repeat;box-shadow:0 2px 6px rgba(var(--rgb-shadow),.15)}
P .v5 a:focus-visible,P .v5 label:focus-within{outline:3px solid var(--c-accent);outline-offset:3px}
P .v5 .li svg:last-child{flex-shrink:0}
/* hint line above the buttons (FRAME.md 3.2: the panel grows upwards; the buttons never move) */
P .stage>.screen>nav.bnav.has-hint{padding-top:39px}
P .stage>.screen>nav.bnav>.eyt-hint{position:absolute;left:12px;right:12px;top:10px;margin:0;height:19px;display:flex;align-items:center;justify-content:center;gap:6px;
 font-family:'Source Sans 3',system-ui,sans-serif;font-size:15px;line-height:19px;font-weight:400;color:var(--c-text-2);white-space:nowrap;overflow:hidden}
P .stage>.screen>nav.bnav>.eyt-hint svg{color:var(--c-accent);flex-shrink:0}
P .stage>.screen>nav.bnav>.eyt-hint a{color:var(--c-accent);font-weight:700;text-decoration:underline;text-underline-offset:3px;pointer-events:auto}
@media (max-height:749px), (max-width:380px) and (max-height:800px){P .stage>.screen>nav.bnav.has-hint{padding-top:35px}P .stage>.screen>nav.bnav>.eyt-hint{top:8px}}
@media (max-height:690px){P .stage>.screen>nav.bnav.has-hint{padding-top:8px}P .stage>.screen>nav.bnav>.eyt-hint{display:none}}
@media (max-height:600px){P .stage>.screen>nav.bnav.has-hint{padding-top:6px}}
""".replace('P ', P + ' ').replace('NHSMARK', NHS).replace('APPICON', APP)

if __name__ == '__main__' and os.environ.get('SURVEY'):
    for pid in STATIC:
        t = get(pid); _, _, inner0, _ = scroll_parts(t)
        links = old_links(inner0)
        ma, inner, hint = ref_main(pid)
        new = linkify(clean_ref(inner), links, pid)
        got = re.findall(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', new, re.S)
        print(pid, '| 5.00 links:', [(L['text'][:30], L['href']) for L in links])
        print('    new:', [(h, txt(x)[:30]) for h, x in got])
        print('    LOST:', [(L['text'][:30], L['href']) for L in links if not L['used']])
    sys.exit()

# ---------------------------------------------------------------- build the static pages
FORCE = {'contents': {'HV team contact details': '#hv'}}
def post_act2(x):
    x = x.replace('answer <b>question 6</b>', 'answer <a href="#ts5">question 6</a>', 1)
    x = x.replace('then follow the sign-in steps.', 'then follow the <a href="#s3">sign-in steps</a>.', 1)
    assert x.count('<a href="#ts5">') == 1 and x.count('<a href="#s3">') == 1
    return x
def post_doc(x):
    assert x.count('4.16 (iPhone edition)') == 1, x[:300]
    return x.replace('4.16 (iPhone edition)', V + ' (iPhone edition)')
POST = {'s4-activation-2': post_act2, 'doc-control': post_doc}
for pid in STATIC:
    lost = rebuild(pid, force=FORCE.get(pid), post=POST.get(pid))
    ok_lost = {'contents': {'#contents'}, 's4-activation-2': {'#ts5', '#s3'}, 'inst': {'#s5-gmdp'}}.get(pid, set())
    assert all(h in ok_lost for _, h in lost), (pid, lost)
# inst: the hint line carries 4.16's link to the GMDP Support Team
t = get('inst')
t = t.replace('<p class="eyt-hint" aria-hidden="true">%s<span>Need help? Contact the GMDP Support Team</span></p>' % HINT_I,
              '<p class="eyt-hint">%s<span>Need help? Contact the <a href="#s5-gmdp">GMDP Support Team</a></span></p>' % HINT_I, 1)
assert 'href="#s5-gmdp"' in t; put('inst', t)

# ================================================================ cover (template A)
def jpeg_b64(path, width, q=80):
    from PIL import Image
    im = Image.open(os.path.join(HO, path)).convert('RGB')
    if im.width > width: im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'JPEG', quality=q, optimize=True, progressive=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
COVER_PHOTO = jpeg_b64('images/cover-photo-full.jpg', 1412)     # ASSETS.md 1.1: 1412 px wide is sharp at @3x
t = get('cover')
before, so, inner0, after = scroll_parts(t)
band = re.search(r'<div class="cv-band">.*?</div></div><img class="cv-ddd"[^>]*/></div>', inner0, re.S).group(0)   # 4.16's own GMCA band (ASSETS.md 1.1)
r = ref_file('cover')
stages = re.search(r'<section class="cover-stages">.*?</section>', r, re.S).group(0)
title = re.search(r'<div class="cover-title">.*?</section></div>', r, re.S).group(0)
title = title.replace('<img class="ic" src="../../images/app-icon.png" alt="">', '<img class="ic" src="%s" alt="GM Early Years App" width="64" height="64">' % APP)
title = title.replace('<h1>GM Early Years App</h1>', '<h1 tabindex="-1">GM Early Years App</h1>')
assert 'tabindex' in title and 'class="ic" src="data:' in title
cover = ('<div class="scroll v5c">' + band +
         '<div class="v5"><div class="v5m v5-cover">'
         '<div class="cover-photo"><img class="ph" src="%s" alt="A young child playing with colourful wooden stacking toys" width="1412" height="1236">%s</div>%s'
         '</div></div></div>') % (COVER_PHOTO, clean_ref(title), clean_ref(stages))
t = before + cover + after
t = t.replace('data-next="Start"', 'data-next="Start the guide"', 1)
t = t.replace('<a class="nav-btn nav-next nav-start" href="#intro"><span>Start</span>', '<a class="nav-btn nav-next nav-start" href="#intro"><span>Start the guide</span>', 1)
assert '<span>Start the guide</span>' in t
put('cover', t)

# ================================================================ revision history: every 4.16/5.00 row, in the new list (it scrolls inside its card, as in 4.16)
t = get('revisions')
before, so, inner0, after = scroll_parts(t)
rows = re.findall(r'<div class="rr"><span class="rv">([^<]*)</span><span class="rd">([^<]*)</span><p>(.*?)</p></div>', inner0, re.S)
assert len(rows) >= 17, len(rows)
rows = [(V, '9 Dec 2026', 'New design on every page; Signing in is now six short video steps')] + rows
def rrow(v, d, p):
    return ('<li><div class="li cmp rv5"><span class="rv5-v">%s</span><span class="tx"><span class="de rv5-d">%s</span>'
            '<span class="rv5-p">%s</span></span></div></li>') % (v, d, p)
body = ('<div class="v5m" style="gap:10px;padding:14px 12px 0"><p class="lead">Latest changes to this guide</p>'
        '<nav class="card rv5-card" aria-label="Revision history"><ul class="list">%s</ul></nav></div>') % ''.join(rrow(*x) for x in rows)
put('revisions', before + SCRL + body + '</div>' + after)
REV_CSS = """
P .v5 .rv5-card{flex:1 1 0;min-height:120px;overflow-y:auto;-webkit-overflow-scrolling:touch;overscroll-behavior:contain}
P .v5 .li.rv5{align-items:flex-start;padding:10px 16px}
P .v5 .rv5-v{flex-shrink:0;padding:2px 9px;border-radius:8px;background:var(--c-sunk-2);color:var(--c-accent);font-weight:700;font-size:15px}
P .v5 .rv5-d{font-size:13px;font-weight:700;letter-spacing:.04em;text-transform:uppercase}
P .v5 .rv5-p{font-size:17px;line-height:1.3}
P .stage>.screen#revisions>.scroll.v5{overflow:hidden}
P .stage>.screen#revisions .v5m{flex:1 1 0}
/* cover: the band (4.16's), then the reference cover */
P .stage>.screen#cover>.scroll.v5c{display:flex;flex-direction:column;padding:0!important;margin:0!important;background:none;overflow:hidden}
P .stage>.screen#cover>.scroll.v5c>.v5{flex:1 1 auto;min-height:0;display:flex;flex-direction:column;font-family:'Source Sans 3',system-ui,sans-serif;font-size:16px;line-height:normal;color:var(--c-text)}
P .v5 .v5m.v5-cover{flex:1 1 auto;padding:0;gap:0;min-height:0}
P .v5 .cover-photo>img.ph{display:block}
P .v5 .cover-title .ic{display:block}
"""
# ================================================================ the six questions (template F): 4.16's radio inputs, names and classes in the new layout
ANS_GRP = '<div style="display:flex;flex-direction:column;gap:10px"><p class="leg">Choose one answer</p>'
def after_answers(m):
    a = m.index(ANS_GRP); _, b = take(m, a); return m[b:].strip()
for q in ['ts1', 'ts1b', 'ts2', 'ts3', 'ts4', 'ts5']:
    t = get(q)
    before, so, inner0, after = scroll_parts(t)
    ma, m0, hint = ref_main(q)
    _, my, _ = ref_main(q, 'yes'); _, mn, _ = ref_main(q, 'no'); _, me, _ = ref_main(q, 'error')
    qa = re.search(r'<h1 class="q"[^>]*>(.*?)</h1>', m0).group(1)
    ask_id = re.search(r'<p class="q-ask" id="([^"]+)">', inner0).group(1)
    hint_id = re.search(r'<p class="q-hint" id="([^"]+)">', inner0).group(1)
    mid = m0[m0.index('</h1>') + 5:m0.index(ANS_GRP)]
    labels = re.findall(r'<label class="radio"><input type="radio" class="(ans ans-(?:yes|no))" name="([^"]+)"/>.*?<span class="ans-t"><span>(.*?)</span>', inner0, re.S)
    assert len(labels) == 2 and labels[0][0] == 'ans ans-yes', (q, labels)
    ref_ans = re.findall(r'<div class="ans"><i></i>(.*?)</div>', m0)
    assert [x[2] for x in labels] == ref_ans, (q, labels, ref_ans)
    radios = ''.join('<label class="ansb"><input type="radio" class="%s" name="%s"/><i aria-hidden="true"><span></span></i><span class="ansb-t">%s</span></label>' % L for L in labels)
    yes = after_answers(my); no = after_answers(mn)
    old_no = re.search(r'<div class="ans-msg msg-no.*?</div>\n</div>', inner0, re.S)
    no = linkify(clean_ref(no), old_links(inner0), q)
    assert '<a ' in no, (q, no[:200])
    yes = yes.replace('<div class="good"', '<div class="ans-msg msg-yes good" role="status"', 1)
    no = no.replace('<div class="note rep">', '<div class="ans-msg msg-no note rep" role="status">', 1)
    assert 'msg-yes' in yes and 'msg-no' in no, q
    err = re.search(r'<div class="errsum" role="alert">.*?</p></div>', me, re.S).group(0)
    err = err.replace('<div class="errsum" role="alert">', '<div class="errsum need-ans" role="status" aria-live="polite">', 1)
    mid = clean_ref(mid)
    extra = ''
    if q == 'ts4':     # "See an example": 4.16's checkbox toggle (.ex-t), drawn as states/11-ts4-see-an-example.html
        exo = re.search(r'<div style="position:fixed;inset:0;z-index:20[^>]*>(.*)</div></div></body>', ref_file('ts4', 'see-an-example'), re.S).group(1) + '</div>'
        exo = clean_ref(exo)
        exo = exo.replace('<span class="sbtn" style="min-height:44px;padding:0 12px;font-size:15px">Close</span>',
                          '<label class="sbtn" for="ts-ex" style="min-height:44px;padding:0 12px;font-size:15px">Close</label>', 1)
        exo = exo.replace('ask your Health Visiting team.', 'ask your <a href="#hv">Health Visiting team</a>.', 1)
        exo = exo.replace('<h2 style=', '<h2 id="ts-ex-h" style=', 1)
        assert 'for="ts-ex"' in exo and 'href="#hv"' in exo
        extra = ('<label class="v5-exo" for="ts-ex" role="dialog" aria-labelledby="ts-ex-h"><span class="v5-exo-in" onclick="event.target.closest(\'a,label.sbtn\')||event.preventDefault()">'
                 + exo + '</span></label>')
        a = mid.index('<div class="exrow"'); _, b = take(mid, a)
        row = mid[a:b]
        mid = (mid[:a] + '<input type="checkbox" class="ex-t" id="ts-ex" aria-label="Show an example of matching details"/>'
               + '<label class="exrow" for="ts-ex"' + row[len('<div class="exrow"'):-6] + '</label>' + mid[b:])
    body = ('<div class="v5m v5q"%s>%s<h2 class="q" id="%s" style="margin-top:2px">%s</h2>%s'
            '<div class="v5-ansg"><p class="leg" id="%s">Choose one answer</p><p class="leg leg-err" aria-hidden="true">Choose an answer to continue</p>'
            '<div class="radios" role="radiogroup" aria-labelledby="%s" aria-describedby="%s">%s</div></div>'
            '<div class="ts-replies">%s%s</div>%s</div>') % (
        (' style="%s"' % re.search(r'style="([^"]*)"', ma).group(1)), err, ask_id, qa, mid, hint_id, ask_id, hint_id, radios, yes, no, extra)
    t = before + SCRL + body + '</div>' + after
    t = add_hint(t, hint, q)
    put(q, t)
# the 3.27 script gives the old question parts the same height on all six pages; the new design does not (each page is drawn on its own)
rep("var TSQ=['ts1','ts1b','ts2','ts3','ts4','ts5'];", "var TSQ=[];   /* 5.01: the new question pages are drawn each on its own */")
Q_CSS = """
P .v5 .v5-ansg{display:flex;flex-direction:column;gap:10px}
P .v5 .radios{display:flex;flex-direction:column;gap:10px}
P .v5 .ansb{position:relative;display:flex;align-items:center;gap:14px;min-height:58px;padding:0 16px;border-radius:16px;background:rgba(var(--rgb-surface),.96);border:1.5px solid rgba(var(--rgb-accent),.32);
 box-shadow:0 4px 14px rgba(var(--rgb-shadow),.06);font-size:19px;color:var(--c-text);cursor:pointer;-webkit-tap-highlight-color:transparent}
P .v5 .ansb>input{position:absolute;inset:0;width:100%;height:100%;margin:0;opacity:0;cursor:pointer;-webkit-appearance:none;appearance:none}
P .v5 .ansb>i{width:24px;height:24px;border-radius:12px;border:2px solid var(--c-text-3);flex-shrink:0;display:grid;place-items:center}
P .v5 .ansb>i>span{display:none;width:12px;height:12px;border-radius:6px;background:var(--c-accent)}
P .v5 .ansb:has(input:checked){background:rgba(214,238,248,.8);border:2px solid var(--c-accent);box-shadow:0 0 0 4px rgba(var(--rgb-accent),.12),inset 0 1px 0 rgb(var(--rgb-hl));font-weight:700;color:var(--c-ink)}
@media (prefers-color-scheme:dark){P .v5 .ansb:has(input:checked){background:rgba(26,134,171,.22)}}
P .v5 .ansb:has(input:checked)>i{border-color:var(--c-accent)}P .v5 .ansb:has(input:checked)>i>span{display:block}
P .v5 .ansb:has(input:focus-visible){outline:3px solid var(--c-accent);outline-offset:3px}
P .v5 .ansb:active{background:rgba(var(--rgb-accent),.08)}
P .v5 .ans-msg,P .v5 .need-ans,P .v5 .leg-err{display:none}
P .stage>.screen:has(.ans-yes:checked) .v5 .msg-yes{display:flex}
P .stage>.screen:has(.ans-no:checked) .v5 .msg-no{display:flex}
P .v5 .msg-no.note{align-items:center}
/* error: Next tapped before an answer (the script adds .nudge; without scripts the hidden .nudge-t radio does it) */
P .stage>.screen.nudge:not(:has(input.ans:checked)) .v5 .need-ans,P .stage>.screen:has(.nudge-t:checked):not(:has(input.ans:checked)) .v5 .need-ans{display:flex}
P .stage>.screen.nudge:not(:has(input.ans:checked)) .v5 .leg-err,P .stage>.screen:has(.nudge-t:checked):not(:has(input.ans:checked)) .v5 .leg-err{display:block;color:var(--c-error);font-weight:700}
P .stage>.screen.nudge:not(:has(input.ans:checked)) .v5 .leg:not(.leg-err),P .stage>.screen:has(.nudge-t:checked):not(:has(input.ans:checked)) .v5 .leg:not(.leg-err){display:none}
/* the error state takes the room of the error box: the same squeeze as .tighter (FRAME.md 4) */
P .stage>.screen:is(.nudge,:has(.nudge-t:checked)):not(:has(input.ans:checked)) .v5 :is(.fo,.fo1,.fo2,.exrow){display:none!important}
P .stage>.screen:is(.nudge,:has(.nudge-t:checked)):not(:has(input.ans:checked)) .v5 .v5m{gap:8px!important;padding-top:10px!important}
P .stage>.screen:is(.nudge,:has(.nudge-t:checked)):not(:has(input.ans:checked)) .v5 .card .ir{padding:4px 0!important}
@media (max-height:690px){P .stage>.screen:is(.nudge,:has(.nudge-t:checked)):not(:has(input.ans:checked)) .v5 .v5m{gap:6px!important;padding-top:6px!important}
 P .stage>.screen:is(.nudge,:has(.nudge-t:checked)):not(:has(input.ans:checked)) .v5 .errsum{padding:6px 12px!important}
 P .stage>.screen:is(.nudge,:has(.nudge-t:checked)):not(:has(input.ans:checked)) .v5 .card{padding-top:8px!important}}
@media (max-height:600px){P .stage>.screen:is(.nudge,:has(.nudge-t:checked)):not(:has(input.ans:checked)) .v5 .leg-err{display:none!important}}
P .stage>.screen.nudge:not(:has(input.ans:checked)) .v5 .ansb,P .stage>.screen:has(.nudge-t:checked):not(:has(input.ans:checked)) .v5 .ansb{border:2px solid var(--c-error)}
P .stage>.screen:is(:has(input.ans:checked),.nudge,:has(.nudge-t:checked))>nav.bnav>.eyt-hint{display:none}
P .stage>.screen:is(:has(input.ans:checked),.nudge,:has(.nudge-t:checked))>nav.bnav.has-hint{padding-top:10px}
@media (max-height:749px), (max-width:380px) and (max-height:800px){P .stage>.screen:is(:has(input.ans:checked),.nudge,:has(.nudge-t:checked))>nav.bnav.has-hint{padding-top:8px}}
@media (max-height:600px){P .stage>.screen:is(:has(input.ans:checked),.nudge,:has(.nudge-t:checked))>nav.bnav.has-hint{padding-top:6px}}
/* "See an example" (ts4) */
P .v5 .ex-t{position:absolute;opacity:0;width:1px;height:1px;pointer-events:none}
P .v5 label.exrow{cursor:pointer}
P .v5 .ex-t:focus-visible+label.exrow{outline:3px solid var(--c-accent);outline-offset:-3px}
P .v5 .v5-exo{display:none;position:fixed;inset:0;z-index:20;background:rgba(8,20,30,.45);align-items:center;padding:12px;cursor:pointer}
P .stage>.screen:has(.ex-t:checked) .v5 .v5-exo{display:flex}
P .v5 .v5-exo-in{display:block;width:100%;max-width:440px;margin:0 auto;cursor:default}
P .v5 .v5-exo a{color:var(--c-accent);font-weight:700;text-decoration:underline}
@media (max-height:600px){P .v5 .v5-exo .card{gap:6px!important;padding:10px!important}}
"""
# ================================================================ results (template L): 4.16's CSS logic (rows r1..r7, .st-yes/.st-no/.st-un, .sum-*) in the new look
t = get('tsum')
before, so, inner0, after = scroll_parts(t)
ma, m0, hint = ref_main('tsum'); _, mr, _ = ref_main('tsum', 'ready'); _, mn, _ = ref_main('tsum', 'some-no')
ROWS = [('r1', 'ts1'), ('r2', 'ts1b'), ('r4', 'ts2'), ('r5', 'ts3'), ('r6', 'ts4'), ('r7', 'ts5')]
old_rows = re.findall(r'<li class="(r\d)">(.*?)</li>', inner0, re.S)
assert [r for r, _ in old_rows] == [r for r, _ in ROWS], old_rows
ref_un = re.findall(r'<li><div class="li cmp">(<span class="t t26[^"]*">.*?</span></span>)<span class="tx"><span class="ti">(.*?)</span></span>', m0)
ref_ok = re.findall(r'<li><div class="li cmp"><span class="t t26 green">(<svg.*?</svg>)</span><span class="tx"><span class="ti">(.*?)</span><span class="de">(.*?)</span>', mr)
assert len(ref_un) == 6 and len(ref_ok) == 6, (len(ref_un), len(ref_ok))
TICK = ref_ok[0][0]
items = []
for k, ((rc, q), (rc2, old)) in enumerate(zip(ROWS, old_rows)):
    help_href = re.search(r'<div class="st st-no">.*?<a class="sum-help" href="([^"]+)">', old, re.S).group(1)
    ans_href = re.search(r'<div class="st st-un">.*?<a class="sum-help" href="([^"]+)">', old, re.S).group(1)
    assert ans_href == '#' + q, (q, ans_href)
    no_s = re.search(r'<div class="st st-no">.*?<p class="sum-s">(.*?)</p>', old, re.S).group(1)
    title, de_yes = ref_ok[k][1], ref_ok[k][2]
    numtile = ref_un[k][0]
    btn = 'style="min-height:44px;padding:0 10px;font-size:15px;border-radius:11px;white-space:nowrap"'
    items.append(
        '<li class="%s">'
        '<div class="li cmp st st-yes"><span class="t t26 green">%s</span><span class="tx"><span class="ti">%s</span><span class="de">%s</span></span></div>'
        '<div class="li cmp st st-no"><span class="t t26 amber"><span style="font-weight:800;color:#0F2A3D">!</span></span><span class="tx"><span class="ti">%s</span><span class="de">%s</span></span>'
        '<a class="sbtn sum-help" href="%s" %s aria-label="Get help: %s">Get help</a></div>'
        '<div class="li cmp st st-un">%s<span class="t t26 teal sum-dash" aria-hidden="true"><span style="color:#fff;font-weight:800">–</span></span><span class="tx"><span class="ti">%s</span><span class="de sum-und">Not answered yet</span></span>'
        '<a class="sbtn sum-help" href="%s" %s aria-label="Answer: %s">Answer</a></div></li>'
        % (rc, TICK, title, de_yes, title, no_s, help_href, btn, html.escape(title), numtile, title, ans_href, btn, html.escape(title)))
un_msg = re.search(r'<div class="card pad".*?</p></div>', m0, re.S).group(0).replace('<div class="card pad" style="display:flex;', '<div class="card pad sum-msg sum-un" role="status" style="', 1)
assert 'sum-un' in un_msg
ok_msg = re.search(r'<div class="good".*?</p></div>', mr, re.S).group(0).replace('<div class="good"', '<div class="good sum-msg sum-ok" role="status"', 1)
no_msg = re.search(r'<div class="note".*?</div>', mn, re.S).group(0).replace('<div class="note"', '<div class="note sum-msg sum-no" role="status"', 1)
no_msg = no_msg.replace('<b>Some things to sort out first.</b>', '<b><span class="sm-cnt">Some things</span> to sort out first.</b>', 1)
assert 'sm-cnt' in no_msg
body = '<div class="v5m v5sum" style="gap:12px;padding:16px 12px 0">%s%s%s<nav class="card" aria-label="Your answers"><ul class="list sum-list">%s</ul></nav></div>' % (
    clean_ref(no_msg), clean_ref(un_msg), clean_ref(ok_msg), ''.join(items))
t = add_hint(before + SCRL + body + '</div>' + after, '<span class="h-un">%s</span><span class="h-ok">Tap Next to go to Signing in</span>' % hint, 'tsum')
put('tsum', t)
SUM = []
for rc, q in ROWS:
    SUM.append('body:has(#%s .ans-yes:checked) #tsum .v5 .%s .st-yes{display:flex}' % (q, rc))
    SUM.append('body:has(#%s .ans-no:checked) #tsum .v5 .%s .st-no{display:flex}' % (q, rc))
    SUM.append('body:not(:has(#%s .ans:checked)) #tsum .v5 .%s .st-un{display:flex}' % (q, rc))
ANY_NO = ','.join('body:has(#%s .ans-no:checked) #tsum .v5 .sum-no' % q for _, q in ROWS)
ANY_UN = ','.join('body:not(:has(#%s .ans:checked)) #tsum .v5 .sum-un' % q for _, q in ROWS)
ALL_YES = 'body' + ''.join(':has(#%s .ans-yes:checked)' % q for _, q in ROWS) + ' #tsum .v5 .sum-ok'
ALL_ANS = 'body' + ''.join(':has(#%s .ans:checked)' % q for _, q in ROWS) + ' #tsum'
SUM_CSS = ('#tsum .v5 .st,#tsum .v5 .sum-msg{display:none}\n' + '\n'.join('#app#app#app ' + x.replace('body', '', 1) if False else x for x in SUM) + '\n'
           + ANY_NO + '{display:block}\n' + ANY_UN + '{display:flex}\n'
           + ','.join('body:has(#%s .ans-no:checked) #tsum .v5 .sum-un' % q for _, q in ROWS) + '{display:none!important}\n'
           + ALL_YES + '{display:flex}\n'
           + '#tsum>nav.bnav .h-ok{display:none}' + ALL_ANS + '>nav.bnav .h-un{display:none}' + ALL_YES.replace(' .v5 .sum-ok', '') + '>nav.bnav .h-ok{display:inline}'
           + ALL_ANS.replace(' #tsum', '') + ':not(' + ALL_YES.replace(' #tsum .v5 .sum-ok', '').replace('body', '', 1) + ') #tsum>nav.bnav>.eyt-hint{display:none}'
           + ALL_ANS.replace(' #tsum', '') + ':not(' + ALL_YES.replace(' #tsum .v5 .sum-ok', '').replace('body', '', 1) + ') #app#app#app #tsum>nav.bnav.has-hint{padding-top:10px}\n'
           + '#tsum .v5 .sum-dash,#tsum .v5 .sum-und{display:none}'
           + ','.join('body:has(#%s .ans:checked) #tsum .v5 .sum-dash' % q for _, q in ROWS) + '{display:flex}'
           + ','.join('body:has(#%s .ans:checked) #tsum .v5 .sum-und' % q for _, q in ROWS) + '{display:block}'
           + ','.join('body:has(#%s .ans:checked) #tsum .v5 .st-un>.t:first-child' % q for _, q in ROWS) + '{display:none}\n'
           + '#tsum .v5 .sum-list .st .sbtn{flex-shrink:0}\n'
           + '@media (max-height:690px){#tsum .v5 .sum-list .de{display:none}}\n')
# make the row rules strong enough: prefix each with the three ids after "body..."
SUM_CSS = re.sub(r'#tsum \.v5', '#app#app#app #tsum .v5', SUM_CSS)
# ================================================================ team finder (template D): 4.16's working markup (selects, cards, tabs), restyled
PICK = ('<div class="hv5-pick hv5-pick-area"><span class="hv5-t" aria-hidden="true">%s</span><p>Choose your <b>area</b>, then your <b>Health Visiting team</b>, to see how to contact them.</p></div>'
        '<div class="hv5-pick hv5-pick-team"><span class="hv5-t" aria-hidden="true">%s</span><p>Now choose your <b>Health Visiting team</b>.</p></div>')
PEOPLE = '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="8" r="3.5"></circle><path d="M2.5 20a6.5 6.5 0 0 1 13 0"></path><circle cx="17" cy="9" r="2.8"></circle><path d="M16 14.2a5.5 5.5 0 0 1 6 5.8"></path></svg>'
for pid in ('hv', 's5-hv'):
    t = get(pid)
    a = t.index('<div class="hv-find"'); _, b = take(t, a)
    t = t[:a] + t[a:b] + PICK % (PEOPLE, PEOPLE) + t[b:]
    t = t.replace('<div class="scroll">', '<div class="scroll hv5">', 1)
    put(pid, t)
H = '#app#app#app :is(#hv,#s5-hv)'
HV_CSS = ("""
§>.scroll.hv5{padding:16px 12px 0!important;font-family:'Source Sans 3',system-ui,sans-serif}
§ .hv-how,§ .hv-why{display:none!important}
§ .hv-lead{margin:0 6px 12px!important;font-size:17px!important;line-height:1.35!important;color:var(--c-text)!important}
§ .hv-f>label{display:flex!important;gap:8px!important;align-items:center!important;font-size:16px!important;font-weight:700!important;color:var(--c-ink)!important;margin:0 0 6px!important}
§ .hv-num{flex:0 0 24px!important;width:24px!important;height:24px!important;border-radius:7px!important;display:grid!important;place-items:center!important;font:700 14px/1 'Source Sans 3',sans-serif!important;color:#fff!important;
 background:linear-gradient(160deg,#CC2A63,#A3124F)!important;box-shadow:0 3px 8px rgba(184,18,74,.28),inset 0 1px 0 rgba(255,255,255,.28)!important}
§ .hv-row{display:grid!important;grid-template-columns:minmax(0,2fr) minmax(0,3fr)!important;gap:10px!important}
§ .hv-sel select{-webkit-appearance:none;appearance:none;width:100%!important;height:52px!important;padding:0 38px 0 14px!important;border-radius:14px!important;background-color:var(--c-surface-solid)!important;
 border:1.5px solid rgba(var(--rgb-accent),.32)!important;font:400 17px 'Source Sans 3',sans-serif!important;color:var(--c-text)!important;box-shadow:none!important}
§ .hv-sel select:disabled{color:var(--c-text-3)!important;background-color:var(--c-sunk)!important;border-color:rgba(var(--rgb-line),.12)!important}
§ .hv-sel select:focus-visible{outline:3px solid var(--c-accent)!important;outline-offset:2px}
§ .hv-hint{margin:8px 2px 0!important;font-size:15px!important;line-height:1.35!important;color:var(--c-text-2)!important}
§ .hv5-pick{display:none;align-items:center;gap:12px;margin:14px 0 0;padding:12px 16px;border-radius:20px;background:rgba(var(--rgb-surface),.94);border:1px solid rgba(var(--rgb-line),.07);
 box-shadow:0 8px 24px rgba(var(--rgb-shadow),.07),inset 0 1px 0 rgb(var(--rgb-hl))}
§ .hv5-pick p{margin:0;font-size:17px;line-height:1.35;color:var(--c-text)}§ .hv5-pick b{color:var(--c-ink)}
§ .hv5-t{flex-shrink:0;width:30px;height:30px;border-radius:9px;display:grid;place-items:center;background:linear-gradient(160deg,#CC2A63,#A3124F);box-shadow:0 3px 8px rgba(184,18,74,.28),inset 0 1px 0 rgba(255,255,255,.28)}
§:not(:has(.hv-f-loc option:not([value=""]):checked)) .hv5-pick-area{display:flex}
""" + ''.join('§:has(.hv-f-loc option[value="%s"]:checked):has(.hv-ts-%s option[value=""]:checked) .hv5-pick-team{display:flex}\n' % (x, x) for x in ('Bury', 'Rochdale', 'Stockport')) + """
§ .hv-card{margin:14px 0 0!important;padding:14px 16px 16px!important;border-radius:20px!important;background:rgba(var(--rgb-surface),.94)!important;border:1px solid rgba(var(--rgb-line),.07)!important;
 box-shadow:0 8px 24px rgba(var(--rgb-shadow),.07),inset 0 1px 0 rgb(var(--rgb-hl))!important}
§ .hv-card h3{margin:0 0 12px!important;font-family:'Montserrat',sans-serif!important;font-weight:800!important;font-size:18px!important;line-height:1.3!important;color:var(--c-ink)!important}
§ .hv-seg{display:grid!important;grid-template-columns:1fr 1fr!important;gap:4px!important;padding:4px!important;margin:0 0 12px!important;border-radius:14px!important;background:var(--c-sunk)!important;border:0!important}
§ .hv-seg label{height:40px!important;border-radius:11px!important;display:grid!important;place-items:center!important;font:700 16px 'Source Sans 3',sans-serif!important;color:var(--c-accent)!important;background:none!important;border:0!important;box-shadow:none!important;position:relative}
§ .hv-seg label::after{content:"";position:absolute;left:0;right:0;top:50%;height:44px;transform:translateY(-50%)}
§ .hv-card:has(.hv-v-c:checked) .hv-seg label:first-child,§ .hv-card:has(.hv-v-m:checked) .hv-seg label:last-child{background:linear-gradient(180deg,#1A86AB,#0E6185)!important;color:#fff!important}
§ .hv-addr{display:flex!important;gap:10px!important;font-size:17px!important;line-height:1.35!important;color:var(--c-accent)!important;margin:0 0 12px!important}
§ .hv-addr span{color:var(--c-accent)!important;text-decoration:underline!important;text-underline-offset:3px}
§ .hv-addr svg{flex-shrink:0;color:var(--c-accent)}
§ .hv-call{display:inline-flex!important;align-items:center!important;gap:10px!important;height:48px!important;padding:0 20px 0 16px!important;border-radius:24px!important;background:linear-gradient(180deg,#1A86AB,#0E6185)!important;
 color:#fff!important;font:700 19px 'Source Sans 3',sans-serif!important;box-shadow:0 8px 20px rgba(var(--rgb-accent),.25),inset 0 1px 0 rgba(255,255,255,.35)!important;border:0!important;text-decoration:none!important}
§ .hv-call *{color:#fff!important}
§ .hv-tel{margin:0 0 12px!important}
§ .hv-hours{display:flex!important;gap:10px!important;font-size:17px!important;margin:0 0 10px!important;color:var(--c-text)!important}
§ .hv-tap{margin:0!important;padding-top:10px!important;border-top:1px solid rgba(var(--rgb-line),.08)!important;font-size:15px!important;line-height:1.4!important;color:var(--c-text-2)!important}
§ .hv-mapbox{border-radius:14px!important;overflow:hidden!important;border:1px solid rgba(var(--rgb-line),.1)!important;background:linear-gradient(135deg,#E9EEF2,#DCE5EA)!important}
§ .hv-open{display:flex!important;align-items:center!important;justify-content:center!important;gap:10px!important;min-height:54px!important;margin-top:12px!important;border-radius:14px!important;
 background:linear-gradient(180deg,#1A86AB,#0E6185)!important;color:#fff!important;font:700 18px 'Source Sans 3',sans-serif!important;text-decoration:none!important;box-shadow:0 8px 20px rgba(var(--rgb-accent),.25),inset 0 1px 0 rgba(255,255,255,.35)!important}
§ .hv-open *{color:#fff!important}
@media (max-height:690px){§ .hv-tap{display:none!important}§ .hv-sel select{height:46px!important}§ .hv-seg label{height:36px!important}§ .hv-call{height:44px!important;font-size:18px!important}§ .hv-open{min-height:48px!important}}
@media (max-height:600px){§ .hv-card{padding:10px 12px 12px!important;margin-top:10px!important}§ .hv-card h3{font-size:16px!important;margin-bottom:8px!important}§ .hv-seg{margin-bottom:8px!important}§ .hv-addr,§ .hv-tel{margin-bottom:8px!important}§ .hv-open{margin-top:8px!important;min-height:44px!important}
 § .hv-sel select{height:44px!important;font-size:16px!important}§ .hv-seg label{height:34px!important;font-size:15px!important}§ .hv-tap,§ .hv-hint{display:none!important}§>.scroll.hv5{padding-top:8px!important}}
""").replace('§', H)
# ================================================================ Stage 2 and Installing: the new player (PLAYER.md, PROTOTYPES.md 5), ported from reference/prototype
PROTO = open(os.path.join(HO, 'reference', 'prototype', 'index.html'), encoding='utf-8').read()
S2 = json.load(open(os.path.join(HO, 'content', 'stage-2.json'), encoding='utf-8'))
INS = json.load(open(os.path.join(HO, 'content', 'installing-the-app.json'), encoding='utf-8'))
PJS = re.findall(r'<script>(.*?)</script>', PROTO, re.S)[-1]
ICONS = dict(re.findall(r"const (LINK|SIGNIN|KEYI|CODEI|TRUSTI|APPKEY|DONEI) = '(.*?)';", PJS))
ICONS['DL'] = '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>'
def tsvg(name, size=24):
    return ('<svg aria-hidden="true" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.2" '
            'stroke-linecap="round" stroke-linejoin="round">%s</svg>') % (size, size, ICONS[name])

# ---- the player's markup (shared: one copy, moved into the page that is open)
a = PROTO.index('<div class="screen" id="screen"'); b = PROTO.index('<div class="proto">')
pm = re.sub(r'<style>.*?</style>', '', PROTO[a:b], flags=re.S)
pm = pm[pm.index('</header>') + len('</header>'):pm.index('<div class="panel">')]
PIDS = sorted(set(re.findall(r'\bid="([^"]+)"', pm)), key=len, reverse=True)
def pid_map(x):
    x = re.sub(r'\b(id|for|aria-labelledby|aria-describedby)="([^"]+)"', lambda m: '%s="%s"' % (m.group(1), ' '.join('vp-' + y for y in m.group(2).split())), x)
    return x
pm = pid_map(pm)
pm = pm.replace('<main>', '<div class="vpm">').replace('</main>', '</div>').replace('<div class="stage">', '<div class="vpstage">')
pm = re.sub(r'<video id="vp-v" src="[^"]*" poster="[^"]*" playsinline muted preload="auto"', '<video id="vp-v" playsinline muted preload="metadata"', pm)
assert 'preload="metadata"' in pm and 'src="../' not in pm, pm[:300]
PLAYER = '<div class="vpx" id="vp-root">' + pm + '<p class="visually-hidden" id="vp-status" aria-live="polite"></p></div>'

# ---- CSS: the prototype's styles, scoped to the player (.vpx) and to the page that holds it (.vp-on)
PCSS = re.sub(r'/\*.*?\*/', '', '\n'.join(re.findall(r'<style>(.*?)</style>', PROTO, re.S)), flags=re.S)
PDROP = re.compile(r'^(\.wrap|\.proto|\.switch|\.tbox|\.trow|\.stage-lab|\.pill|\.topic|\.prog|\.panel|\.hint|\.navrow|\.btn|\.back|\.next|\.cont|\.sintro|body|html|\*|:root|\.glass|\.tile|button|a:focus)')
def pscope(x):
    x = x.strip()
    if not x: return None
    for k, v in (('#', None),):
        pass
    x = re.sub(r'#([A-Za-z][\w-]*)', lambda m: '#vp-' + m.group(1) if m.group(1) in PIDS else m.group(0), x)
    x = re.sub(r'(?<![\w-])main(?![\w-])', '.vpm', x)
    x = re.sub(r'\.stage(?![\w-])', '.vpstage', x)
    x = re.sub(r'\.full(?![\w-])', '.vpfull', x)
    x = re.sub(r'@keyframes spin', '@keyframes vpspin', x)
    if x.startswith('.screen'):
        if '[hidden]' in x or x == '.screen': return None
        x = x.replace(' .tbox', '>header.eyt').replace(' .panel .hint', '>nav.bnav>.eyt-hint').replace(' .panel', '>nav.bnav').replace(' .next', '>nav.bnav .nav-next')
        if re.search(r'\.(tbox|topic|prog|pill|trow|stage-lab|btn|cont|navrow)\b', x): return None
        return P + ' .stage>' + x.replace('.screen', '.screen.vp-on', 1)
    if x.startswith('::view-transition'): return x
    if PDROP.match(x): return None
    return P + ' .vpx ' + x
def pscope_css(css):
    out, i = [], 0
    def rules(block):
        res = []
        for m in re.finditer(r'([^{}]+)\{([^{}]*)\}', block):
            sels = [y for y in (pscope(x) for x in m.group(1).split(',')) if y]
            if sels: res.append(','.join(sels) + '{' + m.group(2).strip().replace('spin 1s', 'vpspin 1s') + '}')
        return res
    while i < len(css):
        j = css.find('@', i)
        if j < 0: out += rules(css[i:]); break
        out += rules(css[i:j])
        k = css.index('{', j); head = css[j:k].strip()
        depth, e = 0, k
        while True:
            if css[e] == '{': depth += 1
            elif css[e] == '}':
                depth -= 1
                if depth == 0: break
            e += 1
        inner = css[k + 1:e]
        if head.startswith('@keyframes spin'): out.append('@keyframes vpspin{' + inner + '}')
        elif head.startswith('@font-face') or head.startswith('@keyframes'): pass
        else:
            r = rules(inner)
            if r: out.append(head + '{' + '\n'.join(r) + '}')
        i = e + 1
    return '\n'.join(out)
PLAYER_CSS = pscope_css(PCSS)
ROOTVARS = re.search(r':root\{(color-scheme:light dark;)?(--amber.*?)\}', PCSS).group(2)
PLAYER_CSS = r"""
/* ===== 5.01 the video player (reference/prototype, PLAYER.md) ===== */
P .vpx,P .stage>.screen.vp-on{%s}
P .vpx{font-family:'Source Sans 3',system-ui,sans-serif;font-size:16px;line-height:normal;color:var(--text);text-align:left}
P .vpx *,P .vpx *::before,P .vpx *::after{box-sizing:border-box;min-width:0}
P .vpx button{font:inherit;cursor:pointer;margin:0}
P .vpx button:focus-visible,P .vpx a:focus-visible{outline:3px solid var(--act);outline-offset:3px}
P .vpx p{margin:0}
P .vpx ol,P .vpx ul{margin:0;padding:0}
P .stage>.screen.vp-page>.scroll.vph{display:flex;flex-direction:column;padding:0!important;margin:0!important;overflow:hidden;background:none}
P .stage>.screen.vp-page>.scroll.vph>.vpx{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
P .stage>.screen.vp-on.vpfull>header.eyt,P .stage>.screen.vp-on.vpfull>nav.bnav{display:none!important}
P .stage>.screen.vp-on.vpfull{background:#0B1A24}
P .vpx .vpm{padding-bottom:0}
html.jsnav P .vp-ns{display:none}
P .vp-ns{padding:14px 12px 8px;overflow-y:auto;font-family:'Source Sans 3',system-ui,sans-serif;color:var(--c-text)}
P .vp-ns video{display:block;width:auto;max-width:60%%;max-height:46vh;margin:0 auto 12px;border-radius:18px;background:#9E9E9E}
P .vp-ns ol{margin:0;padding:0 0 0 26px;font-size:17px;line-height:1.4}
P .vp-ns li{margin:0 0 6px}
P .vp-ns .vp-ns-note{display:block;font-size:15px;color:var(--c-text-2)}
@media (prefers-reduced-motion:reduce){P .vpx *,P .vpx *::before,P .vpx *::after{animation:none!important;transition:none!important}}
""".replace('P ', P + ' ') % ROOTVARS + PLAYER_CSS
for x in ('.screen', '#intro{', ' main{', '.stage{'):
    pass
assert '#app#app#app .vpx .vpm{' in PLAYER_CSS and '.vp-on.vpfull' in PLAYER_CSS, PLAYER_CSS[:500]

# ---- JS: the prototype's final code (PROTOTYPES.md 5.3), hooked to the guide's navigation instead of its own router
js = PJS
def jrep(x, y, n=1):
    global js
    assert js.count(x) == n, (x[:100], js.count(x)); js = js.replace(x, y)
a = js.index('const STEPS = ['); b = js.index('const GROUPS = [2, 2, 2];')
js = js[:a] + js[b:]
jrep('const GROUPS = [2, 2, 2];       // Get started · NHS login · GM Early Years App',
     'let STEPS = [], GROUPS = [], SET = null;')
jrep("const $ = id => document.getElementById(id);", "const $ = id => document.getElementById('vp-' + id);")
jrep("const scr = $('screen'), v = $('v'), segs = $('segs'), list = $('list');",
     "let scr = document.createElement('div'); const root = $('root'), v = $('v'), segs = $('segs'), list = $('list');")
# buildStep: the guide's own title box stays as it is (it is the page's header); only the player's parts are drawn
jrep("""  $('stagelab').textContent = S.stage; $('pill').textContent = `Step ${step + 1} of ${STEPS.length}`;
  $('title').textContent = S.title; $('tileicon').innerHTML = S.icon; $('ftileicon').innerHTML = S.icon;""",
     """  $('ftileicon').innerHTML = S.icon;""")
a = js.index("  let k = 0;\n  $('prog').innerHTML"); b = js.index("  segs.innerHTML = CAPS.map(")
js = js[:a] + js[b:]
jrep("  document.title = `Step ${step + 1} of ${STEPS.length} – ${S.title}`;\n", "  v.setAttribute('aria-label', `Clip for step ${step + 1}: ${S.title}`);\n")
# task buttons say the whole instruction to VoiceOver (PLAYER.md 8)
jrep('`<li><button type="button" data-i="${i}">', '`<li><button type="button" data-i="${i}" aria-label="Task ${i + 1} of ${N}: ${CAPS[i]}${(S.notes || [])[i] ? \' \' + S.notes[i] : \'\'}">')
# the hint line lives in the guide's button panel
jrep("  else $('hinttext').textContent = ", "  else hintSet(")
js = re.sub(r"(  else hintSet\(st === 'finished'.*?HINT\.steps);", r"\1);", js, count=1, flags=re.S)
assert 'hintSet(' in js and "$('hinttext')" not in js.split('function route')[0].replace("if (design === '45') $('hinttext')", ''), js[:100]
jrep("const say = text => { $('status').textContent = text; };",
     "const say = text => { $('status').textContent = text; };\nconst hintSet = text => { const h = scr.querySelector && scr.querySelector('.bnav .eyt-hint span'); if (h) h.textContent = text; };")
js = js.replace("scr.classList.contains('full')", "scr.classList.contains('vpfull')").replace("scr.classList.remove('full')", "scr.classList.remove('vpfull')").replace("scr.classList.toggle('full', on)", "scr.classList.toggle('vpfull', on)")
assert "'full'" not in js, re.findall(r".{40}'full'.{20}", js)
jrep("document.querySelector('.cont').addEventListener('click', e => e.preventDefault());\n", "")
jrep("const h = new URL($('next').href).hash; if (h && h !== location.hash) { full(false); location.hash = h; } else closePlayer();",
     "const a = scr.querySelector('.bnav a.nav-next'); if (a) { full(false); a.click(); } else closePlayer();")
# the prototype's router, switch panel and screenshot hook are not ported (PROTOTYPES.md 5.3)
a = js.index('function mark(el, on)'); b = js.index("$('listwrap').addEventListener('scroll', edge);")
js = js[:a] + js[b:]
a = js.index('function setCards(on)'); b = js.index('// ===== Version 12: slow or failed clip')
js = js[:a] + js[b:]
jrep("  window.__v12 = { fail, wait: () => { clipEl.dataset.load = 'wait'; } };   // used only to draw the reference screenshots\n", "")
jrep("const visited = new Set(), completed = new Set();", "const visited = new Set(), completed = new Set(); let curKey = '';")
jrep("const watched = new Set();", "const watched = new Set();\nconst key = () => SET + ':' + step;")
for x in ('visited.has(step)', 'completed.has(step)', 'watched.has(step)', 'visited.add(step)', 'completed.add(step)', 'watched.add(step)'):
    js = js.replace(x, x.replace('(step)', '(key())'))
JS_ATTACH = r"""
// ===== 5.01: the guide opens a video page -> the one player moves into it; leaving it pauses and returns to the Tasks view
const SETS = __SETS__;
const BASE = /\/preview\/[^/]*$/.test(location.pathname) ? '../' : '';
try { JSON.parse(sessionStorage.getItem('vp-visited') || '[]').forEach(k => visited.add(k)); } catch (e) {}
function remember() { try { sessionStorage.setItem('vp-visited', JSON.stringify([...visited])); } catch (e) {} }
function attach(sec) {
  const [set, n] = sec.getAttribute('data-vp').split(':'); const S = SETS[set];
  if (scr !== sec) { detach(); }
  scr = sec; sec.classList.add('vp-on');
  sec.dataset.design = '46'; sec.dataset.layout = 'b'; sec.dataset.pb = 'white'; sec.dataset.pbg = 'ice'; sec.dataset.choice = 'list';
  sec.querySelector('.vph').appendChild(root);
  STEPS = S.steps; GROUPS = S.groups; SET = set; step = +n; design = '46';
  CAPS = STEPS[step].caps; N = CAPS.length;
  buildStep(); delete scr.dataset.inline; scr.classList.remove('vpfull');
  const last = set === 'sign' && step === STEPS.length - 1;
  $('nstep').firstChild.textContent = last ? 'Finish' : 'Next step'; $('tdNext').firstChild.textContent = last ? 'Finish' : 'Next step';
  document.querySelector('#vp-donec .ilbl').textContent = last ? 'You are signed in to the App.' : 'Now do it on your phone.';
  const first = !visited.has(key()); visited.add(key()); remember();
  const C = STEPS[step]; CH = C.ch; DUR = C.dur; held = -1; shownCap = '';
  setPhase(first ? 'overview' : 'steps'); runAll = first; setMode(first, false);
  v.poster = BASE + C.poster; v.src = BASE + C.src; v.load();
  cancelIntro(); runPart = 0; v.currentTime = 0;
  setState('ready');
}
function detach() {
  if (!scr || !scr.classList || !scr.classList.contains('vp-on')) return;
  cancelIntro(); if (!v.paused) { introPause = true; v.pause(); }
  scr.classList.remove('vp-on', 'vpfull'); delete scr.dataset.intro; delete scr.dataset.inline; delete scr.dataset.state;
}
const pages = [...document.querySelectorAll('.stage>.screen.vp-page')];
function sync() { const on = pages.find(p => p.classList.contains('on')); if (on && on !== scr) attach(on); else if (!on) detach(); }
const mo = new MutationObserver(() => sync());
pages.forEach(p => mo.observe(p, { attributes: true, attributeFilter: ['class'] }));
sync();
"""
SETS = {'sign': {'groups': S2['groups'] if isinstance(S2['groups'], list) else [2, 2, 2], 'steps': []}, 'inst': {'groups': [4], 'steps': []}}
for st in S2['steps']:
    SETS['sign']['steps'].append(dict(caps=st['messages'], tasks=st['tasks'], notes=st.get('notes') or [], icon='', ch=st['chapters'], dur=st['duration'],
                                     src=st['clip'] + '?v=' + V, poster=st['poster'] + '?v=' + V, title=st['title'], id=st['page_id'], icon_name=st['icon']))
for st in INS['steps']:
    SETS['inst']['steps'].append(dict(caps=st['messages'], tasks=st['tasks'], notes=st.get('notes') or [], icon='', ch=st['chapters'], dur=st['duration'],
                                     src=st['clip'] + '?v=' + V, poster=st['clip'].replace('.mp4', '.jpg') + '?v=' + V, title=st['title'], id=st['page_id'], icon_name='DL'))
assert [x['id'] for x in SETS['sign']['steps']] == ['step-2', 'step-3', 'step-5', 'step-7', 'step-10', 'step-15'], SETS['sign']['steps']
assert [x['id'] for x in SETS['inst']['steps']] == ['inst-1', 'inst-3', 'inst-4', 'inst-6']
for k in SETS:
    for x in SETS[k]['steps']:
        x['icon'] = ICONS[x.pop('icon_name')]
# cross-check against the prototypes' own data (PROTOTYPES.md: "these match prototype A's and B's STEPS exactly")
for k, f in (('sign', 'prototype'), ('inst', 'prototype-install')):
    pj = open(os.path.join(HO, 'reference', f, 'index.html'), encoding='utf-8').read()
    chs = re.findall(r"new: \{ src: '[^']*', poster: '[^']*', ch: \[([^\]]*)\], dur: ([\d.]+) \}", pj)
    assert [([float(y) for y in c.split(',')], float(d)) for c, d in chs] == [([float(y) for y in x['ch']], float(x['dur'])) for x in SETS[k]['steps']], k
js = js.rstrip()
assert js.endswith('}'), js[-50:]
js = js[:-1] + JS_ATTACH.replace('__SETS__', json.dumps(SETS, ensure_ascii=False)) + '}\n'
assert 'route()' not in js and "location.hash" not in js
PLAYER_JS = '<script>\n/* 5.01 video player (handover/early-years-v17 reference/prototype, PLAYER.md) */\n' + js + '\n</script>\n'

# ---- the video pages
def bars(groups, cur):
    k, out = 0, []
    for g in groups:
        cells = []
        for _ in range(g):
            cells.append('<span class="%s"></span>' % ('d' if 0 <= cur and k < cur else 'c' if k == cur else '')); k += 1
        out.append(cells)
    if len(groups) == 1:
        return '<div class="eyt-prog" aria-hidden="true" style="--n:%d">%s</div>' % (groups[0], ''.join(out[0]))
    return '<div class="eyt-prog eyt-prog--g" aria-hidden="true">' + ''.join('<span class="eyt-g" style="--n:%d">%s</span>' % (g, ''.join(c)) for g, c in zip(groups, out)) + '</div>'
HINT0 = 'Tap Play to watch how it’s done'
def noscript(st, n, of):
    items = ''.join('<li>%s%s</li>' % (html.escape(c), ('<span class="vp-ns-note">%s</span>' % html.escape(nt)) if nt else '')
                    for c, nt in zip(st['caps'], (st['notes'] + [None] * 9)[:len(st['caps'])]))
    return ('<div class="vp-ns"><video controls playsinline muted preload="none" poster="../%s" src="../%s" aria-label="Clip for step %d: %s"></video>'
            '<ol aria-label="Tasks">%s</ol></div>') % (st['poster'], st['src'], n + 1, html.escape(st['title']), items)
for setname, S in SETS.items():
    nsteps = len(S['steps'])
    for n, st in enumerate(S['steps']):
        pid = st['id']; t = get(pid)
        m = re.match(r'<section class="screen gp-screen" id="%s"([^>]*)>\n' % re.escape(pid), t); assert m, pid
        attrs = m.group(1)
        clipname = os.path.basename(st['src'].split('?')[0])[:-4]
        if setname == 'sign':
            src_json = S2['steps'][n]
            attrs = re.sub(r'data-title="[^"]*"', 'data-title="Step %d · %s"' % (n + 1, html.escape(st['title'])), attrs)
            attrs = re.sub(r'aria-label="[^"]*"', 'aria-label="Step %d of %d: %s"' % (n + 1, nsteps, html.escape(st['title'])), attrs)
            head = ('<header class="eyt"><div class="eyt-r1"><span class="eyt-st">%s</span><span class="eyt-pill">Step %d of %d</span></div>'
                    '<div class="eyt-r2"><span class="eyt-tiles" aria-hidden="true"><span class="eyt-t">%s</span></span><h1 class="eyt-h" tabindex="-1">'
                    '<span class="vh">Step %d of %d: </span>%s</h1></div>%s</header>\n') % (
                html.escape(src_json['stage_label']), n + 1, nsteps, tsvg(src_json['icon']), n + 1, nsteps, html.escape(st['title']), bars(S['groups'], n))
            h0 = t.index('<header class="eyt">'); h1 = t.index('</header>\n', h0) + len('</header>\n')
            t = t[:h0] + head + t[h1:]
        t = t.replace(m.group(0), '<section class="screen gp-screen vp-page" id="%s" data-g="%s" data-vp="%s:%d"%s>\n' % (pid, clipname, setname, n, attrs), 1)
        before, so, inner0, after = scroll_parts(t)
        t = before + '<div class="scroll vph">' + noscript(st, n, nsteps) + '</div>' + after
        t = add_hint(t, HINT0, pid).replace('<p class="eyt-hint" aria-hidden="true">', '<p class="eyt-hint" aria-live="off">', 1)
        put(pid, t)
# links around the two retired pages, and the redirects (BUILD-NOTES / HANDOVER 6)
t = get('step-7'); t = t.replace('<a class="nav-btn nav-next" href="#step-8">', '<a class="nav-btn nav-next" href="#step-10">', 1); assert 'href="#step-10"' in t
t = t.replace('<div class="scroll vph">', '<span class="vp-alias" id="step-8" aria-hidden="true"></span><div class="scroll vph">', 1); put('step-7', t)
t = get('step-10'); t = t.replace('<a class="nav-btn nav-back" href="#step-8">', '<a class="nav-btn nav-back" href="#step-7">', 1)
t = t.replace('<a class="nav-btn nav-next" href="#step-12">', '<a class="nav-btn nav-next" href="#step-15">', 1); assert 'href="#step-7"' in t and 'href="#step-15"' in t
t = t.replace('<div class="scroll vph">', '<span class="vp-alias" id="step-12" aria-hidden="true"></span><div class="scroll vph">', 1); put('step-10', t)
t = get('step-15'); t = t.replace('<a class="nav-btn nav-back" href="#step-12">', '<a class="nav-btn nav-back" href="#step-10">', 1); assert 'href="#step-10"' in t; put('step-15', t)
for pid in ('step-8', 'step-12'):
    a, b = sec_span(pid); s = s[:a] + s[b:].lstrip('\n')
assert 'href="#step-8"' not in s and 'href="#step-12"' not in s, re.findall(r'.{80}href="#step-(?:8|12)"', s)
ALIAS_CSS = ('html:not(.jsnav) .stage>.screen:has(>.vp-alias:target){display:flex}'
             'html:not(.jsnav) .stage:has(.vp-alias:target)>#cover{display:none}\n'
             '.vp-alias{position:absolute;width:0;height:0;overflow:hidden}\n')
# s3: the Stage 2 start page (design 68), from prototype A's start page
k = PROTO.index('<div class="screen sintro" id="start"'); e = PROTO.index('<div class="panel">', k)
st0 = PROTO[k:e]
ib = st0[st0.index('<div class="ibody">'):]
ib = ib[:ib.rindex('</div>')]
ib = ib.replace('<img src="../../images/nhs-mark-256.png" alt="" width="34" height="14">', '<img src="%s" alt="" width="34" height="14">' % NHS)
ib = ib.replace('<img class="appicon" src="../../images/app-icon.png" alt="" aria-hidden="true" width="46" height="46">',
                '<img class="appicon" src="%s" alt="" aria-hidden="true" width="46" height="46">' % APP)
ib = re.sub(r'\bid="(partsT|howT|needT)"', r'id="vp-\1"', ib); ib = re.sub(r'aria-labelledby="(partsT|howT|needT)"', r'aria-labelledby="vp-\1"', ib)
assert '../../' not in ib
t = get('s3')
before, so, inner0, after = scroll_parts(t)
t = before + '<div class="scroll vph vps"><div class="vpx">' + ib + '</div></div>' + after
h0 = t.index('<div class="eyt-prog'); h1 = t.index('</header>', h0)
t = t[:h0] + bars([2, 2, 2], -1) + t[h1:]
t = t.replace('<span class="eyt-pill">8 steps</span>', '<span class="eyt-pill">6 steps</span>', 1); assert '6 steps' in t
put('s3', t)
# the one player, parked after the pages until a video page opens
i = s.index('</main>', s.index('id="stage"'))
s = s[:i] + '</main>\n<div id="vp-park" hidden>' + PLAYER + '</div>' + s[i + len('</main>'):]
# the 4.04 gp player is replaced (its script would look for its old markup)
a = s.index('/* 4.04 guided clips: caption synced to the clip'); a = s.rindex('<script', 0, a); b = s.index('</script>', a) + len('</script>')
s = s[:a] + PLAYER_JS + s[b:]
# page counts: 66 pages now
pids_all = re.findall(r'<section class="screen[^"]*" id="([^"]+)"', s)
assert len(pids_all) == 66, len(pids_all)
for k, pid in enumerate(pids_all, 1):
    t = get(pid)
    t2 = re.sub(r'aria-label="Contents \(page \d+ of 67\)"', 'aria-label="Contents (page %d of 66)"' % k, t)
    t2 = re.sub(r'<span class="count">\d+ / 67</span>', '<span class="count">%d / 66</span>' % k, t2)
    if t2 != t: put(pid, t2)
# ================================================================ NHS login step pages with a picture (template I2): 4.16's own pictures (520 px wide, sharper
# than the handover's 450 px copies) shown whole, and 4.16's ".zt" checkbox for "see it bigger"
ZOOM = '<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="6.5"></circle><path d="M20 20l-4.2-4.2M11 8.5v5M8.5 11h5"></path></svg>'
CLOSE = '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"></path></svg>'
for pid in ('step-c', 'step-d', 'step-e', 'step-f', 'step-g', 'step-h'):
    t = get(pid)
    before, so, inner0, after = scroll_parts(t)
    zt = re.search(r'<input type="checkbox" class="zt" id="([^"]+)" aria-label="([^"]+)"/>', inner0)
    img = re.search(r'<img alt="([^"]*)" src="(data:image/[^"]+)" width="(\d+)" height="(\d+)"/>', inner0)
    assert zt and img, pid
    zid, zlabel = zt.group(1), zt.group(2); alt, src, w, h = img.groups()
    ma, m0, hint = ref_main(pid)
    card = re.search(r'<section class="card".*?</section>', m0, re.S).group(0)
    for L in old_links(inner0):
        b0 = '<b>%s</b>' % L['text']
        if b0 in card: card = card.replace(b0, '<a href="%s">%s</a>' % (L['href'], L['text']), 1)
    card = clean_ref(card)
    pill = re.search(r'<span class="eyt-pill">([^<]*)</span>', t).group(1)
    title = re.search(r'<h1 class="eyt-h"[^>]*>(?:<span class="vh">[^<]*</span>)?(.*?)</h1>', t).group(1)
    pic = ('<div class="v5pic"><input type="checkbox" class="zt" id="%s" aria-label="%s"/>'
           '<label class="v5shot" for="%s"><img class="shot" alt="%s" src="%s" width="%s" height="%s"/></label>'
           '<label class="enl" for="%s" aria-hidden="true">%sTap the picture to see it bigger</label>'
           '<label class="v5big" for="%s"><span class="v5big-h"><span class="v5big-t"><b>NHS login · %s</b><span>%s</span></span>'
           '<span class="sbtn v5big-x">%sClose</span></span><img alt="" src="%s" width="%s" height="%s"/>'
           '<span class="v5big-f">Tap anywhere to close</span></label></div>') % (
        zid, zlabel, zid, alt, src, w, h, zid, ZOOM, zid, pill, title, CLOSE, src, w, h)
    body = '<div class="v5m"%s>%s%s</div>' % ((' style="%s"' % re.search(r'style="([^"]*)"', ma).group(1)), card, pic)
    put(pid, add_hint(before + SCRL + body + '</div>' + after, hint, pid))
PIC_CSS = """
P .v5 .v5pic{flex:1 1 0;min-height:0;display:flex;flex-direction:column;align-items:center;gap:6px}
P .v5 .v5pic>.zt{position:absolute;opacity:0;width:1px;height:1px;pointer-events:none}
P .v5 .v5shot{flex:1 1 0;min-height:0;display:flex;justify-content:center;cursor:zoom-in;max-width:100%}
P .v5 .v5shot img.shot{display:block;height:100%;width:auto;max-width:100%;aspect-ratio:520/1126;object-fit:cover;object-position:top}
P .v5 .zt:focus-visible+.v5shot img{outline:3px solid var(--c-accent);outline-offset:3px}
P .v5 label.enl{cursor:pointer;flex-shrink:0}
P .v5 .v5big{display:none;position:fixed;inset:0;z-index:20;flex-direction:column;gap:8px;padding:10px 10px 12px;cursor:zoom-out;
 background:radial-gradient(circle at 8% 18%,rgba(120,190,222,.55),transparent 42%),radial-gradient(circle at 96% 62%,rgba(236,178,202,.38),transparent 38%),linear-gradient(175deg,#D3E6F1,#E1EDF5 55%,#D2E3EE)}
@media (prefers-color-scheme:dark){P .v5 .v5big{background:linear-gradient(175deg,var(--c-bg-1),var(--c-bg-2) 55%,var(--c-bg-3))}}
P .stage>.screen:has(.zt:checked) .v5 .v5big{display:flex}
P .v5 .v5big-h{display:flex;align-items:center;gap:10px;padding:7px 7px 7px 14px;border-radius:20px;background:rgba(var(--rgb-surface),.8);border:1px solid rgba(var(--rgb-edge),.95);box-shadow:0 8px 22px rgba(var(--rgb-shadow),.09)}
P .v5 .v5big-t{flex:1;display:flex;flex-direction:column}
P .v5 .v5big-t b{font-size:13px;color:var(--c-app-ink)}P .v5 .v5big-t span{font-size:16.5px;font-weight:700;color:var(--c-ink)}
P .v5 .v5big-x{min-height:44px;padding:0 14px;font-size:16px}
P .v5 .v5big>img{flex:1;min-height:0;align-self:center;max-width:100%;width:auto;height:100%;object-fit:contain;border-radius:22px;box-shadow:0 18px 40px rgba(var(--rgb-shadow),.22)}
P .v5 .v5big-f{text-align:center;font-size:15px;color:var(--c-text-2)}
"""
# ================================================================ Search (template R) and Add to Home Screen (template P): 4.16's working markup, restyled
for pid in ('search', 'a2hs'):
    t = get(pid); t = t.replace('<div class="scroll">', '<div class="scroll rs5">', 1); assert 'rs5' in t; put(pid, t)
SR = '#app#app#app #search'
SR_CSS = """
§>.scroll.rs5{padding:14px 12px 0!important;display:flex!important;flex-direction:column!important;gap:10px!important;font-family:'Source Sans 3',system-ui,sans-serif!important}
§ .srch-form{position:relative!important;display:flex!important;align-items:center!important;gap:10px!important;height:56px!important;margin:0!important;padding:0 8px 0 16px!important;border-radius:16px!important;
 background:var(--c-surface-solid)!important;border:1.5px solid rgba(var(--rgb-accent),.45)!important;box-shadow:0 0 0 4px rgba(var(--rgb-accent),.08)!important}
§ .srch-form:focus-within{border-color:var(--c-accent)!important;box-shadow:0 0 0 4px rgba(var(--rgb-accent),.18)!important}
§ .srch-ico,§ .srch-mic,§ .srch-q{top:auto!important;bottom:auto!important;left:auto!important;right:auto!important;transform:none!important;margin-top:0!important;margin-bottom:0!important}
§:not(.srch-empty) .srch-topics{display:none!important}
§ .srch-ico{position:static!important;display:grid!important;place-items:center!important;color:var(--c-accent)!important;flex-shrink:0!important}
§ .srch-q{flex:1!important;min-width:0!important;height:100%!important;margin:0!important;padding:0!important;border:0!important;background:none!important;box-shadow:none!important;outline:none!important;
 font:400 18px 'Source Sans 3',sans-serif!important;color:var(--c-ink)!important}
§ .srch-q::placeholder{color:var(--c-text-3)!important;opacity:1}
§ .srch-mic{position:static!important;margin-left:auto!important;width:44px!important;height:44px!important;border-radius:12px!important;display:grid!important;place-items:center!important;border:0!important;
 background:linear-gradient(180deg,#1A86AB,#0E6185)!important;color:#fff!important;flex-shrink:0!important}
§ .srch-mic[hidden]{display:none!important}
§ .srch-mic svg{color:#fff!important;fill:none}
§.mic-on .srch-mic,§ .srch-mic.mic-on{background:#B3261E!important;box-shadow:0 0 0 6px rgba(179,38,30,.18)!important}
§ .srch-status{margin:0 6px!important;font-size:17px!important;line-height:1.45!important;color:var(--c-text)!important}
§ .srch-status strong{color:var(--c-ink)!important}
§ .srch-topics{display:flex!important;flex-direction:column!important;gap:8px!important;margin:0!important}
§ .srch-tk{margin:2px 6px 0!important;font-size:12px!important;font-weight:700!important;letter-spacing:.09em!important;text-transform:uppercase!important;color:var(--c-label)!important}
§ .srch-tl{display:flex!important;flex-wrap:wrap!important;gap:8px!important;margin:0 2px!important}
§ .srch-tp{display:inline-flex!important;align-items:center!important;min-height:44px!important;padding:0 16px!important;border-radius:22px!important;background:var(--c-surface-solid)!important;
 border:1.5px solid rgba(var(--rgb-accent),.4)!important;color:var(--c-accent)!important;font:700 16px 'Source Sans 3',sans-serif!important;text-decoration:none!important;box-shadow:none!important}
§ .srch-res{list-style:none!important;margin:0!important;padding:0!important;border-radius:20px!important;background:rgba(var(--rgb-surface),.94)!important;border:1px solid rgba(var(--rgb-line),.07)!important;
 box-shadow:0 8px 24px rgba(var(--rgb-shadow),.07),inset 0 1px 0 rgb(var(--rgb-hl))!important;overflow-y:auto!important}
§ .srch-res:empty{display:none!important}
§ .srch-res li{margin:0!important;padding:0!important;border:0!important}
§ .srch-res li+li .srch-row{border-top:1px solid rgba(var(--rgb-line),.08)!important}
§ .srch-row{display:flex!important;flex-direction:column!important;gap:1px!important;padding:9px 40px 9px 16px!important;position:relative!important;text-decoration:none!important;background:none!important;border-radius:0!important;box-shadow:none!important}
§ .srch-row::after{content:""!important;position:absolute!important;right:16px!important;top:50%!important;width:8px!important;height:8px!important;border-right:2.4px solid var(--c-chev)!important;border-top:2.4px solid var(--c-chev)!important;transform:translateY(-50%) rotate(45deg)!important;left:auto!important;bottom:auto!important;background:none!important}
§ .srch-t{order:2!important;font:700 17px/1.25 'Source Sans 3',sans-serif!important;color:var(--c-ink)!important}
§ .srch-s{order:1!important;font:700 13px/1.2 'Source Sans 3',sans-serif!important;letter-spacing:.04em!important;text-transform:uppercase!important;color:var(--c-label)!important}
§ .srch-x{order:3!important;font:400 15px/1.3 'Source Sans 3',sans-serif!important;color:var(--c-text-2)!important}
§ mark{background:rgba(255,201,51,.45)!important;color:inherit!important;border-radius:3px;padding:0 1px}
§ .srch-none:not([hidden]){display:flex!important;flex-direction:column!important;gap:10px!important}
§ .srch-nb{display:flex!important;align-items:center!important;justify-content:center!important;min-height:48px!important;border-radius:14px!important;background:var(--c-surface-solid)!important;
 border:1.5px solid rgba(var(--rgb-accent),.45)!important;color:var(--c-accent)!important;font:700 17px 'Source Sans 3',sans-serif!important;text-decoration:none!important;box-shadow:none!important}
""".replace('§', SR)
AH = '#app#app#app #a2hs'
SR_CSS += """
§>.scroll.rs5{padding:14px 12px 0!important;display:flex!important;flex-direction:column!important;gap:10px!important;font-family:'Source Sans 3',system-ui,sans-serif!important}
§ .ah-lead{margin:0 6px!important;font-size:17px!important;line-height:1.45!important;color:var(--c-text)!important}
§ .ah-steps{margin:0!important;padding:0 0 4px!important;border-radius:20px!important;background:rgba(var(--rgb-surface),.94)!important;border:1px solid rgba(var(--rgb-line),.07)!important;
 box-shadow:0 8px 24px rgba(var(--rgb-shadow),.07),inset 0 1px 0 rgb(var(--rgb-hl))!important}
§ .ah-steps>.jr-k{margin:0!important;padding:12px 16px 2px!important;font-size:12px!important;font-weight:700!important;letter-spacing:.09em!important;text-transform:uppercase!important;color:var(--c-label)!important}
§ .ah-list{list-style:none!important;margin:0!important;padding:0!important}
§ .ah-list li{display:flex!important;align-items:center!important;gap:14px!important;min-height:52px!important;padding:6px 16px!important;margin:0!important;border:0!important;font-size:17px!important;color:var(--c-text)!important}
§ .ah-list li+li{border-top:1px solid rgba(var(--rgb-line),.08)!important}
§ .ah-n{flex:0 0 26px!important;width:26px!important;height:26px!important;border-radius:8px!important;display:grid!important;place-items:center!important;color:#fff!important;font:700 14px/1 'Source Sans 3',sans-serif!important;
 background:linear-gradient(160deg,#CC2A63,#A3124F)!important;box-shadow:0 3px 8px rgba(184,18,74,.28),inset 0 1px 0 rgba(255,255,255,.28)!important;border:0!important}
§ .ah-t{flex:1!important;font-size:17px!important;line-height:1.3!important;color:var(--c-text)!important}
§ .ah-b{flex:0 0 34px!important;width:34px!important;height:34px!important;border-radius:10px!important;display:grid!important;place-items:center!important;background:var(--c-sunk)!important;border:1px solid rgba(var(--rgb-line),.08)!important;color:var(--c-accent)!important}
§ .ah-b.ah-add{flex:0 0 auto!important;width:auto!important;height:auto!important;padding:6px 12px!important;border-radius:9px!important;background:var(--c-accent)!important;color:#fff!important;font:700 15px 'Source Sans 3',sans-serif!important;border:0!important}
§ .ah-note{margin:0 6px!important;font-size:15px!important;line-height:1.4!important;color:var(--c-text-2)!important}
§ .ah-done{border-radius:18px!important;padding:12px 16px!important;background:var(--c-good-bg)!important;border:1px solid rgba(var(--rgb-green-line),.3)!important;gap:12px!important;align-items:flex-start!important}
§ .ah-tick{flex:0 0 30px!important;width:30px!important;height:30px!important;border-radius:9px!important;display:grid!important;place-items:center!important;color:#fff!important;background:linear-gradient(160deg,#2C9A5C,#1E7A46)!important}
§ .ah-safari{border-radius:18px!important;padding:12px 16px!important;background:var(--c-note-bg)!important;border:1px solid rgba(var(--rgb-amber-line),.25)!important}
§ .ah-open{display:flex!important;align-items:center!important;justify-content:center!important;min-height:48px!important;margin-top:10px!important;border-radius:14px!important;background:linear-gradient(180deg,#1A86AB,#0E6185)!important;color:#fff!important;font:700 17px 'Source Sans 3',sans-serif!important;text-decoration:none!important}
""".replace('§', AH)
# ---------------------------------------------------------------- old rules that reach into every page (they would win over the new bodies)


# ---------------------------------------------------------------- the old page-body CSS stops at the new bodies
# Every rule of 4.16/5.00 gets ":not(.v5 *)" on its subject, so nothing old (many rules are !important) reaches inside a
# rebuilt page body (.scroll.v5). The new frame (5.00's header.eyt and nav.bnav) is outside .v5, so it is not affected.
def split_top(sel):
    out, depth, cur = [], 0, ''
    for ch in sel:
        if ch in '([': depth += 1
        elif ch in ')]': depth -= 1
        if ch == ',' and depth == 0: out.append(cur); cur = ''
        else: cur += ch
    out.append(cur); return out
PSEUDO_EL = re.compile(r'(::?(?:before|after|placeholder|marker|selection|first-line|first-letter|-webkit-[a-z-]+|backdrop))+$')
def exclude(sel):
    x = sel.strip()
    if not x or x in ('from', 'to') or re.fullmatch(r'[\d.]+%', x): return x
    if re.fullmatch(r'(html|body|:root)(\.[\w-]+)*', x): return x
    m = PSEUDO_EL.search(x)
    if m: return x[:m.start()] + ':not(:is(.v5,.vpx) *)' + x[m.start():]
    return x + ':not(:is(.v5,.vpx) *)'
def exclude_css(css):
    out, i, n = [], 0, len(css)
    while i < n:
        j = css.find('{', i)
        if j < 0: out.append(css[i:]); break
        head = css[i:j]
        m0 = re.match(r'(?:\s+|/\*.*?\*/|\})+', head, re.S)
        if m0 and m0.end() > 0:                  # spaces, comments and closing braces of @media blocks first
            out.append(head[:m0.end()]); i += m0.end(); continue
        h = head.strip()
        if h.startswith('@media') or h.startswith('@supports') or h.startswith('@container') or h.startswith('@layer'):
            out.append(head + '{'); i = j + 1; continue
        # a rule or an at-rule we leave alone: find its closing brace (no nesting inside declarations)
        k = css.index('}', j)
        if h.startswith('@') or h.startswith('/*') and '*/' not in h:
            if h.startswith('@keyframes') or h.startswith('@-webkit-keyframes'):
                depth, e = 0, j
                while True:
                    if css[e] == '{': depth += 1
                    elif css[e] == '}':
                        depth -= 1
                        if depth == 0: break
                    e += 1
                out.append(css[i:e + 1]); i = e + 1; continue
            out.append(css[i:k + 1]); i = k + 1; continue
        lead = head[:len(head) - len(head.lstrip())]
        # closing braces of @media blocks sit before the selector
        pre = ''
        hh = head
        while hh.lstrip().startswith('}'):
            idx = hh.index('}'); pre += hh[:idx + 1]; hh = hh[idx + 1:]
        cm = ''
        while hh.lstrip().startswith('/*'):
            a = hh.index('/*'); b2 = hh.index('*/', a) + 2; cm += hh[:b2]; hh = hh[b2:]
        sels = ','.join(exclude(x) for x in split_top(hh))
        out.append(pre + cm + sels + css[j:k + 1]); i = k + 1
    return ''.join(out)
def exclude_styles():
    global s
    parts, last = [], 0
    for m in re.finditer(r'(<style[^>]*>)(.*?)(</style>)', s, re.S):
        parts.append(s[last:m.start(2)]); parts.append(exclude_css(m.group(2))); last = m.end(2)
    parts.append(s[last:]); s = ''.join(parts)
exclude_styles()

# ================================================================ versions, CSS, write
rep('content="Version 5.00. A screen-by-screen', 'content="Version %s. A screen-by-screen' % V)
i = s.rindex('</style>')
s = s[:i] + BASE + V5CSS + (REV_CSS + Q_CSS + PIC_CSS).replace('P ', P + ' ') + SUM_CSS + HV_CSS + PLAYER_CSS + ALIAS_CSS + SR_CSS + '\n' + s[i:]
open(dst, 'w', encoding='utf-8', newline='\n').write(s)
print('ok', dst, len(s))
for r in REPORT: print('  ', r)
