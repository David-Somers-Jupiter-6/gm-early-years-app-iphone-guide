#!/usr/bin/env python3
"""7.00 mock-up (from mock-up 6.99). David, 28 Dec 2026: "I think things are getting out of step. So can you do the next
mock-up, which is 7.0, and in that mock-up we'll have the change to the tap to call icon, the iPhone call icon, also the
professional skin that needs to have the calm text, which is the welcome ... you should still be able to see the text being
written and highlighted, but it's using the calm words ... the handy tip is something that the user would need to select.
In other words, it removes another screen ... just put those two changes through so that they're in one thing."

So everything that was waiting is in one mock-up: 6.99 (How to sign in, every step, instruction first) is what this is built
from, and it adds:

1. THE CALL BUTTON (what was shown to David as 6.97 and never published). `#hvt-doc` only: on your Health Visiting team's
   card the sign is the iPhone's own green, #34C759 (the value Apple publishes for its system green), with a rounded white
   handset drawn for the guide. Never Apple's own artwork: see CLAUDE.md.

2. THE WELCOME IN THE PROFESSIONAL LOOK USES THE CALM LOOK'S WORDS (pictures 6.98). `#wel-doc`, and one line of the guide.
   `SAME` = the doc has `W_.calm` and its look is Professional (Calm is Professional with a marker, so Calm is `SAME` too;
   Dark cinema is not, and keeps its four parts). With `SAME` the parts are reshaped as Calm's were: Welcome (three lines,
   the third "If you can, read this guide on another screen and sign in on your iPhone." with See examples under it, and
   Skip the introduction), Using this guide, How can we help?; A handy tip is a side page opened only by See examples.
   What stays Professional: every line is typed and its key words boxed, the signs, the background, the roll of the title.
   - See examples comes when its line has been typed and boxed (Calm: with the line).
   - A handy tip, opened by See examples, is typed like every other Professional screen, with Pause, and then goes on to
     Using this guide by itself. Next = the next line; Back = the line before, and from the first line the Welcome again,
     whole. (In Calm it shows whole and waits, as before.)
   - The guide loads the Welcome's frame again when the look changes between Dark cinema and Professional (the two now
     have different parts), as it already did when Calm went on or off.
   Search is not changed: it reads `W_.parts`, which still holds every word.

Writes preview/mockup-7.00.html only. The trial (6.92) and live (6.22) are untouched.
usage: python3 scripts/make700.py preview/mockup-6.99.html"""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from search_words import entries      # noqa: E402

V, OLD = '7.00', '6.99'
out = open(sys.argv[1], encoding='utf-8').read()
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'


def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:100], s.count(a)); return s.replace(a, b)


def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))


def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)


# ====================================================================== 1. the call button (6.97)
GREEN = '#34C759'          # Apple's system green (light), from the Human Interface Guidelines' table of system colours
# our own handset: drawn lying flat (two round ends, a curved grip between them), then turned 45 degrees
HANDSET = ('<path transform="rotate(45 12 12)" d="M1.6 8.7a2.3 2.3 0 0 1 2.3-2.3h1.5a2.3 2.3 0 0 1 2.3 2.3v1.25c0 .8.5 1.45 1.3 1.6'
           'a16 16 0 0 0 6 0c.8-.15 1.3-.8 1.3-1.6V8.7a2.3 2.3 0 0 1 2.3-2.3h1.5a2.3 2.3 0 0 1 2.3 2.3v1.5c0 2.6-1.5 4.9-4 5.7'
           'a20 20 0 0 1-12.8 0c-2.5-.8-4-3.1-4-5.7z"/>')
h = get(out, 'hvt-doc')
a = h.index("PHONE='<path d=\"M20.01 15.38"); b = h.index("'", a + 7) + 1
assert h[a:b].endswith("z\"/>'") and h.count("PHONE='") == 1, h[a:b][-40:]
h = h[:a] + "PHONE='" + HANDSET + "'" + h[b:]
assert h.count("svg(PHONE)") == 1
CSS = ('<style>/* the call button in the iPhone\'s own green (Apple\'s published system green), with a rounded handset '
       'we drew ourselves. The raised look stays; the darkening layer is left off this one tile. */\n'
       '.tile.call .ci{background-color:%s!important;background-image:linear-gradient(180deg,rgba(255,255,255,.20) 0%%,'
       'rgba(255,255,255,0) 48%%,rgba(0,0,0,.16) 100%%)!important}\n'
       '.tile.call .ci svg{width:28px!important;height:28px!important}\n</style>\n' % GREEN)
