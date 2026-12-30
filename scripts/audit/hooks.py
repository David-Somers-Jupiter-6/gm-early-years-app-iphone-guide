# What each presentation of the trial exposes for tests, and how it is built (parts, blocks).
import asyncio, sys, json
from playwright.async_api import async_playwright
URL = sys.argv[1]
PAGES = [('wel', 'intro'), ('hvt', 's5-hv'), ('sig', 'signin'), ('bys', 'bys'), ('hsi', 's3'), ('cnl', 'step-a'), ('ins', 'inst'), ('gmd', 's5-gmdp'), ('nls', 's5-2')]
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        for ov, page in PAGES:
            ctx = await b.new_context(viewport={'width': 375, 'height': 676}, device_scale_factor=1, has_touch=True, is_mobile=True)
            await ctx.add_init_script("try{ if(!sessionStorage.getItem('t9')){ sessionStorage.setItem('t9','1'); localStorage.setItem('gmey-skin','pro'); } }catch(e){}")
            pg = await ctx.new_page(); await pg.goto(URL + '#cover'); await pg.wait_for_timeout(500); await pg.evaluate("h=>{location.hash='#'+h}", page); f = None
            for _ in range(80):
                el = await pg.query_selector('#%s-ov.on iframe' % ov)
                if el:
                    f = await el.content_frame()
                    try:
                        if f and await f.evaluate('typeof PRES!=="undefined"'): break
                    except Exception: pass
                    f = None
                await pg.wait_for_timeout(100)
            if not f: print(ov, page, 'NOT OPENED', await pg.evaluate("[...document.querySelectorAll('[id$=\"-ov\"].on')].map(x=>x.id).join()")); await ctx.close(); continue
            await pg.wait_for_timeout(600)
            info = await f.evaluate("""()=>{const o={keys:Object.keys(PRES).join(' ')};
              try{ if(PRES.B) o.B=PRES.B.map(x=>x.k+(x.p==null?'':x.p)).join(' ') }catch(e){}
              try{ if(PRES.titles) o.titles=PRES.titles() }catch(e){}
              try{ if(PRES.state) o.state=Object.keys(PRES.state).join(' ') }catch(e){}
              o.nav=[...document.querySelectorAll('#nb,#nn,#np,#nc,#bx')].map(e=>e.id+':'+(e.textContent||'').trim().slice(0,12)+':'+getComputedStyle(e).visibility+'/'+getComputedStyle(e).display).join(' | '); return o}""")
            print('==', ov, page); [print('  ', k, ':', str(v)[:420]) for k, v in info.items()]; await ctx.close()
        await b.close()
asyncio.run(main())
