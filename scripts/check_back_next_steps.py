#!/usr/bin/env python3
"""Back and Next in the sections made of steps with a video: How to sign in (the run-through and the troubleshooter),
Check your NHS login and Install the App. Real taps on the real buttons, in Chromium at David's iPhone size (375 x 676).

usage: python3 scripts/check_back_next_steps.py URL [BEFORE_URL] [names] [quick]     names = hsi-run,hsi-ts,cnl,ins; quick = three steps of each
Serve the guide over http with Range support, so the step videos really play. About 12 minutes in full.
Must fail on the 7.06 trial.

The rules it checks (claude/PLAN_back_next_and_text_sizes.md in the Project):
  2  Back goes to the last thing you saw: the instruction before; from a step's first instruction, the END of the step before
  3  After Back the guide waits: no move on by itself, no countdown on Next, no Pause
  4  An instruction you go back to plays its part of the video once more, then waits before the next instruction
  5  Back from the list of choices goes to its question
  A  Next reads Skip while a question waits
and that going forward is as it was (every block lasts what it did; the box still moves on by itself going forward),
that the videos are the size they were, and the end screen's Get help button."""
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]; BEFORE = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2].startswith('http') else None
ARGS = [a for a in sys.argv[2:] if not a.startswith('http')]; QUICK = 'quick' in ARGS; ARGS = [a for a in ARGS if a != 'quick']; WANT = ARGS[0].split(',') if ARGS else None
JOBS = [('hsi-run', 's3', False), ('hsi-ts', 's3', True), ('cnl', 'step-a', None), ('ins', 'inst', None)]
SIG = """(()=>{const s=PRES.state, x=PRES.B[s.b]||{}, nn=document.querySelector('#nn'), nf=document.querySelector('#nn .nf'), tp=document.querySelector('#tp');
  let fill=0; if(nf&&getComputedStyle(nf).display!=='none'){ const m=/matrix\\(([^,]+)/.exec(getComputedStyle(nf).transform||''); fill=m?parseFloat(m[1]):0; }
  const ps=[...document.querySelectorAll('.ps')].find(e=>getComputedStyle(e).visibility!=='hidden'), st=ps&&ps.querySelector('.in6 .up-s');
  return {b:s.b,k:x.k,p:x.p==null?-1:x.p,t:Math.round(s.t*100)/100,play:!!s.play,hold:PRES.hold?PRES.hold():null,demo:PRES.demo?PRES.demo():null,
    ask:typeof PRES.asking==='function'?!!PRES.asking():false, doing:typeof PRES.doing==='function'?!!PRES.doing():false, wh:typeof PRES.wh==='function'?PRES.wh():-1, nn:nn?(nn.querySelector('span')||nn).textContent.trim():'',
    watch:!!(tp&&tp.classList.contains('watch')), fill:Math.round(fill*100)/100, status:st?st.textContent.trim():''}})()"""
G = """()=>({page:(document.querySelector('.stage>.screen.on')||{}).id||'', ov:[...document.querySelectorAll('[id$="-ov"].on')].map(o=>o.id.replace('-ov','')).join(',')})"""
VID = """()=>{const ps=[...document.querySelectorAll('.ps')].find(e=>getComputedStyle(e).visibility!=='hidden'); if(!ps) return null; const v=ps.querySelector('video'); if(!v) return null; const r=v.getBoundingClientRect(); return [Math.round(r.left*10)/10,Math.round(r.top*10)/10,Math.round(r.width*10)/10,Math.round(r.height*10)/10]}"""
PASS = FAIL = 0


def ok(c, msg, extra=''):
    global PASS, FAIL
    if c: PASS += 1
    else: FAIL += 1
    print(('  ok   ' if c else '  FAIL ') + msg + ((' :: ' + str(extra)) if (extra and not c) else ''))


def same(a, b, tol=.5): return bool(a and b and not a.get('gone') and not b.get('gone') and a['b'] == b['b'] and abs(a['t'] - b['t']) < tol)
def lab(s): return 'left (%s)' % s.get('page') if s.get('gone') else '%s%d step %d @%.1f' % (s['k'], s['b'], s['p'] + 1, s['t'])


