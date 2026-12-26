#!/usr/bin/env python3
"""Check of mock-up 6.95: How to sign in, step 1: each instruction is typed first while the video waits, then the video
plays that part. Never both at once.
usage: python3 scripts/check_text_first_695.py URL BEFORE_URL      (both served over http with Range support; must fail on 6.94)
It plays step 1 for real (the videos must be able to play in the test browser) and reads, every 45 ms, the step's clock, the
video's clock, the letters typed and how far each highlight is drawn. iPhone 11 with Display Zoom (375 x 676) only."""
import asyncio, sys
from playwright.async_api import async_playwright

URL, BEFORE = sys.argv[1], sys.argv[2]
RES = []


def ok(name, cond, why=''):
    RES.append((name, bool(cond), why)); print(('PASS ' if cond else 'FAIL ') + name + ('' if cond else '   ' + str(why)[:500]), flush=True)


async def open_hsi(b, url, page='s3', look='pro', via=None):
    ctx = await b.new_context(viewport={'width': 375, 'height': 676})
    await ctx.add_init_script("try{ if(!sessionStorage.getItem('t9')){ sessionStorage.setItem('t9','1'); localStorage.setItem('gmey-skin','%s'); } }catch(e){}" % look)
    pg = await ctx.new_page(); pg.errs = []; pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    await pg.goto(url + '#cover'); await pg.wait_for_timeout(500); await pg.evaluate('h=>{location.hash=h}', '#' + page); f = None
    if via:      # through the troubleshooter's own screen: tap its How to sign in stage
        for _ in range(80):
            el = await pg.query_selector('#%s-ov iframe' % via); fr = await el.content_frame() if el else None
            if fr and await fr.query_selector('.scr.on [data-go="s3"]'): await pg.wait_for_timeout(600); await fr.click('.scr.on [data-go="s3"]'); break
            await pg.wait_for_timeout(100)
    for _ in range(100):
        el = await pg.query_selector('#hsi-ov iframe')
        if el:
            f = await el.content_frame()
            try:
                if await f.evaluate('typeof PRES!=="undefined"&&!!PRES.B'): break
            except Exception: pass
        await pg.wait_for_timeout(100)
    await pg.wait_for_timeout(1200)
    B = await f.evaluate("PRES.B.map(x=>x.k)"); vd = [i for i, k in enumerate(B) if k == 'vd']
    return ctx, pg, f, vd

SAMPLE = """(p)=>{const V=document.querySelectorAll('video')[p], ps=document.querySelectorAll('.ps')[p];
 return {b:PRES.state.b,t:PRES.state.t,ct:V.currentTime,paused:V.paused,play:PRES.state.play,
  rows:[...ps.querySelectorAll('.tsk li')].map(li=>li.querySelectorAll('.ty i.on').length),
  mk:[...ps.querySelectorAll('.tsk li')].map(li=>{const m=[...li.querySelectorAll('mark')];return m.length?Math.min.apply(null,m.map(x=>parseFloat(x.style.backgroundSize)||0)):100}),
  len:[...ps.querySelectorAll('.tsk li')].map(li=>li.querySelectorAll('.ty i:not(.k0)').length)}}"""


async def trace(pg, f, b, step, until=None, limit=900):
    """play a step from its start and sample it until it is left (or until(sample) is true)"""
    await f.evaluate("PRES.go(%d,PRES.VL-.3,null,true)" % b); out = []
    for _ in range(limit):
        s = await f.evaluate(SAMPLE, step)
        if s['b'] != b: break
        out.append(s)
        if until and until(s): break
        await pg.wait_for_timeout(45)
    return out


