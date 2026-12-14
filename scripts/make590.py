"""5.90 (mock-up): Help me sign in in the new design. David, 14 Dec 2026: "The Help Me Sign In page doesn't follow the new
design ... it's dark, so it doesn't follow one design or the other ... come up with something that looks professional and
maybe is a little more helpful and intuitive."
 - The page #signin is now a presentation screen, like its neighbours (Your Health Visiting team before it, Before you sign in
   after it): the same heading, ring, Contents button, background and one bar (Back · Contents · Next), in Dark cinema and in
   Professional. It is a new doc #sig-doc (overlay #sig-ov, html.sig-pres), made from the Troubleshooting doc (#tsh-doc, the
   same choose.html design) with new words (present590/words-signin.json) and one new kind of part, `road`
   (present590/road.css): why we check first, then the two stages as numbered cards joined by a line (1 Before you sign in,
   marked Start here, with five small bars for its five checks; 2 How to sign in, with six for its six steps), then a line
   saying help is there at every step.
 - Next or the first card: Before you sign in. The second card: How to sign in (for someone who has done the checks).
   Back: where you came from (Your Health Visiting team). Coming back from either stage shows the page as it was.
 - The curtain between presentations (5.83) knows the new page, and Your Health Visiting team's page `hv` (back in the flow
   since 5.86), so moving between them never shows the guide page underneath.
Writes preview/mockup-5.90.html and releases/GM_Early_Years_App_iPhone_v5.90.html. The trial (5.89) and live (5.63) stay.
usage: python3 scripts/make590.py releases/GM_Early_Years_App_iPhone_v5.89.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HERE = ROOT / 'scripts' / 'present590'
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.90', '5.89'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


def get(i):
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); return json.loads(s[a:s.index('</script>', a)])


def put(i, h):
    global s
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); b = s.index('</script>', a)
    s = s[:a] + json.dumps(h, ensure_ascii=False).replace('</', '<\\/') + s[b:]


# ---------- version ----------
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k; s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
for d_id in ('wel-doc', 'tsh-doc', 'sup-doc', 'nhs-doc', 'chk-doc', 'gmd-doc', 'hvt-doc'):
    d = get(d_id); assert d.count(f' · {OLD} · ') == 1, d_id
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d); put(d_id, d)

# ---------- 1. the new doc: Troubleshooting's doc (choose.html, every later change already in it) with the new words ----------
d = get('tsh-doc')
words = json.loads((HERE / 'words-signin.json').read_text(encoding='utf-8'))


def drep(a, b, n=1):
    global d
    assert d.count(a) == n, ('doc', a[:90], d.count(a)); d = d.replace(a, b)


drep(f'<title>Troubleshooting · {V} · GM Early Years App iPhone guide</title>',
     f'<title>Help me sign in · {V} · GM Early Years App iPhone guide</title>')
a = d.index('var W_='); b = d.index('\n', a); assert d[b - 1] == ';', d[b - 5:b]
d = d[:a] + 'var W_=' + json.dumps(words, ensure_ascii=False) + ';' + d[b:]
# the road part: its own screen (the cards are still .hc[data-go], so tapping, Next and Back work as on every card screen)
ROAD = ("if(P.road){ h+='<div class=\"scr ask road\" data-s=\"p'+p+'\"><div class=\"in\">'+(P.lead?'<p class=\"hq-lead rd-lead\">'+esc(P.lead).replace(/\\[([^\\]]+)\\]/g,'<b>$1</b>')+'</p>':'')+\n"
        "   '<div class=\"hcs rd-list\" role=\"group\" aria-label=\"'+esc(P.title)+'\">'+P.opts.map(function(o,i){\n"
        "   var pips=''; for(var k=0;k<o.n;k++) pips+='<i style=\"--k:'+k+'\"></i>';\n"
        "   return (i?'<span class=\"rd-ln\" aria-hidden=\"true\"></span>':'')+'<button type=\"button\" class=\"hc rd'+(i===0&&P.rec?' rec':'')+'\" data-go=\"'+o.go+'\" style=\"--i:'+i+';--c:'+o.c+';--c-rgb:'+o.rgb+'\" aria-label=\"'+esc(o.k+': '+o.t+'. '+o.d+(i===0&&P.rec?' '+P.rec+'.':''))+'\">'+\n"
        "    '<span class=\"rd-n\" aria-hidden=\"true\">'+(i+1)+'</span><span class=\"hc-t\"><b>'+esc(o.t)+'</b><small>'+esc(o.d)+'</small><span class=\"rd-p\" aria-hidden=\"true\">'+pips+'</span></span><span class=\"hc-a\">'+svg(ARR)+'</span></button>'; }).join('')+\n"
        "   '</div>'+(P.help?'<p class=\"rd-help\">'+svg(ICONS.help)+'<span>'+esc(P.help)+'</span></p>':'')+'</div></div>'; return; }\n ")
drep(" if(P.ask){ h+='<div class=\"scr ask\" data-s=\"p'+p+'\">", ' ' + ROAD + "if(P.ask){ h+='<div class=\"scr ask\" data-s=\"p'+p+'\">")
# what a screen reader hears when it opens: the heading, why, the two stages, the help line
drep("  live.textContent=W_.parts[p].title+' '+W_.parts[p].opts.map(function(o){ return o.t+': '+o.d; }).join(' ');",
     "  live.textContent=W_.parts[p].title+'. '+(W_.parts[p].lead?plain(W_.parts[p].lead)+' ':'')+W_.parts[p].opts.map(function(o){ return (o.k?o.k+', ':'')+o.t+': '+o.d; }).join(' ')+(W_.parts[p].help?' '+W_.parts[p].help:'');")
# every heading keeps one size: Help me sign in joins the list (it is shorter than Enter credentials, so no size changes)
drep('var HEADS=["Welcome", ', 'var HEADS=["Help me sign in", "Welcome", ')
# taller screens: the road map gets more room, only when it all still fits with room to spare (before the tighter levels)
drep(" Z.scr.forEach(function(s,i){ if(!W_.parts[i].ask||W_.parts[i].qs) return; s.classList.remove('tight','tight2','tight3');",
     " Z.scr.forEach(function(s,i){ if(!W_.parts[i].ask||W_.parts[i].qs) return; s.classList.remove('tight','tight2','tight3','roomy');\n"
     "  if(W_.parts[i].road){ s.classList.add('roomy'); if($('.in',s).getBoundingClientRect().height>avail-24) s.classList.remove('roomy'); }")
road = (HERE / 'road.css').read_text(encoding='utf-8')
drep('<script>/* mock-up 5.68: the guide sets the look chosen in Settings */', '<style>\n' + road + '</style>\n<script>/* mock-up 5.68: the guide sets the look chosen in Settings */')
assert 'Troubleshooting' not in d.split('<body>')[0].split('<title>')[1].split('</title>')[0]

# the doc goes in after Troubleshooting's
t = '<script type="application/json" id="tsh-doc">'; a = s.index(t); b = s.index('</script>', a) + 9
s = s[:b] + '<script type="application/json" id="sig-doc">' + json.dumps(d, ensure_ascii=False).replace('</', '<\\/') + '</script>' + s[b:]

# ---------- 2. the guide: the overlay, its look, the curtain, and opening it whenever #signin is the current page ----------
rep('html.gmd-pres #app #s5-gmdp{visibility:hidden!important}\n</style>',
    'html.gmd-pres #app #s5-gmdp{visibility:hidden!important}\n'
    '/* 5.90: Help me sign in is a presentation */\n'
    '#sig-ov{position:fixed;left:0;right:0;top:0;height:100vh;height:100dvh;z-index:2147483000;display:none;background:#07111B;\n'
    '  padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left);box-sizing:border-box}\n'
    '#sig-ov.on{display:block}\n'
    '#sig-ov iframe{display:block;width:100%;height:100%;border:0;background:#07111B}\n'
    'html.sig-ov-open,html.sig-ov-open body{overflow:hidden!important}\n'
    'html.sig-pres #app #signin{visibility:hidden!important}\n'
    'html[data-skin="pro"] #sig-ov,html[data-skin="pro"] #sig-ov iframe{background:#EEF5FA}\n</style>')
rep('#wel-ov,#tsh-ov,#sup-ov,#nhs-ov,#chk-ov,#gmd-ov,#hvt-ov,#bys-ov,#hsi-ov{opacity:0;transition:opacity .2s ease}',
    '#wel-ov,#tsh-ov,#sup-ov,#nhs-ov,#chk-ov,#gmd-ov,#hvt-ov,#bys-ov,#hsi-ov,#sig-ov{opacity:0;transition:opacity .2s ease}')
rep('#hvt-ov.gm-shown,#bys-ov.gm-shown,#hsi-ov.gm-shown{opacity:1}', '#hvt-ov.gm-shown,#bys-ov.gm-shown,#hsi-ov.gm-shown,#sig-ov.gm-shown{opacity:1}')
rep('#gmd-ov,#hvt-ov,#bys-ov,#hsi-ov,#gm-curtain{transition:none!important}', '#gmd-ov,#hvt-ov,#bys-ov,#hsi-ov,#sig-ov,#gm-curtain{transition:none!important}')
rep("""  chooser({sec:'s5-gmdp',doc:'gmd-doc',ov:'gmd-ov',cls:'gmd-pres',label:'GM Early Years App Support',go:['s5-2','s5-hv'],done:'s5',back:['s5-2','s5-hv']});
})();""",
    """  chooser({sec:'s5-gmdp',doc:'gmd-doc',ov:'gmd-ov',cls:'gmd-pres',label:'GM Early Years App Support',go:['s5-2','s5-hv'],done:'s5',back:['s5-2','s5-hv']});
  // from 5.90: Help me sign in (Next or Stage 1: Before you sign in; Stage 2: How to sign in; Back: where you came from)
  chooser({sec:'signin',doc:'sig-doc',ov:'sig-ov',cls:'sig-pres',label:'Help me sign in',go:['bys','s3'],next:'bys'});
})();""")
rep('IDS=["wel", "tsh", "sup", "nhs", "chk", "gmd", "hvt", "bys", "hsi"], PRESPAGE={intro:1,how:1,',
    'IDS=["wel", "tsh", "sup", "nhs", "chk", "gmd", "hvt", "bys", "hsi", "sig"], PRESPAGE={intro:1,how:1,hv:1,signin:1,')

# ---------- 3. revision history ----------
m = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.89</span>', s); assert m
s = s[:m.start()] + (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">14 Dec 2026</span>'
    '<span class="rv5-p">Mock-up: Help me sign in in the new design, in both looks. It says why we check first, then shows the two '
    'stages in order (Before you sign in, then How to sign in), and that help is there at every step</span></span></div></li>') + s[m.start():]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
