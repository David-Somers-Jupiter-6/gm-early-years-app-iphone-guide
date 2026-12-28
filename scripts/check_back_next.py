#!/usr/bin/env python3
"""Back and Next lead where you would expect (mock-up 6.80). Walks the routes into and out of the presentations and says
where each Back, Next, Done and Finish lands. Must fail on the trial before (6.79).
usage: python3 scripts/check_back_next.py http://127.0.0.1:PORT/preview/mockup-6.80.html [WIDTHxHEIGHT]
Served over http with Range support (the videos). Chromium only: real Safari is not checked here."""
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]
W, H = (int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else '375x676').split('x'))   # David's iPhone 11 in Display Zoom
res = []
def ok(name, cond, detail=''):
    res.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name + ((' :: ' + str(detail)[:260]) if not cond else ''), flush=True)

class G:
    def __init__(s, pg): s.pg = pg
    async def fr(s, i):
        el = await s.pg.query_selector(f'#{i}-ov iframe'); return await el.content_frame() if el else None
    async def w(s, ms=1200): await s.pg.wait_for_timeout(ms)
    async def cur(s):   # [page, the presentation that is open]
        return await s.pg.evaluate("[(document.querySelector('.stage>.screen.on')||{}).id,[...document.querySelectorAll('[id$=\"-ov\"].on')].map(e=>e.id.replace('-ov','')).pop()||'']")
    async def hash(s, h, ms=3800): await s.pg.evaluate(f"location.hash='{h}'"); await s.w(ms)
    async def tap(s, sel, ms=3800): await s.pg.locator('.stage>.screen.on ' + sel).locator('visible=true').first.click(timeout=4000); await s.w(ms)
    async def inside(s, i, sel, ms=3800):
        f = await s.fr(i); await f.locator(sel).locator('visible=true').first.click(timeout=4000); await s.w(ms)
    async def back(s, ms=3400):
        c = await s.cur()
        if c[1]: await s.inside(c[1], '#nb', ms)
        else: await s.tap('nav.bnav a.nav-back', ms)
        return (await s.cur())[0]
    async def next(s, ms=3800):
        c = await s.cur()
        if c[1]: await s.inside(c[1], '#nn', ms)
        else: await s.tap('nav.bnav a.nav-next:not(.off)', ms)
        return (await s.cur())[0]
    async def hsi(s):
        h = await s.fr('hsi'); return await h.evaluate("(()=>{var b=PRES.B[PRES.state.b];return {k:b.k,p:b.p,asking:PRES.asking(),list:PRES.wh(),ts:PRES.ts()}})()")
    async def ask(s, p, ms=2600):   # to the end of step p's video: the box comes
        h = await s.fr('hsi'); v = await h.evaluate(f"PRES.B.findIndex(x=>x.k==='vd'&&x.p==={p})"); await h.evaluate(f"PRES.go({v},PRES.VL+PRES.total({p})+.05,null,true)"); await s.w(ms)
    async def row(s, p, r):   # the troubleshooter: No on step p, then its choice r
        await s.ask(p); await s.inside('hsi', ".a7[data-yn='0']", 1700); h = await s.fr('hsi'); await h.locator('a.wr7').locator('visible=true').nth(r).click(); await s.w(3600)
    async def end(s):   # the last screen of How to sign in
        h = await s.fr('hsi'); await h.evaluate("PRES.go(PRES.B.length-1,0,null,true)"); await s.w(4200)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); errs = []
        async def new():
            c = await b.new_context(viewport={'width': W, 'height': H}); pg = await c.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto(URL + '#cover'); await pg.wait_for_timeout(700); await pg.evaluate("localStorage.clear();sessionStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(900)
            g = G(pg); g.c = c; return g
        async def trouble(g):   # Troubleshooting > Sign-in troubleshooter
            await g.hash('#s4', 1500); await g.tap("a[href='#signin']", 4500)

        # ---- 1. out of a presentation and back again never brings you into it a second time ----
        g = await new(); await trouble(g); await g.inside('sig', ".hc[data-go='s3']", 4500)
        a = [await g.back(), await g.back(), await g.back()]
        ok('Troubleshooter > How to sign in: Back, Back, Back = Troubleshooter, Troubleshooting, then on back (not the Troubleshooter again)', a[:2] == ['signin', 's4'] and a[2] not in ('signin', 's3'), a); await g.c.close()
        g = await new(); await g.hash('#hv'); await g.hash('#s3', 4500)
        a = [await g.back(), await g.back()]
        ok('Find your team > How to sign in: Back, Back = Find your team, then on back (not How to sign in again)', a[0] == 'hv' and a[1] not in ('s3', 'hv'), a); await g.c.close()
        g = await new(); await g.hash('#s4', 1500); await g.tap("a[href='#s4-set']"); await g.tap("a[href='#inst']", 4500)
        a = [await g.back(), await g.back()]
        ok('Getting set up > Install the App: Back, Back = Getting set up, Troubleshooting', a == ['s4-set', 's4'], a); await g.c.close()
        g = await new(); await g.hash('#s4', 1500); await g.tap("a[href='#s4-nhs']"); await g.tap("a[href='#step-a']", 4500)
        a = [await g.back(), await g.back()]
        ok('NHS login problems > Check your NHS login: Back, Back = the list, Troubleshooting', a == ['s4-nhs', 's4'], a); await g.c.close()
        g = await new(); await g.hash('#contents', 1500); await g.tap("a[href='#s5']", 4500); await g.inside('sup', ".hc[data-go='s5-2'],.mnb[data-go='s5-2']", 4500)   # .mnb: Support Contacts in mock-ups 6.88 and 6.89
        a = [await g.back(), await g.back()]
        ok('Support Contacts > NHS login Support: Back, Back = Support Contacts, then on back (not NHS login Support again)', a[0] == 's5' and a[1] not in ('s5-2', 's5'), a); await g.c.close()

        # ---- 2. Back on How to sign in's first screen = the page you really came from ----
        g = await new(); await g.hash('#contents', 1500); await g.tap("a[href='#s3']", 4500)
        a = await g.back(); ok('Contents > How to sign in > Back = Contents', a == 'contents', a); await g.c.close()

        # ---- 3. the troubleshooter's side trips come back to the step ----
        g = await new(); await trouble(g); await g.inside('sig', ".hc[data-go='s3']", 4500)
        await g.row(1, 1); c = await g.cur(); await g.tap("a[href='#step-a']", 4500)
        a = [await g.back(), await g.back()]; st = await g.hsi() if a[1] == 's3' else {}
        ok('step 2 No > NHS login problems > Check your NHS login: Back, Back = the list, then step 2’s question', c[0] == 's4-nhs' and a == ['s4-nhs', 's3'] and st.get('p') == 1 and st.get('asking') is True, [c, a, st])
        if (await g.cur())[0] != 's3': await g.hash('#s3', 4500)
        await g.row(0, 0); c = await g.cur(); a = await g.next(); d = await g.tap('nav.bnav a.nav-done'); e = await g.cur(); st = await g.hsi() if e[0] == 's3' else {}
        ok('step 1 No > No Activation Link > Next > Done = step 1’s question', c[0] == 's4-activation' and a == 's4-activation-2' and e[0] == 's3' and st.get('p') == 0 and st.get('asking') is True, [c, a, e, st])
        await g.row(4, 1); await g.tap("a[href='#s4-help']"); a = await g.back(); e = await g.back(); st = await g.hsi() if e == 's3' else {}
        ok('step 5 No > Details don’t match > Get help: Back, Back = Details don’t match, then step 5’s question', a == 's4-problems' and e == 's3' and st.get('p') == 4 and st.get('asking') is True, [a, e, st])
        await g.row(2, 3); c = await g.cur(); e = await g.back(); st = await g.hsi() if e == 's3' else {}
        ok('step 3 No > None of these > NHS login Support > Back = step 3’s question', c[0] == 's5-2' and e == 's3' and st.get('p') == 2 and st.get('asking') is True, [c, e, st]); await g.c.close()

        # ---- 4. Before you sign in, opened from the Troubleshooter ----
        g = await new(); await trouble(g); await g.inside('sig', ".hc[data-go='bys']", 4500)
        f = await g.fr('bys'); await f.evaluate("PRES.go(PRES.B.length-1,0)"); await g.w(3200)
        a = [await g.next(), await g.back(), await g.back()]
        ok('Before you sign in’s end: Next = the Troubleshooter; then Back = Troubleshooting, and Back again does not return to it', a[:2] == ['signin', 's4'] and a[2] not in ('signin', 'bys'), a); await g.c.close()

        # ---- 5. the end of a run-through ----
        g = await new(); await g.hash('#contents', 1500); await g.tap("a[href='#s3']", 4500); await g.end(); a = await g.next()
        ok('run-through opened from Contents: Next at the end = Contents', a == 'contents', a); await g.c.close()
        g = await new(); await g.hash('#hv'); await g.hash('#s3', 4500); await g.end(); a = await g.next()
        ok('run-through on the main route (from Find your team): Next at the end = the cover', a == 'cover', a); await g.c.close()
        g = await new(); await g.hash('#intro', 4500); f = await g.fr('wel'); await f.evaluate("PRES.show?0:0")
        try:
            n = await f.evaluate("PRES.parts?PRES.parts.length:4"); await f.evaluate("PRES.show((PRES.titles?PRES.titles().indexOf('How can we help?'):3),0,0)"); await g.w(2500); await g.inside('wel', ".hc[data-go='s3'],.mnb[data-go='s3']", 4500)   # .mnb: the menu of mock-ups 6.85 to 6.87
            c = await g.cur(); await g.end(); a = await g.cur(); await g.next(); e = await g.cur(); q = await f.evaluate("PRES.asking()") if e[1] == 'wel' else None
            ok('run-through opened from How can we help?: Next at the end = that question again', c[0] == 's3' and e[0] in ('intro', 'how') and e[1] == 'wel' and q is True, [c, e, q])
        except Exception as x: ok('run-through opened from How can we help?: Next at the end = that question again', False, str(x)[:200])
        await g.c.close()

        # ---- 6. the end of a troubleshooter run ----
        g = await new(); await trouble(g); await g.inside('sig', ".hc[data-go='s3']", 4500)
        for i in range(7): await g.ask(i); await g.inside('hsi', ".a7[data-yn='1']", 1800)
        await g.w(4200); h = await g.fr('hsi'); fin = await h.evaluate("(document.querySelector('.ag-e.e1 .go.sign')||{}).textContent")
        a = await g.next(); sg = await g.fr('sig'); s = await sg.evaluate("({done:!!document.querySelector('.hc.rd[data-go=\"s3\"].st-done'),nn:document.querySelector('#nn span').textContent})") if a == 'signin' else {}
        ok('every step Yes: Next at the end = the Troubleshooter page, with How to sign in ticked Done', a == 'signin' and s.get('done') is True, [fin, a, s])
        ok('there, Next reads Finish', s.get('nn') == 'Finish', s)
        e = await g.next() if a == 'signin' else ''
        ok('and Finish = Troubleshooting, where you chose it (the cover until 6.90; not Before you sign in again)', e in ('s4', 'cover'), e); await g.c.close()
        g = await new(); await trouble(g); await g.inside('sig', ".hc[data-go='s3']", 4500)
        for i in range(7):
            await g.ask(i)
            if i == 2: await g.inside('hsi', ".a7[data-yn='0']", 1500); await g.inside('hsi', '#nn', 2500)
            else: await g.inside('hsi', ".a7[data-yn='1']", 1800)
        await g.w(4200); h = await g.fr('hsi'); lab = (await h.evaluate("(document.querySelector('.ag-e.e1 .go.sign')||{}).textContent") or '').strip()
        a = await g.next(2600); st = await g.hsi() if a == 's3' else {}
        ok('step 3 answered No: Next at the end = step 3’s What happened? list (not the Troubleshooting menu)', a == 's3' and st.get('k') == 'vd' and st.get('p') == 2 and st.get('list') == 2, [lab, a, st])
        await g.inside('hsi', '#nb', 1500); await g.end(); await g.inside('hsi', '.ag-e.e1 .go.sign', 2600); c = await g.cur(); st = await g.hsi() if c[0] == 's3' else {}
        ok('and so does the large Get help', lab == 'Get help' and c[0] == 's3' and st.get('p') == 2 and st.get('list') == 2, [lab, c, st]); await g.c.close()

        ok('no script errors', not errs, errs[:3])
        await b.close()
    bad = [n for n, c in res if not c]; print(f'\n{len(res) - len(bad)} of {len(res)} passed at {W}x{H}'); sys.exit(1 if bad else 0)
asyncio.run(main())
