#!/usr/bin/env python3
"""Mock-up 6.90: every link has a page, the Contents page follows How can we help?, and Back / Done / Finish / Contents lead
to the right place from every way in. Taps the real buttons (Start the guide, the cards, Back, Next, Contents); jumps
inside a presentation only to skip the videos. Must fail on mock-up 6.88. The map is notes/structure-map.md.
usage: python3 scripts/check_routes_690.py http://127.0.0.1:PORT/preview/mockup-6.90.html [quick]
Served over http with Range support (the videos). Chromium only: real Safari is not checked here."""
import asyncio, re, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]; QUICK = len(sys.argv) > 2
ALL = [(375, 548), (375, 647), (375, 635), (375, 676), (375, 768), (390, 664), (390, 797), (393, 659), (393, 793), (402, 681), (402, 814), (414, 715), (414, 848),
       (430, 740), (430, 873), (440, 763), (440, 896)]
SIZES = [(375, 548), (375, 676), (414, 715)] if QUICK else ALL
res = []
def ok(name, cond, detail=''):
    res.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name + ((' :: ' + str(detail)[:300]) if not cond else ''), flush=True)

IN = """()=>{let P={}; try{ for(const k of ['at','asking','answering','a','ts']){ if(typeof PRES[k]==='function'){ try{P[k]=PRES[k]()}catch(e){} } }
 if(PRES.state&&PRES.B){const b=PRES.B[PRES.state.b]; P.k=b&&b.k; P.p=b&&b.p;} }catch(e){}
 const n=document.querySelector('#nn span'); P.nn=n?n.textContent.trim():''; return P;}"""
END = "PRES.go(PRES.B.length-1,0,null,true)"

