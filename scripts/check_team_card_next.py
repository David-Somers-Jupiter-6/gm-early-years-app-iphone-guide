# usage: python3 scripts/check_team_card_next.py http://127.0.0.1:PORT/preview/mockup-X.XX.html (served over http)
# 6.00 (6.01: after 2.2 s; 6.07: from Support Contacts too, on Done): the ring on Next and the line above the buttons: card from the start only; gone when the card is left; Support Contacts unchanged.
import sys, asyncio
from playwright.async_api import async_playwright
URL=sys.argv[1]; res=[]
def ok(c,m): res.append(c); print(('PASS ' if c else 'FAIL ')+m)
ST="""()=>{const n=document.getElementById('nn'),t=document.querySelector('#pg .t'),r=t.getBoundingClientRect(),b=document.querySelector('#pg .bars');
 return {cue:document.documentElement.classList.contains('cue'), txt:t.textContent, up:t.classList.contains('up'), w:t.scrollWidth, cw:t.clientWidth, bars:getComputedStyle(b).display, nn:n.textContent.trim(), pgh:document.getElementById('pg').getBoundingClientRect().height, nvt:document.getElementById('nv').getBoundingClientRect().top}}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for sz in ('320x568','375x548','414x715','440x896'):
            W,H=map(int,sz.split('x')); c=await b.new_context(viewport={'width':W,'height':H})
            pg=await c.new_page(); await pg.route('**/*google*/**',lambda r:r.abort())
            await pg.goto(URL+'#hv'); await pg.wait_for_timeout(2000)
            hv=[x for x in pg.frames if x.url=='about:srcdoc' and 'Health Visiting' in (await x.evaluate('document.title'))][0]
            await hv.evaluate("PRES.show('area')"); await pg.wait_for_timeout(300); a=await hv.evaluate(ST)
            await hv.evaluate("PRES.show('card','Stockport',2)"); await pg.wait_for_timeout(400); s0=await hv.evaluate(ST)
            await pg.wait_for_timeout(2400); s1=await hv.evaluate(ST)   # from 6.01 the ring comes 2.2 s after the card
            ok(not s0['cue'] and s1['cue'], f'{sz}: Next is ringed a moment after the card appears')
            ok(s1['up'] and s1['txt']=='When you’re ready, tap Next to sign in.' and s1['w']<=s1['cw'] and s1['bars']=='none' and s1['nn']=='Next', f'{sz}: the line says what to do, on one line ({s1["w"]}/{s1["cw"]} px), Next not Done')
            ok(abs(s1['pgh']-a['pgh'])<.5 and abs(s1['nvt']-a['nvt'])<.5, f'{sz}: nothing moves (label room {a["pgh"]} -> {s1["pgh"]}, buttons {a["nvt"]} -> {s1["nvt"]})')
            await hv.click('#nb'); await pg.wait_for_timeout(600); s2=await hv.evaluate(ST)
            ok(not s2['cue'] and not s2['up'], f'{sz}: Back to the team list: no ring, the usual label ({s2["txt"]})')
            await hv.evaluate("PRES.ctx('support')"); await hv.evaluate("PRES.show('card','Stockport',2)"); await pg.wait_for_timeout(2600); s3=await hv.evaluate(ST)
            # from 6.07 the card from Support Contacts is the same, ending with Done: the line says so and Done is ringed
            ok(s3['cue'] and s3['up'] and s3['nn']=='Done' and s3['txt']=='When you’re ready, tap Done to go back.' and s3['w']<=s3['cw'], f'{sz}: from Support Contacts: the same line and ring, on Done ({s3["nn"]}, {s3["txt"]})')
            await c.close()
        # from 6.07: Done from Support Contacts goes back to Support Contacts (it went on to NHS login Support)
        c=await b.new_context(viewport={'width':390,'height':664}); pg=await c.new_page(); await pg.route('**/*google*/**',lambda r:r.abort())
        await pg.goto(URL+'#s5'); await pg.wait_for_timeout(1800)
        sp=[x for x in pg.frames if x.url=='about:srcdoc' and 'Support' in (await x.evaluate('document.title'))][0]
        await sp.click('.scr.on .hc[data-go="s5-hv"]'); await pg.wait_for_timeout(1800)
        hv=[x for x in pg.frames if x.url=='about:srcdoc' and 'Health Visiting' in (await x.evaluate('document.title'))][0]
        await hv.evaluate("PRES.show('card','Bury',0)"); await pg.wait_for_timeout(500); await hv.click('#nn'); await pg.wait_for_timeout(1800)
        ok(await pg.evaluate('location.hash')=='#s5', f'Done from Support Contacts goes back to Support Contacts ({await pg.evaluate("location.hash")})')
        await c.close()
        await b.close()
    print(f'{sum(res)}/{len(res)} pass')
asyncio.run(main())
