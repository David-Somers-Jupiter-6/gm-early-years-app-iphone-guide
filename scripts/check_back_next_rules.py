#!/usr/bin/env python3
"""The rules for Back and Next inside a section (claude/PLAN_back_next_and_text_sizes.md), checked by real taps.
From 7.05: Before you sign in. The other sections are added at their own stage (How to sign in and Check your NHS login,
Install the App, then the Welcome, Find your team and the menus).

  1. Next goes to the next thing, in order, and never jumps over something you have not seen.
  2. Back goes to the last thing you saw: the line before, the question before, or the END of the part before.
  3. After Back the guide waits: shown finished, nothing types again, nothing moves on until Next.
  4. A demonstration you go back to plays once more from its start, then waits at its end.
  5. Back from a reply goes to its question, ready to answer again.
  A. Next on a question with no answer reads Skip.
Going forward by waiting must be as it was.

usage: python3 scripts/check_back_next_rules.py URL [BEFORE_URL]      (served over http; must fail on 7.04)
       BEFORE_URL = the version before: every block must last what it did there."""
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]; BEFORE = sys.argv[2] if len(sys.argv) > 2 else None
R = []
def ok(name, cond, note=''):
    R.append(bool(cond)); print(('PASS  ' if cond else 'FAIL  ') + name + (('   [' + str(note) + ']') if note and not cond else ''))
SIG = """(()=>{const s=PRES.state, x=PRES.B[s.b]||{}, nn=document.querySelector('#nn'), tp=document.querySelector('#tp'), nf=document.querySelector('#nn .nf');
  return {b:s.b,k:x.k,p:x.p==null?-1:x.p,t:Math.round(s.t*100)/100,play:!!s.play,hold:!!s.hold,demo:!!s.demo,ans:s.ans?{o:s.ans.o,r:s.ans.r}:null,
          nn:nn.querySelector('span').textContent.trim(),watch:tp.classList.contains('watch'),fill:(nf&&getComputedStyle(nf).display!=='none')?(new DOMMatrix(getComputedStyle(nf).transform)).a:0,skip:document.documentElement.classList.contains('q-skip')}})()"""
G = """()=>({page:(document.querySelector('.stage>.screen.on')||{}).id||'', ov:[...document.querySelectorAll('[id$="-ov"].on')].map(o=>o.id.replace('-ov','')).join(',')})"""
FULL = """(re)=>{const e=[...document.querySelectorAll('*')].find(x=>x.children.length===0&&new RegExp(re).test(x.textContent)); if(!e) return false; let o=1,p=e; while(p&&p!==document.documentElement){o*=+getComputedStyle(p).opacity;p=p.parentElement} const r=e.getBoundingClientRect(); return o>.9&&r.width>0&&r.left>=0&&r.right<=innerWidth}"""
OPTS = """()=>[...document.querySelectorAll('button.op')].filter(e=>{const r=e.getBoundingClientRect(); let o=1,p=e; while(p&&p!==document.documentElement){o*=+getComputedStyle(p).opacity;p=p.parentElement} return r.width>40&&r.height>20&&r.top>=0&&r.bottom<=innerHeight&&o>.6&&getComputedStyle(e).visibility!=='hidden'})
  .map(e=>{const r=e.getBoundingClientRect(); return {x:r.left+r.width/2,y:r.top+r.height/2,dis:!!e.disabled||e.classList.contains('lock'),t:e.textContent.replace(/\\s+/g,' ').trim().slice(0,30)}})"""
def same(a, b, tol=.45): return bool(a and b) and a['b'] == b['b'] and abs(a['t'] - b['t']) <= tol      # a stop is recorded 0.3 s after Next lands on it, the clock running
def lab(s): return 'left (%s)' % s.get('page') if s.get('gone') else '%s%d part %d @%.1f' % (s['k'], s['b'], s['p'] + 1, s['t'])

