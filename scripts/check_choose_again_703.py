#!/usr/bin/env python3
"""7.03: a choice you have come back from can be chosen again, however the guide is opened.

David, 29 Dec 2026: on How can we help?, choose Your Health Visiting team, go Back, choose it again: nothing happens;
another choice still works; come back from that and it is dead too. It happened where the page address cannot be
rewritten (the guide opened as a file from the chat); see scripts/make703.py.

The check taps for real, three ways of opening the guide:
  web     as on the website: the address can be rewritten
  file    a viewer that cannot rewrite the address (history.replaceState refuses), as when the guide is opened as a file
  stale   the address is made to name a page that is not showing, then that page is chosen
usage: python3 scripts/check_choose_again_703.py URL       (must fail on 7.02)"""
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]
RES = []
def ok(name, cond, detail=''):
    RES.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name + ('' if cond else '   ' + str(detail)[:300]), flush=True)

NOSTATE = "try{ History.prototype.replaceState=function(){ throw new DOMException('Blocked attempt to use history.replaceState()','SecurityError'); }; }catch(e){}"
STATE = """()=>({hash:location.hash, page:(document.querySelector('.stage>.screen.on')||{}).id||'', trail:window.__trail?__trail().join('>'):'',
  ov:[...document.querySelectorAll('[id$="-ov"].on')].map(o=>o.id).join(','), hc:window.__hc||0})"""
CHOICES = [('s5-hv', 'Your Health Visiting team', 'hvt'), ('s3', 'How to sign in', 'hsi'), ('s4', 'Troubleshooting', None), ('search', 'Search', None)]


async def frame(pg, ov, tries=80):
    for _ in range(tries):
        el = await pg.query_selector('#%s-ov.on iframe' % ov)
        if el:
            f = await el.content_frame()
            try:
                if f and await f.evaluate('typeof PRES!=="undefined"'): return f
            except Exception: pass
        await pg.wait_for_timeout(100)
    return None


async def page_is(pg, pid, tries=45):
    for _ in range(tries):
        s = await pg.evaluate(STATE)
        if s['page'] == pid: return s
        await pg.wait_for_timeout(100)
    return await pg.evaluate(STATE)


async def question(pg):
    """the Welcome, waiting on How can we help?"""
    w = await frame(pg, 'wel')
    if not w: return None
    for _ in range(80):
        try:
            if await w.evaluate("PRES.asking&&PRES.asking()&&!document.querySelector('.scr.on .mnb.sel')"): break
        except Exception: pass
        await pg.wait_for_timeout(100)
    await pg.wait_for_timeout(650); return w


async def back_from(pg, pid, ov):
    if ov:
        f = await frame(pg, ov)
        if not f: return False
        await pg.wait_for_timeout(500); await f.click('#nb')
    else:
        await pg.click('#%s .bnav .nav-back' % pid)
    return True


