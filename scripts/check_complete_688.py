#!/usr/bin/env python3
"""The whole guide in one menu design: mock-ups 6.88 (boxes) and 6.89 (one list). David, 24 Dec 2026.
Every choosing screen: Support Contacts, the Troubleshooter, App Support, Troubleshooting, Getting set up; and one sign
per place (Your Health Visiting team = the NHS mark, How to sign in = the App icon) on Contents and the problem lists.
Must FAIL on mock-ups 6.85 / 6.87 and PASS on 6.88 / 6.89. Served over http. Chromium only: real Safari is not checked.
usage: python3 scripts/check_complete_688.py http://127.0.0.1:PORT/preview/mockup-6.88.html [quick]"""
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]; QUICK = 'quick' in sys.argv; R = []
def ok(c, m): R.append(bool(c)); print(('PASS ' if c else 'FAIL ') + m, flush=True)
SIZES = [(375, 548), (375, 647), (375, 635), (375, 768), (390, 664), (390, 797), (393, 659), (393, 793), (402, 681), (402, 814),
         (414, 715), (414, 848), (430, 740), (430, 873), (440, 763), (440, 896), (375, 676)]      # the last: David's iPhone 11 in Display Zoom
if QUICK: SIZES = [(375, 548), (414, 715), (375, 676)]
OLDC = ('54, 200, 145', '255, 181, 71', '166, 140, 246', '47, 168, 119', '230, 245, 236', '79, 166, 242')     # green, amber, purple, the green outline and tint, the part blue
SUP = [('Your Health Visiting team', 's5-hv', 'nhs'), ('NHS login Support', 's5-2', 'nhs'), ('GM Early Years App Support', 's5-gmdp', 'app'), ('Other formats', 'a11y', 'formats')]
LINES = "var lh=e=>parseFloat(getComputedStyle(e).lineHeight), vis=e=>!!(e&&e.offsetParent&&getComputedStyle(e).display!=='none'), lines=e=>vis(e)?Math.round(e.getBoundingClientRect().height/lh(e)):0;"
MENU = "()=>{" + LINES + """var sc=document.querySelector('.scr.on'); if(!sc) return null; var tp=document.getElementById('tp').getBoundingClientRect().top, cs=[...sc.querySelectorAll('.mnb')];
 return {n:cs.length, old:sc.querySelectorAll('.hc').length, room:tp-sc.querySelector('.in').getBoundingClientRect().bottom, sw:document.documentElement.scrollWidth, iw:innerWidth,
  cls:sc.className, rec:sc.innerText.split(/start here/i).length-1, blocks:sc.querySelectorAll('.mn-g').length, boxes:sc.querySelectorAll('.mn-bx').length, rows:sc.querySelectorAll('.mn-r').length,
  paint:[...sc.querySelectorAll('.mnw *')].map(e=>{var g=getComputedStyle(e);return g.backgroundImage+g.backgroundColor+g.boxShadow+g.color}).join(' '),
  cards:cs.map(c=>{var b=c.querySelector('b'),s=c.querySelector('small'),t=c.querySelector('.mn-t'),r=c.getBoundingClientRect();
   return {go:c.dataset.go,t:b?b.textContent:'',rec:c.classList.contains('rec'),h:r.height,tl:lines(b),dl:lines(s),tf:b?getComputedStyle(b).fontFamily:'',ic:t?[...t.classList].filter(x=>x!=='mn-t').join(' '):''}})}}"""
CARDS = "()=>{" + LINES + """var sc=document.querySelector('.scr.on'); if(!sc) return null; var tp=document.getElementById('tp').getBoundingClientRect().top, cs=[...sc.querySelectorAll('.hc')], hs=sc.querySelector('.hcs');
 return {n:cs.length, room:tp-sc.querySelector('.in').getBoundingClientRect().bottom, sw:document.documentElement.scrollWidth, iw:innerWidth, list:hs?getComputedStyle(hs).backgroundColor:'',
  ring:getComputedStyle(document.querySelector('.hd .rg-c')).stroke,
  cards:cs.map(c=>{var b=c.querySelector('.hc-t b'),s=c.querySelector('.hc-t small'),i=c.querySelector('.hc-i,.rd-n'),a=c.querySelector('.hc-a'),g=getComputedStyle(c),gi=i?getComputedStyle(i):null,ga=getComputedStyle(c,'::after');
   return {t:b?b.textContent:'',rec:c.classList.contains('rec'),h:c.getBoundingClientRect().height,tl:lines(b),tf:getComputedStyle(b).fontFamily,fw:getComputedStyle(b).fontWeight,
    bg:g.backgroundColor+' '+g.boxShadow, ic:gi?gi.backgroundImage+' '+gi.backgroundColor:'', aw:a?a.getBoundingClientRect().width:0, tag:ga.content!=='none'?ga.backgroundColor:''}})}}"""
