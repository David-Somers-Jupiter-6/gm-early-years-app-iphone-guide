#!/usr/bin/env python3
"""The NHS login pages reworked (mock-up 6.84): Check your NHS login has five steps (no Contact details step); its
security code step covers a code that comes another way; Name has changed points to the GP surgery; No security code,
Cannot sign in and Cannot open email open the right part of NHS login's own guide; every changed page still fits one
screen; the video is the size it was. Must fail on the mock-up before.
usage: python3 scripts/check_nhs_rework_684.py http://127.0.0.1:PORT/preview/mockup-6.84.html [BEFORE_URL]
BEFORE_URL (the mock-up before) is used only to compare the size of the video and of the changed answer in Before you sign in.
Served over http with Range support (the videos). Chromium only: real Safari is not checked here, and the NHS login
website is not opened by this check (it reads where each button points)."""
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]; BEFORE = sys.argv[2] if len(sys.argv) > 2 else ''
SIZES = [(375, 676), (375, 548), (414, 715)]   # David's iPhone 11 in Display Zoom; the iPhone SE in Safari; iPhone 11 Safari
res = []
def ok(name, cond, detail=''):
    res.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name + ((' :: ' + str(detail)[:320]) if not cond else ''), flush=True)

VIS = """function vis(e){ if(!e) return false; var r=e.getBoundingClientRect(); if(r.width<2||r.height<2) return false;
 for(var p=e;p&&p.nodeType===1;p=p.parentElement){ var c=getComputedStyle(p); if(c.display==='none'||c.visibility==='hidden'||+c.opacity<.5) return false } return true }"""
PAGE = "(i)=>{" + VIS + """ var s=document.getElementById(i), sc=s.querySelector('.scroll'), nav=s.querySelector('nav.bnav').getBoundingClientRect();
 var rows=[...s.querySelectorAll('.ir')].map(function(r){ var p=r.querySelector('p'); return {k:(p.querySelector('.sub')||{}).textContent, b:(p.querySelector('b')||{}).textContent||'', t:p.textContent} });
 var bt=s.querySelector('a.pbtn'), sb=s.querySelector('a.sbtn');
 var low=0; [...sc.querySelectorAll('*')].filter(vis).forEach(function(e){ low=Math.max(low,e.getBoundingClientRect().bottom) });
 return {on:s.classList.contains('on'), rows:rows, btn:bt?{t:bt.textContent.trim(),href:bt.getAttribute('href'),h:Math.round(bt.getBoundingClientRect().height),vis:vis(bt)}:null,
  stuck:sb?{href:sb.getAttribute('href'),vis:vis(sb)}:null, fits:sc.scrollHeight<=sc.clientHeight+1&&low<=nav.top+1, low:Math.round(low), nav:Math.round(nav.top)} }"""
LIST = "()=>{" + VIS + """ var w=[...document.querySelectorAll('.wh7')].filter(vis)[0]; if(!w) return null; var r=w.getBoundingClientRect(), tp=document.querySelector('#tp').getBoundingClientRect();
 return {lead:(w.querySelector('.wh7-p')||{}).textContent, bottom:Math.round(r.bottom), bar:Math.round(tp.top), rows:[...w.querySelectorAll('.wr7')].map(function(a){ var s=a.querySelector('small');
  return {t:a.querySelector('b').textContent, sub:vis(s)?s.textContent:'', href:(a.getAttribute('href')||'').split('#').pop(), h:Math.round(a.getBoundingClientRect().height)} })} }"""
AT = "(()=>{var b=PRES.B[PRES.state.b];return {k:b.k,p:b.p,asking:PRES.asking(),list:PRES.wh()}})()"
VID = "(()=>{var ps=[...document.querySelectorAll('.ps')].filter(e=>getComputedStyle(e).visibility!=='hidden').pop(); var v=ps.querySelector('video').getBoundingClientRect(); return [Math.round(v.width),Math.round(v.height)]})()"
TIPS = "()=>{" + VIS + """ var ps=[...document.querySelectorAll('.ps')].filter(e=>getComputedStyle(e).visibility!=='hidden').pop(); var bar=document.querySelector('#tp').getBoundingClientRect().top, phone=ps.querySelector('.phn').getBoundingClientRect();
 return [...ps.querySelectorAll('.tsk .tp:not(.tp-arr)')].map(function(p){ var r=p.getBoundingClientRect(); return {t:p.textContent.trim(), shown:vis(p), fs:parseFloat(getComputedStyle(p).fontSize), clear:r.bottom<bar&&(r.right<=phone.left+1||r.top>=phone.bottom-1)} }) }"""
