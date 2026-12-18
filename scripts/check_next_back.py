# From 5.77: Next and Back go point by point in the welcome, Troubleshooting and Who can help (title card -> first point -> each point -> all highlighted with the countdown -> next part; Back point by point, then the start of the part before; Pause).
# usage: python3 scripts/check_next_back.py http://127.0.0.1:PORT/preview/mockup-X.XX.html
import asyncio, sys, json
from playwright.async_api import async_playwright
U=sys.argv[1]; res=[]
def ok(c,m): res.append((bool(c),m)); print(('PASS ' if c else 'FAIL ')+m)
ST='''()=>{const sc=document.querySelector('.scr.on')||document.querySelector('.scr'); const rows=[...(sc?sc.querySelectorAll('.pt'):[])].map(li=>{const ch=[...li.querySelectorAll('.ty i:not(.k0)')]; const mk=[...li.querySelectorAll('.ty mark')].map(m=>parseFloat(m.style.backgroundSize)||0);
 return {op:+parseFloat(getComputedStyle(li).opacity).toFixed(2), typed:ch.length?ch.filter(c=>c.classList.contains('on')).length/ch.length:1, mk:mk.length?Math.min(...mk):100}});
 const nf=document.querySelector('#nn .nf'); return {at:PRES.at(), part:PRES.part(), rows, nf:nf?nf.style.transform:'' , play:PRES.playing()}}'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':664}); await pg.route('**/*google*/**',lambda r:r.abort())
        await pg.goto(U+'#cover'); await pg.evaluate('localStorage.clear()'); await pg.reload(); await pg.wait_for_timeout(600)
        async def frt(sub):
            for f in reversed(pg.frames):
                if f.url=='about:srcdoc':
                    try:
                        if sub in await f.evaluate('document.title'): return f
                    except Exception: pass
        async def go(x,t=900): await pg.evaluate('location.hash="#contents"'); await pg.wait_for_timeout(300); await pg.evaluate(f'location.hash="#{x}"'); await pg.wait_for_timeout(t)
        for page,title,team in (('intro','Welcome',False),('s5','Support Contacts',False),('s5-hv','Health Visiting',True)):   # 6.12: Troubleshooting is a fixed page
            await go(page); f=await frt(title); await f.wait_for_timeout(300)
            st=await f.evaluate(ST); ok(st['part']==0, f'{title}: opens on part 1 ({st["at"]})')
            await f.click('#nn'); await f.wait_for_timeout(700); st=await f.evaluate(ST)
            if not st['rows']: ok(True, f'{title}: first part has no points (a question)'); continue
            r=st['rows']; ok(r[0]['typed']==1 and r[0]['mk']>=99 and r[0]['op']>.95 and all(x['op']<.05 for x in r[1:]), f'{title}: Next on the title card shows point 1 typed and highlighted, nothing else yet {[(x["op"],round(x["typed"],2),x["mk"]) for x in r]}')
            n=len(r)
            for k in range(1,n):
                await f.click('#nn'); await f.wait_for_timeout(250); st=await f.evaluate(ST); r=st['rows']
                ok(r[k]['typed']==1 and r[k]['mk']>=99 and r[k]['op']>.95 and r[k-1]['op']<.6 and all(x['op']<.05 for x in r[k+1:]), f'{title}: Next shows point {k+1} typed and highlighted, point {k} dimmed {[(x["op"],round(x["typed"],2)) for x in r]}')
            await f.click('#nn'); await f.wait_for_timeout(900); st=await f.evaluate(ST); r=st['rows']
            ok(all(x['op']>.95 and x['typed']==1 and x['mk']>=99 for x in r) and 'scaleX(0' in st['nf'] and st['nf']!='scaleX(0)', f'{title}: then every point highlighted together, the countdown on Next started ({st["nf"]})')
            await f.click('#nn'); await f.wait_for_timeout(700); st=await f.evaluate(ST)
            ok(st['part']==1, f'{title}: then Next goes to part 2 ({st["at"]}, {st["part"]})') if not team else ok(st['part']==1 or st['at']=='title', f'{title}: then Next goes to Your area ({st["at"]}, {st["part"]})')
            await f.wait_for_timeout(3200)
            # back from part 2 goes to the start of part 1
            await f.click('#nb'); await f.wait_for_timeout(400); st=await f.evaluate(ST)
            ok(st['part']==0 and st['at'] in ('title',0) and (not st['rows'] or st['rows'][-1]['op']<.05), f'{title}: Back from part 2 goes to the start of part 1 ({st["at"]}, {st["part"]})')
            await f.wait_for_timeout(700); st=await f.evaluate(ST); r=st['rows']
            ok(r and r[0]['op']>.5 and (len(r)<2 or r[-1]['op']<.05), f'{title}: part 1 plays again from its first point')
            # back on a middle point
            await f.click('#nn'); await f.wait_for_timeout(250); await f.click('#nn'); await f.wait_for_timeout(250); await f.click('#nb'); await f.wait_for_timeout(250); st=await f.evaluate(ST); r=st['rows']
            ok(r[0]['op']>.95 and r[0]['typed']==1 and all(x['op']<.05 for x in r[1:]), f'{title}: Back goes to the point before (point 1), typed and highlighted {[(x["op"],round(x["typed"],2)) for x in r]}')
            if n<3:   # from 5.97 the welcome's Part 1 has two points: the 2-second and point-3 checks need three
                ok(True, f'{title}: part 1 has {n} points, so the 2-second and point 3 checks are left out'); continue
            # back after reading for 2 seconds
            await f.click('#nn'); await f.wait_for_timeout(2000); await f.click('#nb'); await f.wait_for_timeout(250); st=await f.evaluate(ST); r=st['rows']
            ok(r[0]['op']>.95 and r[0]['typed']==1 and all(x['op']<.05 for x in r[1:]), f'{title}: after reading point 2 for 2 s, Back goes to point 1 {[(x["op"],round(x["typed"],2)) for x in r]}')
            await f.click('#nn'); await f.wait_for_timeout(250)
            # pause and next
            await f.click('#np'); await f.wait_for_timeout(200); pl=await f.evaluate('PRES.playing()'); ok(pl is False, f'{title}: Pause stops it')
            await f.click('#nn'); await f.wait_for_timeout(250); st=await f.evaluate(ST); r=st['rows']
            ok(r[2]['typed']==1 and r[2]['op']>.95, f'{title}: Next still goes to the next point after Pause (point 3)')
        await b.close()
    n=sum(1 for c,_ in res if c); print(f'{n}/{len(res)} pass')
asyncio.run(main())
