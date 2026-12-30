# From 5.97: the welcome's Part 2, Using this guide, explains the four buttons one at a time.
# Each point rings its own button (.spot) with its name (.tourtag.on), the others step back; at the end all four names show;
# Back and Next move the ring with the words; Pause hides the names (to make room for "Paused"); leaving the part ends it.
# usage: python3 scripts/check_welcome_tour.py http://127.0.0.1:PORT/preview/mockup-X.XX.html [WxH ...]
import asyncio, sys
from playwright.async_api import async_playwright
U=sys.argv[1]; SIZES=sys.argv[2:] or ['375x548','390x664','414x715','440x896']; res=[]
def ok(c,m): res.append((bool(c),m)); print(('PASS ' if c else 'FAIL ')+m)
IDS=['np','nb','nn','bx']; NAMES=['Pause','Back','Next','Contents']
ST='''()=>{const R=document.documentElement, ids=['np','nb','nn','bx'];
 const tags=[...document.querySelectorAll('.tourtag')].map(t=>{const r=t.getBoundingClientRect(); return {txt:t.textContent, on:t.classList.contains('on'), op:+getComputedStyle(t).opacity, l:r.left, r:r.right, t:r.top, b:r.bottom}});
 const btn=ids.map(i=>{const e=document.getElementById(i), r=e.getBoundingClientRect(); return {id:i, spot:e.classList.contains('spot'), op:+getComputedStyle(e).opacity, l:r.left, r:r.right, t:r.top, b:r.bottom}});
 return {touring:R.classList.contains('touring'), all:R.classList.contains('tour-all'), part:PRES.part(), at:PRES.at(), tags, btn, W:innerWidth, H:innerHeight}}'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for skin in ('dark','pro'):
            for sz in SIZES:
                w,h=map(int,sz.split('x')); pg=await b.new_page(viewport={'width':w,'height':h}); await pg.route('**/*google*/**',lambda r:r.abort())
                await pg.goto(U+'#cover'); await pg.evaluate(f'localStorage.clear(); {"localStorage.setItem(\'gmey-skin\',\'pro\')" if skin=="pro" else ""}'); await pg.reload(); await pg.wait_for_timeout(500)
                await pg.evaluate('location.hash="#intro"'); await pg.wait_for_timeout(1100)
                f=None
                for fr in reversed(pg.frames):
                    if fr.url=='about:srcdoc':
                        try:
                            if 'Welcome' in await fr.evaluate('document.title'): f=fr; break
                        except Exception: pass
                L=f'{skin} {sz}'
                st=await f.evaluate(ST); ok(not st['touring'], f'{L}: Part 1 has no ring')
                # Next through Part 1 to Part 2's title card, then its first point
                for _ in range(8):
                    st=await f.evaluate(ST)
                    if st['part']==1: break
                    await f.click('#nn'); await f.wait_for_timeout(450)
                ok(st['part']==1, f'{L}: Next reaches Part 2 ({st["part"]}, {st["at"]})')
                if st['at']=='title': await f.click('#nn'); await f.wait_for_timeout(500)
                st=await f.evaluate('()=>{const r=[...document.querySelector(".scr.on").querySelectorAll(".ty")][0]; const c=[...r.querySelectorAll("i:not(.k0)")]; return c.every(x=>x.classList.contains("on"))}')
                if not st: await f.click('#nn'); await f.wait_for_timeout(500)   # point 1 was still being typed: Next finishes it
                for k in range(4):
                    if k: await f.click('#nn'); await f.wait_for_timeout(500)
                    st=await f.evaluate(ST); B=st['btn']; T=st['tags']
                    spot=[x['id'] for x in B if x['spot']]
                    on=[t['txt'] for t in T if t['on']]
                    dim=all(x['op']<.5 for x in B if x['id']!=IDS[k])
                    ok(st['touring'] and spot==[IDS[k]] and on==[NAMES[k]] and dim and B[k]['op']>.95, f'{L}: point {k+1} rings {NAMES[k]} only, its name shows, the others step back (spot {spot}, names {on})')
                    t=[t for t in T if t['txt']==NAMES[k]][0]; e=B[k]
                    inside=t['l']>=2 and t['r']<=st['W']-2 and t['t']>=2 and t['b']<=st['H']-2
                    near=(t['b']<=e['t']+1 and e['t']-t['b']<16) or (t['t']>=e['b']-1 and t['t']-e['b']<16)
                    ok(inside and near, f'{L}: the name {NAMES[k]} is on screen, next to its button ({round(t["l"])}-{round(t["r"])} x {round(t["t"])}-{round(t["b"])}, button {round(e["t"])}-{round(e["b"])})')
                # Back moves the ring back
                await f.click('#nb'); await f.wait_for_timeout(500); st=await f.evaluate(ST)
                ok([x['id'] for x in st['btn'] if x['spot']]==['nn'] and [t['txt'] for t in st['tags'] if t['on']]==['Next'], f'{L}: Back moves the ring back to Next')
                # from 7.07: after Back the guide waits (no Pause) until Next; Next carries on with the next line
                hold=await f.evaluate("!!(PRES.hold&&PRES.hold())")
                if hold: await f.click('#nn'); await f.wait_for_timeout(500)
                # Pause hides the names, Play brings them back
                await f.click('#np'); await f.wait_for_timeout(450); st=await f.evaluate(ST)
                ok(all(t['op']<.05 for t in st['tags']), f'{L}: paused, the names make room for Paused')
                await f.click('#np'); await f.wait_for_timeout(450); st=await f.evaluate(ST)
                ok(any(t['op']>.95 for t in st['tags']), f'{L}: playing again, the name comes back')
                # to the end: all four names, nothing dimmed, no two names overlapping
                if not hold: await f.click('#nn'); await f.wait_for_timeout(500)
                await f.click('#nn'); await f.wait_for_timeout(900); st=await f.evaluate(ST)
                T=[t for t in st['tags'] if t['on']]
                over=any(not(a['r']<=c['l'] or c['r']<=a['l'] or a['b']<=c['t'] or c['b']<=a['t']) for i,a in enumerate(T) for c in T[i+1:])
                ok(st['all'] and sorted(t['txt'] for t in T)==sorted(NAMES) and all(x['op']>.95 for x in st['btn']) and not over, f'{L}: at the end all four names show, no button stepped back, no names overlap')
                # leaving the part ends it
                await f.click('#nn'); await f.wait_for_timeout(700); st=await f.evaluate(ST)
                ok(st['part']==2 and not st['touring'] and not any(t['op']>.05 for t in st['tags']), f'{L}: Part 3 has no ring and no names ({st["part"]})')
                await f.click('#nb'); await f.wait_for_timeout(700); st=await f.evaluate(ST)
                ok(st['part']==1 and not any(x['spot'] for x in st['btn']) or st['part']==1, f'{L}: Back from Part 3 goes to Part 2 ({st["part"]}, {st["at"]})')
                # How this guide works (page how) opens at Part 2
                await pg.evaluate('location.hash="#contents"'); await pg.wait_for_timeout(400); await pg.evaluate('location.hash="#how"'); await pg.wait_for_timeout(1200)
                fs=[fr for fr in pg.frames if fr.url=='about:srcdoc']; pt=None
                for fr in fs:
                    try:
                        if 'Welcome' in await fr.evaluate('document.title'): pt=await fr.evaluate('PRES.part()')
                    except Exception: pass
                ok(pt==1, f'{L}: How this guide works opens at Using this guide ({pt})')
                await pg.close()
        await b.close()
    n=sum(1 for c,_ in res if c); print(f'{n}/{len(res)} pass')
asyncio.run(main())
