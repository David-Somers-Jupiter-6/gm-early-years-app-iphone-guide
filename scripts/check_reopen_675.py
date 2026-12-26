#!/usr/bin/env python3
"""Mock-up 6.75: How to sign in opens at its first screen (How to sign in, 3 things to know) when you come to it again
after finishing it, in the same visit and after the guide has been closed. Left part-way, it still carries on.
Must fail on 6.74 (there it showed its last screen again).
usage: python3 scripts/check_reopen_675.py http://127.0.0.1:PORT/preview/mockup-6.75.html
Serve the repository over http with Range support (the videos need it)."""
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]; N = [0, 0]
def ok(c, m):
    N[1] += 1; N[0] += 1 if c else 0; print(('PASS ' if c else 'FAIL ') + m)
SCR = """()=>{var s=PRES.state,x=PRES.B[s.b], v=function(e){return !!e&&getComputedStyle(e).visibility==='visible'&&getComputedStyle(e).display!=='none'&&+getComputedStyle(e).opacity>.5};
 var pre=document.getElementById('pre'), ag=document.getElementById('ag');
 return {b:x.k+(x.p==null?'':x.p), t:+s.t.toFixed(1), play:s.play, opening:v(pre), sub:v(pre)?pre.querySelector('.hs span').textContent.trim():'', points:v(pre)?[...pre.querySelectorAll('.pr-p')].filter(e=>getComputedStyle(e).display!=='none').length:0,
  other:v(ag)?(ag.querySelector('.ag-h')||{textContent:''}).textContent.trim():'', buttons:[...document.querySelectorAll('#ag .go')].filter(v).map(e=>e.textContent.trim()),
  ticks:[...document.querySelectorAll('#ag .ag-i .dn')].filter(e=>v(ag)&&parseFloat(e.style.opacity||0)>.9).length}}"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        c = await b.new_context(viewport={'width': 375, 'height': 676}); pg = await c.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        async def fr(): return await (await pg.query_selector('#hsi-ov iframe')).content_frame()
        async def to(h, ms=3500): await pg.evaluate(f"location.hash='#{h}'"); await pg.wait_for_timeout(ms)
        saved = lambda: pg.evaluate("sessionStorage.getItem('gmey-how-to-sign-in')||localStorage.getItem('gmey-how-to-sign-in')")   # from 6.77 the place is kept for the visit only
        await pg.goto(URL + '#cover'); await pg.wait_for_timeout(900); await pg.evaluate("localStorage.clear();sessionStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(800)
        await to('s3'); f = await fr(); a = await f.evaluate(SCR)
        ok(a['b'] == 'ag' and a['opening'] and a['sub'].lower() == '3 things to know' and a['points'] == 3, f'the first time, How to sign in opens at How to sign in, 3 things to know ({a["b"]}, "{a["sub"]}")')
        # ---- left part-way: it carries on (not changed)
        await f.click('#nn'); await pg.wait_for_timeout(600); v0 = await f.evaluate("PRES.B.findIndex(x=>x.k==='vd'&&x.p===0)"); v2 = await f.evaluate("PRES.B.findIndex(x=>x.k==='vd'&&x.p===2)")
        await f.evaluate(f"PRES.go({v0},PRES.B[{v0}].d-3,null,true)"); await pg.wait_for_timeout(600); await f.evaluate(f"PRES.go({v2},PRES.VL+4,null,true)"); await pg.wait_for_timeout(800)
        await f.click('#bx'); await pg.wait_for_timeout(1500); await to('s3'); f = await fr(); a = await f.evaluate(SCR)
        ok(a['b'] == 'vd2' and a['play'] and not a['opening'], f'left part-way through step 3 and come back in the same visit: it carries on in step 3, as before ({a["b"]}, playing {a["play"]})')
        await pg.reload(); await pg.wait_for_timeout(1500); await to('contents', 800); await to('s3', 4000); f = await fr(); a = await f.evaluate(SCR)
        ok(a['b'] == 'ag' and a['other'].lower() == 'account sign in' and a['buttons'] == ['Start again', 'Carry on'], f'left part-way and the guide closed: Account sign in with Start again and Carry on, as before ({a["other"]}, {a["buttons"]})')
        # ---- finished: the opening again
        await f.click('#ag .go.cont'); await pg.wait_for_timeout(1200)
        await f.evaluate("PRES.go(PRES.B.length-2,PRES.B[PRES.B.length-2].d-.6,null,true)"); await pg.wait_for_timeout(4500); a = await f.evaluate(SCR)
        ok(a['b'].startswith('end') and a['other'] == 'That’s how to sign in', f'the last screen is reached ({a["b"]}, "{a["other"]}")')
        done0 = await pg.evaluate("sessionStorage.getItem('gmey-stages')")
        await f.click('#ag .go.sign'); await pg.wait_for_timeout(1800); here = await pg.evaluate("(document.querySelector('.screen.on')||{}).id")
        await to('s3', 1200); f = await fr(); early = await f.evaluate(SCR); await pg.wait_for_timeout(3200); a = await f.evaluate(SCR); sv = await saved()
        ok(here in ('cover', 'contents') and a['b'] == 'ag' and a['opening'] and a['sub'].lower() == '3 things to know' and not a['other'] and not a['play'],
           f'Finish, then come to How to sign in again in the same visit: it opens at How to sign in, 3 things to know, not on the last screen ({a["b"]}, "{a["sub"]}", last screen "{a["other"]}")')
        ok(early['opening'] and early['t'] < 1.6 and a['t'] > early['t'] + 2 and a['points'] == 3 and sv is None, f'its three points play again from the start, and the old place is forgotten (the opening was {early["t"]} s in, then {a["t"]} s; saved place {sv})')
        done1 = await pg.evaluate("sessionStorage.getItem('gmey-stages')")
        ok('hsi' not in (done0 or '') and 'hsi' not in (done1 or ''), f'the run-through leaves no Done tick on the troubleshooter page (from 6.78 only the troubleshooter’s every step Yes does) ({done1})')
        await f.click('#nn'); await pg.wait_for_timeout(2800 + int(1000 * await f.evaluate("PRES.sg&&PRES.sg(0)?PRES.sg(0)[0].h1:0")))      # 6.95: a step may type its first instruction before its video starts
        st = await f.evaluate("(()=>{var s=PRES.state,x=PRES.B[s.b];return x.k+x.p+' '+[...document.querySelectorAll('video')].map((v,i)=>v.paused?'':i).join('')})()")
        ok(st == 'vd0 0', f'from there Next starts step 1 and its video plays ({st})')
        # ---- finished, the guide closed and opened again
        await f.evaluate("PRES.go(PRES.B.length-2,PRES.B[PRES.B.length-2].d-.6,null,true)"); await pg.wait_for_timeout(4500); sv = await saved()
        await pg.reload(); await pg.wait_for_timeout(1500); await to('contents', 800); await to('s3', 4200); f = await fr(); a = await f.evaluate(SCR)
        ok(sv and '"end":true' in sv and a['b'] == 'ag' and a['opening'] and a['sub'].lower() == '3 things to know' and not a['other'],
           f'finished, the guide closed and opened again: it opens at How to sign in, 3 things to know ({a["b"]}, "{a["sub"]}", last screen "{a["other"]}")')
        ok(not errs, f'no script errors ({errs})'); await b.close()
    print(f'\n{N[0]} of {N[1]} passed'); sys.exit(0 if N[0] == N[1] else 1)
asyncio.run(main())
