"""Mock-up 5.52: from mock-up 5.51 (the dark cinema Health Visiting team presentation), two changes asked for by David
on 12 Dec 2026, after trying 5.51 on his iPhone 11:
 1. "When accessing the page the presentation should automatically begin": How it works now moves on by itself.
    A green ring fills round Start's arrow (about 5 seconds, after the rows have come in), then "Which area are you
    in?" comes up. Start goes sooner. It happens when the page is reached and after Clear, not after Back.
 2. "The option find your team should be listed in contents": a "Find your team" row in Contents, in the group
    The guide in 4 stages, after 4 · Support and contacts (it opens the Support and contacts version, s5-hv). To keep
    Contents on one screen, Accessibility and About this guide now share one row (David's choice).
Template: scripts/present552/template.html (from present551). Writes preview/mockup-5.52.html and
releases/GM_Early_Years_App_iPhone_v5.52.html.
usage: python3 scripts/make552.py releases/GM_Early_Years_App_iPhone_v5.51.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.52', '5.51'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


def span(pid):
    m = re.search(r'<section class="screen[^"]*" id="%s"' % re.escape(pid), s)
    assert m, pid
    i = m.start(); depth = 0
    for t in re.finditer(r'<(/?)section\b', s[i:]):
        depth += -1 if t.group(1) else 1
        if depth == 0:
            return i, i + t.end()


# ---------- 1. version ----------
ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = ROW(OLD, '12 Dec 2026', 'Mock-up: Your Health Visiting team opens straight into the presentation (dark cinema design)')
assert s.count(old_row) == 1
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '12 Dec 2026', 'Mock-up: the Health Visiting team presentation begins by itself; Find your team is in Contents') + old_row)

# ---------- 2. the presentation (template 5.52) ----------
TEAMS = json.loads((ROOT / 'scripts' / 'present548' / 'teams.json').read_text(encoding='utf-8'))
guide_fonts = list(dict.fromkeys(f for f in re.findall(r'@font-face\s*\{[^}]*\}', s) if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)))[:2]
assert len(guide_fonts) == 2
tpl = (ROOT / 'scripts' / 'present552' / 'template.html').read_text(encoding='utf-8')
for mark in ('/*FONTS*/', '/*TEAMS*/{}', '/*EMBED*/false'):
    assert tpl.count(mark) == 1, mark
tj = json.dumps(TEAMS, ensure_ascii=False).replace('</', '<\\/')
doc = tpl.replace('/*FONTS*/', '\n'.join(guide_fonts)).replace('/*TEAMS*/{}', tj).replace('/*EMBED*/false', 'true').replace('{{VERSION}}', V)
payload = json.dumps(doc, ensure_ascii=False).replace('</', '<\\/')
a = s.index('<script type="application/json" id="hvt-doc">')
b = s.index('</script>', a) + len('</script>')
s = s[:a] + '<script type="application/json" id="hvt-doc">' + payload + '</script>' + s[b:]
# leaving the page also stops How it works from moving on while it is out of sight
rep("  function close(){ if(!shown()) return; owner=null; ov.classList.add('out');",
    "  function close(){ if(!shown()) return; owner=null; send({act:'hide'}); ov.classList.add('out');")
rep('/* mock-up 5.51: reaching either Health Visiting team page opens the presentation full screen.',
    '/* mock-ups 5.51-5.52: reaching either Health Visiting team page opens the presentation full screen.')

# ---------- 3. Contents: Find your team ----------
a, b = span('contents'); blk = s[a:b]
s5row = re.search(r'<li><a class="li" href="#s5">.*?</a></li>', blk, re.S).group(0)
chev = re.search(r'<svg[^>]*style="color:var\(--c-chev\);flex-shrink:0">.*?</svg>', s5row, re.S).group(0)
PEOPLE = ('<svg aria-hidden="true" focusable="false" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.1" '
          'stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0"><circle cx="9" cy="8" r="3.5"></circle><path d="M2.5 20a6.5 6.5 0 0 1 13 0"></path>'
          '<circle cx="17" cy="9" r="2.8"></circle><path d="M16 14.2a5.5 5.5 0 0 1 6 5.8"></path></svg>')
fyt = (f'<li><a class="li" href="#s5-hv"><span class="t t30">{PEOPLE}</span><span class="tx"><span class="ti">Find your team</span>'
       f'<span class="de">Your Health Visiting team’s number</span></span>{chev}</a></li>')
assert blk.count(s5row) == 1
blk = blk.replace(s5row, s5row + fyt)
about = '<nav class="card cnt" aria-label="About"><ul class="list">'
assert blk.count(about) == 1
blk = blk.replace(about, '<nav class="card cnt" aria-label="About"><ul class="list ab2">')
s = s[:a] + blk + s[b:]

CSS = '''
/* mock-up 5.52: Contents lists Find your team; Accessibility and About this guide share one row to make room */
#app#app#app#app #contents .toc5 .list.ab2{display:grid;grid-template-columns:1fr 1fr}
#app#app#app#app #contents .toc5 .list.ab2 li+li>.li::before{top:9px;bottom:9px;left:0;right:auto;width:1px;height:auto}
#app#app#app#app #contents .toc5 .list.ab2 .li{padding-left:12px!important;padding-right:8px!important;gap:10px!important}
#app#app#app#app #contents .toc5 .list.ab2 .li>svg:last-child{display:none}
#app#app#app#app #contents .toc5 .list.ab2 .ti{line-height:1.15}
@media (max-height:690px) and (min-height:601px){#app#app#app#app #contents .toc5 .lbl.tocg+.card+.lbl.tocg,#app#app#app#app #contents .toc5 .card+.lbl.tocg{margin-top:5px!important}}
'''
rep('</style>\n</head>', CSS + '</style>\n</head>')

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
