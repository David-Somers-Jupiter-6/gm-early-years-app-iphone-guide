"""6.30 and 6.31 mock-ups (both from mock-up 6.29, for comparing). David prefers the Contents page's layout (labelled
white blocks, iPhone Settings style) but finds it a little small. Both mock-ups:
- Contents keeps its layout, made bigger (taller rows, larger icons and words, labels 13 px); the About row stays as now.
- Troubleshooting (s4) is laid out like Contents: its line, then START HERE (Sign-in troubleshooter), TOPICS (NHS login
  problems, GM Early Years App, Getting set up) and SUPPORT CONTACTS (Still need help?). The five separate boxes and
  their fit steps (6.18, 6.28) are switched off.
- Support Contacts (s5) is the fixed page in every look (its presentation is switched off, as Troubleshooting's was in
  6.12), laid out like Contents: its line, WHO TO CONTACT (Your Health Visiting team, NHS login Support team with the
  NHS logo, GM Early Years App Support with the App icon) and OTHER FORMATS; its title box is now in the presentations'
  title layout like the other fixed pages (blue ring with a headset, "Choose who to contact").
- The three pages share one size (CSS vars on `.v5m.lg5`) and step down only when a screen is too short (h1 ... h7 by the
  Troubleshooting menus' fitter).
6.30 = a little bigger (icons 36 px, titles 18 px, rows 56 px); 6.31 = bigger (icons 42 px, titles 19 px, rows 64 px).
usage: python3 scripts/make630.py releases/GM_Early_Years_App_iPhone_v6.29.html 6.30|6.31"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
OLD, V = '6.29', sys.argv[2]
assert V in ('6.30', '6.31')


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


def get(i):
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); return json.loads(s[a:s.index('</script>', a)])


def put(i, h):
    global s
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); b = s.index('</script>', a)
    s = s[:a] + json.dumps(h, ensure_ascii=False).replace('</', '<\\/') + s[b:]


def one(t, a, b, n=1):
    assert t.count(a) == n, (a[:90], t.count(a)); return t.replace(a, b)


def span(i):
    starts = [m.start() for m in re.finditer(r'<section class="screen[^"]*" id="', s)]
    a = re.search(r'<section class="screen[^"]*" id="' + re.escape(i) + '"', s).start()
    nx = [p for p in starts if p > a]
    return a, (nx[0] if nx else s.index('</main>', a))


rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 0, k; s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
for d_id in re.findall(r'<script type="application/json" id="([a-z]+-doc)">', s):
    d = get(d_id)
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d)
    put(d_id, d)

MARK = '<i class="fit-opt fit-opt2" style="display:none" aria-hidden="true"></i>'


def rows_by_href(html):
    return {re.search(r'href="#([^"]+)"', r).group(1): r for r in re.findall(r'<li><a class="li[^"]*".*?</a></li>', html, flags=re.S)}


def blk(label, items):
    return (f'<h2 class="lbl tocg">{label}</h2><nav class="card cnt" aria-label="{label}"><ul class="list">'
            + ''.join(items) + '</ul></nav>')


# ---- 1. Troubleshooting: labelled blocks; the box styles (6.18) and their fit steps (6.28) no longer match the page
assert s.count('#s4.screen') == 37
s = s.replace('#s4.screen', '#s4-boxes.screen')
a, b = span('s4'); pg = s[a:b]
x = pg.index('<div class="scroll v5">'); y = pg.index('<nav class="bnav', x)
R = rows_by_href(pg[x:y]); assert sorted(R) == ['s4-gm', 's4-help', 's4-nhs', 's4-set', 'signin'], sorted(R)
lead = re.search(r'<p class="lead">(.*?)</p>', pg[x:y]).group(1)
new = ('<div class="scroll v5"><div class="v5m toc5 lg5"><p class="body lg5-lead">' + lead + '</p>'
       + blk('Start here', [R['signin']]) + blk('Topics', [R['s4-nhs'], R['s4-gm'], R['s4-set']])
       + blk('Support Contacts', [R['s4-help']]) + '</div></div>\n')
s = s[:a] + pg[:x] + new + pg[y:] + s[b:]

# ---- 2. Support Contacts: the fixed page in every look, labelled blocks
rep("  chooser({sec:'s5',doc:'sup-doc',ov:'sup-ov',cls:'sup-pres',label:'Support Contacts',go:['s5-hv','s5-2','s5-gmdp','a11y']});",
    "  // " + V + " mock-up: Support Contacts is a fixed page again (laid out like Contents)")
rep("PRESPAGE={intro:1,how:1,hv:1,signin:1,'s5-2':1,s5:1,", "PRESPAGE={intro:1,how:1,hv:1,signin:1,'s5-2':1,")
a, b = span('s5'); pg = s[a:b]
x = pg.index('<div class="scroll v5">'); y = pg.index('<nav class="bnav', x)
R = rows_by_href(pg[x:y]); assert sorted(R) == ['a11y', 's5-2', 's5-gmdp', 's5-hv'], sorted(R)
lead = re.search(r'<p class="lead">(.*?)</p>', pg[x:y]).group(1)
new = ('<div class="scroll v5"><div class="v5m toc5 lg5"><p class="body lg5-lead">' + lead + '</p>'
       + blk('Who to contact', [R['s5-hv'], R['s5-2'], R['s5-gmdp']]) + blk('Other formats', [R['a11y']])
       + '</div></div>\n')
s = s[:a] + pg[:x] + new + pg[y:] + s[b:]

# the page's title box in the presentations' title layout (as the other fixed pages since 6.24), from Troubleshooting's
HS = re.search(r'<header class="eyt nt".*?</header>', s[span('s4')[0]:span('s4')[1]], flags=re.S).group(0)
HS = one(HS, 'style="--a:#D4306C;--a-rgb:212,48,108"', 'style="--a:#4FA6F2;--a-rgb:79,166,242"')
HS = one(HS, re.search(r'<span class="eyt-t"><svg.*?</svg></span>', HS, flags=re.S).group(0),
         '<span class="eyt-t"><svg aria-hidden="true" focusable="false" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0"><path d="M4 13a8 8 0 0 1 16 0"></path><path d="M4 13h3v6H6a2 2 0 0 1-2-2zM20 13h-3v6h1a2 2 0 0 0 2-2z"></path></svg></span>')
HS = one(HS, '<span class="st-n">Stage 3 · </span>Troubleshooting</span>', '<span class="st-n">Stage 4 · </span>Support Contacts</span>')
HS = one(HS, '<span class="tx-o">Troubleshooting</span><span class="tx-n">Troubleshooting</span>', '<span class="tx-o">Support Contacts</span><span class="tx-n">Support Contacts</span>')
HS = one(HS, '<span class="nt-s" aria-hidden="true">Find the problem</span>', '<span class="nt-s" aria-hidden="true">Choose who to contact</span>')
a, b = span('s5'); pg = s[a:b]
old_h = re.search(r'<header class="eyt">.*?</header>', pg, flags=re.S).group(0)
s = s[:a] + pg.replace(old_h, HS, 1) + s[b:]

# ---- 3. Contents: the same bigger size
a, b = span('contents'); pg = s[a:b]
pg = one(pg, '<div class="v5m toc5">', '<div class="v5m toc5 lg5">')
s = s[:a] + pg + s[b:]

# ---- 4. one size for the three pages, and the steps down for short screens
SZ = {'6.30': dict(rh=56, r1=50, ic=36, ti=18, de=15.5, steps=[(52, 48), (32, 17.5, 15), (48, 46), None, (44, 44, 30, 17, 14)]),
      '6.31': dict(rh=64, r1=56, ic=42, ti=19, de=16, steps=[(60, 52), (38, 18.5, 15.5), (54, 48), None, (48, 44, 32, 17.5, 14.5)])}[V]
S = '#app#app#app#app#app .stage>.screen'
st = SZ['steps']
CSS = f"""<style>/* {V} mock-up: Contents, Troubleshooting and Support Contacts share one, bigger list size */
{S} .v5 .v5m.lg5{{--rh:{SZ['rh']}px;--r1:{SZ['r1']}px;--ic:{SZ['ic']}px;--ti:{SZ['ti']}px;--de:{SZ['de']}px;--lb:13px;--gg:16px;--ld:14px;--top:16px;padding-top:var(--top)!important}}
{S} .v5 .lg5 .li{{min-height:var(--rh)!important;padding-top:5px!important;padding-bottom:5px!important;gap:14px!important}}
{S} .v5 .lg5 .li.one{{min-height:var(--r1)!important}}
{S} .v5 .lg5 .li>.t{{width:var(--ic)!important;height:var(--ic)!important;border-radius:calc(var(--ic)*.28)!important;margin:0!important}}
{S} .v5 .lg5 .li>.t svg{{width:calc(var(--ic)*.56)!important;height:calc(var(--ic)*.56)!important}}
{S} .v5 .lg5 .li>.t .v5-nhs{{max-width:calc(var(--ic)*.74)!important;max-height:calc(var(--ic)*.3)!important}}
{S} .v5 .lg5 .li>.v5-appi{{width:var(--ic)!important;height:var(--ic)!important;border-radius:calc(var(--ic)*.28)!important;margin:0!important}}
{S} .v5 .lg5 .ab2{{--ic:30px}}
{S} .v5 .lg5 .ab2 .li{{gap:12px!important}}
{S} .v5 .lg5 .ab2 .li .ti{{font-size:17px!important}}
@media (max-width:399px){{{S} .v5 .lg5 .ab2 .li{{gap:9px!important}}{S} .v5 .lg5 .ab2 .li .ti{{font-size:16px!important}}}}
{S} .v5 .lg5 .li .ti{{font-size:var(--ti)!important;line-height:1.25!important}}
{S} .v5 .lg5 .li .de{{display:block!important;font-size:var(--de)!important;line-height:1.3!important;margin-top:2px}}
{S} .v5 .lg5 .tocg{{font-size:var(--lb)!important;line-height:17px!important;margin:0 16px 6px!important}}
{S} .v5 .lg5 .card+.tocg{{margin-top:var(--gg)!important}}
{S} .v5 .lg5 .lg5-lead{{margin:0 16px var(--ld)!important;font-size:17px!important;line-height:1.4!important}}
{S}.h1 .v5 .v5m.lg5{{--gg:12px;--ld:10px;--top:12px}}
{S}.h2 .v5 .v5m.lg5{{--rh:{st[0][0]}px;--r1:{st[0][1]}px}}
{S}.h3 .v5 .v5m.lg5{{--ic:{st[1][0]}px;--ti:{st[1][1]}px;--de:{st[1][2]}px}}
{S}.h4 .v5 .v5m.lg5{{--rh:{st[2][0]}px;--r1:{st[2][1]}px;--gg:9px;--top:8px}}
{S}.h5 .v5 .lg5 .lg5-lead{{display:none!important}}
{S}.h6 .v5 .v5m.lg5{{--rh:{st[4][0]}px;--r1:{st[4][1]}px;--ic:{st[4][2]}px;--ti:{st[4][3]}px;--de:{st[4][4]}px;--lb:12px;--gg:7px;--top:6px}}
{S}.h7 .v5 .lg5 .li .de{{display:none!important}}
{S}.h7 .v5 .v5m.lg5{{--rh:44px;--r1:44px}}
</style>
"""
rep('</head>', CSS + '</head>')
# subtitles keep clear of the Contents button (as titles do): "Choose who to contact" reached under its label on the SE
rep("sroom=window.innerWidth-left-(right===129?129:16);", "sroom=window.innerWidth-left-right;")
rep("{id:'s4',pre:'g',N:8,last:'.list>li:last-child>.li'}];",
    "{id:'s4',pre:'h',N:7,last:'.lg5>.card:last-child'},{id:'s5',pre:'h',N:7,last:'.lg5>.card:last-child'},\n"
    "        {id:'contents',pre:'h',N:7,last:'.lg5>.card:last-child'}];")
a, b = span('s5'); assert MARK not in s[a:b] or True
s = s[:a] + s[a:b].replace(MARK, '') + s[b:]

a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.29</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">19 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6.29): Contents ' + ('a little bigger' if V == '6.30' else 'bigger') +
       '; Troubleshooting and Support Contacts laid out like Contents, the same size</span></span></div></li>')
s = s[:a] + ROW + s[a:]
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
