"""6.17 mock-up (from 6.13; 6.14-6.16 were icon mock-ups for comparing). David, 18 Dec 2026, after seeing 6.14-6.16:
"... of professional apps. And also, do you think that the icons should follow what's in the title? ... the icons would be in
keeping. Another issue is when you explain how things work, the icons are different shapes and colours to the icons that you're
trying to illustrate. In other words, the pause, back and next keys, and the contents key. Could you do a mock-up that does all
that? I like the 3D that you've done as well. Could you make that so it's professional?"
(The start of his message did not come through; it is read as yes to the same start line on every screen.)

Three things, in all eight presentations (the title rings themselves do not change):
 1 The same start line: what a screen shows starts just under the line below the title, on every screen. The points
   (Welcome, Find your team, Before you sign in, ...), the questions in Before you sign in and How to sign in, the
   examples, and How to sign in's steps (the task list and the phone both start at the top) no longer sit in the middle.
 2 Body icons in keeping with the title ring: round, in the part's own colour (the title ring's colour), a white sign, raised
   a little (light top edge, soft shadow) and a fine ring round them like the title's ring. Cards' icons keep their own
   colours. The call / Maps / team tiles get the same raised look, without the ring (they are buttons).
 3 The Welcome's "Using this guide" shows each button as it really looks at the bottom of the screen (Pause, Back, Next) and
   at the top (Contents), in both looks, in place of the purple round icons.
Writes preview/mockup-6.17.html and releases/GM_Early_Years_App_iPhone_v6.17.html. Trial 6.11, live 5.63.
usage: python3 scripts/make617.py releases/GM_Early_Years_App_iPhone_v6.13.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
OLD, V = '6.13', '6.17'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


def get(i):
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); return json.loads(s[a:s.index('</script>', a)])


def put(i, h):
    global s
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); b = s.index('</script>', a)
    s = s[:a] + json.dumps(h, ensure_ascii=False).replace('</', '<\\/') + s[b:]


def drep(d, a, b, n=1):
    assert d.count(a) == n, (a[:100], d.count(a)); return d.replace(a, b)


# ---------- version ----------
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 0, k; s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')

# ---------- 2: icons ----------
HI = 'linear-gradient(180deg,rgba(255,255,255,.20) 0%,rgba(255,255,255,0) 48%,rgba(0,0,0,.16) 100%)'
DEEP = 'linear-gradient(rgba(0,0,0,.13),rgba(0,0,0,.13))'
RAISE = 'inset 0 1px 0 rgba(255,255,255,.38),inset 0 -1px 0 rgba(0,0,0,.10),0 1px 2px rgba(10,30,45,.20),0 6px 14px -4px rgba(10,30,45,.38)'
ICONS = """
/* 6.17: body icons in keeping with the title ring: round, the part's own colour, a white sign, raised a little, a fine ring round them */
.ic,.pr-i{--icc:rgb(var(--a-rgb));--icr:rgba(var(--a-rgb),.55)}
.hc-i{--icc:var(--c);--icr:var(--c)}
.pr-i,.hc-i{position:relative}
.ic,.pr-i,.hc-i,html[data-skin="pro"] .ic,html[data-skin="pro"] .pr-i,html[data-skin="pro"] .hc-i{border-radius:50%!important;
 background:{HI},{DEEP},var(--icc)!important;color:#fff!important;box-shadow:{RAISE}!important}
.ic::after,.pr-i::after,.hc-i::after{content:'';position:absolute;inset:-4px;border-radius:50%;border:1.5px solid var(--icr);pointer-events:none}
.hc-i::after{inset:-3.5px;border-width:1.25px}
.ic svg,.pr-i svg,.hc-i svg{filter:drop-shadow(0 1px 0 rgba(0,0,0,.16))}
.ic svg,.pr-i svg{stroke-width:2!important}
.tile .ci{background-image:{HI},{DEEP}!important;color:#fff!important;box-shadow:{RAISE}!important}
.call .ci svg{fill:#fff!important}
""".replace('{HI}', HI).replace('{DEEP}', DEEP).replace('{RAISE}', RAISE)

# ---------- 1: the same start line ----------
START = {
    'choose': '\n/* 6.17: every screen starts just under the line below the title */\n.scr{justify-content:flex-start}\n',
    'bys': '\n/* 6.17: every screen starts just under the line below the title (the examples already fill from the top) */\n.pts,.qz{justify-content:flex-start}\n.tightp .pts ol{gap:calc(var(--fs,20px)*.5)}\n',
    'hsi': '\n/* 6.17: every screen starts just under the line below the title (the steps: the list and the phone both at the top) */\n'
           '.qz{justify-content:flex-start}\n.vd{align-items:flex-start}\n.vd.cmp .tsk{align-self:flex-start}\n',
}

# ---------- 3: the buttons as they really look (Welcome, Using this guide) ----------
REPCSS = """
/* 6.17: Using this guide shows each button as it really looks (as it is while the guide is playing) */
.ic.rep,html[data-skin="pro"] .ic.rep{width:86px!important;height:var(--ic,44px)!important;background:none!important;box-shadow:none!important;border-radius:0!important;display:flex!important;align-items:center;justify-content:center}
.ic.rep::after,html[data-skin="pro"] .ic.rep::after{display:none}
.ic.rep svg,html[data-skin="pro"] .ic.rep svg{filter:none;stroke-width:2.4!important}
.ic.rep svg path{stroke-dasharray:none!important;stroke-dashoffset:0!important}
.rb{display:inline-flex;align-items:center;justify-content:center;gap:5px;font:800 14px/1 Montserrat,sans-serif;white-space:nowrap;font-style:normal}
.rb svg{width:16px;height:16px;flex:none;overflow:visible}
.rb .s{fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
.rb .f{fill:currentColor;stroke:none}
.rb-np{width:42px;height:42px;border-radius:50%}.rb-np svg{width:22px;height:22px}
.rb-nb,.rb-nn{height:38px;padding:0 12px;border-radius:19px}
.rb-bx{width:40px;height:40px;border-radius:12px}.rb-bx svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:2.4;stroke-linecap:round}
.rb-np{background:rgba(255,255,255,.1);color:#fff;box-shadow:inset 0 0 0 2px rgba(255,255,255,.36)}
.rb-nb{background:rgba(255,255,255,.08);color:#fff;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.32)}
.rb-nn{background:#fff;color:#0B1824;box-shadow:0 4px 14px rgba(0,0,0,.35)}
.rb-bx{background:rgba(255,255,255,.1);color:#fff;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.26)}
html[data-skin="pro"] .rb-np{background:#fff;color:#0E6185;box-shadow:inset 0 0 0 2px rgba(14,97,133,.35),0 3px 10px rgba(14,97,133,.12)}
html[data-skin="pro"] .rb-nb{background:#fff;color:#0E6185;box-shadow:0 2px 8px rgba(15,42,61,.1),inset 0 0 0 1.5px rgba(14,97,133,.32)}
html[data-skin="pro"] .rb-nn{background:linear-gradient(180deg,#1A86AB,#0E6185);color:#fff;box-shadow:0 4px 12px rgba(14,97,133,.32)}
html[data-skin="pro"] .rb-bx{background:#fff;color:#0E6185;box-shadow:0 2px 8px rgba(15,42,61,.12),inset 0 0 0 1px rgba(15,42,61,.1)}
"""
OLDIC = '<span class="ic">\'+svg(draw(ICONS[x[0]]||\'\'))+\'</span>'
REPJS = r"""/* 6.17: the buttons as they really look, for Using this guide */
var REPB={bpause:['np','<path class="f" d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/>',''],
 bback:['nb','<path class="s" d="M19 12H6M11 6.5 5.5 12l5.5 5.5"/>','Back'],
 bnext:['nn','<path class="s" d="M5 12h13M13 6.5l5.5 5.5-5.5 5.5"/>','Next'],
 bmenu:['bx','<path d="M4 6.5h16"/><path d="M4 12h16"/><path d="M4 17.5h16"/>','']};
function icHTML(k){ var r=REPB[k]; if(!r) return '<span class="ic">'+svg(draw(ICONS[k]||''))+'</span>';
 var g=svg(r[1]), w=r[2]?'<span>'+r[2]+'</span>':'';
 return '<span class="ic rep" aria-hidden="true"><i class="rb rb-'+r[0]+'">'+(r[0]==='nn'?w+g:g+w)+'</i></span>'; }
"""
REFIT = ("<script>/* 6.17: size again once the real fonts have loaded */(function(){ var F=window.document.fonts; if(!F||!F.load) return;"
         " function again(){ setTimeout(function(){ try{ window.dispatchEvent(new Event('resize')); }catch(e){} },30); }"
         " Promise.all(['400 17px \"Source Sans 3\"','700 17px \"Source Sans 3\"','700 17px Montserrat','800 17px Montserrat'].map(function(f){ return F.load(f).catch(function(){}); })).then(again);"
         " if(F.addEventListener) F.addEventListener('loadingdone',again); })();</script>\n")
n = 0
for d_id in re.findall(r'<script type="application/json" id="([a-z]+-doc)">', s):
    d = get(d_id)
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d)
    kind = 'bys' if d_id == 'bys-doc' else 'hsi' if d_id == 'hsi-doc' else 'choose'
    block = f'<style>/* {V} */' + ICONS + START[kind] + (REPCSS if d_id == 'wel-doc' else '') + '</style>\n'
    assert d.count('</head>') == 1, d_id
    d = d.replace('</head>', block + '</head>'); n += 1
    # the screens are sized once the fonts are ready, but the fonts only load when first used, so the first sizing could
    # be made with a stand-in font (the Before you sign in points on the iPhone SE came out 14 px too tall). Size again
    # once the real fonts have loaded (each presentation already sizes itself again whenever the screen changes size).
    assert d.count('</body>') == 1, d_id
    d = d.replace('</body>', REFIT + '</body>')
    if d_id == 'bys-doc':
        # the points now start at the top, so a part that is a little too tall even at 17 px (part 1 on the iPhone SE in
        # Safari, 14 px) would run into the bar; such a part gets smaller gaps between its points (the words stay 17 px)
        d = drep(d, "var fs=17; for(var f=24;f>=17;f--){", "Z.el.classList.remove('tightp'); var fs=17; for(var f=24;f>=17;f--){")
        d = drep(d, "  FS=Math.min(FS,fs);\n", "  if(Z.ptsIn.getBoundingClientRect().height>avail-1) Z.el.classList.add('tightp');\n  FS=Math.min(FS,fs);\n")
    if d_id == 'wel-doc':
        d = drep(d, OLDIC, "'+icHTML(x[0])+'")
        d = drep(d, '/* the words. [square brackets]', REPJS + '/* the words. [square brackets]')
    put(d_id, d)
assert n == 8, n

# ---------- revision history ----------
a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.13</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">18 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6.13): every screen starts just under the title; round, raised icons in the part’s colour, '
       'in keeping with the title; Using this guide shows the buttons as they really look</span></span></div></li>')
s = s[:a] + ROW + s[a:]
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