QR = "()=>{" + VIS + """ var q=[...document.querySelectorAll('.qr')].filter(vis)[0]; if(!q) return null; var r=q.getBoundingClientRect();
 return {t:q.textContent.replace(/\\s+/g,' '), h:Math.round(r.height), bottom:Math.round(r.bottom), bar:Math.round(document.querySelector('#tp').getBoundingClientRect().top)} }"""

async def bys_answer(b, url, W, H):
    """Before you sign in, Do your details match? answered I'm not sure: the card and where it ends"""
    c = await b.new_context(viewport={'width': W, 'height': H}); pg = await c.new_page()
    await pg.goto(url + '#cover'); await pg.wait_for_timeout(900); await pg.evaluate("location.hash='#bys'"); await pg.wait_for_timeout(3000)
    f = await (await pg.query_selector('#bys-ov iframe')).content_frame(); out = None
    for qb in await f.evaluate("PRES.B.map((x,i)=>x.k==='q'?i:-1).filter(i=>i>=0)"):
        await f.evaluate(f"PRES.go({qb},3,null,false)"); await f.wait_for_timeout(500)
        o = await f.evaluate("()=>{" + VIS + " var b=[...document.querySelectorAll('button.op')].filter(vis); var m=b.filter(x=>/they match/.test(x.textContent))[0], n=b.filter(x=>/not sure/.test(x.textContent))[0]; if(!m||!n) return false; n.click(); return true}")
        if o: await f.wait_for_timeout(1600); out = await f.evaluate(QR); break
    await c.close(); return out

