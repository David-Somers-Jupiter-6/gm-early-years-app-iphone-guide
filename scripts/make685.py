#!/usr/bin/env python3
"""6.85 / 6.86 / 6.87 mock-ups (all three from mock-up 6.84, for comparing; arg 6.85, 6.86 or 6.87).

David, 24 Dec 2026, on the **How can we help?** screen (the Welcome's last part, `#wel-doc`): "I'm still not happy
with the how we can help menu." What he asked for, and all three mock-ups have:
  1. the Health Visiting team first, with the NHS icon
  2. "How to sign in" (the old name did not fit on one line), with the GM Early Years App icon
  3. "Troubleshooting" (was Something went wrong), line "Find your problem and who can fix it"
  4. Search this guide, last
  and colours in keeping with the rest of the website: NHS blue, the App's magenta, the buttons' teal. The old screen
  used the Welcome's part colours (green, amber, blue, purple) and a yellow Start here sticker, and its card names were
  in the heading font (Montserrat 800), which is why they ran onto two lines; every other menu uses Source Sans 3 700.
Then: "Please build a mock-up of ideas. See what you can come up with." So three ideas, one mock-up each:
  6.85 **Boxes**      three boxes like the Troubleshooting page's, small labels above (Start here, Signing in,
                      Search this guide), Search as a search box with the microphone
  6.86 **Featured**   the first choice as a larger NHS-blue tinted box with a Start here tag, the next two side by side,
                      then the search box
  6.87 **One list**   the iPhone Settings look, as Contents: labelled white blocks with rows and a fine line between

How: part 4 of `W_` carries `menu` ('a', 'b' or 'c'); `mnHTML(P)` draws it with its own classes (`.mnb` = a choice,
`.mn-bx` box, `.mn-h` featured, `.mn-q` half-width, `.mn-r` row, `.mn-s` search box, `.mn-l` label, `.mn-t` icon tile),
the screen itself is `.scr.ask.mn.mnv-a|b|c`),
so none of the old `.hc` rules reach it. Four places in the script that looked for `.hc` also take `.mnb`.
The first choice is still the one marked Start here, and Next still takes it: now Your Health Visiting team.
"Find my Health Visiting team" is called **Your Health Visiting team** (the name on Contents; the old one cannot fit on
one line at 375 wide in any of the three). The lines under the names are shown without a full stop, as on the other
menus; the words kept for screen readers and Search keep theirs.
The title's ring is the App's magenta (as Contents and Troubleshooting), not the part's green.
Fitting: the screen's own steps `tight`, `tight2`, `tight3` (fit() adds them until it fits), given meanings for each idea.

Check: scripts/check_help_menu_685.py URL   (must fail on 6.84; check_how_can_we_help.py fails on these by design)
Writes preview/mockup-V.html only. The trial (6.79) and live (6.22) are untouched.
usage: python3 scripts/make685.py releases/GM_Early_Years_App_iPhone_v6.84.html 6.85"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from search_words import entries

OLD = '6.84'
V = sys.argv[2]
IDEA = {'6.85': 'a', '6.86': 'b', '6.87': 'c'}[V]
src = open(sys.argv[1], encoding='utf-8').read()


def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:80], s.count(a)); return s.replace(a, b)


PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'


def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))


def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)


def data_url(key):                      # the guide's own pictures: nothing new is drawn
    i = src.index(key) + len(key); return src[i:src.index(')', i)]


APP = data_url('#app#app#app .v5 .v5-appi{display:block;flex-shrink:0;width:42px;height:42px;border-radius:12px;background:url(')
NHS = data_url('#app#app#app .v5 .t.logo .v5-nhs{background-image:url(')
assert APP.startswith('data:image/png;base64,') and NHS.startswith('data:image/png;base64,')

# ------------------------------------------------------------------ the words
HV = {"go": "s5-hv", "ic": "nhs", "t": "Your Health Visiting team", "d": "The team that set up your account."}
SI = {"go": "s3", "ic": "app", "t": "How to sign in", "d": "Step by step, with videos."}
TS = {"go": "s4", "ic": "tool", "t": "Troubleshooting", "d": "Find your problem and who can fix it."}
SE = {"go": "search", "ic": "search", "t": "Search this guide", "d": "Type or say a word.", "s": 1}
LAB = {'a': ['Start here', 'Signing in', None, 'Search this guide'],
       'b': [None, None, None, None],
       'c': ['Start here', 'Signing in', None, 'Search']}[IDEA]
OPTS = [dict(o, **({'l': l} if l else {})) for o, l in zip([HV, SI, TS, SE], LAB)]
if IDEA == 'b':
    OPTS[3]['ph'] = 'Search this guide'          # the search box says its own name: no label above it
    OPTS[1]['d2'] = ['Step by step,', 'with videos']        # the half-width boxes: the same two lines in every browser
    OPTS[2]['d2'] = ['Find your problem', 'and who can fix it']
ASK = {"tk": "Part 4", "title": "How can we help?", "sub": "Tap what you need", "bar": "Part 4 of 4", "ask": True, "pts": [],
       "rec": "Start here", "acc": ["#D4306C", "212,48,108"], "bg": 1, "ri": "help", "menu": IDEA, "opts": OPTS}

CSS = r'''<style>/* @@V@@ mock-up: How can we help? in the website's own colours (idea @@IDEA@@) */
.ask.mn .in{margin:0 -6px}
.mnw{--mn-nhs:url(@@NHS@@);--mn-app:url(@@APP@@);--mn-lab:#C9D6E0;--mn-ds:16px;text-align:left}
html[data-skin="pro"] .mnw{--mn-lab:#2D5161}
@media (max-width:389px){.mnw{--mn-ds:15.5px}}
.mn-l{margin:0 10px 5px;font:700 12px/1.3 "Source Sans 3",system-ui,sans-serif;letter-spacing:.09em;text-transform:uppercase;color:var(--mn-lab)}
.mn-l:not(:first-child){margin-top:18px}
.mnb{position:relative;display:flex;align-items:center;width:100%;box-sizing:border-box;margin:0;border:0;text-align:left;font-family:"Source Sans 3",system-ui,sans-serif;color:#1B2B36;transition:background .2s,box-shadow .2s,transform .2s}
.mn-t{flex:none;width:48px;height:48px;border-radius:14px;display:grid;place-items:center;background:linear-gradient(160deg,#CC2A63,#A3124F);box-shadow:0 3px 8px rgba(184,18,74,.28),inset 0 1px 0 rgba(255,255,255,.28)}
.mn-t svg{width:46%;height:46%;fill:none;stroke:#fff;stroke-width:2.1;stroke-linecap:round;stroke-linejoin:round}
.mn-t.nhs{background:linear-gradient(160deg,#1F7BD8,#005EB8);box-shadow:0 3px 8px rgba(0,74,147,.28),inset 0 1px 0 rgba(255,255,255,.28)}
.mn-t.nhs i{display:block;width:75%;height:31.25%;background:var(--mn-nhs) center/contain no-repeat}
.mn-t.app{background:var(--mn-app) center/cover no-repeat;box-shadow:0 3px 8px rgba(184,18,74,.28)}
.mn-t.search{background:linear-gradient(160deg,#1A86AB,#0E6185);box-shadow:0 3px 8px rgba(14,97,133,.28),inset 0 1px 0 rgba(255,255,255,.28)}
.mn-x{flex:1 1 auto;min-width:0;display:block;margin-right:-6px}
.mn-x b{display:block;font:700 19px/1.22 "Source Sans 3",system-ui,sans-serif;letter-spacing:0;color:#0F2A3D}
.mn-x small{display:block;margin-top:1px;font:400 var(--mn-ds)/1.3 "Source Sans 3",system-ui,sans-serif;color:#3D4D59;text-wrap:balance}
.mn-ch{flex:none;width:14px;height:14px;fill:none;stroke:#7A8A96;stroke-width:2.8;stroke-linecap:round;stroke-linejoin:round}
.mnb:active{background-color:#F1F6F9}
.mnb.sel{background:#EAF2FB!important;box-shadow:inset 0 0 0 2.5px #0E6185!important}
.scr.on.anim .mnw>*{animation:fIn .25s ease both}
@media (prefers-reduced-motion:reduce){.scr.on.anim .mnw>*{animation:none}}
/* a box (6.85) */
.mn-bx{gap:12px;min-height:82px;padding:9px 10px 9px 12px;border-radius:20px;background:rgba(255,255,255,.94);box-shadow:0 8px 24px rgba(15,42,61,.08),inset 0 1px 0 #fff}
.mn-bx+.mn-bx{margin-top:10px}
.mn-bx.sel{transform:scale(.985)}
/* the search box (6.85, 6.86) */
.mn-s{gap:10px;height:54px;padding:0 6px 0 16px;border-radius:16px;background:#fff;border:1px solid rgba(14,97,133,.45);box-shadow:0 0 0 4px rgba(14,97,133,.08);color:#0E6185}
.mn-s>svg{flex:none;width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2.3;stroke-linecap:round}
.mn-s>span{flex:1;min-width:0;font:400 18px/1.2 "Source Sans 3",system-ui,sans-serif;color:#5E6E7A;white-space:nowrap}
.mn-s i{font-style:normal}.mn-s .mn-p2{display:none}.mn.tight2 .mn-s .mn-p1{display:none}.mn.tight2 .mn-s .mn-p2{display:inline}
.mn-s>em{flex:none;width:42px;height:42px;border-radius:12px;display:grid;place-items:center;background:linear-gradient(#1A86AB,#0E6185);color:#fff}
.mn-s>em svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.mn-s.sel{box-shadow:0 0 0 4px rgba(14,97,133,.08),inset 0 0 0 2px #0E6185!important}
/* featured (6.86): the first choice larger, in NHS blue; the next two side by side */
.mn-h{gap:13px;min-height:104px;padding:14px 12px 14px 14px;border-radius:22px;background:linear-gradient(165deg,#F6FAFF,#E3EEFB);box-shadow:0 8px 24px rgba(0,74,147,.13),inset 0 0 0 1.5px rgba(0,94,184,.4)}
.mn-h .mn-t{width:52px;height:52px;border-radius:15px}
.mn-h .mn-x b{font-size:20px}
.mn-h .mn-ch{stroke:#005EB8}
.mn-h:active{background:linear-gradient(165deg,#EEF5FD,#DCE9F8)}
.mn-k{display:inline-block;margin-bottom:6px;padding:4px 7px 3px;border-radius:7px;background:#005EB8;color:#fff;font:800 10.5px/1 Montserrat,sans-serif;letter-spacing:.09em;text-transform:uppercase}
.mn-2{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:10px}
.mn-q{flex-direction:column;align-items:flex-start;justify-content:flex-start;gap:10px;min-height:146px;padding:13px 12px 12px 13px;border-radius:20px;background:rgba(255,255,255,.94);box-shadow:0 8px 24px rgba(15,42,61,.08),inset 0 1px 0 #fff}
.mn-q .mn-t{width:46px;height:46px}
.mn-q .mn-x{flex:none;width:100%;margin-right:0}
.mn-q .mn-x b{font-size:18.5px}
.mn-q .mn-x small{margin-top:3px;text-wrap:wrap}
.mn-q .mn-x small span{display:block;white-space:nowrap}
.mn-q .mn-ch{position:absolute;right:13px;top:29px}
.mnv-b .mn-s{margin-top:16px}
@media (min-height:640px){.mn-h{min-height:112px}.mn-2{margin-top:12px}.mn-q{min-height:152px;padding-top:15px}.mn-q .mn-ch{top:31px}.mnv-b .mn-s{margin-top:18px}}
.mn-h.sel,.mn-q.sel{transform:scale(.985)}
/* one list (6.87): white blocks with rows, as Contents */
.mn-g{border-radius:20px;background:rgba(255,255,255,.94);box-shadow:0 8px 24px rgba(15,42,61,.08),inset 0 1px 0 #fff;overflow:hidden}
.mn-r{gap:13px;min-height:74px;padding:9px 12px;background:transparent}
.mn-r .mn-t{width:44px;height:44px;border-radius:13px}
.mn-r:focus-visible{outline-offset:-3px}
.mn-r+.mn-r::before{content:"";position:absolute;left:69px;right:0;top:0;height:1px;background:rgba(15,42,61,.13)}
/* smaller iPhones: fit() adds tight, then tight2, then tight3 until the screen fits */
.mn.tight .mn-l:not(:first-child){margin-top:10px}
.mn.tight .mn-bx{min-height:70px;padding-top:6px;padding-bottom:6px}.mn.tight .mn-bx+.mn-bx{margin-top:8px}
.mn.tight .mn-s{height:50px}.mn.tight .mn-s>em{width:38px;height:38px}
.mn.tight .mn-h{min-height:92px;padding-top:11px;padding-bottom:11px}
.mn.tight .mn-q{min-height:132px;gap:8px;padding-top:11px;padding-bottom:10px}.mn.tight .mn-2{gap:8px;margin-top:8px}.mn.tight.mnv-b .mn-s{margin-top:12px}
.mn.tight .mn-r{min-height:66px;padding-top:7px;padding-bottom:7px}
.mn.tight2 .mn-l:not(:first-child){display:none}
.mn.tight2 .mn-l{margin-bottom:4px}
.mn.tight2 .mn-bx{min-height:64px;padding-top:6px;padding-bottom:6px;margin-top:8px}.mn.tight2 .mn-l:first-child+.mn-bx{margin-top:0}
.mn.tight2 .mn-bx .mn-t,.mn.tight2 .mn-r .mn-t{width:42px;height:42px;border-radius:12px}
.mn.tight2 .mn-s{margin-top:10px}
.mn.tight2 .mn-g{margin-top:8px}.mn.tight2 .mn-l:first-child+.mn-g{margin-top:0}
.mn.tight2 .mn-r{min-height:60px;padding-top:6px;padding-bottom:6px}
.mn.tight2 .mn-h{min-height:84px;padding-top:9px;padding-bottom:9px}.mn.tight2 .mn-h .mn-t{width:46px;height:46px}.mn.tight2 .mn-k{margin-bottom:4px}
.mn.tight2 .mn-q{min-height:118px;gap:6px;padding-top:9px;padding-bottom:9px}.mn.tight2 .mn-q .mn-t{width:40px;height:40px;border-radius:12px}.mn.tight2 .mn-q .mn-ch{top:22px}
.mn.tight2.mnv-b .mn-s{margin-top:10px}
.mn.tight3 .mn-x small{display:none}
.mn.tight3 .mn-bx,.mn.tight3 .mn-r{min-height:54px}.mn.tight3 .mn-q{min-height:0}.mn.tight3 .mn-h{min-height:0}
</style>'''
CSS = CSS.replace('@@V@@', '@V@').replace('@@IDEA@@', {'a': 'boxes', 'b': 'featured', 'c': 'one list'}[IDEA]).replace('@@NHS@@', NHS).replace('@@APP@@', APP)

# the drawing: the choices in this idea's layout
JS = r'''function mnHTML(P){ var R=P.rec||'';                                           /* @V@: How can we help? */
 var MNI={chev:'<svg class="mn-ch" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>',
  tool:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L4 17v3h3l5.3-5.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4z"/></svg>',
  search:'<svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="8.5" cy="8.5" r="5.5"/><path d="M12.6 12.6 17 17"/></svg>',
  mic:'<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0013 0M12 17.5V21"/></svg>'};
 function nd(o){ return String(o.d).replace(/\.$/,''); }                        /* shown without the full stop, as the other menus */
 function al(o,i){ return esc(o.t+'. '+o.d+(i===0&&R?' '+R+'.':'')); }
 function tile(o){ return o.ic==='nhs'||o.ic==='app'?'<span class="mn-t '+o.ic+'"><i></i></span>':'<span class="mn-t '+o.ic+'">'+MNI[o.ic]+'</span>'; }
 function btn(o,i,c,k){ return '<button type="button" class="mnb '+c+(i===0&&R?' rec':'')+'" data-go="'+o.go+'" aria-label="'+al(o,i)+'">'+tile(o)+
   '<span class="mn-x">'+(k||'')+'<b>'+esc(o.t)+'</b><small>'+(o.d2?o.d2.map(function(x){ return '<span>'+esc(x)+'</span>'; }).join(' '):esc(nd(o)))+'</small></span>'+MNI.chev+'</button>'; }
 function box(o,i){ return '<button type="button" class="mnb mn-s" data-go="'+o.go+'" aria-label="'+al(o,i)+'">'+MNI.search+'<span>'+(o.ph?esc(o.ph):'<i class="mn-p1">'+esc(nd(o))+'</i><i class="mn-p2">'+esc(o.t)+'</i>')+'</span><em>'+MNI.mic+'</em></button>'; }   /* its label may be hidden on the smallest screens: then it says its own name */
 function lab(o){ return o.l?'<p class="mn-l">'+esc(o.l)+'</p>':''; }
 var O=P.opts, h='';
 if(P.menu==='b'){ return btn(O[0],0,'mn-h',R?'<span class="mn-k">'+esc(R)+'</span>':'')+'<div class="mn-2">'+btn(O[1],1,'mn-q')+btn(O[2],2,'mn-q')+'</div>'+box(O[3],3); }
 if(P.menu==='c'){ O.forEach(function(o,i){ if(o.l||i===0) h+=(i?'</div>':'')+lab(o)+'<div class="mn-g">'; h+=btn(o,i,'mn-r'); }); return h+'</div>'; }
 O.forEach(function(o,i){ h+=lab(o)+(o.s?box(o,i):btn(o,i,'mn-bx')); }); return h; }
'''.replace('@V@', V)

d = get(src, 'wel-doc')
m = re.search(r'var W_\s*=\s*', d); W, n = json.JSONDecoder().raw_decode(d[m.end():])
assert [p['title'] for p in W['parts']] == ['Welcome', 'Using this guide', 'A handy tip', 'How can we help?'], W['parts']
assert [o['t'] for o in W['parts'][3]['opts']] == ['Show me how to sign in', 'Something went wrong', 'Find my Health Visiting team', 'Search this guide']
W['parts'][3] = ASK
d = d[:m.end()] + json.dumps(W, ensure_ascii=False) + d[m.end() + n:]
d = rep(d, " if(P.ask){ h+='<div class=\"scr ask\" data-s=\"p'+p+'\">",
        " if(P.ask&&P.menu){ h+='<div class=\"scr ask mn mnv-'+P.menu+'\" data-s=\"p'+p+'\"><div class=\"in\"><div class=\"mnw\" role=\"group\" aria-label=\"'+esc(P.title)+'\">'+mnHTML(P)+'</div></div></div>'; return; }   /* " + V + " */\n"
        " if(P.ask){ h+='<div class=\"scr ask\" data-s=\"p'+p+'\">")
d = rep(d, '\nfunction fit(){', '\n' + JS + 'function fit(){')
# the four places that looked for a card: a choice of the new menu counts too
d = rep(d, "$$('.hc',nw).forEach(function(c){ c.classList.remove('sel'); });", "$$('.hc,.mnb',nw).forEach(function(c){ c.classList.remove('sel'); });")
d = rep(d, "$('.hc',nw).focus({preventScroll:true});", "$('.hc,.mnb',nw).focus({preventScroll:true});")
d = rep(d, "var c=$('.scr.on .hc[data-go=\"'+id+'\"]');", "var c=$('.scr.on .hc[data-go=\"'+id+'\"],.scr.on .mnb[data-go=\"'+id+'\"]');")
d = rep(d, "hc=e.target.closest('.hc[data-go],.tile[data-go]');", "hc=e.target.closest('.hc[data-go],.tile[data-go],.mnb[data-go]');")
d = rep(d, '</head>', CSS.replace('@V@', V) + '</head>')
assert 'How can we help?' in re.search(r'var HEADS=\[(.*?)\];', d, re.S).group(1)      # the heading is not new: sizes do not change
out = put(src, 'wel-doc', d)

# ------------------------------------------------------------------ Search reads the new words
PRESW = entries(out)
a = out.index('  var PRESW=['); b = out.index(';\n', a)
was = json.loads(out[a + len('  var PRESW='):b].replace('<\\/', '</'))
assert [e['id'] for e in was] == [e['id'] for e in PRESW]
out = out[:a] + '  var PRESW=' + json.dumps(PRESW, ensure_ascii=False).replace('</', '<\\/') + out[b:]
t = [e for e in PRESW if e['id'] in ('intro', 'how')][0]['text']
assert 'Troubleshooting' in t and 'Your Health Visiting team' in t and 'Something went wrong' not in t, t[-400:]

# ------------------------------------------------------------------ the version, and its row in the revision history
rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[:2] == ['6.84', '6.83'], rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">6·84</span>')
WHAT = {'a': 'three boxes like Troubleshooting’s, with small labels above and a search box',
        'b': 'the first choice larger, in NHS blue, the next two side by side, then a search box',
        'c': 'one list, in white blocks with rows, as Contents'}[IDEA]
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">24 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6·84), one of three ideas for How can we help?: Your Health Visiting team '
       'first with the NHS icon, How to sign in with the App icon, Troubleshooting, then Search, in the website’s own '
       'colours. This idea: ' + WHAT + '</span></span></div></li>')
out = out[:a] + ROW + out[a:]
nv = out.count(OLD); out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace('6·84', OLD)
o = 'preview/mockup-%s.html' % V
open(o, 'w', encoding='utf-8').write(out)
print('written', o, 'idea', IDEA, nv, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
