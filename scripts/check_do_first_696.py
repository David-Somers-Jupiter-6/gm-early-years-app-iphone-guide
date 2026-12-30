#!/usr/bin/env python3
"""Check your NHS login, step 1 (mock-up 6.96): the line and the Open NHS login button come first, with no video; tapping
the button opens NHS login and leaves the guide on the question, with the NHS login page on the phone; Back goes to the
button again; Watch again plays the clip beside the line; every video is the size it was. Must fail on the mock-up before.
usage: python3 scripts/check_do_first_696.py http://127.0.0.1:PORT/preview/mockup-6.96.html BEFORE_URL [quick]
BEFORE_URL = the mock-up before (video sizes are compared with it). quick = the walk at one size and the sizes at three.
Served over http with Range support (the videos). Chromium only: real Safari is not checked here, and the NHS login
website is not opened (the check sees which address the button asks for)."""
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]; BEFORE = sys.argv[2]; QUICK = len(sys.argv) > 3
WALK = [(375, 676)] if QUICK else [(375, 676), (375, 548), (414, 715)]   # David's iPhone 11 in Display Zoom; the iPhone SE in Safari; iPhone 11 Safari
ALL = [(375, 548), (375, 647), (375, 635), (375, 768), (390, 664), (390, 797), (393, 659), (393, 793), (402, 681), (402, 814), (414, 715), (414, 848), (430, 740), (430, 873), (440, 763), (440, 896)]
if QUICK: ALL = [(375, 548), (375, 676), (414, 715)]
res = []
def ok(name, cond, detail=''):
    res.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name + ((' :: ' + str(detail)[:340]) if not cond else ''), flush=True)

VIS = """function vis(e){ if(!e) return false; var r=e.getBoundingClientRect(); if(r.width<2||r.height<2) return false;
 for(var p=e;p&&p.nodeType===1;p=p.parentElement){ var c=getComputedStyle(p); if(c.display==='none'||c.visibility==='hidden'||+c.opacity<.5) return false } return true }"""
AT = "(()=>{var b=PRES.B[PRES.state.b];return {k:b.k,p:b.p,t:+PRES.state.t.toFixed(2),doing:PRES.doing?PRES.doing():false,asking:PRES.asking(),play:PRES.state.play,list:PRES.wh()}})()"
A = "()=>{" + VIS + """ var ps=[...document.querySelectorAll('.ps')].filter(e=>getComputedStyle(e).visibility!=='hidden').pop(); var tp=document.querySelector('#tp'), bar=tp.getBoundingClientRect().top;
 var b=ps.querySelector('a.dk7'), tx=ps.querySelector('.tsk .tx'), tip=ps.querySelector('.tsk .tp:not(.tp-arr)'), ph=ps.querySelector('.phn'), v=ps.querySelector('video'), br=b?b.getBoundingClientRect():null;
 var nn=document.querySelector('#nn'), np=document.querySelector('#np');
 return {btn:b?{t:b.textContent.trim(),href:b.getAttribute('href'),target:b.getAttribute('target'),vis:vis(b),h:Math.round(br.height),w:Math.round(br.width),top:Math.round(br.top),bottom:Math.round(br.bottom),cue:b.classList.contains('cue'),tab:b.tabIndex}:null,
  line:tx?{t:tx.querySelector('.vh').textContent,vis:vis(tx),bottom:Math.round(tx.getBoundingClientRect().bottom),fs:parseFloat(getComputedStyle(tx).fontSize),typed:ps.querySelectorAll('.tsk .ty i.on').length,all:ps.querySelectorAll('.tsk .ty i:not(.k0)').length}:null,
  tip:tip?{t:tip.textContent.trim(),vis:vis(tip),bottom:Math.round(tip.getBoundingClientRect().bottom),fs:parseFloat(getComputedStyle(tip).fontSize)}:null,
  phone:vis(ph), box:vis(ps.querySelector('.in6')), paused:v.paused, vt:+v.currentTime.toFixed(2), vid:v.getAttribute('src').split('/').pop().split('?')[0], bar:Math.round(bar), W:innerWidth,
  pause:vis(np), next:nn.querySelector('span').textContent.trim(), pad:Math.round(ps.querySelector('.vd').getBoundingClientRect().left)} }"""
