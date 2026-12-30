#!/usr/bin/env python3
"""Back and Next in the sections made of parts with typed lines, and in the menus: the Welcome (with A handy tip),
Find your team, GM Early Years App Support, NHS login Support, the Sign-in troubleshooter's first screen, and Next then
Back on every fixed page. Real taps, in Chromium at David's iPhone size (375 x 676), Professional look.

usage: python3 scripts/check_back_next_parts.py URL [names]      names = wel,hvt,gmd,nls,sig,pages
About 6 minutes. Must fail on the 7.06 trial.

Rules (claude/PLAN_back_next_and_text_sizes.md in the Project):
  2  Back goes to the last thing you saw: the line before; from a part's first line (or a question), the END of the part before
  3  After Back the guide waits: no line types again, nothing moves on, no Pause, no countdown on Next
  and a menu with nowhere for Next to go has Back only (Next's place is kept, empty)."""
import asyncio, sys, json
from playwright.async_api import async_playwright
URL = sys.argv[1]; WANT = sys.argv[2].split(',') if len(sys.argv) > 2 else None
POS = """(()=>{const f=(n)=>{try{return typeof PRES[n]==='function'?PRES[n]():null}catch(e){return null}}; const nn=document.querySelector('#nn'), nb=document.querySelector('#nb'), tp=document.querySelector('#tp'), nf=document.querySelector('#nn .nf');
  const v=e=>!!e&&getComputedStyle(e).visibility!=='hidden'&&getComputedStyle(e).display!=='none';
  let fill=0; if(nf&&getComputedStyle(nf).display!=='none'){ const m=/matrix\\(([^,]+)/.exec(getComputedStyle(nf).transform||''); fill=m?parseFloat(m[1]):0; }
  let vis=0; const root=document.querySelector('.scr.on')||document.body, w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT); let n;
  while(n=w.nextNode()){ const t=n.textContent.trim(); if(!t) continue; let e=n.parentElement, o=1, bad=false; if(e.closest('.vh')) continue; while(e&&e!==root.parentElement){const c=getComputedStyle(e); if(c.visibility==='hidden'||c.display==='none'){bad=true;break} o*=+c.opacity; e=e.parentElement} if(!bad&&o>.5) vis+=t.length; }
  const r=nn?nn.getBoundingClientRect():{width:0,height:0};
  return {vis:vis,at:f('at'),point:f('point'),playing:!!f('playing'),hold:f('hold'),asking:!!f('asking'),answering:!!f('answering'),q:f('q'),a:f('a'),side:!!f('side'),
    rows:(document.querySelectorAll('.scr.on li.pt').length), nn:nn?(nn.querySelector('span')||nn).textContent.trim():'', nnv:v(nn), nnw:Math.round(r.width), nbv:v(nb),
    watch:!!(tp&&tp.classList.contains('watch')), fill:Math.round(fill*100)/100}})()"""
G = """()=>({page:(document.querySelector('.stage>.screen.on')||{}).id||'', ov:[...document.querySelectorAll('[id$="-ov"].on')].map(o=>o.id.replace('-ov','')).join(',')})"""
PASS = FAIL = 0


def ok(c, msg, extra=''):
    global PASS, FAIL
    if c: PASS += 1
    else: FAIL += 1
    print(('  ok   ' if c else '  FAIL ') + msg + ((' :: ' + str(extra)) if (extra != '' and not c) else ''))


def lab(s):
    if not s or s.get('gone'): return 'left (%s)' % (s or {}).get('page')
    return 'part %s, point %s, %d letters%s%s' % (s['at'], s['point'], s['vis'], ', question' if s['asking'] else '', ', answer' if s['answering'] else '')


