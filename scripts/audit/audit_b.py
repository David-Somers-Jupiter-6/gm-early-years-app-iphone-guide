# Back and Next, measured by real taps, in the presentations built from parts and points: the Welcome, Find your team, the Sign-in troubleshooter's menu, GM Early Years App Support, NHS login Support.
# usage: audit_b.py URL OUT.json [names]
import asyncio, sys, json
from playwright.async_api import async_playwright
URL, OUT = sys.argv[1], sys.argv[2]; WANT = sys.argv[3].split(',') if len(sys.argv) > 3 else None
JOBS = [('wel', 'intro'), ('hvt', 's5-hv'), ('sig', 'signin'), ('gmd', 's5-gmdp'), ('nls', 's5-2')]
POS = """(()=>{const f=(n)=>{try{return typeof PRES[n]==='function'?PRES[n]():null}catch(e){return null}}; const nn=document.querySelector('#nn'), nb=document.querySelector('#nb'), v=e=>!!e&&getComputedStyle(e).visibility!=='hidden'&&getComputedStyle(e).display!=='none';
  const h=[...document.querySelectorAll('.hh')].map(e=>{const k=e.cloneNode(true); k.querySelectorAll('.vh').forEach(x=>x.remove()); return k.textContent.replace(/\\s+/g,' ').trim()}).filter(Boolean)[0]||'';
  let vis=0; const root=document.querySelector('.scr.on')||document.body, w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT); let n;
  while(n=w.nextNode()){ const t=n.textContent.trim(); if(!t) continue; let e=n.parentElement, o=1, bad=false; if(e.closest('.vh')) continue; while(e&&e!==root.parentElement){const c=getComputedStyle(e); if(c.visibility==='hidden'||c.display==='none'){bad=true;break} o*=+c.opacity; e=e.parentElement} if(!bad&&o>.5) vis+=t.length; }
  return {vis:vis,at:f('at'),part:f('part'),point:f('point'),playing:!!f('playing'),asking:!!f('asking'),answering:!!f('answering'),q:f('q'),a:f('a'),side:!!f('side'),h:h,nn:nn?(nn.textContent||'').trim():'',nnv:v(nn),nbv:v(nb)}})()"""
G = """()=>({page:(document.querySelector('.stage>.screen.on')||{}).id||'', ov:[...document.querySelectorAll('[id$="-ov"].on')].map(o=>o.id.replace('-ov','')).join(',')})"""
CHOICE = """()=>{const tp=document.getElementById('tp'); const c=[...document.querySelectorAll('.scr.on button, .scr.on a, .scr.on [role=button]')].filter(e=>{const r=e.getBoundingClientRect(); return r.width>20&&r.height>20&&r.top>=0&&r.bottom<=innerHeight&&!(tp&&tp.contains(e))&&getComputedStyle(e).visibility!=='hidden'});
  if(!c.length) return null; const e=c[0], r=e.getBoundingClientRect(); return {x:r.left+r.width/2,y:r.top+r.height/2,t:(e.textContent||'').replace(/\\s+/g,' ').trim().slice(0,40),n:c.length}}"""
def key(s): return None if not s or s.get('gone') else (s['at'], s['point'], s['asking'], s['answering'], json.dumps(s['q']), json.dumps(s['a']), s['side'])
def still(a, b): return key(a) == key(b) and abs(a['vis'] - b['vis']) <= 2
def lab(s):
    if s.get('gone'): return 'left the presentation (%s)' % s['page']
    w = 'title card' if s['at'] == 'title' else 'part %s' % (s['at'] + 1 if isinstance(s['at'], int) else s['at'])
    return '%s “%s” %s%s%s, %d letters' % (w, s['h'][:18], 'question' if s['asking'] else 'answer' if s['answering'] else 'point %s' % s['point'], ' (%s)' % s['a'] if s['a'] else '', ' side' if s['side'] else '', s['vis'])
