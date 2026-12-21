# From 5.78: Before you sign in and How to sign in on the one bar (Next to each important moment, never stopped by an unanswered quick check; Back; results -> forward).
# usage: python3 scripts/check_bar_bys_hsi.py http://127.0.0.1:PORT/preview/mockup-X.XX.html
import asyncio, sys
from playwright.async_api import async_playwright
U=sys.argv[1]; res=[]
def ok(c,m): res.append((bool(c),m)); print(('PASS ' if c else 'FAIL ')+m)
POS="""()=>{const S=PRES.state, x=PRES.B[S.b]; const tp=document.getElementById('tp'); const nv=document.getElementById('nv'); const ctl=document.getElementById('ctl');
 return {b:S.b,k:x.k,p:x.p,i:x.i,t:+S.t.toFixed(2),play:S.play,watch:tp.classList.contains('watch'),nv:getComputedStyle(nv).display,ctl:getComputedStyle(ctl).display,nf:document.querySelector('#nn .nf').style.transform}}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':664},device_scale_factor=2); await pg.route('**/*google*/**',lambda r:r.abort())
        await pg.goto(U+'#cover'); await pg.evaluate("localStorage.clear(); localStorage.setItem('gmey-skin','pro')"); await pg.reload(); await pg.wait_for_timeout(600)
        async def frt(sub):
            for f in reversed(pg.frames):
                if f.url=='about:srcdoc':
                    try:
                        if sub in await f.evaluate('document.title'): return f
                    except Exception: pass
        await pg.evaluate('location.hash="#bys"'); await pg.wait_for_timeout(2500)
        f=await frt('Sign-in check'); st=await f.evaluate(POS); print(st)
        ok(st['nv']=='flex' and st['ctl']=='none', 'BYS: one bar shown, media controls gone')
        ok(st['k'] in ('ag','ti','pt') and st['p'] in (None,0), 'BYS: opens at the start (part 1)')
        log=[]; shots=0
        for n in range(40):
            await f.click('#nn'); await f.wait_for_timeout(450); st=await f.evaluate(POS); log.append((st['k'],st['p'],st['i'],st['t']))
            if st['k'] in ('pt','gx','q') and st['p']==0 and shots<6:
                await pg.screenshot(path=f'/tmp/g578-bys-{shots}.png'); shots+=1
            if st['k']=='end' or n>38: break
            if pg.url.endswith('#s3'): break
        print(log)
        kinds=[l[0] for l in log]
        ok(kinds[0]=='pt' and log[0][2]==0, "BYS: Next on part 1's title card goes to the first point")
        ok('q' in kinds and 'gx' in kinds, 'BYS: Next stops at the example and the quick checks')
        ok(all(k in ('ti','pt','gx','q','end') for k in kinds), 'BYS: Next never lands mid-way on a "part done" screen')
        ok(kinds[-1]=='end', 'BYS: Next reaches the results with every quick check left unanswered')
        # back from results
        await f.click('#nb'); await f.wait_for_timeout(400); st=await f.evaluate(POS); ok(st['k']=='q' and st['p']==4, f'BYS: Back from the results goes to the last quick check ({st["k"]},{st["p"]})')
        # back after reading for a while: the point before
        bi=await f.evaluate("PRES.B.findIndex(x=>x.k==='pt'&&x.p===0&&x.i===1)")
        await f.evaluate(f"PRES.go({bi},0.3,null,true)"); await f.click('#nn'); await f.wait_for_timeout(1200); await f.click('#nb'); await f.wait_for_timeout(300); st=await f.evaluate(POS)
        ok(st['k']=='pt' and st['p']==0 and st['i']==0, f"BYS: after reading point 2 for 1.2 s, Back goes to point 1 ({st['k']},{st['p']},{st['i']},{st['t']})")
        await f.click('#nb'); await f.wait_for_timeout(400); st=await f.evaluate(POS)
        ok(st['k']=='ag', f"BYS: Back on part 1's first point goes to the opening ({st['k']})")
        bi=await f.evaluate("PRES.B.findIndex(x=>x.k==='pt'&&x.p===2&&x.i===0)")
        await f.evaluate(f"PRES.go({bi},0.3,null,true)"); await f.click('#nn'); await f.wait_for_timeout(600); await f.click('#nb'); await f.wait_for_timeout(400); st=await f.evaluate(POS)
        ok(st['k']=='ti' and st['p']==1, f"BYS: Back on part 3's first point goes to the start of part 2 ({st['k']},{st['p']},{st['t']})")
        # pause
        await f.wait_for_timeout(4000); st=await f.evaluate(POS); ok(st['watch'], 'BYS: while it plays the middle button is Pause')
        await f.click('#np'); await f.wait_for_timeout(200); st=await f.evaluate(POS); ok(st['play'] is False, 'BYS: Pause stops it')
        # end forward
        endb=await f.evaluate("PRES.B.length-1"); await f.evaluate(f"PRES.go({endb},4,null,false)"); await f.wait_for_timeout(300)
        await f.click('#nn'); await pg.wait_for_timeout(2500); ok(pg.url.endswith('#signin') or pg.url.endswith('#s3'), f'BYS: Next on the results goes on: Help me sign in (from 5.92; How to sign in before) ({pg.url[-10:]})')
        # HSI
        h=await frt('How to sign in'); 
        if h is None:
            await pg.evaluate("document.getElementById('hsi-begin')&&document.getElementById('hsi-begin').click()"); await pg.wait_for_timeout(2000); h=await frt('How to sign in')
        st=await h.evaluate(POS); print('hsi',st)
        ok(st['nv']=='flex' and st['ctl']=='none', 'HSI: one bar shown, media controls gone')
        log=[]; shots=0
        for n in range(80):
            await h.click('#nn'); await h.wait_for_timeout(450); st=await h.evaluate(POS); log.append((st['k'],st['p'],st['i'],st['t']))
            if st['k'] in ('vd','q') and st['p']==0 and shots<5:
                await pg.screenshot(path=f'/tmp/g578-hsi-{shots}.png'); shots+=1
            if st['k']=='end': break
        print(log); kinds=[l[0] for l in log]
        ok(kinds[0] in ('ti','vd') and 'vd' in kinds[:2], 'HSI: Next on the opening starts step 1, then the first task')
        demo='q' not in kinds     # from 6.66 How to sign in is a demonstration: Next never stops at a question
        if demo: ok(kinds.count('vd')>=6 and kinds[-1]=='end', 'HSI: Next stops at each task and reaches the last screen (a demonstration from 6.66: no quick checks)')
        else: ok(kinds.count('vd')>=6 and 'q' in kinds and kinds[-1]=='end', 'HSI: Next stops at each task, the quick checks, and reaches the results unanswered')
        vt=await h.evaluate("(()=>{const v=[...document.querySelectorAll('video')].find(v=>v.getBoundingClientRect().width>0); return v?v.currentTime:null})()")
        await h.click('#nb'); await h.wait_for_timeout(400); st=await h.evaluate(POS); ok(st['k']==('vd' if demo else 'q'), f'HSI: Back from the last screen goes to the last ' + ('step' if demo else 'quick check') + f' ({st["k"]})')
        await b.close()
    n=sum(1 for c,_ in res if c); print(f'{n}/{len(res)} pass')
asyncio.run(main())
