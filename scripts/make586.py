"""5.86 (mock-up): the old page order back. David, 14 Dec 2026: "after the welcome and the handy tip, it then goes to the
Health Visiting team ... after you've done the Health Visiting team ... we need a transition page, which is help me sign in
... Make it professional. And then once we get to the account holder, it's just as it is."
 - Welcome: the third part (How can we help?) leaves it; Welcome and A handy tip are Part 1 and Part 2 of 2.
 - Welcome and How this guide works -> Your Health Visiting team (#hv, back in the flow; the 5.81 redirect is removed).
 - Your Health Visiting team -> the new page Help me sign in (#signin) -> Before you sign in (#bys); Back runs the other way.
 - Help me sign in says why we check first and what the two parts are, in the same look as Before you sign in.
 - Page counter: 53 pages in order (hv is page 5, Help me sign in page 6, the rest from Before you sign in on +2).
usage: python3 scripts/make586.py releases/GM_Early_Years_App_iPhone_v5.85.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.86', '5.85'
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)
def get(i):
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); return json.loads(s[a:s.index('</script>', a)])
def put(i, h):
    global s
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); b = s.index('</script>', a)
    s = s[:a] + json.dumps(h, ensure_ascii=False).replace('</', '<\\/') + s[b:]
def sec(i):
    k = s.index(f'id="{i}"'); j = s.rfind('<section', 0, k); e = s.find('<section class="screen"', k)
    return j, s.rindex('</section>', j, e) + 10   # to the page's last </section> (pages can hold inner sections)
def in_sec(i, a, b, n=1):
    global s
    x, y = sec(i); p = s[x:y]; assert p.count(a) == n, (i, a, p.count(a)); s = s[:x] + p.replace(a, b) + s[y:]

# version
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k; s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
for d_id in ('wel-doc', 'tsh-doc', 'sup-doc', 'nhs-doc', 'chk-doc', 'gmd-doc', 'hvt-doc'):
    d = get(d_id); assert d.count(f' · {OLD} · ') == 1, d_id
    d = d.replace(f' · {OLD} · ', f' · {V} · '); d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d); put(d_id, d)

# 1. Welcome: two parts
d = get('wel-doc')
a = d.index(', {"tk": "Part 3", "title": "How can we help?"'); depth = 0
for j in range(a + 2, len(d)):
    depth += {'{': 1, '}': -1}.get(d[j], 0)
    if depth == 0: break
d = d[:a] + d[j + 1:]
for x, y in (('Part 1 of 3', 'Part 1 of 2'), ('Part 2 of 3', 'Part 2 of 2')):
    assert d.count(x) == 1, x; d = d.replace(x, y)
put('wel-doc', d)

# 2. the order: intro/how -> hv -> signin -> bys
x, y = sec('intro'); p = s[x:y]; assert p.count('href="#bys"') == 1, p.count('href="#bys"'); s = s[:x] + p.replace('href="#bys"', 'href="#hv"') + s[y:]
in_sec('how', 'nav-next" href="#bys"', 'nav-next" href="#hv"')
in_sec('hv', 'nav-back" href="#how"', 'nav-back" href="#intro"')
in_sec('hv', 'nav-next" href="#bys"', 'nav-next" href="#signin"')
in_sec('bys', 'nav-back" href="#how"', 'nav-back" href="#signin"')
r = re.search(r"<script>/\* from 5\.81: Find your team is only in Support Contacts.*?</script>", s, re.S); assert r; s = s[:r.start()] + s[r.end():]

# 3. page counters: hv 5, signin 6, the rest from 5 on +2 -> 53 (and the Contents button's 'page N of 52' -> 54)
hx, hy = sec('hv'); hv_n = int(re.search(r'<span class="count">(\d+) / 51</span>', s[hx:hy]).group(1))
hv_p = int(re.search(r'\(page (\d+) of 52\)', s[hx:hy]).group(1))
hv_old_p = hv_p; hv_p = hv_n + 1   # aria counts the cover too: hv is page 6, Help me sign in 7
def renum(t):
    t = re.sub(r'<span class="count">(\d+) / 51</span>', lambda m: f'<span class="count">{int(m.group(1)) + 2 if int(m.group(1)) >= hv_n else m.group(1)} / 53</span>', t)
    return re.sub(r'\(page (\d+) of 52\)', lambda m: f'(page {int(m.group(1)) + 2 if int(m.group(1)) >= hv_p else m.group(1)} of 54)', t)
s = s[:hx] + renum(s[:hx][-0:] if False else '') + s[hx:]  # no-op keeps positions
s = renum(s[:hx]) + s[hx:hy].replace(f'{hv_n} / 51', f'{hv_n} / 53').replace(f'(page {hv_old_p} of 52)', f'(page {hv_p} of 54)') + renum(s[hy:])
assert ' / 51</span>' not in s and 'of 52)' not in s

# 4. the new page, in the look of Before you sign in
bx, by = sec('bys'); b = s[bx:by]
b = b.replace('id="bys"', 'id="signin"', 1)
b = re.sub(r'\s(id)="(?!signin")[^"]*"', '', b)
b = b.replace('Section 3 · Before you sign in', 'Section 3 · Help me sign in').replace('data-title="Before you sign in"', 'data-title="Help me sign in"').replace('aria-label="Before you sign in"', 'aria-label="Help me sign in"')
b = b.replace('<span class="st-n">Stage 1 · </span>Before you sign in', 'Next section').replace('<span class="eyt-pill">5 checks</span>', '<span class="eyt-pill">2 parts</span>')
b = b.replace('<h1 class="eyt-h" tabindex="-1">Before you sign in</h1>', '<h1 class="eyt-h" tabindex="-1">Help me sign in</h1>')
b = re.sub(r'<p class="lead bys-lead">.*?</p>', '<p class="lead bys-lead">Most sign-in problems come from a few simple things. We check those first, then show you each sign-in screen.</p>', b, flags=re.S)
b = re.sub(r'<ol class="bys-list".*?</ol>', '<ol class="bys-list" aria-label="The two parts"><li><i style="--a:#EE5A92">1</i><span>Before you sign in: 5 quick checks</span></li><li><i style="--a:#4FA6F2">2</i><span>How to sign in: each screen in turn</span></li></ol>', b, flags=re.S)
b = re.sub(r'<button type="button" class="bys-main"(.*?)<span class="bys-tx">.*?</button>', lambda m: '<a class="bys-main" href="#bys"' + re.sub(r'\saria-haspopup="dialog"', '', m.group(1)) + '<span class="bys-tx"><b>Start with the checks</b><small>About 3 minutes</small></span></a>', b, flags=re.S)
b = re.sub(r'<button type="button" class="bys-again".*?</button>', '', b, flags=re.S)
b = b.replace('Tap Start the checks, or Next to sign in', 'Tap Start with the checks, or Next')
b = b.replace('nav-back" href="#signin"', 'nav-back" href="#hv"').replace('nav-next" href="#s3"', 'nav-next" href="#bys"')
b = re.sub(r'<span class="count">\d+ / 53</span>', f'<span class="count">{hv_n + 1} / 53</span>', b)
b = re.sub(r'\(page \d+ of 54\)', f'(page {hv_p + 1} of 54)', b)
for must in ('Help me sign in', 'href="#bys"', 'nav-back" href="#hv"', f'{hv_n + 1} / 53'): assert must in b, must
assert 'bys-open' not in b and 'bys-again' not in b
s = s[:bx] + b + '\n' + s[bx:]

# the Contents button's spoken page number now matches the counter on every page (it was one ahead from 5.81)
def match_aria(m):
    p = m.group(0); c = re.search(r'class="count">(\d+) / 53<', p)
    return re.sub(r'\(page \d+ of 54\)', f'(page {c.group(1)} of 53)', p) if c else p
s = re.sub(r'<a class="menu-btn"[^>]*>.*?</a>', match_aria, s, flags=re.S)
assert 'of 54)' not in s, s.count('of 54)')

# the new page wears Before you sign in's look: the outer-page CSS rules for #bys's card (.bys-*) also cover #signin
SEL = re.compile(r'#bys(?![\w-])')
def css(block):
    def one(m):
        sel, body = m.group(1), m.group(2)
        parts = [x for x in sel.split(',')]
        add = [SEL.sub('#signin', x) for x in parts if SEL.search(x) and '.bys-' in x and '.bys-pres' not in x and '.bys-lead' not in x]   # the card's look only, not the page's presentation states
        return (sel + ',' + ','.join(add) if add else sel) + '{' + body + '}'
    return re.sub(r'([^{}]+)\{([^{}]*)\}', one, block)
out, pos, nfix = [], 0, 0
for m in re.finditer(r'<style[^>]*>(.*?)</style>', s, re.S):
    if SEL.search(m.group(1)):
        out.append(s[pos:m.start(1)]); out.append(css(m.group(1))); pos = m.end(1); nfix += 1
s = ''.join(out) + s[pos:]
assert nfix >= 1, nfix

# 5. revision history
m = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.85</span>', s); assert m
s = s[:m.start()] + (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">14 Dec 2026</span>'
    '<span class="rv5-p">Mock-up: the old page order back. Welcome and A handy tip, then Your Health Visiting team, then a new page, '
    'Help me sign in, then Before you sign in. How can we help? is no longer in the Welcome</span></span></div></li>') + s[m.start():]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB', 'hv', hv_n, hv_p)
