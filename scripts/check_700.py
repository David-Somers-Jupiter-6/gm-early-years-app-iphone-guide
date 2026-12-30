#!/usr/bin/env python3
"""Check of mock-up 7.00: (1) the call button on your Health Visiting team's card is the iPhone's green with our own
rounded handset; (2) in the Professional look the Welcome uses the Calm look's words, still typed and boxed: three parts,
See examples under the third line, A handy tip opened only from it, Skip the introduction.
usage: python3 scripts/check_700.py URL BEFORE_URL [quick]      (both served over http; must fail on 6.99)
quick = the fitting test at 5 sizes instead of 17. Plays the Welcome for real: about 4 minutes."""
import asyncio, sys
from playwright.async_api import async_playwright

URL, BEFORE = sys.argv[1], sys.argv[2]; QUICK = len(sys.argv) > 3
SIZES = [(375, 548), (375, 635), (375, 647), (375, 676), (375, 768), (390, 664), (390, 797), (393, 659), (393, 793), (402, 681), (402, 814),
         (414, 715), (414, 848), (430, 740), (430, 873), (440, 763), (440, 896)]
if QUICK: SIZES = [(375, 548), (375, 676), (390, 664), (414, 715), (440, 896)]
LINE3 = 'If you can, read this guide on another screen and sign in on your iPhone.'
TIP = ['If you can, read this guide on another screen.', 'For example, a family member’s phone, a computer or a printed copy.',
       'Then sign in on your own iPhone, one step at a time.', 'Only have your iPhone? That’s fine. Read each step, then do it.']
# from 7.02 the Professional Welcome's points start with their fact (PRES.lead()): the same three lines and the same tip, in new words
LINE3_702 = 'Use another screen if you can. Read this guide there, and sign in on your iPhone.'
TIP_702 = ['Use another screen. If you can, read this guide there.', 'Any screen will do. A family member’s phone, a computer or a printed copy.',
           'Sign in on your own iPhone. Follow one step at a time.', 'Only have your iPhone? That’s fine. Read each step, then do it.']
RES = []


def ok(name, cond, why=''):
    RES.append((name, bool(cond), why)); print(('PASS ' if cond else 'FAIL ') + name + ('' if cond else '   ' + str(why)[:500]), flush=True)


async def new(b, w, h, look):
    ctx = await b.new_context(viewport={'width': w, 'height': h})
    await ctx.add_init_script("try{ if(!sessionStorage.getItem('t9')){ sessionStorage.setItem('t9','1'); localStorage.setItem('gmey-skin','%s'); } }catch(e){}" % look)
    pg = await ctx.new_page(); pg.errs = []; pg.on('pageerror', lambda e: pg.errs.append(str(e))); return ctx, pg


async def frame(pg, ov='wel'):
    for _ in range(120):
        el = await pg.query_selector('#%s-ov iframe' % ov)
        if el:
            f = await el.content_frame()
            try:
                if f and await f.evaluate('typeof PRES!=="undefined"&&!!document.querySelector("#tp")'): return f
            except Exception: pass
        await pg.wait_for_timeout(100)
    return None


async def welcome(b, url, w, h, look):
    ctx, pg = await new(b, w, h, look); await pg.goto(url + '#cover'); await pg.wait_for_timeout(500)
    await pg.evaluate("location.hash='#intro'"); f = await frame(pg); await pg.wait_for_timeout(900); return ctx, pg, f

