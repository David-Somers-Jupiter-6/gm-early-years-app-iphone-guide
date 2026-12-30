# the way-in screens' Back and Next, measured on the natural route (cover > Contents > Troubleshooting > Sign-in troubleshooter), in a fresh visit
import asyncio, json, sys
from playwright.async_api import async_playwright
URL, OUT = sys.argv[1], sys.argv[2]
G = """()=>({page:(document.querySelector('.stage>.screen.on')||{}).id||'', ov:[...document.querySelectorAll('[id$="-ov"].on')].map(o=>o.id.replace('-ov','')).join(','), trail:window.__trail?__trail().join('>'):''})"""
VIS = "(s)=>{const a=[...document.querySelectorAll(s)].find(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0}); if(a){a.click();return true} return false}"
async def main():
    M = json.load(open(OUT + '/map.json')); E = [e for e in M['edges'] if not (e['a'] in ('s4', 'signin') and e['kind'] in ('next', 'back'))]
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        async def fresh():
            ctx = await b.new_context(viewport={'width': 375, 'height': 676}, has_touch=True, is_mobile=True)
            await ctx.add_init_script("try{ if(!sessionStorage.getItem('t9')){ sessionStorage.setItem('t9','1'); localStorage.setItem('gmey-skin','pro'); } }catch(e){}")
            pg = await ctx.new_page(); await pg.goto(URL + '#cover'); await pg.wait_for_timeout(700); await pg.click('#cover .bnav .menu-btn'); await pg.wait_for_timeout(1200)
            await pg.evaluate(VIS, '#contents a[href="#s4"]'); await pg.wait_for_timeout(1300); return ctx, pg
        async def sig(pg):
            for _ in range(100):
                el = await pg.query_selector('#sig-ov.on iframe')
                if el:
                    f = await el.content_frame()
                    try:
                        if f and await f.evaluate('typeof PRES!=="undefined"'): return f
                    except Exception: pass
                await pg.wait_for_timeout(100)
        ctx, pg = await fresh(); g0 = await pg.evaluate(G); await pg.click('#s4 .bnav .nav-back'); await pg.wait_for_timeout(1300); g = await pg.evaluate(G)
        E.append(dict(a='s4', via='Back', b=g['page'], kind='back', presses=1)); print('s4 (', g0['trail'], ') Back ->', g['page']); M['names'][g['page']] = 'Contents' if g['page'] == 'contents' else g['page']; await ctx.close()
        for which, sel in (('Back', '#nb'), ('Next', '#nn')):
            ctx, pg = await fresh(); await pg.evaluate(VIS, '#s4 a[href="#signin"]'); s = await sig(pg); await pg.wait_for_timeout(4200); lab = await s.evaluate("document.querySelector('#nn span').textContent")
            await s.click(sel); await pg.wait_for_timeout(2000); g = await pg.evaluate(G); to = g['page']
            if to == 'bys': to = 'P1-points'
            E.append(dict(a='signin', via=which, b=to, kind=which.lower(), presses=1, phase='from its start' if to == 'P1-points' else '', note='Next follows the stage marked Start here: Before you sign in at first, How to sign in once that is done.' if which == 'Next' else ''))
            print('signin', which, '(button reads', lab, ') ->', g); await ctx.close()
        await b.close()
    M['edges'] = E; json.dump(M, open(OUT + '/map.json', 'w'), indent=1, ensure_ascii=False)
asyncio.run(main())
