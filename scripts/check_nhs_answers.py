"""Help with NHS login (6.10): every answer shows The issue / Who can help / What to do with the right words, the reassuring
line above the card, two numbered things to do where there are two, and the way-forward tiles still work (NHS login
Support → #s5-2, Your Health Visiting team → #s5-hv). Both looks.
usage: python3 scripts/check_nhs_answers.py URL [words-nhs.json]"""
import sys, asyncio, json
from playwright.async_api import async_playwright
URL = sys.argv[1]; WORDS = sys.argv[2] if len(sys.argv) > 2 else 'scripts/present610/words-nhs.json'; R = []
def ok(c, m): R.append(bool(c)); print('PASS' if c else 'FAIL', m)
async def frame(pg):
    for x in pg.frames:
        if x.url == 'about:srcdoc':
            try:
                if 'Help with NHS login' in await x.evaluate('document.title'): return x
            except Exception: pass
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for skin in ['', 'pro']:
            c = await b.new_context(viewport={'width': 414, 'height': 715})
            if skin: await c.add_init_script("try{localStorage.setItem('gmey-skin','pro')}catch(e){}")
            pg = await c.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.route('**/*google*/**', lambda r: r.abort())
            await pg.goto(URL + '#s4-nhs'); await pg.wait_for_timeout(1500)
            f = await frame(pg); look = skin or 'dark'
            W = json.load(open(WORDS, encoding="utf-8"))["answers"]
            for k, X in W.items():
                await f.evaluate(f"PRES.answer('{k}')"); await pg.wait_for_timeout(300)
                r = await f.evaluate("""()=>{const sc=document.querySelector('.scr.on'); const q=s=>sc.querySelector(s);
                  return {rows:sc.classList.contains('rows'), ld:q('.an-ld span').textContent, ldv:getComputedStyle(q('.an-ld')).display,
                    k:[...sc.querySelectorAll('.an-rk')].map(e=>e.textContent), iss:q('.an-r.ri p').textContent, who:q('.an-r.rw b').textContent,
                    nhs:!!q('.an-r.rw.nhs .an-nhs'), n:sc.querySelectorAll('.an-tn li').length, st:getComputedStyle(q('.an-st')).display,
                    tiles:sc.querySelectorAll('.an-tl .tile').length}}""")
                good = (r['rows'] and r['ld'] == X['ok'] and r['k'] == ['The issue', 'Who can help', 'What to do'] and X['issue'] in r['iss']
                        and r['who'] == X['who'] and r['nhs'] and r['st'] == 'none' and r['n'] == (len(X['todo']) if isinstance(X['todo'], list) else 0)
                        and r['tiles'] == len(X['tiles']))
                ok(good, f'{look}: {k} ({X["sub"]}) issue / who can help / what to do' + ('' if good else f' {r}'))
            # the way forward still works, and Back comes back to the question
            for k, go in [('name', 's5-2'), ('email', 's5-hv')]:
                await pg.evaluate("location.hash='#s4-nhs'"); await pg.wait_for_timeout(1200)
                f = await frame(pg); await f.evaluate(f"PRES.answer('{k}')"); await pg.wait_for_timeout(400)
                await f.click(f'.scr.on .an-tl .tile[data-go="{go}"]'); await pg.wait_for_timeout(1500)
                ok(await pg.evaluate("location.hash") == '#' + go, f'{look}: {k} → #{go}')
            ok(not errs, f'{look}: no script errors {errs}')
            await c.close()
        print(f'{sum(R)}/{len(R)} pass'); await b.close()
asyncio.run(main())
