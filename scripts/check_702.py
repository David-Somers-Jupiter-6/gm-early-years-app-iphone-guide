#!/usr/bin/env python3
"""Check of mock-up 7.02: in the Professional look nothing is highlighted with a box; on How to sign in's first screen and on
the Welcome each point starts with its fact (a bold line of its own, the rest under it at 17 px); what to have ready is a
short list in a box of its own; the names of things to tap are bold. Calm and Dark cinema keep what they had, and no video
changes size.
usage: python3 scripts/check_702.py URL BEFORE_URL [quick]      (both served over http; must fail on 7.00)
quick = 5 iPhone sizes instead of 17. About 12 minutes in full."""
import asyncio, sys
from playwright.async_api import async_playwright

URL, BEFORE = sys.argv[1], sys.argv[2]; QUICK = len(sys.argv) > 3
SIZES = [(375, 548), (375, 635), (375, 647), (375, 676), (375, 768), (390, 664), (390, 797), (393, 659), (393, 793), (402, 681), (402, 814),
         (414, 715), (414, 848), (430, 740), (430, 873), (440, 763), (440, 896)]
if QUICK: SIZES = [(375, 548), (375, 676), (390, 664), (414, 715), (440, 896)]
DOCS = [('wel', 'intro'), ('hvt', 's5-hv'), ('bys', 'bys'), ('hsi', 's3'), ('cnl', 'step-a'), ('ins', 'inst')]
HSI = ['7 short steps', 'Each step moves on by itself', 'We ask if each step worked']
WEL = ['Help to sign in', 'One step at a time', 'Use another screen if you can']
TIP = ['Use another screen', 'Any screen will do', 'Sign in on your own iPhone', 'Only have your iPhone?']
CALM3 = 'If you can, read this guide on another screen and sign in on your iPhone.'
RES = []


def ok(name, cond, why=''):
    RES.append((name, bool(cond), why)); print(('PASS ' if cond else 'FAIL ') + name + ('' if cond else '   ' + str(why)[:600]), flush=True)


async def open_doc(b, url, w, h, look, ov, page):
    ctx = await b.new_context(viewport={'width': w, 'height': h})
    await ctx.add_init_script("try{ if(!sessionStorage.getItem('t9')){ sessionStorage.setItem('t9','1'); localStorage.setItem('gmey-skin','%s'); } }catch(e){}" % look)
    pg = await ctx.new_page(); pg.errs = []; pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    await pg.goto(url + '#cover'); await pg.wait_for_timeout(350); await pg.evaluate("h=>{location.hash='#'+h}", page); f = None
    for _ in range(150):
        el = await pg.query_selector('#%s-ov iframe' % ov)
        if el:
            f = await el.content_frame()
            try:
                if f and await f.evaluate('typeof PRES!=="undefined"&&!!document.querySelector("#tp")'): break
            except Exception: pass
            f = None
        await pg.wait_for_timeout(100)
    await pg.wait_for_timeout(700); return ctx, pg, f

# every key word in a presentation, on every one of its screens: how it is drawn
MARKS = """()=>[...document.querySelectorAll('.ty mark, #pg .t.up mark')].map(m=>{const c=getComputedStyle(m); return {ld:m.classList.contains('ld'), bg:c.backgroundImage, sh:c.boxShadow, w:+c.fontWeight, d:c.display, t:m.textContent.slice(0,30)}})"""
# every typed line: its words, its size, how many lines it takes, and where each of its key words sits in it; and every step video's size
LINES_JS = """()=>{const r1=x=>Math.round(x*10)/10; return {ty:[...document.querySelectorAll('.ty')].map(t=>{const li=t.closest('li'), cs=getComputedStyle(t), b=t.getBoundingClientRect(), lh=parseFloat(cs.lineHeight)||1;
   return {x:t.textContent, nw:!!(li&&(li.classList.contains('ld7')||li.classList.contains('kp7'))), fs:parseFloat(cs.fontSize), h:r1(b.height), n:Math.round(b.height/lh),
     m:[...t.querySelectorAll('mark')].map(m=>({t:m.textContent, lk:[...m.querySelectorAll('i')].every(i=>i.style.getPropertyValue('--b7')), r:[...m.getClientRects()].map(c=>[r1(c.left-b.left),r1(c.width)])}))}}),
  phn:[...document.querySelectorAll('.phn')].map(p=>[p.style.width,p.style.height]), fs:[...document.querySelectorAll('.ps,[style*="--fs"]')].map(e=>e.style.getPropertyValue('--fs')).filter(Boolean)}}"""
