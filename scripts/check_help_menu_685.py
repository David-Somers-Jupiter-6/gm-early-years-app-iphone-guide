#!/usr/bin/env python3
"""How can we help? in mock-ups 6.85, 6.86 and 6.87 (three ideas for the same screen; David, 24 Dec 2026).
What he asked for, whichever idea: Your Health Visiting team first with the NHS icon, How to sign in with the App icon,
Troubleshooting ("Find your problem and who can fix it"), Search this guide last; every name on one line; colours in
keeping with the rest of the website. Start here marks the first choice, and Next takes it.
Must FAIL on mock-up 6.84 and PASS on each of the three. Served over http. Chromium only: real Safari is not checked here.
usage: python3 scripts/check_help_menu_685.py http://127.0.0.1:PORT/preview/mockup-6.85.html"""
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]; R = []
def ok(c, m): R.append(bool(c)); print(('PASS ' if c else 'FAIL ') + m, flush=True)
SIZES = [(375, 548), (375, 647), (375, 635), (375, 768), (390, 664), (390, 797), (393, 659), (393, 793), (402, 681), (402, 814),
         (414, 715), (414, 848), (430, 740), (430, 873), (440, 763), (440, 896), (375, 676)]      # the last: David's iPhone 11 in Display Zoom
WANT = [('Your Health Visiting team', 'The team that set up your account', 's5-hv', 'nhs'), ('How to sign in', 'Step by step, with videos', 's3', 'app'),
        ('Troubleshooting', 'Find your problem and who can fix it', 's4', 'tool'), ('Search this guide', 'Type or say a word', 'search', 'search')]
