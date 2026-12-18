"""Troubleshooting as fixed pages (6.12), walked as a carer, in Dark cinema and Professional:
Troubleshooting, NHS login problems, GM Early Years App and Check your NHS login show their own pages (no presentation, no
curtain left over); the Sign-in troubleshooter opens Let's sign in and its Back comes back; a problem page has The issue /
Who can help / What to do and Done goes back to its list; Check your NHS login's step pages run to the end and Done goes
back to NHS login problems; Find your Health Visiting team from a problem page opens the team finder.
usage: python3 scripts/check_troubleshooting_pages.py URL"""
import sys, asyncio
from playwright.async_api import async_playwright
URL = sys.argv[1]; R = []
def ok(c, m): R.append(bool(c)); print('PASS' if c else 'FAIL', m)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for skin in ['', 'pro']:
            look = skin or 'dark'
            c = await b.new_context(viewport={'width': 414, 'height': 715})
            if skin: await c.add_init_script("try{localStorage.setItem('gmey-skin','pro')}catch(e){}")
            pg = await c.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.route('**/*google*/**', lambda r: r.abort())
            async def cur(): return await pg.evaluate("(document.querySelector('section.screen.on')||{}).id")
            async def ovon(): return await pg.evaluate("[...document.querySelectorAll('[id$=-ov].on')].map(e=>e.id).join(',')")
            async def plain(pid):
                return await pg.evaluate(f"""(()=>{{const s=document.getElementById('{pid}'); const h=s.querySelector('.eyt-h');
                  return s.classList.contains('on') && getComputedStyle(h).visibility==='visible' && !document.getElementById('gm-curtain').classList.contains('on')
                    && ![...document.querySelectorAll('[id$=-ov].on')].length}})()""")
            async def go(sel, wait=900):
                await pg.click(sel); await pg.wait_for_timeout(wait)
            await pg.goto(URL + '#cover'); await pg.wait_for_timeout(1200)
            await pg.evaluate("location.hash='#s4'"); await pg.wait_for_timeout(1000)
            ok(await plain('s4'), f'{look}: Troubleshooting is its own page')
            rows = await pg.evaluate("[...document.querySelectorAll('#s4 a.li')].map(a=>[a.getAttribute('href'),a.querySelector('.ti').textContent,a.querySelector('.de').textContent])")
            ok(rows[:4] == [['#signin', 'Sign-in troubleshooter', '5 quick checks, then sign in step by step'],
                            ['#s4-nhs', 'NHS login problems', 'Signing in, password, security codes'],
                            ['#s4-gm', 'GM Early Years App', 'Account, Activation Link, installing'],
                            ['#s4-help', 'Still need help?', 'Contact GM Early Years App Support']], f'{look}: the four rows {rows[:4]}')
            # the Sign-in troubleshooter: Let's sign in, and back
            await go('#s4 a.li[href="#signin"]', 1800)
            ok(await cur() == 'signin' and await ovon() == 'sig-ov', f"{look}: Sign-in troubleshooter opens Let's sign in")
            f = [x for x in pg.frames if x.url == 'about:srcdoc' and x.parent_frame == pg.main_frame]
            sig = None
            for x in f:
                try:
                    if 'sign in' in (await x.evaluate('document.title')).lower(): sig = x
                except Exception: pass
            await sig.click('#nb'); await pg.wait_for_timeout(1500)
            ok(await cur() == 's4' and await plain('s4'), f"{look}: Back from Let's sign in comes back to Troubleshooting")
            # NHS login problems → a problem page → Done back to the list
            await go('#s4 a.li[href="#s4-nhs"]')
            ok(await plain('s4-nhs'), f'{look}: NHS login problems is its own page')
            await go('#s4-nhs a[href="#s4-pw"]')
            k = await pg.evaluate("[...document.querySelectorAll('#s4-pw .ir .sub')].map(e=>e.textContent)")
            ok(await plain('s4-pw') and k == ['The issue', 'Who can help', 'What to do'], f'{look}: Forgotten password: {k}')
            await go('#s4-pw .bnav .nav-next')
            ok(await cur() == 's4-nhs', f'{look}: Done goes back to NHS login problems')
            # Check your NHS login: its step pages to the end, then Done back to NHS login problems
            await go('#s4-nhs a[href="#step-a"]')
            ok(await plain('step-a'), f'{look}: Check your NHS login is its own page')
            seen = ['step-a']
            for _ in range(10):
                await go('#' + seen[-1] + ' .bnav .nav-next:not(.trip-done)', 700); seen.append(await cur())
                if seen[-1] in ('s4-nhs', 's4') or seen[-1] == seen[-2]: break
            ok(seen[-2] == 'step-h-tip' and seen[-1] == 's4-nhs', f'{look}: steps {" > ".join(seen)}')
            # GM Early Years App → Partner's details used → Find your Health Visiting team
            await pg.evaluate("location.hash='#s4'"); await pg.wait_for_timeout(900)
            await go('#s4 a.li[href="#s4-gm"]')
            t = await pg.evaluate("document.querySelector('#s4-gm .eyt-h').textContent")
            ok(await plain('s4-gm') and t == 'GM Early Years App', f'{look}: GM Early Years App is its own page, titled {t}')
            await go('#s4-gm a[href="#s4-1b"]')
            st = await pg.evaluate("document.querySelector('#s4-1b .eyt-st').textContent")
            k = await pg.evaluate("[...document.querySelectorAll('#s4-1b .ir .sub')].map(e=>e.textContent)")
            ok(st == 'Stage 3 · GM Early Years App' and k == ['The issue', 'Who can help', 'What to do'], f"{look}: Partner's details used: {st}; {k}")
            await go('#s4-1b a[href="#s5-hv"]', 1800)
            ok(await cur() == 's5-hv' and await ovon() == 'hvt-ov', f'{look}: Find your Health Visiting team opens the team finder')
            await pg.evaluate("location.hash='#s4-help'"); await pg.wait_for_timeout(900)
            w = await pg.evaluate("[...document.querySelectorAll('#s4-help .ir b')].map(e=>e.textContent)")
            ok(await plain('s4-help') and 'GM Early Years App Support' in w, f'{look}: Still need help? names {w}')
            ok(not errs, f'{look}: no script errors {errs}')
            await c.close()
        print(f'{sum(R)}/{len(R)} pass'); await b.close()
asyncio.run(main())