ST = """()=>{const s=document.querySelector('.scr.on'), t=document.querySelector('#pg .t'), ex=s&&s.querySelector('.exb'), sk=s&&s.querySelector('.skb'), np=document.getElementById('np');
 const txt=e=>e.getAttribute('aria-label')||e.textContent;
 return {at:PRES.at(), point:PRES.point(), asking:PRES.asking(), side:PRES.side?PRES.side():false, title:(document.querySelector('.hh .vh')||{}).textContent, bar:t?t.textContent:'',
  watch:document.getElementById('tp').classList.contains('watch'), pause:getComputedStyle(np).display!=='none'&&np.getBoundingClientRect().width>10, bars:document.querySelectorAll('#pg .bars i').length,
  lines:s?[...s.querySelectorAll('.pt .tx')].map(e=>txt(e).replace(/\\u00a0/g,' ')):[],
  rows:s?[...s.querySelectorAll('.pt')].map(li=>[li.querySelectorAll('.ty i.on').length, li.querySelectorAll('.ty i:not(.k0)').length]):[],
  boxed:s?[...s.querySelectorAll('.pt')].map(li=>{const m=[...li.querySelectorAll('mark')];return m.length>0&&m.every(x=>x.classList.contains('dk'))}):[],
  exb:ex?{vis:getComputedStyle(ex).visibility,op:+getComputedStyle(ex).opacity,h:Math.round(ex.getBoundingClientRect().height),t:ex.textContent.trim()}:null,
  skb:sk?{op:+getComputedStyle(sk.parentElement).opacity,h:Math.round(sk.getBoundingClientRect().height),t:sk.querySelector('b').textContent.trim(),pe:getComputedStyle(sk.parentElement).pointerEvents}:null}}"""


