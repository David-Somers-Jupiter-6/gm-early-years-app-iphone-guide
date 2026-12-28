#!/usr/bin/env python3
"""Check of mock-up 6.99: How to sign in, every step: each instruction is typed first while the video waits, then the
video plays that part. Never both at once, and no long pause between the two.
usage: python3 scripts/check_text_first_699.py URL BEFORE_URL [--trace OUT.json] [--clips CLIPS_DIR] [--steps 2,5]
       (both pages served over http with Range support; it must fail on 6.96)
It plays all seven steps for real (the videos must be able to play in the test browser; about 5 minutes) and reads, every
45 ms, the step's clock, the video's clock, the letters typed and how far each highlight is drawn.
--steps plays only those steps (a quick run; the full run is the check). --trace keeps the readings (for a picture of the timing). --clips also compares the video's pictures at every join
(needs ffmpeg and numpy): where a part stops and where the next one starts must be the same picture.
iPhone 11 with Display Zoom (375 x 676) only."""
import asyncio, json, subprocess, sys
from playwright.async_api import async_playwright

URL, BEFORE = sys.argv[1], sys.argv[2]
TRACE = sys.argv[sys.argv.index('--trace') + 1] if '--trace' in sys.argv else None
CLIPS = sys.argv[sys.argv.index('--clips') + 1] if '--clips' in sys.argv else None
STEPS = [int(x) - 1 for x in sys.argv[sys.argv.index('--steps') + 1].split(',')] if '--steps' in sys.argv else list(range(7))
RES = []
VIDS = ['g-sign2-1', 'g-sign2-2', 'g-sign2-3', 'g-sign2-4a', 'g-sign2-4b', 'g-sign2-5', 'g-sign2-6']
NT = [3, 2, 3, 3, 1, 4, 3]      # instructions in each step


def ok(name, cond, why=''):
    RES.append((name, bool(cond), why)); print(('PASS ' if cond else 'FAIL ') + name + ('' if cond else '   ' + str(why)[:600]), flush=True)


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

SAMPLE = """(p)=>{const V=document.querySelectorAll('video')[p], ps=document.querySelectorAll('.ps')[p], cv=ps.querySelector('.p7');
 return {b:PRES.state.b,t:PRES.state.t,ct:V.currentTime,paused:V.paused,seeking:V.seeking,play:PRES.state.play,cov:cv?+getComputedStyle(cv).opacity:null,
  rows:[...ps.querySelectorAll('.tsk li')].map(li=>li.querySelectorAll('.ty i.on').length),
  mk:[...ps.querySelectorAll('.tsk li')].map(li=>{const m=[...li.querySelectorAll('mark')];return m.length?Math.min.apply(null,m.map(x=>parseFloat(x.style.backgroundSize)||0)):100}),
  tip:[...ps.querySelectorAll('.tsk li')].map(li=>{const e=li.querySelector('.tp:not(.tp-arr)');return e?+getComputedStyle(e).opacity:null}),
  len:[...ps.querySelectorAll('.tsk li')].map(li=>li.querySelectorAll('.ty i:not(.k0)').length)}}"""


async def trace(pg, f, b, step, until=None, limit=1400):
    """play a step from its start and sample it until it is left (or until(sample) is true)"""
    await f.evaluate("PRES.go(%d,PRES.VL-.3,null,true)" % b); out = []
    for _ in range(limit):
        s = await f.evaluate(SAMPLE, step)
        if s['b'] != b: break
        out.append(s)
        if until and until(s): break
        await pg.wait_for_timeout(45)
    return out


def moving(a, c):
    """the video showed something new between two readings (a jump while it is stopped is not the video moving)"""
    return (not a['paused'] or not c['paused']) and not c['seeking'] and c['ct'] - a['ct'] > .012


def both(tr, last):
    """moments when the words and the video changed in the same 45 ms (the video counts only up to its last part's end)"""
    n = 0
    for a, c in zip(tr, tr[1:]):
        words = a['rows'] != c['rows'] or any(abs(x - y) > .5 for x, y in zip(a['mk'], c['mk']))
        if words and moving(a, c) and a['ct'] < last - .05: n += 1
    return n