h = rep(h, '</head>', CSS + '</head>')
out = put(out, 'hvt-doc', h)

# ====================================================================== 2. the Welcome: Calm's words in the Professional look
d = get(out, 'wel-doc')
# the parts are reshaped whenever the look is Professional (Calm is Professional with a marker)
d = rep(d, "if(CALM){ (function(){ var C=W_.calm, a=W_.parts, w=a[0], use=a[1], tip=a[2], ask=a[3];",
        "var SAME=!!W_.calm&&document.documentElement.getAttribute('data-skin')==='pro';   /* the Professional look carries the Calm look's words (Calm is Professional with a marker); Dark cinema keeps its four parts */\n"
        "if(SAME){ (function(){ var C=W_.calm, a=W_.parts, w=a[0], use=a[1], tip=a[2], ask=a[3];")
# Skip the introduction's place is marked, so it can be there from the start
d = rep(d, "'\"><div class=\"in\">'+pl+'<div class=\"pts-b\">'+", "'\"><div class=\"in\">'+pl+'<div class=\"pts-b'+(P.skip&&P.skip.box?' skv':'')+'\">'+")
# the three tighter steps of the fit, for the smallest iPhones
d = rep(d, "if(CALM) Z.scr.forEach(function(s){ s.classList.remove('k1','k2','k3'); });", "if(SAME) Z.scr.forEach(function(s){ s.classList.remove('k1','k2','k3'); });")
d = rep(d, "if(CALM) Z.scr.forEach(function(s,i){ var X=W_.parts[i]; if(X.ask||X.ans||X.shot) return;", "if(SAME) Z.scr.forEach(function(s,i){ var X=W_.parts[i]; if(X.ask||X.ans||X.shot) return;")
# See examples: in Calm it comes with its line; typed, it comes when the line has been typed and its key words boxed
d = rep(d, "if(CALM){ var s9=ap>.5; if(r.s9!==s9){ r.s9=s9; r.li.classList.toggle('sh',s9); } }",
        "if(SAME){ var s9=CALM?ap>.5:lt>=r.he-.05; if(r.s9!==s9){ r.s9=s9; r.li.classList.toggle('sh',s9); } }")
# A handy tip, opened by See examples: whole and waiting in Calm; typed, with Pause, then on by itself, in Professional
d = rep(d, "titleCard(SIDE,function(){ show(SIDE,'side'); }); }", "titleCard(SIDE,function(){ show(SIDE,CALM?'side':'start'); }); }")
d = rep(d, "ch=p>=0&&!!(W_.parts[p].ask||W_.parts[p].ans||W_.parts[p].side), an=", "ch=p>=0&&!!(W_.parts[p].ask||W_.parts[p].ans||(W_.parts[p].side&&CALM)), an=")
d = rep(d, " if(sideOn()){ sideBack(); return; }", " if(sideOn()&&(CALM||!!tc||!pp)){ sideBack(); return; }")      # typed: Back = the line before (ptsPrev), then the Welcome
d = rep(d, " if(sideOn()){ sideNext(); return; }", " if(sideOn()&&CALM){ sideNext(); return; }")                  # typed: Next = the next line, then on
d = rep(d, " if(me.p>0) startPart(me.p-1); else if(EMBED) tell({act:'back'}); }",
        " if(me.p===SIDE&&SIDE>=0) sideBack(); else if(me.p>0) startPart(me.p-1); else if(EMBED) tell({act:'back'}); }")
