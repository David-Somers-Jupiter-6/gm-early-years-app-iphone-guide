# From 6.06: Help with the App (page s4-gm) as a presentation. Walks the ways in and out, in both looks:
# Troubleshooting -> Help with the App; the choices and answers; Getting set up -> Install the App / Add to Home Screen and back;
# an answer's Health Visiting team tile and back; Done -> Troubleshooting.
# usage: python3 scripts/check_app_help.py http://127.0.0.1:PORT/preview/mockup-X.XX.html (served over http)
import asyncio, sys
from playwright.async_api import async_playwright
U=sys.argv[1]; res=[]
def ok(c,m): res.append(bool(c)); print(('PASS ' if c else 'FAIL ')+m)
async def frame(pg,title):
    for f in pg.frames:
        if f.url=='about:srcdoc':
            try:
                if title in await f.evaluate('document.title') and await f.evaluate('!!(window.frameElement&&window.frameElement.offsetParent!==null)'): return f
            except Exception: pass
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for skin in ('','pro'):
            L=skin or 'dark'
            c=await b.new_context(viewport={'width':390,'height':664})
            await c.add_init_script("try{localStorage.setItem('gmey-skin','%s')}catch(e){}"%skin)
            pg=await c.new_page(); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e))); await pg.route('**/*google*/**',lambda r:r.abort())
            h=lambda: pg.evaluate('location.hash')
            await pg.goto(U+'#s4'); await pg.wait_for_timeout(1800)
            t=await frame(pg,'Troubleshooting'); await t.click('.scr.on .hc[data-go="s4-gm"]'); await pg.wait_for_timeout(1800)
            ok(await h()=='#s4-gm', f'{L}: Troubleshooting -> Help with the App ({await h()})')
            f=await frame(pg,'Help with the App'); ok(f is not None, f'{L}: the presentation is open')
            ok(await pg.evaluate("getComputedStyle(document.getElementById('s4-gm')).visibility")=='hidden', f'{L}: the old list page is hidden')
            for _ in range(12):   # Next until the question (Next can be hidden for a moment while a part's title shows)
                if await f.evaluate('PRES.asking()'): break
                if await f.is_visible('#nn'): await f.click('#nn')
                await pg.wait_for_timeout(600)
            ok(await f.evaluate('PRES.asking()') and await f.evaluate('PRES.q()')=='main', f'{L}: Next reaches What’s happening?')
            n=await f.evaluate("[document.querySelectorAll('.scr.on .hc').length, [...document.querySelectorAll('.scr.on .su-t')].map(x=>x.getAttribute('data-go'))]")
            ok(n==[3,['inst','a2hs']], f'{L}: three problems, and Getting set up with Install the App and Add to Home Screen ({n})')
            await f.click('.scr.on .hc[data-q="holder"]'); await pg.wait_for_timeout(800)
            ok(await f.evaluate('PRES.q()')=='holder' and await f.evaluate("document.querySelectorAll('.scr.on .hc').length")==3 and await f.evaluate("getComputedStyle(document.querySelector('.scr.on .su')).display")=='none', f'{L}: the account holder: three more, no set-up row')
            await f.click('.scr.on .hc[data-a="partner"]'); await pg.wait_for_timeout(1200)
            ok(await f.evaluate('PRES.answering()') and await f.evaluate('PRES.a()')=='partner', f'{L}: an answer is shown')
            await f.click('.scr.on .tile[data-go="s5-hv"]'); await pg.wait_for_timeout(1800)
            ok(await h()=='#s5-hv', f'{L}: the answer’s team tile -> Your Health Visiting team ({await h()})')
            hv=await frame(pg,'Health Visiting'); await hv.click('#nb'); await pg.wait_for_timeout(1800)
            ok(await h()=='#s4-gm', f'{L}: back to Help with the App ({await h()})')
            f=await frame(pg,'Help with the App'); st=[await f.evaluate('PRES.answering()'), await f.evaluate('PRES.asking()')]
            ok(st[0] or st[1], f'{L}: it opens where you were (answering {st[0]}, asking {st[1]})')
            # Getting set up
            for _ in range(4):   # Back, as a carer would: the answer -> the account holder -> What's happening?
                if await f.evaluate('PRES.asking()') and await f.evaluate('PRES.q()')=='main': break
                await f.click('#nb'); await pg.wait_for_timeout(700)
            ok(await f.evaluate('PRES.asking()') and await f.evaluate('PRES.q()')=='main', f'{L}: Back goes back a question at a time to What’s happening?')
            await f.click('.scr.on .su-t[data-go="a2hs"]'); await pg.wait_for_timeout(1500)
            ok(await h()=='#a2hs', f'{L}: Add to Home Screen opens ({await h()})')
            await pg.click('#a2hs .nav-done'); await pg.wait_for_timeout(1800)
            f=await frame(pg,'Help with the App'); stt=f and [await f.evaluate('PRES.at()'), await f.evaluate('PRES.asking()'), await f.evaluate('PRES.q()'), await f.evaluate('PRES.answering()')]
            ok(await h()=='#s4-gm' and f is not None and stt[1], f'{L}: Done comes back to the question ({await h()}, {stt})')
            await f.click('.scr.on .su-t[data-go="inst"]'); await pg.wait_for_timeout(1500)
            ok(await h()=='#inst', f'{L}: Install the App opens ({await h()})')
            await pg.click('#inst .nav-back'); await pg.wait_for_timeout(1800)
            ok(await h()=='#s4-gm', f'{L}: Back from Install the App comes back ({await h()})')
            f=await frame(pg,'Help with the App')
            await f.evaluate("PRES.answer('activation')"); await pg.wait_for_timeout(400)
            await f.click('#nn'); await pg.wait_for_timeout(1800)
            ok(await h()=='#s4', f'{L}: Done on an answer goes back to Troubleshooting ({await h()})')
            ok(not errs, f'{L}: no script errors {errs[:2]}')
            await c.close()
        await b.close()
    print(f'{sum(res)}/{len(res)} pass')
asyncio.run(main())