class T:
    def __init__(self, pg, ov): self.pg, self.ov, self.f = pg, ov, None

    async def frame(self, ov=None):
        ov = ov or self.ov
        for _ in range(120):
            el = await self.pg.query_selector('#%s-ov.on iframe' % ov)
            if el:
                f = await el.content_frame()
                try:
                    if f and await f.evaluate('typeof PRES!=="undefined"'): self.f = f; return f
                except Exception: pass
            await self.pg.wait_for_timeout(100)
        raise RuntimeError(ov + ': the presentation did not open')

    async def open(self, page, frm='contents'):
        await self.pg.goto(URL + '#cover'); await self.pg.wait_for_timeout(500); await self.pg.evaluate("h=>{location.hash='#'+h}", frm); await self.pg.wait_for_timeout(700)
        await self.pg.evaluate("h=>{location.hash='#'+h}", page); await self.frame(); await self.pg.wait_for_timeout(500); return self.f

    async def where(self):
        g = await self.pg.evaluate(G)
        if self.ov not in g['ov'].split(','): return dict(gone=True, page=g['page'], ov=g['ov'])
        try: s = await self.f.evaluate(POS); s['page'] = g['page']; return s
        except Exception: return dict(gone=True, page=g['page'], ov=g['ov'])

    async def tap(self, sel, wait=600):
        await self.f.click(sel); await self.pg.wait_for_timeout(wait)

    async def card(self, wait=14.0):
        """wait until a title card is over"""
        t = 0.0
        while t < wait:
            s = await self.where()
            if s.get('gone') or s['at'] != 'title': return s
            await self.pg.wait_for_timeout(150); t += .15
        return await self.where()

    async def quiet(self, secs=7.0):
        """True if nothing on the screen changes for `secs` seconds (same part, same line, same letters)."""
        a = await self.where(); t = 0.0
        while t < secs:
            await self.pg.wait_for_timeout(350); t += .35; s = await self.where()
            if s.get('gone') or a.get('gone') or s['at'] != a['at'] or s['point'] != a['point'] or abs(s['vis'] - a['vis']) > 2: return False, s, t
        return True, a, t

    async def to_end(self):
        """tap Next until the part's last stop (every line finished); returns the state there"""
        last = await self.where()
        for _ in range(12):
            await self.tap('#nn', 450); s = await self.where()
            if s.get('gone') or s['at'] != last['at']: return last          # it moved on: `last` was the end
            if abs(s['vis'] - last['vis']) <= 2 and s['point'] == last['point']: return s
            last = s
        return last


def pt(s): return s['rows'] - 1 if s['point'] == 'end' else s['point']


def waits(s): return not s.get('gone') and not s['watch'] and s['fill'] <= .01


async def ctx_page(pw):
    b = await pw.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    ctx = await b.new_context(viewport={'width': 375, 'height': 676}, device_scale_factor=1, has_touch=True, is_mobile=True)
    await ctx.add_init_script("try{ if(!sessionStorage.getItem('t9')){ sessionStorage.setItem('t9','1'); localStorage.setItem('gmey-skin','pro'); } }catch(e){}")
    pg = await ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200])); return b, pg, errs