async def main():
    res = {}
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        for ov, page in JOBS:
            if WANT and ov not in WANT: continue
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
                f = await frame(); await pg.wait_for_timeout(1500); return f
            async def where(f):
                g = await pg.evaluate(G)
                if ov not in g['ov'].split(','): return dict(gone=True, page=g['page'])
                try: return await f.evaluate(POS)
                except Exception: return dict(gone=True, page=g['page'])
            async def act(f, a):
                before = await where(f)
                if a == 'next': await f.click('#nn')
                else: await pg.touchscreen.tap(a['x'], a['y'])
                await pg.wait_for_timeout(420)
                for _ in range(4):                                             # a change of part takes a moment; a title card passes by itself
                    s = await where(f)
                    if s.get('gone') or not still(s, before): break
                    await pg.wait_for_timeout(350)
                for _ in range(12):
                    s = await where(f)
                    if s.get('gone') or s.get('at') != 'title': break
                    await pg.wait_for_timeout(300)
            # ---- forward
            f = await open_(); first = await where(f); F = [dict(pos=first, how='opens')]; acts = []
            for _ in range(28):
                cur = F[-1]['pos']; a = 'next'
                if not cur.get('nnv', True): a = None
                if a: await act(f, a); s = await where(f)
                if a is None or (not s.get('gone') and still(s, cur)):                 # Next does nothing here: is there a choice to tap?
                    c = await f.evaluate(CHOICE)
                    if not c: break
                    a = dict(x=c['x'], y=c['y'], t=c['t']); await act(f, a); await pg.wait_for_timeout(500); s = await where(f)
                    if not s.get('gone') and still(s, cur): break
                acts.append(a); F.append(dict(pos=s, how='Next' if a == 'next' else 'chose “%s”' % a['t']))
                if s.get('gone'): break
            print(ov, 'forward:')
            for i, x in enumerate(F):
                q = x['pos']; extra = '' if q.get('gone') else '  [Next reads “%s”%s%s]' % (q['nn'], '' if q['nnv'] else ', hidden', ', playing' if q['playing'] else ', waiting')
                print('   %2d %-22s -> %s%s' % (i, x['how'][:22], lab(q), extra))
            rows = []
            # ---- backward, from each stop
            for i, X in enumerate(F):
                if X['pos'].get('gone'): continue
                f = await open_()
                for a in acts[:i]: await act(f, a)
                if i and isinstance(acts[i - 1], dict): await pg.wait_for_timeout(500)
                at = await where(f)
                if key(at) != key(X['pos']): await pg.wait_for_timeout(1500); at = await where(f)          # a title card on the way: let it land
                if not X['pos'].get('nbv', True): rows.append(dict(i=i, frm=X['pos'], note='no Back here')); print('  Back from %-46s : no Back button' % lab(X['pos'])); continue
                await f.click('#nb'); await pg.wait_for_timeout(420); L = await where(f); trail = []
                end = L
                if not L.get('gone'):
                    last = L
                    for k in range(30):
                        await pg.wait_for_timeout(300); s = await where(f)
                        if s.get('gone') or key(s) != key(last): trail.append(dict(after=round((k + 1) * .3 + .4, 1), to=s)); last = s
                        if s.get('gone'): break
                        end = s
                prev = F[i - 1]['pos'] if i else None
                rows.append(dict(i=i, frm=X['pos'], at=at, land=L, prev=prev, ok=bool(prev) and key(prev) == key(L), trail=trail, end=end))
                print('  Back from %-46s -> %-46s %s | then %s' % (lab(at), lab(L), 'previous stop' if prev and key(prev) == key(L) else ('(first screen)' if not prev else 'NOT the previous stop (%s)' % lab(prev)),
                      ('stays' + ('' if L.get('gone') else ' (%s; letters %d -> %d)' % ('playing' if end.get('playing') else 'not playing', L['vis'], end.get('vis', 0)))) if not trail else '; '.join('%.1fs: %s' % (t['after'], lab(t['to'])) for t in trail[:4]) + (' …' if len(trail) > 4 else '')))
            res[ov] = dict(forward=F, rows=rows, errs=errs); print(ov, 'script errors:', errs[:3]); await ctx.close()
        await b.close()
    json.dump(res, open(OUT, 'w'), indent=1)
asyncio.run(main())
