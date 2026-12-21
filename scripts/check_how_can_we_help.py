"""6.65: after the Welcome, Using this guide and A handy tip, the Welcome ends on How can we help? and the carer chooses.
Must FAIL on mock-up 6.63 and PASS on 6.65. Served over http.
usage: python3 scripts/check_how_can_we_help.py http://127.0.0.1:PORT/preview/mockup-6.65.html"""
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]; R = []
def ok(c, m): R.append(bool(c)); print(('PASS ' if c else 'FAIL ') + m)
SIZES = [(375, 548), (375, 647), (375, 635), (375, 768), (390, 664), (390, 797), (393, 659), (393, 793), (402, 681), (402, 814), (414, 715), (414, 848), (430, 740), (430, 873), (440, 763), (440, 896)]
CARDS = [('Show me how to sign in', 'Step by step, with videos.', 's3'), ('Something went wrong', 'Find your problem and who can fix it.', 's4'),
         ('Find my Health Visiting team', 'The team that set up your account.', 's5-hv'), ('Search this guide', None, 'search')]
READ = """()=>{var sc=document.querySelector('.scr.on'); if(!sc) return null; var tp=document.getElementById('tp').getBoundingClientRect().top;
 return [...sc.querySelectorAll('.hc')].map(c=>{var s=c.querySelector('small'), r=c.getBoundingClientRect(); return {t:c.querySelector('b').textContent, d:s&&s.offsetParent?s.textContent:null, go:c.dataset.go, rec:c.classList.contains('rec'), h:Math.round(r.height), room:Math.round(tp-r.bottom), fs:parseFloat(getComputedStyle(c.querySelector('b')).fontSize)}})}"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        async def start(size=(414, 715), skin=None):
            c = await b.new_context(viewport={'width': size[0], 'height': size[1]})
            if skin: await c.add_init_script("try{localStorage.setItem('gmey-skin','%s')}catch(e){}" % skin)
            pg = await c.new_page(); pg.errs = []; pg.on('pageerror', lambda e: pg.errs.append(str(e)))
            await pg.goto(URL + '#cover'); await pg.wait_for_timeout(900)
            await pg.evaluate("location.hash='#intro'"); await pg.wait_for_timeout(2400)
            el = await pg.query_selector('#wel-ov iframe'); return c, pg, (await el.content_frame() if el else None)
        async def page(pg): return await pg.evaluate("(document.querySelector('section.screen.on')||{}).id")
        c, pg, f = await start()
        n = await f.evaluate("document.querySelectorAll('.scr').length")
        ok(n == 4, f'the Welcome has four parts ({n})')
        if n != 4: print(f'\n{sum(R)} of {len(R)} passed'); sys.exit(1)
        # the way in: from the last point of A handy tip, Next reaches the question (it does not leave for another page)
        await f.evaluate("PRES.show(2)"); await f.wait_for_timeout(600)
        for _ in range(8):
            if await f.evaluate("PRES.at()") == 3: break
            await f.click('#nn'); await f.wait_for_timeout(900)
        ok(await f.evaluate("PRES.at()") == 3 and await page(pg) in ('intro', 'how'), f'after A handy tip, Next shows How can we help? ({await f.evaluate("PRES.at()")}, {await page(pg)})')
        await f.wait_for_timeout(900); cards = await f.evaluate(READ)
        ok([(x['t'], x['d'], x['go']) for x in cards] == CARDS, f'the four choices, in order, with their lines ({[(x["t"], x["go"]) for x in cards]})')
        ok([x['rec'] for x in cards] == [True, False, False, False], 'only the first is marked Start here')
        hd = await f.evaluate("(()=>{var h=document.querySelector('.hd'); return h?h.innerText.replace(/\\s+/g,' ').trim():''})()")
        ok('HOW CAN WE HELP?' in hd.upper(), f'its heading is How can we help? ({hd[:50]})')
        # each choice opens its page; coming back to the Welcome shows the question again
        for t, _, go in CARDS:
            await f.evaluate("g=>document.querySelector('.scr.on .hc[data-go=\"'+g+'\"]').click()", go); await pg.wait_for_timeout(2600)
            at = await page(pg); ok(at == go, f'“{t}” opens {go} ({at})')
            if go == 's3': ok(await pg.evaluate("!!document.querySelector('#hsi-ov.on')"), 'and How to sign in starts')
            await pg.evaluate("location.hash='#intro'"); await pg.wait_for_timeout(2600)
            ok(await pg.evaluate("!!document.querySelector('#wel-ov.on')") and await f.evaluate("PRES.at()") == 3, f'back from {go}: the Welcome again, at the question')
        await f.click('#nn'); await pg.wait_for_timeout(2600)
        ok(await page(pg) == 's3', f'Next on the question takes the choice marked Start here ({await page(pg)})')
        ok(not pg.errs, f'no script errors ({pg.errs[:2]})'); await c.close()
        # every size: all four fit above the bar, tall enough to tap, the three lines shown
        bad = []
        for s in SIZES:
            c, pg, f = await start(s); await f.evaluate("PRES.show(3)"); await f.wait_for_timeout(900); cs = await f.evaluate(READ)
            if min(x['room'] for x in cs) < 8 or min(x['h'] for x in cs) < 44 or [bool(x['d']) for x in cs] != [True, True, True, False] or min(x['fs'] for x in cs) < 17: bad.append((s, cs))
            await c.close()
        ok(not bad, f'at all 16 iPhone sizes the four choices fit, are at least 44 px high, and the three lines show ({bad[:1]})')
        # Classic pages: the Welcome does not open (as before)
        c, pg, f = await start(skin='classic')
        ok(not await pg.evaluate("!!document.querySelector('#wel-ov.on')"), 'Classic pages: unchanged, the Introduction page shows'); await c.close()
        await b.close()
    print(f'\n{sum(R)} of {len(R)} passed'); sys.exit(0 if all(R) else 1)
asyncio.run(main())