async def welcome(pw):
    print('\n== The Welcome =='); b, pg, errs = await ctx_page(pw); t = T(pg, 'wel'); f = await t.open('intro')
    names = await f.evaluate("PRES.titles?PRES.titles():[]"); ix = {n: i for i, n in enumerate(names)}; W, U, H = ix.get('Welcome', 0), ix.get('Using this guide', 1), ix.get('How can we help?')
    await t.card(); await t.tap('#nn'); l1 = await t.where(); await t.tap('#nn'); l2 = await t.where()
    await t.tap('#nb'); bk = await t.where(); q, s, _ = await t.quiet(7)
    ok(bk['at'] == W and bk['point'] == l1['point'] and abs(bk['vis'] - l1['vis']) <= 3 and pt(l2) == pt(l1) + 1, 'rule 2: Back from the second line shows the first line, finished', (lab(l1), lab(l2), lab(bk)))
    ok(q and waits(s), 'rule 3: then the guide waits: no line types again in 7 seconds, no Pause, no countdown', (q, lab(s), s.get('watch'), s.get('fill')))
    await t.tap('#nn'); a = await t.where(); await pg.wait_for_timeout(1200); c = await t.where()
    ok(abs(a['vis'] - l2['vis']) <= 3 and c['watch'], 'Next after Back shows the next line and the guide plays on (Pause is back)', (lab(a), c.get('watch')))
    end = await t.to_end(); await t.tap('#nb'); bk = await t.where(); q, s, _ = await t.quiet(7)
    ok(not bk.get('gone') and bk['at'] == W and pt(bk) == pt(end) - 1 and abs(bk['vis'] - end['vis']) > 5, 'Back on the finished screen goes to the line before the last (it is never a press that shows nothing)', (lab(end), lab(bk)))
    ok(q and waits(s), 'rule 3: and the guide waits there (7 seconds)', (q, lab(s)))
    # going forward by itself is as it was: a finished screen moves on
    end = await t.to_end(); moved = False
    for _ in range(40):
        await pg.wait_for_timeout(300); s = await t.where()
        if s.get('gone') or s['at'] != W: moved = True; break
    ok(moved, 'going forward, a finished screen still moves on by itself')
    # the start of the next part: Back = the Welcome, whole and waiting
    await t.card(); s0 = await t.where()
    if s0['at'] != U: await f.evaluate("p=>PRES.go(p)", U); await t.card()
    await t.tap('#nn'); u1 = await t.where(); await t.tap('#nb', 900); await t.card(); bk = await t.where(); q, s, _ = await t.quiet(7)
    ok(not bk.get('gone') and bk['at'] == W and abs(bk['vis'] - end['vis']) <= 3, "rule 2: Back from the next part's first line shows the Welcome whole (not from its start)", (lab(u1), lab(bk), lab(end)))
    ok(q and waits(s), 'rule 3: and the guide waits there (7 seconds)', (q, lab(s)))
    await t.tap('#nn', 300); s = await t.where(); ok(not s.get('gone') and s['at'] in ('title', U), 'Next from there starts the next part', lab(s) if not s.get('gone') else s)
    await t.tap('#nb', 900); await t.card(); bk = await t.where(); q, s, _ = await t.quiet(5)
    ok(not bk.get('gone') and bk['at'] == W and q and waits(s), "Back during the next part's title goes to the Welcome whole, waiting", lab(bk))
    # the question: Back = the part before, whole and waiting
    if H is not None:
        await f.evaluate("p=>PRES.go(p)", H); await t.card(); await pg.wait_for_timeout(500); h = await t.where(); await t.tap('#nb', 900); await t.card(); bk = await t.where(); q, s, _ = await t.quiet(7)
        ok(h['asking'] and not bk.get('gone') and bk['at'] == H - 1 and (bk['point'] == 'end' or bk['point'] >= bk['rows'] - 1), 'rule 2: Back from How can we help? shows the part before, whole', (lab(h), lab(bk)))
        ok(q and waits(s), 'rule 3: and the guide waits there (7 seconds)', (q, lab(s)))
    # A handy tip (a side step): Back = the Welcome, whole and waiting
    f = await t.open('intro'); await t.card(); await t.to_end(); wend = await t.where()
    has = await f.evaluate("()=>{const b=document.querySelector('.scr.on button.exb'); return !!b&&getComputedStyle(b).visibility!=='hidden'}")
    if has:
        await t.tap('.scr.on button.exb', 900); await t.card(); await pg.wait_for_timeout(600); tip = await t.where(); await t.tap('#nb', 900); await t.card(); bk = await t.where(); q, s, _ = await t.quiet(7)
        ok(tip['side'] and not tip['nnv'], 'A handy tip (from See examples) has Back only', (tip.get('side'), tip.get('nnv')))
        ok(not bk.get('gone') and bk['at'] == W and abs(bk['vis'] - wend['vis']) <= 3, 'Back from the tip shows the Welcome whole', (lab(bk), lab(wend)))
        ok(q and waits(s), 'rule 3: and the guide waits there (it used to move on to Using this guide)', (q, lab(s)))
        await t.tap('#nn', 500); s = await t.where(); ok(not s.get('gone') and s['at'] in ('title', U), 'Next from there goes on to Using this guide', lab(s) if not s.get('gone') else s)
    else: ok(False, 'See examples is on the Welcome')
    # leaving
    f = await t.open('intro'); await t.card(); await t.tap('#nn'); await t.tap('#nb', 900); g = await pg.evaluate(G)
    ok('wel' not in g['ov'].split(','), 'Back from the first line of the Welcome leaves, to the page you came from (%s)' % g['page'])
    ok(not errs, 'no script errors', errs[:2]); await b.close()


