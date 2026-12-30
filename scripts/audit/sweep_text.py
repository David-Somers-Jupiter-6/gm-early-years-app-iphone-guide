# Every text size on every screen of the trial at one iPhone size: fixed pages and presentations. usage: sweep_text.py URL OUT.json [W H]
import asyncio, sys, json, re
from playwright.async_api import async_playwright
URL, OUT = sys.argv[1], sys.argv[2]; W, H = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (375, 676)
SRC = open('' + __file__.replace('audit/sweep_text.py', 'map/crawl_bys.py') + '').read(); TEXT = eval(re.search(r'^TEXT = (""".*?""")', SRC, re.S | re.M).group(1))
PRES = [('wel', 'intro'), ('hvt', 's5-hv'), ('sig', 'signin'), ('bys', 'bys'), ('hsi', 's3'), ('cnl', 'step-a'), ('ins', 'inst'), ('gmd', 's5-gmdp'), ('nls', 's5-2')]
G = """()=>({page:(document.querySelector('.stage>.screen.on')||{}).id||'', ov:[...document.querySelectorAll('[id$="-ov"].on')].map(o=>o.id.replace('-ov','')).join(',')})"""
CHOICE = """()=>{const tp=document.getElementById('tp'); const c=[...document.querySelectorAll('.scr.on button, .scr.on a, .scr.on [role=button], button.op')].filter(e=>{const r=e.getBoundingClientRect(); return r.width>20&&r.height>20&&r.top>=0&&r.bottom<=innerHeight&&!(tp&&tp.contains(e))&&getComputedStyle(e).visibility!=='hidden'&&!e.disabled});
  if(!c.length) return null; const r=c[0].getBoundingClientRect(); return {x:r.left+r.width/2,y:r.top+r.height/2}}"""
def add(store, sec, tx, where):
    for k, v in tx.items(): e = store.setdefault(sec, {}).setdefault(k, dict(n=0, s=v['s'], at=[])); e['n'] += v['n']; e['at'].append(where) if where not in e['at'] and len(e['at']) < 40 else None
async def main():
    store = {}
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        async def ctx_():
            c = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=1, has_touch=True, is_mobile=True)
            await c.add_init_script("try{ if(!sessionStorage.getItem('t9')){ sessionStorage.setItem('t9','1'); localStorage.setItem('gmey-skin','pro'); } }catch(e){}"); return c
        # ---- fixed pages
        ctx = await ctx_(); pg = await ctx.new_page(); await pg.goto(URL + '#cover'); await pg.wait_for_timeout(600)
        ids = await pg.evaluate("[...document.querySelectorAll('.stage>.screen')].map(s=>s.id)"); fixed = []
        for i in ids:
            await pg.evaluate("h=>{location.hash='#'+h}", i); await pg.wait_for_timeout(650); g = await pg.evaluate(G)
            if g['ov'] or g['page'] != i: continue
            add(store, 'Fixed pages', await pg.evaluate(TEXT), i); fixed.append(i)
        print('fixed pages measured:', len(fixed), 'of', len(ids)); await ctx.close()
        # ---- presentations
        for ov, page in PRES:
            ctx = await ctx_(); pg = await ctx.new_page(); await pg.goto(URL + '#cover'); await pg.wait_for_timeout(500); await pg.evaluate("h=>{location.hash='#'+h}", page); f = None
            for _ in range(100):
                el = await pg.query_selector('#%s-ov.on iframe' % ov)
                if el:
                    f = await el.content_frame()
                    try:
                        if f and await f.evaluate('typeof PRES!=="undefined"'): break
                    except Exception: pass
                    f = None
                await pg.wait_for_timeout(100)
            if not f: print(ov, 'did not open'); await ctx.close(); continue
            await pg.wait_for_timeout(900); n = 0
            if await f.evaluate('!!PRES.B'):                                     # built from blocks: visit every block, finished; questions also with their first answer
                if ov == 'hsi': 
                    for mode in (False, True):
                        await f.evaluate("v=>PRES.setTS&&PRES.setTS(v)", mode)
                        B = await f.evaluate("PRES.B.map((x,i)=>({k:x.k,d:x.d==null?null:x.d,w:x.w==null?null:x.w}))")
                        for i, x in enumerate(B):
                            for frac in ((.5, .97) if x['k'] in ('vd',) else (.97,)):
                                t = (x['d'] * frac) if x['d'] else ((x['w'] or 1.5) + .6); await f.evaluate("([b,t])=>PRES.go(b,t,null,false)", [i, t]); await pg.wait_for_timeout(260); add(store, ov, await f.evaluate(TEXT), '%s%d' % (x['k'], i)); n += 1
                else:
                    B = await f.evaluate("PRES.B.map((x,i)=>({k:x.k,d:x.d==null?null:x.d,w:x.w==null?null:x.w}))")
                    for i, x in enumerate(B):
                        for frac in ((.5, .97) if x['k'] in ('vd', 'gx') else (.97,)):
                            t = (x['d'] * frac) if x['d'] else ((x['w'] or 1.5) + .6); await f.evaluate("([b,t])=>PRES.go(b,t,null,false)", [i, t]); await pg.wait_for_timeout(260); add(store, ov, await f.evaluate(TEXT), '%s%d' % (x['k'], i)); n += 1
                        if x['k'] == 'q':
                            c = await f.evaluate(CHOICE)
                            if c: await pg.touchscreen.tap(c['x'], c['y']); await pg.wait_for_timeout(700); add(store, ov, await f.evaluate(TEXT), 'q%d answered' % i); n += 1
            else:                                                             # built from parts: walk it with Next, choosing the first option where Next waits
                last = None
                for _ in range(26):
                    for _w in range(40):
                        if not await f.evaluate("typeof PRES.playing==='function'&&PRES.playing()&&PRES.point&&PRES.point()!=='end'"): break
                        await pg.wait_for_timeout(300)
                    await pg.wait_for_timeout(300); g = await pg.evaluate(G)
                    if ov not in g['ov'].split(','): break
                    tx = await f.evaluate(TEXT); add(store, ov, tx, 'screen %d' % n); n += 1
                    sig = await f.evaluate("JSON.stringify([PRES.at&&PRES.at(),PRES.point&&PRES.point(),PRES.asking&&PRES.asking(),PRES.answering&&PRES.answering(),PRES.q&&PRES.q(),PRES.a&&PRES.a()])")
                    if sig == last:
                        c = await f.evaluate(CHOICE)
                        if not c: break
                        await pg.touchscreen.tap(c['x'], c['y']); await pg.wait_for_timeout(900)
                    else:
                        try: await f.click('#nn', timeout=1500)
                        except Exception: 
                            c = await f.evaluate(CHOICE)
                            if not c: break
                            await pg.touchscreen.tap(c['x'], c['y'])
                        await pg.wait_for_timeout(700)
                    last = sig
            print(ov, 'screens measured:', n); await ctx.close()
        await b.close()
    json.dump(dict(size=[W, H], store=store), open(OUT, 'w'), indent=1, ensure_ascii=False)
asyncio.run(main())