BOX = "()=>{" + VIS + """ var ps=[...document.querySelectorAll('.ps')].filter(e=>getComputedStyle(e).visibility!=='hidden').pop(); var bx=ps.querySelector('.in6'), ph=ps.querySelector('.phn'), e7=ps.querySelector('.e7'), bar=document.querySelector('#tp').getBoundingClientRect().top;
 function b(s){ var e=bx.querySelector(s); return e?{t:e.textContent.replace(/\\s+/g,' ').trim(),vis:vis(e),h:Math.round(e.getBoundingClientRect().height)}:null }
 return {box:vis(bx), bottom:Math.round(bx.getBoundingClientRect().bottom), bar:Math.round(bar), head:b('.yt7'), a:b('.q7a'), q:b('.q7b'), yes:b(".a7[data-yn='1']"), no:b(".a7[data-yn='0']"), again:b('.rc7'), slow:b('.rs7'), lk:!!bx.querySelector('.lk7'),
  phone:vis(ph), e7:+getComputedStyle(e7).opacity, e7src:(e7.getAttribute('src')||'').split('/').pop().split('?')[0], right:Math.round(ph.getBoundingClientRect().right), W:innerWidth, lines:[...ps.querySelectorAll('.tsk .ti')].some(vis)} }"""
SIZES = "(()=>({v:[...document.querySelectorAll('.ps .phn')].map(e=>e.style.width+' x '+e.style.height), fs:getComputedStyle(document.querySelector('.ps')).getPropertyValue('--fs').trim(), cmp:!!document.querySelector('.vd.cmp')}))()"

