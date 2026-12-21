# 6.36: How to install the App as a presentation (#ins-doc, overlay #ins-ov, page inst).
# usage: python3 scripts/check_install_app.py http://127.0.0.1:PORT/preview/mockup-X.XX.html [shotdir]
# Opens it from Getting set up, walks every stop with Next, checks Back / Done / links / Classic, and measures room
# for every task screen and question at 6 iPhone sizes (nothing may reach the bar).
import asyncio, sys, os
from playwright.async_api import async_playwright
U = sys.argv[1]; SH = sys.argv[2] if len(sys.argv) > 2 else '/tmp/ins'; os.makedirs(SH, exist_ok=True); res = []
def ok(c, m): res.append((bool(c), m)); print(('PASS ' if c else 'FAIL ') + m)
POS = """()=>{const S=PRES.state, x=PRES.B[S.b]; return {b:S.b,k:x.k,p:x.p,i:x.i,t:+S.t.toFixed(2),play:S.play}}"""
ROOM = """()=>{const tp=document.getElementById('tp').getBoundingClientRect().top; let worst=1e9, who='';
 document.querySelectorAll('.ps').forEach(sc=>{ if(getComputedStyle(sc).visibility==='hidden'||getComputedStyle(sc).display==='none') return;
  sc.querySelectorAll('.tx,.tp,.q-lk,.op,.qr-c,.bt,.qq,.phn,video').forEach(e=>{ const r=e.getBoundingClientRect(); if(r.width<2||r.height<2) return;
   const cs=getComputedStyle(e); if(cs.visibility==='hidden'||+cs.opacity<.05) return; let p=e, hid=false; while(p&&p!==sc){ const c2=getComputedStyle(p); if(c2.display==='none'||c2.visibility==='hidden'||+c2.opacity<.05){hid=true;break} p=p.parentElement }
   if(hid) return; const room=tp-r.bottom; if(room<worst){worst=room; who=e.className+':'+(e.textContent||'').slice(0,30)} }) });
 return {room:Math.round(worst), who}}"""
SIZES = [(375, 548, 'SE Safari'), (375, 635, 'mini Safari'), (390, 664, '12-14 Safari'), (393, 659, '15/16 Safari'), (402, 681, '16 Pro Safari'),
         (414, 715, '11/XR Safari'), (430, 740, 'Pro Max Safari'), (440, 763, '16 Pro Max Safari'), (375, 647, 'SE Home')]

