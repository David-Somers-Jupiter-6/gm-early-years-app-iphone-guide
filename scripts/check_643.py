"""6.43: one check for each review point in the build. Every line must FAIL on mock-up 6.37 and PASS on 6.43
(from 6.62 the block numbers follow How to sign in's seven steps, so run it on 6.55 or later)
(run it on both: python3 scripts/check_643.py URL). Served over http with Range support (the step videos).
usage: python3 scripts/check_643.py http://127.0.0.1:PORT/preview/index.html"""
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]; R = []
def ok(c, m): R.append(bool(c)); print(('PASS ' if c else 'FAIL ') + m)
NO = "()=>{var b=[...document.querySelectorAll('button.op')].filter(a=>a.offsetParent&&/^No/.test(a.textContent.trim()))[0]; if(b){b.click();return true} return false}"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        async def page(skin='pro', size=(414, 715)):
            c = await b.new_context(viewport={'width': size[0], 'height': size[1]})
            if skin is not None: await c.add_init_script("try{if(!sessionStorage.getItem('__t')){sessionStorage.setItem('__t','1');localStorage.setItem('gmey-skin','%s')}}catch(e){}" % skin)
            pg = await c.new_page(); pg.errs = []; pg.on('pageerror', lambda e: pg.errs.append(str(e)))
            await pg.goto(URL + '#cover'); await pg.wait_for_timeout(1200); return pg
        async def go(pg, h, w=900): await pg.evaluate("h=>{location.hash='#'+h}", h); await pg.wait_for_timeout(w)
        async def fr(pg, ov):
            el = await pg.query_selector(f'#{ov}-ov iframe'); return await el.content_frame()
        async def cur(pg): return await pg.evaluate("(document.querySelector('section.screen.on')||{}).id")
        async def doc(pg, i): return await pg.evaluate("i=>JSON.parse(document.getElementById(i).textContent)", i)
        T = "(sel)=>{var e=document.querySelector(sel);return e?e.textContent.replace(/\\s+/g,' ').trim():null}"
        pg = await page()
        # ---- A2
        t = await pg.evaluate(T, '#privacy .scroll')
        ok(t and 'The guide remembers the look you chose and which steps you have done, on this iPhone only. Nothing is sent to us.' in t and 'cleared when you close' not in t, 'A2 Your privacy says what the guide keeps')
        await go(pg, 'settings')
        await pg.evaluate("()=>{['gmey-how-to-sign-in','gmey-check-nhs-login','gmey-install-app'].forEach(k=>localStorage.setItem(k,'{\"v\":1}'))}")
        has = await pg.query_selector('#set-clear')
        if has: await pg.click('#set-clear'); await pg.wait_for_timeout(300)
        st = await pg.evaluate("()=>[['gmey-how-to-sign-in','gmey-check-nhs-login','gmey-install-app'].map(k=>localStorage.getItem(k)),localStorage.getItem('gmey-skin')]")
        ok(has and st[0] == [None, None, None] and st[1] == 'pro', f'A2 Clear my answers forgets the three sets of answers and keeps the look {st}')
        ok(has and await pg.evaluate("()=>{var b=document.getElementById('set-clear');return getComputedStyle(b.querySelector('.set-c1')).display!=='none'&&document.getElementById('set-cleared').textContent==='Your answers have been cleared.'}"), 'A2 the button says Answers cleared (and it is read out)')
        # ---- A3
        p0 = await page(skin=None)
        ok(await p0.evaluate("document.documentElement.getAttribute('data-skin')") == 'pro', 'A3 a new visitor gets Professional')
        await go(p0, 'intro', 2500); f = await fr(p0, 'wel')
        ok(f and await f.evaluate("document.documentElement.getAttribute('data-skin')") == 'pro', 'A3 the Welcome opens in Professional for a new visitor')
        await go(p0, 'settings'); d = await p0.query_selector('#settings .set-o[data-look="dark"]')
        if d: await d.click(); await p0.wait_for_timeout(300); await p0.reload(); await p0.wait_for_timeout(1200)
        ok(d and await p0.evaluate("[document.documentElement.getAttribute('data-skin'),localStorage.getItem('gmey-skin')]") == [None, 'dark'], 'A3 Dark cinema can still be chosen and is kept after closing')
        await p0.context.close()
        # ---- A5
        c = await pg.evaluate("()=>({l:[...document.querySelectorAll('#contents h2.lbl')].map(e=>e.textContent),r:[...document.querySelectorAll('#contents .card a')].map(a=>[a.getAttribute('href'),(a.querySelector('.ti')||a).textContent.trim()])})")
        ok(c['l'] == ['Start here', 'The guide in 3 stages', 'About'] and c['r'][:6] == [['#cover', 'Cover page'], ['#intro', 'Welcome'], ['#hv', 'Your Health Visiting team'], ['#s3', '1 · How to sign in'], ['#s4', '2 · Troubleshooting'], ['#s5', '3 · Support Contacts']], f'A5 Contents: three stages, Your Health Visiting team under Start here {c["r"][:6]}')
        sts = await pg.evaluate("()=>[...new Set([...document.querySelectorAll('.eyt-st')].map(e=>e.textContent.trim()).filter(t=>/^Stage/.test(t)).map(t=>t.replace(/ · .*$/,'')+' · '+(/GM Early|NHS login|Troubleshooting|Getting set up|Installing/.test(t)?'T':/How to sign in/.test(t)?'H':'S')))].sort()")
        ok(sts == ['Stage 1 · H', 'Stage 2 · T', 'Stage 3 · S'], f'A5 stage labels: 1 How to sign in, 2 Troubleshooting, 3 Support Contacts {sts}')
        sg = await doc(pg, 'sig-doc')
        ok('two short parts' in sg and 'two short stages' not in sg and '"Stage 1"' not in sg, 'A5 Let’s sign in says two short parts')
        w = await pg.evaluate("()=>{var s=document.getElementById('s4-activation-2');return [[...s.querySelectorAll('.scroll a')].map(a=>a.getAttribute('href')),s.querySelector('.pbtn').textContent.trim()]}")
        ok('#bys' not in w[0] and '#s3' in w[0] and w[1] == 'Go to How to sign in', f'A5 While you wait points to How to sign in {w}')
        # ---- B6
        bad = []
        for m in ['contents', 's4', 's4-nhs', 's4-gm', 's4-set']:
            await go(pg, m, 500)
            v = await pg.evaluate("m=>{var s=document.getElementById(m);return [[...s.querySelectorAll('.bnav .nav-btn')].filter(a=>{var c=getComputedStyle(a),r=a.getBoundingClientRect();return c.visibility!=='hidden'&&c.display!=='none'&&r.width>0}).map(a=>a.textContent.trim()),s.querySelector('.bnav .eyt-hint span').textContent]}", m)
            if v != [['Back'], 'Tap where you want to go']: bad.append((m, v))
        ok(not bad, f'B6 the five menus have Back only and say Tap where you want to go {bad}')
        # ---- C6, C3, B7 (fixed pages)
        n = await pg.evaluate("()=>({l:[...document.querySelectorAll('#s4-nhs h2.lbl')].map(e=>e.textContent),f:[...document.querySelector('#s4-nhs nav.card').querySelectorAll('a')].map(a=>a.getAttribute('href'))})")
        ok(n['l'] == ['Check first', 'Problems', 'Support Contacts'] and n['f'] == ['#step-a'], f'C6 Check your NHS login in its own block, Check first {n}')
        names = await pg.evaluate("()=>['s4-pw','s4-email','s4-mobile','s4-who','s4-2','s4-1b','s4-problems'].map(i=>{var s=document.getElementById(i),a=document.querySelector('.card a.li[href=\"#'+i+'\"] .ti');return [a.textContent,s.querySelector('.tx-n').textContent,s.querySelector('.tx-o').textContent,s.getAttribute('data-title')]})")
        ok(all(len(set(x)) == 1 for x in names), f'C3 one name on the list, the title and for Search: {[x[0] if len(set(x))==1 else x for x in names]}')
        a = await pg.evaluate("()=>{var s=document.getElementById('s4-appcode');if(!s)return null;var q=x=>[...s.querySelectorAll(x)].map(e=>e.textContent.replace(/\\s+/g,' ').trim());return {t:s.querySelector('.tx-n').textContent,sub:s.querySelector('.nt-s').textContent,ok:q('.ok'),sub3:q('.ir .sub'),p:q('.ir p'),b:[...s.querySelectorAll('.scroll a')].map(a=>[a.textContent.replace(/\\s+/g,' ').trim(),a.getAttribute('href').slice(0,7)]),row:(document.querySelector('#s4-gm a[href=\"#s4-appcode\"] .ti')||{}).textContent,n:s.querySelector('.count').textContent}}")
        ok(a and a['t'] == 'No App code' and a['sub'] == 'GM Early Years App' and a['ok'] == ['This can be put right.'] and a['sub3'] == ['The issue', 'Who can help', 'What to do']
           and a['p'][0] == 'The issueYou tapped Send Code, but the code from the GM Early Years App did not arrive.' and a['p'][1].startswith('Who can helpGM Early Years App Support') and 'They can check how your account is set up.' in a['p'][1]
           and a['p'][2] == 'What to doEmail GM Early Years App Support. They will check that your account holds only your own contact details. If it does not, they will ask you to contact your Health Visiting team.'
           and a['b'][0][0].startswith('Email GM Early Years App Support') and a['b'][0][1] == 'mailto:' and a['b'][1] == ['Your Health Visiting team', '#s5-hv'] and a['row'] == 'No App code' and a['n'] == '41 / 55', f'B7 the No App code page has the agreed words, both buttons and its row {a}')
        ok('The videos still need a signal.' in (await pg.evaluate(T, '#a2hs .scroll') or ''), 'B8 Add to Home Screen says the videos need a signal')
        ok(await pg.evaluate(T, '#s4 .lead') == 'Something not working? Find it here.', 'C1 Troubleshooting: Something not working? Find it here.')
        # ---- C4 and Search names
        await go(pg, 'search', 600)
        async def find(q):
            await pg.fill('#srch-q', q); await pg.wait_for_timeout(600)
            return await pg.evaluate("()=>[...document.querySelectorAll('#srch-res .srch-row')].map(r=>[r.querySelector('.srch-s').textContent,r.querySelector('.srch-t').textContent])")
        r = await find('password'); secs = sorted(set(x[0] for x in r))
        ok(r and all(x in ('Start here', 'How to sign in', 'Troubleshooting', 'Support Contacts', 'About this guide', 'Settings') for x in secs), f'C4 Search results carry the Contents names {secs}')
        r2 = await find('send code'); ok(['Troubleshooting', 'No App code'] in r2, f'B7 searching "send code" finds No App code {[x[1] for x in r2]}')
        r3 = await find('mobile number'); ok(any(x[1].replace(' ', '').lower() == 'newmobilenumber' for x in r3), 'C3 Search shows the same name as the list (New mobile number)')
        await find('qqzzxx'); ok(await pg.evaluate("()=>[...document.querySelectorAll('#search .srch-nb')].map(a=>a.textContent)") == ['Troubleshooting', 'Still need help?'], 'C4 the no-results button reads Troubleshooting')
        # ---- the presentations' words (C1, B5, B7)
        h = await doc(pg, 'hsi-doc'); cn = await doc(pg, 'cnl-doc')
        ok("title:'Email and password'" in h and "title:'Email and password'" in cn and 'Enter credentials' not in h + cn, 'C1 Email and password (How to sign in step 3, Check your NHS login step 2)')
        ok(h.count('then tap the code shown above the keyboard.') == 2 and cn.count('then tap the code shown above the keyboard.') == 1 and 'then tap your code' not in h + cn, 'C1 tap the code shown above the keyboard')
        ok("Tap [Accept all cookies], or choose your own." in h and 'Or choose your own cookies' not in h, 'C1 Tap Accept all cookies, or choose your own.')
        ok('NHS login won’t let me in' in h and 'NHS login won’t let me in' in cn and 'It won’t let me sign in' not in h + cn, 'C1 NHS login won’t let me in')
        ok('Shared phone' not in h and 'Not now' not in cn and 'tap Yes instead' not in cn and "Tap [Yes, trust this device], then tap [Continue]." in h and "Tap [Yes, trust this device], then tap [Continue]." in cn, 'B5 Yes, trust this device in both, no shared-phone tips')
        # ---- journeys in How to sign in: B4, B7, C2
        await go(pg, 's3', 3000); f = await fr(pg, 'hsi')
        async def answer_no(block):
            await f.evaluate("b=>PRES.go(b,0,null,true)", block); await pg.wait_for_timeout(3800); await f.evaluate(NO); await pg.wait_for_timeout(2500)
            return await f.evaluate("()=>[...document.querySelectorAll('a.bt')].filter(a=>getComputedStyle(a).visibility==='visible').map(a=>[(a.querySelector('.bt-l')||a).textContent.trim(),a.getAttribute('href').split('#')[1],(a.querySelector('svg')||{}).innerHTML||''])")
        def plain(x): return 'M5 12h13' in x and 'M14 4h6v6' not in x      # the plain arrow, not the box-and-arrow
        l3 = await answer_no(9)
        ok(len(l3) == 2 and all(plain(x[2]) for x in l3), f'C2 links that stay in the guide have the plain arrow {[x[0] for x in l3]}')
        await f.evaluate("()=>{[...document.querySelectorAll('a.bt')].filter(a=>getComputedStyle(a).visibility==='visible'&&/forgotten/.test(a.textContent))[0].click()}"); await pg.wait_for_timeout(1500)
        hint = await pg.evaluate(T, '#s4-pw .bnav .eyt-hint span')
        ok(await cur(pg) == 's4-pw' and hint == 'Tap Done to go back to signing in', f'B4 a help page opened from a step says: {hint}')
        await pg.click('#s4-pw .bnav .nav-done'); await pg.wait_for_timeout(2200)
        ok(await cur(pg) == 's3' and await pg.evaluate("!!document.querySelector('#hsi-ov.on')"), 'B4 and Done does go back to the step')
        await go(pg, 's4-nhs', 700); await pg.click('#s4-nhs a[href="#s4-pw"]'); await pg.wait_for_timeout(800)
        ok(await pg.evaluate(T, '#s4-pw .bnav .eyt-hint span') == 'Tap Done to go back to the list' and 'B4' and hint == 'Tap Done to go back to signing in', 'B4 opened from the list, it says back to the list again')
        await go(pg, 's3', 3000); f = await fr(pg, 'hsi'); l5 = await answer_no(18)   # 6.55: seven steps, the App code question is block 18
        ok(['No App code arrived', 's4-appcode'] in [x[:2] for x in l5], f'B7 step 6 (App code): No App code arrived {[x[:2] for x in l5]}')
        tgt = [x for x in l5 if x[1] == 's4-appcode']
        if tgt:
            await f.evaluate("()=>{[...document.querySelectorAll('a.bt')].filter(a=>getComputedStyle(a).visibility==='visible'&&/No App code/.test(a.textContent))[0].click()}"); await pg.wait_for_timeout(1500)
            at = await cur(pg); await pg.click('#s4-appcode .bnav .nav-done'); await pg.wait_for_timeout(2200)
        ok(tgt and at == 's4-appcode' and await cur(pg) == 's3', 'B7 it opens No App code, and Done goes back to the step')
        await f.evaluate("()=>PRES.go(PRES.B.length-1,9,null,false)"); await pg.wait_for_timeout(900)
        g = await f.evaluate("()=>[...document.querySelectorAll('a')].filter(a=>a.offsetParent&&/^(Get help|Something went wrong)/.test(a.textContent.trim())).map(a=>a.querySelector('svg').innerHTML)")
        ok(g and all(plain(x) for x in g), f'C2 Get help on the results (from 6.66: Something went wrong on the last screen) has the plain arrow ({len(g)} shown)')
        # ---- B5: the Check your NHS login video
        await go(pg, 'step-a', 3000); f = await fr(pg, 'cnl'); await f.evaluate("()=>PRES.go(11,2.6,null,false)"); await pg.wait_for_timeout(1500)
        v = await f.evaluate("()=>{var v=[...document.querySelectorAll('video')].filter(v=>/g-nhs-4/.test(v.currentSrc||v.src))[0];return v?[(v.currentSrc||v.src).split('/').pop().split('?')[0],v.readyState,Math.round(v.duration*10)/10]:null}")
        ok(v and v[0] == 'g-nhs-4b.mp4' and v[1] >= 1 and v[2] == 9.4, f'B5 Check your NHS login step 4 plays the video that taps Yes {v}')
        # ---- C7
        await go(pg, 'how', 2500); f = await fr(pg, 'wel'); seen = None
        for _ in range(80):
            await pg.wait_for_timeout(500)
            if await f.evaluate("()=>[...document.querySelectorAll('.tourtag.on')].map(t=>t.textContent).join()") == 'Contents':
                seen = await f.evaluate("()=>getComputedStyle(document.getElementById('bx'),'::after').visibility"); break
        ok(seen == 'hidden', f'C7 Using this guide: the yellow Contents label no longer sits on the word ({seen})')
        ok(not pg.errs, f'no script errors {pg.errs}')
        print(f'{sum(R)}/{len(R)} pass'); await b.close()
asyncio.run(main())