async def team(pw):
    print('\n== Find your team =='); b, pg, errs = await ctx_page(pw); t = T(pg, 'hvt'); f = await t.open('s5-hv')
    await t.card(); await t.tap('#nn'); l1 = await t.where(); await t.tap('#nn'); l2 = await t.where(); await t.tap('#nb'); bk = await t.where(); q, s, _ = await t.quiet(7)
    ok(bk['at'] == 'pts' and bk['point'] == l1['point'] and abs(bk['vis'] - l1['vis']) <= 3 and pt(l2) == pt(l1) + 1, 'rule 2: Back from the second line shows the first line, finished', (lab(l1), lab(l2), lab(bk)))
    ok(q and waits(s), 'rule 3: then the guide waits: no line types again in 7 seconds, no Pause, no countdown', (q, lab(s), s.get('watch'), s.get('fill')))
    end = await t.to_end()
    # on to the area question, and Back from it
    for _ in range(40):
        s = await t.where()
        if s.get('gone') or s['at'] not in ('pts',): break
        await pg.wait_for_timeout(300)
    await t.card(); area = await t.where(); ok(area.get('at') == 'area', 'going forward, the finished first part moves on to Your area by itself', lab(area) if not area.get('gone') else area)
    await pg.wait_for_timeout(700); await t.tap('#nb', 900); await t.card(); bk = await t.where(); q, s, _ = await t.quiet(7)
    ok(not bk.get('gone') and bk['at'] == 'pts' and abs(bk['vis'] - end['vis']) <= 3, 'rule 2: Back from Your area shows the first part whole (not from its start)', (lab(bk), lab(end)))
    ok(q and waits(s), 'rule 3: and the guide waits there (7 seconds)', (q, lab(s)))
    await t.tap('#nb'); bk2 = await t.where(); ok(not bk2.get('gone') and bk2['at'] == 'pts' and pt(bk2) == pt(end) - 1 and abs(bk2['vis'] - end['vis']) > 5, 'Back again goes to the line before the last', lab(bk2) if not bk2.get('gone') else bk2)
    await t.to_end(); await t.tap('#nn', 400); await t.card(); a = await t.where(); ok(a.get('at') == 'area', 'Next from the whole first part goes to Your area', a.get('at'))
    # nothing chosen: Next asks for a choice; then area, team, card, and Back through them
    await pg.wait_for_timeout(700); await t.tap('#nn', 500); s = await t.where(); nq = await f.evaluate("!!document.querySelector('.scr.on.nq')")
    ok(s.get('at') == 'area' and nq, 'Your area with nothing chosen: Next stays and asks for a choice')
    await t.tap('.scr.on .op', 900); await t.card(); tm = await t.where(); ok(str(tm.get('at', '')).startswith('team-'), 'choosing an area goes to Your team', tm.get('at'))
    await pg.wait_for_timeout(700); await t.tap('.scr.on .op', 900); await t.card(); cd = await t.where(); ok(cd.get('at') == 'card', 'choosing a team goes to its card', cd.get('at'))
    await pg.wait_for_timeout(900); await t.tap('#nb', 900); await t.card(); s = await t.where(); q, s2, _ = await t.quiet(4); ok(s.get('at') == tm.get('at') and q, 'Back from the card goes to Your team, which waits', s.get('at'))
    await t.tap('#nn', 900); await t.card(); s = await t.where(); ok(s.get('at') == 'card', 'Next there (a team is chosen) goes to the card again', s.get('at'))
    await pg.wait_for_timeout(600); await t.tap('#nb', 900); await t.card(); await t.tap('#nb', 900); await t.card(); s = await t.where(); q, s2, _ = await t.quiet(4); ok(s.get('at') == 'area' and q, 'Back twice from the card goes to Your area, which waits', s.get('at'))
    await t.tap('#nb', 900); await t.card(); s = await t.where(); q, s2, _ = await t.quiet(5); ok(s.get('at') == 'pts' and q and waits(s2), 'and Back again to the first part, whole and waiting', s.get('at'))
    # the card: Done leaves
    await t.tap('#nn', 500); await t.card(); await pg.wait_for_timeout(600); await t.tap('#nn', 900); await t.card(); await pg.wait_for_timeout(500); await t.tap('#nn', 900); await t.card(); cd = await t.where()
    if cd.get('at') == 'card':
        await pg.wait_for_timeout(800); lbl = cd['nn']; await t.tap('#nn', 1200); g = await pg.evaluate(G); ok('hvt' not in g['ov'].split(','), 'the card: %s leaves, to %s' % (lbl, g['page']))
    else: ok(False, 'Next, Next, Next reaches the card again', cd.get('at'))
    f = await t.open('s5-hv'); await t.card(); await t.tap('#nn'); await t.tap('#nb', 900); g = await pg.evaluate(G)
    ok('hvt' not in g['ov'].split(','), 'Back from the first line leaves, to the page you came from (%s)' % g['page'])
    ok(not errs, 'no script errors', errs[:2]); await b.close()


