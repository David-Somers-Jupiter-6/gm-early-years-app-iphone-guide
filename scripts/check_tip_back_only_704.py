#!/usr/bin/env python3
"""7.04: A handy tip (from See examples) is a side step: Back only, no Next, and it waits. usage: check_tip_back_only_704.py URL [SHOTDIR]   (must fail on 7.03)"""
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]; SHOT = sys.argv[2] if len(sys.argv) > 2 else None
RES = []
def ok(name, cond, detail=''):
    RES.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name + ('' if cond else '   ' + str(detail)[:300]), flush=True)
ST = """()=>{const v=e=>{const c=getComputedStyle(e), r=e.getBoundingClientRect(); return c.visibility!=='hidden'&&c.display!=='none'&&r.width>0};
  const nn=document.getElementById('nn'), nb=document.getElementById('nb'), np=document.getElementById('np'), tp=document.getElementById('tp').getBoundingClientRect();
  const r=e=>{const b=e.getBoundingClientRect(); return [Math.round(b.left),Math.round(b.top),Math.round(b.width),Math.round(b.height)]};
  let low=0; document.querySelectorAll('.scr.on .ty').forEach(e=>{low=Math.max(low,e.getBoundingClientRect().bottom)});
  return {side:PRES.side(), at:PRES.at(), pt:PRES.point(), next:v(nn), back:v(nb), pause:v(np)&&document.getElementById('tp').classList.contains('watch'), nb:r(nb), nnr:r(nn), spare:Math.round(tp.top-low),
    title:(document.querySelector('.hh')||{}).textContent, sideways:document.documentElement.scrollWidth-innerWidth, small:[...document.querySelectorAll('.scr.on .ty')].filter(e=>parseFloat(getComputedStyle(e).fontSize)<16.99).length}}"""
async def op(b, w, h, look='pro'):
    ctx = await b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2)
    await ctx.add_init_script("try{ if(!sessionStorage.getItem('t9')){ sessionStorage.setItem('t9','1'); localStorage.setItem('gmey-skin','%s'); } }catch(e){}" % look)
    pg = await ctx.new_page(); pg.errs = []; pg.on('pageerror', lambda e: pg.errs.append(str(e)[:160]))
    await pg.goto(URL + '#cover'); await pg.wait_for_timeout(400); await pg.evaluate("location.hash='#intro'"); f = None
    for _ in range(150):
        el = await pg.query_selector('#wel-ov iframe')
        if el:
            f = await el.content_frame()
            try:
                if f and await f.evaluate('typeof PRES!=="undefined"'): break
            except Exception: pass
            f = None
        await pg.wait_for_timeout(100)
    for _ in range(300):                                    # the Welcome typed: See examples is shown
        if await f.evaluate("!!document.querySelector('.scr.on li.sh .exb')||PRES.point()==='end'"): break
        await pg.wait_for_timeout(100)
    await pg.wait_for_timeout(300); return ctx, pg, f
async def tip(pg, f):
    await f.click('.scr.on .exb')
    for _ in range(80):
        if await f.evaluate("PRES.side()&&PRES.at()!=='title'"): return
        await pg.wait_for_timeout(100)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for w, h in ((375, 676), (375, 548), (414, 715), (440, 896)):
            T = '%dx%d: ' % (w, h); ctx, pg, f = await op(b, w, h)
            s0 = await f.evaluate(ST); await f.click('.scr.on .exb'); await pg.wait_for_timeout(250); s1 = await f.evaluate(ST)
            ok(T + 'the Welcome has Back and Next; from the tip’s title card on there is no Next, and Back has not moved', s0['next'] and s0['back'] and not s1['next'] and s1['back'] and s1['nb'] == s0['nb'], (s0, s1))
            for _ in range(80):
                if await f.evaluate("PRES.side()&&PRES.at()!=='title'"): break
                await pg.wait_for_timeout(100)
            await pg.wait_for_timeout(700); s2 = await f.evaluate(ST)
            ok(T + 'while the tip is typed: Back and Pause, no Next; Next’s place is kept empty', s2['side'] and s2['back'] and s2['pause'] and not s2['next'] and s2['nnr'] == s0['nnr'], s2)
            await f.evaluate("document.getElementById('nn').click()"); await pg.wait_for_timeout(500); s3 = await f.evaluate(ST)
            ok(T + 'a press where Next was does nothing', s3['side'] and s3['at'] == s2['at'], s3)
            for _ in range(400):
                if await f.evaluate("PRES.point()==='end'||!PRES.side()"): break
                await pg.wait_for_timeout(100)
            await pg.wait_for_timeout(6500); s4 = await f.evaluate(ST)
            ok(T + 'typed to its end, the tip waits: still there 6 s later, with Back only (no Next, no Pause)', s4['side'] and s4['back'] and not s4['next'] and not s4['pause'] and s4['title'] and 'tip' in s4['title'].lower(), s4)
            ok(T + 'the tip fits above the bar, nothing sideways, nothing under 17 px', s4['spare'] > 0 and s4['sideways'] <= 0 and not s4['small'], s4)
            if SHOT and (w, h) in ((375, 676), (375, 548)): await f.evaluate("document.activeElement&&document.activeElement.blur()"); await pg.screenshot(path='%s/tip-%dx%d.png' % (SHOT, w, h))
            await f.click('#nb')
            for _ in range(60):
                if await f.evaluate("!PRES.side()&&PRES.at()!=='title'"): break
                await pg.wait_for_timeout(100)
            await pg.wait_for_timeout(600); s5 = await f.evaluate(ST)
            ok(T + 'Back returns to the Welcome, with its Next again', not s5['side'] and s5['at'] == 0 and s5['next'] and s5['back'] and s5['nb'] == s0['nb'], s5)
            await tip(pg, f); await pg.wait_for_timeout(900); await f.click('#nb'); await pg.wait_for_timeout(1500); s6 = await f.evaluate(ST)
            ok(T + 'opened again and left with Back while it is being typed: straight back to the Welcome', not s6['side'] and s6['at'] == 0 and s6['next'], s6)
            ok(T + 'no script errors', not pg.errs, pg.errs[:2]); await ctx.close()
        ctx, pg, f = await op(b, 375, 676, 'calm'); await tip(pg, f); await pg.wait_for_timeout(600); s = await f.evaluate(ST)
        await f.click('#nn'); await pg.wait_for_timeout(1800); t = await f.evaluate("({side:PRES.side(),at:PRES.at(),titles:PRES.titles()})")
        ok('Calm is not changed: its tip has Next, which goes on to Using this guide', s['next'] and not t['side'] and (t['at'] == 'title' or t['titles'][t['at']] == 'Using this guide'), (s, t))
        await ctx.close(); await b.close()
    n = sum(1 for r in RES if r[1]); print('\n%d of %d passed' % (n, len(RES))); sys.exit(0 if n == len(RES) else 1)
asyncio.run(main())
