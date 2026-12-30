# The two examples of Before you sign in, measured properly, written into CRAWLDIR/map.json:
#  - their pictures as they end (and the Matching details example's first half while it is fully shown, the clock running)
#  - what happens when a playing screen is left alone (it moves on by itself), with the seconds
#  - where Next and Back land inside an example
import asyncio, json, sys, re
from playwright.async_api import async_playwright
URL, OUT = sys.argv[1], sys.argv[2]
SRC = open(__file__.replace('fix_gx.py', 'crawl_bys.py')).read(); TEXT = eval(re.search(r'^TEXT = (""".*?""")', SRC, re.S | re.M).group(1))
SIG = "(()=>{const s=PRES.state, x=PRES.B[s.b]; return {b:s.b,k:x.k,p:x.p,t:Math.round(s.t*100)/100,play:!!s.play,d:x.d}})()"
FULL = """(re)=>{const e=[...document.querySelectorAll('*')].find(x=>x.children.length===0&&new RegExp(re).test(x.textContent)); if(!e) return false; let o=1,p=e; while(p&&p!==document.documentElement){o*=+getComputedStyle(p).opacity;p=p.parentElement} const r=e.getBoundingClientRect(); return o>.95&&r.width>0&&r.left>=0&&r.right<=innerWidth}"""
async def main():
    M = json.load(open(OUT + '/map.json')); N, E = M['nodes'], M['edges']
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        ctx = await b.new_context(viewport={'width': M['size'][0], 'height': M['size'][1]}, device_scale_factor=2, has_touch=True, is_mobile=True)
        await ctx.add_init_script("try{ if(!sessionStorage.getItem('t9')){ sessionStorage.setItem('t9','1'); localStorage.setItem('gmey-skin','pro'); } }catch(e){}")
        pg = await ctx.new_page()
        async def fr(ov):
            for _ in range(100):
                el = await pg.query_selector('#%s-ov.on iframe' % ov)
                if el:
                    f = await el.content_frame()
                    try:
                        if f and await f.evaluate('typeof PRES!=="undefined"'): return f
                    except Exception: pass
                await pg.wait_for_timeout(100)
        vis = "(s)=>{const a=[...document.querySelectorAll(s)].find(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0}); if(a){a.click();return true} return false}"
        await pg.goto(URL + '#cover'); await pg.wait_for_timeout(700); await pg.evaluate("location.hash='#contents'"); await pg.wait_for_timeout(900)
        await pg.evaluate(vis, '#contents a[href="#s4"]'); await pg.wait_for_timeout(1300); await pg.evaluate(vis, '#s4 a[href="#signin"]'); s = await fr('sig'); await pg.wait_for_timeout(3500)
        c = await s.query_selector('.scr.on [data-go="bys"]'); await c.tap(); f = await fr('bys'); await pg.wait_for_timeout(900)
        B = await f.evaluate("PRES.B.map(x=>({k:x.k,p:x.p==null?-1:x.p,d:x.d==null?null:x.d}))"); NP = max(x['p'] for x in B) + 1
        async def shoot(nid):
            await f.evaluate("document.activeElement&&document.activeElement.blur&&document.activeElement.blur()"); await pg.screenshot(path='%s/%s.jpg' % (OUT, nid), type='jpeg', quality=72); N[nid]['text'] = await f.evaluate(TEXT)
        def drop(a, kind): E[:] = [e for e in E if not (e['a'] == a and e['kind'] == kind)]
        for p in range(NP):
            P = 'P%d' % (p + 1); pts = [i for i, x in enumerate(B) if x['k'] == 'pt' and x['p'] == p]; lp = pts[-1]; gx = next((i for i, x in enumerate(B) if x['k'] == 'gx' and x['p'] == p), None)
            # ---- the points, left alone: when do they move on, and to what?
            stops = [x for x in M['stops'][str(p)] if x.get('b') == lp] if isinstance(M['stops'], dict) else []
            await f.evaluate("([b,t])=>PRES.go(b,t,null,true)", [lp, B[lp]['d'] - 1.0]); to = None
            for _ in range(60):
                st = await f.evaluate(SIG)
                if st['b'] != lp: to = st; break
                await pg.wait_for_timeout(100)
            nxt = (P + '-example-first') if (P + '-example-first') in N else (P + '-example') if gx is not None else (P + '-q1')
            land = (max(x['t'] for x in stops) - .26) if stops else None; secs = round(B[lp]['d'] - land) if land else 2
            drop(P + '-points', 'auto'); E.append(dict(a=P + '-points', via='by itself, about %d seconds after its last point is finished' % secs, b=nxt, kind='auto', phase='from its start')); N[P + '-points']['auto'] = secs
            print(P, 'points left alone ->', to and (to['k'], to['b'], to['t']), 'as', nxt, 'after about', secs, 's')
            if gx is None: continue
            d = B[gx]['d']
            # ---- the example as it ends
            await f.evaluate("([b,t])=>PRES.go(b,t,null,true)", [gx, d - 1.0]); await pg.wait_for_timeout(520); st = await f.evaluate(SIG); await shoot(P + '-example'); print(P, 'example picture at', st)
            # ---- its first half, if it has one (a sentence that is shown and then replaced)
            if (P + '-example-first') in N:
                seen = []
                for k in range(10, 45):
                    await f.evaluate("([b,t])=>PRES.go(b,t,null,false)", [gx, k * .2]); await pg.wait_for_timeout(50)
                    if await f.evaluate(FULL, 'One thing different'): seen.append(round(k * .2, 2))
                a, z = seen[0], seen[-1]; mid = (a + z) / 2; print(P, 'first half fully shown from', a, 'to', z)
                await f.evaluate("([b,t])=>PRES.go(b,t,null,true)", [gx, mid - .45]); await pg.wait_for_timeout(330); st = await f.evaluate(SIG); await shoot(P + '-example-first'); print(P, 'first-half picture at', st)
                N[P + '-example-first']['title'] = N[P + '-example-first']['title'].split(':')[0] + ': the example, first half (details differ)'
                N[P + '-example']['title'] = N[P + '-example']['title'].split(':')[0] + ': the example, second half (details match)'
                N[P + '-example-first']['note'] = 'Seen only if you wait on the points: it then plays for about %d seconds (fully shown for about %.1f) and changes into the second half. Next and Back never land here.' % (round(z), z - a)
                drop(P + '-example-first', 'auto'); E.append(dict(a=P + '-example-first', via='by itself, after about %d seconds' % round(z), b=P + '-example', kind='auto', phase=''))
                N[P + '-example']['half'] = round(z, 1)
            # ---- where Next and Back land inside it, and what it does left alone
            for e in E:
                if e['b'] == P + '-example' and e['kind'] in ('next', 'back', 'button') and e.get('hops'):
                    t = e['hops'][-1].get('t')
                    if t is not None and t >= 1.2: e['phase'] = 'part way through, about %d seconds from its end' % round(d - (t - .26)); e['left'] = round(d - (t - .26))
            drop(P + '-example', 'auto'); E.append(dict(a=P + '-example', via='by itself, when the example ends', b=P + '-q1', kind='auto', phase=''))
        await b.close()
    json.dump(M, open(OUT + '/map.json', 'w'), indent=1, ensure_ascii=False)
asyncio.run(main())
