"""Guide 5.08 (from 5.07), David 9 Dec 2026 – second design review ("review again ... further polished and
professional improvements"), implemented straight away as agreed:
 1. NHS logo tiles: a solid NHS blue tile with the white NHS logo everywhere (title boxes, menus, help pages,
    the Matching details question). The white tile with a small blue logo looked smaller than the solid pink
    tiles next to it (David: "the icons at the top ... two different sizes").
 2. The place line in the title box says where you are in the new structure: NHS login problems,
    GM Early Years App problems (Stage 2 · Troubleshooting for the menus themselves), Stage 3 · Support for
    the NHS login Support team page.
 3. Words start on the two lines everywhere: the help pages' opening line, How this guide works, the results
    message, the Support list's GMDP row, the NHS login links, the Health Visiting team card, Search and the
    small print now start at 28 px or 80 px like the rest.
usage: python3 scripts/make508.py releases/GM_Early_Years_App_iPhone_v5.07.html releases/GM_Early_Years_App_iPhone_v5.08.html"""
import re, sys, base64, os
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
V, OLD = '5.08', '5.07'

def rep(x, y, n=1):
    global s
    assert s.count(x) == n, (x[:90], s.count(x)); s = s.replace(x, y)

def bounds(pid):
    a = re.search(r'<section class="screen[^"]*" id="%s"' % re.escape(pid), s).start()
    b = s.index('</section>\n', s.index('<nav class="bnav', a)) + 11
    return a, b

def page(pid):
    a, b = bounds(pid); return s[a:b]

def put(pid, new):
    global s
    a, b = bounds(pid); s = s[:a] + new + s[b:]

def addcss(css):
    global s
    last = s.rindex('</style>'); s = s[:last] + css + s[last:]

# ---- 2. the place line in the title box
def stage(pids, old, new):
    for pid in pids:
        pg = page(pid); x = '<span class="eyt-st">%s</span>' % old
        assert pg.count(x) == 1, (pid, old); put(pid, pg.replace(x, '<span class="eyt-st">%s</span>' % new))
stage(['s4-nhs'], 'NHS login · Account help', 'Stage 2 · Troubleshooting')
stage(['s4-setup', 's4-cannot', 's4-pw', 's4-code', 's4-email', 's4-mobile', 's4-name'], 'NHS login · Account help', 'NHS login problems')
stage(['step-a', 'step-c', 'step-d', 'step-e', 'step-f', 'step-g', 'step-h', 'step-h-tip'], 'NHS login', 'NHS login problems')
stage(['s4-activation', 's4-activation-2', 'inst', 'a2hs', 's4-who', 's4-problems', 's4-1b', 's4-2'], 'GM Early Years App · Help', 'GM Early Years App problems')
stage(['s4-help'], 'GM Early Years App · Help', 'Stage 2 · Troubleshooting')
stage(['s5-2'], 'NHS login · Contacts', 'Stage 3 · Support')

# ---- 1. white NHS logo for the blue tiles
WHITE = base64.b64encode(open(os.path.join(os.path.dirname(__file__), 'nhsmark_white.png'), 'rb').read()).decode()

CSS = '''
/* ===== 5.08 second design review ===== */
/* NHS logo tiles: solid NHS blue with the white logo, the same weight as the pink tiles beside them */
#app#app#app .stage>.screen>header.eyt .eyt-t--logo{background:linear-gradient(160deg,#1F7BD8,#005EB8)!important;border:1px solid transparent!important;box-shadow:0 3px 8px rgba(0,74,147,.28),inset 0 1px 0 rgba(255,255,255,.28)!important}
#app#app#app .stage>.screen>header.eyt .eyt-t--logo .eyt-nhsmark{background-image:url(data:image/png;base64,WHITE)!important}
#app#app#app .v5 .t.logo{background:linear-gradient(160deg,#1F7BD8,#005EB8)!important;border:1px solid transparent!important;box-shadow:0 3px 8px rgba(0,74,147,.28),inset 0 1px 0 rgba(255,255,255,.28)!important}
#app#app#app .v5 .t.logo .v5-nhs{background-image:url(data:image/png;base64,WHITE)!important}
/* words on the two lines (28 px and 80 px), icons centred on 48 px */
#app#app#app .stage>.screen .v5 .v5m>p:not(.vh):not(.ok){margin-left:16px!important;margin-right:16px!important}
#app#app#app .stage>.screen .v5 .v5m>p.ok{margin-left:16px!important;margin-right:16px!important;gap:12px!important}
#app#app#app .stage>.screen .v5 .v5m>p.ok>svg:first-child{margin:0 11px!important}
#app#app#app .stage>.screen .v5 .card.hw{gap:12px!important;padding-left:16px!important}
#app#app#app .stage>.screen .v5 .card.hw>.t.t34:first-child{margin:0 3px}
#app#app#app .stage>.screen .v5 .sum-msg.card.pad{padding-left:16px!important}
#app#app#app .stage>.screen .v5 .sum-msg>.t.t30:first-child{margin:0 5px}
@media (max-height:600px){#app#app#app .stage>.screen .v5 .sum-msg.card.pad{padding-left:12px!important}#app#app#app .stage>.screen .v5 .sum-msg>.t.t30:first-child{margin:0}}
#app#app#app .stage>.screen .v5 .li>.v5-appi:first-child{width:34px!important;height:34px!important;margin:0 3px}
#app#app#app .stage>.screen .v5 .li:has(>.v5-appi:first-child){gap:12px}
#app#app#app .stage>.screen .v5 .ir>.v5-appi:first-child{margin:0 5px}
#app#app#app .stage>.screen .v5 .li>svg:first-child{margin:0 11px}
#app#app#app .stage>.screen .v5 .li:has(>svg:first-child){gap:12px!important}
#app#app#app :is(#hv,#s5-hv) .hv5-t{margin:0 5px}
#app#app#app .stage>.screen .v5 p.fn{margin-left:16px!important;margin-right:16px!important}
#app#app#app #a2hs .ah-lead{margin-left:16px!important;margin-right:16px!important}
#app#app#app .stage>#search.screen .srch-tk{margin-left:16px!important}
#app#app#app .stage>#s3.screen .glabel{margin-left:3px!important}
#app#app#app .stage>.screen .v5 .good:has(>.t.t26:first-child){padding-left:16px!important;gap:12px!important}
#app#app#app .stage>.screen .v5 .good>.t.t26:first-child{margin:0 7px}
#app#app#app .stage>#search.screen .srch-status,#app#app#app .stage>#search.screen .srch-k,#app#app#app .stage>#search.screen h2.lbl{margin-left:16px!important;margin-right:16px!important}
'''.replace('WHITE', WHITE)
addcss(CSS)

# ---- version
s = s.replace('Version ' + OLD, 'Version ' + V)
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep('<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>',
    '<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">9 Dec 2026</span>'
    '<span class="rv5-p">NHS logo tiles match the other icons; title boxes show where you are; text lined up on every page</span></span></div></li>'
    '<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>')
open(dst, 'w', encoding='utf-8').write(s)
print('written', dst)