async def until(pg, f, cond, ms=30000):
    s = None
    for _ in range(int(ms / 60)):
        s = await f.evaluate(ST)
        if cond(s): return s
        await pg.wait_for_timeout(60)
    return None


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()

        # ================================================================ 1. the call button
        CARD = """()=>{const c=document.querySelector('.tile.call .ci'), s=c.querySelector('svg'), pa=s.querySelector('path'), t=document.querySelector('.tile.call');
         const R=e=>{const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height].map(v=>Math.round(v*100)/100)};
         return {bg:getComputedStyle(c).backgroundColor, ci:R(c), svg:R(s).slice(2), tile:R(t), maps:R(document.querySelector('.tile.maps')), nn:R(document.getElementById('nn')), hd:R(document.querySelector('.hd')),
          d:pa.getAttribute('d'), tf:pa.getAttribute('transform'), n:s.querySelectorAll('path').length, fill:getComputedStyle(pa).fill, href:t.getAttribute('href'), k:getComputedStyle(document.querySelector('.tile.call .k')).color}}"""
        async def card(url, w, h):
            ctx, pg = await new(b, w, h, 'pro'); await pg.goto(url + '#s5-hv'); await pg.wait_for_timeout(2000)
            hv = [x for x in pg.frames if x.url == 'about:srcdoc' and 'Health Visiting' in (await x.evaluate('document.title'))][0]
            await hv.evaluate("PRES.ctx('support')"); await hv.evaluate("PRES.show('card','Stockport',2)"); await pg.wait_for_timeout(1600)
            m = await hv.evaluate(CARD); e = list(pg.errs); await ctx.close(); return m, e
        for w, h in ((375, 676), (375, 548), (414, 715), (440, 896)):
            m, e = await card(URL, w, h); m0, _ = await card(BEFORE, w, h); sz = '%dx%d' % (w, h)
            ok('%s the call sign is the iPhone\'s green (R52 G199 B89)' % sz, m['bg'] == 'rgb(52, 199, 89)', m['bg'])
            ok('%s its handset is our own drawing (one rounded path, turned 45 degrees), white' % sz,
               m['n'] == 1 and m['d'].startswith('M1.6 8.7a2.3 2.3') and m['tf'] == 'rotate(45 12 12)' and m['fill'] == 'rgb(255, 255, 255)', [m['d'][:30], m['tf'], m['fill']])
            ok('%s the sign is 46 px and nothing on the card has moved (sign, tile, Maps tile, title, Done)' % sz,
               m['ci'][2:] == [46, 46] and all(m[k] == m0[k] for k in ('ci', 'tile', 'maps', 'nn', 'hd')), [m['ci'], m0['ci'], m['tile'], m0['tile']])
            ok('%s it still calls the team; "Tap to call" keeps its darker green' % sz, m['href'].startswith('tel:') and m['href'] == m0['href'] and m['k'] == m0['k'] and not e, [m['href'], m['k'], e])

        # ================================================================ 2. the Welcome in Professional
        ctx, pg, f = await welcome(b, URL, 375, 676, 'pro')
        await f.evaluate('PRES.go(0)')
        s = await until(pg, f, lambda s: s['at'] == 0 and s['rows'] and 5 < s['rows'][0][0] < s['rows'][0][1])
        ok('Professional: the Welcome has three parts, not four (Part 1 of 3, three bars)', bool(s) and s['bars'] == 3 and s['bar'] == 'Part 1 of 3Welcome', s and [s['bars'], s['bar']])
        LEAD = await f.evaluate("!!(PRES.lead&&PRES.lead())")
        ok('it has three lines, and the third is %s line about another screen' % ('the fact-first' if LEAD else 'Calm\'s'), bool(s) and len(s['lines']) == 3 and s['lines'][2] == (LINE3_702 if LEAD else LINE3), s and s['lines'])
        if not (s and s['bars'] == 3 and len(s['lines']) == 3):
            print('\nstopping: this page is not the 7.00 design'); await b.close()
            print('\n%d of %d passed' % (len([r for r in RES if r[1]]), len(RES))); sys.exit(1)
        ok('the words are still typed: line 1 is part written, lines 2 and 3 not yet begun, nothing boxed yet', s['rows'][1][0] == 0 and s['rows'][2][0] == 0 and not any(s['boxed']), [s['rows'], s['boxed']])
        ok('Skip the introduction is there from the start (44 px or more), and Pause is in the middle', bool(s['skb']) and s['skb']['op'] > .99 and s['skb']['pe'] != 'none' and s['skb']['h'] >= 44
           and s['skb']['t'] == 'Skip the introduction' and s['pause'] and s['watch'], [s['skb'], s['pause']])
        ok('See examples is not there while its line has not been written', bool(s['exb']) and s['exb']['vis'] == 'hidden', s['exb'])
        s = await until(pg, f, lambda s: s['rows'][2][0] == s['rows'][2][1] and not s['boxed'][2], 20000)
        ok('  nor when the line is written but its key words are not yet boxed', bool(s) and s['exb']['vis'] == 'hidden', s and s['exb'])
        s = await until(pg, f, lambda s: s['exb'] and s['exb']['vis'] == 'visible' and s['exb']['op'] > .97, 8000)
        ok('See examples comes once the third line is written and boxed (44 px tall)', bool(s) and all(s['boxed']) and s['exb']['h'] >= 44 and s['exb']['t'] == 'See examples' and s['at'] == 0, s and [s['boxed'], s['exb']])
        seen = []
        for _ in range(260):
            s = await f.evaluate(ST); seen.append((s['at'], s['title']))
            if s['at'] == 1: break
            await pg.wait_for_timeout(60)
        ok('left alone, the Welcome goes on to Using this guide by itself: A handy tip is never shown', seen[-1][0] == 1 and not any(t == 'A handy tip' for _, t in seen), seen[-3:])
        s = await f.evaluate(ST); ok('Using this guide is Part 2 of 3', s['bar'] == 'Part 2 of 3Using this guide', s['bar'])

        # ---- See examples opens A handy tip, typed
        await f.evaluate('PRES.go(0)'); await until(pg, f, lambda s: s['at'] == 0 and s['exb'] and s['exb']['vis'] == 'visible' and s['exb']['op'] > .97, 25000)
        await f.click('.scr.on .exb')
        s = await until(pg, f, lambda s: s['side'] and s['at'] != 'title' and s['rows'] and 4 < s['rows'][0][0] < s['rows'][0][1], 8000)
        ok('See examples opens A handy tip, and it is typed like every Professional screen, with Pause', bool(s) and s['title'] == 'A handy tip' and s['pause'] and s['watch'] and s['rows'][1][0] == 0, s and [s['title'], s['rows'], s['pause']])
        ok('it has the tip\'s four lines and still counts as Part 1 of 3', bool(s) and s['lines'] == (TIP_702 if LEAD else TIP) and s['bar'] == 'Part 1 of 3A handy tip' and s['bars'] == 3, s and [s['lines'], s['bar']])
        SD = await f.evaluate("document.documentElement.classList.contains('sd7')")     # from 7.04 the tip is a side step: Back only (scripts/check_tip_back_only_704.py tests it in full)
        if SD:
            nv = await f.evaluate("getComputedStyle(document.getElementById('nn')).visibility")
            ok('from 7.04: the tip has no Next (a side step: Back only)', nv == 'hidden' and s['side'], nv)
        else:
            await f.click('#nn'); await pg.wait_for_timeout(350); s = await f.evaluate(ST)
            ok('Next on it: its first line whole (it stays on the tip)', s['side'] and s['rows'][0][0] == s['rows'][0][1] and s['title'] == 'A handy tip', [s['side'], s['rows']])
            await f.click('#nn'); await pg.wait_for_timeout(350); await f.click('#nb'); await pg.wait_for_timeout(350); s = await f.evaluate(ST)
            ok('Next, then Back: the line before (still on the tip)', s['side'] and s['title'] == 'A handy tip', [s['side'], s['title'], s['rows']])
        await f.evaluate('PRES.go(0)'); await until(pg, f, lambda s: s['at'] == 0 and s['exb'] and s['exb']['vis'] == 'visible' and s['exb']['op'] > .97, 25000)
        await f.click('.scr.on .exb'); await until(pg, f, lambda s: s['side'] and s['at'] != 'title' and s['rows'] and 2 < s['rows'][0][0], 8000)
        await f.click('#nb'); s = await until(pg, f, lambda s: s['at'] == 0 and not s['side'] and s['rows'] and all(a == n for a, n in s['rows']), 6000)
        ok('Back at the tip\'s first line: the Welcome again, whole, with See examples', bool(s) and len(s['rows']) == 3 and s['exb'] and s['exb']['vis'] == 'visible', s and [s['at'], s['rows'], s['exb']])
        await f.click('.scr.on .exb'); seen = []
        for _ in range(700 if not SD else 420):
            s = await f.evaluate(ST); seen.append(s['at'])
            if s['at'] == 1: break
            await pg.wait_for_timeout(60)
        if SD: ok('from 7.04: left alone, the tip is written to its end and then waits there', s['side'] and all(a == n for a, n in s['rows']) and 1 not in seen, [seen[-3:], s['rows']])
        else: ok('left alone, the tip is written to its end and then goes on to Using this guide by itself', seen[-1] == 1 and 3 in seen, seen[-3:])

        # ---- Skip the introduction
        await f.evaluate('PRES.go(0)'); await until(pg, f, lambda s: s['at'] == 0 and s['skb'], 8000); await pg.wait_for_timeout(400)
        await f.click('.scr.on .skb'); s = await until(pg, f, lambda s: s['asking'] and s['at'] == 2, 6000)
        ok('Skip the introduction goes straight to How can we help? (Part 3 of 3)', bool(s) and s['title'] == 'How can we help?' and s['bar'] == 'Part 3 of 3How can we help?', s and [s['title'], s['bar']])
        await f.click('#nb'); s = await until(pg, f, lambda s: s['at'] == 1 and s['title'] == 'Using this guide', 6000)
        ok('Back from How can we help? is Using this guide', bool(s), s)
        ok('no script errors', not pg.errs, pg.errs); await ctx.close()

        # ================================================================ 3. it fits, at every size
        FIT = """()=>{const st=document.getElementById('st'), H=st.clientHeight, o=[];
          document.querySelectorAll('#st .scr').forEach((s,i)=>{const v=s.style.visibility; s.style.visibility='visible'; const r=s.querySelector('.in').getBoundingClientRect();
            const ex=s.querySelector('.exb'), sk=s.querySelector('.skb');
            o.push({i:i,over:Math.round((r.height-(H-parseFloat(s.style.top)-12))*10)/10,ex:ex?Math.round(ex.getBoundingClientRect().height):null,sk:sk?Math.round(sk.getBoundingClientRect().height):null}); s.style.visibility=v});
          return {fs:parseFloat(getComputedStyle(document.getElementById('hvp')).getPropertyValue('--fs')), parts:o, sw:document.documentElement.scrollWidth-innerWidth}}"""
        bad = []; small = []
        for w, h in SIZES:
            ctx, pg, f = await welcome(b, URL, w, h, 'pro'); m = await f.evaluate(FIT); await ctx.close()
            if any(q['over'] > 0 for q in m['parts']) or m['sw'] > 0 or m['fs'] < 17 or any((q['ex'] or 44) < 44 or (q['sk'] or 44) < 44 for q in m['parts']): bad.append((w, h, m))
            if m['fs'] < 21: small.append('%dx%d %g px' % (w, h, m['fs']))
        ok('every screen of the Welcome fits one screen at %d iPhone sizes: no sideways scroll, words 17 px or more, both buttons 44 px or more' % len(SIZES), not bad, bad[:2])
        print('     words smaller than 21 px:', small or 'nowhere')

        # ================================================================ 4. Calm and Dark cinema
        ctx, pg, f = await welcome(b, URL, 375, 676, 'calm'); await f.evaluate('PRES.go(0)')
        s = await until(pg, f, lambda s: s['at'] == 0 and s['rows'] and s['rows'][0][0] > 0, 6000)
        whole = await f.evaluate("[...document.querySelectorAll('.scr.on .pt.sh .ty i:not(.k0)')].every(x=>getComputedStyle(x).opacity==='1')")      # Calm shows every letter by its style, whatever the script has reached
        ok('Calm is as it was: three parts, each line whole at once', bool(s) and s['bars'] == 3 and whole and len(s['lines']) == 3, s and [s['bars'], whole])
        await until(pg, f, lambda s: s['exb'] and s['exb']['vis'] == 'visible', 20000); await f.click('.scr.on .exb'); await pg.wait_for_timeout(1500); s = await f.evaluate(ST)
        ok('  and its tip shows whole and waits, with no Pause', s['side'] and all(a == n for a, n in s['rows']) and not s['watch'], [s['side'], s['rows'], s['watch']])
        ok('no script errors in Calm', not pg.errs, pg.errs); await ctx.close()
        ctx, pg, f = await welcome(b, URL, 375, 676, 'dark'); await f.evaluate('PRES.go(0)')
        s = await until(pg, f, lambda s: s['at'] == 0 and s['rows'] and s['rows'][0][0] > 0, 6000)
        ok('Dark cinema is as it was: four parts, two lines, no See examples or Skip', bool(s) and s['bars'] == 4 and s['bar'] == 'Part 1 of 4Welcome' and len(s['lines']) == 2 and not s['exb'] and not s['skb'], s and [s['bars'], s['bar'], len(s['lines'])])
        await pg.evaluate("window.gmSetSkin('pro')"); await pg.wait_for_timeout(600); await pg.evaluate("location.hash='#cover'"); await pg.wait_for_timeout(500)
        await pg.evaluate("location.hash='#intro'"); f = await frame(pg); await pg.wait_for_timeout(1200); await f.evaluate('PRES.go(0)')
        s = await until(pg, f, lambda s: s['at'] == 0 and s['rows'] and s['rows'][0][0] > 0, 6000)
        ok('changing the look from Dark cinema to Professional gives the Welcome its three parts at once (no reload of the guide)', bool(s) and s['bars'] == 3 and len(s['lines']) == 3, s and [s['bars'], len(s['lines'])])
        ok('no script errors in Dark cinema', not pg.errs, pg.errs); await ctx.close()
        await b.close()
    bad = [r for r in RES if not r[1]]
    print('\n%d of %d passed' % (len(RES) - len(bad), len(RES))); sys.exit(1 if bad else 0)

asyncio.run(main())