async def appsupport(pw):
    print('\n== GM Early Years App Support =='); b, pg, errs = await ctx_page(pw); t = T(pg, 'gmd')
    for frm in ('s5', 's4-set'):
        f = await t.open('s5-gmdp', frm); await t.card(); await pg.wait_for_timeout(600); s = await t.where()
        ok(s['asking'] and not s['nnv'] and s['nnw'] >= 44 and s['nbv'], 'opened from %s: the menu has Back only (the place of Next is kept, empty)' % frm, (s.get('nnv'), s.get('nnw'), s.get('nbv')))
        await t.tap('#nb', 1000); g = await pg.evaluate(G); ok(g['page'] == frm and 'gmd' not in g['ov'].split(','), 'and Back goes to %s' % frm, g)
    f = await t.open('s5-gmdp', 's5'); await t.card(); await pg.wait_for_timeout(600); n = await f.evaluate("document.querySelectorAll('.scr.on .hc').length"); bad = []; ans = 0
    for i in range(n):
        s0 = await t.where(); await f.evaluate("i=>document.querySelectorAll('.scr.on .hc')[i].click()", i); await pg.wait_for_timeout(1100); await t.card(); await pg.wait_for_timeout(400); s = await t.where()
        if s.get('gone'): f = await t.open('s5-gmdp', 's5'); await t.card(); await pg.wait_for_timeout(500); continue      # a card that opens a page of the guide
        if s['answering']:
            ans += 1
            if s['nn'] != 'Done' or not s['nnv']: bad.append('card %d: its answer does not show Done' % (i + 1))
        elif s['asking'] and s['nnv']: bad.append('card %d: its second menu shows Next' % (i + 1))
        await t.tap('#nb', 1000); await t.card(); await pg.wait_for_timeout(300); r = await t.where()
        if r.get('gone') or not r['asking'] or json.dumps(r['q']) != json.dumps(s0['q']): bad.append('card %d: Back did not return to the menu (%s)' % (i + 1, lab(r)))
    ok(not bad and n > 0, 'each of its %d choices: Back returns to the menu; an answer shows Done; a second menu has Back only' % n, bad[:3])
    if ans:
        await f.evaluate("()=>{const c=[...document.querySelectorAll('.scr.on .hc')]; c[0].click()}"); await pg.wait_for_timeout(1100); await t.card(); await pg.wait_for_timeout(400); s = await t.where()
        if not s.get('gone') and s['answering']: await t.tap('#nn', 1200); g = await pg.evaluate(G); ok('gmd' not in g['ov'].split(',') and g['page'] == 's5', 'Done on an answer goes back to Support Contacts', g)
    ok(not errs, 'no script errors', errs[:2]); await b.close()


async def nhssupport(pw):
    print('\n== NHS login Support =='); b, pg, errs = await ctx_page(pw); t = T(pg, 'nls'); f = await t.open('s5-2', 's5'); await t.card(); await pg.wait_for_timeout(600); s = await t.where()
    ok(s['answering'] and s['nnv'] and s['nn'] == 'Done' and s['nbv'], 'it shows its answer at once, with Back and Done', (s.get('answering'), s.get('nn')))
    await t.tap('#nb', 1000); g = await pg.evaluate(G); ok(g['page'] == 's5' and 'nls' not in g['ov'].split(','), 'Back goes to Support Contacts', g)
    f = await t.open('s5-2', 's5'); await t.card(); await pg.wait_for_timeout(600); await t.tap('#nn', 1000); g = await pg.evaluate(G); ok(g['page'] == 's5' and 'nls' not in g['ov'].split(','), 'Done goes to Support Contacts', g)
    ok(not errs, 'no script errors', errs[:2]); await b.close()