class G:
    def __init__(s, pg): s.pg = pg
    async def fr(s, i):
        el = await s.pg.query_selector(f'#{i}-ov iframe'); return await el.content_frame() if el else None
    async def w(s, ms=1200): await s.pg.wait_for_timeout(ms)
    async def cur(s):   # [page, the presentation that is open, what it shows]
        c = await s.pg.evaluate("[(document.querySelector('.stage>.screen.on')||{}).id,[...document.querySelectorAll('[id$=\"-ov\"].on')].map(e=>e.id.replace('-ov','')).pop()||'']")
        P = {}
        if c[1]:
            try: P = await (await s.fr(c[1])).evaluate(IN)
            except Exception: pass
        return [c[0], c[1], P]
    async def hash(s, h, ms=3600): await s.pg.evaluate(f"location.hash='{h}'"); await s.w(ms)
    async def tap(s, sel, ms=3400): await s.pg.locator('.stage>.screen.on ' + sel).locator('visible=true').first.click(timeout=5000); await s.w(ms)
    async def inside(s, sel, ms=3400):
        c = await s.cur(); f = await s.fr(c[1]); await f.locator(sel).locator('visible=true').first.click(timeout=6000); await s.w(ms)
    async def js(s, code, ms=3600):
        c = await s.cur(); f = await s.fr(c[1]); await f.evaluate(code); await s.w(ms)
    async def back(s, ms=3300):
        c = await s.cur()
        if c[1]: await s.inside('#nb', ms)
        else: await s.tap('nav.bnav a.nav-back', ms)
        return await s.cur()
    async def next(s, ms=3400):
        c = await s.cur()
        if c[1]: await s.inside('#nn', ms)
        else: await s.tap('nav.bnav a.nav-next:not(.off), nav.bnav a.nav-done', ms)
        return await s.cur()
    async def contents(s, ms=3300):
        c = await s.cur()
        if c[1]: await s.inside('#bx', ms)
        else: await s.tap('header .eyt-cnt, nav.bnav a.menu-btn', ms)
        return await s.cur()
    async def menu(s):   # cover > Start the guide > the Welcome's last part, How can we help?
        await s.tap('nav.bnav a.nav-next', 3200); f = await s.fr('wel'); await f.evaluate("PRES.go((PRES.titles?PRES.titles().indexOf('How can we help?'):3))"); await s.w(2700)
    async def team(s):   # Find your team: through to a team's card
        for _ in range(8):
            c = await s.cur()
            if c[2].get('at') == 'area': break
            await s.inside('#nn', 1500)
        await s.w(1800); await s.inside('.scr.on .op', 4200)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); errs = []
        async def new(w=375, h=676, skin=None, store=None):
            c = await b.new_context(viewport={'width': w, 'height': h}); pg = await c.new_page(); pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
            await pg.route('**/*google*/**', lambda r: r.abort())
            await pg.goto(URL + '#cover'); await pg.wait_for_timeout(700); await pg.evaluate("localStorage.clear();sessionStorage.clear()")
            if skin: await pg.evaluate(f"localStorage.setItem('gmey-skin','{skin}')")
            if store: await pg.evaluate(f"sessionStorage.setItem('{store[0]}','{store[1]}')")
            await pg.reload(); await pg.wait_for_timeout(1100); g = G(pg); g.c = c; return g

        # ---- 1. every link has a page ----
        g = await new()
        L = await g.pg.evaluate("""()=>{const ids=new Set([...document.querySelectorAll('.stage>.screen')].map(s=>s.id)); const bad=[]; let n=0;
          document.querySelectorAll('.stage a[href^="#"]').forEach(a=>{ const h=a.getAttribute('href').slice(1); if(!h) return; n++; if(!ids.has(h)) bad.push('page '+a.closest('.screen').id+' > #'+h); });
          document.querySelectorAll('script[type="application/json"][id$="-doc"]').forEach(s=>{ const t=JSON.parse(s.textContent); const seen=new Set();
            for(const m of t.matchAll(/index\\.html#([\\w-]+)/g)) seen.add(m[1]); for(const m of t.matchAll(/"go":\\s*"([\\w-]+)"/g)) seen.add(m[1]); for(const m of t.matchAll(/go:'([\\w-]+)'/g)) seen.add(m[1]);
            seen.forEach(h=>{ n++; if(h!=='hsi'&&!ids.has(h)) bad.push(s.id+' > #'+h); }); });
          return {n,bad,pages:ids.size}}""")
        ok(f'every link inside the guide has a page ({L["n"]} links, {L["pages"]} pages)', not L['bad'] and L['n'] > 150, L['bad'][:8])

        # ---- 2. the Contents page ----
        await g.hash('#contents', 1800)
        C = await g.pg.evaluate("""()=>{const on=document.querySelector('.stage>.screen.on'); const vis=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0};
          const rows=[...on.querySelectorAll('.scroll a.li')].filter(vis).map(a=>({h:a.getAttribute('href'),t:(a.querySelector('.ti')||{}).textContent||'',d:(a.querySelector('.de')||{}).textContent||'',nhs:!!a.querySelector('.v5-nhs'),app:!!a.querySelector('.v5-appi')}));
          const W=JSON.parse(document.getElementById('wel-doc').textContent); const m=W.match(/"menu":/); const o=[...W.matchAll(/"go":\\s*"([\\w-]+)",[^{}]*?"t":\\s*"([^"]+)"[^{}]*?"d":\\s*"([^"]+)"/g)].map(x=>[x[1],x[2],x[3]]);
          return {rows,labels:[...on.querySelectorAll('.scroll h2')].filter(vis).map(h=>h.textContent.trim()),hub:o}}""")
        rows = C['rows']
        ok('Contents lists, in order: Your Health Visiting team, the three stages, then Welcome, Cover page, Accessibility, About this guide',
           [r['h'] for r in rows] == ['#s5-hv', '#s3', '#s4', '#s5', '#intro', '#cover', '#a11y', '#s6'], [r['h'] for r in rows])
        ok('its labels are Start here, The guide in 3 stages, More', C['labels'] == ['Start here', 'The guide in 3 stages', 'More'], C['labels'])
        hub = {x[0]: x for x in C['hub']}
        same = [r for r in rows[:3] if hub.get(r['h'][1:]) and (re.sub(r'^\d · ', '', r['t']) != hub[r['h'][1:]][1] or r['d'] != hub[r['h'][1:]][2].rstrip('.'))]
        ok('the first three have the same names and lines as on How can we help?', len(hub) >= 3 and not same and all(r['d'] for r in rows[:4]), [same, C['hub']])
        ok('Your Health Visiting team carries the NHS mark and How to sign in the App icon', rows and rows[0]['nhs'] and rows[1]['app'], rows[:2])
        await g.c.close()
        bad = []
        for (w, h) in SIZES:
            g = await new(w, h); await g.hash('#contents', 1700)
            m = await g.pg.evaluate("""()=>{const on=document.querySelector('.stage>.screen.on'), sc=on.querySelector('.scroll'), R=e=>e.getBoundingClientRect(); const vis=e=>R(e).width>0&&R(e).height>0;
              if(!on.querySelector('.cn9>.card:last-child')) return {over:0,room:0,rows:[0],two:[],tight:['no new Contents list'],right:0,lines:0};
              const nav=R(on.querySelector('.bnav .nav-back')), last=R(on.querySelector('.cn9>.card:last-child'));
              const tw=e=>{const r=document.createRange(); r.selectNodeContents(e); return r.getBoundingClientRect().width};
              return {over:sc.scrollHeight-sc.clientHeight,room:Math.round(nav.top-last.bottom),right:Math.round(Math.max(...[...on.querySelectorAll('.cn9 a.li')].map(a=>R(a).right))),
               rows:[...on.querySelectorAll('.cn9 a.li')].map(a=>Math.round(R(a).height)),
               two:[...on.querySelectorAll('.cn9 .ti')].filter(e=>R(e).height>parseFloat(getComputedStyle(e).lineHeight)*1.5).map(e=>e.textContent),
               tight:[...on.querySelectorAll('.cn9 .ti, .cn9 .de')].filter(vis).filter(e=>tw(e)>R(e.closest('.tx')).width*0.97).map(e=>e.textContent),
               lines:[...on.querySelectorAll('.cn9 .de')].filter(vis).length}}""")
            if m['over'] > 0 or m['room'] < 6 or min(m['rows']) < 44 or m['two'] or m['tight'] or m['right'] > w: bad.append((w, h, m))
            if (w, h) == (375, 676): ok('on your iPhone (375 x 676) the four main rows show their lines', m['lines'] == 4, m)
            await g.c.close()
        ok(f'Contents fits one screen at {len(SIZES)} iPhone sizes: nothing scrolls, every row 44 px or more, every name on one line with room to spare', not bad, bad[:3])
        g = await new(skin='classic'); await g.hash('#contents', 1700)
        k = await g.pg.evaluate("[...document.querySelectorAll('.stage>.screen.on .scroll a.li')].filter(a=>a.getBoundingClientRect().height>0).map(a=>a.getAttribute('href'))")
        ok('Classic pages keep their own Contents list', k[:3] == ['#cover', '#intro', '#hv'] and len(k) == 8, k); await g.c.close()

        async def attempt(fn):
            try: await fn()
            except Exception as x: ok('a route could not be walked: ' + fn.__name__, False, str(x).splitlines()[0][:200])
        # ---- 3. Contents from anywhere, and Back puts you where you were ----
        async def r1():
            g = await new(); await g.menu(); a = await g.contents(); c = await g.back()
            ok('How can we help? > Contents > Back = How can we help? again (not the Welcome from its start)', a[0] == 'contents' and c[0] == 'intro' and c[1] == 'wel' and c[2].get('asking') is True, [a, c]); await g.c.close()
        await attempt(r1)
        async def r2():
            g = await new(); await g.tap('nav.bnav a.nav-next', 3200); await g.js("PRES.go(2)", 2700); await g.contents(); c = await g.back()
            ok('the Welcome’s A handy tip > Contents > Back = A handy tip', c[0] == 'intro' and c[2].get('at') in (2, 'title'), c); await g.c.close()
        await attempt(r2)
        async def r3():
            g = await new(); await g.hash('#s4', 1500); await g.tap("a[href='#s4-set']"); await g.tap("a[href='#s5-gmdp']", 4000); await g.inside('.scr.on .hc', 2800)
            x = await g.cur(); await g.contents(); c = await g.back(); d = await g.back(); e = await g.back()
            ok('Getting set up > App Support > an answer > Contents > Back = that answer; Back = its question; Back = Getting set up',
               x[2].get('answering') is True and c[0] == 's5-gmdp' and c[2].get('answering') is True and d[2].get('asking') is True and e[0] == 's4-set', [x, c, d, e]); await g.c.close()
        await attempt(r3)
        # ---- 4. Done and Finish go back to where you chose it ----
        async def r4():
            g = await new(); await g.hash('#s4', 1500); await g.tap("a[href='#s4-set']"); await g.tap("a[href='#s5-gmdp']", 4000); await g.inside('.scr.on .hc', 2800)
            c = await g.next(); d = await g.back()
            ok('Getting set up > App Support > an answer > Done = Getting set up; then Back = Troubleshooting (not App Support again)', c[0] == 's4-set' and d[0] == 's4', [c, d]); await g.c.close()
        await attempt(r4)
        async def r5():
            g = await new(); await g.contents(); await g.tap("a[href='#s5']", 4000); await g.inside(".mnb[data-go='s5-gmdp']", 4000); await g.inside('.scr.on .hc', 2800)
            c = await g.next(); d = await g.back()
            ok('Support Contacts > App Support > an answer > Done = Support Contacts; then Back = Contents', c[0] == 's5' and d[0] == 'contents', [c, d]); await g.c.close()
        await attempt(r5)
        async def r6():
            g = await new(); await g.hash('#s4', 1500); await g.tap("a[href='#s4-set']"); await g.tap("a[href='#inst']", 4200); await g.js(END, 4200); await g.next(4200)
            x = await g.cur(); await g.js(END, 4200); y = await g.contents(); z = await g.back(); c = await g.next()
            ok('Install the App’s end > Sign in > How to sign in’s end: Contents > Back = still its end; Finish = Getting set up (the menu you came through)',
               x[0] == 's3' and y[0] == 'contents' and z[0] == 's3' and z[2].get('k') == 'end' and c[0] == 's4-set', [x, y, z, c]); await g.c.close()
        await attempt(r6)
        async def r7():
            g = await new(); await g.menu(); await g.inside(".mnb[data-go='s3']", 4200); await g.js(END, 4200); c = await g.next()
            ok('How can we help? > How to sign in > its end > Finish = How can we help?', c[0] == 'intro' and c[2].get('asking') is True, c); await g.c.close()
        await attempt(r7)
        async def r8():
            g = await new(store=('gmey-stages', '{"v":1,"bys":"done","hsi":"done"}')); await g.menu(); await g.inside(".mnb[data-go='s4']", 2600); await g.tap("a[href='#signin']", 4300)
            x = await g.cur(); c = await g.next(); d = await g.back()
            ok('the troubleshooter with both parts done: Next reads Finish, and Finish = Troubleshooting, where you chose it; then Back = How can we help?',
               x[2].get('nn') == 'Finish' and c[0] == 's4' and d[0] == 'intro' and d[2].get('asking') is True, [x, c, d]); await g.c.close()
        await attempt(r8)
        # ---- 5. Your Health Visiting team is one thing, wherever it is listed ----
        async def r9():
            g = await new(); await g.contents(); await g.tap("a[href='#s5-hv']", 4200); x = await g.cur(); await g.team()
            y = await g.next(2600)   # the team list, nothing chosen
            await g.inside('.scr.on .op', 4400); z = await g.cur(); await g.contents(); k = await g.back(); c = await g.next()
            ok('Contents > Your Health Visiting team opens the same one as How can we help?', x[0] == 's5-hv' and x[1] == 'hvt', x)
            ok('on its list of teams, Next with no team chosen stays there (it used to leave)', y[0] == 's5-hv' and str(y[2].get('at', '')).startswith('team-'), y)
            ok('its team card > Contents > Back = the card still; Done = Contents, where you chose it', z[2].get('at') == 'card' and k[0] == 's5-hv' and k[2].get('at') == 'card' and c[0] == 'contents', [z, k, c]); await g.c.close()
        await attempt(r9)
        async def r10():
            g = await new(); await g.hash('#search', 1800); await g.pg.fill('#srch-q', 'health visiting team'); await g.w(1500)
            s = await g.pg.evaluate("[...document.querySelectorAll('#srch-res a')].map(a=>a.getAttribute('href'))")
            ok('Search lists Your Health Visiting team once', s.count('#s5-hv') == 1 and '#hv' not in s, s[:6]); await g.c.close()
        await attempt(r10)
        # ---- 6. starting and going back ----
        async def r11():
            g = await new(); await g.hash('#s4', 1500); await g.tap("a[href='#signin']", 4200); await g.inside(".hc[data-go='bys']", 4600); x = await g.cur(); c = await g.back()
            ok('Before you sign in opens at Part 1, and Back there = the troubleshooter (not an opening screen you never came through)', x[0] == 'bys' and c[0] == 'signin', [x, c]); await g.c.close()
        await attempt(r11)
        async def r12():
            out = []
            for h, want in (('#contents', 'cover'), ('#s4', 'contents'), ('#s5', 'contents'), ('#signin', 's4'), ('#s3', 'contents'), ('#s5-gmdp', 's5'), ('#a11y', 'contents')):
                c = await b.new_context(viewport={'width': 375, 'height': 676}); pg = await c.new_page(); await pg.route('**/*google*/**', lambda r: r.abort())
                await pg.goto(URL + h); await pg.wait_for_timeout(4200); g = G(pg); r = await g.back()
                if r[0] != want: out.append((h, r[0], want))
                await c.close()
            ok('a page opened by its address: Back = its place in the map (Contents > the cover; Troubleshooting, Support Contacts, How to sign in, Accessibility > Contents; the troubleshooter > Troubleshooting; App Support > Support Contacts)', not out, out)
        await attempt(r12)
        ok('no script errors', not errs, errs[:3])
        await b.close()
    bad = [n for n, c in res if not c]; print(f'\n{len(res) - len(bad)} of {len(res)} passed'); sys.exit(1 if bad else 0)
asyncio.run(main())