READ = """()=>{var sc=document.querySelector('.scr.on'); if(!sc) return null; var tp=document.getElementById('tp').getBoundingClientRect().top;
 var lh=e=>parseFloat(getComputedStyle(e).lineHeight), vis=e=>!!(e&&e.offsetParent&&getComputedStyle(e).display!=='none');
 var lines=e=>vis(e)?Math.round(e.getBoundingClientRect().height/lh(e)):0;
 var spare=e=>{ if(!vis(e)) return null; var r=document.createRange(); r.selectNodeContents(e); var w=0; [...r.getClientRects()].forEach(x=>{w=Math.max(w,x.width)}); return (1-w/e.getBoundingClientRect().width)*100 };
 var cs=[...sc.querySelectorAll('.mnb')];
 return {n:cs.length, old:sc.querySelectorAll('.hc').length, inB:sc.querySelector('.in').getBoundingClientRect().bottom, tp:tp, sw:document.documentElement.scrollWidth, iw:innerWidth,
  rec:sc.innerText.split(/start here/i).length-1,
  cards:cs.map(c=>{var b=c.querySelector('b'),s=c.querySelector('small'),t=c.querySelector('.mn-t'),r=c.getBoundingClientRect(),g=t?getComputedStyle(t):null,gi=t&&t.querySelector('i')?getComputedStyle(t.querySelector('i')):null;
   return {go:c.dataset.go, al:c.getAttribute('aria-label'), t:b?b.textContent:'', d:s?s.innerText.replace(/\\s+/g,' ').trim():'', rec:c.classList.contains('rec'), h:r.height, bottom:r.bottom, left:r.left, right:r.right,
    tl:lines(b), dl:lines(s), ts:spare(b), ds:s?Math.min.apply(null,(s.querySelector('span')?[...s.querySelectorAll('span')]:[s]).map(spare).filter(x=>x!==null).concat([100])):null,
    tf:b?getComputedStyle(b).fontFamily:'', tsz:b?parseFloat(getComputedStyle(b).fontSize):0, dsz:vis(s)?parseFloat(getComputedStyle(s).fontSize):0,
    ic:t?[...t.classList].filter(x=>x!=='mn-t').join(' '):'', bg:g?g.backgroundImage:'', ibg:gi?gi.backgroundImage:'', tw:t?t.getBoundingClientRect().width:0}})}}"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        async def start(size=(375, 676), skin=None):
            c = await b.new_context(viewport={'width': size[0], 'height': size[1]})
            if skin: await c.add_init_script("try{localStorage.setItem('gmey-skin','%s')}catch(e){}" % skin)
            pg = await c.new_page(); pg.errs = []; pg.on('pageerror', lambda e: pg.errs.append(str(e)))
            await pg.goto(URL + '#cover'); await pg.wait_for_timeout(900)
            await pg.evaluate("location.hash='#intro'"); await pg.wait_for_timeout(2400)
            el = await pg.query_selector('#wel-ov iframe'); return c, pg, (await el.content_frame() if el else None)
        async def page(pg): return await pg.evaluate("(document.querySelector('section.screen.on')||{}).id")
        async def at_menu(pg, f): return await pg.evaluate("!!document.querySelector('#wel-ov.on')") and await f.evaluate("PRES.asking()")
        c, pg, f = await start()
        # the way in: from the last point of A handy tip, Next reaches the question
        await f.evaluate("PRES.show((PRES.titles?PRES.titles().indexOf('How can we help?'):3)-1)"); await f.wait_for_timeout(600)      # 7.00: the part before the menu, whichever it is
        for _ in range(8):
            if await f.evaluate("PRES.asking()"): break
            await f.click('#nn'); await f.wait_for_timeout(900)
        ok(await f.evaluate("PRES.asking()") and await page(pg) in ('intro', 'how'), 'after the part before it, Next shows How can we help?')
        await f.wait_for_timeout(900); m = await f.evaluate(READ); cs = m['cards'] if m else []
        ok(m and m['n'] == 4 and m['old'] == 0, f"the screen is the new menu: four choices, none of the old cards ({m and (m['n'], m['old'])})")
        if not (m and m['n'] == 4):
            print(f'\n{sum(R)} of {len(R)} passed'); await b.close(); sys.exit(1)
        ok([(x['t'] or 'Search this guide', x['go']) for x in cs] == [(w[0], w[2]) for w in WANT], f"the order and the names: Your Health Visiting team, How to sign in, Troubleshooting, Search this guide ({[(x['t'], x['go']) for x in cs]})")
        ok(all(w[0] in x['al'] and w[1] in x['al'] for x, w in zip(cs, WANT)), 'each choice is read out with its name and its line')
        ok([x['d'] for x in cs[:3]] == [w[1] for w in WANT[:3]], f"the three lines, as on the other menus (no full stop) ({[x['d'] for x in cs[:3]]})")
        ok([x['rec'] for x in cs] == [True, False, False, False] and m['rec'] == 1 and 'Start here' in cs[0]['al'], f"Start here marks the first choice only, and is shown once ({m['rec']})")
        ok(cs[0]['ic'] == 'nhs' and 'data:image/png' in cs[0]['ibg'] and '0, 94, 184' in cs[0]['bg'], 'Your Health Visiting team has the NHS mark on NHS blue')
        ok(cs[1]['ic'] == 'app' and 'data:image/png' in cs[1]['bg'], 'How to sign in has the GM Early Years App icon')
        ok(cs[2]['ic'] == 'tool' and '163, 18, 79' in cs[2]['bg'], 'Troubleshooting has the spanner in the App’s magenta')
        loaded = await f.evaluate("""()=>Promise.all([...document.querySelectorAll('.scr.on .mn-t.nhs i,.scr.on .mn-t.app')].map(e=>new Promise(r=>{var u=getComputedStyle(e).backgroundImage.replace(/^url\\(["']?|["']?\\)$/g,''); var i=new Image(); i.onload=()=>r(i.naturalWidth); i.onerror=()=>r(0); i.src=u})))""")
        ok(len(loaded) == 2 and min(loaded) > 60, f'both pictures load ({loaded})')
        allbg = await f.evaluate("[...document.querySelectorAll('.scr.on .mnw *')].map(e=>{var g=getComputedStyle(e);return g.backgroundImage+g.backgroundColor+g.boxShadow+g.color}).join(' ')")
        ok(not any(x in allbg for x in ('54, 200, 145', '255, 181, 71', '166, 140, 246', '47, 168, 119')), 'none of the old green, amber or purple is left on the choices')
        ring = await f.evaluate("getComputedStyle(document.querySelector('.hd .rg-c')).stroke")
        ok('54, 200, 145' not in ring, f'the title’s ring is not the old green ({ring})')
        ok(all('Source Sans 3' in x['tf'] for x in cs if x['tf']), 'the names are in the same letters as the other menus (Source Sans 3), not the heading font')
        # each choice opens its page; the two fixed pages come back with their own Back button, the two presentations by the address
        for w in WANT:
            await f.click('.scr.on .mnb[data-go="%s"]' % w[2]); await pg.wait_for_timeout(2800)
            at = await page(pg); ok(at == w[2], f'“{w[0]}” opens {w[2]} ({at})')
            if w[2] == 's3': ok(await pg.evaluate("!!document.querySelector('#hsi-ov.on')"), 'and How to sign in starts')
            if w[2] in ('s4', 'search'):
                await pg.locator('.stage>.screen.on nav.bnav a.nav-back').locator('visible=true').first.click(timeout=4000); await pg.wait_for_timeout(2800)
                ok(await at_menu(pg, f), f'Back on {w[2]}: How can we help? again ({await page(pg)})')
            else:
                await pg.evaluate("location.hash='#intro'"); await pg.wait_for_timeout(2800)
                ok(await at_menu(pg, f), f'back from {w[2]}: How can we help? again')
            sel = await f.evaluate("document.querySelectorAll('.scr.on .mnb.sel').length"); ok(sel == 0, f'no choice is left looking pressed ({sel})')
        await f.click('#nn'); await pg.wait_for_timeout(2800)
        ok(await page(pg) == 's5-hv', f'Next on the question takes the choice marked Start here: Your Health Visiting team ({await page(pg)})')
        ok(not pg.errs, f'no script errors ({pg.errs[:2]})'); await c.close()
        # every size: it all fits above the bar; nothing is too small to tap; every name on one line; room to spare on every line
        bad = []
        for s in SIZES:
            c, pg, f = await start(s); await f.evaluate("PRES.show((PRES.titles?PRES.titles().indexOf('How can we help?'):3))"); await f.wait_for_timeout(900); m = await f.evaluate(READ); cs = m['cards']; why = []
            if m['tp'] - m['inB'] < 8: why.append('room %d' % (m['tp'] - m['inB']))
            if min(x['h'] for x in cs) < 44: why.append('a choice under 44 px')
            if any(x['tl'] > 1 for x in cs): why.append('a name on two lines')
            if [x['dl'] > 0 for x in cs[:3]] != [True, True, True]: why.append('a line is hidden')
            if any(x['dl'] > 2 for x in cs): why.append('a line on three lines')
            if min([x['ts'] for x in cs if x['ts'] is not None] + [x['ds'] for x in cs if x['ds'] is not None]) < 4: why.append('under 4%% to spare: %s' % [(round(x['ts'] or 99, 1), round(x['ds'] or 99, 1)) for x in cs])
            if min(x['tsz'] for x in cs if x['tsz']) < 17 or min(x['dsz'] for x in cs if x['dsz']) < 15.5: why.append('small words')
            if m['sw'] > m['iw'] or min(x['left'] for x in cs) < 8 or max(x['right'] for x in cs) > m['iw'] - 8: why.append('sideways')
            if pg.errs: why.append('script error')
            if why: bad.append((s, why))
            await c.close()
        ok(not bad, f'at 16 iPhone sizes and at 375x676: everything fits above the bar, each choice is at least 44 px high, every name is on one line, the three lines show, 4% to spare on every line of words ({bad[:3]})')
        # the other looks: Dark cinema still shows the four choices; Classic pages are unchanged (the Introduction page shows)
        c, pg, f = await start(skin='dark'); await f.evaluate("PRES.show((PRES.titles?PRES.titles().indexOf('How can we help?'):3))"); await f.wait_for_timeout(900); m = await f.evaluate(READ)
        ok(m['n'] == 4 and m['tp'] - m['inB'] >= 8 and not pg.errs, 'Dark cinema: the four choices show and fit'); await c.close()
        c, pg, f = await start(skin='classic')
        ok(not await pg.evaluate("!!document.querySelector('#wel-ov.on')"), 'Classic pages: unchanged, the Introduction page shows'); await c.close()
        await b.close()
    print(f'\n{sum(R)} of {len(R)} passed'); sys.exit(0 if all(R) else 1)
asyncio.run(main())
