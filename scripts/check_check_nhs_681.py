#!/usr/bin/env python3
"""Check your NHS login in How to sign in's new design (mock-up 6.81): one page, the box at the end of each step asks and
waits, step 1's box has the button that opens NHS login, No opens one plain list whose rows open help pages and come
back, the end goes back to where you came from. Must fail on the mock-up before.
usage: python3 scripts/check_check_nhs_681.py http://127.0.0.1:PORT/preview/mockup-6.81.html [quick]
Served over http with Range support (the videos). Chromium only: real Safari is not checked here."""
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]; QUICK = len(sys.argv) > 2
SIZES = [(375, 676), (414, 715), (414, 848), (375, 548)]   # David's iPhone 11 in Display Zoom; iPhone 11 Safari; Home Screen; the SE in Safari
if QUICK: SIZES = SIZES[:1]
WANT = [   # question, [first words of each choice, the page it opens]
 ('Does it show this screen?', [('I don’t have an NHS login yet', 's4-setup'), ('None of these', 's5-2')]),
 ('Does it show this screen?', [('I’ve forgotten my password', 's4-pw'), ('NHS login shows an error', 's4-cannot'), ('None of these', 's5-2')]),
 ('Did your security code work?', [('No code arrived', 's4-code'), ('My mobile number has changed', 's4-mobile'), ('None of these', 's5-2')]),
 ('Does it show this screen?', [('Still need help?', 's5-2')]),
 ('Are your details right?', [('My name has changed', 's4-name'), ('They are different in the App', 's4-problems')]),
 ('Are your details right?', [('My mobile number has changed', 's4-mobile'), ('I can’t open that email', 's4-email')]),
]
res = []
def ok(name, cond, detail=''):
    res.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name + ((' :: ' + str(detail)[:260]) if not cond else ''), flush=True)

SEEN = '''()=>{ function R(e){var r=e.getBoundingClientRect(); return [r.left,r.top,r.right,r.bottom].map(function(v){return Math.round(v*10)/10})}
 function shown(e){ if(!e) return false; var c=getComputedStyle(e), r=e.getBoundingClientRect(); return c.visibility!=='hidden'&&c.display!=='none'&&parseFloat(c.opacity)>.5&&r.width>0; }
 var ps=[...document.querySelectorAll('.ps')].filter(function(e){return getComputedStyle(e).visibility!=='hidden'}).pop(); if(!ps) return null;
 var bx=ps.querySelector('.in6'), wh=ps.querySelector('.wh7'), phn=ps.querySelector('.phn'), lk=ps.querySelector('.lk7'), o={};
 o.box=shown(bx)?R(bx):null; o.phn=R(phn); o.vid=R(ps.querySelector('video')); o.tp=R(document.querySelector('#tp'));
 o.q=bx&&shown(bx.querySelector('.q7b'))?bx.querySelector('.q7b').textContent:''; o.turn=bx&&shown(bx.querySelector('.yt7'))?bx.querySelector('.yt7').textContent.trim():'';
 o.yn=bx?[...bx.querySelectorAll('.a7')].filter(shown).map(function(e){return {t:e.textContent,r:R(e),tab:e.tabIndex}}):[];
 o.watch=bx?[...bx.querySelectorAll('.gp7 button')].filter(shown).map(function(e){return {t:e.textContent,r:R(e)}}):[];
 o.lk=shown(lk)?{t:lk.textContent.trim(),href:lk.getAttribute('href'),target:lk.getAttribute('target'),r:R(lk),tab:lk.tabIndex}:null;
 o.over=bx&&shown(bx)?[...bx.querySelectorAll('.yt7 span,.q7a,.q7b,.a7,.lk7 span,.gp7 button span,.gp7 button small')].filter(shown).filter(function(e){ var c=e.closest('button,a,.yt7,.q7')||e, w=c.clientWidth-parseFloat(getComputedStyle(c).paddingLeft)-parseFloat(getComputedStyle(c).paddingRight); var rg=document.createRange(); rg.selectNodeContents(e); var m=0; [...rg.getClientRects()].forEach(function(x){m=Math.max(m,x.width)}); return m>w+.5; }).map(function(e){return e.textContent.slice(0,24)}):[];
 o.list=shown(wh)?{r:R(wh),h:wh.querySelector('h3').textContent,rows:[...wh.querySelectorAll('.wr7:not(.ok7)')].map(function(a){return {t:a.querySelector('b').textContent,href:a.getAttribute('href'),r:R(a)}})}:null;
 o.next=document.querySelector('#nn span').textContent; o.hh=ps.querySelector('.hh .vh').textContent; o.hs=[...ps.querySelectorAll('.hs>span')].filter(shown).map(function(e){return e.textContent});
 return o; }'''

