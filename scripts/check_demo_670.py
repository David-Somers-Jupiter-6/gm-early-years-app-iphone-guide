#!/usr/bin/env python3
"""Mock-up 6.70 (6.69 with Watch again on the video, above the Bigger tab): How to sign in on one calm page design. Each step: a card before it (Up next, its name, a bar),
the step itself, then "Watch step n again" and on to the next step by itself.
Checked at the iPhone 11's two sizes and at David's own phone: his iPhone 11 is set to Display Zoom, so the guide is
375 wide on it (about 375x676 in Safari). Real Safari breaks the instructions onto more lines than Chromium does.
usage: python3 scripts/check_demo_670.py http://127.0.0.1:PORT/preview/mockup-6.70.html
Serve the repository over http with Range support (the videos need it)."""
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]
SIZES = [('iPhone 11 Safari', 414, 715), ('iPhone 11 Home Screen', 414, 848), ('David’s iPhone 11 (Display Zoom) Safari', 375, 676)]
N = [0, 0]
def ok(c, m):
    N[1] += 1; N[0] += 1 if c else 0; print(('PASS ' if c else 'FAIL ') + m)
TITLES = ['Open your Activation Link', 'Sign in with NHS login', 'Email and password', 'Enter the security code', 'Trust this device', 'Enter your App code', 'You are signed in']
SHOWN = """function shown(e){ if(!e) return false; var r=e.getBoundingClientRect(), c=getComputedStyle(e); if(r.width<2||r.height<2||c.visibility!=='visible') return false;
   for(var n=e;n&&n.nodeType===1;n=n.parentElement){ if(parseFloat(getComputedStyle(n).opacity)<.5) return false; } return true; }
  function rc(e){ var r=e.getBoundingClientRect(); return [Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height)]; }"""
POS = "()=>{var s=PRES.state,x=PRES.B[s.b];return {k:x.k,p:x.p,t:+s.t.toFixed(2),play:!!s.play}}"
PLAYING = "()=>[...document.querySelectorAll('video')].map((v,i)=>v.paused?-1:i).filter(i=>i>=0)"
OPEN = "()=>{" + SHOWN + """ var pre=document.getElementById('pre'), c=pre.querySelector('.o7-card'), nn=document.getElementById('nn');
  return {sub:pre.querySelector('.hs span').textContent.trim(), pts:[...pre.querySelectorAll('.pr-x .vh')].map(e=>e.textContent), marks:[...pre.querySelectorAll('.pr-p')].map(li=>li.querySelectorAll('.ty mark').length),
          card:shown(c)?c.textContent.trim():null, line:shown(document.querySelector('#pg .pg-t')), ring:document.documentElement.classList.contains('cue'),
          room:Math.round(nn.getBoundingClientRect().top-c.getBoundingClientRect().bottom), wide:document.documentElement.scrollWidth-innerWidth}; }"""
STEP = "(p)=>{" + SHOWN + """ var ps=document.querySelectorAll('.ps')[p], vd=ps.querySelector('.vd'), card=ps.querySelector('.in6 .up'), ph=ps.querySelector('.phn'), V=ps.querySelector('video'), wa=ps.querySelector('.wa7'), np=document.getElementById('np');
  var rows=[...ps.querySelectorAll('li.ti')], low=0; rows.forEach(function(li){ if(shown(li)) low=Math.max(low,li.getBoundingClientRect().bottom); });
  return {card:shown(card)?{label:card.querySelector('.up-l').textContent.trim(),title:card.querySelector('.up-t').textContent.trim(),line:card.querySelector('.up-s').textContent.trim(),num:!!card.querySelector('.up-n'),
            fill:parseFloat((card.querySelector('.up-b i').style.transform||'').replace('scaleX(','')||0), r:rc(card)}:null,
          rows:rows.filter(shown).length, ticks:rows.filter(function(li){ var d=li.querySelector('.tn .dn'); return d&&parseFloat(d.style.opacity||0)>.9; }).length, listBottom:Math.round(low),
          phone:rc(ph), video:rc(V), vt:+V.currentTime.toFixed(2), vpaused:V.paused, bigger:shown(ps.querySelector('.bgb')), biggerTop:Math.round(ps.querySelector('.bgb').getBoundingClientRect().top), biggerBottom:Math.round(ps.querySelector('.bgb').getBoundingClientRect().bottom),
          label:shown(document.querySelector('#pg .pg-t')), labelTop:Math.round(document.querySelector('#pg .pg-t').getBoundingClientRect().top), low:document.documentElement.classList.contains('walow'), bars:Math.round(document.querySelector('#pg .pg-bars').getBoundingClientRect().top), colBottom:Math.round(vd.getBoundingClientRect().bottom),
          wa:shown(wa)?{t:wa.textContent.trim(), r:rc(wa)}:null, next:document.querySelector('#nn span').textContent,
          fill:parseFloat((document.querySelector('#nn .nf').style.transform||'').replace('scaleX(','')||0), mid:shown(np)?np.getAttribute('aria-label'):null, wide:document.documentElement.scrollWidth-innerWidth}; }"""
