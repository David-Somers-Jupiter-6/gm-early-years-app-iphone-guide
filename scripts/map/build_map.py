#!/usr/bin/env python3
"""Make the zoomable map page from what the crawler found.
usage: build_map.py CRAWLDIR OUT.html MAPVERSION TRIALVERSION
One self-contained page (no network): pinch / drag / wheel to move about, tap a screen for its details."""
import json, sys, base64, io
from PIL import Image
SRC, OUT, MV, TV = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
M = json.load(open(SRC + '/map.json')); N = M['nodes']; E = M['edges']; W, H = M['size']
NW = 250; NH = round(NW * H / W); CAP = 92; CW = 330; RH = NH + CAP + 64; X0 = 70; CH = 70; LS = 118; HS = CH + LS

APPLE = {34: 'Large Title', 28: 'Title 1', 22: 'Title 2', 20: 'Title 3', 17: 'Body', 16: 'Callout', 15: 'Subhead', 13: 'Footnote', 12: 'Caption 1', 11: 'Caption 2'}
def apple(sz):
    r = round(sz)
    if abs(sz - r) < .05 and r in APPLE: return '%s (%d)' % (APPLE[r], r), True
    if sz < 11: return 'smaller than Apple’s smallest (11)', False
    near = min(APPLE, key=lambda k: (abs(k - sz), -k)); return 'not one of Apple’s sizes (nearest: %s, %d)' % (APPLE[near], near), False
ROLE = dict(title='Screen title', ring='Number in the title’s ring', sub='Line under the title', cnt='Contents button: its word', point='The points', question='The question', choice='Answers to choose', replyh='Reply: its heading', reply='Reply: its words',
            button='Buttons', bar='Bottom bar: Back, Next, Pause', barlab='Bottom bar: its labels', label='Small labels', words='Other words', card='Menu rows and cards', big='Results: its heading', row='Results: its rows', example='The example')

import re
def sample(t, n):
    t = t.strip()
    if n <= 2: return 'a number or a sign'
    h = len(t) // 2
    if len(t) % 2 == 0 and t[:h] == t[h:]: t = t[:h]
    t = re.sub(r'^\d+!?(?=[A-Z])', '', t); parts = re.split(r'(?<=[a-z0-9’])(?=[A-Z])|(?<=[a-z])(?=[0-9])', t)
    if len(parts) > 1 and len(parts[0]) >= 5: t = parts[0]
    return t[:48] + ('…' if len(t) > 48 else '')
def img(nid, w, q):
    im = Image.open('%s/%s' % (SRC, N[nid]['img'])).convert('RGB'); im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'JPEG', quality=q, optimize=True); return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()

# ---------------------------------------------------------------- the line Next follows, and what hangs under each screen
main = [nid for nid in N if N[nid].get('kind') != 'reply' and not nid.startswith('bys-results-')]
kids, qOf = {}, {}
for nid in main:
    k = []
    if N[nid].get('kind') == 'question':
        for e in E:
            if e['a'] == nid and e['kind'] == 'choice' and e['b'] in N and e['b'] not in k:
                k.append(e['b'])
                for e2 in E:                                     # a reply reached from this reply's own buttons
                    if e2['a'] == e['b'] and e2['kind'] == 'button' and e2['b'] in N and N[e2['b']].get('kind') == 'reply' and e2['b'] not in k: k.append(e2['b'])
        for x in k: qOf[x] = nid
    if nid == 'bys-results': k = [x for x in ('bys-results-ready', 'bys-results-issue') if x in N]
    kids[nid] = k
placed = set(main) | {x for v in kids.values() for x in v}
for nid in N:
    if nid not in placed: main.append(nid); kids[nid] = []
secOf = lambda nid: 'The way in' if N[nid]['sec'] == 'way in' else N[nid]['sec']

def layout(lanes):
    pos, secs, y, maxc = {}, [], 0, 0
    for li, lane in enumerate(lanes):
        rows = 1 + max(len(kids[n]) for n in lane); top = y + HS
        for c, nid in enumerate(lane):
            pos[nid] = dict(x=X0 + c * CW, y=top, c=c, r=0, l=li)
            for r, k in enumerate(kids[nid]): pos[k] = dict(x=X0 + c * CW, y=top + (r + 1) * RH, c=c, r=r + 1, l=li)
        runs = []
        for c, nid in enumerate(lane):
            if runs and runs[-1][0] == secOf(nid): runs[-1][2] = c
            else: runs.append([secOf(nid), c, c])
        for name, a, b in runs:
            rr = 1 + max(len(kids[n]) for n in lane[a:b + 1])
            secs.append(dict(t=name, x=X0 + a * CW - 26, y=y + CH, w=(b - a + 1) * CW - 28, h=LS + rr * RH - 24))
        maxc = max(maxc, len(lane)); y = top + rows * RH + 10
    return dict(pos=pos, secs=secs, world=[X0 * 2 + maxc * CW - (CW - NW), y + 40])
def split(seq):                                                  # two lanes, cut where a section starts, as evenly as it can be
    cuts = [i for i in range(1, len(seq)) if secOf(seq[i]) != secOf(seq[i - 1])]
    if not cuts: return [seq]
    i = min(cuts, key=lambda i: abs(i - (len(seq) - i))); return [seq[:i], seq[i:]]
LAY = dict(wide=layout([main]), tall=layout(split(main)))

# ---------------------------------------------------------------- what to say under each screen, and what to look at
def name(nid):
    if nid in N: return N[nid]['title']
    if nid.startswith('ext:'): return 'a website (' + nid[4:].split('/')[2] + ')'
    return 'the page “%s”' % M.get('names', {}).get(nid, nid)
