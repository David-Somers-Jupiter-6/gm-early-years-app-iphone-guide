#!/usr/bin/env python3
"""The map's first section: Troubleshooting > Sign-in troubleshooter > Before you sign in, on the trial.
Every screen in its finished state (all words typed), and where Back and Next really go from it, found by tapping.
usage: crawl_bys.py URL OUTDIR"""
import asyncio, sys, json, os
from playwright.async_api import async_playwright
URL, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
W, H = 375, 676
NODES, EDGES, LOG, NAMES = {}, [], [], {}
def log(*a): print(*a, flush=True); LOG.append(' '.join(str(x) for x in a))

GSTATE = """()=>({page:(document.querySelector('.stage>.screen.on')||{}).id||'', ov:[...document.querySelectorAll('[id$="-ov"].on')].map(o=>o.id.replace('-ov','')).join(','), trail:window.__trail?__trail().join('>'):''})"""
SIG = """()=>{const S=PRES.state, x=PRES.B[S.b]; return {b:S.b,k:x.k,p:x.p==null?-1:x.p,i:x.i==null?-1:x.i,t:Math.round(S.t*100)/100,ans:S.ans?S.ans.r:null,play:S.play,d:x.d==null?null:x.d,w:x.w==null?null:x.w}}"""
TEXT = """()=>{const out={}; const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT); let n;
 while(n=w.nextNode()){ const s=n.textContent.replace(/\\s+/g,' '); if(!s.trim()) continue; const e=n.parentElement; if(!e||e.closest('.vh,[hidden],script,style,svg')) continue;
  const r=e.getBoundingClientRect(); if(r.width<=0||r.height<=0||r.bottom<=2||r.top>=innerHeight-2||r.left>=innerWidth-2||r.right<=2) continue;
  let o=1,p=e,bad=false; while(p&&p!==document.documentElement){const c=getComputedStyle(p); if(c.visibility==='hidden'||c.display==='none'){bad=true;break} o*=+c.opacity; p=p.parentElement} if(bad||o<.25) continue;
  const hit=document.elementFromPoint(Math.min(innerWidth-1,Math.max(0,r.left+r.width/2)),Math.min(innerHeight-1,Math.max(0,r.top+r.height/2))); if(!hit||!(e.contains(hit)||hit.contains(e)||(hit.closest('button,a,li,p,h1,h2,h3')&&hit.closest('button,a,li,p,h1,h2,h3').contains(e)))) continue;
  const c=getComputedStyle(e), blk=e.closest('.hh,.sub,.ty,.op,.bt,.go,button,a,h1,h2,h3,figcaption,p,li')||e, C=(q)=>e.closest(q);
  const role=C('#tp,nav.bnav')?(C('#nb,#nn,#np,#nc,.nav-btn,.menu-btn')?'bar':'barlab'):C('#bx,.eyt-cnt,.eyt-set,.eyt-srch')?'cnt':C('.ring,.rg,.rg-t,.rg-c,.eyt-t')?'ring':C('.hd .hh,header .tx-n,header h1')?'title':C('.hd,header')?'sub':C('.qk,.ag-k')?'label':C('.qq')?'question':C('.op')?'choice':C('.bt,.go,.pill,a.pbtn,a.sbtn')?'button':C('.qr-h')?'replyh':C('.qr')?'reply':C('.ag-h')?'big':C('#ag')?'row':C('.gx,.gxi,.gxr,.gxs')?'example':C('.hc,.li,.list,.rd,nav.card')?'card':C('.tx,.ty')?'point':'words';
  const key=(Math.round(parseFloat(c.fontSize)*10)/10)+'|'+c.fontWeight+'|'+c.fontFamily.split(',')[0].replace(/["']/g,'')+'|'+role; const q=(out[key]=out[key]||{n:0,s:''}); q.n+=s.trim().length;
  if(q.s.length<24){ const k=blk.cloneNode(true); k.querySelectorAll('.vh,[hidden],svg,script,style').forEach(x=>x.remove()); const t=k.textContent.replace(/\\s+/g,' ').trim().slice(0,56); if(t.length>q.s.length) q.s=t; } }
 return out}"""
