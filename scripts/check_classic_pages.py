"""Classic pages (6.09): in Settings choose Classic pages, then every presentation page shows its own page; the cards still open
Find your team and Before you sign in; switching back opens the presentations again. usage: python3 scripts/check_classic_pages.py URL"""
import sys, asyncio
from playwright.async_api import async_playwright
URL=sys.argv[1]; R=[]
def ok(c,m): R.append(c); print('PASS' if c else 'FAIL', m)
async def ovon(pg): return await pg.evaluate("[...document.querySelectorAll('[id$=-ov].on')].map(e=>e.id).join(',')")
async def cur(pg): return await pg.evaluate("(document.querySelector('section.screen.on')||{}).id")
async def vis(pg,i): return await pg.evaluate(f"(()=>{{const s=document.getElementById('{i}'); const e=s.querySelector('.eyt-h')||s; return getComputedStyle(e).visibility}})()")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        c=await b.new_context(viewport={'width':414,'height':715}); pg=await c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.route('**/*google*/**',lambda r:r.abort())
        await pg.goto(URL+'#settings'); await pg.wait_for_timeout(1200)
        await pg.click('#settings .set-o[data-look="classic"]'); await pg.wait_for_timeout(300)
        ok(await pg.evaluate("localStorage.getItem('gmey-skin')")=='classic','Classic pages kept on the iPhone')
        ok(await pg.evaluate("document.querySelector('#settings .set-o[data-look=classic]').getAttribute('aria-checked')")=='true','Classic pages ticked')
        for pid in ['s4-gm','s4','s5','hv','signin','bys','s3','intro','how','s4-nhs','step-a','s5-2','s5-gmdp','s5-hv']:
            await pg.evaluate(f"location.hash='#{pid}'"); await pg.wait_for_timeout(700)
            ok(await ovon(pg)=='' and await vis(pg,pid)=='visible' and await cur(pg)==pid, f'classic: #{pid} shows its page, nothing opens')
        cu=await pg.evaluate("document.getElementById('gm-curtain').classList.contains('on')"); ok(not cu,'no curtain left over')
        # the page's card still opens Find your team, in the light look; Done goes on to Let's sign in
        await pg.evaluate("location.hash='#hv'"); await pg.wait_for_timeout(700)
        await pg.click('#hv [data-hvt]'); await pg.wait_for_timeout(1500)
        ok(await ovon(pg)=='hvt-ov','hv: the card opens Find your team')
        f=[x for x in pg.frames if x.url=='about:srcdoc' and x.parent_frame==pg.main_frame and (await x.evaluate("document.documentElement.getAttribute('data-skin')"))=='pro']
        ok(len(f)>=1,'it opens in the light look')
        # App problems: the old list goes to the old problem page
        await pg.evaluate("location.hash='#s4-gm'"); await pg.wait_for_timeout(900)
        ok(await ovon(pg)=='','leaving closes it')
        await pg.click('#s4-gm a[href="#s4-1b"]'); await pg.wait_for_timeout(700)
        ok(await cur(pg)=='s4-1b','GM Early Years App → Partner’s details used (old page)')
        # Before you sign in: Begin opens the checks
        await pg.evaluate("location.hash='#bys'"); await pg.wait_for_timeout(700)
        ok(await ovon(pg)=='','bys: nothing opens by itself')
        await pg.click('#bys-open'); await pg.wait_for_timeout(1500); ok(await ovon(pg)=='bys-ov','bys: Start the checks opens it')
        # back to Dark cinema: presentations open again, without reloading
        await pg.evaluate("location.hash='#settings'"); await pg.wait_for_timeout(900)
        await pg.click('#settings .set-o[data-look="dark"]'); await pg.wait_for_timeout(300)
        await pg.evaluate("location.hash='#s5-gmdp'"); await pg.wait_for_timeout(1800)
        ok(await ovon(pg)=='gmd-ov','Dark cinema again: GM Early Years App Support opens')
        await pg.evaluate("location.hash='#s5'"); await pg.wait_for_timeout(1800)
        ok(await ovon(pg)=='sup-ov','Dark cinema again: Support Contacts opens')
        # a fresh visit in Classic pages starts on the old pages
        c2=await b.new_context(viewport={'width':375,'height':548}); await c2.add_init_script("try{localStorage.setItem('gmey-skin','classic')}catch(e){}")
        p2=await c2.new_page(); await p2.route('**/*google*/**',lambda r:r.abort())
        await p2.goto(URL+'#cover'); await p2.wait_for_timeout(1000)
        await p2.click('#cover .bnav .nav-next'); await p2.wait_for_timeout(700); ok(await cur(p2)=='intro' and await ovon(p2)=='','Start the guide → Introduction page')
        for exp in ['hv','s3']:   # 6.13: Find your team, then How to sign in
            await p2.click('#'+(await cur(p2))+' .bnav .nav-next'); await p2.wait_for_timeout(700)
            ok(await cur(p2)==exp and await ovon(p2)=='', f'Next → #{exp} page')
        ok(not errs, f'no script errors {errs}')
        print(f'{sum(R)}/{len(R)} pass'); await b.close()
asyncio.run(main())
