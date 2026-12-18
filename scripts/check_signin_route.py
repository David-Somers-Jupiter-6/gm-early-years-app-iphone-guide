"""The way into How to sign in (6.13), walked as a carer, in Dark cinema and Professional: Find your team's card, Next ->
How to sign in's introduction (the title in its place, 4 things to know, "When you're ready, tap Next to start."), which waits
(it does not start Step 1 by itself) and rings Next once the points are typed; Next -> Step 1; Back on Step 1 -> the
introduction; Back on the introduction -> the page you came from (Find your team, Let's sign in, Contents).
usage: python3 scripts/check_signin_route.py URL"""
import sys, asyncio
from playwright.async_api import async_playwright
URL = sys.argv[1]; R = []
def ok(c, m): R.append(bool(c)); print('PASS' if c else 'FAIL', m)
async def fr(pg, sub):
    for _ in range(30):
        for x in pg.frames:
            if x.url == 'about:srcdoc':
                try:
                    if sub in (await x.evaluate('document.title')): return x
                except Exception: pass
        await pg.wait_for_timeout(200)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for skin in ['', 'pro']:
            look = skin or 'dark'
            c = await b.new_context(viewport={'width': 414, 'height': 715})
            await c.add_init_script("try{localStorage.removeItem('gmey-how-to-sign-in');" + ("localStorage.setItem('gmey-skin','pro')" if skin else "") + "}catch(e){}")
            pg = await c.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.route('**/*google*/**', lambda r: r.abort())
            hsh = lambda: pg.evaluate('location.hash')
            ovon = lambda: pg.evaluate("[...document.querySelectorAll('[id$=-ov].on')].map(e=>e.id).join(',')")
            await pg.goto(URL + '#hv'); await pg.wait_for_timeout(2500)
            ok(await pg.evaluate("document.querySelector('#hv .bnav .nav-next:not(.trip-done)').getAttribute('href')") == '#s3', f'{look}: Find your team: Next goes to How to sign in')
            ok(await pg.evaluate("document.querySelector('#s3 .bnav .nav-back').getAttribute('href')") == '#hv', f'{look}: How to sign in page: Back goes to Find your team')
            h = await fr(pg, 'Health Visiting')
            await h.evaluate("PRES.show('card','Stockport',2)"); await pg.wait_for_timeout(2600)
            await h.click('#nn'); await pg.wait_for_timeout(2500)
            ok(await hsh() == '#s3' and await ovon() == 'hsi-ov', f"{look}: the team's card, Next: How to sign in ({await hsh()}, {await ovon()})")
            s = await fr(pg, 'sign in')
            st = await s.evaluate("""({b:PRES.state.b, pre:getComputedStyle(document.getElementById('pre')).visibility, ag:getComputedStyle(document.getElementById('ag')).visibility,
              h:document.querySelector('#pre .hh').textContent, sub:document.querySelector('#pre .hs').textContent, pts:document.querySelectorAll('#pre .pr-p').length,
              lab:document.querySelector('#pg .pg-t').textContent, up:document.getElementById('pg').classList.contains('up')})""")
            ok(st['b'] == 0 and st['pre'] == 'visible' and st['ag'] == 'hidden' and st['h'] == 'How to sign in' and st['sub'] == '4 things to know' and st['pts'] == 4,
               f'{look}: the introduction, with its title: {st}')
            ok(st['up'] and st['lab'] == 'When you’re ready, tap Next to start.', f'{look}: what to tap: {st["lab"]}')
            hs = await s.evaluate("(()=>{const a=document.querySelector('#pre .hd').getBoundingClientRect(), b=document.querySelector('.ps .hd').getBoundingClientRect(), c=document.querySelector('#pre .sep').getBoundingClientRect(), d=document.querySelector('.ps .sep'); return [a.top,a.left,a.height,b.top,b.left,b.height,c.top,parseFloat(d.style.top)]})()")
            ok(abs(hs[0] - hs[3]) < 1 and abs(hs[1] - hs[4]) < 1 and abs(hs[2] - hs[5]) < 1, f'{look}: the title is where every step has it {hs[:6]}')
            await pg.wait_for_timeout(4000)
            ok(await s.evaluate('PRES.state.b') == 0, f'{look}: it waits (does not start Step 1 by itself)')
            w = await s.evaluate('PRES.B[0].w'); await s.evaluate(f'PRES.go(0,{w},null,false)'); await pg.wait_for_timeout(300)
            ok(await s.evaluate("document.documentElement.classList.contains('cue')"), f'{look}: once the points are typed, the ring round Next')
            await s.click('#nn'); await pg.wait_for_timeout(900)
            x = await s.evaluate("(function(){var x=PRES.B[PRES.state.b];return x.k+x.p})()")
            ok(x in ('ti0','vd0') and not await s.evaluate("document.documentElement.classList.contains('cue')"), f'{look}: Next: Step 1 ({x})')
            await s.click('#nb'); await pg.wait_for_timeout(900)
            ok(await s.evaluate('PRES.state.b') == 0, f'{look}: Back on Step 1: the introduction')
            await s.click('#nb'); await pg.wait_for_timeout(2500)
            ok(await hsh() == '#hv', f'{look}: Back on the introduction: Find your team ({await hsh()})')
            # from the Sign-in troubleshooter's Let's sign in, and from Contents: Back goes back there
            for frm in ['signin', 'contents']:
                await pg.evaluate(f"location.hash='#{frm}'"); await pg.wait_for_timeout(2200)
                await pg.evaluate("location.hash='#s3'"); await pg.wait_for_timeout(2500)
                s = await fr(pg, 'sign in'); await s.click('#nb'); await pg.wait_for_timeout(2200)
                ok(await hsh() == '#' + frm, f'{look}: from {frm}, Back on the introduction goes back there ({await hsh()})')
            ok(not errs, f'{look}: no script errors {errs}')
            await c.close()
        print(f'{sum(R)}/{len(R)} pass'); await b.close()
asyncio.run(main())
