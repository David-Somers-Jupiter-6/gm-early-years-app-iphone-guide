#!/usr/bin/env python3
"""Check your NHS login, the additions agreed from the table (mock-up 6.83): the tip for NHS login's box about cookies;
the choice "It shows Your NHS account" on steps 1 and 2, which goes on to step 5; the list of choices fitted to the room
down to the bar; Open NHS login tried, and coming back to the same step; the video the size it was.
Must fail on the mock-up before.
usage: python3 scripts/check_check_nhs_683.py http://127.0.0.1:PORT/preview/mockup-6.83.html [BEFORE_URL]
BEFORE_URL (the mock-up before) is used only to compare the size of the video.
Served over http with Range support (the videos). Chromium only: real Safari is not checked here, and the NHS login
website itself is not opened by this check (it only sees which address the button asks for)."""
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]; BEFORE = sys.argv[2] if len(sys.argv) > 2 else ''
SIZES = [(375, 676), (375, 548), (414, 715)]   # David's iPhone 11 in Display Zoom; the iPhone SE in Safari; iPhone 11 Safari
res = []
def ok(name, cond, detail=''):
    res.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name + ((' :: ' + str(detail)[:300]) if not cond else ''), flush=True)

LIST = '''()=>{ function sh(e){ if(!e) return false; var c=getComputedStyle(e), r=e.getBoundingClientRect(); return c.visibility!=='hidden'&&c.display!=='none'&&parseFloat(c.opacity)>.5&&r.width>0; }
 var w=[...document.querySelectorAll('.wh7')].filter(sh)[0]; if(!w) return null; var r=w.getBoundingClientRect(), tp=document.querySelector('#tp').getBoundingClientRect();
 return {bottom:Math.round(r.bottom), bar:Math.round(tp.top), lv:w.className, rows:[...w.querySelectorAll('.wr7')].map(function(a){ var b=a.getBoundingClientRect(), s=a.querySelector('small');
  return {t:a.querySelector('b').textContent, sub:sh(s)?s.textContent:'', ok:a.classList.contains('ok7'), tick:!!a.querySelector('.ok7-t svg'), href:a.getAttribute('href'), h:Math.round(b.height), tab:a.tabIndex,
   spill:[a.querySelector('b'),s].filter(sh).some(function(e){ var rg=document.createRange(); rg.selectNodeContents(e); var m=0; [...rg.getClientRects()].forEach(function(x){ m=Math.max(m,x.right) }); return m>b.right-28; })}; })}; }'''