async def run(b, W, H):
    T = f'{W}x{H} '
    c = await b.new_context(viewport={'width': W, 'height': H}); pg = await c.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(URL + '#cover'); await pg.wait_for_timeout(700); await pg.evaluate("localStorage.clear();sessionStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(900)
    async def show(i, ms=900): await pg.evaluate(f"location.hash='#{i}'"); await pg.wait_for_timeout(ms); return await pg.evaluate(PAGE, i)

    # ---------- 1. the fixed pages ----------
    n = await show('s4-name'); who = [r for r in n['rows'] if r['k'] == 'Who can help'][0]; what = [r for r in n['rows'] if r['k'] == 'What to do'][0]
    ok(T + 'Name has changed: Who can help is Your GP surgery', n['on'] and who['b'] == 'Your GP surgery', who)
    ok(T + 'Name has changed: 1 ask your GP surgery, 2 then your Health Visiting team; NHS login Support is not asked to change a name', 'Ask your GP surgery to update your name' in what['t'] and 'Then ask your Health Visiting team to update your App account' in what['t'] and 'NHS login Support' not in what['t'], what)
    k = await show('s4-code'); what = [r for r in k['rows'] if r['k'] == 'What to do'][0]
    ok(T + 'No security code: the button opens NHS login’s guide at the part about a text that has not come', k['btn'] and k['btn']['href'] == 'https://help.login.nhs.uk/error-messages-support#i-have-not-received-a-text-message-with-a-security-code' and k['btn']['vis'], k['btn'])
    ok(T + 'No security code: it points at the guide, and no longer says to contact NHS login Support if the code still does not come', 'It lists what to check' in what['t'] and 'contact NHS login Support' not in what['t'], what)
    s = await show('s4-cannot'); what = [r for r in s['rows'] if r['k'] == 'What to do'][0]
    ok(T + 'Cannot sign in: the button is NHS login error messages and opens that page', s['btn'] and s['btn']['t'] == 'NHS login error messages' and s['btn']['href'] == 'https://help.login.nhs.uk/error-messages-support', s['btn'])
    ok(T + 'Cannot sign in: Look for your error message in the NHS login guide', 'Look for your error message in the NHS login guide' in what['t'], what)
    e = await show('s4-email')
    ok(T + 'Cannot open email: the button opens the guide at the part about an email you cannot open', e['btn'] and e['btn']['href'] == 'https://help.login.nhs.uk/manage/emailaddresses#if-you-cannot-access-the-email-address-you-use-for-your-nhs-account', e['btn'])
    pages = {'s4-name': n, 's4-code': k, 's4-cannot': s, 's4-email': e}
    for i in ('s4-setup', 's4-pw', 's4-mobile'): pages[i] = await show(i)
    bad = {i: [p['low'], p['nav']] for i, p in pages.items() if not p['fits']}
    ok(T + 'all seven problem pages fit one screen, nothing under the bar', not bad, bad)
    ok(T + 'each keeps Still stuck? Contact NHS login, and its main button is at least 44 px', all(p['stuck'] and p['stuck']['href'] == 'https://help.login.nhs.uk/contact' and p['stuck']['vis'] for p in pages.values()) and all(p['btn']['h'] >= 44 for i, p in pages.items() if p['btn']), {i: p['btn'] for i, p in pages.items()})
    # the Classic look's fixed page for NHS login Support
    await pg.evaluate("localStorage.setItem('gmey-skin','classic')"); await pg.reload(); await pg.wait_for_timeout(900); await pg.evaluate("location.hash='#s5-2'"); await pg.wait_for_timeout(900)
    ti = await pg.evaluate("[...document.querySelectorAll('#s5-2 .ti')].map(e=>e.textContent)")
    ok(T + 'NHS login Support (Classic pages): Change email or mobile, not Change contact details', 'Change email or mobile' in ti and 'Change contact details' not in ti, ti)
    await pg.evaluate("localStorage.removeItem('gmey-skin')"); await pg.reload(); await pg.wait_for_timeout(900)

    # ---------- 2. Check your NHS login: five steps ----------
    await pg.evaluate("location.hash='#s4-nhs'"); await pg.wait_for_timeout(900); await pg.evaluate("location.hash='#step-a'"); await pg.wait_for_timeout(6500)
    h = await (await pg.query_selector('#cnl-ov iframe')).content_frame()
    async def ask(p, ms=2700):
        v = await h.evaluate(f"PRES.B.findIndex(x=>x.k==='vd'&&x.p==={p})"); await h.evaluate(f"PRES.go({v},PRES.VL+PRES.total({p})+.05,null,true)"); await pg.wait_for_timeout(ms)
    async def click(sel, ms=1800): await h.locator(sel).locator('visible=true').first.click(timeout=4000); await pg.wait_for_timeout(ms)
    await pg.wait_for_timeout(4500)
    o = await h.evaluate("({kinds:PRES.B.map(x=>x.k).join(' '), txt:document.body.innerText.replace(/\\s+/g,' ')})")
    ok(T + 'five steps, then the end', o['kinds'] == 'ag ' + ' '.join(['ti vd'] * 5) + ' end', o['kinds'])
    ok(T + 'the first screen says There are 5 short steps', '5 short steps' in o['txt'] and '6 short steps' not in o['txt'], o['txt'][:200])
    heads = await h.evaluate("[...document.querySelectorAll('.ps .hh .vh')].map(e=>e.textContent)")
    ok(T + 'the steps: Open NHS login, Email & password, Security code, Trust this device, Your details; no Contact details', [x.split(': ')[-1] for x in heads] == ['Open NHS login', 'Email & password', 'Security code', 'Trust this device', 'Your details'], heads)
    await click('#nn', 5600); vid = await h.evaluate(VID)
    # step 3: a code that comes another way
    v = await h.evaluate("PRES.B.findIndex(x=>x.k==='vd'&&x.p===2)"); await h.evaluate(f"PRES.go({v},PRES.VL+3.5,null,true)"); await pg.wait_for_timeout(1000)
    sub = await h.evaluate("(()=>{var ps=[...document.querySelectorAll('.ps')].filter(e=>getComputedStyle(e).visibility!=='hidden').pop(); return ps.querySelector('.hs span').textContent.trim()})()")
    tips = await h.evaluate(TIPS); tip = [x for x in tips if x['t'].startswith('Get your code another way')]
    ok(T + 'step 3 reads Step 3 of 5', sub.lower() == 'step 3 of 5', sub)
    ok(T + 'step 3: under Wait for a text, the tip “Get your code another way? Type that code.”, 16 px, clear of the phone and above the bar', len(tip) == 1 and tip[0]['t'] == 'Get your code another way? Type that code.' and tip[0]['shown'] and tip[0]['fs'] >= 16 and tip[0]['clear'], tips)
    await ask(2); await click(".a7[data-yn='0']"); L = await h.evaluate(LIST)
    ok(T + 'step 3, after No: the list says NHS login usually sends the code by text', L and L['lead'] == 'NHS login usually sends the code by text to your mobile.' and L['bottom'] < L['bar'], L)
    await click('#nb', 1100)
    # step 5: the name, and the end
    await h.evaluate("PRES.go(PRES.B.findIndex(x=>x.k==='ti'&&x.p===4),0,null,true)"); await pg.wait_for_timeout(1300); await ask(4); await click(".a7[data-yn='0']"); L = await h.evaluate(LIST)
    ok(T + 'step 5, after No: My name has changed says the GP surgery can update it, and opens Name has changed', L and [(r['t'], r['href']) for r in L['rows']] == [('My name has changed', 's4-name'), ('They are different in the App', 's4-problems')] and L['rows'][0]['sub'] == 'NHS login shows an old name. Your GP surgery can update it.', L)
    ok(T + 'step 5: both choices at least 44 px, with their second lines, and the list stands above the bar', L and all(r['h'] >= 44 and r['sub'] for r in L['rows']) and L['bottom'] < L['bar'], L)
    await click('#nb', 1100)
    for p in range(5): await h.evaluate(f"PRES.state.res[{p}]=PRES.state.res[{p}].map(()=>'ok')")
    await ask(4); await click(".a7[data-yn='1']", 6200)
    e = await h.evaluate("({k:PRES.B[PRES.state.b].k, h:(document.querySelector('#ag .ag-h')||{}).textContent, sub:(document.querySelector('#ag .hs')||document.querySelector('.hs')||{}).textContent, rows:[...document.querySelectorAll('#ag .ag-i')].filter(r=>getComputedStyle(r).display!=='none'&&r.getBoundingClientRect().height>0).map(r=>r.querySelector('.ag-s')?r.querySelector('.ag-s').textContent:r.textContent.trim()), txt:document.querySelector('#ag').innerText.replace(/\\s+/g,' ')})")
    ok(T + 'step 5 answered Yes is the last: the end says Your NHS login works, with five rows', e['k'] == 'end' and e['h'] == 'Your NHS login works' and len(e['rows']) == 5, [e['k'], e['h'], e['rows']])
    ok(T + 'the end does not name contact details', 'ontact details' not in e['txt'], e['txt'][:200])
    await click('#nn', 3200); here = await pg.evaluate("(document.querySelector('.stage>.screen.on')||{}).id")
    ok(T + 'Next at the end goes back to NHS login problems', here == 's4-nhs', here)

    # ---------- 3. Search finds the new words, not the old step ----------
    await pg.evaluate("location.hash='#search'"); await pg.wait_for_timeout(900)
    async def find(q):
        box = pg.locator('#search input[type=search], #search input').first; await box.fill(q); await pg.wait_for_timeout(700)
        return await pg.evaluate("[...document.querySelectorAll('#search a[href]')].filter(a=>a.getBoundingClientRect().height>0).map(a=>a.getAttribute('href')+' '+a.textContent.replace(/\\s+/g,' ').slice(0,60))")
    r = await find('GP surgery')
    ok(T + 'Search for GP surgery finds Name has changed and Check your NHS login', any(x.startswith('#s4-name') for x in r) and any(x.startswith('#step-a') for x in r), r[:6])

    # ---------- 4. sizes that must not change ----------
    hsv = None
    await pg.evaluate("location.hash='#s3'"); await pg.wait_for_timeout(5500); hs = await (await pg.query_selector('#hsi-ov iframe')).content_frame(); await hs.locator('#nn').click(); await pg.wait_for_timeout(4000); hsv = await hs.evaluate(VID)
    ok(T + f'the video is {vid[0]} x {vid[1]}, the size How to sign in’s is', vid == hsv, [vid, hsv])
    ok(T + 'no script errors', not errs, errs[:3])
    await c.close()
    y = await bys_answer(b, URL, W, H)
    ok(T + 'Before you sign in, I’m not sure: Note your name, NHS number, and the email and mobile you use (it no longer says to look at mobile and email on the NHS login website)', y and 'Note your name, NHS number, and the email and mobile you use.' in y['t'] and 'Look at your name, NHS number, mobile and email' not in y['t'], y)
    if BEFORE:
        c2 = await b.new_context(viewport={'width': W, 'height': H}); p2 = await c2.new_page(); await p2.goto(BEFORE + '#step-a'); await p2.wait_for_timeout(6500)
        f2 = await (await p2.query_selector('#cnl-ov iframe')).content_frame(); await p2.wait_for_timeout(4500); await f2.locator('#nn').click(); await p2.wait_for_timeout(4500); v0 = await f2.evaluate(VID); await c2.close()
        ok(T + f'the video is the size it was in the mock-up before ({v0[0]} x {v0[1]})', vid == v0, [vid, v0])
        y0 = await bys_answer(b, BEFORE, W, H)
        ok(T + 'that answer’s card is the height it was, and ends where it did', y and y0 and y['h'] == y0['h'] and y['bottom'] == y0['bottom'], [y and (y['h'], y['bottom']), y0 and (y0['h'], y0['bottom'])])

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        for W, H in SIZES: await run(b, W, H)
        await b.close()
    bad = [n for n, c in res if not c]; print(f'\n{len(res) - len(bad)} of {len(res)} passed'); sys.exit(1 if bad else 0)
asyncio.run(main())
