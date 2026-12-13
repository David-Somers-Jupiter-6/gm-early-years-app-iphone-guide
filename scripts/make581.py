"""Mock-up 5.81: from mock-up 5.80. David, 13 Dec 2026: "And find your team. That should be part of support contacts, not a
separate find your team thing, or at least not for now."

 - The start of the guide no longer stops at "Your Health Visiting team" (Find your team): the welcome and How this guide works
   go straight on to Before you sign in, and Before you sign in's Back goes to How this guide works.
 - Contents: the separate "Find your team" row has gone; "Before you start" now says "Introduction and how this guide works".
   Your Health Visiting team is in Support Contacts (stage 4), as before.
 - Every other way in goes to Support Contacts' Your Health Visiting team: Before you sign in's two "Find your Health Visiting
   team" links, Check your NHS login's "If your details differ" button, and Search's shortcut. The old page's address (#hv)
   opens it too.
 - The page counter: the guide has 51 pages in order (was 52), so pages from Before you sign in on count one less.
The old page stays in the file, out of the way, so it can come back later.
Writes preview/mockup-5.81.html and releases/GM_Early_Years_App_iPhone_v5.81.html.
usage: python3 scripts/make581.py releases/GM_Early_Years_App_iPhone_v5.80.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.81', '5.80'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.80</span>.*?</li>', s).group(0)
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: Find your team is only in Support Contacts; the start goes straight to Before you sign in') + old_row)


def sec(i):
    """one page, sliced by its id (never a pattern that runs across pages)"""
    m = re.search(r'<section class="screen[^"]*" id="' + re.escape(i) + '"', s); a = m.start()
    n = re.search(r'<section class="screen[^"]*" id="', s[a + 10:]); b = a + 10 + n.start() if n else len(s)
    return a, b


def in_sec(i, x, y, n=1):
    global s
    a, b = sec(i); part = s[a:b]
    assert part.count(x) == n, (i, x[:80], part.count(x)); s = s[:a] + part.replace(x, y) + s[b:]


NEXT_HV = '<a class="nav-btn nav-next" href="#hv">'
in_sec('intro', NEXT_HV, '<a class="nav-btn nav-next" href="#bys">')
in_sec('how', NEXT_HV, '<a class="nav-btn nav-next" href="#bys">')
in_sec('bys', '<a class="nav-btn nav-back" href="#hv">', '<a class="nav-btn nav-back" href="#how">')
in_sec('step-h-tip', '<a class="pbtn" href="#hv">', '<a class="pbtn" href="#s5-hv">')
# Contents: the separate row goes; Before you start says what it holds now
a, b = sec('contents'); part = s[a:b]
i = part.index('<span class="ti">Find your team</span>'); la = part.rfind('<li>', 0, i); lb = part.index('</li>', i) + 5
assert part[la:lb].count('href="#s5-hv"') == 1
part = part[:la] + part[lb:]
assert part.count('Introduction and your Health Visiting team') == 1
part = part.replace('Introduction and your Health Visiting team', 'Introduction and how this guide works')
s = s[:a] + part + s[b:]
# Search's shortcut
rep('<a class="srch-tp" href="#hv">Find your Health Visiting team</a>', '<a class="srch-tp" href="#s5-hv">Find your Health Visiting team</a>')

# the page counter: 51 pages in order; pages after the old one count one less
hv_n = int(re.search(r'<span class="count">(\d+) / 52</span>', s[sec('hv')[0]:sec('hv')[1]]).group(1))
def renum(m):
    n = int(m.group(1)); return f'<span class="count">{n - 1 if n > hv_n else n} / 51</span>'
n52 = len(re.findall(r'<span class="count">\d+ / 52</span>', s)); assert n52 >= 50, n52
s = re.sub(r'<span class="count">(\d+) / 52</span>', renum, s)

# the old address opens Your Health Visiting team in Support Contacts
rep('</body>', "<script>/* from 5.81: Find your team is only in Support Contacts: the old page's address opens it there */\n"
               "(function(){ function to(){ if(location.hash==='#hv') location.replace('#s5-hv'); } to(); window.addEventListener('hashchange',to); })();</script>\n</body>")

# Before you sign in's two links
tag = '<script type="application/json" id="bys-doc">'
a = s.index(tag) + len(tag); b = s.index('</script>', a); d = json.loads(s[a:b])
assert d.count("GUIDE+'#hv']") == 2; d = d.replace("GUIDE+'#hv']", "GUIDE+'#s5-hv']")
s = s[:a] + json.dumps(d, ensure_ascii=False).replace('</', '<\\/') + s[b:]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB; old page was', hv_n, '; counts renumbered', n52)
