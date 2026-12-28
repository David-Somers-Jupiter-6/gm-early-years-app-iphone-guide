#!/usr/bin/env python3
"""The Welcome is one smooth page (mock-up 6.82): between its parts the page never slides or fades as a whole; the
title's letters roll, the ring is drawn again, the old points fade; afterwards nothing is left half-way.
Must fail on the mock-up before.
usage: python3 scripts/check_welcome_smooth.py http://127.0.0.1:PORT/preview/mockup-6.82.html
Chromium only: real Safari is not checked here."""
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]
res = []
def ok(name, cond, detail=''):
    res.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name + ((' :: ' + str(detail)[:260]) if not cond else ''), flush=True)
WATCH = """()=>{ window.__w={st:[],roll:0,ring:0,scr:0,n:0}; var st=document.getElementById('st');
 (function f(){ var w=window.__w; w.n++; var t=st.style.transform||'', o=st.style.opacity||''; if(t||(o&&parseFloat(o)<.999)) w.st.push([t,o]);
  if([...document.querySelectorAll('.hh .L')].some(function(l){return /translateY/.test(l.style.transform||'')})) w.roll++;
  var r=parseFloat(document.querySelector('.rg-c').style.strokeDashoffset||'0'); if(r>.05&&r<.95) w.ring++;
  var s=document.querySelector('.scr.on'); if(s&&s.style.opacity&&parseFloat(s.style.opacity)<.95) w.scr++;
  if(!w.stop) requestAnimationFrame(f); })(); }"""
END = "(()=>{ window.__w.stop=1; return window.__w; })()"
REST = """()=>({title:document.querySelector('.hh .vh').textContent, sub:[...document.querySelectorAll('.hs>span')].map(e=>e.textContent).filter(Boolean)[0]||document.querySelector('.hs').textContent,
 L:[...document.querySelectorAll('.hh .L')].filter(l=>l.style.transform).length, hs:document.querySelector('.hs').style.opacity, rn:document.querySelector('.rn').style.opacity, ring:document.querySelector('.rg-c').style.strokeDashoffset,
 st:[document.getElementById('st').style.opacity,document.getElementById('st').style.transform], scr:[...document.querySelectorAll('.scr')].filter(s=>s.style.opacity||s.style.transform).length, part:PRES.part(), at:PRES.at()})"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for W, H in [(375, 676), (414, 715), (375, 548)]:
            T = f'{W}x{H} '
            c = await b.new_context(viewport={'width': W, 'height': H}); pg = await c.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto(URL + '#cover'); await pg.wait_for_timeout(700); await pg.evaluate("localStorage.clear();sessionStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(800)
            await pg.evaluate("location.hash='#intro'"); await pg.wait_for_timeout(2500)
            f = await (await pg.query_selector('#wel-ov iframe')).content_frame()
            a = await f.evaluate(REST)
            ok(T + 'the Welcome opens at Part 1, Welcome, with its title in place', a['title'] == 'Welcome' and a['L'] == 0 and a['st'] == ['', ''] and a['part'] == 0, a)
            names = await f.evaluate("PRES.titles?PRES.titles():['Welcome','Using this guide','A handy tip','How can we help?']")      # 7.00: the order is the page's own
            for q in (1, 2, 3):   # forward through the parts
                await f.evaluate(WATCH); await f.evaluate(f"PRES.go({q})"); await pg.wait_for_timeout(1500); w = await f.evaluate(END); a = await f.evaluate(REST)
                ok(T + f'to Part {q+1}: the page itself never slides or fades', not w['st'], w['st'][:3])
                ok(T + f'to Part {q+1}: the title rolls, the ring is drawn again and the old points fade', w['roll'] >= 3 and w['ring'] >= 3 and w['scr'] >= 2, {k: w[k] for k in ('roll', 'ring', 'scr', 'n')})
                ok(T + f'to Part {q+1}: afterwards it reads {names[q]} and nothing is left half-way', a['title'] == names[q] and a['L'] == 0 and a['scr'] == 0 and a['hs'] in ('', '1') and a['rn'] in ('', '1', '1.000') and float(a['ring'] or 0) < .01 and a['part'] == q and a['at'] == q, a)
            await f.evaluate(WATCH); await f.evaluate("PRES.go(1)"); await pg.wait_for_timeout(1500); w = await f.evaluate(END); a = await f.evaluate(REST)
            ok(T + 'going back to Part 2 is the same smooth change', not w['st'] and w['roll'] >= 3 and a['title'] == names[1] and a['L'] == 0, [w['st'][:2], w['roll'], a])
            # two changes one straight after the other leave nothing behind
            await f.evaluate("PRES.go(2)"); await pg.wait_for_timeout(120); await f.evaluate("PRES.go(0)"); await pg.wait_for_timeout(1600); a = await f.evaluate(REST)
            ok(T + 'a change interrupted by another ends cleanly on the last one asked for', a['title'] == names[0] and a['L'] == 0 and a['scr'] == 0 and a['st'] == ['', ''] and float(a['ring'] or 0) < .01, a)
            # the real buttons: Next at the end of Part 1 arrives at Part 2 and its points are typed
            await f.evaluate("PRES.show(0,0,0)"); await pg.wait_for_timeout(1200)
            for _ in range(4):
                await f.locator('#nn').click(); await pg.wait_for_timeout(900)
                if await f.evaluate("PRES.part()") == 1: break
            await pg.wait_for_timeout(2600); a = await f.evaluate(REST); typed = await f.evaluate("(document.querySelector('.scr.on')||{}).textContent||''")
            ok(T + 'Next from Part 1 arrives at Using this guide and its first point is being typed', a['part'] == 1 and a['title'] == names[1] and 'Tap' in typed, [a['part'], a['title'], typed[:40]])
            ok(T + 'no script errors', not errs, errs[:3]); await c.close()
        # Reduce Motion: no movement at all
        c = await b.new_context(viewport={'width': 375, 'height': 676}, reduced_motion='reduce'); pg = await c.new_page()
        await pg.goto(URL + '#intro'); await pg.wait_for_timeout(2500); f = await (await pg.query_selector('#wel-ov iframe')).content_frame()
        await f.evaluate(WATCH); await f.evaluate("PRES.go(2)"); await pg.wait_for_timeout(700); w = await f.evaluate(END); a = await f.evaluate(REST)
        third = (await f.evaluate("PRES.titles?PRES.titles():['Welcome','Using this guide','A handy tip','How can we help?']"))[2]
        ok('Reduce Motion: the part changes at once, nothing rolls', w['roll'] == 0 and not w['st'] and a['title'] == third, [w['roll'], w['st'][:2], a['title']]); await c.close()
        await b.close()
    bad = [n for n, c in res if not c]; print(f'\n{len(res) - len(bad)} of {len(res)} passed'); sys.exit(1 if bad else 0)
asyncio.run(main())
