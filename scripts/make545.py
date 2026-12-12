"""5.45 (trial), from 5.44. David, 12 Dec 2026: "Yes please" to adding "Before you sign in" to the cover's list.
The cover lists the four stages: Before you sign in, How to sign in, Troubleshooting, Support and contacts.
Nothing else changes, apart from the version number and a revision row.
usage: python3 scripts/make545.py releases/GM_Early_Years_App_iPhone_v5.44.html"""
import sys
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.45', '5.44'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)


ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = ROW(OLD, '12 Dec 2026', 'Before you sign in: the Sign-in check becomes five short checks in a presentation, before How to sign in (from mock-up 5.43)')
assert s.count(old_row) == 1
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '12 Dec 2026', 'Cover: the list now starts with Before you sign in') + old_row)
rep("JSON.parse(d.getElementById('bys-doc').textContent)", "JSON.parse(d.getElementById('bys-doc').textContent)")  # the presentation is unchanged

ICON = ('<svg aria-hidden="true" focusable="false" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.3" '
        'stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="3" width="14" height="18" rx="2.5"/><path d="M9 8l1.5 1.5L13 7M9 14h6M9 17h4"/></svg>')
first = '<ul class="cvx-pts">\n<li><span class="t">'
rep(first, '<ul class="cvx-pts">\n<li><span class="t">' + ICON + '</span>Before you sign in</li>\n<li><span class="t">')
# on the smallest screens the cover card has a fixed height: tighten the four lines so "For families in" still shows
CSS = """
/* 5.45 cover: four lines in the list; on the smallest screens they sit a little closer */
#app#app#app #cover .cvx-pts{margin-top:4px!important}#app#app#app #cover .cvx-fam{margin-top:2px!important}
@media (max-height:600px){#app#app#app #cover .cvx-pts li{height:26px!important}#app#app#app #cover .cvx-pts .t{width:24px!important;height:24px!important;border-radius:7px!important}
  #app#app#app #cover .cvx-pts{margin-top:2px!important}#app#app#app #cover .cvx-fam{margin-top:3px!important}#app#app#app #cover h1{margin-top:1px!important}}
"""
rep('</style>\n</head>', CSS + '</style>\n</head>')
for o in ('releases/GM_Early_Years_App_iPhone_v5.45.html', 'preview/index.html'):
    open(o, 'w', encoding='utf-8').write(s)
print('written', V, 'from', OLD)
