#!/usr/bin/env python3
"""Check of mock-up 6.94: in the Professional look the highlight is an amber-lined box with a see-through centre.
usage: python3 scripts/check_highlight_694.py URL BEFORE_URL [quick]
URL = the page to check, BEFORE_URL = the version before (6.93), both served over http. Must fail on 6.93 as URL.
The main test is that NOTHING changed size or place: every letter of every typed line, and every video, in the six
presentations that have typed words, at 17 iPhone sizes (5 with quick), is where it was in BEFORE_URL. The one thing
allowed to differ: a full stop or comma straight after a highlight is drawn 1.2 px to the right."""
import asyncio, sys
from playwright.async_api import async_playwright

URL, BEFORE = sys.argv[1], sys.argv[2]; QUICK = len(sys.argv) > 3
SIZES = [(375, 548), (375, 647), (375, 635), (375, 768), (390, 664), (390, 797), (393, 659), (393, 793), (402, 681), (402, 814),
         (414, 715), (414, 848), (430, 740), (430, 873), (440, 763), (440, 896), (375, 676)]
if QUICK: SIZES = [(375, 548), (375, 676), (390, 664), (414, 715), (440, 896)]
PAGES = [('intro', 'wel'), ('s5-hv', 'hvt'), ('bys', 'bys'), ('s3', 'hsi'), ('step-a', 'cnl'), ('inst', 'ins')]
RES = []


def ok(name, cond, why=''):
    RES.append((name, bool(cond), why)); print(('PASS ' if cond else 'FAIL ') + name + ('' if cond else '   ' + str(why)[:400]), flush=True)


async def new(b, w, h, look, reduce=False):
    ctx = await b.new_context(viewport={'width': w, 'height': h}, reduced_motion='reduce' if reduce else 'no-preference')
    await ctx.add_init_script("try{ if(!sessionStorage.getItem('t9')){ sessionStorage.setItem('t9','1'); localStorage.setItem('gmey-skin','%s'); } }catch(e){}" % look)
    pg = await ctx.new_page(); pg.errs = []; pg.on('pageerror', lambda e: pg.errs.append(str(e))); return ctx, pg


async def frame(pg, ov):
    for _ in range(100):
        el = await pg.query_selector('#%s-ov iframe' % ov)
        if el:
            f = await el.content_frame()
            try:
                if f and await f.evaluate('typeof PRES!=="undefined"&&!!document.querySelector(".ty")'): return f
            except Exception: pass
        await pg.wait_for_timeout(100)
    return None

# every typed line: its size, and where each of its letters sits inside it; every video's size
GEO = """()=>{const q=n=>Math.round(n*8)/8, out=[];
 document.querySelectorAll('.ty').forEach(ty=>{ if(!ty.getClientRects().length){ out.push(null); return; } const r=ty.getBoundingClientRect();
  const L=[...ty.querySelectorAll('i')].map(i=>{ const b=i.getBoundingClientRect(), pr=i.previousElementSibling, pa=i.parentNode;
    const after=(pr&&pr.tagName==='MARK')||(pa.classList.contains('tw')&&!i.previousElementSibling&&pa.previousElementSibling&&pa.previousElementSibling.tagName==='MARK');
    return [q(b.left-r.left),q(b.top-r.top),q(b.width),q(b.height),after&&i.textContent!==' '?1:0,i.textContent]; });
  out.push({t:ty.textContent.slice(0,40),L:L}); });
 return {ty:out, v:[...document.querySelectorAll('video')].map(v=>{const b=v.getBoundingClientRect();return [q(b.width),q(b.height)]}),
  scr:[...document.querySelectorAll('.pl,.tsk,ol,ul')].filter(e=>e instanceof HTMLElement&&e.getClientRects().length).map(e=>q(e.getBoundingClientRect().height))}}"""

BOX = """()=>{const a=[...document.querySelectorAll('.ty mark')].filter(m=>m.getClientRects().length), out=[];
 a.forEach(m=>{ m.classList.add('dk'); m.style.backgroundSize='100% 100%'; });
 a.forEach(m=>{ const c=getComputedStyle(m), fr=[...m.getClientRects()], i=m.querySelector('i'), ci=getComputedStyle(i), lh=parseFloat(getComputedStyle(m.closest('.ty').parentNode).lineHeight)||0;
  const nx=m.nextElementSibling, nt=nx?nx.textContent:'';
  out.push({t:m.textContent.slice(0,24),img:c.backgroundImage,sh:c.boxShadow,rad:parseFloat(c.borderTopLeftRadius),col:c.color,
   fh:Math.max.apply(null,fr.map(r=>r.height)),fs:parseFloat(ci.fontSize),mfs:parseFloat(c.fontSize),lh:lh,
   gap:fr.length>1?Math.min.apply(null,fr.slice(1).map((r,k)=>r.top-fr[k].bottom)):99,frs:fr.length,next:nt.slice(0,2),anim:c.animationName}); });
 return out}"""


