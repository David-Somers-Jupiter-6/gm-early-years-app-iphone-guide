#!/usr/bin/env python3
"""Mock-up 6.67: How to sign in plays through as a demonstration, with a hand-over after each step.
Checked at the iPhone 11's two sizes only for now (David, 21 Dec 2026: get it right on an iPhone 11 first):
414x715 (Safari) and 414x848 (Home Screen).
usage: python3 scripts/check_demo_667.py http://127.0.0.1:PORT/preview/mockup-6.67.html
Serve the repository over http with Range support (the videos need it)."""
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]
SIZES = [('iPhone 11 Safari', 414, 715), ('iPhone 11 Home Screen', 414, 848)]
N = [0, 0]
def ok(c, m):
    N[1] += 1; N[0] += 1 if c else 0; print(('PASS ' if c else 'FAIL ') + m)

POS = "()=>{var s=PRES.state,x=PRES.B[s.b];return {k:x.k,p:x.p,t:+s.t.toFixed(2),play:!!s.play}}"
VIS = """()=>{ function shown(e){ if(!e) return false; var r=e.getBoundingClientRect(), c=getComputedStyle(e); if(r.width<2||r.height<2||c.visibility!=='visible') return false;
   for(var n=e;n&&n.nodeType===1;n=n.parentElement){ if(parseFloat(getComputedStyle(n).opacity)<.5) return false; } return true; }
  var c=[...document.querySelectorAll('.qc.hv')].filter(shown)[0]; if(!c) return null;
  function tx(q){ var e=c.querySelector(q); return e&&shown(e)?e.textContent.trim().replace(/\\s+/g,' '):null; }
  var tp=document.getElementById('tp').getBoundingClientRect().top, low=0, small=99;
  c.querySelectorAll('*').forEach(function(e){ if(shown(e)){ var r=e.getBoundingClientRect(); low=Math.max(low,r.bottom); } });
  c.querySelectorAll('button').forEach(function(e){ if(shown(e)) small=Math.min(small,e.getBoundingClientRect().height); });
  var np=document.getElementById('np');
  return {kick:tx('.hv-k'),head:tx('.qq'),label:tx('.up-l'),num:tx('.up-n'),title:tx('.up-t'),line:tx('.up-s'),again:tx('.hv-again .op-t'),cap:tx('.qs figcaption'),
          pic:!!(c.querySelector('.qs-p img')&&shown(c.querySelector('.qs-p'))&&c.querySelector('.qs-p img').naturalWidth>0),
          room:Math.round(tp-low), wide:document.documentElement.scrollWidth-innerWidth, small:small,
          tya:shown(document.querySelector('.pg-tya')), next:document.querySelector('#nn span').textContent,
          mid:getComputedStyle(np).display!=='none'&&shown(np)?np.getAttribute('aria-label'):null,
          pg:(document.querySelector('#pg .pg-t')||{}).textContent, fill:parseFloat((document.querySelector('.qc.hv .up-b i').style.transform||'').replace('scaleX(','')||0)}; }"""
END = """()=>{ function shown(e){ if(!e) return false; var r=e.getBoundingClientRect(), c=getComputedStyle(e); if(r.width<2||r.height<2||c.visibility!=='visible') return false;
   for(var n=e;n&&n.nodeType===1;n=n.parentElement){ if(parseFloat(getComputedStyle(n).opacity)<.5) return false; } return true; }
  var ag=document.getElementById('ag'), tp=document.getElementById('tp').getBoundingClientRect().top, low=0, small=99;
  ag.querySelectorAll('*').forEach(function(e){ if(shown(e)){ var r=e.getBoundingClientRect(); low=Math.max(low,r.bottom); } });
  var bs=[...ag.querySelectorAll('.ag-e.e1 .go')].filter(shown); bs.forEach(function(b){ small=Math.min(small,b.getBoundingClientRect().height); });
  return {head:ag.querySelector('.ag-h').textContent.trim(), p:ag.querySelector('.ag-p').textContent.trim(), sub:ag.querySelector('.hs span').textContent.trim(),
          ticks:[...ag.querySelectorAll('.ag-i .dn')].filter(function(e){return parseFloat(e.style.opacity||0)>.9}).length, pills:[...ag.querySelectorAll('.ag-i .pill')].filter(shown).length,
          buttons:bs.map(function(b){return b.textContent.trim()}), help:(ag.querySelector('.go.help6')||{href:''}).getAttribute('href'),
          room:Math.round(tp-low), wide:document.documentElement.scrollWidth-innerWidth, small:small}; }"""
