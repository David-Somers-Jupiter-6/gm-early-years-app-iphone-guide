#!/usr/bin/env python3
"""7.04 MOCK-UP (from the 7.03 trial). David, 29 Dec 2026: "if I go from the welcome page to see examples, that should only
be allowed to go back. It shouldn't go forward, because it's going back to the previous page. It isn't consecutive."

A handy tip is a side step from the Welcome (See examples), so in the Professional look (`#wel-doc` only):
  - Next is not there on the tip: its place is left empty (`html.sd7 #nn{visibility:hidden}`, set in ctl() from the tip's
    title card on), and its handler does nothing there;
  - Back always returns to the Welcome (it used to step back through the tip's lines first);
  - when the tip has been typed it waits (carry() no longer goes on to Using this guide), and Pause goes (a waiting screen).
  A tap on the page still shows all of the tip at once, as on every typed screen.
Calm is not changed (its tip is shown whole, with Next). Agreed with David, not changed: on Using this guide only the real
buttons are ringed, not their pictures in the lines (one focus; a ringed picture looks as if it can be tapped).
Writes preview/mockup-7.04.html only.   usage: python3 scripts/make704.py preview/index.html
check: python3 scripts/check_tip_back_only_704.py URL   (must fail on 7.03)"""
import json, re, sys, pathlib
OLD, V = '7.03', '7.04'
ROOT = pathlib.Path(__file__).resolve().parent.parent
out = open(sys.argv[1], encoding='utf-8').read()
m = re.search(r'(<script type="application/json" id="wel-doc">)(.*?)(</script>)', out, re.S); d = json.loads(m.group(2))
def rep(a, b, n=1):
    global d
    assert d.count(a) == n, (a[:80], d.count(a)); d = d.replace(a, b)
rep("if(p===SIDE&&SIDE>=0){ sideNext(); return; }   /* 7.03 */",
    "if(p===SIDE&&SIDE>=0){ if(CALM) sideNext(); else ctl(); return; }   /* 7.04: in Professional the tip is a side step: when it has been typed it waits, and only Back leaves it */")
rep("ch=p>=0&&!!(W_.parts[p].ask||W_.parts[p].ans||(W_.parts[p].side&&CALM)),", "ch=p>=0&&!!(W_.parts[p].ask||W_.parts[p].ans||(W_.parts[p].side&&(CALM||(!tc&&!pp)))),")
rep("$('#tp').classList.add('nav'); $('#tp').classList.toggle('watch',!ch);", "document.documentElement.classList.toggle('sd7',sideOn()&&!CALM);   /* 7.04: no Next on the tip */\n $('#tp').classList.add('nav'); $('#tp').classList.toggle('watch',!ch);")
rep("if(sideOn()&&CALM){ sideNext(); return; }   /* 7.03 */", "if(sideOn()&&!CALM) return;   /* 7.04: no Next on the tip */\n if(sideOn()&&CALM){ sideNext(); return; }   /* 7.03 */")
rep("if(sideOn()&&(CALM||!!tc||!pp)){ sideBack(); return; }   /* 7.03 */", "if(sideOn()){ sideBack(); return; }   /* 7.04: Back on the tip is always back to the Welcome */")
rep("</head>", "<style>/* 7.04: A handy tip is a side step: there is no Next on it (its place is kept, empty) */\nhtml.sd7 #nn{visibility:hidden;pointer-events:none}\n</style>\n</head>")
out = out[:m.start(2)] + json.dumps(d, ensure_ascii=False).replace('</', '<\\/') + out[m.end(2):]
row0 = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">7\.03</span>', out)
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">29 Dec 2026</span><span class="rv5-p">Mock-up. '
       'A handy tip, opened from See examples, has Back only: it returns to the Welcome, and there is no Next</span></span></div></li>')
out = out[:row0.start()] + '@@ROW@@' + out[row0.start():]
n = len(re.findall(r'(?<![\d.])7\.03(?!\d)', out)); assert n == out.count(OLD)
keep = out.index('@@ROW@@'); e = out.index('</li>', keep) + 5          # the 7.03 row keeps its number
out = out[:keep].replace(OLD, V) + '@@ROW@@' + out[keep + 7:e] + out[e:].replace(OLD, V)
out = out.replace('@@ROW@@', ROW.replace('@@V@@', V))
assert re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out)[:3] == ['7.04', '7.03', '6.92']
json.loads(re.search(r'<script type="application/json" id="wel-doc">(.*?)</script>', out, re.S).group(1))
(ROOT / 'preview/mockup-7.04.html').write_text(out, encoding='utf-8'); print('written', V, f'{len(out.encode())/1e6:.2f} MB')