def cmp_geo(a, b):
    """differences between two GEO results; a full stop or comma after a highlight may sit up to 1.4 px to the right"""
    bad = []
    if len(a['ty']) != len(b['ty']): return ['number of typed lines %d / %d' % (len(a['ty']), len(b['ty']))]
    if a['v'] != b['v']: bad.append('video size %s / %s' % (a['v'][:3], b['v'][:3]))
    if a['scr'] != b['scr']: bad.append('list height')
    for x, y in zip(a['ty'], b['ty']):
        if (x is None) != (y is None): bad.append('line shown / not shown'); continue
        if x is None: continue
        if len(x['L']) != len(y['L']): bad.append('letters ' + x['t']); continue
        for p, q in zip(x['L'], y['L']):
            dx = p[0] - q[0]
            if p[1] != q[1] or abs(p[2] - q[2]) > .13 or p[3] != q[3] or not ((abs(dx) <= .13) or (p[4] and 1.0 <= dx <= 1.4)):
                bad.append('%r in “%s”: %s was %s' % (p[5], x['t'], p[:4], q[:4])); break
    return bad


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()

        # ---------------------------------------------------------------- 1. nothing changed size or place
        bad, n = [], 0
        for (w, h) in SIZES:
            geo = {}
            for which, url in (('now', URL), ('was', BEFORE)):
                ctx, pg = await new(b, w, h, 'pro'); await pg.goto(url + '#cover'); await pg.wait_for_timeout(500)
                for page, ov in PAGES:
                    await pg.evaluate('h=>{location.hash=h}', '#' + page); f = await frame(pg, ov)
                    await pg.wait_for_timeout(1300)
                    geo[(which, ov)] = await f.evaluate(GEO) if f else None
                    await pg.evaluate("location.hash='#cover'"); await pg.wait_for_timeout(400)
                if pg.errs: bad.append(((w, h), which, pg.errs[:2]))
                await ctx.close()
            for page, ov in PAGES:
                x, y = geo[('now', ov)], geo[('was', ov)]
                if not x or not y: bad.append(((w, h), ov, 'not opened')); continue
                n += sum(len(t['L']) for t in x['ty'] if t)
                d = cmp_geo(x, y)
                if d: bad.append(((w, h), ov, d[:2]))
        ok('nothing changed size or place: %d letters and every video, in six presentations at %d iPhone sizes, are where they were' % (n, len(SIZES)), not bad, ['differs in: %s' % sorted(set(x[1] for x in bad)), bad[:4]])

        # ---------------------------------------------------------------- 2. the box itself (Professional), every highlight of every presentation
        ctx, pg = await new(b, 375, 676, 'pro'); await pg.goto(URL + '#cover'); await pg.wait_for_timeout(500); allm, odd = [], []
        for page, ov in PAGES:
            await pg.evaluate('h=>{location.hash=h}', '#' + page); f = await frame(pg, ov); await pg.wait_for_timeout(1300)
            await f.evaluate(BOX); await pg.wait_for_timeout(450)          # the first call finishes every highlight; then let the colour settle
            for m in await f.evaluate(BOX): m['doc'] = ov; allm.append(m)
            await pg.evaluate("location.hash='#cover'"); await pg.wait_for_timeout(400)
        def amber(s):      # an amber colour somewhere in a computed value: red high, green middle, blue low
            import re
            for r, g, bl in re.findall(r'rgba?\((\d+), (\d+), (\d+)', s):
                if int(r) > 200 and 120 < int(g) < 200 and int(bl) < 60: return True
            return False
        import re
        def alpha(s):
            a = re.findall(r'rgba\(\d+, \d+, \d+, ([\d.]+)\)', s); return max(float(x) for x in a) if a else 1.0
        ok('there are highlights to check in all six (%d in all)' % len(allm), len(allm) >= 60 and len(set(m['doc'] for m in allm)) == 6, len(allm))
        ok('every highlight has an amber line all round (1.5 px, drawn inside the box)', all('inset' in m['sh'] and amber(m['sh']) and '1.5px' in m['sh'] for m in allm), [m for m in allm if not ('inset' in m['sh'] and amber(m['sh']))][:2])
        ok('its centre is see-through amber (no more than a fifth solid), not a solid yellow', all(amber(m['img']) and alpha(m['img']) <= .2 for m in allm), [m['img'] for m in allm if not (amber(m['img']) and alpha(m['img']) <= .2)][:2])
        ok('rounded corners', all(m['rad'] >= 4 for m in allm), [m['rad'] for m in allm][:3])
        ok('the letters inside are the size they were (the box is sized apart from them)', all(abs(m['mfs'] * 1.25 - m['fs']) < .01 for m in allm), [(m['mfs'], m['fs']) for m in allm][:3])
        ok('the box is as tall as the letters, not the line: it is shorter than the line, so boxes on two lines never touch', all(m['fh'] < m['lh'] - 2 and m['gap'] >= 2 for m in allm if m['lh']), [(m['t'], m['fh'], m['lh'], m['gap']) for m in allm if m['lh'] and not (m['fh'] < m['lh'] - 2 and m['gap'] >= 2)][:3])
        ok('some highlights run over two lines, and were checked for that (%d)' % sum(1 for m in allm if m['frs'] > 1), sum(1 for m in allm if m['frs'] > 1) >= 3)
        odd = [(m['doc'], m['t'], m['next']) for m in allm if m['next'] and m['next'][0] != ' ' and (not re.match(r'[.,:;!?]', m['next'][0]) or (len(m['next']) > 1 and m['next'][1] not in ' '))]
        ok('after a highlight comes a space, or one full stop, comma, colon or question mark (what the box is drawn for)', not odd, odd[:4])
        def contrast(c, bg=(238, 245, 250)):
            def lum(v):
                v = [x / 255 for x in v]; v = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in v]; return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]
            a, b2 = lum([int(x) for x in re.findall(r'\d+', c)[:3]]), lum(bg); return (max(a, b2) + .05) / (min(a, b2) + .05)
        low = sorted(set(round(contrast(m['col']), 1) for m in allm))
        ok('the words in the box are dark: contrast with the page 7:1 or better (lowest %s:1)' % low[0], low[0] >= 7, low)
        ok('no script errors', not pg.errs, pg.errs); await ctx.close()

        # ---------------------------------------------------------------- 3. the other looks, and Reduce Motion
        ctx, pg = await new(b, 375, 676, 'dark'); await pg.goto(URL + '#intro'); f = await frame(pg, 'wel'); await pg.wait_for_timeout(900)
        m = (await f.evaluate(BOX))[0]
        ok('Dark cinema keeps its yellow highlighter (no box)', m['sh'] == 'none' and '255, 216, 77' in m['img'] and m['mfs'] == m['fs'], m); await ctx.close()
        ctx, pg = await new(b, 375, 676, 'calm'); await pg.goto(URL + '#intro'); f = await frame(pg, 'wel'); await pg.wait_for_timeout(900)
        m = (await f.evaluate(BOX))[0]; w = await f.evaluate("+getComputedStyle(document.querySelector('.ty mark')).fontWeight")
        ok('the Calm Welcome keeps its bold (no box)', m['sh'] == 'none' and m['img'] == 'none' and w >= 600 and m['mfs'] == m['fs'], [m, w])
        await pg.evaluate("location.hash='#s5-hv'"); f = await frame(pg, 'hvt'); await pg.wait_for_timeout(1300); m = (await f.evaluate(BOX))[0]
        ok('in Calm the other presentations have the box, as in Professional', 'inset' in m['sh'] and amber(m['sh']), m); await ctx.close()
        ctx, pg = await new(b, 375, 676, 'pro', reduce=True); await pg.goto(URL + '#intro'); f = await frame(pg, 'wel'); await pg.wait_for_timeout(1200)
        m = (await f.evaluate(BOX))[0]
        ok('Reduce Motion: the box is simply there (no spreading ring)', m['anim'] == 'none' and 'inset' in m['sh'], m); await ctx.close()
        ctx, pg = await new(b, 375, 676, 'pro'); await pg.goto(URL + '#intro'); f = await frame(pg, 'wel'); await pg.wait_for_timeout(900)
        m = (await f.evaluate(BOX))[0]
        ok('with motion: a soft ring spreads once as the line arrives', m['anim'] == 'hl94', m['anim']); await ctx.close()
        await b.close()
    bad = [r for r in RES if not r[1]]
    print('\n%d of %d passed' % (len(RES) - len(bad), len(RES))); sys.exit(1 if bad else 0)

asyncio.run(main())
