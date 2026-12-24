#!/usr/bin/env python3
"""6.88 / 6.89 mock-ups: the whole guide in one menu design (arg 6.88 or 6.89).

David, 24 Dec 2026, after the three ideas for How can we help? (6.85 boxes, 6.86 featured, 6.87 one list):
"Using those styles, create complete mock-ups using 6.85 design and a mock-up with the 6.87 design."
Read as: every choosing screen in the guide follows the one design, not only How can we help?.
  6.88 = mock-up 6.85 + the other choosing screens as **boxes**
  6.89 = mock-up 6.87 + the other choosing screens as **one list** (rows in white blocks, a fine line between)

The choosing screens, and what each mock-up does to them (Professional look; Classic pages are not changed):
  How can we help?   (Welcome, part 4)        already done in the mock-up this one is built from
  Support Contacts   (`#sup-doc`)             drawn by the same `mnHTML()` as How can we help? (the part gets `menu`):
                                              Start here + Your Health Visiting team, More support + the other three
  Troubleshooter     (`#sig-doc`, two parts)  its two cards restyled (style rules only: the Done / To do states stay)
  App Support        (`#gmd-doc`, 3 choices)  its cards restyled (style rules only)
  Troubleshooting    (page `s4`)              6.88: stays as boxes (it was the model for 6.85). 6.89: rows in one block
  Getting set up     (page `s4-set`)          6.88: three boxes under their labels. 6.89: stays as rows in blocks
  NHS login problems, GM Early Years App, Contents: rows in blocks in both. Ten, seven and eight choices cannot be
                                              boxes and still fit one screen (rule 5), so the boxes design keeps rows
                                              for a long list.
One sign per place, wherever it is listed (David asked for these two on How can we help?): Your Health Visiting team =
the NHS mark; How to sign in = the App icon. So: Contents (two rows), GM Early Years App's Support Contacts row,
Support Contacts.
In every restyled card: the name in Source Sans 3 700 (was Montserrat 800), the sign on the App's magenta (no green,
amber or purple), a plain chevron (no arrow circle), Start here in the App's magenta (no yellow).
Answer tiles (`#gmd-doc`, `#nls-doc`): the names in Source Sans 3; the purple email sign is magenta.

Not changed: the cover, Search, Settings, Find your team (its choices are plain rows already), the problem pages, the
step videos, any words (Support Contacts' lines are the same words, set on two fixed lines), where anything leads.

Check: scripts/check_complete_688.py URL   (must fail on 6.85 / 6.87)
Writes preview/mockup-V.html only. The trial (6.79) and live (6.22) are untouched.
usage: python3 scripts/make688.py preview/mockup-6.85.html 6.88      (6.89: preview/mockup-6.87.html)"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from search_words import entries

V = sys.argv[2]
OLD, IDEA = {'6.88': ('6.85', 'a'), '6.89': ('6.87', 'c')}[V]
src = open(sys.argv[1], encoding='utf-8').read()
BOX = IDEA == 'a'


def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:90], s.count(a)); return s.replace(a, b)


PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'


def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))


def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)


def words(d):
    m = re.search(r'var W_\s*=\s*', d); W, n = json.JSONDecoder().raw_decode(d[m.end():]); return W, m.end(), n


def setwords(d, W, a, n):
    return d[:a] + json.dumps(W, ensure_ascii=False) + d[a + n:]


def secrep(s, sid, a, b, n=1):                 # rule 8: one page at a time, sliced by its id
    i = s.index('<section class="screen" id="%s"' % sid); j = s.index('</section>', i)
    page = s[i:j]; assert page.count(a) == n, (sid, a[:70], page.count(a)); return s[:i] + page.replace(a, b) + s[j:]


out = src
w = get(out, 'wel-doc')
Ww = words(w)[0]
assert Ww['parts'][3].get('menu') == IDEA, 'the mock-up this is built from is not idea ' + IDEA

# ================================================================== 1. Support Contacts: the same drawing as How can we help?
MENUCSS = re.search(r'<style>/\* %s mock-up: How can we help\? in the website.s own colours.*?</style>' % re.escape(OLD), w, re.S).group(0)   # not the 6.65 block, whose comment carries the version too
assert '.mnw{' in MENUCSS and '.mn-bx{' in MENUCSS
MNFN = w[w.index('function mnHTML(P){'):w.index('function fit(){')]
MNFN = rep(MNFN, "'<span class=\"mn-t '+o.ic+'\">'+MNI[o.ic]+'</span>'", "'<span class=\"mn-t '+o.ic+'\">'+(MNI[o.ic]||svg(ICONS[o.ic]))+'</span>'")   # any of the doc's own signs
SUPCSS = r'''<style>/* @V@ mock-up: Support Contacts in the same design as How can we help? */
.mn-x small span{display:block;white-space:nowrap}
.mn-t.formats svg{width:54%;height:54%}
.mnv-a .mn-bx{min-height:84px}
.mnv-c .mn-r{min-height:80px}
.mn.tight.mnv-a .mn-bx{min-height:76px}.mn.tight.mnv-c .mn-r{min-height:72px}
.mn.tight2.mnv-a .mn-bx{min-height:70px;padding-top:4px;padding-bottom:4px}.mn.tight2.mnv-c .mn-r{min-height:68px;padding-top:4px;padding-bottom:4px}
.mn.tight2 .mn-x small{line-height:1.22}
</style>'''.replace('@V@', V)
d = get(out, 'sup-doc')
W, a, n = words(d)
P = W['parts'][0]
assert [o['t'] for o in P['opts']] == ['Your Health Visiting team', 'NHS login Support', 'GM Early Years App Support', 'Other formats'], P['opts']
assert [o['go'] for o in P['opts']] == ['s5-hv', 's5-2', 's5-gmdp', 'a11y'] and P.get('rec') == 'Start here', P
LINES = [['Your App account', 'and your Activation Link.'], ['Setting up or signing in', 'to NHS login.'], ['Help with the App,', 'once NHS login works.'], None]
for o, ic, lab, d2 in zip(P['opts'], ['nhs', 'nhs', 'app', 'formats'], ['Start here', 'More support', None, None], LINES):
    o['ic'] = ic; o.pop('c', None)
    if lab: o['l'] = lab
    if d2:
        assert ' '.join(d2) == o['d'], (d2, o['d'])                 # the same words, on two fixed lines
        o['d2'] = [d2[0], d2[1].rstrip('.')]
P['menu'] = IDEA
d = setwords(d, W, a, n)
d = rep(d, " if(P.ask){ h+='<div class=\"scr ask\" data-s=\"p'+p+'\">",
        " if(P.ask&&P.menu){ h+='<div class=\"scr ask mn mnv-'+P.menu+'\" data-s=\"p'+p+'\"><div class=\"in\"><div class=\"mnw\" role=\"group\" aria-label=\"'+esc(P.title)+'\">'+mnHTML(P)+'</div></div></div>'; return; }   /* " + V + " */\n"
        " if(P.ask){ h+='<div class=\"scr ask\" data-s=\"p'+p+'\">")
d = rep(d, '\nfunction fit(){', '\n' + MNFN + 'function fit(){')
d = rep(d, "$$('.hc',nw).forEach(function(c){ c.classList.remove('sel'); });", "$$('.hc,.mnb',nw).forEach(function(c){ c.classList.remove('sel'); });")
d = rep(d, "$('.hc',nw).focus({preventScroll:true});", "$('.hc,.mnb',nw).focus({preventScroll:true});")
d = rep(d, "var c=$('.scr.on .hc[data-go=\"'+id+'\"]');", "var c=$('.scr.on .hc[data-go=\"'+id+'\"],.scr.on .mnb[data-go=\"'+id+'\"]');")
d = rep(d, "hc=e.target.closest('.hc[data-go],.tile[data-go]');", "hc=e.target.closest('.hc[data-go],.tile[data-go],.mnb[data-go]');")
d = rep(d, '</head>', MENUCSS + SUPCSS + '</head>')
out = put(out, 'sup-doc', d)

# ================================================================== 2. the Troubleshooter's and App Support's cards (style rules only)
CHEV = "<span class=\"hc-a\">'+svg('<path d=\"M9 6l6 6-6 6\"/>')+'</span>"
CARDS = r'''<style>/* @V@ mock-up: this screen's cards in the website's own look (@IDEA@): names in Source Sans 3, signs on the App's
   magenta, a plain chevron, Start here in magenta. Professional look only. */
html[data-skin="pro"] .hc{min-height:82px;padding:9px 10px 9px 12px;gap:12px;border-radius:20px;background:rgba(255,255,255,.94);box-shadow:0 8px 24px rgba(15,42,61,.08),inset 0 1px 0 #fff}
html[data-skin="pro"] .hc .hc-t b{font-family:"Source Sans 3",system-ui,sans-serif;font-weight:700;font-size:19px;line-height:1.22;letter-spacing:0;color:#0F2A3D}
html[data-skin="pro"] .hc .hc-t small{margin-top:1px;font-size:16px;line-height:1.3}
@media (max-width:389px){html[data-skin="pro"] .hc .hc-t small{font-size:15.5px}}
html[data-skin="pro"] .hc .hc-i{--icc:#D4306C;width:48px;height:48px}
html[data-skin="pro"] .hc .hc-i svg{width:24px;height:24px}
html[data-skin="pro"] .hc .hc-a,html[data-skin="pro"] .hc.rec .hc-a{display:grid;width:14px;height:14px;background:none;color:#7A8A96}
html[data-skin="pro"] .hc .hc-a svg{width:14px;height:14px;stroke-width:2.8}
html[data-skin="pro"] .hc.rec,html[data-skin="pro"] .hc.rd.rec{background:rgba(255,255,255,.94);box-shadow:0 8px 24px rgba(15,42,61,.08),inset 0 1px 0 #fff}
html[data-skin="pro"] .hc.rec::after{background:#A3124F;color:#fff}
html[data-skin="pro"] .hc.sel,html[data-skin="pro"] .hc.rd.sel{background:#EAF2FB;box-shadow:inset 0 0 0 2.5px #0E6185}
html[data-skin="pro"] .hc.rd{padding:9px 10px 9px 12px;gap:12px}
html[data-skin="pro"] .hc.rd .rd-n,html[data-skin="pro"] .hc.rd.rec:not([class*="st-"]) .rd-n{width:48px;height:48px;border-radius:14px;color:#fff;background:linear-gradient(160deg,#CC2A63,#A3124F);box-shadow:0 3px 8px rgba(184,18,74,.28),inset 0 1px 0 rgba(255,255,255,.28)}
html[data-skin="pro"] .hc.rd[class*="st-"] .rd-n{box-shadow:0 3px 8px rgba(15,42,61,.18),inset 0 1px 0 rgba(255,255,255,.28)}
html[data-skin="pro"] .hc.rd .hc-t small{margin-top:1px}
html[data-skin="pro"] .ask.tight2 .hc .hc-i,html[data-skin="pro"] .ask.tight2 .hc.rd .rd-n{width:42px;height:42px;border-radius:12px}
html[data-skin="pro"] .ask.tight .hc{min-height:72px;padding-top:7px;padding-bottom:7px}
html[data-skin="pro"] .ask.tight2 .hc{min-height:0;padding-top:6px;padding-bottom:6px}
/* answer tiles: the same letters */
html[data-skin="pro"] .tile b{font-family:"Source Sans 3",system-ui,sans-serif;font-weight:700;font-size:18px;line-height:1.2;letter-spacing:0}
html[data-skin="pro"] .tile.ml .ci{background-color:#C2255C}
'''
LISTCSS = r'''/* one list: the cards are rows in one white block, a fine line between */
html[data-skin="pro"] .scr.ask .hcs{gap:0;padding-top:0;margin-top:14px;border-radius:20px;background:rgba(255,255,255,.94);box-shadow:0 8px 24px rgba(15,42,61,.08),inset 0 1px 0 #fff}
html[data-skin="pro"] .road .rd-list{margin-top:16px}
html[data-skin="pro"] .hc,html[data-skin="pro"] .hc.rec,html[data-skin="pro"] .hc.rd.rec{min-height:74px;border-radius:0;background:transparent;box-shadow:none}
html[data-skin="pro"] .hcs>.hc:first-child{border-radius:20px 20px 0 0}html[data-skin="pro"] .hcs>.hc:last-child{border-radius:0 0 20px 20px}
html[data-skin="pro"] .hcs>.hc:only-child{border-radius:20px}
html[data-skin="pro"] .hcs>.hc~.hc::before{content:"";position:absolute;left:69px;right:0;top:0;height:1px;background:rgba(15,42,61,.13)}
html[data-skin="pro"] .hc .hc-i,html[data-skin="pro"] .hc.rd .rd-n,html[data-skin="pro"] .hc.rd.rec:not([class*="st-"]) .rd-n{width:44px;height:44px;border-radius:13px}
html[data-skin="pro"] .hc .hc-i svg{width:22px;height:22px}
html[data-skin="pro"] .hc.sel,html[data-skin="pro"] .hc.rd.sel{background:#EAF2FB;box-shadow:inset 0 0 0 2.5px #0E6185}
html[data-skin="pro"] .ask.tight .hc{min-height:66px}
'''
CARDS = (CARDS + ('' if BOX else LISTCSS) + '</style>').replace('@V@', V).replace('@IDEA@', 'boxes' if BOX else 'one list')
for doc in ('sig-doc', 'gmd-doc'):
    d = get(out, doc)
    k = d.count("<span class=\"hc-a\">'+svg(ARR)+'</span>"); assert k >= 1, (doc, k)
    d = d.replace("<span class=\"hc-a\">'+svg(ARR)+'</span>", CHEV)
    if doc == 'gmd-doc':                                           # the title's ring: the App's magenta, not purple
        W, a, n = words(d); assert W['parts'][0]['acc'] == ['#A68CF6', '166,140,246'], W['parts'][0].get('acc')
        W['parts'][0]['acc'] = ['#D4306C', '212,48,108']; d = setwords(d, W, a, n)
    d = rep(d, '</head>', CARDS + '</head>')
    out = put(out, doc, d)
d = get(out, 'nls-doc')
d = rep(d, '</head>', '<style>/* ' + V + ' mock-up: answer tiles in the same letters as the menus */\nhtml[data-skin="pro"] .tile b{font-family:"Source Sans 3",system-ui,sans-serif;font-weight:700;font-size:18px;line-height:1.2;letter-spacing:0}\n</style></head>')
out = put(out, 'nls-doc', d)

# ================================================================== 3. the fixed pages
NHST = '<span class="t %s logo"><span class="v5-nhs" aria-hidden="true"></span></span>'
APPT = '<span class="t t30 mk-app" aria-hidden="true"><span class="v5-appi"></span></span>'


def retile(page, href, was, new):              # the icon tile at the start of one row, replaced where it stands
    a1, a2 = '<a class="li" href="%s">' % href, '<a class="li cmp" href="%s">' % href
    assert page.count(a1) + page.count(a2) == 1, (href, page.count(a1), page.count(a2))
    i = page.index(a1 if a1 in page else a2)
    j = page.index('<span class="tx">', i); k = page.index('<span class="t ', i); assert k < j and page[k:].startswith(was), page[k:k + 60]
    return page[:k] + new + page[j:]


i = out.index('<section class="screen" id="contents"'); j = out.index('</section>', i); page = out[i:j]
page = retile(page, '#hv', '<span class="t t30">', NHST % 't30')
page = retile(page, '#s3', '<span class="t t30">', APPT)
out = out[:i] + page + out[j:]
i = out.index('<section class="screen" id="s4-gm"'); j = out.index('</section>', i); page = out[i:j]
page = retile(page, '#s5-hv', '<span class="t t34">', NHST % 't34')
out = out[:i] + page + out[j:]

S4 = ':where(html:not([data-skin="classic"])) #app#app#app .stage>#s4.screen .v5'
ST = ':where(html:not([data-skin="classic"])) #app#app#app .stage>#s4-set.screen .v5 .tsg'
PAGECSS = '<style>/* ' + V + ' mock-up: one sign per place. The App icon in a Contents row */\n' \
    '#app#app#app .v5 .t.mk-app{background:none!important;border:0!important;padding:0!important;overflow:hidden;box-shadow:0 2px 6px rgba(var(--rgb-shadow),.15)!important}\n' \
    '#app#app#app .v5 .t.mk-app>.v5-appi{width:100%!important;height:100%!important;margin:0!important;border-radius:0!important;box-shadow:none!important}\n'
if BOX:
    PAGECSS += '/* Getting set up: three boxes under their labels, as Troubleshooting (not in Classic pages). f1 to f3 give room on shorter screens. */\n' + '\n'.join([
        ST + ' nav.card{background:none!important;border:0!important;box-shadow:none!important;border-radius:0!important;overflow:visible!important}',
        ST + ' .list{display:grid;gap:10px}',
        ST + ' .list li>.li.cmp{min-height:82px!important;padding:9px 10px 9px 12px!important;gap:12px!important;border-radius:20px;background:rgba(var(--rgb-surface),.94);border:1px solid rgba(var(--rgb-line),.07);box-shadow:0 8px 24px rgba(var(--rgb-shadow),.08),inset 0 1px 0 rgb(var(--rgb-hl))}',
        ST + ' .list li+li>.li::before{display:none}',
        ST + ' .li>.t.t34:first-child{width:48px;height:48px;border-radius:14px;margin:0}',
        ST + ' .t34 svg{width:26px;height:26px}',
        ST + ' .li>.v5-appi:first-child{width:48px!important;height:48px!important;border-radius:14px!important;margin:0!important}',
        ST + ' .li .ti{font-size:19px;line-height:1.22}',
        ST + ' .li .de{font-size:16px;line-height:1.3;margin-top:1px}',
        ':where(html:not([data-skin="classic"])) #app#app#app .stage>#s4-set.screen.f1 .v5 .tsg .list li>.li.cmp{min-height:74px!important;padding-top:7px!important;padding-bottom:7px!important}',
        ':where(html:not([data-skin="classic"])) #app#app#app .stage>#s4-set.screen.f2 .v5 .tsg .list{gap:8px}',
        ':where(html:not([data-skin="classic"])) #app#app#app .stage>#s4-set.screen.f2 .v5 .tsg .list li>.li.cmp{min-height:68px!important;padding-top:6px!important;padding-bottom:6px!important}',
        ':where(html:not([data-skin="classic"])) #app#app#app .stage>#s4-set.screen.f3 .v5 .tsg .list li>.li.cmp{min-height:62px!important;padding-top:5px!important;padding-bottom:5px!important}',
        ':where(html:not([data-skin="classic"])) #app#app#app .stage>#s4-set.screen.f3 .v5 .tsg .li>.t.t34:first-child,:where(html:not([data-skin="classic"])) #app#app#app .stage>#s4-set.screen.f3 .v5 .tsg .li>.v5-appi:first-child{width:44px!important;height:44px!important;border-radius:13px!important}',
    ]) + '\n'
else:
    PAGECSS += '/* Troubleshooting: rows in one white block, a fine line between, as Contents (not in Classic pages). The steps g1 to g8 still give room on shorter screens. */\n' + '\n'.join([
        S4 + ' nav.card{background:rgba(var(--rgb-surface),.94)!important;border:1px solid rgba(var(--rgb-line),.07)!important;box-shadow:0 8px 24px rgba(var(--rgb-shadow),.08),inset 0 1px 0 rgb(var(--rgb-hl))!important;border-radius:20px!important;overflow:hidden}',
        S4 + ' .list{display:block}',
        S4 + ' .list li>.li{height:auto;min-height:74px;padding:9px 12px;gap:13px!important;border-radius:0;background:none;border:0;box-shadow:none}',
        S4 + ' .list li+li>.li::before{display:block;left:69px}',
        S4 + ' .li>.t.t34:first-child{width:44px;height:44px;border-radius:13px}',
        S4 + ' .t34 svg{width:24px;height:24px}',
        S4 + ' .li .de{font-size:16px;line-height:1.3;margin-top:1px}',
        '/* Getting set up: three choices, so the same larger rows as the other short lists. f1 to f3 give room on shorter screens. */',
        ST + ' .list li>.li.cmp{min-height:74px!important;padding:9px 12px!important;gap:13px!important}',
        ST + ' .list li+li>.li::before{left:69px}',
        ST + ' .li>.t.t34:first-child{width:44px;height:44px;border-radius:13px;margin:0}',
        ST + ' .t34 svg{width:24px;height:24px}',
        ST + ' .li>.v5-appi:first-child{width:44px!important;height:44px!important;border-radius:13px!important;margin:0!important}',
        ST + ' .li .ti{font-size:19px;line-height:1.22}',
        ST + ' .li .de{font-size:16px;line-height:1.3;margin-top:1px}',
        ':where(html:not([data-skin="classic"])) #app#app#app .stage>#s4-set.screen.f1 .v5 .tsg .list li>.li.cmp{min-height:68px!important;padding-top:7px!important;padding-bottom:7px!important}',
        ':where(html:not([data-skin="classic"])) #app#app#app .stage>#s4-set.screen.f2 .v5 .tsg .list li>.li.cmp{min-height:62px!important;padding-top:5px!important;padding-bottom:5px!important}',
        ':where(html:not([data-skin="classic"])) #app#app#app .stage>#s4-set.screen.f3 .v5 .tsg .list li>.li.cmp{min-height:56px!important;padding-top:4px!important;padding-bottom:4px!important}',
    ]) + '\n'
PAGECSS += '</style>'
assert out.count('</head>') == 1
out = rep(out, '</head>', PAGECSS + '</head>')

# ================================================================== Search reads the words again (they are the same words)
PRESW = entries(out)
a = out.index('  var PRESW=['); b = out.index(';\n', a)
was = json.loads(out[a + len('  var PRESW='):b].replace('<\\/', '</'))
assert [e['id'] for e in was] == [e['id'] for e in PRESW]
out = out[:a] + '  var PRESW=' + json.dumps(PRESW, ensure_ascii=False).replace('</', '<\\/') + out[b:]

# ================================================================== the version, and its row in the revision history
rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[0] == OLD, rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">%s</span>' % OLD.replace('.', '·'))
WHAT = ('as boxes: Support Contacts, the Troubleshooter, App Support and Getting set up join How can we help? and Troubleshooting'
        if BOX else 'as one list (rows in white blocks): Support Contacts, the Troubleshooter, App Support and Troubleshooting join How can we help?, Contents and the problem lists')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">24 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from %s): the whole guide in one menu design, %s. Your Health Visiting team carries the NHS mark and '
       'How to sign in the App icon wherever they are listed</span></span></div></li>' % (OLD.replace('.', '·'), WHAT))
out = out[:a] + ROW + out[a:]
nv = out.count(OLD); out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace(OLD.replace('.', '·'), OLD)
o = 'preview/mockup-%s.html' % V
open(o, 'w', encoding='utf-8').write(out)
print('written', o, 'idea', IDEA, nv, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
