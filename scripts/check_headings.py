# Heading check (from 5.70; capitals from 5.72; Support Contacts from 5.73; Help me sign in from 5.90; NHS login Support from 5.94; Let’s sign in and Find your team from 5.99): every heading on every screen of all nine presentations at 16 iPhone sizes: capitals, the same size in every presentation on a phone, one line, clear of the line under it and the top-right button, that line fixed.
# usage: python3 scripts/check_headings.py http://127.0.0.1:PORT/preview/mockup-X.XX.html out.json [size indexes, e.g. 0,1,2]
import asyncio, json, sys
from playwright.async_api import async_playwright
U=sys.argv[1]; OUT=sys.argv[2]
ALL=[(375,548),(375,647),(375,635),(375,768),(390,664),(390,797),(393,659),(393,793),(402,681),(402,814),(414,715),(414,848),(430,740),(430,873),(440,763),(440,896)]
SIZES=[ALL[int(i)] for i in sys.argv[3].split(',')] if len(sys.argv)>3 else ALL
M='''()=>{const R=e=>e.getBoundingClientRect(); let root=document;
 const ps=[...document.querySelectorAll('.ps')].find(p=>getComputedStyle(p).display!=='none'&&getComputedStyle(p).visibility!=='hidden'&&R(p).width>0); if(ps) root=ps;
 const q=s=>root.querySelector(s); const hh=q('.hh'),hs=q('.hs'),sep=q('.sep'),rg=q('.rg'),bx=document.getElementById('bx');
 if(!hh||!sep) return null; const moving=e=>{for(let x=e;x&&x!==document.body;x=x.parentElement){const t=getComputedStyle(x).transform; if(t&&t!=='none'&&t!=='matrix(1, 0, 0, 1, 0, 0)') return true;} return false;}; if(moving(hh)||moving(sep)||+getComputedStyle(hh).opacity<0.99) return null; const r=R(hh),s=hs?R(hs):null,p=R(sep),g=rg?R(rg):null,b=bx?R(bx):null, cs=getComputedStyle(hh);
 const fs=parseFloat(cs.fontSize), lines=Math.round(r.height/(fs*1.12)), vis=(hh.querySelector('.vh')||{}).textContent||hh.textContent;
 return {t:vis.replace(/\\s+/g,' ').trim(), fs, lines, up:cs.textTransform, hhB:Math.round(r.bottom), hsB:s?Math.round(s.bottom):null, sepT:Math.round(p.top), rgB:g?Math.round(g.bottom):null, hhR:Math.round(r.right), bxL:b?Math.round(b.left):null}}'''
async def main():
    res={}; probs=[]
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for (w,h) in SIZES:
            pg=await b.new_page(viewport={'width':w,'height':h}); await pg.route('**/*google*/**',lambda r:r.abort())
            await pg.goto(U+'#cover'); await pg.evaluate('localStorage.clear()'); await pg.reload(); await pg.wait_for_timeout(700)
            async def frt(sub):
                for f in reversed(pg.frames):
                    if f.url=='about:srcdoc':
                        try:
                            if sub in await f.evaluate('document.title'): return f
                        except Exception: pass
            async def go(x,t=1400): await pg.evaluate('location.hash="#contents"'); await pg.wait_for_timeout(250); await pg.evaluate(f'location.hash="#{x}"'); await pg.wait_for_timeout(t)
            async def meas(name,f):
                await pg.wait_for_timeout(250); r=await f.evaluate(M)
                if r: res.setdefault(f'{w}x{h}',{}).setdefault(name,[]).append(r)
            for page,title in (('intro','Welcome'),('s4','Troubleshooting'),('s5','Support Contacts'),('s4-nhs','Help with NHS login'),('step-a','Check your NHS login'),('s5-gmdp','App Support'),('signin','Let’s sign in'),('s5-2','NHS login Support'),('s4-gm','Help with the App')):
                await go(page); f=await frt(title)
                for i in range(12):
                    try: await f.evaluate(f'PRES.show({i})')
                    except Exception: break
                    await meas(title,f)
            await go('hv'); f=await frt('Health Visiting')
            for n,a,t in (('pts',None,None),('area',None,None),('team-Rochdale',None,None),('card','Rochdale',0)):
                await f.evaluate('([n,a,t])=>PRES.show(n,a,t)',[n,a,t]); await meas('Your Health Visiting team',f)
            await go('bys',1800); f=await frt('Sign-in check'); tot=await f.evaluate('PRES.demoTotal()')
            for k in range(26):
                await f.evaluate(f'PRES.seek({tot*k/25*0.999})'); await meas('Before you sign in',f)
            await go('s3',900); await pg.evaluate('document.getElementById("hsi-begin").click()'); await pg.wait_for_timeout(1500); f=await frt('How to sign in'); tot=await f.evaluate('PRES.demoTotal()')
            for k in range(26):
                await f.evaluate(f'PRES.seek({tot*k/25*0.999})'); await meas('How to sign in',f)
            await pg.close()
            for name,rs in res[f'{w}x{h}'].items():
                for r in rs:
                    tag=f'{w}x{h} {name} "{r["t"]}"'
                    if r['up']!='uppercase': probs.append(f'{tag}: not capitals')
                    if r['lines']>1: probs.append(f'{tag}: {r["lines"]} lines')
                    if r['hhB']>r['sepT']-2: probs.append(f'{tag}: heading touches the line under it ({r["hhB"]} vs {r["sepT"]})')
                    if r['hsB'] and r['hsB']>r['sepT']-2: probs.append(f'{tag}: small line touches the divider ({r["hsB"]} vs {r["sepT"]})')
                    if r['rgB'] and r['rgB']>r['sepT']+1: probs.append(f'{tag}: ring crosses the divider ({r["rgB"]} vs {r["sepT"]})')
                    if r['bxL'] and r['hhR']>r['bxL']-4: probs.append(f'{tag}: heading under the top-right button ({r["hhR"]} vs {r["bxL"]})')
                seps=sorted(set(r['sepT'] for r in rs))
                if len(seps)>1: probs.append(f'{w}x{h} {name}: the line under the heading moves between screens {seps}')
            fsz=sorted(set(round(r['fs'],1) for rs in res[f'{w}x{h}'].values() for r in rs))
            if max(fsz)-min(fsz)>0.15: probs.append(f'{w}x{h}: heading sizes differ between presentations {fsz}')
            print(f'{w}x{h}: {sum(len(v) for v in res[f"{w}x{h}"].values())} screens, heading {fsz} px, problems so far {len(probs)}', flush=True)
        await b.close()
    json.dump({'res':res,'probs':probs},open(OUT,'w'),indent=1,ensure_ascii=False)
    print('TOTAL problems',len(probs)); [print(' ',x) for x in probs[:40]]
asyncio.run(main())