async def start(b, mode, route):
    ctx = await b.new_context(viewport={'width': 375, 'height': 676}, has_touch=True, is_mobile=True)
    await ctx.add_init_script("try{ if(!sessionStorage.getItem('t9')){ sessionStorage.setItem('t9','1'); localStorage.setItem('gmey-skin','pro'); } }catch(e){}")
    await ctx.add_init_script("addEventListener('hashchange',function(){ window.__hc=(window.__hc||0)+1; });")
    if mode == 'file': await ctx.add_init_script(NOSTATE)
    pg = await ctx.new_page(); pg.errs = []; pg.on('pageerror', lambda e: pg.errs.append(str(e)[:200]))
    await pg.goto(URL + '#cover'); await pg.wait_for_timeout(700)
    await pg.click('#cover .bnav a[href="#intro"]') if await pg.query_selector('#cover .bnav a[href="#intro"]') else await pg.evaluate("location.hash='#intro'")
    w = await frame(pg, 'wel'); await pg.wait_for_timeout(1500)
    if route == 'skip': await w.click('.scr.on .skb')
    else:
        for _ in range(60):
            if await w.evaluate("PRES.asking&&PRES.asking()"): break
            await w.click('#nn'); await pg.wait_for_timeout(350)
    return ctx, pg


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for mode, route, what in (('web', 'skip', 'as on the website'), ('file', 'skip', 'opened as a file (the address cannot be rewritten)'), ('file', 'next', 'opened as a file, reaching How can we help? with Next')):
            ctx, pg = await start(b, mode, route)
            w = await question(pg); s0 = await pg.evaluate(STATE)
            ok('%s: the Welcome reaches How can we help?' % what, bool(w) and s0['page'] == 'intro' and s0['ov'] == 'wel-ov', s0)
            bad, addr, lit, hcs = [], [], [], []
            for pid, name, ov in CHOICES:
                for time in (1, 2, 3):
                    w = await question(pg)
                    if not w: bad.append((name, time, 'the Welcome is not showing', await pg.evaluate(STATE))); break
                    lit.append(await w.evaluate("document.querySelectorAll('.scr.on .mnb.sel').length"))
                    h0 = (await pg.evaluate(STATE))['hc']
                    await (await w.query_selector('.scr.on .mnb[data-go="%s"]' % pid)).tap()
                    s = await page_is(pg, pid)
                    if s['page'] != pid: bad.append((name, 'time %d' % time, 'nothing happened', s)); break
                    if ov and not await frame(pg, ov, 60): bad.append((name, 'time %d' % time, 'its presentation did not open', s))
                    if s['hash'] != '#' + pid: addr.append((name, time, s['hash']))
                    hcs.append(s['hc'] - h0)
                    await back_from(pg, pid, ov); s = await page_is(pg, 'intro')
                    if s['page'] != 'intro' or s['ov'] != 'wel-ov': bad.append((name, 'time %d' % time, 'Back did not return to How can we help?', s)); break
                    if s['hash'] != '#intro': addr.append((name, time, 'after Back', s['hash']))
                    if s['trail'] != 'cover>intro': bad.append((name, time, 'the way back is', s['trail']))
            ok('%s: each of the four choices opens three times running, with Back in between' % what, not bad, bad[:3])
            ok('%s: after every move the address names the page that is showing' % what, not addr, addr[:4])
            ok('%s: no choice is left looking chosen when you come back' % what, not any(lit), lit)
            if mode == 'web':
                ok('as on the website: a choice still goes by its address, once (what listens for the address hears it as before)', all(h == 1 for h in hcs), hcs)
            ok('%s: no script errors' % what, not pg.errs, pg.errs[:2])
            await ctx.close()

        # ---- the address names a page that is not showing: choosing that page still opens it
        ctx, pg = await start(b, 'web', 'skip'); bad = []
        for pid, name, ov in CHOICES[:3]:
            w = await question(pg)
            await pg.evaluate("p=>history.replaceState(null,'','#'+p)", pid); await pg.wait_for_timeout(150)
            s = await pg.evaluate(STATE)
            if s['page'] != 'intro' or s['hash'] != '#' + pid: bad.append((name, 'could not set the test up', s)); continue
            await (await w.query_selector('.scr.on .mnb[data-go="%s"]' % pid)).tap(); s = await page_is(pg, pid)
            if s['page'] != pid: bad.append((name, 'nothing happened', s)); continue
            if ov and not await frame(pg, ov, 60): bad.append((name, 'its presentation did not open', s))
            await back_from(pg, pid, ov); s = await page_is(pg, 'intro')
            if s['page'] != 'intro': bad.append((name, 'Back', s))
        ok('the address already names the page chosen, but the page is not showing: the choice still opens it (all three)', not bad, bad[:3])
        await ctx.close()

        # ---- other moves a presentation asks the guide to make, opened as a file
        ctx, pg = await start(b, 'file', 'skip'); bad = []
        for time in (1, 2):                                             # Contents, from inside the Welcome
            w = await question(pg); await w.click('#bx'); s = await page_is(pg, 'contents')
            if s['page'] != 'contents' or s['hash'] != '#contents': bad.append(('Contents from the Welcome', time, s)); break
            await pg.click('#contents .bnav .nav-back'); s = await page_is(pg, 'intro')
            if s['page'] != 'intro' or s['hash'] != '#intro': bad.append(('Back from Contents', time, s)); break
        ok('opened as a file: Contents opens from inside the Welcome, twice, and Back returns to it', not bad, bad[:2])
        bad = []
        await pg.evaluate("location.hash='#s4'"); await page_is(pg, 's4'); await pg.wait_for_timeout(700)     # (the guide ignores a second tap within 0.45 s of the last)
        await pg.click('#s4 a[href="#signin"]'); await page_is(pg, 'signin')
        for pid, ov in (('s3', 'hsi'), ('bys', 'bys')):                 # the troubleshooter's two stages
            for time in (1, 2):
                g = await frame(pg, 'sig')
                if not g: bad.append((pid, time, 'the troubleshooter is not showing', await pg.evaluate(STATE))); break
                await pg.wait_for_timeout(900); c = await g.query_selector('.scr.on [data-go="%s"]' % pid)
                if not c: bad.append((pid, time, 'no such choice')); break
                await c.tap(); s = await page_is(pg, pid)
                if s['page'] != pid or s['hash'] != '#' + pid: bad.append((pid, 'time %d' % time, 'nothing happened', s)); break
                f = await frame(pg, ov, 60)
                if not f: bad.append((pid, time, 'its presentation did not open', s)); break
                await pg.wait_for_timeout(900); await f.click('#nb'); s = await page_is(pg, 'signin')
                if s['page'] != 'signin' or s['hash'] != '#signin': bad.append((pid, 'time %d' % time, 'Back', s)); break
        ok('opened as a file: the troubleshooter’s two stages each open twice running, with Back in between', not bad, bad[:3])
        ok('opened as a file, the other moves: no script errors', not pg.errs, pg.errs[:2])
        await ctx.close(); await b.close()
    n = sum(1 for r in RES if r[1]); print('\n%d of %d passed' % (n, len(RES))); sys.exit(0 if n == len(RES) else 1)
asyncio.run(main())