AT = "(()=>{var b=PRES.B[PRES.state.b];return {k:b.k,p:b.p,asking:PRES.asking(),list:PRES.wh(),res:PRES.state.res.map(function(r){return r[0]==='ok'?'ok':r[0]?'no':''})}})()"
VID = "(()=>{var ps=[...document.querySelectorAll('.ps')].filter(e=>getComputedStyle(e).visibility!=='hidden').pop(); var v=ps.querySelector('video').getBoundingClientRect(); return [Math.round(v.width),Math.round(v.height)]})()"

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
    async def ask(p, ms=2700):
        v = await h.evaluate(f"PRES.B.findIndex(x=>x.k==='vd'&&x.p==={p})"); await h.evaluate(f"PRES.go({v},PRES.VL+PRES.total({p})+.05,null,true)"); await pg.wait_for_timeout(ms)
    async def click(sel, ms=1800): await h.locator(sel).locator('visible=true').first.click(timeout=4000); await pg.wait_for_timeout(ms)

    # ---------- 1. step 1: the tip for the box about cookies ----------
    await click('#nn', 5600)
    t = await h.evaluate("(()=>{var ps=[...document.querySelectorAll('.ps')].filter(e=>getComputedStyle(e).visibility!=='hidden').pop(); var p=ps.querySelector('.tsk .tp:not(.tp-arr)'); if(!p) return null; var c=getComputedStyle(p), r=p.getBoundingClientRect(), v=ps.querySelector('.phn').getBoundingClientRect(); return {t:p.textContent.trim(), b:(p.querySelector('b')||{}).textContent, shown:c.visibility!=='hidden'&&parseFloat(c.opacity)>.9, fs:parseFloat(getComputedStyle(p).fontSize), right:Math.round(r.right), phone:Math.round(v.left), ph:getComputedStyle(ps.querySelector('.phn')).visibility!=='hidden', bottom:Math.round(r.bottom), bar:Math.round(document.querySelector('#tp').getBoundingClientRect().top)}})()")
    ok(T + 'step 1: under the instruction, the tip “See a box about cookies? Accept all cookies closes it.”', bool(t) and t['t'] == 'See a box about cookies? Accept all cookies closes it.' and t['b'] == 'Accept all cookies' and t['shown'], t)
    ok(T + 'step 1: the tip is 16 px, clear of the phone and above the bar', bool(t) and t['fs'] >= 16 and (not t['ph'] or t['right'] <= t['phone']) and t['bottom'] < t['bar'], t)   # from mock-up 6.96 the phone is not there yet on step 1's first screen
    vid = await h.evaluate(VID)

    # ---------- 2. step 1: It shows Your NHS account ----------
    await ask(0); await click(".a7[data-yn='0']"); L = await h.evaluate(LIST); r0 = L['rows'][0] if L and L['rows'] else {}
    ok(T + 'step 1, after No: the first choice is It shows Your NHS account, with a tick, and says it goes on to step 5', r0.get('t') == 'It shows Your NHS account' and r0.get('ok') and r0.get('tick') and r0.get('sub') == 'You are already signed in. Tap to go on to step 5.', r0)
    ok(T + 'step 1: then the two choices as before', [(r['t'], r['href'].split('#')[-1]) for r in L['rows'][1:]] == [('I don’t have an NHS login yet', 's4-setup'), ('None of these', 's5-2')], L['rows'][1:])
    ok(T + 'step 1: every choice is at least 44 px, keeps its second line, no words run under the arrow, and the list stands above the bar', all(r['h'] >= 44 and r['sub'] and not r['spill'] and r['tab'] == 0 for r in L['rows']) and L['bottom'] < L['bar'], L)
    await h.locator('a.wr7.ok7').locator('visible=true').first.click(); await pg.wait_for_timeout(2600); a = await h.evaluate(AT); pgn = await page()
    hd = await h.evaluate("(()=>{var ps=[...document.querySelectorAll('.ps')].filter(e=>getComputedStyle(e).visibility!=='hidden').pop(); return ps.querySelector('.hh .vh').textContent})()")
    ok(T + 'tapping it goes on to step 5, Your details, with steps 1 to 4 done and the list closed; no page is opened', a['p'] == 4 and a['k'] in ('ti', 'vd') and a['list'] == -1 and a['res'][:4] == ['ok'] * 4 and not any(a['res'][4:]) and hd == 'Step 5: Your details' and pgn == ['step-a', 'cnl'], [a, hd, pgn])
    NP = await h.evaluate("PRES.B.filter(x=>x.k==='vd').length")   # six steps here; five from mock-up 6.84
    for p in range(4, NP): await ask(p); await click(".a7[data-yn='1']")
    await pg.wait_for_timeout(4200)
    e = await h.evaluate("({k:PRES.B[PRES.state.b].k,h:(document.querySelector('#ag .ag-h')||{}).textContent,ticks:document.querySelectorAll('#ag .ag-i.ok, #ag .ag-i .ok').length})")
    ok(T + 'then the steps left answered Yes: the last screen says Your NHS login works', e['k'] == 'end' and e['h'] == 'Your NHS login works', e)

    # ---------- 3. step 2: It shows Your NHS account ----------
    await click('.ag-e.e1 .go.ri', 2500) if await h.locator('.ag-e.e1 .go.ri').count() else None
    a = await h.evaluate(AT)
    if a['k'] == 'end': await h.evaluate("PRES.go(0,0,null,true)"); await pg.wait_for_timeout(1500)
    await h.evaluate("PRES.go(PRES.B.findIndex(x=>x.k==='ti'&&x.p===1),0,null,true)"); await pg.wait_for_timeout(1500)
    await ask(1); await click(".a7[data-yn='0']"); L = await h.evaluate(LIST); r0 = L['rows'][0] if L and L['rows'] else {}
    ok(T + 'step 2, after No: the first choice is It shows Your NHS account (NHS login already trusts this iPhone)', r0.get('t') == 'It shows Your NHS account' and r0.get('ok') and r0.get('sub') == 'NHS login already trusts this iPhone. Tap to go on to step 5.', r0)
    ok(T + 'step 2: then the three choices as before', [(r['t'], r['href'].split('#')[-1]) for r in L['rows'][1:]] == [('I’ve forgotten my password', 's4-pw'), ('NHS login shows an error', 's4-cannot'), ('None of these', 's5-2')], L['rows'][1:])
    ok(T + 'step 2: all four choices are at least 44 px, keep their second lines, and the list stands above the bar', len(L['rows']) == 4 and all(r['h'] >= 44 and r['sub'] and not r['spill'] for r in L['rows']) and L['bottom'] < L['bar'], L)
    await h.locator('a.wr7.ok7').locator('visible=true').first.click(); await pg.wait_for_timeout(2600); a = await h.evaluate(AT)
    ok(T + 'tapping it goes on to step 5 with steps 2, 3 and 4 done', a['p'] == 4 and a['list'] == -1 and a['res'][1:4] == ['ok', 'ok', 'ok'], a)
    # the other steps have no such choice
    oth = []
    for p in (2, 3):
        await h.evaluate(f"PRES.go(PRES.B.findIndex(x=>x.k==='ti'&&x.p==={p}),0,null,true)"); await pg.wait_for_timeout(1300); await ask(p); await click(".a7[data-yn='0']"); L = await h.evaluate(LIST); oth.append(any(r['ok'] for r in L['rows'])); await click('#nb', 1100)
    ok(T + 'steps 3 and 4 have no such choice', oth == [False, False], oth)

    # ---------- 4. Open NHS login tried, and coming back to the same step ----------
    await h.evaluate("PRES.go(PRES.B.findIndex(x=>x.k==='ti'&&x.p===0),0,null,true)"); await pg.wait_for_timeout(1300)
    DOF = await h.evaluate("!!document.querySelector('a.dk7')")   # from mock-up 6.96 the button is on step 1's first screen, not in the box
    if DOF: await pg.wait_for_timeout(5500)
    else: await ask(0)
    asked = []; c.on('request', lambda rq: asked.append(rq.url))
    async with c.expect_page() as pi: await h.locator('a.dk7' if DOF else 'a.lk7').locator('visible=true').click()
    tab = await pi.value; await pg.wait_for_timeout(1500); a = await h.evaluate(AT); pgn = await page()
    ok(T + 'Open NHS login opens a new tab for https://settings.login.nhs.uk/', len(c.pages) == 2 and any(u.startswith('https://settings.login.nhs.uk/') for u in asked), [len(c.pages), asked[-3:]])
    ok(T + 'the guide stays where it was behind it: step 1, the question still waiting', a['p'] == 0 and a['k'] == 'vd' and a['asking'] is True and pgn == ['step-a', 'cnl'], [a, pgn])
    await tab.close(); await pg.bring_to_front(); await pg.wait_for_timeout(800); a = await h.evaluate(AT); yes = await h.locator(".a7[data-yn='1']").locator('visible=true').count()
    ok(T + 'coming back to the guide’s tab: step 1’s question is still there to answer', a['p'] == 0 and a['asking'] is True and yes == 1, [a, yes])
    await pg.reload(); await pg.wait_for_timeout(7000); h = await fr(); a = await h.evaluate(AT)
    ok(T + 'if Safari has reloaded the guide meanwhile: it comes back at step 1 (the same step), not at the start', a['p'] == 0 and a['k'] in ('ti', 'vd'), a)
    await ask(0); a = await h.evaluate(AT)
    ok(T + 'and step 1’s question comes again', a['p'] == 0 and a['asking'] is True, a)

    # ---------- 5. the video is the size it was ----------
    hsv = None
    await pg.evaluate("location.hash='#s3'"); await pg.wait_for_timeout(5500); hs = await fr('hsi'); await hs.locator('#nn').click(); await pg.wait_for_timeout(4000); hsv = await hs.evaluate(VID)
    ok(T + f'the video is {vid[0]} x {vid[1]}, the size How to sign in’s is', vid == hsv, [vid, hsv])
    if BEFORE:
        c2 = await b.new_context(viewport={'width': W, 'height': H}); p2 = await c2.new_page(); await p2.goto(BEFORE + '#step-a'); await p2.wait_for_timeout(6500)
        f2 = await (await p2.query_selector('#cnl-ov iframe')).content_frame(); await f2.locator('#nn').click(); await p2.wait_for_timeout(4500); v0 = await f2.evaluate(VID); await c2.close()
        ok(T + f'and the size it was in the mock-up before ({v0[0]} x {v0[1]})', vid == v0, [vid, v0])
    ok(T + 'no script errors', not errs, errs[:3])
    await c.close()

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for W, H in SIZES: await run(b, W, H)
        await b.close()
    bad = [n for n, c in res if not c]; print(f'\n{len(res) - len(bad)} of {len(res)} passed'); sys.exit(1 if bad else 0)
asyncio.run(main())
