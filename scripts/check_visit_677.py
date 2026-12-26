#!/usr/bin/env python3
"""Mock-up 6.77: How to sign in remembers where you were for this visit only.
Same visit: leave part-way and come back, and it carries on. A new visit (a new tab or the guide opened again later,
which shares what is kept on the iPhone but not what is kept for the visit): it opens at How to sign in, 3 things to
know. A place saved on the iPhone by an earlier version is removed. Must fail on 6.76.
usage: python3 scripts/check_visit_677.py http://127.0.0.1:PORT/preview/mockup-6.77.html
Serve the repository over http with Range support (the videos need it)."""
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]; N = [0, 0]
def ok(c, m):
    N[1] += 1; N[0] += 1 if c else 0; print(('PASS ' if c else 'FAIL ') + m)
SCR = """()=>{var s=PRES.state,x=PRES.B[s.b], v=function(e){return !!e&&getComputedStyle(e).visibility==='visible'&&getComputedStyle(e).display!=='none'&&+getComputedStyle(e).opacity>.5};
 var pre=document.getElementById('pre'), ag=document.getElementById('ag');
 return {b:x.k+(x.p==null?'':x.p), play:s.play, opening:v(pre), sub:v(pre)?pre.querySelector('.hs span').textContent.trim():'',
  other:v(ag)?(ag.querySelector('.ag-h')||{textContent:''}).textContent.trim():'', buttons:[...document.querySelectorAll('#ag .go')].filter(v).map(e=>e.textContent.trim())}}"""