PRE = """()=>{const s=document.getElementById('pre'), tp=document.getElementById('tp').getBoundingClientRect(), R=e=>{const r=e.getBoundingClientRect();return {t:r.top,b:r.bottom,l:r.left,r:r.right,h:r.height}};
 const rows=[...s.querySelectorAll('.pr-p')].filter(li=>getComputedStyle(li).display!=='none').map(li=>{const ld=li.querySelector('mark.ld'), x=li.querySelector('.pr-x'), c=ld?getComputedStyle(ld):null, ty=li.querySelector('.ty');
   return {cls:li.className, r:R(li), lead:ld?ld.textContent:null, leadFs:c?parseFloat(c.fontSize):0, leadW:c?+c.fontWeight:0, leadD:c?c.display:'', leadCol:c?c.color:'', leadFirst:ld?(ty.querySelector('i.k0').nextElementSibling===ld):false,
    leadBox:ld?R(ld):null, restFs:parseFloat(getComputedStyle(x).fontSize), restCol:getComputedStyle(x).color, on:li.querySelectorAll('.ty i.on').length, all:li.querySelectorAll('.ty i:not(.k0)').length, leadOn:ld?ld.querySelectorAll('i.on').length:0, leadAll:ld?ld.querySelectorAll('i').length:0,
    bg:getComputedStyle(li).backgroundColor, icon:li.querySelector('.pr-i')?getComputedStyle(li.querySelector('.pr-i')).display:'',
    kr:[...li.querySelectorAll('.kr')].map(k=>({t:k.querySelector('.kx').textContent, on:k.classList.contains('on'), tick:+getComputedStyle(k.querySelector('.kt')).opacity, first:k.querySelector('.kx i').classList.contains('on'), r:R(k)})),
    say:li.querySelector('.vh').textContent}});
 const c=s.querySelector('.o7-card'), cr=R(c);
 return {rows:rows, card:{r:cr, op:+getComputedStyle(c).opacity}, bar:tp.top, pf:s.style.getPropertyValue('--pf'), cls:s.className, sideways:document.documentElement.scrollWidth-innerWidth, t:PRES.state.t, ts:PRES.ts?PRES.ts():false}}"""
WELJS = """()=>{const s=document.querySelector('.scr.on'), tp=document.getElementById('tp').getBoundingClientRect(), inn=s.querySelector('.in').getBoundingClientRect();
 const pts=[...s.querySelectorAll('.pt')].map(li=>{const ld=li.querySelector('mark.ld'), c=ld?getComputedStyle(ld):null, x=li.querySelector('.tx');
   return {ld7:li.classList.contains('ld7'), lead:ld?ld.textContent.replace(/\\u00a0/g,' '):null, leadFs:c?parseFloat(c.fontSize):0, leadW:c?+c.fontWeight:0, leadD:c?c.display:'', restFs:parseFloat(getComputedStyle(x).fontSize),
    text:x.querySelector('.ty').textContent.replace(/\\u00a0/g,' '), on:li.querySelectorAll('.ty i.on').length, all:li.querySelectorAll('.ty i:not(.k0)').length, leadOn:ld?ld.querySelectorAll('i.on').length:0, leadAll:ld?ld.querySelectorAll('i').length:0, markW:[...li.querySelectorAll('mark')].map(m=>+getComputedStyle(m).fontWeight)}});
 const ex=s.querySelector('.exb');
 return {at:PRES.at(), point:PRES.point(), side:PRES.side?PRES.side():false, titles:PRES.titles?PRES.titles():[], lead:PRES.lead?PRES.lead():false, pts:pts, room:Math.round((tp.top-inn.bottom)*10)/10, sideways:document.documentElement.scrollWidth-innerWidth,
  fs:getComputedStyle(document.getElementById('hvp')).getPropertyValue('--fs').trim(), exb:ex?getComputedStyle(ex).visibility:null, bars:document.querySelectorAll('#pg .bars i').length}}"""