def both(tr, vt):
    """moments when the words and the video changed in the same 45 ms (the video counts only while it shows something new: before its end)"""
    n = 0
    for a, c in zip(tr, tr[1:]):
        words = a['rows'] != c['rows'] or any(abs(x - y) > .5 for x, y in zip(a['mk'], c['mk']))
        video = c['ct'] - a['ct'] > .012 and a['ct'] < vt - .05
        if words and video: n += 1
    return n


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()

        # ---------------------------------------------------------------- 1. the plan of step 1, and the other steps as they were
        ctx, pg, f, vd = await open_hsi(b, URL)
        can = await f.evaluate("document.createElement('video').canPlayType('video/mp4; codecs=\"avc1.42E01E\"')")
        ok('the test browser can play the step videos', can in ('probably', 'maybe'), can)
        sg = await f.evaluate("PRES.sg?PRES.sg(0):null"); tot = await f.evaluate("[0,1,2,3,4,5,6].map(p=>PRES.total(p))")
        ok('step 1 is marked instruction first: three instructions, three parts of the video', bool(sg) and len(sg) == 3, sg)
        ok('steps 2 to 7 are not marked (they play as they did)', await f.evaluate("PRES.sg?[1,2,3,4,5,6].every(p=>PRES.sg(p)===null):false"))
        c2, p2, f2, vd2 = await open_hsi(b, BEFORE); tot0 = await f2.evaluate("[0,1,2,3,4,5,6].map(p=>PRES.total(p))"); await c2.close()
        ok('steps 2 to 7 last exactly as long as before', tot[1:] == tot0[1:], [tot, tot0])
        if sg:
            vt = await f.evaluate("PRES.vt(0)"); waits = [round(g['h1'] - g['h0'], 2) for g in sg]; parts = [(g['c0'], g['c1']) for g in sg]
            ok('step 1: the video is the same 16.0 s; the step is longer by the waits (%s s) less the still ends left out: %.1f s in all' % (waits, tot[0]),
               abs(vt - 16.0) < .01 and abs(tot[0] - (sum(waits) + sum(c1 - c0 for c0, c1 in parts))) < .01 and 19 < tot[0] < 23, [vt, tot[0], waits, parts])
            ok('each wait is long enough to type the line, draw its highlight and leave a beat (2 to 3.6 s)', all(2.0 <= w <= 3.6 for w in waits), waits)
        else:
            vt = 16.0
            for n in ('step 1: the video is the same 16.0 s', 'each wait is long enough'): ok(n, False, 'not marked')

        # ---------------------------------------------------------------- 2. step 1 played for real
        tr = await trace(pg, f, vd[0], 0)
        ok('step 1 plays to its end and moves on by itself (%d samples, %.0f s)' % (len(tr), len(tr) * .045 * 1.35), len(tr) > 200 and tr[-1]['t'] > tot[0] + 5, [len(tr), tr[-1] if tr else None])
        n = both(tr, vt)
        ok('never both at once: in no 45 ms did the words change while the video moved', n == 0, '%d moments' % n)
        # the order, instruction by instruction
        order, covered = [], []
        for k in range(3):
            done = next((s['t'] for s in tr if s['rows'][k] == s['len'][k] and s['mk'][k] >= 99.5), None)      # typed, highlight drawn
            c0 = sg[k]['c0'] if sg else [0, 5.0, 10.0][k]
            first = next((s['t'] for s in tr if s['ct'] > c0 + .06 and not s['paused']), None)                  # its part of the video is moving
            order.append((k + 1, None if done is None else round(done, 2), None if first is None else round(first, 2)))
        ok('each instruction is fully typed and highlighted before its part of the video starts, with at least half a second between',
           all(d is not None and v is not None and v - d >= .5 for _, d, v in order), order)
        if sg:
            for g in sg:
                cs = [s['ct'] for s in tr if not s['paused'] and g['c0'] - .05 <= s['ct'] <= g['c1'] + .3]
                covered.append((g['c0'], g['c1'], round(min(cs), 2) if cs else None, round(max(cs), 2) if cs else None))
            ok('the video played each part from its start to its end', all(lo is not None and lo <= c0 + .25 and hi >= c1 - .15 for c0, c1, lo, hi in covered), covered)
            gaps = [(sg[0]['c1'], sg[1]['c0']), (sg[1]['c1'], sg[2]['c0'])]
            inside = [round(s['ct'], 2) for s in tr for a, c in gaps if a + .25 < s['ct'] < c - .1]
            ok('the still ends left out were never shown moving (the video goes straight to the next part)', not inside, inside[:6])
            held = [round(s['ct'], 2) for s in tr if any(g['h0'] + .3 < s['t'] - 1 < g['h1'] - .1 for g in sg)]      # VL = 1
            want = [0, sg[0]['c1'], sg[1]['c1']]
            ok('while an instruction is typed the video waits on one picture', bool(held) and all(any(abs(h - w) < .12 for w in want) for h in held), sorted(set(held))[:8])
        else:
            for nme in ('the video played each part', 'the still ends left out', 'while an instruction is typed the video waits'): ok(nme, False, 'not marked')
        drawn = next((i for i, s in enumerate(tr) if s['mk'][2] >= 99.5), None)
        last = next((s['t'] for s in tr[drawn:] if s['mk'][2] < 50), None) if drawn is not None else None
        ok('the last instruction is ticked off only after the video has ended', last is not None and last >= 1 + tot[0] - .05, [last, 1 + tot[0]])

        # step 2, as it was: the words and the video do change together there (what this mock-up is compared with)
        tr2 = await trace(pg, f, vd[1], 1, until=lambda s: s['t'] > 7.5); n2 = both(tr2, 8.5)
        ok('step 2 is as it was: there the words are typed while the video moves (%d moments)' % n2, n2 >= 5, n2)

        # ---------------------------------------------------------------- 3. Next, Back, Pause and Watch again in step 1
        if sg:
            await f.evaluate("PRES.go(%d,PRES.VL-.3,null,true)" % vd[0]); await pg.wait_for_timeout(1500)      # instruction 1 is being typed
            await f.click('#nn'); await pg.wait_for_timeout(500); s = await f.evaluate(SAMPLE, 0)
            ok('Next while instruction 1 is typed: instruction 1 whole, the video still waiting', s['rows'][0] == s['len'][0] and s['paused'] and s['ct'] < .2 and s['rows'][1] == 0, s)
            await f.click('#nn'); await pg.wait_for_timeout(700); s = await f.evaluate(SAMPLE, 0)
            ok('Next again: instruction 2 whole, the video waiting on the picture it starts from', s['rows'][1] == s['len'][1] and s['paused'] and (abs(s['ct'] - sg[1]['c0']) < .35 or abs(s['ct'] - sg[0]['c1']) < .35), s)
            await pg.wait_for_timeout(1700); s = await f.evaluate(SAMPLE, 0)
            ok('  and then its part of the video plays', not s['paused'] and sg[1]['c0'] - .05 <= s['ct'] <= sg[1]['c1'] + .2, s)
            await f.click('#nb'); await pg.wait_for_timeout(600); s = await f.evaluate(SAMPLE, 0)
            ok('Back: the instruction before, whole, the video waiting', s['paused'] and s['rows'][0] == s['len'][0], s)
            # Pause in a wait and in a part
            await f.evaluate("PRES.go(%d,PRES.VL+.2,null,true)" % vd[0]); await pg.wait_for_timeout(250); await f.click('#np'); await pg.wait_for_timeout(200)
            a = await f.evaluate(SAMPLE, 0); await pg.wait_for_timeout(700); c = await f.evaluate(SAMPLE, 0)
            ok('Pause while an instruction is typed: the typing stops', (not c['play']) and a['rows'] == c['rows'] and abs(a['t'] - c['t']) < .02 and 0 < c['rows'][0] < c['len'][0], [a['rows'], c['rows'], c['play']])
            await f.click('#np'); await pg.wait_for_timeout(600); c2 = await f.evaluate(SAMPLE, 0)
            ok('Play: the typing carries on', c2['play'] and c2['rows'][0] > c['rows'][0], [c['rows'], c2['rows']])
            await f.evaluate("PRES.go(%d,PRES.VL+%f,null,true)" % (vd[0], sg[0]['h1'] + 1.0)); await pg.wait_for_timeout(700); await f.click('#np'); await pg.wait_for_timeout(250)
            a = await f.evaluate(SAMPLE, 0); await pg.wait_for_timeout(700); c = await f.evaluate(SAMPLE, 0)
            ok('Pause while the video plays: the video stops', c['paused'] and abs(a['ct'] - c['ct']) < .03 and c['ct'] > .5, [a['ct'], c['ct']])
            await f.click('#np'); await pg.wait_for_timeout(700); c2 = await f.evaluate(SAMPLE, 0)
            ok('Play: the video carries on from there', (not c2['paused']) and c2['ct'] > c['ct'] + .2, [c['ct'], c2['ct']])
            # Watch again, from the box at the step's end
            await f.evaluate("PRES.go(%d,PRES.VL+%f,null,true)" % (vd[0], tot[0] - .4)); await pg.wait_for_timeout(3600)
            btn = await f.query_selector('.ps:nth-of-type(1) .rc7, .rc7[data-rp="0"]')
            vis = await f.evaluate("(()=>{const e=document.querySelector('.rc7[data-rp=\"0\"]');if(!e)return null;const r=e.getBoundingClientRect();return r.width>40&&getComputedStyle(e).visibility!=='hidden'})()")
            ok('at the end of step 1 its box shows, with Watch again', bool(vis), vis)
            if vis:
                await f.click('.rc7[data-rp="0"]'); await pg.wait_for_timeout(2300); s = await f.evaluate(SAMPLE, 0)
                ok('Watch again: step 1 starts again with its first instruction, the video back on its first picture and waiting', s['paused'] and s['ct'] < .2 and 0 < s['rows'][0] <= s['len'][0] and s['rows'][1] == 0 and s['t'] < 1 + sg[0]['h1'], s)
                await pg.wait_for_timeout(2500); s = await f.evaluate(SAMPLE, 0)
                ok('  and then the video plays', (not s['paused']) and s['ct'] > .2, s)
        ok('no script errors', not pg.errs, pg.errs); await ctx.close()

        # ---------------------------------------------------------------- 4. the troubleshooter uses the same step
        ctx, pg, f, vd = await open_hsi(b, URL, page='signin', via='sig')
        try:
            await pg.wait_for_timeout(1500); ts = await f.evaluate("PRES.ts()")
            await f.evaluate("PRES.go(%d,PRES.VL+%f,null,true)" % (vd[0], tot[0] - 1.2)); await pg.wait_for_timeout(5200)
            s = await f.evaluate("({asking:PRES.asking(),b:PRES.state.b,t:PRES.state.t})")
            ok('the troubleshooter: step 1 plays the same way, then its question waits', ts and s['asking'] and s['b'] == vd[0], [ts, s])
        except Exception as e:
            ok('the troubleshooter: step 1 plays the same way, then its question waits', False, str(e)[:200])
        ok('no script errors in the troubleshooter', not pg.errs, pg.errs); await ctx.close()
        await b.close()
    bad = [r for r in RES if not r[1]]
    print('\n%d of %d passed' % (len(RES) - len(bad), len(RES))); sys.exit(1 if bad else 0)

asyncio.run(main())