VREC = "()=>{var v=[...document.querySelectorAll('video')].find(v=>v.getBoundingClientRect().width>0); if(!v) return null; var r=v.getBoundingClientRect(); return [Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height)]}"
PLAYING = "()=>[...document.querySelectorAll('video')].map((v,i)=>v.paused?-1:i).filter(i=>i>=0)"
TITLES = ['Open your Activation Link', 'Sign in with NHS login', 'Email and password', 'Enter the security code', 'Trust this device', 'Enter your App code', 'You are signed in']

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
        kinds = await f.evaluate("PRES.B.map(x=>x.k)")
        ok('q' not in kinds and kinds.count('hv') == 6 and kinds.count('vd') == 7 and kinds[-1] == 'end', f'the running order has seven videos, six hand-overs, no question, and ends on the last screen ({len(kinds)} blocks)')
        words = await f.evaluate("[...document.querySelectorAll('#pre .pr-x .vh')].map(e=>e.textContent)")
        ok(any('moves on by itself' in w and 'Pause' in w for w in words) and not any('ask' in w for w in words), f'the opening says each step moves on by itself and to tap Pause; it no longer says "we’ll ask" ({words[2]})')
        # ---- it plays through with no taps after the first
        w0 = await f.evaluate("PRES.B[0].w"); await f.evaluate(f"PRES.go(0,{w0}+1,null,true)"); await pg.wait_for_timeout(500)
        await f.click('#nn'); await pg.wait_for_timeout(2500); st = await f.evaluate(POS); pl = await f.evaluate(PLAYING)
        ok(st['k'] == 'vd' and st['p'] == 0 and pl == [0], f'Next on the opening starts step 1 and its video plays ({st}, playing {pl})')
        vrec = await f.evaluate(VREC)
        vb = await f.evaluate("PRES.B.findIndex(x=>x.k==='vd'&&x.p===0)"); d = await f.evaluate(f"PRES.B[{vb}].d")
        await f.evaluate(f"PRES.go({vb},{d}-4,null,true)"); seen = []; hv = None
        for i in range(30):
            await pg.wait_for_timeout(500); st = await f.evaluate(POS); seen.append(st['k'] + str(st['p']))
            if st['k'] == 'hv' and st['t'] > 2.5 and hv is None: hv = await f.evaluate(VIS)
            if st['k'] == 'vd' and st['p'] == 1 and st['t'] > 1.5: break
        pl = await f.evaluate(PLAYING)
        order = [k for i, k in enumerate(seen) if i == 0 or seen[i - 1] != k]
        ok(order == ['vd0', 'hv0', 'ti1', 'vd1'] or order == ['vd0', 'hv0', 'vd1'], f'step 1 (16.0 s, the one that stuck) ends, hands over, and step 2 starts by itself, with no tap ({order})')
        ok(pl == [1], f'step 2’s own video is playing ({pl})')
        ok(hv and hv['kick'] == 'Step 1 done' and hv['head'] == 'Now for step 2' and hv['label'] == 'Up next' and hv['num'] == '2' and hv['title'] == TITLES[1] and hv['line'] == 'Starts in a moment'
           and hv['again'] == 'Watch step 1 again' and hv['cap'] and hv['cap'].startswith('After step 1') and hv['pic'], f'the hand-over says: Step 1 done, Now for step 2, Up next 2 Sign in with NHS login, Starts in a moment, Watch step 1 again, and shows the picture ({hv})')
        ok(hv and not hv['tya'] and hv['next'] == 'Next' and hv['mid'] == 'Pause' and 0 < hv['fill'] < 1, f'on the hand-over: no "Tap your answer", Next reads Next, the middle button is Pause, the bar is filling ({hv and (hv["tya"], hv["next"], hv["mid"], hv["fill"])})')
        # ---- Pause holds it, Play carries on
        hb = await f.evaluate("PRES.B.findIndex(x=>x.k==='hv'&&x.p===2)")
        await f.evaluate(f"PRES.go({hb},2.5,null,true)"); await pg.wait_for_timeout(300); await f.click('#np'); await pg.wait_for_timeout(300); a = await f.evaluate(POS); await pg.wait_for_timeout(2500); b2 = await f.evaluate(POS); v = await f.evaluate(VIS)
        ok(a['k'] == 'hv' and b2['k'] == 'hv' and abs(a['t'] - b2['t']) < .05 and v['line'] == 'Tap Next to start step 4', f'Pause holds the hand-over and it says what to tap ({a["t"]} then {b2["t"]}, "{v["line"]}")')
        await f.click('#np'); await pg.wait_for_timeout(5500); st = await f.evaluate(POS)
        ok(st['p'] == 3 and st['k'] in ('ti', 'vd'), f'Play carries on to step 4 ({st})')
        # ---- Next, Back, Watch again on a hand-over
        await f.evaluate(f"PRES.go({hb},3,null,true)"); await pg.wait_for_timeout(300); await f.click('#nn'); await pg.wait_for_timeout(900); st = await f.evaluate(POS)
        ok(st['p'] == 3 and st['k'] in ('ti', 'vd'), f'Next on a hand-over goes to the next step at once ({st})')
        await f.evaluate(f"PRES.go({hb},3,null,true)"); await pg.wait_for_timeout(300); await f.click('#nb'); await pg.wait_for_timeout(700); st = await f.evaluate(POS)
        ok(st['k'] == 'vd' and st['p'] == 2 and st['t'] > 3, f'Back on a hand-over goes back to the step’s last instruction ({st})')
        await f.evaluate(f"PRES.go({hb},3,null,true)"); await pg.wait_for_timeout(300); await f.click('.qc.hv .hv-again >> visible=true'); await pg.wait_for_timeout(1500); st = await f.evaluate(POS)
        ok(st['k'] == 'vd' and st['p'] == 2 and st['t'] < 3, f'Watch step 3 again plays step 3 from its start ({st})')
        # ---- Next only, from the opening to the last screen
        await f.evaluate("PRES.go(0,PRES.B[0].w+1,null,true)"); await pg.wait_for_timeout(400); walk = []
        for i in range(60):
            await f.click('#nn'); await pg.wait_for_timeout(350); st = await f.evaluate(POS); walk.append(st['k'])
            if st['k'] == 'end': break
        ok(walk[-1] == 'end' and 'q' not in walk and walk.count('hv') == 6, f'Next alone goes through every instruction and hand-over to the last screen, with no question ({len(walk)} taps)')
        await pg.wait_for_timeout(3600); e = await f.evaluate(END)
        ok(e['head'] == 'That’s how to sign in' and e['sub'] == 'All 7 steps' and e['ticks'] == 7 and e['pills'] == 0 and e['buttons'] == ['Watch again', 'Finish', 'Still can’t sign in? Get help'], f'the last screen: That’s how to sign in, seven ticks, Watch again, Finish, Still can’t sign in? Get help ({e})')
        await f.click('#nb'); await pg.wait_for_timeout(600); st = await f.evaluate(POS); ok(st['k'] == 'vd' and st['p'] == 6, f'Back on the last screen goes to step 7 ({st})')
        await f.evaluate("PRES.go(PRES.B.length-1,6,null,true)"); await pg.wait_for_timeout(600); await f.click('#ag .go.help6'); await pg.wait_for_timeout(1500)
        cur = await pg.evaluate("(document.querySelector('.screen.on')||{}).id")
        ok(cur == 's4', f'Still can’t sign in? Get help opens Troubleshooting ({cur})')
        ok(not errs, f'no script errors ({errs})'); await c.close()
        # ---- coming back later: the steps already seen are ticked, Carry on starts the next one
        c, pg, f, errs = await open_guide(b, 414, 715)
        for s in (0, 1):
            hbs = await f.evaluate(f"PRES.B.findIndex(x=>x.k==='hv'&&x.p==={s})"); await f.evaluate(f"PRES.go({hbs},1,null,true)"); await pg.wait_for_timeout(400)
        await f.evaluate("PRES.go(PRES.B.findIndex(x=>x.k==='vd'&&x.p===2),3,null,true)"); await pg.wait_for_timeout(600)
        await pg.reload(); await pg.wait_for_timeout(4000)
        f = await (await pg.query_selector('#hsi-ov iframe')).content_frame(); await pg.wait_for_timeout(2500)
        r = await f.evaluate("()=>({head:document.querySelector('#ag .ag-h').textContent.trim(), ticks:[...document.querySelectorAll('#ag .ag-i .dn')].filter(e=>parseFloat(e.style.opacity||0)>.9).length})")
        await f.click('#ag .go.cont'); await pg.wait_for_timeout(1500); st = await f.evaluate(POS)
        ok(r['head'].lower() == 'account sign in' and r['ticks'] == 2 and st['p'] == 2 and st['k'] in ('ti', 'vd'), f'after closing and reopening: steps 1 and 2 are ticked and Carry on starts step 3 ({r}, {st})')
        ok(not errs, f'no script errors after reopening ({errs})'); await c.close()
        # ---- it fits on an iPhone 11 (Safari and Home Screen); the video has not changed size
        for nm, w, h in SIZES:
            c, pg, f, errs = await open_guide(b, w, h); bad = []
            for s in range(6):
                hb = await f.evaluate(f"PRES.B.findIndex(x=>x.k==='hv'&&x.p==={s})"); await f.evaluate(f"PRES.go({hb},4,null,false)"); await pg.wait_for_timeout(500); v = await f.evaluate(VIS)
                if not v or v['room'] < 8 or v['wide'] > 0 or v['small'] < 44 or not v['pic'] or v['title'] != TITLES[s + 1] or v['head'] != f'Now for step {s + 2}': bad.append((s + 1, v))
            await f.evaluate("PRES.go(PRES.B.length-1,6,null,false)"); await pg.wait_for_timeout(700); e = await f.evaluate(END)
            if e['room'] < 8 or e['wide'] > 0 or e['small'] < 44: bad.append(('end', e))
            await f.evaluate("PRES.go(PRES.B.findIndex(x=>x.k==='vd'&&x.p===0),5,null,false)"); await pg.wait_for_timeout(500); vr = await f.evaluate(VREC)
            ok(not bad, f'{nm} {w}x{h}: the six hand-overs and the last screen fit above the bar, nothing too wide, buttons 44 px or more, every picture shown {bad}')
            print(f'   {nm}: the step video is at (left, top, width, height) {vr}'); await c.close()
        await b.close()
    print(f'\n{N[0]} of {N[1]} passed'); sys.exit(0 if N[0] == N[1] else 1)
asyncio.run(main())
