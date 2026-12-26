#!/usr/bin/env python3
"""6.94 mock-up (from mock-up 6.93). David, 26 Dec 2026: "when configured in settings professional mode, the highlight, instead of
just a bland yellow highlight, can you make it a box, an amber lined box, and then the center of the box ... the opacity dial down
so it looks really modern ... Just the highlight first, and then we'll discuss how we're going to do the rest".

The Professional look only (and the presentations Classic pages opens, which use it). Dark cinema keeps its yellow highlighter;
the Calm Welcome keeps its bold. One style block before </head> of the six presentations that have typed words
(#wel-doc, #hvt-doc, #bys-doc, #hsi-doc, #cnl-doc, #ins-doc). The box is driven by what the highlighter already did (the inline
background-size that sweeps from 0% to 100%, and the class `dk` the script adds when the sweep is done). The only script change:
`typed()` in #bys-doc, #hsi-doc, #cnl-doc and #ins-doc marks a full stop or comma that comes straight after a highlight (`i.pn`).

How it is made
- the fill is a see-through amber that sweeps across with a brighter leading edge; when it arrives (`mark.dk`) the amber line
  fades in round it and a soft ring spreads out once (not with Reduce Motion);
- **nothing changes size or place** (check_highlight_694.py compares every letter of every typed screen with 6.93): the box's
  side room (2.6 px) is padding with an equal negative margin, so it borrows from the word space; its height is set by giving
  `mark` 0.8 of the letters' size while every letter inside (each is its own `<i>`) gets 1.25 back (0.8 x 1.25 = 1), so the
  box is as tall as the letters, not the whole line, and boxes on two lines never touch;
- a full stop or comma straight after a box (`mark+.tw` in the Welcome and Find your team, `mark+i.pn` in the others): the
  box's right side comes in to 1.6 px (`mark:has(+…)`, Safari 15.4 and later) and the full stop is drawn 1.2 px to the right
  (`position:relative`, so no room is taken), so the line never touches it. **Do not give that full stop a margin, not even
  a margin with its opposite after it**: the browser decides where a line breaks before it reaches the closing margin, so
  1.2 px before the full stop moved a break (Install the App's opening on the SE went from 18 px words to 17). Real room
  (0.06 em) was tried first and broke "Read each step, then do it." differently at 375 wide.

Writes preview/mockup-6.94.html only. The trial (6.92) and live (6.22) are untouched.
usage: python3 scripts/make694.py preview/mockup-6.93.html"""
import json, re, sys

V, OLD = '6.94', '6.93'
out = open(sys.argv[1], encoding='utf-8').read()
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'


def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))


def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)


LINE, FILL, EDGE = '#EE9A0A', 'rgba(255,178,26,.15)', 'rgba(255,178,26,.5)'
CSS = """<style>/* ===== 6.94 Professional: the highlight is an amber-lined box with a see-through centre (was a yellow highlighter) ===== */
@P@ .ty mark{font-size:.8em;color:inherit;
 background:linear-gradient(90deg,@FILL@ 0,@FILL@ calc(100% - 16px),@EDGE@ 100%) no-repeat 0 0/0% 100%;
 border-radius:6px;padding:0 2.6px;margin:0 -2.6px;-webkit-box-decoration-break:clone;box-decoration-break:clone;
 box-shadow:inset 0 0 0 1.5px rgba(238,154,10,0);transition:color .12s,box-shadow .3s ease}
@P@ .ty mark i,@P@ .ty mark .tw{font-size:1.25em}
@P@ .ty mark .tw i{font-size:1em}
@P@ .ty mark.dk{color:#13202B;background-image:linear-gradient(@FILL@,@FILL@);box-shadow:inset 0 0 0 1.5px @LINE@;animation:hl94 .6s ease-out}
@P@ .ty mark:has(+i.pn),@P@ .ty mark:has(+.tw){padding-right:1.6px;margin-right:-1.6px}
@P@ .ty mark+i.pn,@P@ .ty mark+.tw{position:relative;left:1.2px}
@keyframes hl94{0%{box-shadow:inset 0 0 0 1.5px rgba(238,154,10,0),0 0 0 0 rgba(255,178,26,.5)}
 40%{box-shadow:inset 0 0 0 1.5px @LINE@,0 0 0 4px rgba(255,178,26,.2)}
 100%{box-shadow:inset 0 0 0 1.5px @LINE@,0 0 0 8px rgba(255,178,26,0)}}
@media (prefers-reduced-motion:reduce){@P@ .ty mark{transition:none}@P@ .ty mark.dk{animation:none}}
@EXTRA@</style>
"""
PRO = 'html[data-skin="pro"]'
EXTRA = {
    # Find your team's card: "tap [Next]" is the same kind of box (it was a yellow chip); its size is not changed
    'hvt': PRO + ' #pg .t.up mark{background:rgba(255,178,26,.16);box-shadow:inset 0 0 0 1.5px ' + LINE + '}\n',
}
LOOP = " for(var i=0;i<seg.length;i++){out+='<i>'+esc(seg.charAt(i))+'</i>'; n++;}\n  if(hl) out+='</mark>'; });"
LOOP2 = (" for(var i=0;i<seg.length;i++){out+='<i'+(pm94&&!hl&&i===0&&seg.charAt(0)!==' '?' class=\"pn\"':'')+'>'+esc(seg.charAt(i))+'</i>'; n++;}   /* 6.94: pn = straight after a highlight */\n"
         "  if(hl) out+='</mark>'; pm94=hl; });")
for i in 'wel hvt bys hsi cnl ins'.split():
    d = get(out, i + '-doc'); assert d.count('<mark>') >= 1 and '.ty mark{' in d, i
    if i in ('bys', 'hsi', 'cnl', 'ins'):
        assert d.count(LOOP) == 1 and d.count("function typed(src){\n var out='<i class=\"k0\"></i>', n=0, m=0,") == 1, i
        d = d.replace(LOOP, LOOP2).replace("function typed(src){\n var out='<i class=\"k0\"></i>', n=0, m=0,", "function typed(src){\n var pm94=false, out='<i class=\"k0\"></i>', n=0, m=0,")
    p = PRO + ':not([data-calm])' if i == 'wel' else PRO          # the Calm Welcome keeps its bold
    css = CSS.replace('@P@', p).replace('@FILL@', FILL).replace('@EDGE@', EDGE).replace('@LINE@', LINE).replace('@EXTRA@', EXTRA.get(i, ''))
    a = d.index('</head>'); d = d[:a] + css + d[a:]; out = put(out, i + '-doc', d)

# ====================================================================== the version, and its row in the revision history
rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[0] == OLD, rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">%s</span>' % OLD.replace('.', '·'))
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">26 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from %s): in the Professional look the highlight is an amber-lined box with a see-through centre, '
       'in place of the yellow highlighter. Nothing changes size or place.</span></span></div></li>' % OLD.replace('.', '·'))
out = out[:a] + ROW + out[a:]
n = len(re.findall(r'(?<![\d.])6\.93(?!\d)', out)); assert n == out.count(OLD), (n, out.count(OLD))
out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace(OLD.replace('.', '·'), OLD)
got = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out)[:3]; assert got == [V, OLD, '6.92'], got
o = 'preview/mockup-%s.html' % V
open(o, 'w', encoding='utf-8').write(out)
print('written', o, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