async def run(pw, url, name, page, ts, full=True):
    ov = name.split('-')[0]; b = await pw.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    ctx = await b.new_context(viewport={'width': 375, 'height': 676}, device_scale_factor=1, has_touch=True, is_mobile=True)
    await ctx.add_init_script("try{ if(!sessionStorage.getItem('t9')){ sessionStorage.setItem('t9','1'); localStorage.setItem('gmey-skin','pro'); } }catch(e){}")
    pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))

    async def frame():
        for _ in range(120):
            el = await pg.query_selector('#%s-ov.on iframe' % ov)
            if el:
                f = await el.content_frame()
                try:
                    if f and await f.evaluate('typeof PRES!=="undefined"&&!!PRES.B'): return f
                except Exception: pass
            await pg.wait_for_timeout(100)
        raise RuntimeError(name + ': the presentation did not open')

    async def open_():
        await pg.goto(url + '#cover'); await pg.wait_for_timeout(500); await pg.evaluate("location.hash='#contents'"); await pg.wait_for_timeout(700)
        await pg.evaluate("h=>{location.hash='#'+h}", page); f = await frame(); await pg.wait_for_timeout(900)
        if ts is not None: await f.evaluate("v=>{ if(PRES.setTS) PRES.setTS(v) }", ts); await pg.wait_for_timeout(300)
        return f

    async def where(f):
        g = await pg.evaluate(G)
        if ov not in g['ov'].split(','): return dict(gone=True, page=g['page'], b=-1, k='', p=-9, t=0)
        try: s = await f.evaluate(SIG); s['page'] = g['page']; return s
        except Exception: return dict(gone=True, page=g['page'], b=-1, k='', p=-9, t=0)

    async def jump(f, s, play=True): await f.evaluate("([b,t,p])=>PRES.go(b,t,null,p)", [s['b'], s['t'], play]); await pg.wait_for_timeout(320)

    async def tight(f, s):
        """If the next instruction starts less than 0.8 s after this stop, the stop's exact time (the test then must not let the clock run on before it taps Back); else None"""
        try: return await f.evaluate("([b,t])=>{ if(!PRES.stops) return null; const x=PRES.B[b]; const st=PRES.stops(x.p).find(s=>s[0]===b&&Math.abs(s[1]-t)<.45); return st&&st[2]<1e8&&st[2]-st[1]<.8?st[1]:null }", [s['b'], s['t']])
        except Exception: return None

    async def rest(f, limit=30.0, still=4.0):
        """Wait until the clock has stood still for `still` seconds. Returns (state, seconds waited) or (state, None) if it never rested."""
        last = await where(f); t0 = 0.0; quiet = 0.0
        while t0 < limit:
            await pg.wait_for_timeout(250); t0 += .25; s = await where(f)
            if s.get('gone') or s['b'] != last['b'] or abs(s['t'] - last['t']) > .004: quiet = 0.0
            else: quiet += .25
            last = s
            if s.get('gone'): return s, None
            if quiet >= still: return s, t0 - still
        return last, None

    f = await open_(); B = await f.evaluate("PRES.B.map(x=>({k:x.k,p:x.p==null?-1:x.p,d:x.d==null?null:x.d}))"); NP = max(x['p'] for x in B) + 1
    TS = bool(await f.evaluate("typeof PRES.ts==='function'?!!PRES.ts():false")); out = dict(B=B, vids=[])
    print('\n== %s (%s; %d steps) ==' % (name, 'asks after each step' if TS else 'plays through', NP))
    # ---- going forward: every stop Next makes, step by step
    F = []
    for p in range(NP):
        ti = next(i for i, x in enumerate(B) if x['k'] == 'ti' and x['p'] == p); await f.evaluate("([b])=>PRES.go(b,0,null,true)", [ti]); await pg.wait_for_timeout(350); S = []
        for _ in range(16):
            await f.click('#nn'); await pg.wait_for_timeout(320); s = await where(f)
            if s.get('gone'): f = await open_(); break
            if s['p'] != p or s['k'] == 'end': break
            if S and same(S[-1], s, .3): break
            if S and S[-1]['b'] == s['b'] and s['t'] - S[-1]['t'] < 1.0: S[-1] = s      # still arriving at the same stop (a step you do first: its box fading in)
            else: S.append(s)
        F.append(S); out['vids'].append(await f.evaluate(VID) if not (await where(f)).get('gone') else None)
    ok(all(len(S) >= 2 for S in F), 'Next stops at each instruction and at the end of every step', [len(S) for S in F])
    # the video's place at each step (read while that step shows)
    for p in range(NP):
        await jump(f, F[p][0]); out['vids'][p] = await f.evaluate(VID)
    steps = range(NP) if full else [0, 1, NP - 1]
    # ---- rule 2 and rule 4 inside a step: Back = the instruction before; its part of the video once more; then it waits
    bad2, bad4, badp, n4 = [], [], [], 0
    for p in steps:
        S = F[p]
        for i in range(1, len(S)):
            tt = await tight(f, S[i])
            if tt is None: await jump(f, S[i])
            else: await jump(f, dict(b=S[i]['b'], t=tt), False)
            await f.click('#nb'); await pg.wait_for_timeout(330); L = await where(f)
            if not (L.get('b') == S[i - 1]['b'] and abs(L['t'] - S[i - 1]['t']) < .8): bad2.append('step %d: Back from stop %d -> %s' % (p + 1, i + 1, lab(L))); continue
            if i - 1 == len(S) - 1: continue
            n4 += 1; R, w = await rest(f)                                       # an instruction: its part plays, then the guide rests
            lastins = (i - 1 == len(S) - 2)
            want_lo, want_hi = (S[-1]['t'] - .6, S[-1]['t'] + .6) if lastins else (S[i - 1]['t'] - .5, S[i]['t'] - .25)
            if R.get('doing'): want_lo, want_hi = S[i - 1]['t'] - .3, S[i - 1]['t'] + .3      # a step the carer does first: it waits for their own tap, where it is
            if w is None or R.get('gone') or R['b'] != S[i - 1]['b'] or not (want_lo <= R['t'] <= want_hi): bad4.append('step %d instruction %d: after Back it %s' % (p + 1, i, 'never came to rest' if w is None else 'rested at ' + lab(R) + ' (wanted %.1f to %.1f)' % (want_lo, want_hi)))
            elif (R['watch'] and not (TS and R['ask'])) or R['fill'] > .01: badp.append('step %d instruction %d: resting, yet Pause shows or Next counts down' % (p + 1, i))
            if R.get('gone'): f = await open_()
    ok(not bad2, 'rule 2: Back goes to the instruction before (or, from the end of a step, its last instruction)', bad2[:3])
    ok(not bad4 and n4 > 0, 'rule 4: an instruction you go back to plays its part once more, then the guide waits before the next one (%d instructions)' % n4, bad4[:3])
    ok(not badp, 'rule 3: while it waits there is no Pause and no countdown on Next', badp[:3])
    # ---- rule 2 across steps: from a step's first instruction (and from its title), Back = the END of the step before, waiting
    bad, badw, bads = [], [], []
    for p in steps:
        if p == 0: continue
        end = F[p - 1][-1]
        for how in ('first instruction', 'title'):
            if how == 'title':
                ti = next(i for i, x in enumerate(B) if x['k'] == 'ti' and x['p'] == p); await f.evaluate("([b])=>PRES.go(b,0.2,null,true)", [ti]); await pg.wait_for_timeout(120)
            else: await jump(f, F[p][0])
            await f.click('#nb'); await pg.wait_for_timeout(350); L = await where(f)
            if not same(L, end, .6): bad.append('step %d %s: Back -> %s (wanted the end of step %d, %s)' % (p + 1, how, lab(L), p, lab(end))); continue
            if how == 'title': continue
            R, w = await rest(f, 10.0, 9.0)
            if w is None or not same(R, end, .6): badw.append('step %d: after Back to the end of step %d the guide %s' % (p + 1, p, 'moved on by itself' if w is None else 'is at ' + lab(R)))
            elif R['fill'] > .01 or (R['watch'] and not R['ask']): badw.append('step %d: waiting at the end of step %d, yet Pause shows or Next counts down' % (p + 1, p))
            elif not TS and not R['status'].startswith('Tap Next'): bads.append('step %d: the box reads "%s"' % (p, R['status']))
            elif TS and not (R['ask'] and R['nn'] == 'Skip'): bads.append('step %d: the question is not waiting with Skip (%s, %s)' % (p, R['ask'], R['nn']))
            if R.get('gone'): f = await open_()
    ok(not bad, 'rule 2: from a step\'s first instruction, and from its title, Back goes to the END of the step before', bad[:3])
    ok(not badw, 'rule 3: at the end of the step before the guide waits (9 seconds, nothing moved)', badw[:3])
    ok(not bads, ('rule A: the question waits there and Next reads Skip' if TS else 'the box there reads "Tap Next to ..."'), bads[:3])
    # ---- Next after Back carries on as usual
    p = 1; await jump(f, F[p][0]); await f.click('#nb'); await pg.wait_for_timeout(600); await f.click('#nn'); await pg.wait_for_timeout(900); a = await where(f); await pg.wait_for_timeout(1500); c = await where(f)
    ok(a.get('p') == p and (c['b'] > a['b'] or c['t'] > a['t'] + .5) and not c.get('hold'), 'Next after Back starts the next step, and it plays as usual', (lab(a), lab(c)))
    # ---- from the end screen
    endb = len(B) - 1; await f.evaluate("([b])=>PRES.go(b,1,null,true)", [endb]); await pg.wait_for_timeout(500); await f.click('#nb'); await pg.wait_for_timeout(350); L = await where(f); R, w = await rest(f, 10.0, 9.0)
    ok(same(L, F[NP - 1][-1], .6) and w is not None and same(R, F[NP - 1][-1], .6), 'Back from the last screen goes to the end of the last step, and the guide waits there', (lab(L), w))
    # ---- going forward is as it was: from the box the run-through still moves on by itself; the troubleshooter's question still waits
    await jump(f, F[0][-1]); R, w = await rest(f, 12.0, 9.5)
    if TS: ok(w is not None and same(R, F[0][-1], .6) and R['ask'], 'going forward, the question at the end of a step waits for Yes or No')
    else: ok(w is None or R['p'] != 0, 'going forward, the box at the end of a step still moves on by itself', lab(R))
    # ---- Watch again on the box after Back
    await jump(f, F[1][0]); await f.click('#nb'); await pg.wait_for_timeout(700)
    try:
        await f.evaluate("()=>{const ps=[...document.querySelectorAll('.ps')].find(e=>getComputedStyle(e).visibility!=='hidden'); ps.querySelector('.rc7').click()}"); await pg.wait_for_timeout(2600); s = await where(f)
        ok(s['p'] == 0 and s['k'] == 'vd' and s['t'] < F[0][-1]['t'] - 1 and not s.get('hold'), 'Watch again on the box still plays the step again after Back', lab(s))
    except Exception as e: ok(False, 'Watch again on the box after Back', str(e)[:120])
    # ---- rule 5: the list of choices
    if TS:
        await jump(f, F[1][-1]); await pg.wait_for_timeout(500); await f.evaluate("PRES.no()"); await pg.wait_for_timeout(700); a = await where(f); await f.click('#nb'); await pg.wait_for_timeout(700); c = await where(f)
        ok(a['wh'] >= 0 and c['wh'] < 0 and c['ask'] and same(c, F[1][-1], .6), 'rule 5: Back from the list of choices goes to its question', (a['wh'], c['wh'], lab(c)))
    # ---- the first screen
    await jump(f, F[0][0]); await f.click('#nb'); await pg.wait_for_timeout(500); a = await where(f); R, w = await rest(f, 7.0, 6.0)
    ok(a.get('b') == 0 and w is not None and R['b'] == 0, 'Back from the first instruction of step 1 goes to the first screen, which waits', lab(a))
    await f.click('#nb'); await pg.wait_for_timeout(900); g = await pg.evaluate(G)
    ok(ov not in g['ov'].split(','), 'Back on the first screen leaves, to the page you came from (%s)' % g['page'])
    f = await open_()
    # ---- the end screen's Get help
    if name == 'hsi-run':
        await f.evaluate("([b])=>PRES.go(b,6,null,true)", [endb]); await pg.wait_for_timeout(900)
        vis = await f.evaluate("()=>{const a=document.querySelector('.go.help6'); if(!a) return null; const r=a.getBoundingClientRect(); return {show:getComputedStyle(a).display!=='none'&&r.height>0,h:Math.round(r.height),href:a.getAttribute('href'),text:a.textContent.trim()}}")
        ok(bool(vis and vis['show'] and vis['h'] >= 44), "the last screen shows Still can't sign in? Get help (at least 44 px tall)", vis)
        await f.click('.go.help6'); await pg.wait_for_timeout(1500); g = await pg.evaluate(G)
        ok(g['page'] == 'signin' and 'sig' in g['ov'].split(','), 'Get help there opens the Sign-in troubleshooter', g)
        await pg.evaluate("history.back()"); await pg.wait_for_timeout(1200); g = await pg.evaluate(G); ok(g['page'] == 's3', 'and Back from the troubleshooter returns to How to sign in', g)
    if name == 'hsi-ts':
        f = await open_(); href = await f.evaluate("()=>{PRES.go(PRES.B.length-1,6,null,true); return new Promise(r=>setTimeout(()=>{const a=document.querySelector('.go.help6'); r(a?a.getAttribute('href'):null)},700))}")
        ok(bool(href) and href.endswith('#s4'), "in the troubleshooter's own results Get help still opens Troubleshooting", href)
    ok(not errs, 'no script errors', errs[:2]); await b.close(); return out


