#!/usr/bin/env python3
"""The Sign-in troubleshooter (mock-up 6.78): its first screen is titled Troubleshooter; How to sign in opened from it asks
after each step and waits; No shows one plain list whose rows open real help pages; Done on a help page comes back to the
step's question; the main route is still the run-through. Must fail on the mock-up before.
usage: python3 scripts/check_troubleshooter_678.py http://127.0.0.1:PORT/preview/mockup-6.78.html [quick]
Served over http with Range support (the videos). Chromium only: real Safari is not checked here."""
import asyncio, json, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]; QUICK = len(sys.argv) > 2
SIZES = [(375, 676), (414, 715), (414, 848), (375, 548)]   # David's iPhone 11 in Display Zoom; iPhone 11 Safari; Home Screen; the SE in Safari
if QUICK: SIZES = SIZES[:1]
WANT = [   # step, question, [first words of each choice, the page it opens]
 ('Does it show this screen?', [('I can’t find the text', 's4-activation'), ('A different page opened', 's4-help')]),
 ('Does it show this screen?', [('Nothing happened when I tapped', 's4-help'), ('An NHS page opened, but not this one', 's4-nhs')]),
 ('Does it show this screen?', [('I don’t have an NHS login yet', 's4-setup'), ('I’ve forgotten my password', 's4-pw'), ('NHS login shows an error', 's4-cannot'), ('None of these', 's5-2')]),
 ('Did your security code work?', [('No code arrived', 's4-code'), ('My mobile number has changed', 's4-mobile'), ('None of these', 's5-2')]),
 ('Does it show this screen?', [('I’m still on an NHS login page', 's5-2'), ('The App can’t find my account', 's4-problems'), ('None of these', 's4-help')]),
 ('Does it show this screen?', [('The phone number isn’t mine', 's4-1b'), ('No App code arrived', 's4-appcode'), ('None of these', 's4-help')]),
 ('Does it show this screen?', [('Still need help?', 's4-help')]),
]
res = []
def ok(name, cond, detail=''):
    res.append((name, bool(cond), detail)); print(('PASS ' if cond else 'FAIL ') + name + ((' :: ' + str(detail)[:230]) if (detail != '' and not cond) else ''), flush=True)

SEEN = '''()=>{ function R(e){var r=e.getBoundingClientRect(); return [r.left,r.top,r.right,r.bottom].map(function(v){return Math.round(v*10)/10})}
 function shown(e){ if(!e) return false; var c=getComputedStyle(e), r=e.getBoundingClientRect(); return c.visibility!=='hidden'&&c.display!=='none'&&parseFloat(c.opacity)>.5&&r.width>0; }
 var ps=[...document.querySelectorAll('.ps')].filter(function(e){return getComputedStyle(e).visibility!=='hidden'}).pop(); if(!ps) return null;
 var bx=ps.querySelector('.in6'), wh=ps.querySelector('.wh7'), phn=ps.querySelector('.phn'), vd=ps.querySelector('.vd'), o={};
 o.box=shown(bx)?R(bx):null; o.phn=R(phn); o.vid=R(ps.querySelector('video')); o.vdShown=shown(vd); o.vd=R(vd); o.tp=R(document.querySelector('#tp')); o.pg=R(document.querySelector('#pg'));
 o.head=bx?[...bx.querySelectorAll('.dn7,.yt7')].filter(shown).map(function(e){return e.textContent.replace(/\\s+/g,' ').trim()}):[];
 o.q=bx&&shown(bx.querySelector('.q7b'))?bx.querySelector('.q7b').textContent:''; o.qa=bx&&shown(bx.querySelector('.q7a'))?bx.querySelector('.q7a').textContent.replace(/\\s+/g,' '):'';
 o.yn=bx?[...bx.querySelectorAll('.a7')].filter(shown).map(function(e){return {t:e.textContent,r:R(e),tab:e.tabIndex}}):[];
 o.watch=bx?[...bx.querySelectorAll('.gp7 button')].filter(shown).map(function(e){return {t:e.textContent,r:R(e)}}):[];
 o.upShown=bx?shown(bx.querySelector('.up')):false;
 o.words=bx&&shown(bx)?[...bx.querySelectorAll('.yt7 span,.q7a,.q7b,.a7,.gp7 button span,.gp7 button small')].filter(shown).map(function(e){ var c=e.closest('button,.yt7,.q7')||e, w=c.clientWidth-parseFloat(getComputedStyle(c).paddingLeft)-parseFloat(getComputedStyle(c).paddingRight); var rg=document.createRange(); rg.selectNodeContents(e); var m=0; [...rg.getClientRects()].forEach(function(x){m=Math.max(m,x.width)}); return [e.textContent.slice(0,22),Math.round(m),Math.round(w)]; }):[];
 var e7=ps.querySelector('.e7'); o.e7=e7?[parseFloat(getComputedStyle(e7).opacity),e7.naturalWidth]:null; o.ring=phn.classList.contains('k7'); o.big=phn.classList.contains('big');
 o.list=shown(wh)?{r:R(wh),h:wh.querySelector('h3').textContent,p:shown(wh.querySelector('.wh7-p'))?wh.querySelector('.wh7-p').textContent:'',rows:[...wh.querySelectorAll('.wr7')].map(function(a){return {t:a.querySelector('b').textContent,s:a.querySelector('small').textContent,href:a.getAttribute('href'),r:R(a),tab:a.tabIndex}})}:null;
 var nn=document.querySelector('#nn'), np=document.querySelector('#np'); o.next=nn.querySelector('span').textContent; o.pause=shown(np); o.line=(document.querySelector('#pg .pg-t')||{}).textContent||''; o.lineShown=shown(document.querySelector('#pg .pg-t'));
 o.hh=ps.querySelector('.hh .vh').textContent; o.hs=[...ps.querySelectorAll('.hs>span')].filter(shown).map(function(e){return e.textContent});
 return o; }'''

