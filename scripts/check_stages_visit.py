# From 6.04: Let's sign in's Done ticks belong to this visit only.
# A new visit (a fresh browser context, like a new Safari tab or the Home Screen app started again) starts with no ticks,
# even if an older version left lasting ticks on the iPhone; within a visit the ticks stay as you move around.
# usage: python3 scripts/check_stages_visit.py http://127.0.0.1:PORT/preview/mockup-X.XX.html (served over http)
import asyncio, sys, json
from playwright.async_api import async_playwright
U=sys.argv[1]; res=[]
def ok(c,m): res.append(bool(c)); print(('PASS ' if c else 'FAIL ')+m)
CARDS="()=>[...document.querySelectorAll('.scr.on .hc.rd')].map(c=>c.classList.contains('st-done')?'done':c.classList.contains('st-issue')?'issue':'todo')"
async def sig(pg):
    for f in pg.frames:
        if f.url=='about:srcdoc':
            try:
                if 'sign in' in await f.evaluate('document.title') and await f.evaluate("!!document.querySelector('.hc.rd')"): return f
            except Exception: pass
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for skin in ('','pro'):
            # visit 1: an older version left lasting ticks on the iPhone
            c=await b.new_context(viewport={'width':390,'height':664})
            await c.add_init_script("if(!sessionStorage.getItem('t')){sessionStorage.setItem('t',1);localStorage.setItem('gmey-skin','%s');localStorage.setItem('gmey-stages',JSON.stringify({v:1,bys:'done',hsi:'done'}))}"%skin)
            pg=await c.new_page(); await pg.route('**/*google*/**',lambda r:r.abort())
            await pg.goto(U+'#signin'); await pg.wait_for_timeout(1800)
            f=await sig(pg); cards=await f.evaluate(CARDS)
            ok(cards==['todo','todo'], f'{skin or "dark"}: a new visit starts with no ticks, though an older version left some ({cards})')
            ok(await pg.evaluate("localStorage.getItem('gmey-stages')") is None, f'{skin or "dark"}: the lasting copy is removed')
            # within the visit: Before you sign in finished -> its tick shows when Let's sign in is next shown
            await pg.evaluate("sessionStorage.setItem('gmey-stages',JSON.stringify({v:1,bys:'done'}))")
            await pg.evaluate('location.hash="#contents"'); await pg.wait_for_timeout(500)
            await pg.evaluate('location.hash="#signin"'); await pg.wait_for_timeout(1500)
            f=await sig(pg); cards=await f.evaluate(CARDS)
            ok(cards==['done','todo'], f'{skin or "dark"}: in the same visit the tick shows ({cards})')
            # a new tab (new session) on the same iPhone: no ticks
            pg2=await c.new_page(); await pg2.route('**/*google*/**',lambda r:r.abort())
            await pg2.goto(U+'#signin'); await pg2.wait_for_timeout(1800)
            f=await sig(pg2); cards=await f.evaluate(CARDS)
            ok(cards==['todo','todo'], f'{skin or "dark"}: a new tab starts with no ticks ({cards})')
            await c.close()
        await b.close()
    print(f'{sum(res)}/{len(res)} pass')
asyncio.run(main())