async def main():
    async with async_playwright() as pw:
        for name, page, ts in JOBS:
            if WANT and name not in WANT: continue
            new = await run(pw, URL, name, page, ts, not QUICK)
            if BEFORE:
                b = await pw.chromium.launch(); ctx = await b.new_context(viewport={'width': 375, 'height': 676}, device_scale_factor=1, has_touch=True, is_mobile=True)
                await ctx.add_init_script("try{ localStorage.setItem('gmey-skin','pro'); }catch(e){}"); pg = await ctx.new_page(); ov = name.split('-')[0]
                await pg.goto(BEFORE + '#cover'); await pg.wait_for_timeout(500); await pg.evaluate("location.hash='#contents'"); await pg.wait_for_timeout(700); await pg.evaluate("h=>{location.hash='#'+h}", page)
                f = None
                for _ in range(120):
                    el = await pg.query_selector('#%s-ov.on iframe' % ov)
                    if el:
                        f = await el.content_frame()
                        try:
                            if f and await f.evaluate('typeof PRES!=="undefined"&&!!PRES.B'): break
                        except Exception: pass
                    await pg.wait_for_timeout(100)
                await pg.wait_for_timeout(900)
                if ts is not None: await f.evaluate("v=>{ if(PRES.setTS) PRES.setTS(v) }", ts); await pg.wait_for_timeout(300)
                B0 = await f.evaluate("PRES.B.map(x=>({k:x.k,p:x.p==null?-1:x.p,d:x.d==null?null:x.d}))")
                if name != 'ins':
                    ok(B0 == new['B'], 'going forward is not changed: every block lasts what it did before (%d blocks)' % len(B0))
                    v0 = []
                    for p in range(max(x['p'] for x in B0) + 1):
                        vd = next(i for i, x in enumerate(B0) if x['k'] == 'vd' and x['p'] == p); await f.evaluate("([b])=>PRES.go(b,2,null,false)", [vd]); await pg.wait_for_timeout(250); v0.append(await f.evaluate(VID))
                    ok(v0 == new['vids'], 'every step video is the size and in the place it was', (v0[:2], new['vids'][:2]))
                await b.close()
    print('\n%d of %d passed' % (PASS, PASS + FAIL)); sys.exit(1 if FAIL else 0)
asyncio.run(main())