def frames_same(clips, name, t1, t2):
    """share of pixels that differ clearly between the video's pictures at two moments (at a quarter of its size)"""
    import numpy as np
    def one(t):
        p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.3f' % max(0, t), '-i', '%s/%s.mp4' % (clips, name), '-frames:v', '1', '-vf', 'scale=418:904',
                            '-pix_fmt', 'gray', '-f', 'rawvideo', '-'], capture_output=True)
        return np.frombuffer(p.stdout, np.uint8).astype(np.int16)
    a, c = one(t1), one(t2)
    return 100.0 if a.size != c.size or not a.size else float((abs(a - c) > 10).mean() * 100)


async def main():
    keep = {}
    async with async_playwright() as p:
        b = await p.chromium.launch()

        # ---------------------------------------------------------------- 1. the plan of every step
        ctx, pg, f, vd = await open_hsi(b, URL)
        can = await f.evaluate("document.createElement('video').canPlayType('video/mp4; codecs=\"avc1.42E01E\"')")
        ok('the test browser can play the step videos', can in ('probably', 'maybe'), can)
        sgs = await f.evaluate("PRES.sg?[0,1,2,3,4,5,6].map(p=>PRES.sg(p)):null"); tot = await f.evaluate("[0,1,2,3,4,5,6].map(p=>PRES.total(p))")
        marked = bool(sgs) and all(sgs[p] and len(sgs[p]) == NT[p] for p in range(7))
        ok('all seven steps are instruction first: one part of the video for each instruction', marked, [len(x) if x else None for x in (sgs or [])])
        c2, p2, f2, vd2 = await open_hsi(b, BEFORE); tot0 = await f2.evaluate("[0,1,2,3,4,5,6].map(p=>PRES.total(p))")
        sg0 = await f2.evaluate("PRES.sg?PRES.sg(0):null"); await c2.close()
        if not marked:
            for n in ('the videos are the recordings they were', 'every wait is long enough to read its line', 'no long pause', 'step 1 is shorter than it was'): ok(n, False, 'not marked')
            print('\nstopping: this page is not the 6.99 design'); await b.close()
            print('\n%d of %d passed' % (len([r for r in RES if r[1]]), len(RES))); sys.exit(1)
        vt = await f.evaluate("[0,1,2,3,4,5,6].map(p=>PRES.vt(p))")
        ok('the videos are the recordings they were (16.0, 8.5, 17.6, 16.47, 8.4, 23.6, 14.2 s)', [round(x, 2) for x in vt] == [16.0, 8.5, 17.6, 16.47, 8.4, 23.6, 14.2], vt)
        words = await f.evaluate("""[...document.querySelectorAll('.ps')].slice(0,7).map(ps=>[...ps.querySelectorAll('.tsk li')].map(li=>{
          const t=li.querySelector('.ty').textContent.trim().split(/\\s+/).length, e=li.querySelector('.tp:not(.tp-arr)'); return [t,e?e.textContent.trim().split(/\\s+/).length:0]}))""")
        beat, read, gap = await f.evaluate("[PRES.BEAT,PRES.READ,PRES.GAP]")
        short = []; longw = []
        for p in range(7):
            for k, g in enumerate(sgs[p]):
                w = g['h1'] - g['h0'] - (gap if k else 0); n, tp = words[p][k]
                need = .15 + read * n      # the line at an unhurried reading pace (a tip's own reading time is timed in the played test below)
                if w < need - .02: short.append((p + 1, k + 1, round(w, 2), round(need, 2)))
                if w > need + 1.6 + (read * tp + .85 if tp else 0): longw.append((p + 1, k + 1, round(w, 2), round(need, 2)))
        ok('every wait is long enough to read its line at %.1f s a word' % read, not short, short)
        ok('no long pause: no wait is more than 1.6 s longer than its reading (typing, highlight and a %.1f s beat)' % beat, not longw and abs(beat - .5) < .01, [beat, longw])
        ok('step 1 is shorter than it was (%.1f s, was %.1f s) and its three waits are no longer than before' % (tot[0], tot0[0]),
           tot[0] < tot0[0] - 2 and bool(sg0) and all(a['h1'] - a['h0'] <= c['h1'] - c['h0'] + .01 for a, c in zip(sgs[0], sg0)), [tot[0], tot0[0]])
        print('     steps last', [round(x, 1) for x in tot], 'were', [round(x, 1) for x in tot0])

        # ---------------------------------------------------------------- 1b. the pictures at every join (optional: needs the clips)
        if CLIPS:
            bad = []
            for p in range(7):
                g = sgs[p]; d0 = frames_same(CLIPS, VIDS[p], 0, g[0]['c0'])
                if d0 > .05: bad.append((p + 1, 'first picture', round(d0, 3)))
                for k in range(len(g) - 1):
                    for dt in (0, .1):      # where it stops, and a tenth of a second on (the video stops a frame or two late)
                        d = frames_same(CLIPS, VIDS[p], g[k]['c1'] + dt, g[k + 1]['c0'])
                        if d > .25: bad.append((p + 1, 'part %d to %d (+%.1f)' % (k + 1, k + 2, dt), round(d, 3)))
                if g[-1]['c1'] < vt[p] - .05:
                    d = frames_same(CLIPS, VIDS[p], g[-1]['c1'], vt[p] - .04)
                    if d > .05: bad.append((p + 1, 'last part to the video end', round(d, 3)))
            ok('the pictures match at every join: the first picture and where the video starts, where a part stops and where the next starts, a short end and the real end', not bad, bad)

        # ---------------------------------------------------------------- 2. every step played for real
        for p in STEPS:
            sg = sgs[p]; last = sg[-1]['c1']; N = NT[p]
            stop = None if p == 1 else (lambda s, e=1 + tot[p] + 2.6: s['t'] > e)      # step 2 runs on until the guide moves on by itself
            tr = await trace(pg, f, vd[p], p, until=stop); keep[p] = tr
            if p == 1: ok('step 2 plays to its end and moves on by itself (%d readings)' % len(tr), len(tr) > 200 and tr[-1]['t'] > tot[p] + 5, [len(tr), tr[-1] if tr else None])
            n = both(tr, last)
            ok('step %d: never both at once (in no 45 ms did the words change while the video moved)' % (p + 1), n == 0 and len(tr) > 100, '%d moments, %d readings' % (n, len(tr)))
            order = []
            for k in range(N):
                done = next((s['t'] for s in tr if s['rows'][k] == s['len'][k] and s['mk'][k] >= 99.5), None)             # typed, highlight drawn
                first = next((s['t'] for a, s in zip(tr, tr[1:]) if moving(a, s) and sg[k]['c0'] - .3 <= s['ct'] <= sg[k]['c1'] + .2 and s['t'] >= 1 + sg[k]['h1'] - .2), None)
                order.append((k + 1, None if done is None else round(done, 2), None if first is None else round(first, 2), round(1 + sg[k]['h1'], 2)))
            ok('step %d: each instruction is whole, with its highlight, at least 0.4 s before its part of the video moves' % (p + 1),
               all(d is not None and v is not None and v - d >= .4 for _, d, v, _ in order), order)
            ok('step %d: and the video then starts on time (within 0.45 s of the moment planned)' % (p + 1),
               all(v is not None and v - h <= .45 for _, d, v, h in order), order)
            cov = []
            for g in sg:
                cs = [s['ct'] for a, s in zip(tr, tr[1:]) if moving(a, s) and g['c0'] - .3 <= s['ct'] <= g['c1'] + .3]
                cov.append((g['c0'], g['c1'], round(min(cs), 2) if cs else None, round(max(cs), 2) if cs else None))
            ok('step %d: the video played each part from its start to its end' % (p + 1), all(lo is not None and lo <= c0 + .3 and hi >= c1 - .15 for c0, c1, lo, hi in cov), cov)
            gaps = [(sg[k]['c1'], sg[k + 1]['c0']) for k in range(N - 1)]
            inside = [round(s['ct'], 2) for a, s in zip(tr, tr[1:]) if moving(a, s) for x, y in gaps if x + .3 < s['ct'] < y - .3]
            ok('step %d: the still stretches left out were never played' % (p + 1), not inside, inside[:6])
            held = [round(s['ct'], 2) for s in tr if any(g['h0'] + .45 < s['t'] - 1 < g['h1'] - .1 for g in sg)]      # VL = 1
            want = [g['c0'] for g in sg] + [g['c1'] for g in sg]
            ok('step %d: while an instruction is typed the video waits on one picture (where the last part stopped, or where the next starts)' % (p + 1),
               bool(held) and all(any(-.12 < h - w < .22 for w in want) for h in held), sorted(set(held))[:8])
            ready = [(k + 1, round(s['ct'], 2)) for k, g in enumerate(sg) for s in tr if abs(s['t'] - 1 - g['h1'] + .25) < .06]      # a quarter of a second before each part starts
            ok('step %d: the video is already on its starting picture a moment before each part begins' % (p + 1),
               bool(ready) and all(abs(ct - sg[k - 1]['c0']) < .26 for k, ct in ready), ready)
            first_wait = [s['cov'] for s in tr if .5 < s['t'] - 1 < sg[0]['h1'] - .1]
            later = [s['cov'] for s in tr if s['t'] - 1 > sg[0]['h1'] + 1.2 and s['t'] - 1 < tot[p]]
            ok("step %d: the step's first picture covers the video until it moves, and never after" % (p + 1), bool(first_wait) and min(first_wait) > .99 and bool(later) and max(later) < .01,
               [min(first_wait) if first_wait else None, max(later) if later else None])
            drawn = next((i for i, s in enumerate(tr) if s['mk'][N - 1] >= 99.5), None)
            lt = next((s['t'] for s in tr[drawn:] if s['mk'][N - 1] < 50), None) if drawn is not None else None
            ok('step %d: the last instruction is ticked off only after the video has ended' % (p + 1), lt is not None and lt >= 1 + tot[p] - .05, [lt, 1 + tot[p]])
            if words[p][N - 1][1] or any(w[1] for w in words[p]):
                k = next(i for i, w in enumerate(words[p]) if w[1])
                shown = next((s['t'] for s in tr if s['tip'][k] is not None and s['tip'][k] > .95), None)
                ok('step %d: the tip under the line is there, with %.1f s to read it, before the video starts' % (p + 1, read * words[p][k][1]),
                   shown is not None and 1 + sg[k]['h1'] - shown >= read * words[p][k][1] - .1, [shown, 1 + sg[k]['h1']])
            if last < vt[p] - .05:      # a last part that stops before the video's own end
                after = [s for s in tr if s['t'] > 1 + tot[p] + .5]
                ok('step %d: its last part stops at %.1f s (the rest of the recording is the same still picture) and the video rests there' % (p + 1, last),
                   bool(after) and all(s['paused'] and last - .05 <= s['ct'] <= last + .3 for s in after), [(round(s['ct'], 2), s['paused']) for s in after[:3]])

        # ---------------------------------------------------------------- 3. Next, Back, Pause and Watch again in step 2 (the one David named)
        P, sg = 1, sgs[1]
        await f.evaluate("PRES.go(%d,PRES.VL-.3,null,true)" % vd[P]); await pg.wait_for_timeout(1500)      # instruction 1 is being typed
        await f.click('#nn'); await pg.wait_for_timeout(220); s = await f.evaluate(SAMPLE, P)      # the beat is half a second: look at once
        ok('Next while instruction 1 is typed: instruction 1 whole, the video still waiting', s['rows'][0] == s['len'][0] and s['paused'] and s['ct'] < sg[0]['c0'] + .1 and s['rows'][1] == 0, s)
        await f.click('#nn'); await pg.wait_for_timeout(260); s = await f.evaluate(SAMPLE, P)
        ok('Next again: instruction 2 whole, the video waiting on the picture it starts from', s['rows'][1] == s['len'][1] and s['paused'] and abs(s['ct'] - sg[1]['c0']) < .3, s)
        await pg.wait_for_timeout(1900); s = await f.evaluate(SAMPLE, P)
        ok('  and then its part of the video plays', not s['paused'] and sg[1]['c0'] - .05 <= s['ct'] <= sg[1]['c1'] + .2, s)
        await f.click('#nb'); await pg.wait_for_timeout(240); s = await f.evaluate(SAMPLE, P)
        ok('Back: the instruction before, whole, the video waiting', s['paused'] and s['rows'][0] == s['len'][0], s)
        await f.evaluate("PRES.go(%d,PRES.VL+.2,null,true)" % vd[P]); await pg.wait_for_timeout(250); await f.click('#np'); await pg.wait_for_timeout(200)
        a = await f.evaluate(SAMPLE, P); await pg.wait_for_timeout(700); c = await f.evaluate(SAMPLE, P)
        ok('Pause while an instruction is typed: the typing stops', (not c['play']) and a['rows'] == c['rows'] and abs(a['t'] - c['t']) < .02 and 0 < c['rows'][0] < c['len'][0], [a['rows'], c['rows'], c['play']])
        await f.click('#np'); await pg.wait_for_timeout(600); c2 = await f.evaluate(SAMPLE, P)
        ok('Play: the typing carries on', c2['play'] and c2['rows'][0] > c['rows'][0], [c['rows'], c2['rows']])
        await f.evaluate("PRES.go(%d,PRES.VL+%f,null,true)" % (vd[P], sg[0]['h1'] + 1.0)); await pg.wait_for_timeout(700); await f.click('#np'); await pg.wait_for_timeout(250)
        a = await f.evaluate(SAMPLE, P); await pg.wait_for_timeout(700); c = await f.evaluate(SAMPLE, P)
        ok('Pause while the video plays: the video stops', c['paused'] and abs(a['ct'] - c['ct']) < .03 and c['ct'] > sg[0]['c0'] + .3, [a['ct'], c['ct']])
        await f.click('#np'); await pg.wait_for_timeout(700); c2 = await f.evaluate(SAMPLE, P)
        ok('Play: the video carries on from there', (not c2['paused']) and c2['ct'] > c['ct'] + .2, [c['ct'], c2['ct']])
        await f.evaluate("PRES.go(%d,PRES.VL+%f,null,true)" % (vd[P], tot[P] - .4)); await pg.wait_for_timeout(3600)
        vis = await f.evaluate("(()=>{const e=document.querySelector('.rc7[data-rp=\"1\"]');if(!e)return null;const r=e.getBoundingClientRect();return r.width>40&&getComputedStyle(e).visibility!=='hidden'})()")
        ok('at the end of step 2 its box shows, with Watch again', bool(vis), vis)
        if vis:
            await f.click('.rc7[data-rp="1"]'); await pg.wait_for_timeout(2300); s = await f.evaluate(SAMPLE, P)
            ok('Watch again: step 2 starts again with its first instruction, the video back on its first picture and waiting',
               s['paused'] and s['ct'] < sg[0]['c0'] + .1 and 0 < s['rows'][0] <= s['len'][0] and s['rows'][1] == 0 and s['t'] < 1 + sg[0]['h1'], s)
            await pg.wait_for_timeout(2600); s = await f.evaluate(SAMPLE, P)
            ok('  and then the video plays', (not s['paused']) and s['ct'] > sg[0]['c0'] + .1, s)
        ok('no script errors', not pg.errs, pg.errs); await ctx.close()

        # ---------------------------------------------------------------- 4. the troubleshooter plays the same steps
        ctx, pg, f, vd = await open_hsi(b, URL, page='signin', via='sig')
        try:
            await pg.wait_for_timeout(1500); ts = await f.evaluate("PRES.ts()")
            tr = await trace(pg, f, vd[1], 1, until=lambda s: s['t'] > 1 + tot[1] + 4.5); n = both(tr, sgs[1][-1]['c1'])
            s = await f.evaluate("({asking:PRES.asking(),b:PRES.state.b,t:PRES.state.t})")
            ok('the troubleshooter: step 2 plays the same way (never both at once), then its question waits', ts and n == 0 and s['asking'] and s['b'] == vd[1], [ts, n, s])
            tr = await trace(pg, f, vd[0], 0, until=lambda s: s['t'] > 1 + tot[0] + 4.5)
            s = await f.evaluate("({asking:PRES.asking(),b:PRES.state.b})"); v = await f.evaluate(SAMPLE, 0)
            ok('the troubleshooter: step 1 ends on its short end, the video resting, and its question waits', s['asking'] and v['paused'] and sgs[0][-1]['c1'] - .05 <= v['ct'] <= sgs[0][-1]['c1'] + .3, [s, v['ct'], v['paused']])
        except Exception as e:
            ok('the troubleshooter plays the same steps', False, str(e)[:300])
        ok('no script errors in the troubleshooter', not pg.errs, pg.errs); await ctx.close()
        await b.close()
    if TRACE:
        json.dump({'sg': sgs, 'tot': tot, 'vt': vt, 'tr': {str(p): [{'t': round(s['t'], 3), 'ct': round(s['ct'], 3), 'paused': s['paused'], 'rows': s['rows'], 'mk': [round(m, 1) for m in s['mk']]} for s in tr] for p, tr in keep.items()}}, open(TRACE, 'w'))
    bad = [r for r in RES if not r[1]]
    print('\n%d of %d passed' % (len(RES) - len(bad), len(RES))); sys.exit(1 if bad else 0)

asyncio.run(main())
