# GM Early Years App Support's menu: where do Next and Back go, by the two ways in?
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]
G = """()=>({page:(document.querySelector('.stage>.screen.on')||{}).id||'', ov:[...document.querySelectorAll('[id$="-ov"].on')].map(o=>o.id.replace('-ov','')).join(','), trail:window.__trail?__trail().join('>'):''})"""
VIS = "(s)=>{const a=[...document.querySelectorAll(s)].find(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0}); if(a){a.click();return true} return false}"
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        for way in ('Contents > Support Contacts > GM Early Years App Support', 'Contents > Troubleshooting > Getting set up > Support Contacts row'):
            for which, sel in (('Next', '#nn'), ('Back', '#nb')):
                ctx = await b.new_context(viewport={'width': 375, 'height': 676}, has_touch=True, is_mobile=True)
                await ctx.add_init_script("try{ if(!sessionStorage.getItem('t9')){ sessionStorage.setItem('t9','1'); localStorage.setItem('gmey-skin','pro'); } }catch(e){}")
                pg = await ctx.new_page(); await pg.goto(URL + '#cover'); await pg.wait_for_timeout(600); await pg.click('#cover .bnav .menu-btn'); await pg.wait_for_timeout(1000)
                if way.startswith('Contents > Support'):
                    await pg.evaluate(VIS, '#contents a[href="#s5"]'); await pg.wait_for_timeout(1100); await pg.evaluate(VIS, '#s5 a[href="#s5-gmdp"]')
                else:
                    await pg.evaluate(VIS, '#contents a[href="#s4"]'); await pg.wait_for_timeout(1100); await pg.evaluate(VIS, '#s4 a[href="#s4-set"]'); await pg.wait_for_timeout(1100); await pg.evaluate(VIS, '#s4-set a[href="#s5-gmdp"]')
                f = None
                for _ in range(80):
                    el = await pg.query_selector('#gmd-ov.on iframe')
                    if el:
                        f = await el.content_frame()
                        try:
                            if f and await f.evaluate('typeof PRES!=="undefined"'): break
                        except Exception: pass
                        f = None
                    await pg.wait_for_timeout(100)
                if not f: print(way, ': did not open', await pg.evaluate(G)); await ctx.close(); continue
                await pg.wait_for_timeout(2600); g0 = await pg.evaluate(G); st = await f.evaluate("(()=>{const q=s=>{const e=document.querySelector(s); return e?[(e.textContent||'').trim(),getComputedStyle(e).visibility!=='hidden'&&getComputedStyle(e).display!=='none']:null}; return {nn:q('#nn'),nb:q('#nb')}})()")
                try: await f.click(sel, timeout=1500)
                except Exception as e: print('%-70s %s: cannot be tapped (%s)' % (way, which, st)); await ctx.close(); continue
                await pg.wait_for_timeout(1500); g = await pg.evaluate(G)
                print('%-70s %s (%s) -> page %s%s   [trail before: %s]' % (way, which, st['nn' if which == 'Next' else 'nb'], g['page'], ' (still in the presentation)' if 'gmd' in g['ov'] else '', g0['trail'])); await ctx.close()
        await b.close()
asyncio.run(main())