async def trouble(pw):
    print("\n== The Sign-in troubleshooter's first screen =="); b, pg, errs = await ctx_page(pw); t = T(pg, 'sig'); f = await t.open('signin', 's4'); await t.card(); await pg.wait_for_timeout(600); s = await t.where()
    ok(s['asking'] and s['nnv'] and s['nbv'], 'it has Back and Next (Next follows the stage marked Start here)', (s.get('nnv'), s.get('nn')))
    await t.tap('#nb', 1000); g = await pg.evaluate(G); ok(g['page'] == 's4' and 'sig' not in g['ov'].split(','), 'Back goes to Troubleshooting', g)
    ok(not errs, 'no script errors', errs[:2]); await b.close()


async def pages(pw):
    print('\n== Fixed pages: Next, then Back =='); b, pg, errs = await ctx_page(pw)
    await pg.goto(URL + '#cover'); await pg.wait_for_timeout(600); ids = await pg.evaluate("[...document.querySelectorAll('.stage>.screen')].map(s=>s.id).filter(Boolean)")
    bad, n, menus, done = [], 0, [], 0
    for pid in ids:
        if pid in ('cover',): continue
        await pg.goto(URL + '#contents'); await pg.wait_for_timeout(350); await pg.evaluate("h=>{location.hash='#'+h}", pid); await pg.wait_for_timeout(650); g = await pg.evaluate(G)
        if g['page'] != pid or g['ov']: continue                       # a page that opens a presentation, or one that sends you elsewhere
        nx = await pg.evaluate("()=>{const a=document.querySelector('.stage>.screen.on nav.bnav .nav-next'); if(!a) return null; const c=getComputedStyle(a); return {show:c.visibility!=='hidden'&&c.display!=='none'&&!a.classList.contains('off')&&a.getBoundingClientRect().width>0, t:(a.textContent||'').replace(/\\s+/g,' ').trim()}}")
        if not nx or not nx['show']: menus.append(pid); continue
        n += 1; await pg.click('.stage>.screen.on nav.bnav .nav-next'); await pg.wait_for_timeout(900); g2 = await pg.evaluate(G)
        if g2['page'] == pid and not g2['ov']: bad.append('%s: Next does nothing' % pid); continue
        if nx['t'].startswith('Done'):                                 # a help page: Done goes back to where you came from
            done += 1
            if g2['page'] != 'contents' or g2['ov']: bad.append('%s: Done went to %s, not back to where you came from' % (pid, g2['page']))
            continue
        if g2['ov']:                                                   # the next page is a presentation: Back on its first screen
            ov = g2['ov'].split(',')[0]; t = T(pg, ov)
            try: await t.frame(); await pg.wait_for_timeout(700); await t.f.click('#nb'); await pg.wait_for_timeout(1100)
            except Exception as e: bad.append('%s: Next opened %s, whose Back could not be tapped' % (pid, ov)); continue
        else:
            await pg.wait_for_timeout(250); await pg.click('.stage>.screen.on nav.bnav .nav-back'); await pg.wait_for_timeout(900)
        g3 = await pg.evaluate(G)
        if g3['page'] != pid or g3['ov']: bad.append('%s: Next went to %s%s, and Back from there went to %s%s' % (pid, g2['page'], ' (' + g2['ov'] + ')' if g2['ov'] else '', g3['page'], ' (' + g3['ov'] + ')' if g3['ov'] else ''))
    ok(not bad and n > 20, 'on each of %d fixed pages with a Next or a Done: Next, then Back, returns to the page (%d); Done goes back to where you came from (%d)' % (n, n - done, done), bad[:4])
    print('       pages with Back only (menus and last pages): ' + ', '.join(menus))
    ok(not errs, 'no script errors', errs[:2]); await b.close()


async def main():
    jobs = [('wel', welcome), ('hvt', team), ('gmd', appsupport), ('nls', nhssupport), ('sig', trouble), ('pages', pages)]
    async with async_playwright() as pw:
        for name, fn in jobs:
            if WANT and name not in WANT: continue
            try: await fn(pw)
            except Exception as e: ok(False, name + ': the check itself stopped', str(e)[:300])
    print('\n%d of %d passed' % (PASS, PASS + FAIL)); sys.exit(1 if FAIL else 0)
asyncio.run(main())