async def run(b, W, H):
    T = f'{W}x{H} '
    c = await b.new_context(viewport={'width': W, 'height': H}); pg = await c.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(URL + '#cover'); await pg.wait_for_timeout(700); await pg.evaluate("localStorage.clear();sessionStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(900)
    async def fr(i='cnl'):
        el = await pg.query_selector(f'#{i}-ov iframe'); return await el.content_frame() if el else None
    async def page(): return await pg.evaluate("[(document.querySelector('.stage>.screen.on')||{}).id,[...document.querySelectorAll('[id$=\"-ov\"].on')].map(e=>e.id.replace('-ov','')).pop()||'']")
    async def tap(sel, ms=3200): await pg.locator('.stage>.screen.on ' + sel).locator('visible=true').first.click(timeout=4000); await pg.wait_for_timeout(ms)
    await pg.evaluate("location.hash='#s4'"); await pg.wait_for_timeout(1200); await tap("a[href='#s4-nhs']", 1500); await tap("a[href='#step-a']", 6500)
    h = await fr()
    try: ts = await h.evaluate("PRES.ts()")
    except Exception as e: ts = 'no PRES.ts: ' + str(e)[:60]
    ok(T + 'Check your NHS login is in the new design and asks after each step', ts is True, ts)
    if ts is not True:
        await c.close(); return
    async def at(): return await h.evaluate("(()=>{var b=PRES.B[PRES.state.b];return {k:b.k,p:b.p,asking:PRES.asking(),list:PRES.wh()}})()")
    async def ask(p, ms=2700):
        v = await h.evaluate(f"PRES.B.findIndex(x=>x.k==='vd'&&x.p==={p})"); await h.evaluate(f"PRES.go({v},PRES.VL+PRES.total({p})+.05,null,true)"); await pg.wait_for_timeout(ms)
    async def click(sel, ms=1800): await h.locator(sel).locator('visible=true').first.click(timeout=4000); await pg.wait_for_timeout(ms)

    # ---------- 1. the first screen ----------
    o = await h.evaluate("({h:[...document.querySelectorAll('#pre .hh')].pop().textContent, s:document.querySelector('#pre .hs span').textContent, pts:[...document.querySelectorAll('#pre .pr-p')].filter(e=>getComputedStyle(e).display!=='none').map(e=>e.querySelector('.vh').textContent), kinds:PRES.B.map(x=>x.k).join(' ')})")
    ok(T + 'first screen: Check NHS login, 3 things to know, three points', o['h'].strip().lower() == 'check nhs login' and o['s'].lower() == '3 things to know' and len(o['pts']) == 3 and 'After each one, we ask if it worked' in o['pts'][1], o)
    NP = o['kinds'].count('vd')   # six steps to mock-up 6.83; five from 6.84 (the Contact details step is gone)
    ok(T + 'five or six steps, each a card-less change of words then its video; no separate question pages', NP in (5, 6) and o['kinds'] == 'ag ' + ' '.join(['ti vd'] * NP) + ' end', o['kinds'])
    # ---------- 2. one page: the phone stays where it is from step to step ----------
    await click('#nn', 4500); a = await h.evaluate(SEEN); hv = None
    DOF = await h.evaluate("!!document.querySelector('a.dk7')")   # from mock-up 6.96 step 1 starts with its line and its button, and the phone comes with the question
    if DOF: await ask(0); a = await h.evaluate(SEEN)
    hs = await fr('hsi')
    ok(T + f'step 1 is titled Open NHS login, Step 1 of {NP}', a['hh'] == 'Step 1: Open NHS login' and a['hs'] and a['hs'][0].lower() == f'step 1 of {NP}', [a['hh'], a['hs']])
    # ---------- 3. each step's box ----------
    phn0 = a['phn']
    for p, (q, rows) in enumerate(WANT[:NP]):
        await ask(p); s = await h.evaluate(SEEN); st = await at()
        ok(T + f'step {p+1}: the box says Your turn and asks “{q}”, and waits', s['turn'] == 'Your turn' and s['q'] == q and st['asking'] is True and s['next'] == 'Skip', [s['turn'], s['q'], st, s['next']])
        ok(T + f'step {p+1}: Yes and No are at least 44 px tall and side by side', len(s['yn']) == 2 and all(y['r'][3] - y['r'][1] >= 44 for y in s['yn']) and abs(s['yn'][0]['r'][1] - s['yn'][1]['r'][1]) < 1, s['yn'])
        ok(T + f'step {p+1}: the box is no taller than the phone and stands above the bar; no words spill', s['box'] and s['box'][3] <= s['phn'][3] + 1 and s['box'][3] < s['tp'][1] and not s['over'], [s['box'], s['phn'], s['tp'], s['over']])
        ok(T + f'step {p+1}: the phone is where it was on step 1 (one page)', all(abs(s['phn'][k] - phn0[k]) < 1 for k in range(4)), [phn0, s['phn']])
        if p == 0 and not DOF:
            k = s['lk']
            ok(T + 'step 1: the box has the button Open NHS login (opens the NHS login website in Safari), at least 44 px tall', bool(k) and k['t'] == 'Open NHS login' and k['href'] == 'https://settings.login.nhs.uk/' and k['target'] == '_blank' and k['r'][3] - k['r'][1] >= 44 and k['tab'] == 0, k)
            ok(T + 'step 1: Watch again is there', any(w['t'].startswith('Watch again') for w in s['watch']), s['watch'])
        else:
            ok(T + f'step {p+1}: no button to NHS login; Watch again and Watch slowly', s['lk'] is None and len(s['watch']) == 2, [s['lk'], s['watch']])
        await click(".a7[data-yn='0']"); s = await h.evaluate(SEEN)
        got = [(r['t'], r['href'].split('#')[-1]) for r in s['list']['rows']] if s['list'] else []
        ok(T + f'step {p+1}: No opens What happened? with the agreed choices', s['list'] and s['list']['h'] == 'What happened?' and got == rows, got)
        ok(T + f'step {p+1}: the list stands above the bar, rows at least 44 px', bool(s['list']) and s['list']['r'][3] < s['tp'][1] and all(r['r'][3] - r['r'][1] >= 44 for r in s['list']['rows']), s['list'])
        if p in (1, 4):   # a row opens its help page; Done there comes back to this step's question
            await h.locator('a.wr7:not(.ok7)').locator('visible=true').first.click(); await pg.wait_for_timeout(3200); here = await page()
            try: await tap('nav.bnav a.nav-done')
            except Exception: await tap('nav.bnav a.nav-back')
            back = await page(); st = await at() if back[1] == 'cnl' else {}
            ok(T + f'step {p+1}: its first choice opens {rows[0][1]}; Done there comes back to step {p+1}’s question', here[0] == rows[0][1] and back == ['step-a', 'cnl'] and st.get('p') == p and st.get('asking') is True, [here, back, st])
        else:
            await click('#nb', 1200)
        await click(".a7[data-yn='1']", 1800)
    # ---------- 4. the end ----------
    await pg.wait_for_timeout(4200)
    e = await h.evaluate("({k:PRES.B[PRES.state.b].k,h:(document.querySelector('#ag .ag-h')||{}).textContent,b:[...document.querySelectorAll('#ag .ag-e.e1 .go')].filter(x=>getComputedStyle(x).display!=='none'&&getComputedStyle(x).visibility!=='hidden').map(x=>x.textContent.trim())})")
    ok(T + 'every step Yes: the last screen says Your NHS login works, with Watch again and Done', e['k'] == 'end' and e['h'] == 'Your NHS login works' and e['b'] == ['Watch again', 'Done'], e)
    st = await pg.evaluate("[sessionStorage.getItem('gmey-check-nhs-login')!==null, localStorage.getItem('gmey-check-nhs-login')]")
    ok(T + 'its place is kept for this visit only', st[0] is True and st[1] is None, st)
    await click('#nn', 3200); a = await page()
    ok(T + 'Next (Done) at the end goes back to the page you came from, NHS login problems', a == ['s4-nhs', ''], a)
    await tap("a[href='#step-a']", 5000); k = await h.evaluate("PRES.B[PRES.state.b].k")
    ok(T + 'come to again after it was finished: its first screen', k == 'ag', k)
    a1 = await h.evaluate("0"); await click('#nb', 3200); a = await page(); await tap('nav.bnav a.nav-back'); a2 = await page()
    ok(T + 'Back on its first screen = NHS login problems; Back again = Troubleshooting (not Check your NHS login again)', a == ['s4-nhs', ''] and a2 == ['s4', ''], [a, a2])
    # a step answered No: the end's Next opens that step's list
    await tap("a[href='#s4-nhs']", 1500); await tap("a[href='#step-a']", 5000); await click('#nn', 3000)
    for p in range(NP):
        await ask(p)
        if p == 2: await click(".a7[data-yn='0']", 1500); await click('#nn', 2500)
        else: await click(".a7[data-yn='1']", 1800)
    await pg.wait_for_timeout(4200); await click('#nn', 2600); st = await at()
    ok(T + 'step 3 answered No: Next at the end opens step 3’s What happened? list', st['k'] == 'vd' and st['p'] == 2 and st['list'] == 2, st)
    # ---------- 5. the video is the size it is in How to sign in ----------
    v1 = await h.evaluate(SEEN); await pg.evaluate("location.hash='#s3'"); await pg.wait_for_timeout(5500); hs = await fr('hsi'); await hs.locator('#nn').click(); await pg.wait_for_timeout(4000); v2 = await hs.evaluate(SEEN)
    w1 = [round(v1['vid'][2] - v1['vid'][0]), round(v1['vid'][3] - v1['vid'][1])]; w2 = [round(v2['vid'][2] - v2['vid'][0]), round(v2['vid'][3] - v2['vid'][1])]
    ok(T + 'the video is the same size as How to sign in’s, in the same place', w1 == w2 and abs(v1['phn'][0] - v2['phn'][0]) < 1 and abs(v1['phn'][1] - v2['phn'][1]) < 1, [w1, w2, v1['phn'], v2['phn']])
    ok(T + 'no script errors', not errs, errs[:3])
    await c.close()

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for W, H in SIZES: await run(b, W, H)
        await b.close()
    bad = [n for n, c in res if not c]; print(f'\n{len(res) - len(bad)} of {len(res)} passed'); sys.exit(1 if bad else 0)
asyncio.run(main())