END = "()=>{" + SHOWN + """ var ag=document.getElementById('ag'), tp=document.getElementById('tp').getBoundingClientRect().top, low=0, small=99;
  ag.querySelectorAll('*').forEach(function(e){ if(shown(e)){ low=Math.max(low,e.getBoundingClientRect().bottom); } });
  var bs=[...ag.querySelectorAll('.ag-e.e1 .go')].filter(shown); bs.forEach(function(b){ small=Math.min(small,b.getBoundingClientRect().height); });
  return {head:ag.querySelector('.ag-h').textContent.trim(), p:ag.querySelector('.ag-p').textContent.trim(), sub:ag.querySelector('.hs span').textContent.trim(),
          ticks:[...ag.querySelectorAll('.ag-i .dn')].filter(function(e){return parseFloat(e.style.opacity||0)>.9}).length, buttons:bs.map(function(b){return b.textContent.trim()}),
          room:Math.round(tp-low), wide:document.documentElement.scrollWidth-innerWidth, small:small}; }"""

async def open_guide(b, w, h, clear=True):
    c = await b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2); pg = await c.new_page()
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(URL + '#cover'); await pg.wait_for_timeout(900)
    if clear: await pg.evaluate("localStorage.clear()")
    await pg.evaluate("location.hash='#s3'"); await pg.wait_for_timeout(2800)
    f = await (await pg.query_selector('#hsi-ov iframe')).content_frame()
    return c, pg, f, errs

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        c, pg, f, errs = await open_guide(b, 414, 715)
        kinds = await f.evaluate("PRES.B.map(x=>x.k)"); VL = await f.evaluate("(()=>{var b=PRES.B.findIndex(x=>x.k==='vd'); PRES.go(b,0,null,false); return 3.9})()")
        ok('q' not in kinds and 'hv' not in kinds and kinds.count('vd') == 7 and kinds.count('ti') == 7 and kinds[-1] == 'end', f'the running order is seven steps and the last screen: no question, no separate "Step done" screen ({len(kinds)} blocks)')
        # ---- the opening
        w0 = await f.evaluate("PRES.B[0].w"); await f.evaluate(f"PRES.go(0,{w0}+1,null,true)"); await pg.wait_for_timeout(700); o = await f.evaluate(OPEN)
        ok(o['sub'].lower() == '3 things to know' and len(o['pts']) == 3 and o['marks'] == [1, 1, 1], f'the opening has three points with one highlight each ({o["sub"]}, {o["marks"]})')
        ok(o['pts'] == ['There are 7 short steps. Watch each one, then do the same on your phone.', 'Each step moves on by itself. Tap Pause if you need more time.', 'Have ready: your Activation Link text, and your NHS login email and password.'], f'the three points read as agreed ({o["pts"]})')
        ok(o['card'] == 'When you’re ready, tap Next to start.' and not o['line'] and o['ring'], f'one card under the points says When you’re ready, tap Next to start; no line above the buttons; Next has its ring ({o["card"]}, line {o["line"]}, ring {o["ring"]})')
        # ---- step 1: the card, then the step, then Watch again, then step 2: no taps after the first
        await f.click('#nn'); await pg.wait_for_timeout(2300); st = await f.evaluate(POS); s = await f.evaluate(STEP, 0); pl = await f.evaluate(PLAYING)
        ok(st['k'] == 'vd' and st['p'] == 0 and s['card'] and s['card']['label'] == 'Up next' and s['card']['title'] == TITLES[0] and s['card']['line'] == 'Starts in a moment' and not s['card']['num'] and 0 < s['card']['fill'] < 1,
           f'before step 1: a card reads Up next, Open your Activation Link, Starts in a moment, with a bar filling and no number ({s["card"]})')
        ok(s['card'] and s['card']['r'][1] == s['phone'][1] and s['rows'] == 0 and pl == [] and s['vt'] < .3, f'the card is level with the phone, the instructions are not shown yet and the phone is still (card top {s["card"] and s["card"]["r"][1]}, phone top {s["phone"][1]}, rows {s["rows"]}, playing {pl})')
        ok(not s['bigger'] and s['label'] and s['fill'] == 0 and s['mid'] == 'Pause' and s['next'] == 'Next', f'while the card shows: no Bigger, the step line stays, Next does not fill, the middle button is Pause ({s["bigger"]}, {s["label"]}, {s["fill"]}, {s["mid"]})')
        await pg.wait_for_timeout(4200); st = await f.evaluate(POS); s = await f.evaluate(STEP, 0); pl = await f.evaluate(PLAYING)
        ok(not s['card'] and s['rows'] == 3 and pl == [0] and s['bigger'] and s['label'], f'then the card goes, the three instructions show, the video plays, Bigger and the line are back ({st}, rows {s["rows"]}, playing {pl})')
        vb = await f.evaluate("PRES.B.findIndex(x=>x.k==='vd'&&x.p===0)"); d = await f.evaluate(f"PRES.B[{vb}].d")
        await f.evaluate(f"PRES.go({vb},{d}-5.5,null,true)"); seen = []; done = None; card2 = None
        for i in range(34):
            await pg.wait_for_timeout(500); st = await f.evaluate(POS); seen.append(st['k'] + str(st['p']))
            if st['k'] == 'vd' and st['p'] == 0 and st['t'] > d - 1.6 and done is None: done = await f.evaluate(STEP, 0)
            if st['k'] == 'vd' and st['p'] == 1 and 1.5 < st['t'] < 3 and card2 is None: card2 = await f.evaluate(STEP, 1)
            if st['k'] == 'vd' and st['p'] == 1 and st['t'] > VL + 1.2: break
        pl = await f.evaluate(PLAYING); order = [k for i, k in enumerate(seen) if i == 0 or seen[i - 1] != k]
        ok(order in (['vd0', 'ti1', 'vd1'], ['vd0', 'vd1']) and pl == [1], f'step 1 (16.0 s, the one that stuck) ends and step 2 starts by itself, with no tap ({order}, playing {pl})')
        ok(done and done['ticks'] == 3 and done['wa'] and done['wa']['t'] == 'Watch again' and done['label'] and done['wa']['r'][1] > done['phone'][1] and done['wa']['r'][1] + done['wa']['r'][3] <= done['biggerTop'] - 4
           and done['wa']['r'][0] >= done['phone'][0] and done['wa']['r'][0] + done['wa']['r'][2] <= done['phone'][0] + done['phone'][2] and 0 < done['fill'] < 1 and not done['card'],
           f'after step 1: three ticks, the step line still shows, Watch again sits on the video above the Bigger tab, Next filling ({done and (done["ticks"], done["wa"], done["label"], done["labelTop"], done["fill"])})')
        ok(card2 and card2['card'] and card2['card']['title'] == TITLES[1] and card2['card']['label'] == 'Up next' and card2['rows'] == 0 and card2['phone'] == done['phone'] and card2['label'] and not card2['wa'],
           f'before step 2: the same card, for Sign in with NHS login; the step line shows, Watch again has gone; the phone is in the same place ({card2 and card2["card"]}, {card2 and card2["phone"]})')
        # ---- Pause on the card; Next on the card starts the step
        vb3 = await f.evaluate("PRES.B.findIndex(x=>x.k==='vd'&&x.p===2)"); await f.evaluate(f"PRES.go({vb3},1.5,null,true)"); await pg.wait_for_timeout(300)
        await f.click('#np'); await pg.wait_for_timeout(300); a = await f.evaluate(POS); await pg.wait_for_timeout(2200); b2 = await f.evaluate(POS); s = await f.evaluate(STEP, 2)
        ok(abs(a['t'] - b2['t']) < .05 and s['card'] and s['card']['line'] == 'Tap Next to start step 3', f'Pause holds the card, and it says what to tap ({a["t"]} then {b2["t"]}, "{s["card"] and s["card"]["line"]}")')
        await f.click('#nn'); await pg.wait_for_timeout(1800); st = await f.evaluate(POS); pl = await f.evaluate(PLAYING); s = await f.evaluate(STEP, 2)
        ok(st['k'] == 'vd' and st['p'] == 2 and pl == [2] and s['vt'] < 2.2 and not s['card'], f'Next on the card starts step 3 from the beginning of its video ({st}, video at {s["vt"]} s)')
        # ---- Watch again
        d3 = await f.evaluate(f"PRES.B[{vb3}].d"); await f.evaluate(f"PRES.go({vb3},{d3}-1.5,null,true)"); await pg.wait_for_timeout(600); await f.click('.ps .wa7 >> visible=true'); await pg.wait_for_timeout(1900); st = await f.evaluate(POS); s = await f.evaluate(STEP, 2)
        ok(st['k'] == 'vd' and st['p'] == 2 and s['vt'] < 2.4 and not s['wa'] and not s['card'], f'Watch again on step 3 plays step 3 from the start of its video, without the card ({st}, video at {s["vt"]} s)')
        # ---- Back
        await f.evaluate(f"PRES.go({vb3},{d3}-1.5,null,true)"); await pg.wait_for_timeout(400); await f.click('#nb'); await pg.wait_for_timeout(600); st = await f.evaluate(POS)
        ok(st['k'] == 'vd' and st['p'] == 2 and VL + 2 < st['t'] < d3 - 3.6, f'Back at the end of a step goes back to its last instruction ({st})')
        # ---- Next only, from the opening to the last screen
        await f.evaluate("PRES.go(0,PRES.B[0].w+1,null,true)"); await pg.wait_for_timeout(400); walk = []
        for i in range(70):
            await f.click('#nn'); await pg.wait_for_timeout(330); st = await f.evaluate(POS); walk.append(st['k'] + str(st['p']))
            if st['k'] == 'end': break
        ok(walk[-1] == 'end6' and not any(k.startswith('q') for k in walk), f'Next alone goes through every step to the last screen, with no question ({len(walk)} taps)')
        await pg.wait_for_timeout(3600); e = await f.evaluate(END)
        ok(e['head'] == 'That’s how to sign in' and e['sub'] == 'All 7 steps' and e['ticks'] == 7 and e['buttons'] == ['Watch again', 'Finish', 'Still can’t sign in? Get help'], f'the last screen: That’s how to sign in, seven ticks, Watch again, Finish, Still can’t sign in? Get help ({e})')
        await f.click('#ag .go.help6'); await pg.wait_for_timeout(1500); cur = await pg.evaluate("(document.querySelector('.screen.on')||{}).id")
        ok(cur == 's4', f'Still can’t sign in? Get help opens Troubleshooting ({cur})')
        ok(not errs, f'no script errors ({errs})'); await c.close()
        # ---- coming back later
        c, pg, f, errs = await open_guide(b, 414, 715)
        for s_ in (0, 1):
            v = await f.evaluate(f"PRES.B.findIndex(x=>x.k==='vd'&&x.p==={s_})"); dd = await f.evaluate(f"PRES.B[{v}].d"); await f.evaluate(f"PRES.go({v},{dd}-1.2,null,true)"); await pg.wait_for_timeout(700)
        await f.evaluate("PRES.go(PRES.B.findIndex(x=>x.k==='vd'&&x.p===2),6,null,true)"); await pg.wait_for_timeout(600)
        await pg.reload(); await pg.wait_for_timeout(4000)
        f = await (await pg.query_selector('#hsi-ov iframe')).content_frame(); await pg.wait_for_timeout(2500)
        r = await f.evaluate("()=>({head:document.querySelector('#ag .ag-h').textContent.trim(), ticks:[...document.querySelectorAll('#ag .ag-i .dn')].filter(e=>parseFloat(e.style.opacity||0)>.9).length, cont:getComputedStyle(document.querySelector('.go.cont')).visibility})")
        if r['cont'] == 'visible': await f.click('#ag .go.cont'); await pg.wait_for_timeout(1700)
        st = await f.evaluate(POS); s = await f.evaluate(STEP, 2)
        ok(r['head'].lower() == 'account sign in' and r['ticks'] == 2 and st['p'] == 2 and st['k'] in ('ti', 'vd') and st['t'] < 3 and (st['k'] == 'ti' or s['card']), f'after closing and reopening: steps 1 and 2 are ticked and Carry on starts step 3 at its card ({r}, {st})')
        ok(not errs, f'no script errors after reopening ({errs})'); await c.close()
        # ---- it fits on an iPhone 11 (Safari and Home Screen); the video has not changed size
        for nm, w, h in SIZES:
            c, pg, f, errs = await open_guide(b, w, h); bad = []; offs = set()
            w0 = await f.evaluate("PRES.B[0].w"); await f.evaluate(f"PRES.go(0,{w0}+1,null,false)"); await pg.wait_for_timeout(600); o = await f.evaluate(OPEN)
            if o['room'] < 12 or o['wide'] > 0 or not o['card']: bad.append(('opening', o))
            vrec = None
            for s_ in range(7):
                v = await f.evaluate(f"PRES.B.findIndex(x=>x.k==='vd'&&x.p==={s_})"); dd = await f.evaluate(f"PRES.B[{v}].d")
                await f.evaluate(f"PRES.go({v},2.2,null,false)"); await pg.wait_for_timeout(450); a = await f.evaluate(STEP, s_)
                cr = a['card'] and a['card']['r']
                if not cr or a['card']['title'] != TITLES[s_] or cr[1] != a['phone'][1] or cr[0] + cr[2] > a['phone'][0] - 6 or cr[1] + cr[3] > a['colBottom'] or a['wide'] > 0: bad.append((s_ + 1, 'card', a['card'], a['phone']))
                await f.evaluate(f"PRES.go({v},{dd}-1.0,null,false)"); await pg.wait_for_timeout(600); z = await f.evaluate(STEP, s_)
                wr = z['wa'] and z['wa']['r']
                off = wr and (z['phone'][1] + z['phone'][3] - wr[1] - wr[3], wr[0] - z['phone'][0], wr[2])
                offs.add(off)
                if not wr or wr[3] < 44 or wr[1] + wr[3] > z['biggerTop'] - 4 or wr[0] < z['phone'][0] + 4 or wr[0] + wr[2] > z['phone'][0] + z['phone'][2] - 4 or z['wide'] > 0: bad.append((s_ + 1, 'watch again', z['wa'], z['phone'], z['biggerTop']))   # (these screens are measured paused, and a paused screen shows Paused in place of the step line, as everywhere)
                vrec = z['video'] if s_ == 0 else vrec
            await f.evaluate("PRES.go(PRES.B.length-1,6,null,false)"); await pg.wait_for_timeout(700); e = await f.evaluate(END)
            if e['room'] < 8 or e['wide'] > 0 or e['small'] < 44: bad.append(('end', e))
            if len(offs) != 1: bad.append(('Watch again is not in the same place on every step', sorted(offs, key=str)))
            ok(not bad, f'{nm} {w}x{h}: the opening, the seven cards, the seven Watch again buttons and the last screen fit; nothing too wide; each card level with the phone; each Watch again button on the video, in the same place on every step, clear of the Bigger tab {bad}')
            print(f'   {nm}: the step video is at (left, top, width, height) {vrec}'); await c.close()
        await b.close()
    print(f'\n{N[0]} of {N[1]} passed'); sys.exit(0 if N[0] == N[1] else 1)
asyncio.run(main())