PAGE = "id=>{" + LINES + """var s=document.getElementById(id), sc=s.querySelector('.scroll'), nb=s.querySelector('nav.bnav').getBoundingClientRect().top, li=[...s.querySelectorAll('.list a.li')].filter(function(e){return e.getBoundingClientRect().height>0}), cards=[...s.querySelectorAll('nav.card')].filter(function(e){return e.getBoundingClientRect().height>0});   /* from 6.90 the Contents page holds two lists (one is the Classic pages' own, hidden) */
 var bgOf=e=>getComputedStyle(e).backgroundColor, clear=c=>/rgba\\(.*, 0\\)|transparent/.test(c);
 return {on:s.classList.contains('on'), over:sc.scrollHeight-sc.clientHeight, room:nb-Math.max.apply(null,li.map(e=>e.getBoundingClientRect().bottom)), n:li.length,
  boxed:li.filter(e=>!clear(bgOf(e))).length, blocks:cards.filter(e=>!clear(bgOf(e))).length, minh:Math.min.apply(null,li.map(e=>e.getBoundingClientRect().height)),
  two:li.filter(e=>lines(e.querySelector('.ti'))>1).length,
  tiles:li.map(e=>({href:e.getAttribute('href'), nhs:!!e.querySelector('.t.logo .v5-nhs'), app:!!e.querySelector('.mk-app .v5-appi,.v5-appi')}))}}"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        async def start(size=(375, 676), skin=None):
            c = await b.new_context(viewport={'width': size[0], 'height': size[1]})
            if skin: await c.add_init_script("try{localStorage.setItem('gmey-skin','%s')}catch(e){}" % skin)
            pg = await c.new_page(); pg.errs = []; pg.on('pageerror', lambda e: pg.errs.append(str(e)))
            await pg.goto(URL + '#cover'); await pg.wait_for_timeout(900); return c, pg
        async def fr(pg, i):
            el = await pg.query_selector('#%s-ov iframe' % i); return await el.content_frame() if el else None
        async def go(pg, h, ms=2600): await pg.evaluate("h=>{location.hash='#'+h}", h); await pg.wait_for_timeout(ms)
        async def page(pg): return await pg.evaluate("(document.querySelector('section.screen.on')||{}).id")
        c, pg = await start()
        await go(pg, 'intro'); w = await fr(pg, 'wel'); await w.evaluate("PRES.show((PRES.titles?PRES.titles().indexOf('How can we help?'):3))"); await pg.wait_for_timeout(700)
        idea = await w.evaluate("(document.querySelector('.scr.on').className.match(/mnv-([abc])/)||[])[1]")
        ok(idea in ('a', 'c'), f'How can we help? is in one of the two designs (boxes or one list): {idea}')
        BOX = idea == 'a'; name = 'boxes' if BOX else 'one list'
        # ---------------------------------------------------------------- Support Contacts
        await go(pg, 's5', 3000); f = await fr(pg, 'sup'); m = await f.evaluate(MENU) if f else None; cs = m['cards'] if m else []
        ok(m and m['n'] == 4 and m['old'] == 0, f"Support Contacts is drawn in the new design: four choices, none of the old cards ({m and (m['n'], m['old'])})")
        if not (m and m['n'] == 4):
            print(f'\n{sum(R)} of {len(R)} passed'); await b.close(); sys.exit(1)
        ok([(x['t'], x['go'], x['ic']) for x in cs] == SUP, f"its four choices, in order, with their signs: NHS, NHS, the App icon, Other formats ({[(x['t'], x['ic']) for x in cs]})")
        ok([x['rec'] for x in cs] == [True, False, False, False] and m['rec'] == 1, f"Start here marks Your Health Visiting team only, and is shown once ({m['rec']})")
        ok((m['boxes'] == 4 and m['rows'] == 0) if BOX else (m['blocks'] == 2 and m['rows'] == 4), f"{name}: " + ('four boxes' if BOX else 'four rows in two white blocks') + f" ({m['boxes']}, {m['blocks']}, {m['rows']})")
        ok(not any(x in m['paint'] for x in OLDC), 'no green, amber or purple is left on its choices')
        ok(all('Source Sans 3' in x['tf'] for x in cs) and all(x['tl'] == 1 for x in cs) and all(x['dl'] in (1, 2) for x in cs), 'every name is in Source Sans 3 and on one line, with its line underneath')
        for t, go_, _ in SUP:
            await f.click('.scr.on .mnb[data-go="%s"]' % go_); await pg.wait_for_timeout(2800)
            at = await page(pg); ok(at == go_, f'“{t}” opens {go_} ({at})')
            await go(pg, 's5', 2800); f = await fr(pg, 'sup')
            ok(await pg.evaluate("!!document.querySelector('#sup-ov.on')") and await f.evaluate("document.querySelectorAll('.scr.on .mnb').length") == 4, f'back from {go_}: Support Contacts again')
        await f.click('#nn'); await pg.wait_for_timeout(2800)
        ok(await page(pg) == 's5-hv', f'Next on Support Contacts takes Start here: Your Health Visiting team ({await page(pg)})')
        # ---------------------------------------------------------------- the Troubleshooter
        await go(pg, 'signin', 3000); f = await fr(pg, 'sig'); m = await f.evaluate(CARDS); cs = m['cards']
        ok(m['n'] == 2 and [x['t'] for x in cs] == ['Before you sign in', 'How to sign in'], f"the Troubleshooter's two parts ({[x['t'] for x in cs]})")
        ok(all('Source Sans 3' in x['tf'] and x['fw'] == '700' and x['tl'] == 1 for x in cs), 'their names are in Source Sans 3 700, on one line')
        ok(all('163, 18, 79' in x['ic'] for x in cs), 'their numbers stand on the App’s magenta')
        ok(cs[0]['rec'] and '163, 18, 79' in cs[0]['tag'] and not any(o in ' '.join(x['bg'] + x['ic'] + x['tag'] for x in cs) for o in OLDC), 'Start here is magenta, and no green, amber or yellow is left on a first visit')
        ok(all(0 < x['aw'] <= 16 for x in cs), 'a plain chevron, no arrow circle')
        ok(('255, 255, 255' in m['list']) != BOX, f"{name}: " + ('each part is its own box' if BOX else 'the two parts are rows in one white block'))
        await f.click('.scr.on .hc[data-go="bys"]'); await pg.wait_for_timeout(3000); ok(await page(pg) == 'bys', f'Before you sign in opens ({await page(pg)})')
        # ---------------------------------------------------------------- App Support
        await go(pg, 's5-gmdp', 3000); f = await fr(pg, 'gmd'); await f.evaluate("PRES.show(0)"); await pg.wait_for_timeout(1200); m = await f.evaluate(CARDS); cs = m['cards']
        ok(m['n'] == 3 and all('Source Sans 3' in x['tf'] for x in cs), f"App Support's three choices are in Source Sans 3 ({m['n']})")
        ok(all('212, 48, 108' in x['ic'] for x in cs) and not any(o in ' '.join(x['bg'] + x['ic'] for x in cs) for o in OLDC) and '166, 140, 246' not in m['ring'], 'their signs and the title’s ring are the App’s magenta, not blue, green, amber or purple')
        ok(('255, 255, 255' in m['list']) != BOX, f"{name}: " + ('each choice is its own box' if BOX else 'the three choices are rows in one white block'))
        await f.click('.scr.on .hc'); await pg.wait_for_timeout(1500); ok(await f.evaluate("PRES.answering()"), 'a choice opens its answer')
        tf = await f.evaluate("getComputedStyle(document.querySelector('.scr.on .tile b')).fontFamily"); ok('Source Sans 3' in tf, 'the answer’s tiles are in the same letters')
        # ---------------------------------------------------------------- the fixed pages
        await go(pg, 'contents'); m = await pg.evaluate(PAGE, 'contents'); T = {t['href']: t for t in m['tiles']}
        ok((T.get('#hv') or T['#s5-hv'])['nhs'] and T['#s3']['app'] and not T['#s4']['nhs'] and not T['#s4']['app'], 'Contents: Your Health Visiting team has the NHS mark, How to sign in the App icon')
        await go(pg, 's4-gm'); m = await pg.evaluate(PAGE, 's4-gm'); T = {t['href']: t for t in m['tiles']}
        ok(T['#s5-hv']['nhs'] and sum(t['nhs'] for t in m['tiles']) == 1, 'GM Early Years App: only its Your Health Visiting team row has the NHS mark')
        await go(pg, 's4'); m = await pg.evaluate(PAGE, 's4')
        ok(m['n'] == 5 and ((m['boxed'] == 5 and m['blocks'] == 0) if BOX else (m['boxed'] == 0 and m['blocks'] == 1)), f"Troubleshooting, {name}: " + ('five boxes' if BOX else 'five rows in one white block') + f" ({m['boxed']}, {m['blocks']})")
        await go(pg, 's4-set'); m = await pg.evaluate(PAGE, 's4-set')
        ok(m['n'] == 3 and ((m['boxed'] == 3 and m['blocks'] == 0) if BOX else (m['boxed'] == 0 and m['blocks'] == 2)) and m['minh'] >= 70, f"Getting set up, {name}: " + ('three boxes' if BOX else 'three larger rows in two white blocks') + f" ({m['boxed']}, {m['blocks']}, {round(m['minh'])})")
        ok(not pg.errs, f'no script errors ({pg.errs[:2]})'); await c.close()
        # ---------------------------------------------------------------- every size: every one of these screens fits
        bad = []
        for s in SIZES:
            c, pg = await start(s)
            for h, i, read in (('s5', 'sup', MENU), ('signin', 'sig', CARDS), ('s5-gmdp', 'gmd', CARDS)):
                await go(pg, h, 2600); f = await fr(pg, i)
                if i == 'gmd': await f.evaluate("PRES.show(0)"); await pg.wait_for_timeout(900)
                m = await f.evaluate(read); why = []
                if m['room'] < 8: why.append('room %d' % m['room'])
                if min(x['h'] for x in m['cards']) < 44: why.append('under 44 px')
                if m['sw'] > m['iw']: why.append('sideways')
                if i != 'gmd' and any(x['tl'] > 1 for x in m['cards']): why.append('a name on two lines')
                if why: bad.append((s, h, why))
            for h in ('s4', 's4-set', 'contents', 's4-gm', 's4-nhs'):
                await go(pg, h, 1700); m = await pg.evaluate(PAGE, h); why = []
                if not m['on']: why.append('not shown')
                if m['over'] > 1: why.append('scrolls by %d' % m['over'])
                if m['room'] < 2: why.append('room %d' % m['room'])      # 6.85 itself has under 4 px on one page at one size
                if m['minh'] < 40: why.append('row %d px' % m['minh'])
                if h in ('s4', 's4-set') and m['two']: why.append('a name on two lines')
                if why: bad.append((s, h, why))
            if pg.errs: bad.append((s, 'script error', pg.errs[:1]))
            await c.close()
        ok(not bad, f'at {len(SIZES)} iPhone sizes Support Contacts, the Troubleshooter, App Support, Troubleshooting, Getting set up, Contents and the two problem lists all fit one screen ({bad[:4]})')
        # ---------------------------------------------------------------- Classic pages: Troubleshooting and Getting set up are as they were
        c, pg = await start(skin='classic'); await go(pg, 's4'); m4 = await pg.evaluate(PAGE, 's4'); await go(pg, 's4-set'); ms = await pg.evaluate(PAGE, 's4-set')
        ok(m4['boxed'] == 5 and m4['blocks'] == 0 and ms['boxed'] == 0 and ms['blocks'] == 2, f"Classic pages: Troubleshooting is still five boxes and Getting set up still rows ({m4['boxed']}, {ms['boxed']})"); await c.close()
        await b.close()
    print(f'\n{sum(R)} of {len(R)} passed'); sys.exit(0 if all(R) else 1)
asyncio.run(main())