async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch(); errs = []
        async def start(url):
            ctx = await br.new_context(viewport={'width': 375, 'height': 676}, device_scale_factor=1, has_touch=True, is_mobile=True)
            await ctx.add_init_script("try{ if(!sessionStorage.getItem('t9')){ sessionStorage.setItem('t9','1'); localStorage.setItem('gmey-skin','pro'); } }catch(e){}")
            pg = await ctx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
            async def open_():
                await pg.goto(url + '#cover'); await pg.wait_for_timeout(500); await pg.evaluate("location.hash='#contents'"); await pg.wait_for_timeout(700); await pg.evaluate("location.hash='#bys'")
                for _ in range(100):
                    el = await pg.query_selector('#bys-ov.on iframe')
                    if el:
                        f = await el.content_frame()
                        try:
                            if f and await f.evaluate('typeof PRES!=="undefined"'): await pg.wait_for_timeout(900); return f
                        except Exception: pass
                    await pg.wait_for_timeout(100)
            return ctx, pg, open_
        if BEFORE:
            c0, p0, o0 = await start(BEFORE); f0 = await o0(); B0 = await f0.evaluate("PRES.B.map(x=>[x.k,x.p==null?-1:x.p,x.d==null?null:Math.round(x.d*1000)/1000,x.w==null?null:Math.round(x.w*1000)/1000])"); await c0.close()
        ctx, pg, open_ = await start(URL); f = await open_()
        async def where():
            g = await pg.evaluate(G)
            if 'bys' not in g['ov'].split(','): return dict(gone=True, page=g['page'], b=-1, k='', p=-9, t=0, play=False, hold=False, demo=False, ans=None, nn='', watch=False, fill=0, skip=False)
            return await f.evaluate(SIG)
        async def tap(sel):                                       # an older version may have left the presentation by now: do not stop the test
            try: await f.click(sel, timeout=1500)
            except Exception: pass
        async def at(b, t, play=True):
            nonlocal f
            if (await where()).get('gone'): f = await open_()
            await f.evaluate("([b,t,p])=>PRES.go(b,t,null,p)", [b, t, play]); await pg.wait_for_timeout(200)
        async def tap_opt(i):
            o = await f.evaluate(OPTS); await pg.touchscreen.tap(o[i]['x'], o[i]['y']); await pg.wait_for_timeout(450); return o
        B = await f.evaluate("PRES.B.map(x=>[x.k,x.p==null?-1:x.p,x.d==null?null:Math.round(x.d*1000)/1000,x.w==null?null:Math.round(x.w*1000)/1000])"); NP = max(x[1] for x in B) + 1
        bi = lambda k, p, n=0: [i for i, x in enumerate(B) if x[0] == k and x[1] == p][n]
        if BEFORE: ok('going forward: every block lasts what it did in the version before (%d blocks)' % len(B), B == B0, [(a, b) for a, b in zip(B, B0) if a != b][:3])

        # ---------- every stop Next makes
        F = []
        for p in range(NP):
            await at(bi('ti', p), 0)
            for _ in range(14):
                await tap('#nn'); await pg.wait_for_timeout(300); s = await where()
                if s.get('gone') or s['p'] != p or s['k'] == 'end': break
                if s['k'] == 'gx' and s['t'] < 1:                 # Next has started an example from its beginning: its stop is where it finishes
                    await tap('#nn'); await pg.wait_for_timeout(300); s = await where()
                if F and same(F[-1], s, .5): break
                F.append(s)
        ok('Next stops at every point, example and question (%d stops)' % len(F), len(F) >= 28, len(F))

        # ---------- rules 2, 3 and 4 at every stop
        bad2, bad3, bad4 = [], [], []
        for i, S in enumerate(F):
            await at(S['b'], S['t']); await tap('#nb'); await pg.wait_for_timeout(300); L = await where(); prev = F[i - 1] if i else None
            if prev is None:
                if not L.get('gone'): bad2.append('%s -> %s (should leave the presentation)' % (lab(S), lab(L)))
                if L.get('gone'): f = await open_()
                continue
            if L.get('gone'): bad2.append('%s -> left' % lab(S)); f = await open_(); continue
            if prev['k'] == 'gx':                                # rule 4: the example plays once more from its start, then waits where it finishes
                if not (L['b'] == prev['b'] and L['t'] < .7 and L['demo']): bad4.append('%s -> %s (should be the example from its start)' % (lab(S), lab(L)))
                seen = []
                for _ in range(46):
                    await pg.wait_for_timeout(300); s = await where(); seen.append(s)
                    if s.get('gone') or s['b'] != prev['b']: break
                e = seen[-1]
                if e.get('gone') or e['b'] != prev['b'] or not e['hold'] or abs(e['t'] - prev['t']) > .45 or abs(seen[-8]['t'] - e['t']) > .02: bad4.append('%s: after playing again it ends at %s%s (should wait at @%.1f)' % (lab(S), lab(e), '' if e.get('gone') or e['hold'] else ', not waiting', prev['t']))
                if not e.get('gone') and (e['watch'] or e['fill'] > .01): bad4.append('%s: waiting, yet the bar shows Pause or a countdown' % lab(S))
                continue
            if not same(L, prev): bad2.append('%s -> %s (the last thing seen was %s)' % (lab(S), lab(L), lab(prev)))
            t0 = L['t']; moved = None
            for k in range(20):
                await pg.wait_for_timeout(300); s = await where()
                if s.get('gone') or s['b'] != L['b'] or abs(s['t'] - t0) > .05: moved = s; break
            if moved: bad3.append('%s -> %s, then after %.1f s: %s' % (lab(S), lab(L), (k + 1) * .3, lab(moved)))
            else:
                s = await where()
                if s['watch'] or s['fill'] > .01 or not s['hold']: bad3.append('%s -> %s: waiting, yet the bar shows Pause or a countdown' % (lab(S), lab(L)))
            if moved and moved.get('gone'): f = await open_()
        ok('rule 2: Back from every stop goes to the last thing you saw (%d stops)' % len(F), not bad2, bad2[:3])
        ok('rule 3: after Back the guide waits, at every stop (6 seconds each; no Pause, no countdown)', not bad3, bad3[:3])
        ok('rule 4: Back onto an example plays it once more from its start, then waits where it finishes', not bad4 and any(s['k'] == 'gx' for s in F), bad4[:3])

        # ---------- rule 2: the end of the part before, never its start
        for p in range(1, NP):
            await at(bi('ti', p), 0); await pg.wait_for_timeout(250); await tap('#nb'); await pg.wait_for_timeout(300); L = await where(); lastq = [i for i, x in enumerate(B) if x[0] == 'q' and x[1] == p - 1][-1]
            ok('rule 2: Back at the start of Part %d goes to the last question of Part %d, and waits' % (p + 1, p), not L.get('gone') and L['b'] == lastq and L['hold'], lab(L))
        # ---------- rule 1: an example is seen from its start
        for p in range(NP):
            gx = [i for i, x in enumerate(B) if x[0] == 'gx' and x[1] == p]
            if not gx: continue
            lp = gx[0] - 1; await at(lp, B[lp][2] - 2.2); await pg.wait_for_timeout(300); await tap('#nn'); await pg.wait_for_timeout(250); s = await where()
            if s['b'] == lp: await tap('#nn'); await pg.wait_for_timeout(250); s = await where()
            ok('rule 1: Next from the points of Part %d starts its example from the beginning' % (p + 1), s['b'] == gx[0] and s['t'] < .8 and s['play'] and not s['hold'], lab(s))
            if p == 2:
                first = second = False; t_first = None
                for k in range(60):
                    await pg.wait_for_timeout(250); s = await where()
                    if s.get('gone') or s['b'] != gx[0]: break
                    if await f.evaluate(FULL, 'One thing different'): first = True; t_first = t_first or s['t']
                    if await f.evaluate(FULL, 'Same in both'): second = True
                ok('rule 1: after that Next, Matching details shows “One thing different” and then “Same in both”', first and second, (first, second))
                ok('going forward: the example then goes on to its question by itself', not s.get('gone') and s['k'] == 'q' and s['p'] == p, lab(s))
        # ---------- rule 4 seen: Back from the Matching details question
        q3 = bi('q', 2); await at(q3, B[q3][3] + .5); await tap('#nb'); await pg.wait_for_timeout(250); s = await where(); first = second = False; order = []
        ok('rule 4: Back from the Matching details question starts the example from its beginning', s['k'] == 'gx' and s['t'] < .8, lab(s))
        for k in range(44):
            await pg.wait_for_timeout(250)
            if await f.evaluate(FULL, 'One thing different') and not first: first = True; order.append('differ')
            if await f.evaluate(FULL, 'Same in both') and not second: second = True; order.append('match')
        s = await where()
        ok('rule 4: it shows the details that differ first, then the details that match', order == ['differ', 'match'], order)
        ok('rule 4: 11 seconds later it is still on the example, finished and waiting', s['k'] == 'gx' and s['hold'] and await f.evaluate(FULL, 'Same in both'), lab(s))
        await tap('#nn'); await pg.wait_for_timeout(300); s = await where()
        ok('then Next goes to the question', s['b'] == q3 and not s['hold'], lab(s))
        # ---------- rule A and rule 5
        q1 = bi('q', 0); await at(q1, B[q1][3] + .4); await pg.wait_for_timeout(250); s = await where()
        ok('rule A: on a question with no answer Next reads Skip', s['nn'] == 'Skip' and s['skip'], s['nn'])
        o = await tap_opt(1); s = await where()
        ok('an answer shows its reply, and Next reads Next again', s['ans'] is not None and s['nn'] == 'Next' and not s['skip'], s)
        await tap('#nb'); await pg.wait_for_timeout(450); s = await where(); o2 = await f.evaluate(OPTS)
        ok('rule 5: Back from a reply goes to its question, ready to answer again', s['b'] == q1 and s['ans'] is None and len(o2) == len(o) and s['nn'] == 'Skip', (lab(s), s['ans'], len(o2)))
        await at(bi('pt', 0, 1), 1.0); await pg.wait_for_timeout(300); s = await where()
        ok('on a screen of points Next reads Next', s['nn'] == 'Next' and not s['skip'], s['nn'])
        # ---------- a question as you left it; and no moving on while it waits
        q2 = bi('q', 0, 1); await at(q2, B[q2][3] + .4); okopt = None
        for i in range(len(await f.evaluate(OPTS))):
            await at(q2, B[q2][3] + .4); await tap_opt(i)
            if await f.evaluate("(()=>{const s=PRES.state,x=PRES.B[s.b]; return s.res[x.p][x.i]==='ok'})()"): okopt = i; break
        ok('(found the right answer to the last question of Part 1)', okopt is not None)
        t0 = None
        for k in range(24):
            await pg.wait_for_timeout(250); s = await where()
            if s['b'] != q2: t0 = (k + 1) * .25; break
        ok('going forward: a right answer still moves on by itself after about 3.5 seconds', t0 is not None and 2.6 <= t0 <= 4.6 and s['p'] == 1, t0)
        await pg.wait_for_timeout(400); await tap('#nb'); await pg.wait_for_timeout(350); s = await where()
        ok('rule 2: Back from the start of Part 2 shows that question as you left it: your answer and its reply', s['b'] == q2 and s['ans'] is not None and s['ans']['o'] == okopt and s['hold'], (lab(s), s['ans']))
        await pg.wait_for_timeout(5200); s2 = await where()
        ok('rule 3: 5 seconds later it is still there (a right answer does not move on after Back)', s2['b'] == q2 and s2['ans'] is not None and s2['fill'] < .01, lab(s2))
        await tap('#nb'); await pg.wait_for_timeout(450); s = await where()
        ok('rule 5: Back again goes to the question, ready to answer again', s['b'] == q2 and s['ans'] is None, (lab(s), s['ans']))
        await tap('#nb'); await pg.wait_for_timeout(350); s = await where()
        ok('rule 2: Back again goes to the question before', s['b'] == q1 and s['hold'], lab(s))
        # ---------- Next after Back plays on; the results; the first screen
        await at(bi('pt', 0, 2), 9); await tap('#nb'); await pg.wait_for_timeout(300); a = await where()
        cur = await f.evaluate("(()=>{const e=document.querySelector('.ty i.cur'); return e?getComputedStyle(e,'::after').display:'none'})()")
        ok('rule 3: while it waits there is no typing cursor', a['hold'] and cur == 'none', cur)
        await tap('#nn'); await pg.wait_for_timeout(900); b = await where()
        ok('after Back, Next plays on as usual', a['hold'] and not b['hold'] and b['play'] and (b['b'] > a['b'] or b['t'] > a['t'] + .3), (lab(a), lab(b)))
        end = len(B) - 1; await at(end, 1, False); await tap('#nb'); await pg.wait_for_timeout(350); s = await where()
        ok('Back from the results goes to the last question, and waits', s['k'] == 'q' and s['p'] == NP - 1 and s['hold'], lab(s))
        await at(bi('pt', 0), 1.0); await pg.wait_for_timeout(200)
        for _ in range(3):
            await tap('#nb'); await pg.wait_for_timeout(450); s = await where()
            if s.get('gone'): break
        ok('Back from the first line of Part 1 leaves, to the page you came from (Contents)', s.get('gone') and s.get('page') == 'contents', s)
        ok('no script errors', not errs, errs[:2])
        await br.close()
    print('\n%d of %d passed' % (sum(R), len(R))); sys.exit(0 if all(R) else 1)
asyncio.run(main())
