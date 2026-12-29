#!/usr/bin/env python3
"""Check of mock-up 6.93: the Calm look (Settings > Look) and its Welcome.
usage: python3 scripts/check_calm_693.py URL [quick]      (URL = the page, served over http; must fail on 6.92)
quick = the fitting tests at 5 sizes instead of 17, and no waiting for the Welcome to play through by itself."""
import asyncio, sys
from playwright.async_api import async_playwright

URL = sys.argv[1]; QUICK = len(sys.argv) > 2
SIZES = [(375, 548), (375, 647), (375, 635), (375, 768), (390, 664), (390, 797), (393, 659), (393, 793), (402, 681), (402, 814),
         (414, 715), (414, 848), (430, 740), (430, 873), (440, 763), (440, 896), (375, 676)]
if QUICK: SIZES = [(375, 548), (375, 676), (390, 664), (414, 715), (440, 896)]
FLAT = 'rgb(238, 245, 250)'
RES = []


def ok(name, cond, why=''):
    RES.append((name, bool(cond), why)); print(('PASS ' if cond else 'FAIL ') + name + ('' if cond else '   ' + str(why)[:300]), flush=True)


async def new(b, w, h, look, reduce=False, scheme='light'):
    ctx = await b.new_context(viewport={'width': w, 'height': h}, reduced_motion='reduce' if reduce else 'no-preference', color_scheme=scheme)
    await ctx.add_init_script("try{ if(!sessionStorage.getItem('t9')){ sessionStorage.setItem('t9','1'); %s } }catch(e){}" %
                              ("localStorage.setItem('gmey-skin','%s');" % look if look else "localStorage.removeItem('gmey-skin');"))
    pg = await ctx.new_page(); pg.errs = []; pg.on('pageerror', lambda e: pg.errs.append(str(e))); return ctx, pg


async def frame(pg, ov='wel'):
    for _ in range(100):
        el = await pg.query_selector('#%s-ov iframe' % ov)
        if el:
            f = await el.content_frame()
            try:
                if f and await f.evaluate('typeof PRES!=="undefined"&&!!document.querySelector("#tp")'): return f
            except Exception: pass
        await pg.wait_for_timeout(100)
    return None


async def go(pg, h, wait=900):
    await pg.evaluate('h=>{location.hash=h}', '#' + h); await pg.wait_for_timeout(wait)


STATE = """()=>{const s=document.querySelector('.scr.on'), R=document.documentElement;
 const t=document.querySelector('#pg .t'); const b=t&&t.querySelector('b');
 return {calm:PRES.calm?PRES.calm():false, side:PRES.side?PRES.side():false, at:PRES.at(), part:PRES.part(), asking:PRES.asking(),
  title:(document.querySelector('.hh .vh')||{}).textContent, bar:b?b.textContent:'', name:t?t.textContent.replace(b?b.textContent:'',''):'',
  bars:document.querySelectorAll('#pg .bars i').length, watch:document.getElementById('tp').classList.contains('watch'),
  rows:s?[...s.querySelectorAll('.pt')].map(li=>({sh:li.classList.contains('sh'),op:+getComputedStyle(li).opacity,tf:getComputedStyle(li).transform,y:Math.round(li.getBoundingClientRect().top*10)/10})):[],
  exb:s&&s.querySelector('.exb')?getComputedStyle(s.querySelector('.exb')).visibility:null, skb:!!(s&&s.querySelector('.skb'))}}"""