FLAGS, NOTES = {}, {}
def flag(nid, t, badge=True):
    d = FLAGS if badge else NOTES
    if t not in d.setdefault(nid, []): d[nid].append(t)
F = dict(half=[], stay=[], start=[], past=[], skip=[], auto=[])
ORDER = dict(next=0, back=1, auto=2, choice=3, button=4, link=5)
def autoTo(nid):
    for e in E:
        if e['a'] == nid and e['kind'] == 'auto': return e['b']
for nid, n in N.items():
    n['moves'] = sorted([dict(e) for e in E if e['a'] == nid], key=lambda e: ORDER.get(e['kind'], 9))
    sizes = {}
    for k, v in n['text'].items():
        sz, wt, fam, role = k.split('|'); sz = float(sz); sizes.setdefault(sz, []).append(dict(w=wt, f=fam, role=ROLE.get(role, role), s=sample(v['s'], v['n']), n=v['n']))
    n['sizes'] = [dict(px=sz, apple=apple(sz)[0], ok=apple(sz)[1], uses=sorted(u, key=lambda x: -x['n'])) for sz, u in sorted(sizes.items(), reverse=True)]
    kind = n.get('kind')
    if kind == 'example-half': flag(nid, 'Next and Back never land on this half. It is seen only by waiting on the points, and then for a few seconds.'); F['half'].append(nid)
    for e in n['moves']:
        tk = N[e['b']].get('kind') if e['b'] in N else None
        if e['kind'] == 'auto':
            e['phase'] = 'from its start' if e.get('phase', '').startswith('point') else e.get('phase', '')
            if kind == 'reply' and nid not in F['auto']: F['auto'].append(nid)
        if e['kind'] == 'button' and e['via'] == 'Watch again': e['phase'] = 'from its start'
        if e['kind'] == 'next' and tk == 'example' and e.get('left') and (e['b'] + '-first') in N:
            flag(nid, 'Next jumps into the example’s second half (details match). Its first half (details differ) is seen only if you wait on this screen instead of tapping Next.'); F['half'].append(nid)
        if e['kind'] == 'back' and tk == 'example' and e.get('left'):
            first = (e['b'] + '-first') in N
            flag(nid, 'Back lands %s. It plays its last %d seconds, and then the guide goes forward again by itself, back to this screen.%s' % ('in the example’s second half (details match)' if first else 'part way through the example', e['left'],
                 ' The first half (details differ) cannot be reached with Back.' if first else ''), nid in main)
            if nid in main: F['stay'].append(nid); F['half'] += [nid] if first else []
        if e['kind'] == 'back' and tk == 'points' and e.get('phase', '').startswith('point') and kind in ('question', 'reply'):
            flag(nid, 'Back shows the points, finished. About %d seconds later the guide goes forward again by itself, to “%s”.' % (N[e['b']].get('auto', 2), name(autoTo(e['b']))), nid in main)
            if nid in main: F['stay'].append(nid)
        if e['kind'] == 'back' and e.get('phase') == 'from its start' and tk == 'points' and e['b'] != nid and nid in main:
            flag(nid, 'Back goes to the START of “%s”, which types itself again from its first line. It does not go to the screen you came from (that part’s last question).' % name(e['b'])); F['start'].append(nid)
        if e['kind'] == 'next' and kind == 'question':
            flag(nid, 'Next goes on without an answer (the question is left unanswered).', False); F['skip'].append(nid)
        if e['kind'] == 'back' and kind == 'reply' and nid in qOf and e['b'] != qOf[nid]:
            flag(nid, 'Back goes past this reply’s own question, to “%s”. Change answer (or Try again) is the way back to the question.' % name(e['b']), False); F['past'].append(nid)
        if e['kind'] in ('next', 'back') and e.get('presses', 1) > 1: e['note'] = '%d presses: the first %d step %s through this screen’s own points, one at a time' % (e['presses'], e['presses'] - 1, 'back' if e['kind'] == 'back' else 'on')

nodes = []
for k, n in N.items():
    nodes.append(dict(id=k, t=n['title'], sec=secOf(k), kind=n.get('kind', 'page'), main=k in main, lo=img(k, NW, 62), hi=img(k, 640, 74), sizes=n['sizes'], note=n.get('note', ''), flags=FLAGS.get(k, []), notes=NOTES.get(k, []),
                      moves=[dict(via=e['via'], kind=e['kind'], to=e['b'], toName=name(e['b']), phase=e.get('phase', ''), presses=e.get('presses', 1), note=e.get('note', '')) for e in n['moves']]))
audit = {}
for n in nodes:
    for s in n['sizes']:
        for u in s['uses']: a = audit.setdefault((s['px'], u['role']), dict(ids=set(), s=u['s'])); a['ids'].add(n['id'])
AUD = [dict(px=px, role=role, apple=apple(px)[0], ok=apple(px)[1], n=len(v['ids']), s=v['s']) for (px, role), v in sorted(audit.items(), key=lambda kv: (-kv[0][0], kv[0][1]))]
allpx = sorted({a['px'] for a in AUD}, reverse=True); offpx = [p for p in allpx if not apple(p)[1]]
nQ = sum(1 for n in N.values() if n.get('kind') == 'question'); nR = sum(1 for n in N.values() if n.get('kind') == 'reply')
FINDS = []
if F['stay']: FINDS.append(dict(t='Back does not stay on the screen it shows', go=F['stay'][0],
    d='Back from a question shows the screen before it (the points, or the example). That screen is one that plays, so it does not wait: about 2 seconds later (3 to 6 seconds on an example) the guide goes forward again by itself, to the question you just left. This is so on %d screens.' % len(set(F['stay']))))