async def pre_end(pg, f, ts=False):
    """How to sign in's first screen with every line typed and its last box shown"""
    if ts: await f.evaluate("PRES.setTS(true)")
    await f.evaluate("PRES.go(0,PRES.B[0].w+.7,null,true)"); await pg.wait_for_timeout(1100)
    return await f.evaluate(PRE)


async def wel_end(pg, f, part=0):
    await f.evaluate('PRES.go(%d)' % part)
    for _ in range(60):
        if await f.evaluate('PRES.at()') == part: break
        await pg.wait_for_timeout(100)
    await pg.wait_for_timeout(600)
    for _ in range(10):
        if await f.evaluate('PRES.point()') == 'end': break
        await f.click('#nn'); await pg.wait_for_timeout(260)
    await pg.wait_for_timeout(450); return await f.evaluate(WELJS)


async def tip_end(pg, f):
    # to the end of A handy tip. From 7.04 the tip has no Next (Back only), so it is left to write itself to its end.
    if await f.evaluate("document.documentElement.classList.contains('sd7')"):
        for _ in range(450):
            if await f.evaluate('PRES.point()') == 'end': return
            await pg.wait_for_timeout(100)
        return
    for _ in range(10):
        if await f.evaluate('PRES.point()') == 'end': return
        await f.click('#nn'); await pg.wait_for_timeout(260)


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); errs = []
        # ------------------------------------------------------------ 1. no box round a key word, in any of the six presentations
        bad, n, badB = [], 0, 0
        for ov, page in DOCS:
            for url, isnew in ((URL, True), (BEFORE, False)):
                ctx, pg, f = await open_doc(b, url, 375, 676, 'pro', ov, page)
                if not f: bad.append((ov, 'not opened')); await ctx.close(); continue
                ms = await f.evaluate(MARKS)
                if isnew:
                    n += len(ms); errs += pg.errs
                    for m in ms:
                        if m['bg'] != 'none' or m['sh'] != 'none' or m['w'] < 700 or (not m['ld'] and m['d'] != 'inline'): bad.append((ov, m))
                else: badB += sum(1 for m in ms if m['bg'] != 'none' or m['sh'] != 'none')
                await ctx.close()
        ok('Professional: none of the %d key words in the six presentations has a box or a fill, and every one is bold' % n, n > 90 and not bad, bad[:3])
        ok('(the version before drew a box on them: this check can tell)', badB > 90, badB)

        # ------------------------------------------------------------ 2. How to sign in's first screen: the fact first, and the list
        ctx, pg, f = await open_doc(b, URL, 375, 676, 'pro', 'hsi', 's3')
        seen = []          # as it really plays: sample it
        for _ in range(420):
            s = await f.evaluate(PRE); seen.append(s)
            if s['card']['op'] > .95: break
            await pg.wait_for_timeout(45)
        await pg.wait_for_timeout(500); e = await f.evaluate(PRE); R = e['rows']
        ok('first screen: three points, and the first two start with their fact', len(R) == 3 and [r['lead'] for r in R[:2]] == HSI[:2] and all('ld7' in r['cls'] for r in R[:2]), [(r['cls'], r['lead']) for r in R])
        ok('the fact is a bold line of its own, 20 px, the first thing in its point', all(r['leadD'] == 'block' and r['leadW'] >= 700 and r['leadFs'] == 20 and r['leadFirst'] for r in R), [(r['leadD'], r['leadW'], r['leadFs'], r['leadFirst']) for r in R])
        ok('the rest sits under it at 17 px, in a quieter ink', all(r['restFs'] == 17 for r in R) and all(r['restCol'] != r['leadCol'] for r in R[:2]) and all(r['leadBox']['b'] <= r['r']['b'] - 20 for r in R[:2]), [(r['restFs'], r['restCol'], r['leadCol']) for r in R])
        L = R[2]
        ok('the third point is a list in a white box of its own: Have these ready, with two things', 'kp7' in L['cls'] and L['lead'] == 'Have these ready' and [k['t'] for k in L['kr']] == ['Your Activation Link text', 'Your NHS login email and password'] and L['bg'] == 'rgb(255, 255, 255)' and L['icon'] == 'none', L)
        if len(R) < 3 or len(L['kr']) != 2:
            print('\nstopping: this page is not the 7.02 design (it has no list to have ready)'); await b.close()
            n = sum(1 for r in RES if r[1]); print('%d of %d passed' % (n, len(RES))); sys.exit(1)
        ok('each thing has its tick, and they are shown at the end', all(k['on'] and k['tick'] > .95 for k in L['kr']), L['kr'])
        ok('read aloud, a point has a full stop after its fact, and the list is one sentence', R[0]['say'] == '7 short steps. Watch each one, then do the same on your phone.' and L['say'] == 'Have these ready: Your Activation Link text, Your NHS login email and password.', [R[0]['say'], L['say']])
        part = [s for s in seen if any(0 < r['leadOn'] < r['leadAll'] for r in s['rows'])]
        early = [s for s in seen if any(r['on'] > r['leadOn'] and r['leadOn'] < r['leadAll'] for r in s['rows'])]
        ok('it is typed, and in each point the fact is typed before the rest', len(part) >= 3 and not early, (len(part), len(early), len(seen)))
        tick_early = [s for s in seen if any(k['tick'] > .05 and not k['first'] for k in s['rows'][2]['kr'])]
        tick_seq = [s for s in seen if s['rows'][2]['kr'][0]['on'] and not s['rows'][2]['kr'][1]['on']]
        ok('each tick arrives with its own row, the first before the second', not tick_early and len(tick_seq) >= 3, (len(tick_early), len(tick_seq)))
        card_early = [s for s in seen if s['card']['op'] > .05 and s['rows'][2]['on'] < s['rows'][2]['all']]
        ok('"When you’re ready, tap Next to start." comes once the list is typed', not card_early and e['card']['op'] > .95, len(card_early))
        errs += pg.errs; await ctx.close()
        ctx, pg, f = await open_doc(b, URL, 375, 676, 'pro', 'hsi', 's3'); t = await pre_end(pg, f, True); R = t['rows']
        ok('the troubleshooter’s first screen: its second point starts with its fact too', t['ts'] and len(R) == 3 and [r['lead'] for r in R] == [HSI[0], HSI[2], 'Have these ready'], [r['lead'] for r in R])
        errs += pg.errs; await ctx.close()

        # ------------------------------------------------------------ 3. it fits every iPhone, both ways in
        bad, pfs = [], {}
        for w, h in SIZES:
            for ts in (False, True):
                ctx, pg, f = await open_doc(b, URL, w, h, 'pro', 'hsi', 's3'); s = await pre_end(pg, f, ts); R = s['rows']; why = []
                if s['card']['op'] < .95: why.append('last box not shown')
                if s['card']['r']['b'] > s['bar'] + .5: why.append('last box under the buttons by %.1f' % (s['card']['r']['b'] - s['bar']))
                if R[-1]['r']['b'] > s['card']['r']['t'] + .5: why.append('list over the last box')
                for i in range(len(R) - 1):
                    if R[i]['r']['b'] > R[i + 1]['r']['t'] + .5: why.append('points %d and %d overlap' % (i + 1, i + 2))
                if any(r['restFs'] != 17 for r in R) or any(r['leadFs'] < 17 for r in R): why.append('text size %s' % [(r['leadFs'], r['restFs']) for r in R])
                if any(k['r']['r'] > R[-1]['r']['r'] + .5 for k in R[-1]['kr']): why.append('a row is wider than its box')
                if s['sideways'] > 0: why.append('sideways scroll')
                if why: bad.append(((w, h), 'troubleshooter' if ts else 'run-through', why))
                pfs[(w, h, ts)] = (s['pf'], s['cls'].replace('on', '').strip()); errs += pg.errs; await ctx.close()
        ok('first screen fits at %d iPhone sizes, both ways in: nothing under the buttons, nothing overlapping, the rest 17 px, the fact never under 17 px' % len(SIZES), not bad, bad[:4])
        print('     the fact’s size and the fit used: ' + ', '.join('%dx%d %s%s' % (k[0], k[1], v[0], (' ' + v[1].replace('pre', '').strip()) if v[1].replace('pre', '').strip() else '') for k, v in pfs.items() if not k[2]), flush=True)

        # ------------------------------------------------------------ 4. the Welcome and A handy tip
        ctx, pg, f = await open_doc(b, URL, 375, 676, 'pro', 'wel', 'intro'); await f.evaluate('PRES.go(0)'); seen = []
        for _ in range(500):
            s = await f.evaluate(WELJS); seen.append(s)
            if s['at'] == 0 and s['exb'] == 'visible' and s['pts'][2]['on'] == s['pts'][2]['all']: break
            await pg.wait_for_timeout(45)
        s = await wel_end(pg, f, 0); P = s['pts']
        ok('the Welcome: three parts still, and each of its three points starts with its fact', s['lead'] and len(s['titles']) == 4 and s['bars'] == 3 and [x['lead'] for x in P] == WEL and all(x['ld7'] for x in P), ([x['lead'] for x in P], s['bars']))
        ok('there too the fact is a bold line of its own (20 px) and the rest is 17 px', all(x['leadD'] == 'block' and x['leadW'] >= 700 and x['leadFs'] == 20 and x['restFs'] == 17 for x in P), [(x['leadD'], x['leadW'], x['leadFs'], x['restFs']) for x in P])
        part = [x for x in seen if x['at'] == 0 and 0 < x['pts'][0]['leadOn'] < x['pts'][0]['leadAll']]
        early = [x for x in seen if x['at'] == 0 and any(q['on'] > q['leadOn'] and q['leadOn'] < q['leadAll'] for q in x['pts'])]
        ex_early = [x for x in seen if x['at'] == 0 and x['exb'] == 'visible' and x['pts'][2]['on'] < x['pts'][2]['all']]
        ok('it is typed, the fact before the rest, and See examples comes when its point is typed', len(part) >= 3 and not early and not ex_early, (len(part), len(early), len(ex_early)))
        await f.click('.scr.on .exb')
        for _ in range(80):
            if await f.evaluate('PRES.side()') and await f.evaluate('PRES.at()') != 'title': break
            await pg.wait_for_timeout(100)
        await pg.wait_for_timeout(600)
        await tip_end(pg, f)
        await pg.wait_for_timeout(400); t = await f.evaluate(WELJS)
        ok('A handy tip, from See examples: its four points start with their facts', t['side'] and [x['lead'] for x in t['pts']] == TIP and t['room'] >= 0, ([x['lead'] for x in t['pts']], t['room']))
        u = await wel_end(pg, f, 1)
        ok('Using this guide keeps its sentences, with each button’s name in bold', u['at'] == 1 and len(u['pts']) == 4 and not any(x['ld7'] for x in u['pts']) and all(x['markW'] and min(x['markW']) >= 700 for x in u['pts']) and u['pts'][0]['text'].startswith('Tap Pause'), [(x['text'][:20], x['markW']) for x in u['pts']])
        errs += pg.errs; await ctx.close()
        bad, fss = [], []
        for w, h in SIZES:
            ctx, pg, f = await open_doc(b, URL, w, h, 'pro', 'wel', 'intro'); s = await wel_end(pg, f, 0); why = []
            if s['room'] < 0: why.append('the Welcome is %.1f px too tall' % -s['room'])
            if s['sideways'] > 0: why.append('sideways scroll')
            if any(x['restFs'] != 17 or x['leadFs'] < 17 for x in s['pts']): why.append('text size %s' % [(x['leadFs'], x['restFs']) for x in s['pts']])
            await f.click('.scr.on .exb')
            for _ in range(80):
                if await f.evaluate('PRES.side()') and await f.evaluate('PRES.at()') != 'title': break
                await pg.wait_for_timeout(100)
            await pg.wait_for_timeout(500)
            await tip_end(pg, f)
            await pg.wait_for_timeout(300); t = await f.evaluate(WELJS)
            if not t['side'] or t['room'] < 0: why.append('the tip is %.1f px too tall' % -t['room'])
            if any(x['restFs'] != 17 or x['leadFs'] < 17 for x in t['pts']): why.append('tip text size')
            if why: bad.append(((w, h), why))
            fss.append('%dx%d %s' % (w, h, s['pts'][0]['leadFs'])); errs += pg.errs; await ctx.close()
        ok('the Welcome and A handy tip fit at %d iPhone sizes: the rest 17 px, the fact never under 17 px' % len(SIZES), not bad, bad[:4])
        print('     the fact’s size on the Welcome: ' + ', '.join(fss), flush=True)

        # ------------------------------------------------------------ 5. nothing else changes: videos, sizes, where lines break, where key words sit
        badV, badS, badL, badK, big, nolock, nv, nt, nk, wide = [], [], [], [], [], 0, 0, 0, 0, 0.0
        for ov, page in DOCS:
            for w, h in SIZES:
                got = []
                for url in (URL, BEFORE):
                    ctx, pg, f = await open_doc(b, url, w, h, 'pro', ov, page)
                    got.append(await f.evaluate(LINES_JS) if f else None); await ctx.close()
                x, y = got
                if not x or not y: badV.append((ov, (w, h), 'not opened')); continue
                nv += len(x['phn'])
                if x['phn'] != y['phn'] or (ov in ('hsi', 'cnl', 'ins') and x['fs'] != y['fs']):
                    badV.append((ov, (w, h), [(i, a, c) for i, (a, c) in enumerate(zip(x['phn'], y['phn'])) if a != c][:2], [a for a in zip(x['fs'], y['fs']) if a[0] != a[1]][:2]))
                if len(x['ty']) != len(y['ty']): badS.append((ov, (w, h), 'lines %d / %d' % (len(x['ty']), len(y['ty'])))); continue
                for i, (p, q) in enumerate(zip(x['ty'], y['ty'])):
                    if p['nw'] or p['x'] != q['x']: continue                    # a line whose words are new in this version
                    nt += 1
                    if p['fs'] < q['fs'] - .01: badS.append((ov, (w, h), p['x'][:28], q['fs'], p['fs'])); continue
                    if p['fs'] > q['fs'] + .01: big.append((ov, (w, h), q['fs'], p['fs'])); continue
                    if p['n'] != q['n'] or abs(p['h'] - q['h']) > .6: badL.append((ov, (w, h), p['x'][:28], 'lines', q['n'], p['n'], 'height', q['h'], p['h']))
                    for mp, mq in zip(p['m'], q['m']):
                        nk += 1; nolock += 0 if mp['lk'] else 1
                        if len(mp['r']) != len(mq['r']): badK.append((ov, (w, h), mp['t'], 'in %d pieces, was %d' % (len(mp['r']), len(mq['r'])))); continue
                        for rp, rq in zip(mp['r'], mq['r']):
                            wide = max(wide, rp[1] - rq[1])
                            if abs(rp[0] - rq[0]) > .8 or abs(rp[1] - rq[1]) > .4: badK.append((ov, (w, h), mp['t'], 'was at %s wide %s, now at %s wide %s' % (rq[0], rq[1], rp[0], rp[1])))
        ok('every step video (%d measured) is the size it was, with its instructions the size they were, in How to sign in, Check your NHS login and Install the App at %d sizes' % (nv, len(SIZES)), nv > 0 and not badV, badV[:4])
        ok('no line of words that was kept (%d measured, in the six presentations) is smaller than it was' % nt, nt > 0 and not badS, badS[:5])
        ok('every one of them at the same size breaks where it did: the same number of lines, the same height', not badL, badL[:5])
        ok('every bold key word (%d measured) has its width set from a measurement, sits where the boxed one sat and is never wider' % nk, nk > 0 and not nolock and not badK and wide < .06, (nolock, round(wide, 2), badK[:4]))
        bigs = sorted(set((a[0], a[1], a[2], a[3]) for a in big))
        print('     lines that are bigger than they were: ' + (', '.join('%s %dx%d %g to %g px' % (a[0], a[1][0], a[1][1], a[2], a[3]) for a in bigs) or 'none'), flush=True)
        ok('the only lines that are bigger are the Welcome’s (its word size is set by its other screens now)', all(a[0] == 'wel' for a in bigs), bigs[:5])

        # ------------------------------------------------------------ 6. Calm and Dark cinema keep what they had
        for look, name in (('calm', 'Calm'), ('dark', 'Dark cinema')):
            got = []
            for url in (URL, BEFORE):
                ctx, pg, f = await open_doc(b, url, 375, 676, look, 'wel', 'intro'); s = await wel_end(pg, f, 0)
                st = await f.evaluate("()=>[...document.querySelectorAll('.scr.on .ty mark')].map(m=>{const c=getComputedStyle(m);return [c.backgroundImage.slice(0,40),c.boxShadow,c.fontWeight,c.display,c.color]})")
                got.append(([x['text'] for x in s['pts']], [x['ld7'] for x in s['pts']], len(s['titles']), s['bars'], st, s['fs'])); errs += pg.errs; await ctx.close()
            ok('%s: the Welcome has the words, the parts and the key words it had' % name, got[0] == got[1] and not any(got[0][1]) and (got[0][0][-1] == CALM3 if look == 'calm' else len(got[0][0]) == 2), got[0][:4])
        ctx, pg, f = await open_doc(b, URL, 375, 676, 'dark', 'hsi', 's3'); d = await pre_end(pg, f); R = d['rows']
        ok('Dark cinema: How to sign in’s first screen has the same facts, each on its own line in light letters, and fits', [r['lead'] for r in R] == [HSI[0], HSI[1], 'Have these ready'] and all(r['leadD'] == 'block' and r['leadCol'] == 'rgb(242, 246, 249)' for r in R) and d['card']['r']['b'] <= d['bar'] + .5, [(r['lead'], r['leadD'], r['leadCol']) for r in R])
        errs += pg.errs; await ctx.close()

        # ------------------------------------------------------------ 7. Search, and no errors
        ctx = await b.new_context(); pg = await ctx.new_page(); await pg.goto(URL); src = await pg.content(); a = src.find('var PRESW=['); seg = src[a:src.find(';\n', a)]
        ok('Search knows the Welcome’s new words', a > 0 and 'One step at a time.' in seg and 'Use another screen if you can.' in seg and 'Any screen will do.' in seg, seg[:120])
        await ctx.close()
        ok('no script errors', not errs, errs[:3])
        await b.close()
    n = sum(1 for r in RES if r[1]); print('%d of %d passed' % (n, len(RES)))
    sys.exit(0 if n == len(RES) else 1)

asyncio.run(main())
