# 6.34: Check your NHS login as a presentation (#cnl-doc, overlay #cnl-ov, page step-a).
# usage: python3 scripts/check_check_nhs.py http://127.0.0.1:PORT/preview/mockup-X.XX.html [shotdir]
# Opens it from NHS login problems, walks every stop with Next, checks Back / Done / links / Classic, and measures room
# for every task screen and question at 6 iPhone sizes (nothing may reach the bar).
import asyncio, sys, os
from playwright.async_api import async_playwright
U = sys.argv[1]; SH = sys.argv[2] if len(sys.argv) > 2 else '/tmp/cnl'; os.makedirs(SH, exist_ok=True); res = []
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

async def frame(pg, sub='Check your NHS login'):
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
        await pg.evaluate('location.hash="#s4-nhs"'); await pg.wait_for_timeout(900)
        await pg.click('#s4-nhs a[href="#step-a"]'); await pg.wait_for_timeout(2200)
        ov = await pg.evaluate("(()=>{const o=document.getElementById('cnl-ov'); return o?{on:o.classList.contains('on'),shown:o.classList.contains('gm-shown')}:null})()")
        ok(ov and ov['on'] and ov['shown'], f'opens full screen from NHS login problems ({ov})')
        f = await frame(pg); ok(f is not None, 'the presentation is loaded')
        await pg.screenshot(path=f'{SH}/00-intro.png')
        t = await f.evaluate("document.querySelector('#pre').innerText")
        ok('Check NHS login' in t.replace('\n', ' ') or 'CHECK NHS LOGIN' in t.upper(), 'the opening is titled Check NHS login')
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
        ok(sorted(set(l[1] for l in log if l[0] == 'vd')) == [0, 1, 2, 3, 4, 5], 'Next goes through all six steps')
        ok(kinds[-1] == 'end', 'Next reaches the results with the questions unanswered')
        vids = await f.evaluate("[...document.querySelectorAll('video')].map(v=>v.getAttribute('src'))")
        ok(len(vids) == 6 and all(f'g-nhs-{n}.mp4' in v for n, v in zip(('1c', '2', '3', '4b', '5c', '6c'), vids)), f'six videos g-nhs-1…6 (4b from 6.43; 1c, 5c, 6c end clear from 6.57) ({[v.split("/")[-1] for v in vids]})')
        lk = await f.evaluate("(()=>{const a=[...document.querySelectorAll('a.t-lk')]; return a.map(a=>({h:a.getAttribute('href'),t:a.target,x:a.textContent,p:+a.closest('.ps').getAttribute('data-p'),q:document.querySelectorAll('.q-lk').length}))})()")   # 6.60: the button is on the video screen, under its instruction; none on a question
        ok(len(lk) == 1 and lk[0]['h'] == 'https://settings.login.nhs.uk/' and lk[0]['t'] == '_blank' and lk[0]['p'] == 0 and lk[0]['q'] == 0, f'step 1 has the Open NHS login button on its video screen (settings.login.nhs.uk, opens in Safari) ({lk})')
        # each video's real length is at least the step's total
        lens = await f.evaluate("""Promise.all([...document.querySelectorAll('video')].map(v=>new Promise(r=>{ if(v.readyState>=1) r(v.duration); else { v.preload='metadata'; v.addEventListener('loadedmetadata',()=>r(v.duration),{once:true}); v.load(); setTimeout(()=>r(-1),8000);} })))""")
        print('video lengths', lens)
        # Done on the results -> NHS login problems
        await f.evaluate("(()=>{const a=document.querySelector('.ag-e.e1 .go.sign'); a.click();})()"); await pg.wait_for_timeout(1500)
        ok(pg.url.endswith('#s4-nhs'), f'Done on the results goes to NHS login problems ({pg.url[-12:]})')
        shown = await pg.evaluate("document.getElementById('cnl-ov').classList.contains('on')"); ok(not shown, 'and the presentation closes')
        # an answer's link: step 5, no -> Find your Health Visiting team; Back from there reopens where you were
        await pg.click('#s4-nhs a[href="#step-a"]'); await pg.wait_for_timeout(1500)
        qb = await f.evaluate("PRES.B.findIndex(x=>x.k==='q'&&x.p===4)"); await f.evaluate(f"PRES.go({qb},3,null,false)"); await f.wait_for_timeout(300)
        await f.evaluate("(()=>{const c=document.querySelectorAll('.ps')[4]; const o=[...c.querySelectorAll('.op')].find(o=>/different/.test(o.textContent)); o.click();})()"); await f.wait_for_timeout(1500)
        await pg.screenshot(path=f'{SH}/30-details-differ.png')
        await f.evaluate("(()=>{const c=document.querySelectorAll('.ps')[4]; const a=[...c.querySelectorAll('a.bt')].find(a=>/Health Visiting/.test(a.textContent)); a.click();})()"); await pg.wait_for_timeout(1500)
        ok(pg.url.endswith('#s5-hv'), f'"Find your Health Visiting team" opens the team page ({pg.url[-8:]})')
        await pg.go_back(); await pg.wait_for_timeout(1800)
        st = await f.evaluate(POS); on = await pg.evaluate("document.getElementById('cnl-ov').classList.contains('on')")
        ok(on and st['k'] == 'q' and st['p'] == 4, f'back from the team page: the presentation again, at the same question ({st})')
        # Back on the first screen -> where you came from
        await f.evaluate("PRES.go(0,0,null,false)"); await f.wait_for_timeout(300); await f.click('#nb'); await pg.wait_for_timeout(1200)
        ok(pg.url.endswith('#s4-nhs'), f'Back on the opening goes back to NHS login problems ({pg.url[-12:]})')
        # Classic: the old pages
        await pg.evaluate("localStorage.setItem('gmey-skin','classic')"); await pg.goto(U + '#s4-nhs'); await pg.reload(); await pg.wait_for_timeout(900)
        await pg.click('#s4-nhs a[href="#step-a"]'); await pg.wait_for_timeout(1200)
        cl = await pg.evaluate("(()=>{const o=document.getElementById('cnl-ov'); return {ov:!!(o&&o.classList.contains('on')), page:document.getElementById('step-a').classList.contains('on')}})()")
        ok(not cl['ov'] and cl['page'], f'Classic: the old Check your NHS login page, no presentation ({cl})')
        await pg.screenshot(path=f'{SH}/40-classic.png')
        # room at 6 sizes: the end of every task screen and every question (with each answer)
        await pg.evaluate("localStorage.setItem('gmey-skin','pro')")
        for (w, h, name) in SIZES:
            q = await b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=2); await q.route('**/*google*/**', lambda r: r.abort())
            await q.goto(U + '#cover'); await q.evaluate("localStorage.setItem('gmey-skin','pro'); localStorage.removeItem('gmey-check-nhs-login')"); await q.goto(U + '#step-a'); await q.reload(); await q.wait_for_timeout(2500)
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
                        if (w, h) in ((375, 548),) and pp in (0, 3, 4, 5): await q.screenshot(path=f'{SH}/50-{w}x{h}-q{pp}-a{oi}.png')
                        await g.evaluate(f"PRES.go({i},3,null,false)"); await g.wait_for_timeout(200)
            ok(worst[0] >= 0, f'{name} {w}x{h}: everything clear of the bar (least room {worst[0]} px at {worst[1]})')
            await q.close()
        await b.close()
    n = sum(1 for c, _ in res if c); print(f'{n}/{len(res)} pass')
asyncio.run(main())