BTNS = """()=>[...document.querySelectorAll('button.op, .bt, .go, a.t-lk')].map((e,k)=>{const r=e.getBoundingClientRect(); if(r.width<=0||r.height<=0||r.left<0||r.right>innerWidth+1||r.top<0||r.bottom>innerHeight+1) return null;
  const hit=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2); if(!hit||!(e.contains(hit)||hit===e)) return null; let o=1,p=e; while(p&&p!==document.documentElement){o*=+getComputedStyle(p).opacity;p=p.parentElement} if(o<.5) return null;
  return {k:k,t:e.textContent.replace(/\\s+/g,' ').trim(),cls:e.className,href:e.getAttribute('href')||'',x:Math.round(r.left+r.width/2),y:Math.round(r.top+r.height/2),h:Math.round(r.height),dis:!!e.disabled}}).filter(Boolean)"""

STOPT = {}
def node_of(g, s):
    if g['page'] != 'bys' or 'bys' not in g['ov']: return g['page'] or '?', ''
    k, p = s['k'], s['p'] + 1
    if k == 'ag': return 'bys-opening', ''
    if k in ('ti', 'pt'):
        ph = 'from its start' if (k == 'ti' or (k == 'pt' and s['i'] == 0 and s['t'] < 1.2)) else 'point %d' % (s['i'] + 1)
        return 'P%d-points' % p, ph
    if k == 'gx':
        st = STOPT.get(s['b']); return 'P%d-example' % p, ('finished' if (st is not None and s['t'] >= st - .25) else 'from its start' if s['t'] < 1.2 else 'part way through')
    if k == 'q': return 'P%d-q%d' % (p, s['i'] + 1) + ('-' + s['ans'] if s['ans'] else ''), ''
    if k == 'end': return 'bys-results', ''
    return '?', ''

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=2, has_touch=True, is_mobile=True)
        await ctx.add_init_script("try{ if(!sessionStorage.getItem('t9')){ sessionStorage.setItem('t9','1'); localStorage.setItem('gmey-skin','pro'); } }catch(e){}")
        pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        async def fr(ov, tries=100):
            for _ in range(tries):
                el = await pg.query_selector('#%s-ov.on iframe' % ov)
                if el:
                    f = await el.content_frame()
                    try:
                        if f and await f.evaluate('typeof PRES!=="undefined"'): return f
                    except Exception: pass
                await pg.wait_for_timeout(100)
            return None
        async def shot(nid, title, f=None, sec='', extra=None):
            if f: await f.evaluate("document.activeElement&&document.activeElement.blur&&document.activeElement.blur()")
            await pg.wait_for_timeout(80); path = '%s/%s.jpg' % (OUT, nid); await pg.screenshot(path=path, type='jpeg', quality=72)
            tx = await (f or pg).evaluate(TEXT); bt = await (f or pg).evaluate(BTNS) if f else []
            NODES[nid] = dict(id=nid, title=title, sec=sec, img=nid + '.jpg', text=tx, buttons=bt, **(extra or {})); log('node', nid, '|', title, '| sizes', sorted(set(k.split('|')[0] for k in tx)))
        async def where(f=None):
            g = await pg.evaluate(GSTATE)
            if g['page'] and g['page'] not in NAMES:
                NAMES[g['page']] = (await pg.evaluate("id=>{const s=document.getElementById(id); if(!s) return id; const h=s.querySelector('header .tx-n, header h1, h1'); return (s.getAttribute('data-title')||(h&&h.textContent)||id).replace(/\\s+/g,' ').trim()}", g['page'])) or g['page']
            if g['page'] == 'bys' and 'bys' in g['ov']:
                f = f or await fr('bys'); return g, await f.evaluate(SIG)
            return g, None
        # ---- the way in: Contents > Troubleshooting > Sign-in troubleshooter > Before you sign in
        await pg.goto(URL + '#cover'); await pg.wait_for_timeout(700); await pg.evaluate("location.hash='#contents'"); await pg.wait_for_timeout(900)
        vis = "(s)=>{const a=[...document.querySelectorAll(s)].find(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0}); if(a){a.click();return true} return false}"
        await pg.evaluate(vis, '#contents a[href="#s4"]'); await pg.wait_for_timeout(1300)
        await shot('s4', 'Troubleshooting', None, 'way in')
        await pg.evaluate(vis, '#s4 a[href="#signin"]'); sg = await fr('sig'); await pg.wait_for_timeout(4500)
        await shot('signin', 'Sign-in troubleshooter', sg, 'way in')
        async def enter():
            g = await pg.evaluate(GSTATE)
            if g['page'] == 'bys' and 'bys' in g['ov']: return await fr('bys')
            if g['page'] != 'signin':
                log('   (returning to the troubleshooter from', g['page'], ')'); await pg.evaluate("location.hash='#signin'"); await pg.wait_for_timeout(1200)
            s = await fr('sig'); await pg.wait_for_timeout(1500); c = await s.query_selector('.scr.on [data-go="bys"]'); await c.tap()
            f = await fr('bys'); await pg.wait_for_timeout(900); return f
        f = await enter(); g, s = await where(f); log('entered', g, s)
        EDGES.append(dict(a='s4', via='Sign-in troubleshooter', b='signin', kind='choice')); EDGES.append(dict(a='signin', via='1 Before you sign in', b=node_of(g, s)[0], kind='choice', phase=node_of(g, s)[1]))
        B = await f.evaluate("PRES.B.map(x=>({k:x.k,p:x.p==null?-1:x.p,i:x.i==null?-1:x.i,d:x.d==null?null:x.d,w:x.w==null?null:x.w}))")
        NP = max(x['p'] for x in B) + 1
        import re, urllib.request
        src = urllib.request.urlopen(URL).read().decode('utf-8'); doc = json.loads(re.search(r'<script type="application/json" id="bys-doc">(.*?)</script>', src, re.S).group(1))
        titles = re.findall(r"\n \{title:'([^']+)'", doc)[:NP]; assert len(titles) == NP, titles
        log('parts', titles)
        async def press(f, which):
            await f.click('#nn' if which == 'Next' else '#nb'); await pg.wait_for_timeout(260); return await where()
        async def at(f, bidx, t, play=True):
            await f.evaluate("([b,t,p])=>PRES.go(b,t,null,p)", [bidx, t, play]); await pg.wait_for_timeout(300)
        # ---- 1. the stops Next makes, part by part (from each part's start)
        STOPS = {}
        for p in range(NP):
            f = await enter(); ti = next(i for i, x in enumerate(B) if x['k'] == 'ti' and x['p'] == p); await at(f, ti, 0.0); seq = []
            for _ in range(14):
                g, s = await press(f, 'Next'); nid, ph = node_of(g, s)
                if s is None or s['p'] != p or s['k'] in ('end',) or (s['k'] == 'ti'): seq.append(dict(node=nid, phase=ph, leave=True, b=s and s['b'], t=s and s['t'])); break
                seq.append(dict(node=nid, phase=ph, b=s['b'], t=s['t']))
            for x in seq:
                if x.get('b') is not None and B[x['b']]['k'] == 'gx' and not x.get('leave'): STOPT[x['b']] = x['t']
            STOPS[p] = seq; log('P%d Next stops:' % (p + 1), [(x['node'], x['phase'], x.get('b'), x.get('t')) for x in seq])
        # ---- 2. each screen finished: picture, then Next and Back from it by tapping
        async def measure(nid, setup, title, sec, extra=None):
            f = await enter(); await setup(f); await pg.wait_for_timeout(250); await shot(nid, title, f, sec, extra)
            for which in ('Next', 'Back'):
                f = await enter(); await setup(f); await pg.wait_for_timeout(200); hops = []
                for n in range(9):
                    g, s = await press(f, which); to, ph = node_of(g, s); hops.append(dict(to=to, phase=ph, b=s and s['b'], t=s and s['t']))
                    if to != nid: break
                    f = await fr('bys')
                last = hops[-1]; EDGES.append(dict(a=nid, via=which, b=last['to'], kind=which.lower(), presses=len(hops), phase=last['phase'], hops=hops))
                log('  ', nid, which, '->', last['to'], '(' + last['phase'] + ')' if last['phase'] else '', 'in', len(hops), 'press' + ('es' if len(hops) > 1 else ''))
        for p in range(NP):
            sec = 'Part %d: %s' % (p + 1, titles[p]); seq = [x for x in STOPS[p] if not x.get('leave')]; byn = {}
            for x in seq: byn.setdefault(x['node'], []).append(x)
            for nid, st in byn.items():
                last = st[-1]
                if nid.endswith('-points'):
                    await measure(nid, (lambda f, last=last: at(f, last['b'], last['t'] + .05)), '%s: the points' % titles[p], sec, dict(stops=len(st), kind='points'))
                elif nid.endswith('-example'):
                    gb = last['b']; d = B[gb]['d']
                    if d and d > 10:      # the two-part example: also as it is half way (before it changes)
                        f = await enter(); best = None
                        for k in range(8, 34):
                            await f.evaluate("([b,t])=>PRES.go(b,t,null,false)", [gb, k * .25]); await pg.wait_for_timeout(60)
                            if await f.evaluate("""()=>{const e=[...document.querySelectorAll('*')].find(x=>x.children.length===0&&/One thing different/.test(x.textContent)); if(!e) return false; let o=1,p=e; while(p&&p!==document.documentElement){o*=+getComputedStyle(p).opacity;p=p.parentElement} const r=e.getBoundingClientRect(); return o>.9&&r.left>=0&&r.right<=innerWidth}"""): best = k * .25
                        log('   the example shows its first half fully at', best)
                        await at(f, gb, (best or 4.3) - .25, True); await shot(nid + '-first', '%s: the example, first half (details differ)' % titles[p], f, sec, dict(kind='example-half', note='Shown for a few seconds on the way to the finished example. Back and Next never stop here.'))
                        EDGES.append(dict(a=nid + '-first', via='plays on', b=nid, kind='auto'))
                    await measure(nid, (lambda f, last=last: at(f, last['b'], last['t'] + .05)), '%s: the example, finished (details match)' % titles[p] if B[last['b']]['d'] > 10 else '%s: the example' % titles[p], sec, dict(stops=len(st), kind='example'))
                else:
                    qb = last['b']; qi = B[qb]['i']
                    await measure(nid, (lambda f, last=last: at(f, last['b'], last['t'] + .1)), '%s: question %d' % (titles[p], qi + 1), sec, dict(kind='question'))
                    f = await enter(); await at(f, qb, B[qb]['w'] + .1); ops = [x for x in await f.evaluate(BTNS) if x['cls'].split()[0] == 'op']
                    for oi, op in enumerate(ops):
                        async def setup(f, qb=qb, oi=oi):
                            await at(f, qb, B[qb]['w'] + .1); o2 = [x for x in await f.evaluate(BTNS) if x['cls'].split()[0] == 'op']; await f.locator('button.op').nth(o2[oi]['k']).tap() if False else await pg.touchscreen.tap(o2[oi]['x'], o2[oi]['y']); await pg.wait_for_timeout(1100)
                        f = await enter(); await setup(f); g, s = await where(); rid, _ = node_of(g, s)
                        EDGES.append(dict(a=nid, via=op['t'], b=rid, kind='choice'))
                        await measure(rid, setup, '%s: Q%d answered “%s”' % (titles[p], qi + 1, op['t']), sec, dict(kind='reply', answer=op['t']))
                        f = await enter(); await setup(f); await pg.wait_for_timeout(4300); g, s = await where(); to, ph = node_of(g, s)      # left alone: does it move on by itself?
                        if to != rid: EDGES.append(dict(a=rid, via='by itself, after about 3.5 seconds', b=to, kind='auto', phase=ph)); log('     by itself ->', to, ph)
                        # the reply's own buttons
                        for bt in [x for x in NODES[rid]['buttons'] if x['cls'].split()[0] != 'op']:
                            if 'fwd' in bt['cls'] or 'bkw' in bt['cls'] or bt['href'].startswith('http') or 'index.html#' in bt['href'] or bt['href'].startswith('#'):
                                f = await enter(); await setup(f)
                                if bt['href'].startswith('http'): EDGES.append(dict(a=rid, via=bt['t'], b='ext:' + bt['href'], kind='link')); continue
                                await pg.touchscreen.tap(bt['x'], bt['y']); await pg.wait_for_timeout(1500); g, s = await where(); to, ph = node_of(g, s)
                                EDGES.append(dict(a=rid, via=bt['t'], b=to, kind='button', phase=ph)); log('     button', bt['t'], '->', to, ph)
                            else:
                                f = await enter(); await setup(f); await pg.touchscreen.tap(bt['x'], bt['y']); await pg.wait_for_timeout(1100); g, s = await where(); to, ph = node_of(g, s)
                                EDGES.append(dict(a=rid, via=bt['t'], b=to, kind='button', phase=ph)); log('     button', bt['t'], '->', to, ph)
                                if to not in NODES and to.startswith('P'):
                                    async def setup2(f, setup=setup, bt=bt):
                                        await setup(f); await pg.touchscreen.tap(bt['x'], bt['y']); await pg.wait_for_timeout(1100)
                                    await measure(to, setup2, '%s: Q%d, then “%s”' % (titles[p], qi + 1, bt['t']), sec, dict(kind='reply', answer=bt['t']))
        # ---- 3. the results screen, three ways it can read
        eb = len(B) - 1
        for name, res, ttl in (('bys-results', None, 'Results: nothing answered'), ('bys-results-ready', "[['ok','ok'],['ok','ok'],['ok'],['ok'],['ok']]", 'Results: every answer fine'), ('bys-results-issue', "[['ok','ok'],['ok','ok'],[{r:'no'}],['ok'],['ok']]", 'Results: one thing to sort out')):
            async def setup(f, res=res):
                await at(f, eb, B[eb]['w'] + .3)
                if res: await f.evaluate("PRES.setRes(%s)" % res); await pg.wait_for_timeout(500)
            await measure(name, setup, ttl, 'Results', dict(kind='results'))
            for bt in NODES[name]['buttons']:
                f = await enter(); await setup(f); await pg.touchscreen.tap(bt['x'], bt['y']); await pg.wait_for_timeout(1600); g, s = await where(); to, ph = node_of(g, s)
                EDGES.append(dict(a=name, via=bt['t'], b=to, kind='button', phase=ph)); log('     button', bt['t'], '->', to, ph)
        # ---- 4. the two screens on the way in
        async def to_signin():
            g = await pg.evaluate(GSTATE)
            if g['page'] != 'signin': await pg.evaluate("location.hash='#s4'"); await pg.wait_for_timeout(1200); await pg.evaluate(vis, '#s4 a[href="#signin"]'); await pg.wait_for_timeout(1500)
            s = await fr('sig'); await pg.wait_for_timeout(1300); return s
        for which, sel in (('Next', '#nn'), ('Back', '#nb')):
            s = await to_signin(); await s.click(sel); await pg.wait_for_timeout(1700); g, sg2 = await where(); to, ph = node_of(g, sg2)
            EDGES.append(dict(a='signin', via=which, b=to, kind=which.lower(), presses=1, phase=ph)); log('   signin', which, '->', to, ph)
        s = await to_signin(); c = await s.query_selector('.scr.on [data-go="s3"]'); await c.tap(); await pg.wait_for_timeout(2200); g, sg2 = await where(); EDGES.append(dict(a='signin', via='2 How to sign in', b=g['page'], kind='choice')); log('   signin card 2 ->', g)
        await pg.evaluate("location.hash='#s4'"); await pg.wait_for_timeout(1500); await pg.click('#s4 .bnav .nav-back'); await pg.wait_for_timeout(1300); g, sg2 = await where(); EDGES.append(dict(a='s4', via='Back', b=g['page'], kind='back', presses=1)); log('   s4 Back ->', g['page'])
        json.dump(dict(names=NAMES, nodes=NODES, edges=EDGES, stops={str(k): v for k, v in STOPS.items()}, titles=titles, errs=errs, size=[W, H], url=URL), open(OUT + '/map.json', 'w'), indent=1, ensure_ascii=False)
        log('done', len(NODES), 'screens', len(EDGES), 'moves', 'errors', errs[:3]); await b.close()
asyncio.run(main())