async def settle(f, pg, want, t=4000):
    """wait until PRES.at() is `want` (a part number), and the change of part is over"""
    for _ in range(int(t / 100)):
        if await f.evaluate('PRES.at()') == want: return True
        await pg.wait_for_timeout(100)
    return False


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()

        # ---------------------------------------------------------------- 1. Settings: four looks; Calm is kept
        ctx, pg = await new(b, 375, 676, None); await pg.goto(URL + '#settings'); await pg.wait_for_timeout(900)
        looks = await pg.evaluate("[...document.querySelectorAll('#settings .set-o')].map(o=>[o.dataset.look,o.querySelector('.set-t').textContent,o.getAttribute('aria-checked')])")
        ok('Settings has four looks: Dark cinema, Professional, Calm, Classic pages', [x[1] for x in looks] == ['Dark cinema', 'Professional', 'Calm', 'Classic pages'], looks)
        ok('with nothing chosen the look is Professional', [x[0] for x in looks if x[2] == 'true'] == ['pro'], looks)
        if any(x[0] == 'calm' for x in looks):
            await pg.click('#settings .set-o[data-look="calm"]'); await pg.wait_for_timeout(300)
            st = await pg.evaluate("({calm:document.documentElement.hasAttribute('data-calm'),skin:document.documentElement.getAttribute('data-skin'),ls:localStorage.getItem('gmey-skin'),ck:[...document.querySelectorAll('#settings .set-o[aria-checked=true]')].map(o=>o.dataset.look)})")
            ok('choosing Calm marks the guide (Professional + data-calm), ticks Calm and keeps the choice', st == {'calm': True, 'skin': 'pro', 'ls': 'calm', 'ck': ['calm']}, st)
            await pg.reload(); await pg.wait_for_timeout(900)
            st = await pg.evaluate("({calm:document.documentElement.hasAttribute('data-calm'),ck:[...document.querySelectorAll('#settings .set-o[aria-checked=true]')].map(o=>o.dataset.look)})")
            ok('Calm is still chosen after the guide is opened again', st == {'calm': True, 'ck': ['calm']}, st)
            bg = await pg.evaluate("[getComputedStyle(document.getElementById('app')).backgroundImage,getComputedStyle(document.getElementById('app')).backgroundColor,getComputedStyle(document.body).backgroundImage,getComputedStyle(document.body).backgroundColor]")
            ok('Calm: the fixed pages have one flat background, no glow', bg == ['none', FLAT, 'none', FLAT], bg)
            await pg.click('#settings .set-o[data-look="pro"]'); await pg.wait_for_timeout(300)
            st = await pg.evaluate("({calm:document.documentElement.hasAttribute('data-calm'),skin:document.documentElement.getAttribute('data-skin'),ls:localStorage.getItem('gmey-skin'),img:getComputedStyle(document.getElementById('app')).backgroundImage.slice(0,15)})")
            ok('choosing Professional again clears Calm (and its glow is back)', st == {'calm': False, 'skin': 'pro', 'ls': 'pro', 'img': 'radial-gradient'}, st)
        else:
            for n in ('choosing Calm marks the guide', 'Calm is still chosen after the guide is opened again', 'Calm: the fixed pages have one flat background', 'choosing Professional again clears Calm'): ok(n, False, 'no Calm look')
        ok('no script errors on Settings', not pg.errs, pg.errs); await ctx.close()

        ctx, pg = await new(b, 375, 676, 'calm', scheme='dark'); await pg.goto(URL + '#contents'); await pg.wait_for_timeout(900)
        bg = await pg.evaluate("[getComputedStyle(document.getElementById('app')).backgroundImage,getComputedStyle(document.getElementById('app')).backgroundColor]")
        ok('Calm in Dark Mode: the fixed pages are one flat dark colour', bg[0] == 'none' and bg[1] not in (FLAT, 'rgba(0, 0, 0, 0)') and sum(int(x) for x in bg[1][4:-1].split(',')) < 160, bg); await ctx.close()

        # ---------------------------------------------------------------- 2. fitting: Settings with four looks, and Calm's first screen, on every iPhone size
        bad_set, bad_wel, sizes_fs = [], [], {}
        for (w, h) in SIZES:
            ctx, pg = await new(b, w, h, 'calm'); await pg.goto(URL + '#settings'); await pg.wait_for_timeout(700)
            r = await pg.evaluate("""()=>{const s=document.getElementById('settings'),sc=s.querySelector('.scroll'),nav=s.querySelector('nav.bnav').getBoundingClientRect().top;
              const els=[...s.querySelectorAll('.scroll *')].filter(e=>e.getClientRects().length&&getComputedStyle(e).visibility!=='hidden'&&!e.closest('.vh'));
              let low=0;for(const e of els){low=Math.max(low,e.getBoundingClientRect().bottom)}
              return {scroll:sc.scrollHeight-sc.clientHeight,low:Math.round(low-nav),opts:[...s.querySelectorAll('.set-o')].map(o=>Math.round(o.getBoundingClientRect().height)),n:s.querySelectorAll('.set-o').length,
               txt:[...s.querySelectorAll('.set-t,.set-d')].filter(e=>e.getClientRects().length).map(e=>parseFloat(getComputedStyle(e).fontSize))}}""")
            if r['n'] != 4 or r['scroll'] > 0 or r['low'] > 0 or min(r['opts']) < 44 or min(r['txt']) < 15: bad_set.append(((w, h), r))
            await go(pg, 'intro', 600); f = await frame(pg)
            if not f or not await f.evaluate('PRES.calm&&PRES.calm()'): bad_wel.append(((w, h), 'not Calm')); await ctx.close(); continue
            await pg.wait_for_timeout(500); await f.evaluate('PRES.show(0)'); await pg.wait_for_timeout(200)
            r = await f.evaluate("""()=>{const s=document.querySelector('.scr.on'),tp=document.getElementById('tp').getBoundingClientRect().top,W=innerWidth;
              const q=x=>s.querySelector(x), R=e=>e.getBoundingClientRect(), ex=q('.exb'), sk=q('.skb');
              const wide=[...s.querySelectorAll('.tx,.exb,.skb')].filter(e=>R(e).right>W-8||R(e).left<8).length;
              return {rows:s.querySelectorAll('.pt').length,fs:parseFloat(getComputedStyle(q('.tx')).fontSize),gap:Math.round(tp-R(q('.in')).bottom),wide:wide,
               ex:ex?[Math.round(R(ex).height),getComputedStyle(ex).visibility,parseFloat(getComputedStyle(ex).fontSize)]:null,
               sk:sk?[Math.round(R(sk).height),parseFloat(getComputedStyle(sk.querySelector('b')).fontSize)]:null,cls:s.className,
               name:[...s.querySelectorAll('.tx')].map(t=>{const r=document.createRange();const i=[...t.querySelectorAll('i')];const a=i.findIndex(x=>x.textContent==='G'&&x.nextElementSibling&&x.nextElementSibling.textContent==='M');
                 if(a<0)return true;const y0=Math.round(R(i[a]).top),y1=Math.round(R(i[a+17]).top);return y0===y1}).every(Boolean)}}""")
            sizes_fs[(w, h)] = r['fs']
            if (r['rows'] != 3 or r['fs'] < 17 or r['gap'] < 2 or r['wide'] or not r['ex'] or r['ex'][0] < 44 or r['ex'][1] != 'visible' or r['ex'][2] < 17
                    or not r['sk'] or r['sk'][0] < 44 or r['sk'][1] < 17 or not r['name']): bad_wel.append(((w, h), r))
            if pg.errs: bad_wel.append(((w, h), pg.errs))
            await ctx.close()
        ok('Settings fits one screen with four looks at %d iPhone sizes (nothing under the bar, every look at least 44 px tall)' % len(SIZES), not bad_set, bad_set[:3])
        ok('Calm Welcome, first screen, at %d sizes: three lines, See examples and Skip the introduction all above the bar, words 17 px or more, buttons 44 px or more, the App’s name on one line' % len(SIZES), not bad_wel, bad_wel[:3])
        print('     words on the first screen: ' + ', '.join('%dx%d %gpx' % (k[0], k[1], v) for k, v in sizes_fs.items()))

        # ---------------------------------------------------------------- 3. the Calm Welcome at David's size: what it is made of
        ctx, pg = await new(b, 375, 676, 'calm'); await pg.goto(URL + '#intro'); f = await frame(pg)
        calm = bool(f) and await f.evaluate('!!(PRES.calm&&PRES.calm())')
        ok('in Calm the Welcome opens as the Calm Welcome', calm)
        if calm:
            # as it starts: line 1 whole, earlier lines kept, nothing typed
            seen = None
            for _ in range(60):
                s = await f.evaluate(STATE)
                if s['rows'] and s['rows'][0]['sh']: seen = s; break
                await pg.wait_for_timeout(50)
            ok('it starts at Part 1 of 3, Welcome, with three bars', bool(seen) and seen['bar'] == 'Part 1 of 3' and seen['name'] == 'Welcome' and seen['bars'] == 3, seen)
            det = await f.evaluate("""()=>{const s=document.querySelector('.scr.on'),li=s.querySelector('.pt');const L=[...li.querySelectorAll('.ty i:not(.k0)')];const m=li.querySelector('mark');
              const cur=s.querySelector('.ty i.cur');const sk=s.querySelector('.skb');
              return {letters:L.length,whole:L.every(x=>getComputedStyle(x).opacity==='1'),mark:[getComputedStyle(m).backgroundImage,+getComputedStyle(m).fontWeight],
               caret:cur?getComputedStyle(cur,'::after').display:'none',bg:getComputedStyle(document.getElementById('bg')).display,body:getComputedStyle(document.body).backgroundColor,
               skip:sk?[getComputedStyle(sk.parentNode).opacity,getComputedStyle(sk.parentNode).pointerEvents]:null,ic:getComputedStyle(li.querySelector('.ic')).backgroundImage,
               icpath:[...li.querySelectorAll('.ic path')].every(x=>parseFloat(getComputedStyle(x).strokeDashoffset)===0)}}""")
            ok('a line appears whole: every letter is there at once (no typing, no caret)', det['letters'] > 20 and det['whole'] and det['caret'] == 'none', det)
            ok('bold in place of the yellow highlighter', det['mark'][0] == 'none' and det['mark'][1] >= 600, det['mark'])
            ok('one flat background: no coloured light behind the words', det['bg'] == 'none' and det['body'] == FLAT, [det['bg'], det['body']])
            ok('plain signs: one flat tint, drawn whole', det['ic'] == 'none' and det['icpath'], [det['ic'], det['icpath']])
            ok('Skip the introduction is there from the start', det['skip'] == ['1', 'auto'], det['skip'])
            ok('See examples is not shown before its line', seen['exb'] == 'hidden' and not seen['rows'][2]['sh'], seen)
            y0 = [r['y'] for r in seen['rows']]
            for _ in range(200):
                s = await f.evaluate(STATE)
                if s['rows'][1]['sh'] and s['rows'][1]['op'] > .98: break
                await pg.wait_for_timeout(100)
            ok('when the next line comes, the line before stays as it was: not dimmed, not moved', s['rows'][0]['op'] > .98 and [r['y'] for r in s['rows']] == y0 and all(r['tf'] == 'none' for r in s['rows']), s['rows'])
            for _ in range(200):
                s = await f.evaluate(STATE)
                if s['rows'][2]['sh'] and s['rows'][2]['op'] > .98: break
                await pg.wait_for_timeout(100)
            ok('See examples comes with the third line', s['exb'] == 'visible' and [r['y'] for r in s['rows']] == y0, s)
            words = await f.evaluate("[...document.querySelectorAll('.scr.on .tx')].map(t=>t.getAttribute('aria-label').replace(/\\u00A0/g,' ')).concat([document.querySelector('.scr.on .exb').textContent,document.querySelector('.scr.on .skb b').textContent,document.querySelector('.scr.on .skb small').textContent])")
            ok('the words: the third line, See examples, Skip the introduction', words[2:] == ['If you can, read this guide on another screen and sign in on your iPhone.', 'See examples', 'Skip the introduction', 'Go straight to How can we help?'], words)

            # nothing outside the body moves between parts
            n = await f.evaluate('PRES.sideIndex()'); pos = []
            for q in (0, 1, 2, n):
                await f.evaluate('PRES.show(%d)' % q); await pg.wait_for_timeout(150)
                pos.append(await f.evaluate("""()=>{const R=x=>{const r=document.querySelector(x).getBoundingClientRect();return [Math.round(r.left*2)/2,Math.round(r.top*2)/2]};
                  return {hh:R('.hh'),rg:R('.rg'),hs:R('.hs'),sep:R('.sep'),tp:R('#tp'),nb:R('#nb'),nn:R('#nn'),bx:R('#bx'),scr:R('.scr.on')[1],hsz:getComputedStyle(document.querySelector('.hh')).fontSize}}"""))
            ok('title, ring, line, bar, Back, Next and Contents are in exactly the same place on all four screens', all(x == pos[0] for x in pos), pos)
            await f.evaluate('PRES.show(0)'); await pg.wait_for_timeout(150); await f.evaluate('PRES.go(1)'); moved = []
            for _ in range(28):
                m = await f.evaluate("""()=>{const bad=[];document.querySelectorAll('.hh .L').forEach(l=>{if(getComputedStyle(l).transform!=='none')bad.push('letter')});
                  for(const x of ['.sep','#st','.hd','.rg','.hh','.hs','#tp'])if(getComputedStyle(document.querySelector(x)).transform!=='none')bad.push(x);
                  document.querySelectorAll('.scr').forEach(s=>{if(getComputedStyle(s).transform!=='none')bad.push('screen')});
                  if(parseFloat(getComputedStyle(document.querySelector('.rg-c')).strokeDashoffset)!==0)bad.push('ring');return bad}""")
                if m: moved.append(m)
                await pg.wait_for_timeout(30)
            ok('while one part changes to the next nothing slides, rolls or is drawn again (sampled 28 times)', not moved, moved[:2])
            await settle(f, pg, 1)

            # See examples
            await f.evaluate('PRES.show(0)'); await pg.wait_for_timeout(200); await f.click('.scr.on .exb'); await pg.wait_for_timeout(1200); s = await f.evaluate(STATE)
            ok('See examples opens A handy tip, whole and waiting: four lines at once, no Pause, still Part 1 of 3',
               s['side'] and s['title'] == 'A handy tip' and len(s['rows']) == 4 and all(r['sh'] and r['op'] > .98 for r in s['rows']) and not s['watch'] and s['bar'] == 'Part 1 of 3' and s['name'] == 'A handy tip', s)
            await pg.wait_for_timeout(1500 if QUICK else 9000); s2 = await f.evaluate(STATE)
            ok('the tip waits: it does not move on by itself', s2['side'] and s2['at'] == n, s2)
            await f.click('#nb'); ok('Back on the tip: the Welcome as you left it (all three lines, See examples)', await settle(f, pg, 0), await f.evaluate(STATE))
            await pg.wait_for_timeout(300); s = await f.evaluate(STATE)
            ok('  with nothing to wait for', all(r['sh'] and r['op'] > .98 for r in s['rows']) and s['exb'] == 'visible' and len(s['rows']) == 3, s)
            await f.click('.scr.on .exb'); await pg.wait_for_timeout(1200); await f.click('#nn')
            ok('Next on the tip goes on to Using this guide', await settle(f, pg, 1) and (await f.evaluate(STATE))['title'] == 'Using this guide', await f.evaluate(STATE))
            # Contents from the tip, and Back on Contents
            await f.evaluate('PRES.show(0)'); await pg.wait_for_timeout(200); await f.click('.scr.on .exb'); await pg.wait_for_timeout(1200)
            await f.click('#bx'); await pg.wait_for_timeout(900); h1 = await pg.evaluate('location.hash')
            await pg.click('#contents .bnav .nav-back'); await pg.wait_for_timeout(1500); f = await frame(pg); s = await f.evaluate(STATE)
            ok('Contents from the tip, then Back on Contents: the tip again', h1 == '#contents' and s['side'] and all(r['sh'] for r in s['rows']), [h1, s])

            # Skip the introduction
            await f.evaluate('PRES.show(0)'); await pg.wait_for_timeout(200); await f.click('.scr.on .skb'); await pg.wait_for_timeout(1300); s = await f.evaluate(STATE)
            ok('Skip the introduction goes straight to How can we help? (Part 3 of 3)', s['asking'] and s['title'] == 'How can we help?' and s['bar'] == 'Part 3 of 3' and s['bars'] == 3, s)
            await f.click('#nb'); ok('Back on How can we help? is Using this guide (never the tip)', await settle(f, pg, 1) and (await f.evaluate(STATE))['title'] == 'Using this guide', await f.evaluate(STATE))
            ok('no script errors in the Calm Welcome', not pg.errs, pg.errs)
        await ctx.close()

        # ---------------------------------------------------------------- 4. the way through, by Next and by itself
        ctx, pg = await new(b, 375, 676, 'calm'); await pg.goto(URL + '#intro'); f = await frame(pg)
        if calm:
            await pg.wait_for_timeout(1200); seen = []
            for _ in range(30):
                s = await f.evaluate(STATE)
                if not seen or seen[-1] != s['title']: seen.append(s['title'])
                if s['asking']: break
                await f.click('#nn'); await pg.wait_for_timeout(450)
            ok('Next, again and again: Welcome, Using this guide, How can we help? (the tip is never shown by itself)', seen == ['Welcome', 'Using this guide', 'How can we help?'], seen)
            # choosing a page and coming back
            await f.click('.scr.on .mnb[data-go="s3"]'); await pg.wait_for_timeout(2200); h1 = await pg.evaluate('location.hash')
            await pg.evaluate('gmBack("cover")'); await pg.wait_for_timeout(1800); f = await frame(pg); s = await f.evaluate(STATE)
            ok('choosing How to sign in, then Back: How can we help? again', h1 == '#s3' and s['asking'] and s['bar'] == 'Part 3 of 3', [h1, s])
            await go(pg, 'cover', 700); await go(pg, 'how', 1500); f = await frame(pg); s = await f.evaluate(STATE)
            ok('the page How this guide works opens at Using this guide (Part 2 of 3)', s['title'] == 'Using this guide' and s['bar'] == 'Part 2 of 3', s)
            if not QUICK:
                await go(pg, 'cover', 700); await go(pg, 'intro', 1200); f = await frame(pg); t = []
                for _ in range(520):
                    s = await f.evaluate(STATE)
                    if not t or t[-1] != s['title']: t.append(s['title'])
                    if s['asking']: break
                    await pg.wait_for_timeout(100)
                ok('left alone it plays Welcome, Using this guide, How can we help?', t == ['Welcome', 'Using this guide', 'How can we help?'], t)
        await ctx.close()

        # ---------------------------------------------------------------- 5. Reduce Motion
        ctx, pg = await new(b, 375, 676, 'calm', reduce=True); await pg.goto(URL + '#intro'); f = await frame(pg)
        if calm:
            await pg.wait_for_timeout(1200); s = await f.evaluate(STATE)
            ok('Reduce Motion: the three lines, See examples and Skip are there at once', len(s['rows']) == 3 and all(r['sh'] and r['op'] > .98 for r in s['rows']) and s['exb'] == 'visible' and s['skb'], s)
            await f.click('.scr.on .exb'); await pg.wait_for_timeout(500); s = await f.evaluate(STATE)
            ok('Reduce Motion: See examples opens the tip', s['side'] and s['title'] == 'A handy tip', s)
            await f.click('#nb'); await pg.wait_for_timeout(500); s = await f.evaluate(STATE); ok('Reduce Motion: Back returns to the Welcome', s['at'] == 0 and s['title'] == 'Welcome', s)
        await ctx.close()

        # ---------------------------------------------------------------- 6. contrast of the words on the Calm Welcome
        ctx, pg = await new(b, 375, 676, 'calm'); await pg.goto(URL + '#intro'); f = await frame(pg)
        if calm:
            await pg.wait_for_timeout(900); await f.evaluate('PRES.show(0)'); await pg.wait_for_timeout(200)
            con = await f.evaluate("""()=>{const lum=c=>{const v=c.match(/[\\d.]+/g).slice(0,3).map(x=>{x=x/255;return x<=.03928?x/12.92:Math.pow((x+.055)/1.055,2.4)});return .2126*v[0]+.7152*v[1]+.0722*v[2]};
              const cr=(a,b)=>{const x=lum(a),y=lum(b);return Math.round((Math.max(x,y)+.05)/(Math.min(x,y)+.05)*10)/10};const P='rgb(238, 245, 250)',Wt='rgb(255, 255, 255)',s=document.querySelector('.scr.on');
              const c=x=>getComputedStyle(s.querySelector(x)).color;
              return {line:cr(c('.tx'),P),bold:cr(c('.tx mark'),P),examples:cr(c('.exb'),Wt),skip:cr(c('.skb b'),Wt),skipSmall:cr(c('.skb small'),Wt),part:cr(getComputedStyle(document.querySelector('#pg .t')).color,P)}}""")
            ok('contrast of the words is 7:1 or better: ' + ', '.join('%s %s' % kv for kv in con.items()), min(con.values()) >= 7, con)
        await ctx.close()

        # ---------------------------------------------------------------- 7. the other looks are as they were
        ctx, pg = await new(b, 375, 676, 'pro'); await pg.goto(URL + '#intro'); f = await frame(pg); await pg.wait_for_timeout(700)
        s = await f.evaluate(STATE)
        det = await f.evaluate("""()=>{const s=document.querySelector('.scr.on'),li=s.querySelector('.pt');const L=[...li.querySelectorAll('.ty i:not(.k0)')];const m=li.querySelector('mark');
          return {typed:L.some(x=>getComputedStyle(x).opacity==='0'),w:+getComputedStyle(m).fontWeight,bg:getComputedStyle(document.getElementById('bg')).display,calm:document.documentElement.hasAttribute('data-calm'),
           ex:!!document.querySelector('.exb'),sk:!!document.querySelector('.skb')}}""")
        SAMEP = await f.evaluate("!!(PRES.same&&PRES.same())")      # from 7.00 the Professional look carries Calm's words (three parts, See examples, Skip), still typed
        NP_ = 3 if SAMEP else 4
        LEADP = await f.evaluate("!!(PRES.lead&&PRES.lead())")      # from 7.02 its key words are bold (700), with no highlighter, and each point starts with its fact
        ok('Professional: the Welcome is still typed, with %s and the glow (Part 1 of %d, %d bars%s)' % ('bold key words' if LEADP else 'the highlighter', NP_, NP_, '; Calm\'s words: See examples and the Skip box' if SAMEP else '; no See examples, no Skip box'),
           s['bar'] == 'Part 1 of %d' % NP_ and s['bars'] == NP_ and not s['calm'] and det == {'typed': True, 'w': 700 if LEADP else 500, 'bg': 'block', 'calm': False, 'ex': SAMEP, 'sk': SAMEP}, [s['bar'], s['bars'], det])
        seen = []
        for _ in range(40):
            s = await f.evaluate(STATE)
            if not seen or seen[-1] != s['title']: seen.append(s['title'])
            if s['asking']: break
            await f.click('#nn'); await pg.wait_for_timeout(450)
        ok('Professional: Welcome, Using this guide, %sHow can we help?' % ('' if SAMEP else 'A handy tip, '), seen == (['Welcome', 'Using this guide', 'How can we help?'] if SAMEP else ['Welcome', 'Using this guide', 'A handy tip', 'How can we help?']), seen)

        # the look changed in Settings: the Welcome is made again, and every presentation gets or loses the marker
        await go(pg, 's5-hv', 1800); hv = await frame(pg, 'hvt')
        await go(pg, 'settings', 900)
        has = await pg.evaluate("!!document.querySelector('#settings .set-o[data-look=\"calm\"]')")
        if has:
            await pg.click('#settings .set-o[data-look="calm"]'); await pg.wait_for_timeout(1500)
            m1 = await hv.evaluate("[document.documentElement.hasAttribute('data-calm'),getComputedStyle(document.getElementById('bg')).display]")
            await go(pg, 'intro', 1500); f = await frame(pg); s = await f.evaluate(STATE)
            ok('change to Calm in Settings: the Welcome is the Calm one the next time it opens, from its start', s['calm'] and s['bar'] == 'Part 1 of 3' and s['bars'] == 3 and s['title'] == 'Welcome' and s['at'] in (0, 'title'), s)
            vis = await pg.evaluate("(()=>{const o=document.getElementById('wel-ov');return [o.classList.contains('on'),getComputedStyle(o).opacity]})()")
            ok('  and it is showing (not left covered)', vis[0] and float(vis[1]) > .9, vis)
            ok('change to Calm in Settings: a presentation already open gets the flat background', m1 == [True, 'none'], m1)
            await go(pg, 'settings', 900); await pg.click('#settings .set-o[data-look="pro"]'); await pg.wait_for_timeout(1500)
            m2 = await hv.evaluate("[document.documentElement.hasAttribute('data-calm'),getComputedStyle(document.getElementById('bg')).display]")
            await go(pg, 'intro', 1500); f = await frame(pg); s = await f.evaluate(STATE)
            ok('change back to Professional: its own Welcome again (typed, %d parts), and the glow' % NP_, (not s['calm']) and s['bar'] == 'Part 1 of %d' % NP_ and s['bars'] == NP_ and m2 == [False, 'block'], [s, m2])
        else:
            ok('change to Calm in Settings', False, 'no Calm look')
        ok('no script errors in Professional', not pg.errs, pg.errs); await ctx.close()

        for look, name in (('dark', 'Dark cinema'),):
            ctx, pg = await new(b, 375, 676, look); await pg.goto(URL + '#intro'); f = await frame(pg); await pg.wait_for_timeout(700); s = await f.evaluate(STATE)
            ok(name + ': the four-part Welcome, not Calm', s['bar'] == 'Part 1 of 4' and s['bars'] == 4 and not s['calm'], s); await ctx.close()
        ctx, pg = await new(b, 375, 676, 'classic'); await pg.goto(URL + '#intro'); await pg.wait_for_timeout(1200)
        r = await pg.evaluate("[!!document.querySelector('#wel-ov.on'),document.documentElement.hasAttribute('data-calm'),document.getElementById('intro').classList.contains('on')]")
        ok('Classic pages: its own Introduction page, no presentation, not Calm', r == [False, False, True], r); await ctx.close()

        # ---------------------------------------------------------------- 8. every presentation carries the marker in Calm
        ctx, pg = await new(b, 375, 676, 'calm'); await pg.goto(URL + '#cover'); await pg.wait_for_timeout(700); bad = []
        for page, ov in (('s5-hv', 'hvt'), ('bys', 'bys'), ('s3', 'hsi'), ('signin', 'sig'), ('s5-gmdp', 'gmd'), ('s5-2', 'nls'), ('step-a', 'cnl'), ('inst', 'ins')):
            await go(pg, page, 1500); el = None
            for _ in range(50):
                el = await pg.query_selector('#%s-ov iframe' % ov)
                if el: break
                await pg.wait_for_timeout(100)
            fr = await el.content_frame() if el else None
            try:
                await fr.wait_for_selector('#bg', state='attached', timeout=6000)
                r = await fr.evaluate("[document.documentElement.hasAttribute('data-calm'),document.documentElement.getAttribute('data-skin'),getComputedStyle(document.getElementById('bg')).display,getComputedStyle(document.body).backgroundColor]")
            except Exception as e: r = str(e)[:80]
            if r != [True, 'pro', 'none', FLAT]: bad.append((page, r))
            await go(pg, 'cover', 500)
        ok('Calm: Find your team, Before you sign in, How to sign in, the troubleshooter, the two Support pages, Check your NHS login and Install the App all have the flat background', not bad, bad)
        ok('no script errors going through them in Calm', not pg.errs, pg.errs); await ctx.close()
        await b.close()
    bad = [r for r in RES if not r[1]]
    print('\n%d of %d passed' % (len(RES) - len(bad), len(RES))); sys.exit(1 if bad else 0)

asyncio.run(main())