if F['half']: FINDS.append(dict(t='The Matching details example: its first half is skipped', go=next((x for x in F['half'] if N[x].get('kind') == 'example-half'), F['half'][0]),
    d='The example has two halves: first the details differ, then they match. Next from the points jumps straight into the second half. Back from the question lands in the second half too. The first half is seen only by waiting on the points without tapping, and then it is fully shown for less than 2 seconds.'))
if F['start']: FINDS.append(dict(t='Back from the start of a part goes to the start of the part before', go=F['start'][1 if len(F['start']) > 1 else 0],
    d='On %d screens (the first screen of Parts 2 to 5), Back goes to the beginning of the part before, which then types itself again from its first line. It passes over that part’s questions, which are the screens you came from.' % len(set(F['start']))))
if F['past']: FINDS.append(dict(t='Back from a reply goes past its own question', go=F['past'][0],
    d='After an answer, Back does not return to the question. It goes to the screen before the question. Change answer, or Try again, is the only way back to the question. This is so on %s.' % ('all %d replies' % nR if len(set(F['past'])) == nR else '%d of the %d replies' % (len(set(F['past'])), nR))))
if F['skip']: FINDS.append(dict(t='Next on a question goes on without an answer', go=F['skip'][0],
    d='On %s, Next moves on and the question is left unanswered.' % ('all %d questions' % nQ if len(set(F['skip'])) == nQ else '%d of the %d questions' % (len(set(F['skip'])), nQ))))
if F['auto']: FINDS.append(dict(t='A right answer moves on by itself', go=F['auto'][0],
    d='After %d of the replies (the right answers) the guide waits about 3.5 seconds and goes on by itself. The other replies wait for a tap.' % len(F['auto'])))
FINDS.append(dict(t='Text sizes', go='', d='These %d screens use %d different text sizes: %s. %d of them are not among Apple’s text sizes: %s. Open Text sizes for the list.' % (len(N), len(allpx), ', '.join('%g' % p for p in allpx), len(offpx), ', '.join('%g' % p for p in offpx))))
DATA = dict(v=MV, trial=TV, url=M['url'], size=[W, H], nw=NW, nh=NH, cap=CAP, ch=CH, ls=LS, lay=LAY, nodes=nodes, audit=AUD, finds=FINDS)