async def run(b, W, H):
    T = f'{W}x{H} '
    c = await b.new_context(viewport={'width': W, 'height': H}); pg = await c.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(URL + '#cover'); await pg.wait_for_timeout(700); await pg.evaluate("localStorage.clear();sessionStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(700)
    async def fr(i):
        el = await pg.query_selector(f'#{i}-ov iframe'); return await el.content_frame() if el else None
    async def page(): return await pg.evaluate("[(document.querySelector('.stage>.screen.on')||{}).id, !!(document.querySelector('#hsi-ov')&&document.querySelector('#hsi-ov').classList.contains('on'))]")
    async def ask(h, p, wait=2700):   # to the end of step p's video; the box comes
        v = await h.evaluate(f"PRES.B.findIndex(x=>x.k==='vd'&&x.p==={p})"); await h.evaluate(f"PRES.go({v},PRES.VL+PRES.total({p})+.05,null,true)"); await pg.wait_for_timeout(wait)

    # ---------- 1. the first screen ----------
    await pg.evaluate("location.hash='#s4'"); await pg.wait_for_timeout(900)
    row = await pg.evaluate("(()=>{var a=document.querySelector(\"#s4 a[href='#signin']\"); return a?a.textContent.replace(/\\s+/g,' ').trim():''})()")
    ok(T + 'Troubleshooting has the row Sign-in troubleshooter', row.startswith('Sign-in troubleshooter'), row)
    await pg.click("#s4 a[href='#signin']"); await pg.wait_for_timeout(4800)
    sg = await fr('sig')
    s1 = await sg.evaluate("""()=>{ var hh=document.querySelector('.hh'), r=hh.getBoundingClientRect(), bx=document.getElementById('bx').getBoundingClientRect(), sep=document.querySelector('.sep').getBoundingClientRect();
      var cs=[...document.querySelectorAll('.hc.rd')].map(function(c){ var r=c.getBoundingClientRect(); return {t:c.querySelector('.hc-t b').textContent,d:c.querySelector('small').textContent,go:c.getAttribute('data-go'),r:[r.top,r.bottom].map(Math.round)}; });
      return {t:hh.querySelector('.vh').textContent, fs:parseFloat(getComputedStyle(hh).fontSize), lines:Math.round(r.height/(parseFloat(getComputedStyle(hh).fontSize)*1.12)), right:r.right, bx:bx.left, sub:document.querySelector('.hs span').textContent,
        lead:document.querySelector('.rd-lead').textContent, help:document.querySelector('.rd-help').textContent.trim(), bar:document.querySelector('#pg .t').textContent, cards:cs, tp:document.querySelector('#tp').getBoundingClientRect().top, hb:document.querySelector('.rd-help').getBoundingClientRect().bottom, title:document.title}; }""")
    ok(T + 'the page it opens is titled Troubleshooter', s1['t'] == 'Troubleshooter' and 'Let’s sign in' not in json.dumps(s1, ensure_ascii=False), s1['t'])
    ok(T + 'its title is one line, clear of Contents', s1['lines'] == 1 and s1['right'] < s1['bx'] - 4, [s1['lines'], s1['right'], s1['bx']])
    ok(T + 'under the title: Sign-in, step by step; the bar names Sign-in troubleshooter', s1['sub'] == 'Sign-in, step by step' and s1['bar'].endswith('Sign-in troubleshooter'), [s1['sub'], s1['bar']])
    ok(T + 'the lead and the two parts read as agreed', s1['lead'] == 'Let’s find what’s stopping you. It takes two short parts.' and [x['t'] for x in s1['cards']] == ['Before you sign in', 'How to sign in']
       and s1['cards'][0]['d'] == '5 quick checks of your account details.' and s1['cards'][1]['d'] == '7 short steps. After each one, we ask if it worked.', s1['cards'])
    ok(T + 'the first screen fits above the bar', s1['hb'] <= s1['tp'] - 4, [s1['hb'], s1['tp']])
    # ---------- 2. How to sign in, opened from it ----------
    await sg.click(".hc[data-go='s3']"); await pg.wait_for_timeout(3600)
    h = await fr('hsi')
    try: ts = await h.evaluate("PRES.ts()")
    except Exception as e: ts = 'no PRES.ts: ' + str(e)[:60]
    ok(T + 'How to sign in opened from the troubleshooter runs the troubleshooter way', ts is True, ts)
    if ts is not True:
        await c.close(); return
    fs = await h.evaluate("parseFloat(getComputedStyle([...document.querySelectorAll('#pre .hh')].pop()).fontSize)")
    ok(T + 'the title is the same size as How to sign in’s', abs(fs - s1['fs']) < .15, [fs, s1['fs']])
    pts = await h.evaluate("[...document.querySelectorAll('#pre .pr-p')].filter(e=>getComputedStyle(e).display!=='none').map(e=>e.querySelector('.vh').textContent)")
    ok(T + 'its opening says it asks after each step (three points)', len(pts) == 3 and pts[1] in ('After each step, we ask if it worked. Tap Yes or No.', 'We ask if each step worked. Tap Yes or No.'), pts)   # the second: 7.02, the fact first
    await pg.wait_for_timeout(1500); await h.click('#nn'); await pg.wait_for_timeout(500)
    await ask(h, 0)
    a = await h.evaluate("[PRES.asking(), PRES.state.b, PRES.state.t]"); m = await h.evaluate(SEEN)
    ok(T + 'at the end of step 1 the box asks', a[0] is True and m['head'] == ['Your turn'] and m['q'] == WANT[0][0] and [y['t'] for y in m['yn']] == ['Yes', 'No'] and not m['upShown'], [a, m['head'], m['q']])
    await pg.wait_for_timeout(10500); a2 = await h.evaluate("[PRES.asking(), PRES.state.b, PRES.state.t]")
    ok(T + 'and waits: 10 seconds later it is still asking, on the same step', a2[0] is True and a2[1] == a[1] and abs(a2[2] - a[2]) < .01, [a, a2])
    m = await h.evaluate(SEEN)
    ok(T + 'the box says to do the step on the iPhone' + (' (the small iPhone gives that line up)' if H < 600 else ''), (m['qa'] == 'Do step 1 on your iPhone.') if H >= 600 else True, m['qa'])
    ok(T + 'Yes and No are at least 44 by 44, side by side, and can be reached by keyboard', all(y['r'][2] - y['r'][0] >= 44 and y['r'][3] - y['r'][1] >= 44 and y['tab'] == 0 for y in m['yn']) and abs(m['yn'][0]['r'][1] - m['yn'][1]['r'][1]) < 1 and m['yn'][1]['r'][0] - m['yn'][0]['r'][2] >= 6, m['yn'])
    ok(T + 'Watch again and Watch slowly are under them', [w['t'][:11] for w in m['watch']] == ['Watch again', 'Watch slowl'] and all(w['r'][3] - w['r'][1] >= 44 for w in m['watch']) and m['watch'][0]['r'][1] > m['yn'][0]['r'][3], m['watch'])
    ok(T + 'the box is in the left column, clear of the phone, inside the page', m['box'][2] <= m['phn'][0] - 6 and m['box'][3] <= m['vd'][3] + .5 and m['box'][3] <= m['pg'][1] - 8, [m['box'], m['phn'], m['vd'], m['pg']])
    ok(T + 'every line of words in the box has room to spare (4%)', all(w[1] <= w[2] * .96 for w in m['words']), [w for w in m['words'] if w[1] > w[2] * .96])
    ok(T + 'the phone shows the step’s last picture, with a ring', m['e7'] and m['e7'][0] > .95 and m['e7'][1] > 0 and m['ring'], [m['e7'], m['ring']])
    ok(T + 'Next reads Skip, there is no Pause, the step line stays', m['next'] == 'Skip' and not m['pause'] and m['lineShown'] and m['line'].startswith('Step 1 of 7'), [m['next'], m['pause'], m['line']])
    vid_ts = m['vid']
    # ---------- 3. No: the list ----------
    await h.click('.ps .a7[data-yn="0"] >> visible=true'); await pg.wait_for_timeout(900); m = await h.evaluate(SEEN)
    L = m['list']
    ok(T + 'No shows What happened? as one list, in place of the step', bool(L) and L['h'] == 'What happened?' and not m['vdShown'] and [r['t'] for r in L['rows']] == [x[0] for x in WANT[0][1]], L)
    ok(T + 'the list is inside the page; each row is at least 44 high', bool(L) and L['r'][3] <= m['pg'][1] - 8 and all(r['r'][3] - r['r'][1] >= 44 and r['tab'] == 0 for r in L['rows']), [L and L['r'], m['pg']])
    await h.click('#nb'); await pg.wait_for_timeout(700); a = await h.evaluate("[PRES.wh(), PRES.asking()]")
    ok(T + 'Back closes the list: the question again', a == [-1, True], a)
    await h.click('.ps .a7[data-yn="1"] >> visible=true'); await pg.wait_for_timeout(1500); a = await h.evaluate("[PRES.B[PRES.state.b].p, PRES.state.res[0][0], PRES.asking()]")
    ok(T + 'Yes: step 1 is done and step 2 starts', a == [1, 'ok', False], a)
    if W == SIZES[0][0] and H == SIZES[0][1]:
        # ---------- 4. every step's question and choices; each choice opens a page that exists ----------
        for p, (q, rows) in enumerate(WANT):
            await ask(h, p, 2500); m = await h.evaluate(SEEN)
            await h.click('.ps .a7[data-yn="0"] >> visible=true'); await pg.wait_for_timeout(700); m2 = await h.evaluate(SEEN); L = m2['list'] or {'rows': [], 'r': [0, 0, 0, 0]}
            got = [(r['t'], r['href'].replace('index.html#', '')) for r in L['rows']]
            exist = await pg.evaluate("(ids)=>ids.every(function(i){var e=document.getElementById(i); return !!e&&e.classList.contains('screen')})", [x[1] for x in rows])
            ok(T + f'step {p+1}: the question, the choices and their pages', m['q'] == q and got == rows and exist and L['r'][3] <= m2['pg'][1] - 8 and all(len(r['s']) > 8 for r in L['rows']), [m['q'], got, exist])
            await h.click('#nb'); await pg.wait_for_timeout(450)
        # ---------- 5. a choice opens its help page; Done comes back to the step's question ----------
        await ask(h, 2, 2500); await h.click('.ps .a7[data-yn="0"] >> visible=true'); await pg.wait_for_timeout(700)
        await h.click('.wh7 .wr7 >> visible=true >> nth=1'); await pg.wait_for_timeout(1300)
        pgs = await page(); hint = await pg.evaluate("(document.querySelector('.stage>.screen.on .bnav .eyt-hint span')||{}).textContent||''")
        ok(T + 'a choice opens its help page, which says Done goes back to signing in', pgs == ['s4-pw', False] and hint == 'Tap Done to go back to signing in', [pgs, hint])
        await pg.click(".stage>.screen.on .bnav .nav-done"); await pg.wait_for_timeout(2300)
        pgs = await page(); a = await h.evaluate("[PRES.ts(), PRES.B[PRES.state.b].p, PRES.asking(), PRES.wh()]")
        ok(T + 'Done comes back to step 3’s question, still the troubleshooter', pgs == ['s3', True] and a == [True, 2, True, -1], [pgs, a])
        # ---------- 6. Watch again; Watch slowly ----------
        await h.click('.ps .rc7 >> visible=true'); await pg.wait_for_timeout(1200); a = await h.evaluate("[PRES.asking(), PRES.state.rep, PRES.state.t<PRES.VL+3]")
        ok(T + 'Watch again plays the step again', a == [False, -1, True], a)
        await ask(h, 2, 2600); a = await h.evaluate("[PRES.asking(), PRES.B[PRES.state.b].p]"); ok(T + 'and then asks again', a == [True, 2], a)
        await h.click('.ps .rs7 >> visible=true'); await pg.wait_for_timeout(1200); a = await h.evaluate("[PRES.asking(), PRES.state.rep]")
        ok(T + 'Watch slowly repeats the step', a == [False, 2], a)
        await h.click('#nn'); await pg.wait_for_timeout(600); a = await h.evaluate("[PRES.asking(), PRES.state.rep, PRES.B[PRES.state.b].p]")
        ok(T + 'Next while it repeats: the step’s question (it is not skipped)', a == [True, -1, 2], a)
        # ---------- 7. a video made Bigger goes back for the question ----------
        v3 = await h.evaluate("PRES.B.findIndex(x=>x.k==='vd'&&x.p===3)"); await h.evaluate(f"PRES.go({v3},PRES.VL+2,null,false)"); await pg.wait_for_timeout(500)
        await h.click('.ps .bgb >> visible=true'); await pg.wait_for_timeout(500); big = (await h.evaluate(SEEN))['big']
        await ask(h, 3, 2700); m = await h.evaluate(SEEN)
        ok(T + 'a video made Bigger goes back to its place when the question comes', big is True and m['big'] is False and m['q'] == WANT[3][0] and m['box'][2] <= m['phn'][0] - 6, [big, m['big'], m['box'], m['phn']])
        await h.click('.ps .bgb >> visible=true'); await pg.wait_for_timeout(500); m = await h.evaluate(SEEN); a = await h.evaluate("PRES.asking()")
        ok(T + 'made Bigger while the question waits: the picture alone, large; the question is still waiting', m['big'] is True and m['box'] is None and a is True and m['e7'][0] > .95 and m['phn'][2] - m['phn'][0] > 230, [m['big'], m['box'], a, m['phn']])
        await h.click('.ps .bgb >> visible=true'); await pg.wait_for_timeout(500); m = await h.evaluate(SEEN)
        ok(T + 'Smaller brings the question back', m['big'] is False and bool(m['box']) and m['q'] == WANT[3][0], [m['big'], m['box']])
        # ---------- 8. the results: step 1 Yes, step 2 skipped, step 3 No, steps 4 to 7 Yes ----------
        e = await h.evaluate("PRES.B.length-1"); await h.evaluate(f"PRES.go({e},0,null,true)"); await pg.wait_for_timeout(4200)
        await h.click('.go.ri >> visible=true'); await pg.wait_for_timeout(1200)   # Watch again: from step 1, nothing answered
        await ask(h, 0, 2500); await h.click('.ps .a7[data-yn="1"] >> visible=true'); await pg.wait_for_timeout(900)
        await ask(h, 1, 2500); await h.click('#nn'); await pg.wait_for_timeout(900)
        a = await h.evaluate("[PRES.B[PRES.state.b].p, JSON.stringify(PRES.state.res[1])]"); ok(T + 'Skip on a question goes to the next step, unanswered', a == [2, '[null]'], a)
        await ask(h, 2, 2500); await h.click('.ps .a7[data-yn="0"] >> visible=true'); await pg.wait_for_timeout(700); await h.click('#nn'); await pg.wait_for_timeout(900)
        a = await h.evaluate("[PRES.B[PRES.state.b].p, PRES.wh()]"); ok(T + 'Skip on the list goes to the next step', a == [3, -1], a)
        for p in range(3, 7):
            await ask(h, p, 2500); await h.click('.ps .a7[data-yn="1"] >> visible=true'); await pg.wait_for_timeout(900 if p < 6 else 4300)
        a = await h.evaluate("[PRES.B[PRES.state.b].k, JSON.stringify(PRES.state.res), document.querySelector('.ag-h').textContent]")
        ok(T + 'Yes on step 7 ends it, with what was answered', a[0] == 'end' and json.loads(a[1]) == [['ok'], [None], [{'r': 'no'}], ['ok'], ['ok'], ['ok'], ['ok']] and a[2] == 'Let’s sort this out', a)
        hp = await h.query_selector_all('.ag-i .pill.help >> visible=true'); ans = await h.query_selector_all('.ag-i .pill.ans >> visible=true')
        ok(T + 'the results show Get help for the step answered No, and Answer for the one skipped', len(hp) == 1 and len(ans) == 1, [len(hp), len(ans)])
        if hp:
            await hp[0].click(); await pg.wait_for_timeout(900); a = await h.evaluate("[PRES.B[PRES.state.b].p, PRES.wh()]"); pgs = await page()
            ok(T + 'Get help opens that step’s list of choices (inside How to sign in)', a == [2, 2] and pgs == ['s3', True], [a, pgs])
            await h.click('#nb'); await pg.wait_for_timeout(500); await h.click('.ps .a7[data-yn="1"] >> visible=true'); await pg.wait_for_timeout(900)
        await h.evaluate(f"PRES.go({e},0,null,true)"); await pg.wait_for_timeout(4300)
        ans = await h.query_selector_all('.ag-i .pill.ans >> visible=true'); hd = await h.evaluate("document.querySelector('.ag-h').textContent")
        ok(T + 'then only the skipped step is left: Nearly there', len(ans) == 1 and hd == 'Nearly there', [len(ans), hd])
        if ans:
            await ans[0].click(); await pg.wait_for_timeout(900); a = await h.evaluate("[PRES.B[PRES.state.b].p, PRES.asking()]"); ok(T + 'Answer goes to that step’s question', a == [1, True], a)
            await h.click('.ps .a7[data-yn="1"] >> visible=true'); await pg.wait_for_timeout(900)
        await h.evaluate(f"PRES.go({e},0,null,true)"); await pg.wait_for_timeout(4300)
        a = await h.evaluate("[document.querySelector('.ag-h').textContent, document.querySelector('.ag-p').textContent]"); stg = await pg.evaluate("sessionStorage.getItem('gmey-stages')")
        go6 = await h.evaluate("[...document.querySelectorAll('.ag-e.e1 .go')].filter(e=>getComputedStyle(e).display!=='none').map(e=>e.textContent.trim())")
        ok(T + 'every step Yes: Well done, You’re signed in; the troubleshooter page gets its Done tick', a == ['Well done', 'You’re signed in to the App.'] and '"hsi":"done"' in (stg or '') and go6 == ['Watch again', 'Finish'], [a, stg, go6])
        # ---------- 9. a reload part-way carries on the troubleshooter way ----------
        await h.click('.go.ri >> visible=true'); await pg.wait_for_timeout(1200); await ask(h, 0, 2500); await h.click('.ps .a7[data-yn="1"] >> visible=true'); await pg.wait_for_timeout(1500)
        await pg.reload(); await pg.wait_for_timeout(4200); h = await fr('hsi')
        a = await h.evaluate("[PRES.ts(), PRES.B[PRES.state.b].k, PRES.state.resume>0, document.querySelector('.ag-h').textContent]")
        ok(T + 'after a reload it is still the troubleshooter, at Account sign in (Carry on)', a[0] is True and a[1] == 'ag' and a[2] is True and a[3] == 'Account sign in', a)
        await h.click('.go.cont >> visible=true'); await pg.wait_for_timeout(1500); a = await h.evaluate("[PRES.B[PRES.state.b].p, JSON.stringify(PRES.state.res[0])]")
        ok(T + 'Carry on: step 2, with step 1 still ticked', a == [1, '["ok"]'], a)
    # ---------- 10. the main route is the run-through, as before ----------
    await pg.evaluate("location.hash='#hv'"); await pg.wait_for_timeout(2400); await pg.evaluate("location.hash='#s3'"); await pg.wait_for_timeout(3200); h = await fr('hsi')
    a = await h.evaluate("[PRES.ts(), PRES.B[PRES.state.b].k, PRES.state.resume]")
    ok(T + 'from Find your team, How to sign in is the run-through, from its first screen', a[0] is False and a[1] == 'ag' and a[2] < 0, a)
    pts = await h.evaluate("[...document.querySelectorAll('#pre .pr-p')].filter(e=>getComputedStyle(e).display!=='none').map(e=>e.querySelector('.vh').textContent)")
    ok(T + 'its opening is as before (Each step moves on by itself)', len(pts) == 3 and pts[1] == 'Each step moves on by itself. Tap Pause if you need more time.', pts)
    await pg.wait_for_timeout(1200); await h.click('#nn'); await pg.wait_for_timeout(500); await ask(h, 0, 2700); m = await h.evaluate(SEEN); a = await h.evaluate("[PRES.asking(), PRES.B[PRES.state.b].p]")
    ok(T + 'the end of step 1 says Step 1 done, Up next; no question; Next and Pause as before', a == [False, 0] and m['head'] == ['Step 1 done'] and m['upShown'] and m['q'] == '' and m['yn'] == [] and m['next'] == 'Next' and m['pause'] and not m['ring'] and m['e7'][0] < .05, [a, m['head'], m['next'], m['pause'], m['e7']])
    ok(T + 'the video is the same size and in the same place both ways', m['vid'] == vid_ts, [m['vid'], vid_ts])
    await pg.wait_for_timeout(8600); a = await h.evaluate("[PRES.B[PRES.state.b].p]")
    ok(T + 'and it moves on to step 2 by itself', a == [1], a)
    # ---------- 11. and back to the troubleshooter: from its first screen ----------
    await pg.evaluate("location.hash='#signin'"); await pg.wait_for_timeout(2600); await pg.evaluate("location.hash='#s3'"); await pg.wait_for_timeout(3000)
    a = await h.evaluate("[PRES.ts(), PRES.B[PRES.state.b].k, PRES.state.resume]")
    ok(T + 'from the troubleshooter page again: the troubleshooter way, from its first screen', a[0] is True and a[1] == 'ag' and a[2] < 0, a)
    ok(T + 'no script errors', not errs, errs[:3])
    await c.close()

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        for (W, H) in SIZES:
            try: await run(b, W, H)
            except Exception as e: ok(f'{W}x{H} ran to the end', False, repr(e)[:300])
        try: await tail(b)
        except Exception as e: ok('the last two checks ran', False, repr(e)[:200])
        await b.close()
    bad = [r for r in res if not r[1]]
    print(f'\n{len(res)-len(bad)} of {len(res)} passed'); sys.exit(1 if bad else 0)
async def tail(b):
    if True:
        # the fixed page under it (Classic pages) carries the same name
        c = await b.new_context(viewport={'width': 375, 'height': 676}); pg = await c.new_page()
        await pg.goto(URL + '#cover'); await pg.wait_for_timeout(600); await pg.evaluate("localStorage.clear();sessionStorage.clear();localStorage.setItem('gmey-skin','classic')"); await pg.reload(); await pg.wait_for_timeout(600)
        await pg.evaluate("location.hash='#signin'"); await pg.wait_for_timeout(1200)
        t = await pg.evaluate("[(document.querySelector('.stage>.screen.on')||{}).id, document.querySelector('#signin h1').textContent, document.querySelector('#signin').getAttribute('data-title'), !!(document.querySelector('#sig-ov')&&document.querySelector('#sig-ov').classList.contains('on'))]")
        ok('Classic pages: the fixed page is titled Sign-in troubleshooter', t == ['signin', 'Sign-in troubleshooter', 'Sign-in troubleshooter', False], t)
        await c.close()
        # the run-through reaching its end does not tick How to sign in as done on the troubleshooter page
        c = await b.new_context(viewport={'width': 375, 'height': 676}); pg = await c.new_page()
        await pg.goto(URL + '#cover'); await pg.wait_for_timeout(600); await pg.evaluate("localStorage.clear();sessionStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(600)
        await pg.evaluate("location.hash='#hv'"); await pg.wait_for_timeout(2400); await pg.evaluate("location.hash='#s3'"); await pg.wait_for_timeout(3200)
        h = await (await pg.query_selector('#hsi-ov iframe')).content_frame(); await h.click('#nn'); await pg.wait_for_timeout(500)
        e = await h.evaluate("PRES.B.length-1"); await h.evaluate(f"PRES.go({e},0,null,true)"); await pg.wait_for_timeout(4300)
        t = await h.evaluate("[PRES.ts(), document.querySelector('.ag-h').textContent, [...document.querySelectorAll('.ag-e.e1 .go')].filter(e=>getComputedStyle(e).display!=='none').map(e=>e.textContent.trim())]"); stg = await pg.evaluate("sessionStorage.getItem('gmey-stages')")
        ok('the run-through’s end is as before, and leaves no Done tick on the troubleshooter page', t == [False, 'That’s how to sign in', ['Watch again', 'Finish', 'Still can’t sign in? Get help']] and 'hsi' not in (stg or ''), [t, stg])
        await c.close()
asyncio.run(main())