d = rep(d, "PRES.calm=function(){ return CALM; };", "PRES.calm=function(){ return CALM; }; PRES.same=function(){ return SAME; }; PRES.titles=function(){ return W_.parts.map(function(x){ return x.title; }); };")
CSSW = ('<style>/* ===== the Professional look with the Calm look\'s words on the Welcome (typed and boxed as before) ===== */\n'
        '/* See examples: under the line it belongs to; it comes when that line has been typed */\n'
        'html[data-skin="pro"]:not([data-calm]) .txw{flex:1;min-width:0;display:flex;flex-direction:column;align-items:flex-start}\n'
        'html[data-skin="pro"]:not([data-calm]) .txw>.tx{flex:none;width:100%}\n'
        'html[data-skin="pro"]:not([data-calm]) .exb{transition:opacity .35s ease}\n'
        'html[data-skin="pro"]:not([data-calm]) .pt:not(.sh) .exb{opacity:0}\n'
        '/* Skip the introduction: there from the start */\n'
        'html[data-skin="pro"]:not([data-calm]) .scr .pts-b.skv{opacity:1!important;pointer-events:auto!important;animation:none!important}\n'
        '/* the smallest iPhones: tighter in three steps (fit()), as in Calm */\n'
        'html[data-skin="pro"]:not([data-calm]) .scr.k1 .pl{gap:calc(var(--fs,20px)*.6)}\n'
        'html[data-skin="pro"]:not([data-calm]) .scr.k1 .pts-b{margin-top:calc(var(--fs,20px)*.7)}\n'
        'html[data-skin="pro"]:not([data-calm]) .scr.k1 .exb{margin-top:7px}\n'
        'html[data-skin="pro"]:not([data-calm]) .scr.k2 .skb{min-height:46px;padding-top:5px;padding-bottom:5px}\n'
        'html[data-skin="pro"]:not([data-calm]) .scr.k2 .skb small{display:none}\n'
        'html[data-skin="pro"]:not([data-calm]) .scr.k3 .pl{gap:calc(var(--fs,20px)*.4)}\n'
        'html[data-skin="pro"]:not([data-calm]) .scr.k3 .pts-b{margin-top:9px}\n'
        'html[data-skin="pro"]:not([data-calm]) .scr.k3 .exb{margin-top:4px}\n'
        '@media (prefers-reduced-motion:reduce){html[data-skin="pro"]:not([data-calm]) .exb{transition:none}}\n</style>\n')
d = rep(d, '</head>', CSSW + '</head>')
out = put(out, 'wel-doc', d)

# the guide: the Welcome's frame is loaded again when the look changes between Dark cinema and Professional as well
out = rep(out, "  var was=R.hasAttribute('data-calm'), calm=v==='calm';",
          "  var was=R.hasAttribute('data-calm'), calm=v==='calm', wasP=R.getAttribute('data-skin')==='pro';")
out = rep(out, "  if(was!==calm){ try{ window.dispatchEvent(new Event('gmlook')); }catch(e){} } };",
          "  if(was!==calm||wasP!==(v==='pro'||calm)){ try{ window.dispatchEvent(new Event('gmlook')); }catch(e){} } };   /* the Welcome has other parts in Dark cinema */")

# ====================================================================== Search: nothing to change (it reads the parts, which hold every word)
a = out.index('  var PRESW=['); b = out.index(';\n', a)
was = json.loads(out[a + len('  var PRESW='):b].replace('<\\/', '</'))
assert was == entries(out), 'Search words differ: run search_words again'

# ====================================================================== the version, and its row in the revision history
rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[0] == OLD, rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">%s</span>' % OLD.replace('.', '·'))
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">28 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from %s): on your Health Visiting team’s card the call button is the iPhone’s own green with a '
       'rounded white handset. In the Professional look the Welcome uses the Calm look’s words: A handy tip opens from See examples, '
       'and Skip the introduction goes straight to How can we help?</span></span></div></li>' % OLD.replace('.', '·'))
out = out[:a] + ROW + out[a:]
n = len(re.findall(r'(?<![\d.])6\.99(?!\d)', out)); assert n == out.count(OLD), (n, out.count(OLD))
out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace(OLD.replace('.', '·'), OLD)
got = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out)[:3]; assert got == [V, OLD, '6.96'], got
o = 'preview/mockup-%s.html' % V
open(o, 'w', encoding='utf-8').write(out)
print('written', o, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