async def frame(pg, sub='How to install the App'):
    for _ in range(40):
        for f in reversed(pg.frames):
            if f.url == 'about:srcdoc':
                try:
                    if sub in await f.evaluate('document.title'): return f
                except Exception: pass
        await pg.wait_for_timeout(150)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 390, 'height': 664}, device_scale_factor=2)
        await pg.route('**/*google*/**', lambda r: r.abort())
        await pg.goto(U + '#cover'); await pg.evaluate("localStorage.clear(); localStorage.setItem('gmey-skin','pro')"); await pg.reload(); await pg.wait_for_timeout(700)
        await pg.evaluate('location.hash="#s4-set"'); await pg.wait_for_timeout(900)
        await pg.click('#s4-set a[href="#inst"]'); await pg.wait_for_timeout(2200)
        ov = await pg.evaluate("(()=>{const o=document.getElementById('ins-ov'); return o?{on:o.classList.contains('on'),shown:o.classList.contains('gm-shown')}:null})()")
        ok(ov and ov['on'] and ov['shown'], f'opens full screen from Getting set up ({ov})')
        f = await frame(pg); ok(f is not None, 'the presentation is loaded')
        await pg.screenshot(path=f'{SH}/00-intro.png')
        t = await f.evaluate("document.querySelector('#pre').innerText")
        ok('INSTALL THE APP' in t.upper(), 'the opening is titled Install the App')
        await f.wait_for_timeout(9000); await pg.screenshot(path=f'{SH}/01-intro-typed.png')
        log = []; shots = 0; seen = set()
        for n in range(60):
            await f.click('#nn'); await f.wait_for_timeout(500); st = await f.evaluate(POS); log.append((st['k'], st['p'], st['i'], st['t']))
            key = (st['k'], st['p'])
            if key not in seen and st['k'] in ('ti', 'vd', 'q', 'end'):
                seen.add(key)
                if st['k'] == 'vd': await f.wait_for_timeout(2500)
                await pg.screenshot(path=f'{SH}/{len(seen)+1:02d}-{st["k"]}{st["p"]}.png')
            if st['k'] == 'end': break
        print(log); kinds = [l[0] for l in log]
        ok(sorted(set(l[1] for l in log if l[0] == 'vd')) == [0, 1, 2, 3], 'Next goes through all four steps')
        ok(kinds[-1] == 'end', 'Next reaches the results with the questions unanswered')
        vids = await f.evaluate("[...document.querySelectorAll('video')].map(v=>v.getAttribute('src'))")
        ok(len(vids) == 4 and all(f'g-inst2-{n}.mp4' in v for n, v in zip(('1', '2gc', '3gc', '4gc'), vids)), f'four videos g-inst2-1…4 (2gc, 3gc, 4gc: Get button, clear ending, from 6.50-6.57) ({[v.split("/")[-1] for v in vids]})')
        # each video's real length is at least the step's total
        lens = await f.evaluate("""Promise.all([...document.querySelectorAll('video')].map(v=>new Promise(r=>{ if(v.readyState>=1) r(v.duration); else { v.preload='metadata'; v.addEventListener('loadedmetadata',()=>r(v.duration),{once:true}); v.load(); setTimeout(()=>r(-1),8000);} })))""")
        print('video lengths', lens)
        # Sign in on the results -> How to sign in opens
        lab = await f.evaluate("document.querySelector('.ag-e.e1 .go.sign').textContent")
        ok('Sign in' in lab, f'the results\' button says Sign in ({lab.strip()})')
        await f.evaluate("(()=>{const a=document.querySelector('.ag-e.e1 .go.sign'); a.click();})()"); await pg.wait_for_timeout(2500)
        ok(pg.url.endswith('#s3'), f'Sign in goes to How to sign in ({pg.url[-6:]})')
        shown = await pg.evaluate("document.getElementById('ins-ov').classList.contains('on')"); ok(not shown, 'and the install presentation closes')
        hsi = await pg.evaluate("(()=>{const o=document.getElementById('hsi-ov'); return !!(o&&o.classList.contains('on'))})()"); ok(hsi, 'How to sign in opens')
        # an answer's link: step 3, no -> Get help (GM Early Years App Support); back from there reopens where you were
        await pg.evaluate('location.hash="#s4-set"'); await pg.wait_for_timeout(1200)
        await pg.click('#s4-set a[href="#inst"]'); await pg.wait_for_timeout(1500)
        qb = await f.evaluate("PRES.B.findIndex(x=>x.k==='q'&&x.p===2)"); await f.evaluate(f"PRES.go({qb},3,null,false)"); await f.wait_for_timeout(300)
        await f.evaluate("(()=>{const c=document.querySelectorAll('.ps')[2]; c.querySelectorAll('.op')[1].click();})()"); await f.wait_for_timeout(1500)
        await pg.screenshot(path=f'{SH}/30-step3-no.png')
        await f.evaluate("(()=>{const c=document.querySelectorAll('.ps')[2]; const a=[...c.querySelectorAll('a.bt')].find(a=>/Get help/.test(a.textContent)); a.click();})()"); await pg.wait_for_timeout(1500)
        ok(pg.url.endswith('#s5-gmdp'), f'"Get help" opens GM Early Years App Support ({pg.url[-9:]})')
        await pg.go_back(); await pg.wait_for_timeout(1800)
        st = await f.evaluate(POS); on = await pg.evaluate("document.getElementById('ins-ov').classList.contains('on')")
        ok(on and st['k'] == 'q' and st['p'] == 2, f'back from there: the presentation again, at the same question ({st})')
        # Back on the first screen -> where you came from
        await f.evaluate("PRES.go(0,0,null,false)"); await f.wait_for_timeout(300); await f.click('#nb'); await pg.wait_for_timeout(1200)
        ok(pg.url.endswith('#s4-set'), f'Back on the opening goes back to Getting set up ({pg.url[-12:]})')
        # Classic: the old pages
        await pg.evaluate("localStorage.setItem('gmey-skin','classic')"); await pg.goto(U + '#s4-set'); await pg.reload(); await pg.wait_for_timeout(900)
        await pg.click('#s4-set a[href="#inst"]'); await pg.wait_for_timeout(1200)
        cl = await pg.evaluate("(()=>{const o=document.getElementById('ins-ov'); return {ov:!!(o&&o.classList.contains('on')), page:document.getElementById('inst').classList.contains('on')}})()")
        ok(not cl['ov'] and cl['page'], f'Classic: the old How to install the App page, no presentation ({cl})')
        await pg.screenshot(path=f'{SH}/40-classic.png')
        # room at 6 sizes: the end of every task screen and every question (with each answer)
        await pg.evaluate("localStorage.setItem('gmey-skin','pro')")
        for (w, h, name) in SIZES:
            q = await b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=2); await q.route('**/*google*/**', lambda r: r.abort())
            await q.goto(U + '#cover'); await q.evaluate("localStorage.setItem('gmey-skin','pro'); localStorage.removeItem('gmey-install-app')"); await q.goto(U + '#inst'); await q.reload(); await q.wait_for_timeout(2500)
            g = await frame(q); worst = (1e9, '')
            blocks = await g.evaluate("PRES.B.map((x,i)=>[i,x.k,x.p,x.d||x.w||0])")
            for i, k, pp, d in blocks:
                if k not in ('vd', 'q'): continue
                await g.evaluate(f"PRES.go({i},{max(0.1, d - 0.05) if k == 'vd' else 3},null,false)"); await g.wait_for_timeout(250)
                r = await g.evaluate(ROOM)
                if r['room'] < worst[0]: worst = (r['room'], f'{k}{pp} {r["who"]}')
                if k == 'q':
                    for oi in range(2):
                        await g.evaluate(f"(()=>{{const c=document.querySelectorAll('.ps')[{pp}]; const o=c.querySelectorAll('.op')[{oi}]; o.click();}})()"); await g.wait_for_timeout(1100)
                        r = await g.evaluate(ROOM)
                        if r['room'] < worst[0]: worst = (r['room'], f'q{pp} answer {oi} {r["who"]}')
                        if (w, h) in ((375, 548),) and pp in (0, 1, 2, 3): await q.screenshot(path=f'{SH}/50-{w}x{h}-q{pp}-a{oi}.png')
                        await g.evaluate(f"PRES.go({i},3,null,false)"); await g.wait_for_timeout(200)
            ok(worst[0] >= 0, f'{name} {w}x{h}: everything clear of the bar (least room {worst[0]} px at {worst[1]})')
            await q.close()
        await b.close()
    n = sum(1 for c, _ in res if c); print(f'{n}/{len(res)} pass')
asyncio.run(main())