PAGE = r'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no, viewport-fit=cover">
<title>GM Early Years trial map</title>
<meta name="claude:search" content="A zoomable map of the trial version of the GM Early Years App iPhone guide. Each box is a picture of one finished screen, joined by lines that show where Back and Next lead. Pinch or drag to move about and tap a screen to see its buttons, where each one goes and its text sizes. Also called a wireframe, flow map or screen flow.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@700;800&family=Source+Sans+3:wght@400;600;700&display=swap">
<style>
/* One canvas that pans and zooms. Screens sit on the line Next follows, left to right; a question's replies hang under it. Light only: the pictures are of a light page. */
:root{color-scheme:light;--ink:#0F2A3D;--mute:#4F6170;--line:#C9D6DF;--teal:#0E6E8C;--mag:#B02A5B;--amb:#B25E00;--bg:#EEF3F6;--lab:28px;
  --display:"Montserrat","Avenir Next","Segoe UI",system-ui,sans-serif;--body:"Source Sans 3",-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
:focus-visible{outline:3px solid #F5B400;outline-offset:2px}
*{box-sizing:border-box}html,body{margin:0;height:100%;overflow:hidden;background:var(--bg);color:var(--ink);font:16px/1.35 var(--body);-webkit-text-size-adjust:100%;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}
#vp{position:fixed;inset:0;overflow:hidden;touch-action:none;cursor:grab}#vp.drag{cursor:grabbing}
#world{position:absolute;left:0;top:0;transform-origin:0 0;will-change:transform}
.sec{position:absolute;border-radius:26px;background:rgba(255,255,255,.6);border:2px solid #DCE6EC}
.sl{position:absolute;white-space:nowrap;line-height:1.05;padding:3px 12px 5px 8px;margin-left:-8px;z-index:2;pointer-events:none;background:rgba(248,251,252,.92);border-radius:12px;overflow:hidden}
.sl b{display:block;font:800 min(var(--lab),var(--cap,92px))/1.05 var(--display);color:var(--ink)}.sl span{display:block;font-size:calc(min(var(--lab),var(--cap,92px))*.62);font-weight:600;color:var(--mute);margin-top:.12em}
#world.far .sl span{display:none}
.nd{position:absolute;width:250px;z-index:3}
.nd .ph{display:block;width:250px;border-radius:22px;background:#fff;box-shadow:0 10px 26px rgba(15,42,61,.18),0 0 0 2px #B9C8D2;overflow:hidden}
.nd.kid .ph{box-shadow:0 6px 16px rgba(15,42,61,.12),0 0 0 2px #CBD7DF}
.nd img{display:block;width:100%;height:auto;pointer-events:none;-webkit-user-drag:none}
.nd .cp{padding:10px 4px 0}.nd .tt{font-size:15px;font-weight:700;line-height:1.25}
.nd .mv{font-size:12.5px;color:var(--mute);margin-top:3px;line-height:1.3}.nd .mv i{font-style:normal;font-weight:800}
.nd .mv .nx{color:var(--teal)}.nd .mv .bk{color:var(--mag)}
.nd .fl{position:absolute;right:-12px;top:-14px;min-width:34px;height:34px;border-radius:17px;background:var(--amb);color:#fff;font-weight:800;font-size:18px;display:flex;align-items:center;justify-content:center;padding:0 9px;box-shadow:0 2px 6px rgba(0,0,0,.25);border:2px solid #fff}
#world.far .nd .fl{transform:scale(2.4);transform-origin:100% 0}
.nd.sel .ph{box-shadow:0 0 0 6px #F5B400,0 12px 30px rgba(15,42,61,.3)}
.nd.dim{opacity:.25}
svg#ar{position:absolute;left:0;top:0;overflow:visible;pointer-events:none;z-index:1}
#ar path{fill:none;stroke-width:3.5;stroke-linejoin:round;stroke-linecap:round}#ar .next{stroke:var(--teal)}#ar .back{stroke:var(--mag);stroke-dasharray:10 8}
#world.far #ar path{stroke-width:7}
#ar .choice,#ar .button,#ar .link{stroke:#7C8C98;stroke-width:2.5}#ar .auto{stroke:#5F707C;stroke-width:3;stroke-dasharray:2 8}
#ar .minor{opacity:0}#ar .minor.show{opacity:1}#ar .dimp{opacity:.07}#ar .minor.dimp{opacity:0}
#top{position:fixed;left:0;right:0;top:0;padding:calc(8px + env(safe-area-inset-top)) 12px 8px;background:rgba(255,255,255,.95);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);border-bottom:1px solid var(--line);z-index:5}
#top h1{margin:0;font:800 15.5px/1.2 var(--display);text-wrap:balance}#top p{margin:2px 0 0;font-size:12.5px;color:var(--mute);line-height:1.3}
#lg{display:flex;gap:4px 9px;flex-wrap:wrap;margin-top:5px;font-size:11.5px;color:var(--mute)}#lg span{display:inline-flex;align-items:center;gap:4px;white-space:nowrap}
#lg i{display:inline-block;width:15px;height:0;border-top:3px solid var(--teal)}#lg i.b{border-top:3px dashed var(--mag)}#lg i.c{border-top:2px solid #7C8C98}#lg i.d{border-top:3px dotted #7C8C98}#lg em{font-style:normal;display:inline-flex;width:18px;height:18px;border-radius:9px;background:var(--amb);color:#fff;font-weight:800;font-size:11px;align-items:center;justify-content:center}
#ctl{position:fixed;right:12px;bottom:calc(14px + env(safe-area-inset-bottom));display:flex;flex-direction:column;gap:8px;z-index:6}
#ctl button,#tabs button{appearance:none;-webkit-appearance:none;border:1px solid var(--line);background:#fff;color:var(--ink);font:700 16px/1 var(--body);min-width:48px;height:48px;border-radius:24px;box-shadow:0 3px 10px rgba(15,42,61,.16);padding:0 14px}
#tabs{position:fixed;left:12px;bottom:calc(14px + env(safe-area-inset-bottom));display:flex;gap:8px;z-index:6;flex-wrap:wrap;max-width:calc(100% - 84px)}
#sheet{position:fixed;left:0;right:0;bottom:0;margin:0 auto;max-width:640px;max-height:82%;background:#fff;border-radius:20px 20px 0 0;box-shadow:0 -10px 40px rgba(15,42,61,.3);z-index:9;transform:translateY(105%);transition:transform .22s ease;display:flex;flex-direction:column;-webkit-user-select:text;user-select:text}
#sheet.on{transform:none}#sheet header{display:flex;align-items:flex-start;gap:10px;padding:12px 12px 8px 16px;border-bottom:1px solid var(--line)}
#sheet h2{margin:0;font:700 17px/1.25 var(--display);flex:1;padding-top:10px;text-wrap:balance}#sheet .x{appearance:none;-webkit-appearance:none;border:0;background:#EEF3F6;width:44px;height:44px;border-radius:22px;font-size:24px;line-height:1;color:var(--ink);flex:none}
#sb{overflow:auto;-webkit-overflow-scrolling:touch;padding:12px 16px calc(20px + env(safe-area-inset-bottom));font-size:16px}
#sb h3{margin:18px 0 6px;font:700 12px/1.3 var(--display);letter-spacing:.08em;text-transform:uppercase;color:var(--mute)}#sb h3:first-child{margin-top:0}
#sb p{margin:0 0 8px}
#sb .big{display:block;width:min(100%,340px);margin:0 auto 10px;border-radius:18px;box-shadow:0 0 0 2px #B9C8D2}
#sb ul{margin:0;padding:0;list-style:none}#sb li{padding:8px 0;border-bottom:1px solid #E6EDF1}#sb li:last-child{border-bottom:0}
#sb .k{font-weight:800}#sb .k.next{color:var(--teal)}#sb .k.back{color:var(--mag)}#sb small{display:block;color:var(--mute);font-size:13.5px;margin-top:2px}
#sb .go{appearance:none;-webkit-appearance:none;display:block;border:1px solid var(--line);background:#F4F8FA;border-radius:12px;font:600 15px/1.2 var(--body);color:var(--ink);padding:9px 12px;margin-top:6px;min-height:44px;text-align:left}
#sb .warn{background:#FFF4E2;border-left:4px solid var(--amb);padding:9px 12px;border-radius:8px;margin:0 0 8px}#sb .info{background:#EEF5FA;border-left:4px solid #7FA8C2;padding:9px 12px;border-radius:8px;margin:0 0 8px}
#sb table{width:100%;border-collapse:collapse;font-size:14.5px;font-variant-numeric:tabular-nums}#sb td,#sb th{padding:6px 6px 6px 0;border-bottom:1px solid #E6EDF1;text-align:left;vertical-align:top}#sb th{font-size:12.5px;color:var(--mute);font-weight:600}
#sb .no{color:var(--amb);font-weight:700}#sb .ok{color:#14845A;font-weight:700}
@media (max-height:480px){#top{display:flex;align-items:center;gap:4px 16px;flex-wrap:wrap;padding-top:calc(5px + env(safe-area-inset-top));padding-bottom:5px}#top p{display:none}#lg{margin-top:0}#sheet{max-height:92%}}
#sb .fi{padding:10px 0;border-bottom:1px solid #E6EDF1}#sb .fi:last-child{border-bottom:0}#sb .fi b{display:block;margin-bottom:2px}
</style></head><body>
<div id="vp"><div id="world"><svg id="ar"></svg></div></div>
<div id="top"><h1 id="h1"></h1><p id="sub"></p>
<div id="lg"><span><i></i>Next</span><span><i class="b"></i>Back</span><span><i class="d"></i>by itself</span><span><i class="c"></i>a choice</span><span><em>!</em>look at</span></div></div>
<div id="tabs"><button id="fd" type="button">Findings</button><button id="au" type="button">Text sizes</button><button id="ab" type="button">About</button></div>
<div id="ctl"><button id="zi" type="button" aria-label="Zoom in">+</button><button id="zo" type="button" aria-label="Zoom out">−</button><button id="fit" type="button">All</button></div>
<div id="sheet" role="dialog" aria-modal="false"><header><h2 id="sh"></h2><button class="x" id="sx" type="button" aria-label="Close">×</button></header><div id="sb"></div></div>
<script>
var D=/*DATA*/null;
(function(){
var vp=document.getElementById('vp'), world=document.getElementById('world'), ar=document.getElementById('ar'), sheet=document.getElementById('sheet'), sb=document.getElementById('sb'), sh=document.getElementById('sh');
var T={x:0,y:0,k:1}, byId={}, els={}, sel=null, NS='http://www.w3.org/2000/svg', L=null, LN='', arrows=[], decor=[];
document.getElementById('h1').textContent='Map '+D.v+' of trial '+D.trial+': Before you sign in'; document.getElementById('sub').textContent=D.nodes.length+' screens, each shown finished. Pinch to zoom, drag to move, tap a screen.';
function esc(s){ return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]}); }
function mvLine(n,kind,lab){ var m=n.moves.filter(function(x){return x.kind===kind})[0]; if(!m) return '';
  return '<div class="mv"><i class="'+(kind==='next'?'nx':'bk')+'">'+lab+'</i> → '+esc(m.toName)+(m.phase?' ('+esc(m.phase)+')':'')+(m.presses>1?' · '+m.presses+' presses':'')+'</div>'; }
D.nodes.forEach(function(n){ byId[n.id]=n; var e=document.createElement('div'); e.className='nd'+(n.main?'':' kid'); e.dataset.id=n.id;
  e.innerHTML='<span class="ph"><img alt="" width="'+D.nw+'" height="'+D.nh+'" src="'+n.lo+'"></span>'+(n.flags.length?'<span class="fl">!</span>':'')+
   '<div class="cp"><div class="tt">'+esc(n.t)+'</div>'+mvLine(n,'next','Next')+mvLine(n,'back','Back')+'</div>';
  world.appendChild(e); els[n.id]=e; });
var defs=document.createElementNS(NS,'defs'); defs.innerHTML=['next:#0E6E8C','back:#B02A5B','choice:#7C8C98'].map(function(s){ var a=s.split(':'); return '<marker id="h-'+a[0]+'" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="'+a[1]+'" stroke="none"/></marker>'; }).join(''); ar.appendChild(defs);
/* ---- arrows */
function P(id){ return L.pos[id]; }
function rr(pts){ var d='M'+pts[0][0]+','+pts[0][1], R=22; for(var i=1;i<pts.length-1;i++){ var a=pts[i-1], b=pts[i], c=pts[i+1]; var l1=Math.hypot(b[0]-a[0],b[1]-a[1])||1, l2=Math.hypot(c[0]-b[0],c[1]-b[1])||1, r=Math.min(R,l1/2,l2/2);
    var p=[b[0]-(b[0]-a[0])/l1*r,b[1]-(b[1]-a[1])/l1*r], q=[b[0]+(c[0]-b[0])/l2*r,b[1]+(c[1]-b[1])/l2*r]; d+=' L'+p[0]+','+p[1]+' Q'+b[0]+','+b[1]+' '+q[0]+','+q[1]; } var z=pts[pts.length-1]; return d+' L'+z[0]+','+z[1]; }
function laneTop(l){ var y=1e9; D.nodes.forEach(function(n){ var p=P(n.id); if(p.l===l&&p.r===0) y=Math.min(y,p.y); }); return y-D.ls-D.ch; }
function path(a,b,kind){ var A=P(a), B=P(b); if(!A||!B||a===b) return null; var w=D.nw, h=D.nh, fwd=(kind==='next'||kind==='auto'), bk=(kind==='back'), yN=h*.34, yB=h*.64;
  if(A.l===B.l&&A.r===0&&B.r===0&&Math.abs(B.c-A.c)===1){                                   /* neighbours on the line */
    var yy=bk?yB:yN; return B.c>A.c?rr([[A.x+w,A.y+yy],[B.x,B.y+yy]]):rr([[A.x,A.y+yy],[B.x+w,B.y+yy]]); }
  if(A.l===B.l&&A.c===B.c){                                                                /* same column: a question and its replies */
    if(B.r>A.r){ if(B.r-A.r===1) return rr([[A.x+w/2-40,A.y+h+D.cap+4],[B.x+w/2-40,B.y]]); var x=A.x-12-6*(B.r-A.r); return rr([[A.x,A.y+h*.8],[x,A.y+h*.8],[x,B.y+h*.2],[B.x,B.y+h*.2]]); }
    var x2=A.x+w+12+6*(A.r-B.r); return rr([[A.x+w,A.y+h*.3],[x2,A.y+h*.3],[x2,B.y+h*.8],[B.x+w,B.y+h*.8]]); }
  var ahead=(B.l>A.l)||(B.l===A.l&&B.c>A.c);
  if(A.l===B.l&&B.r===0&&A.r>0&&Math.abs(B.c-A.c)===1){                                     /* a reply to the next (or the one before) screen on the line */
    var gx=ahead?A.x+w+40-(bk?14:0):A.x-40+(fwd?14:0), sy=A.y+h*(bk?.6:.4), ty=B.y+h*(bk?.8:.2);
    return rr([[ahead?A.x+w:A.x,sy],[gx,sy],[gx,ty],[ahead?B.x:B.x+w,ty]]); }
  /* far: out to the gutter beside A, along the channel above B's lane, down onto B's top */
  var off=fwd?0:bk?12:24, gx2=ahead?A.x+w+40-off:A.x-40+off, sy2=A.y+(bk?yB:yN)+(fwd||bk?0:h*.16), cy=laneTop(B.l)+(fwd?24:bk?40:56), tx=B.x+w/2+(fwd?-34:bk?34:0);
  return rr([[ahead?A.x+w:A.x,sy2],[gx2,sy2],[gx2,cy],[tx,cy],[tx,B.y]]); }
function setLayout(name){ if(name===LN) return; LN=name; L=D.lay[name]; world.style.width=L.world[0]+'px'; world.style.height=L.world[1]+'px'; ar.setAttribute('width',L.world[0]); ar.setAttribute('height',L.world[1]);
  decor.forEach(function(e){ e.remove(); }); decor=[]; arrows.forEach(function(a){ a.el.remove(); }); arrows=[];
  L.secs.forEach(function(s){ var e=document.createElement('div'); e.className='sec'; e.style.cssText='left:'+s.x+'px;top:'+s.y+'px;width:'+s.w+'px;height:'+s.h+'px'; world.insertBefore(e,ar); decor.push(e);
    var t=String(s.t), i=t.indexOf(': '), l=document.createElement('div'); l.className='sl'; l.style.cssText='left:'+(s.x+24)+'px;top:'+(s.y+10)+'px;max-width:'+(s.w-36)+'px;--cap:'+Math.round((s.w-60)/((i>0?i:t.length)*.64))+'px';
    l.innerHTML=i>0?'<b>'+esc(t.slice(0,i))+'</b><span>'+esc(t.slice(i+2))+'</span>':'<b>'+esc(t)+'</b>'; world.appendChild(l); decor.push(l); });
  D.nodes.forEach(function(n){ var p=P(n.id), e=els[n.id]; e.style.left=p.x+'px'; e.style.top=p.y+'px'; });
  D.nodes.forEach(function(n){ var seen={}; n.moves.forEach(function(m){ if(!byId[m.to]||seen[m.kind+m.to]) return; seen[m.kind+m.to]=1; var d=path(n.id,m.to,m.kind); if(!d) return; var pe=document.createElementNS(NS,'path'); pe.setAttribute('d',d);
    var minor=!(((m.kind==='next'||m.kind==='back')&&n.main)||m.kind==='choice'||(m.kind==='auto'&&n.main&&!n.moves.some(function(x){return x.kind==='next'&&x.to===m.to}))); pe.setAttribute('class',m.kind+(minor?' minor':''));
    pe.setAttribute('marker-end','url(#h-'+(m.kind==='next'?'next':m.kind==='back'?'back':'choice')+')'); ar.appendChild(pe); arrows.push({el:pe,a:n.id,b:m.to,minor:minor}); }); });
  mark(sel); }
/* ---- pan and zoom */
function apply(){ world.style.transform='translate('+T.x+'px,'+T.y+'px) scale('+T.k+')'; world.style.setProperty('--lab',Math.max(28,Math.min(92,13/T.k))+'px'); world.classList.toggle('far',T.k<.3); clearTimeout(apply.t); apply.t=setTimeout(detail,140); }
function topH(){ return document.getElementById('top').offsetHeight; }
function zoomAt(cx,cy,f){ var k=Math.max(.03,Math.min(3.2,T.k*f)); f=k/T.k; T.x=cx-(cx-T.x)*f; T.y=cy-(cy-T.y)*f; T.k=k; apply(); }
function fitBox(x,y,w,h,pad){ var W=vp.clientWidth, H=vp.clientHeight-topH()-(vp.clientWidth>vp.clientHeight?8:74); var k=Math.min((W-pad*2)/w,(H-pad*2)/h); T.k=Math.max(.03,Math.min(2.2,k)); T.x=(W-w*T.k)/2-x*T.k; T.y=topH()+4+(H-h*T.k)/2-y*T.k; apply(); }
function fitAll(){ setLayout(vp.clientWidth>vp.clientHeight*1.15?'wide':'tall'); fitBox(0,0,L.world[0],L.world[1],6); }
function detail(){ var W=vp.clientWidth, H=vp.clientHeight; D.nodes.forEach(function(n){ var e=els[n.id], im=e.querySelector('img'), p=P(n.id); var x=p.x*T.k+T.x, y=p.y*T.k+T.y, w=D.nw*T.k, h=D.nh*T.k; var vis=x<W+120&&x+w>-120&&y<H+120&&y+h>-120;
  var want=(vis&&w>150)?'hi':'lo'; if(im.dataset.r!==want){ im.dataset.r=want; im.src=n[want]; } }); }
var PT={}, last=null, moved=0, t0=0;
vp.addEventListener('pointerdown',function(e){ PT[e.pointerId]={x:e.clientX,y:e.clientY}; if(Object.keys(PT).length===1){ moved=0; t0=Date.now(); } try{ vp.setPointerCapture(e.pointerId); }catch(x){} vp.classList.add('drag'); last=null; });
vp.addEventListener('pointermove',function(e){ if(!PT[e.pointerId]) return; var ids=Object.keys(PT), p=PT[e.pointerId];
  if(ids.length===1){ var dx=e.clientX-p.x, dy=e.clientY-p.y; T.x+=dx; T.y+=dy; moved+=Math.abs(dx)+Math.abs(dy); p.x=e.clientX; p.y=e.clientY; apply(); }
  else { p.x=e.clientX; p.y=e.clientY; var a=PT[ids[0]], b=PT[ids[1]], d=Math.max(1,Math.hypot(a.x-b.x,a.y-b.y)), cx=(a.x+b.x)/2, cy=(a.y+b.y)/2;
    if(last){ T.x+=cx-last.cx; T.y+=cy-last.cy; zoomAt(cx,cy,d/last.d); } last={d:d,cx:cx,cy:cy}; moved+=99; } });
function up(e){ if(!PT[e.pointerId]) return; delete PT[e.pointerId]; last=null; if(Object.keys(PT).length) return; vp.classList.remove('drag');
  if(moved<10&&Date.now()-t0<500){ var hit=null, x=(e.clientX-T.x)/T.k, y=(e.clientY-T.y)/T.k, pad=Math.max(0,(24/T.k-D.nw)/2);
    D.nodes.forEach(function(n){ var p=P(n.id); if(x>=p.x-pad&&x<=p.x+D.nw+pad&&y>=p.y-pad&&y<=p.y+D.nh+D.cap+pad) hit=n.id; });
    if(hit) open(hit); else close(); } }
vp.addEventListener('pointerup',up); vp.addEventListener('pointercancel',up);
vp.addEventListener('wheel',function(e){ e.preventDefault(); if(e.ctrlKey||e.metaKey){ zoomAt(e.clientX,e.clientY,Math.exp(-e.deltaY*.01)); } else if(e.deltaMode!==0||(Math.abs(e.deltaY)>=40&&Math.abs(e.deltaX)<2)){ zoomAt(e.clientX,e.clientY,Math.exp(-e.deltaY*(e.deltaMode?.05:.0022))); } else { T.x-=e.deltaX; T.y-=e.deltaY; apply(); } },{passive:false});
['gesturestart','gesturechange','gestureend'].forEach(function(t){ document.addEventListener(t,function(e){ e.preventDefault(); }); });
document.getElementById('zi').onclick=function(){ zoomAt(vp.clientWidth/2,(vp.clientHeight+topH())/2,1.6); };
document.getElementById('zo').onclick=function(){ zoomAt(vp.clientWidth/2,(vp.clientHeight+topH())/2,1/1.6); };
document.getElementById('fit').onclick=function(){ close(); LN=''; fitAll(); };
/* ---- the details of one screen */
function mark(id){ sel=id; D.nodes.forEach(function(n){ var on=!id||n.id===id||byId[id].moves.some(function(m){return m.to===n.id})||n.moves.some(function(m){return m.to===id}); els[n.id].classList.toggle('dim',!on); els[n.id].classList.toggle('sel',n.id===id); });
  arrows.forEach(function(a){ var mine=!!id&&a.a===id; a.el.classList.toggle('dimp',!!id&&!mine); a.el.classList.toggle('show',mine); }); }
function goTo(id){ var p=P(id); if(!p) return; var W=vp.clientWidth, room=vp.clientHeight-topH()-90, kf=Math.min(1,room/(D.nh+D.cap)); if(T.k<kf*.75||T.k>kf*2.2) T.k=kf; T.x=W/2-(p.x+D.nw/2)*T.k; T.y=topH()+14-p.y*T.k; apply(); }
function kindWord(m){ return m.kind==='next'?'Next':m.kind==='back'?'Back':m.kind==='auto'?'Left alone':'“'+esc(m.via)+'”'; }
function cap1(s){ return s.charAt(0).toUpperCase()+s.slice(1); }
function open(id){ var n=byId[id]; mark(id); sh.textContent=n.t; var h='';
  h+='<img class="big" alt="" src="'+n.hi+'">';
  if(n.flags.length||n.note){ h+='<h3>To look at</h3>'+n.flags.map(function(f){return '<p class="warn">'+esc(f)+'</p>'}).join('')+(n.note?'<p class="warn">'+esc(n.note)+'</p>':''); }
  if(n.notes.length){ h+='<h3>Worth knowing</h3>'+n.notes.map(function(f){return '<p class="info">'+esc(f)+'</p>'}).join(''); }
  h+='<h3>Where the buttons go (found by tapping them)</h3><ul>'+(n.moves.length?n.moves.map(function(m){
    return '<li><span class="k '+m.kind+'">'+kindWord(m)+'</span> → '+esc(m.toName)+(m.kind==='auto'?'<small>'+esc(cap1(m.via))+'</small>':'')+(m.phase?'<small>Arrives: '+esc(m.phase)+'</small>':'')+(m.note?'<small>'+esc(m.note)+'</small>':'')+(byId[m.to]?'<button class="go" type="button" data-go="'+esc(m.to)+'">Show that screen</button>':'')+'</li>'; }).join(''):'<li>Nothing was measured here.</li>')+'</ul>';
  var from=D.nodes.filter(function(x){ return x.id!==id&&x.moves.some(function(m){return m.to===id}); });
  if(from.length) h+='<h3>How you get here</h3><ul>'+from.map(function(x){ var ms=x.moves.filter(function(m){return m.to===id}).map(kindWord).filter(function(v,i,a){return a.indexOf(v)===i});
    return '<li>'+ms.join(', ')+' <small>on: '+esc(x.t)+'</small><button class="go" type="button" data-go="'+esc(x.id)+'">Show that screen</button></li>'; }).join('')+'</ul>';
  h+='<h3>Text sizes on this screen</h3><table><tr><th>Size</th><th>Used for</th><th>Apple’s text style</th></tr>'+n.sizes.map(function(s){ var u=s.uses.map(function(x){return x.role}).filter(function(v,i,a){return a.indexOf(v)===i}).join('; ');
    return '<tr><td><b>'+s.px+'</b></td><td>'+esc(u)+'<small>“'+esc(s.uses[0].s)+'”</small></td><td class="'+(s.ok?'ok':'no')+'">'+esc(s.apple)+'</td></tr>'; }).join('')+'</table>';
  sb.innerHTML=h; sb.scrollTop=0; sheet.classList.add('on'); goTo(id); }
function close(){ sheet.classList.remove('on'); mark(null); }
function show(title,html){ mark(null); sh.textContent=title; sb.innerHTML=html; sb.scrollTop=0; sheet.classList.add('on'); }
document.getElementById('sx').onclick=close;
sb.addEventListener('click',function(e){ var g=e.target.closest('[data-go]'); if(g) open(g.dataset.go); });
document.getElementById('au').onclick=function(){ show('Text sizes on these screens','<p>On iPhone, Apple’s default reading size is 17 and its smallest is 11. Its text styles at the default setting are 34, 28, 22, 20, 17, 16, 15, 13, 12 and 11. Below is every size these '+D.nodes.length+' screens use, largest first, as measured on the screen.</p><table><tr><th>Size</th><th>Used for</th><th>Screens</th><th>Apple’s text style</th></tr>'+
  D.audit.map(function(a){ return '<tr><td><b>'+a.px+'</b></td><td>'+esc(a.role)+'<small>“'+esc(a.s)+'”</small></td><td>'+a.n+'</td><td class="'+(a.ok?'ok':'no')+'">'+esc(a.apple)+'</td></tr>'; }).join('')+'</table>'); };
document.getElementById('fd').onclick=function(){ show('What the taps found',D.finds.map(function(f){ return '<div class="fi"><b>'+esc(f.t)+'</b>'+esc(f.d)+(f.go&&byId[f.go]?'<button class="go" type="button" data-go="'+esc(f.go)+'">Show an example</button>':'')+'</div>'; }).join('')); };
document.getElementById('ab').onclick=function(){ show('About this map','<p>This is map '+esc(D.v)+' of trial '+esc(D.trial)+' of the guide, in the Professional look. It covers one way through: Troubleshooting, the Sign-in troubleshooter, and Before you sign in.</p><p>Every picture is the real screen, finished: all its words are typed and nothing is still moving. The pictures are '+D.size[0]+' by '+D.size[1]+', the size of an iPhone 11 in Safari with Display Zoom. They were drawn by Chrome’s engine, not Safari’s, so a line may break in a slightly different place on a real iPhone.</p><p>Back and Next were found by tapping the real buttons on each screen and noting where the guide went. A solid line is Next. A dashed line is Back. A dotted line is where the guide goes by itself if you wait. A grey line is an answer you can choose. Tap a screen to see all of its buttons and where each one leads.</p><p>A screen marked ! has something to look at. Findings lists them all.</p><p>Turn the phone on its side for one long line; hold it upright for two rows.</p>'); };
var rz; window.addEventListener('resize',function(){ clearTimeout(rz); rz=setTimeout(function(){ var want=vp.clientWidth>vp.clientHeight*1.15?'wide':'tall'; if(want!==LN){ close(); fitAll(); } else apply(); },120); });
fitAll(); window.__map={T:T,fitAll:fitAll,open:open,close:close,goTo:goTo,zoomAt:zoomAt,layout:function(){return LN},pos:function(id){return P(id)}};
})();
</script></body></html>'''
out = PAGE.replace('/*DATA*/null', json.dumps(DATA, ensure_ascii=False).replace('</', '<\\/'))
open(OUT, 'w', encoding='utf-8').write(out)
print('written', OUT, '%.2f MB' % (len(out.encode()) / 1e6), len(nodes), 'screens', sum(len(n['moves']) for n in nodes), 'moves; badges on', len(FLAGS), 'screens; wide', LAY['wide']['world'], 'tall', LAY['tall']['world'])
for f in FINDS: print(' -', f['t'], '|', f['d'][:150])