async def open_check(b, url, W, H):
    c = await b.new_context(viewport={'width': W, 'height': H}); pg = await c.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(url + '#cover'); await pg.wait_for_timeout(700); await pg.evaluate("localStorage.clear();sessionStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(900)
    await pg.evaluate("location.hash='#s4-nhs'"); await pg.wait_for_timeout(900); await pg.evaluate("location.hash='#step-a'"); await pg.wait_for_timeout(6500)
    h = await (await pg.query_selector('#cnl-ov iframe')).content_frame(); await pg.wait_for_timeout(3500)
    return c, pg, h, errs

async def walk(b, W, H):
    T = f'{W}x{H} '
    c, pg, h, errs = await open_check(b, URL, W, H)
    async def click(sel, ms=1500): await h.locator(sel).locator('visible=true').first.click(timeout=5000); await pg.wait_for_timeout(ms)

    # ---------- A: the line and the button first; no video ----------
    await click('#nn', 2300); a0 = await h.evaluate(A); s0 = await h.evaluate(AT)
    ok(T + 'step 1 starts with its line being typed; no phone, no video, no button yet', s0['p'] == 0 and s0['doing'] and a0['line'] and 0 < a0['line']['typed'] < a0['line']['all'] and not a0['phone'] and a0['paused'] and not (a0['btn'] and a0['btn']['vis']), [s0, a0['line'], a0['phone'], a0['paused']])
    await pg.wait_for_timeout(3800); a = await h.evaluate(A); s = await h.evaluate(AT)
    ok(T + 'the line: Tap Open NHS login. It opens the NHS login sign-in page.', a['line'] and a['line']['t'] == 'Tap Open NHS login. It opens the NHS login sign-in page.' and a['line']['vis'] and a['line']['typed'] == a['line']['all'] and a['line']['fs'] >= 17, a['line'])
    ok(T + 'under it, the tip about the box about cookies', a['tip'] and a['tip']['t'] == 'See a box about cookies? Accept all cookies closes it.' and a['tip']['vis'] and a['tip']['fs'] >= 16, a['tip'])
    bt = a['btn'] or {}
    ok(T + 'below them, the button Open NHS login: a real link to settings.login.nhs.uk that opens a new tab', bt.get('t') == 'Open NHS login' and bt.get('href') == 'https://settings.login.nhs.uk/' and bt.get('target') == '_blank' and bt.get('vis') and bt.get('tab') == 0, bt)
    ok(T + 'the button is below the line and its tip, at least 44 px high, as wide as the page, ringed, and clear of the bar', bt.get('top', 0) >= a['tip']['bottom'] >= a['line']['bottom'] and bt.get('h', 0) >= 44 and bt.get('w', 0) >= a['W'] - 2 * a['pad'] - 2 and bt.get('cue') and bt.get('bottom', 9999) < a['bar'] - 8, [bt, a['bar'], a['pad']])
    ok(T + 'no phone and no video while it waits: the video is stopped at its start', not a['phone'] and a['paused'] and a['vt'] < .1 and not a['box'], [a['phone'], a['paused'], a['vt'], a['box']])
    ok(T + 'the bar: Back and Next, no Pause', not a['pause'] and a['next'] == 'Next', [a['pause'], a['next']])
    await pg.wait_for_timeout(3000); s2 = await h.evaluate(AT)
    ok(T + 'nothing moves on by itself: three seconds later it is still waiting at the same moment', s2['doing'] and s2['t'] == s['t'] and not s2['asking'], [s, s2])

    # ---------- B: tapping it opens NHS login, and the question is waiting ----------
    asked = []; c.on('request', lambda rq: asked.append(rq.url))
    async with c.expect_page() as pi: await h.locator('a.dk7').locator('visible=true').click()
    tab = await pi.value; s3 = await h.evaluate(AT); bx0 = await h.evaluate(BOX)   # read at once: the guide must be ready before the tab is left
    ok(T + 'tapping it opens a new tab for https://settings.login.nhs.uk/', len(c.pages) == 2 and any(u.startswith('https://settings.login.nhs.uk/') for u in asked), [len(c.pages), asked[-2:]])
    ok(T + 'in the same moment the guide is on step 1’s question, already drawn, and not paused', s3['p'] == 0 and s3['asking'] and not s3['doing'] and s3['play'] and bx0['box'] and bx0['phone'] and bx0['e7'] > .99, [s3, bx0['box'], bx0['phone'], bx0['e7']])
    await pg.wait_for_timeout(1500); await tab.close(); await pg.bring_to_front(); await pg.wait_for_timeout(900); s4 = await h.evaluate(AT); bx = await h.evaluate(BOX)
    ok(T + 'coming back to the guide: the question is still waiting, with the NHS login page on the phone', s4['asking'] and s4['play'] and bx['phone'] and bx['e7'] > .99 and bx['e7src'] == 'g-nhs-1f-end.jpg' and bx['right'] <= bx['W'], [s4, bx['e7'], bx['e7src']])
    ok(T + 'the box: Your turn, Does it show this screen?, Yes and No', bx['head'] and bx['head']['t'] == 'Your turn' and bx['q'] and bx['q']['t'] == 'Does it show this screen?' and bx['q']['vis'] and bx['yes']['vis'] and bx['no']['vis'] and bx['yes']['h'] >= 44 and bx['no']['h'] >= 44, [bx['head'], bx['q'], bx['yes'], bx['no']])
    ok(T + 'and Watch again and Watch slowly, both at least 44 px, the box clear of the bar', bx['again'] and bx['again']['vis'] and bx['again']['h'] >= 44 and bx['slow'] and bx['slow']['vis'] and bx['slow']['h'] >= 44 and bx['bottom'] < bx['bar'], [bx['again'], bx['slow'], bx['bottom'], bx['bar']])
    ok(T + 'its line reads Look at the page that opened. (the smallest screens leave the line out), and the box has no second Open NHS login button', bx['a'] and bx['a']['t'] == 'Look at the page that opened.' and not bx['lk'] and not bx['lines'], [bx['a'], bx['lk'], bx['lines']])

    # ---------- Back = the button again; Next = the question ----------
    await click('#nb', 1300); s5 = await h.evaluate(AT); a5 = await h.evaluate(A)
    ok(T + 'Back from the question: the line and the button again, no phone', s5['p'] == 0 and s5['doing'] and a5['btn'] and a5['btn']['vis'] and not a5['phone'] and not a5['box'], [s5, a5['btn'], a5['phone']])
    await click('#nn', 2200); s6 = await h.evaluate(AT); bx6 = await h.evaluate(BOX)
    ok(T + 'Next from there: the question, with the phone', s6['asking'] and not s6['doing'] and bx6['box'] and bx6['phone'] and bx6['e7'] > .99, [s6, bx6['box'], bx6['phone'], bx6['e7']])

    # ---------- Watch again: the clip beside the line ----------
    await click('.rc7', 3200); s7 = await h.evaluate(AT); a7 = await h.evaluate(A)
    ok(T + 'Watch again: the clip plays beside the line (not the button again)', s7['p'] == 0 and not s7['doing'] and not s7['asking'] and a7['phone'] and a7['vid'] == 'g-nhs-1f.mp4' and a7['vt'] > .5 and a7['line']['vis'] and not (a7['btn'] and a7['btn']['vis']), [s7, a7['phone'], a7['vid'], a7['vt']])
    await pg.wait_for_timeout(6500); s8 = await h.evaluate(AT)
    ok(T + 'and ends on the question again', s8['asking'] and not s8['doing'], s8)

    # ---------- Yes goes on; Back from step 2 comes back to the button ----------
    await click(".a7[data-yn='1']", 2500); s9 = await h.evaluate(AT)
    ok(T + 'Yes: step 2 begins', s9['p'] == 1 and not s9['doing'], s9)
    await click('#nb', 400)
    for _ in range(4):
        st = await h.evaluate(AT)
        if st['p'] == 0: break
        await click('#nb', 500)
    await pg.wait_for_timeout(1500); s9 = await h.evaluate(AT)
    if not s9['doing']:   # from 7.07: Back from step 2 goes to the END of step 1 (its question, waiting); Back again is its line and button
        ok(T + 'Back from step 2: the end of step 1, its question, waiting', s9['p'] == 0 and s9['asking'], s9); await click('#nb', 500)
    await pg.wait_for_timeout(6000); s10 = await h.evaluate(AT); a10 = await h.evaluate(A)
    ok(T + 'then step 1’s line and button again', s10['p'] == 0 and s10['doing'] and a10['btn'] and a10['btn']['vis'] and not a10['phone'], [s10, a10['btn'], a10['phone']])
    ok(T + 'no script errors', not errs, errs[:3])
    await c.close()

async def sizes(b):
    for W, H in ALL:
        out = []
        for url in (URL, BEFORE):
            c, pg, h, errs = await open_check(b, url, W, H); z = await h.evaluate(SIZES)
            if url == URL:   # the first screen of step 1 fits
                await h.locator('#nn').click(); await pg.wait_for_timeout(6200); a = await h.evaluate(A)
                bt = a['btn'] or {}
                ok(f'{W}x{H} step 1’s first screen fits: the button ends {a["bar"] - bt.get("bottom", 9999)} px above the bar, nothing wider than the page', bt.get('vis') and bt.get('bottom', 9999) < a['bar'] - 8 and bt.get('w', 0) <= a['W'] and a['line']['vis'] and a['tip']['vis'], [bt, a['bar']])
            out.append(z); await c.close()
        ok(f'{W}x{H} every step’s video is the size it was ({out[0]["v"][0]}), the words the same size, the same layout', out[0] == out[1], out)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        for W, H in WALK: await walk(b, W, H)
        await sizes(b)
        await b.close()
    bad = [n for n, c in res if not c]; print(f'\n{len(res) - len(bad)} of {len(res)} passed'); sys.exit(1 if bad else 0)
asyncio.run(main())