KEY = 'gmey-how-to-sign-in'
OLDPLACE = '{"b":6,"res":[["ok"],["ok"],[null],[null],[null],[null],[null]],"v":3,"p":2,"end":false}'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        c = await b.new_context(viewport={'width': 375, 'height': 676}); pg = await c.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        async def fr(page): return await (await page.query_selector('#hsi-ov iframe')).content_frame()
        async def to(page, h, ms=3500): await page.evaluate(f"location.hash='#{h}'"); await page.wait_for_timeout(ms)
        kept = lambda page: page.evaluate(f"[localStorage.getItem('{KEY}'), sessionStorage.getItem('{KEY}')]")
        await pg.goto(URL + '#cover'); await pg.wait_for_timeout(900); await pg.evaluate("localStorage.clear();sessionStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(800)
        await to(pg, 's3'); f = await fr(pg); a = await f.evaluate(SCR)
        ok(a['b'] == 'ag' and a['opening'] and a['sub'].lower() == '3 things to know', f'the first time, How to sign in opens at How to sign in, 3 things to know ({a["b"]}, "{a["sub"]}")')
        # ---- part-way, the same visit
        await f.click('#nn'); await pg.wait_for_timeout(600); v0 = await f.evaluate("PRES.B.findIndex(x=>x.k==='vd'&&x.p===0)"); v2 = await f.evaluate("PRES.B.findIndex(x=>x.k==='vd'&&x.p===2)")
        await f.evaluate(f"PRES.go({v0},PRES.B[{v0}].d-3,null,true)"); await pg.wait_for_timeout(600); await f.evaluate(f"PRES.go({v2},PRES.VL+4,null,true)"); await pg.wait_for_timeout(800); k = await kept(pg)
        ok(k[0] is None and k[1] and '"p":2' in k[1], f'the place (step 3) is kept for this visit, not on the iPhone (on the iPhone: {k[0]}; for this visit: {k[1] and k[1][:60]})')
        await f.click('#bx'); await pg.wait_for_timeout(1500); await to(pg, 's3'); f = await fr(pg); a = await f.evaluate(SCR)
        ok(a['b'] == 'vd2' and a['play'] and not a['opening'], f'left part-way through step 3 and come back in the same visit: it carries on in step 3, as before ({a["b"]}, playing {a["play"]})')
        await pg.reload(); await pg.wait_for_timeout(1500); await to(pg, 'contents', 800); await to(pg, 's3', 4000); f = await fr(pg); a = await f.evaluate(SCR)
        ok(a['b'] == 'ag' and a['other'].lower() == 'account sign in' and a['buttons'] == ['Start again', 'Carry on'], f'the page loaded again in the same visit: Account sign in with Start again and Carry on, as before ({a["other"]}, {a["buttons"]})')
        # ---- a new visit: what is kept on the iPhone is shared, what is kept for a visit is not
        p2 = await c.new_page(); p2.on('pageerror', lambda e: errs.append(str(e)))
        await p2.goto(URL + '#cover'); await p2.wait_for_timeout(1200); await to(p2, 's3', 4000); f2 = await fr(p2); a = await f2.evaluate(SCR); k = await kept(p2)
        ok(a['b'] == 'ag' and a['opening'] and a['sub'].lower() == '3 things to know' and not a['other'] and k == [None, None],
           f'a new visit, after leaving part-way: it opens at How to sign in, 3 things to know; there is no Start again / Carry on screen ({a["b"]}, "{a["sub"]}", other screen "{a["other"]}", kept {k})')
        await f2.click('#nn'); await p2.wait_for_timeout(2800 + int(1000 * await f2.evaluate("PRES.sg&&PRES.sg(0)?PRES.sg(0)[0].h1:0")))      # 6.95: a step may type its first instruction before its video starts
        st = await f2.evaluate("(()=>{var s=PRES.state,x=PRES.B[s.b];return x.k+x.p+' '+[...document.querySelectorAll('video')].map((v,i)=>v.paused?'':i).join('')})()")
        ok(st == 'vd0 0', f'from there Next starts step 1 and its video plays ({st})'); await p2.close()
        # ---- a place saved on the iPhone by an earlier version is removed, and not used
        c3 = await b.new_context(viewport={'width': 375, 'height': 676}); p3 = await c3.new_page(); p3.on('pageerror', lambda e: errs.append(str(e)))
        await p3.goto(URL + '#cover'); await p3.wait_for_timeout(900); await p3.evaluate(f"localStorage.setItem('{KEY}', '{OLDPLACE}')"); await p3.reload(); await p3.wait_for_timeout(1200)
        await to(p3, 's3', 4000); f3 = await fr(p3); a = await f3.evaluate(SCR); k = await kept(p3)
        ok(a['b'] == 'ag' and a['opening'] and a['sub'].lower() == '3 things to know' and k[0] is None, f'a place kept on the iPhone by an earlier version is not used, and is removed ({a["b"]}, "{a["sub"]}", on the iPhone now: {k[0]})'); await c3.close()
        # ---- Settings, Clear my answers, also clears this visit's place
        await f.click('#ag .go.cont'); await pg.wait_for_timeout(1500); k0 = await kept(pg); await f.click('#bx'); await pg.wait_for_timeout(1200)
        await to(pg, 'settings', 1200); await pg.click('#set-clear'); await pg.wait_for_timeout(900); k1 = await kept(pg)
        await to(pg, 's3', 4000); f = await fr(pg); a = await f.evaluate(SCR)
        ok(k0[1] and k1 == [None, None] and a['b'] == 'ag' and a['opening'], f'Settings, Clear my answers: this visit\'s place is cleared and How to sign in opens at its first screen (before {k0[1] and k0[1][:40]}, after {k1}, {a["b"]})')
        # ---- finished: the opening again (6.75), and the Done tick is kept
        await f.click('#nn'); await pg.wait_for_timeout(600); await f.evaluate("PRES.go(PRES.B.length-2,PRES.B[PRES.B.length-2].d-.6,null,true)"); await pg.wait_for_timeout(4500)
        await f.click('#ag .go.sign'); await pg.wait_for_timeout(1800); await to(pg, 's3', 4200); f = await fr(pg); a = await f.evaluate(SCR); done = await pg.evaluate("sessionStorage.getItem('gmey-stages')")
        ok(a['b'] == 'ag' and a['opening'] and not a['other'] and 'hsi' not in (done or ''), f'finished, then come to it again: the first screen; the run-through leaves no Done tick on the troubleshooter page (from 6.78) ({a["b"]}, {done})')
        ok(not errs, f'no script errors ({errs})'); await b.close()
    print(f'\n{N[0]} of {N[1]} passed'); sys.exit(0 if N[0] == N[1] else 1)
asyncio.run(main())
