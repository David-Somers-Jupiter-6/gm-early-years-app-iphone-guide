# Back and Next, measured by real taps, in the presentations built from blocks: Before you sign in, How to sign in (both ways), Check your NHS login, Install the App.
# usage: audit_a.py URL OUT.json [names]     For every stop Next makes: where Back lands from it, and whether the guide then stays there.
import asyncio, sys, json
from playwright.async_api import async_playwright
URL, OUT = sys.argv[1], sys.argv[2]; WANT = sys.argv[3].split(',') if len(sys.argv) > 3 else None
JOBS = [('bys', 'bys', None), ('hsi-run', 's3', False), ('hsi-ts', 's3', True), ('cnl', 'step-a', None), ('ins', 'inst', None)]
SIG = """(()=>{const s=PRES.state, x=PRES.B[s.b]||{}; const nn=document.querySelector('#nn'), q=typeof PRES.asking==='function'?!!PRES.asking():false;
  return {b:s.b,k:x.k,p:x.p==null?-1:x.p,t:Math.round(s.t*100)/100,play:!!s.play,ask:q,nn:nn?(nn.textContent||'').trim():'',nnv:nn?getComputedStyle(nn).visibility!=='hidden'&&getComputedStyle(nn).display!=='none':false}})()"""
G = """()=>({page:(document.querySelector('.stage>.screen.on')||{}).id||'', ov:[...document.querySelectorAll('[id$="-ov"].on')].map(o=>o.id.replace('-ov','')).join(',')})"""
def same(a, b): return a and b and a['b'] == b['b'] and abs(a['t'] - b['t']) < .7
def lab(s): return 'left the presentation (%s)' % s['page'] if s.get('gone') else '%s%d step/part %d @%.1f%s' % (s['k'], s['b'], s['p'] + 1, s['t'], ' asking' if s.get('ask') else '')
async def main():
    res = {}
    async with async_playwright() as pw:
        b = await pw.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        for name, page, ts in JOBS:
            if WANT and name not in WANT: continue
            ov = name.split('-')[0]
            ctx = await b.new_context(viewport={'width': 375, 'height': 676}, device_scale_factor=1, has_touch=True, is_mobile=True)
            await ctx.add_init_script("try{ if(!sessionStorage.getItem('t9')){ sessionStorage.setItem('t9','1'); localStorage.setItem('gmey-skin','pro'); } }catch(e){}")
            pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:160]))
            async def frame():
                for _ in range(100):
                    el = await pg.query_selector('#%s-ov.on iframe' % ov)
                    if el:
                        f = await el.content_frame()
                        try:
                            if f and await f.evaluate('typeof PRES!=="undefined"'): return f
                        except Exception: pass
                    await pg.wait_for_timeout(100)
            async def open_():
                await pg.goto(URL + '#cover'); await pg.wait_for_timeout(500); await pg.evaluate("location.hash='#contents'"); await pg.wait_for_timeout(700); await pg.evaluate("h=>{location.hash='#'+h}", page)
                f = await frame(); await pg.wait_for_timeout(900)
                if ts is not None: await f.evaluate("v=>{ if(PRES.setTS) PRES.setTS(v) }", ts)
                return f
            async def where(f):
                g = await pg.evaluate(G)
                if ov not in g['ov'].split(','): return dict(gone=True, page=g['page'], b=-1, k='', p=-9, t=0, play=False)
                try: return await f.evaluate(SIG)
                except Exception: return dict(gone=True, page=g['page'], b=-1, k='', p=-9, t=0, play=False)
            f = await open_(); B = await f.evaluate("PRES.B.map(x=>({k:x.k,p:x.p==null?-1:x.p,d:x.d==null?null:x.d}))"); NP = max(x['p'] for x in B) + 1
            # ---- forward: every stop Next makes, part by part
            F = []
            for p in range(NP):
                ti = next(i for i, x in enumerate(B) if x['k'] == 'ti' and x['p'] == p); await f.evaluate("([b])=>PRES.go(b,0,null,true)", [ti]); await pg.wait_for_timeout(350)
                for _ in range(16):
                    await f.click('#nn'); await pg.wait_for_timeout(300); s = await where(f)
                    if s.get('gone') or s['p'] != p or s['k'] == 'end':
                        if s.get('gone'): f = await open_()
                        if s['k'] == 'end' and not s.get('gone'): F.append(s)
                        break
                    if F and same(F[-1], s): break                      # Next does not move from here (a question that waits)
                    F.append(s)
            print(name, 'stops:', ' | '.join(lab(s) for s in F)); rows = []
            # ---- backward: from each stop, Back once, then leave it alone
            for i, S in enumerate(F):
                await f.evaluate("([b,t])=>PRES.go(b,t,null,true)", [S['b'], S['t']]); await pg.wait_for_timeout(300); at = await where(f)
                await f.click('#nb'); await pg.wait_for_timeout(300); L = await where(f); moved = None
                if not L.get('gone'):
                    for k in range(30):
                        await pg.wait_for_timeout(300); s = await where(f)
                        if s.get('gone') or s['b'] != L['b']: moved = dict(after=round((k + 1) * .3 + .3, 1), to=s); break
                    last = await where(f)
                else: last = L
                prev = F[i - 1] if i else None
                rows.append(dict(i=i, frm=S, at=at, land=L, prev=prev, ok=bool(prev and same(prev, L)), moved=moved, rest=None if moved else last))
                print('  Back from %-34s -> %-36s %s | then %s' % (lab(S), lab(L), 'previous stop' if prev and same(prev, L) else ('(first stop)' if not prev else 'NOT the previous stop (%s)' % lab(prev)),
                      ('moves on by itself after %.1fs to %s' % (moved['after'], lab(moved['to']))) if moved else ('stays' + ('' if L.get('gone') else (' (clock %s, at %.1f)' % ('running' if last['play'] else 'stopped', last['t']))))))
                if L.get('gone') or (moved and moved['to'].get('gone')): f = await open_()
            res[name] = dict(B=B, stops=F, rows=rows, errs=errs); print(name, 'script errors:', errs[:3]); await ctx.close()
        await b.close()
    json.dump(res, open(OUT, 'w'), indent=1)
asyncio.run(main())
