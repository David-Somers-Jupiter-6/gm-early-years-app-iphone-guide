"""6.66: How to sign in is a demonstration. It asks nothing: each step waits for Next when its video ends, Watch again is
the bar's middle button, "Something went wrong" on every step opens the help for that step, and the last screen offers
"I'm signed in" and "Something went wrong". Must FAIL on mock-up 6.65 and PASS on 6.66.
Served over http with Range support (the step videos).
usage: python3 scripts/check_demonstration.py http://127.0.0.1:PORT/preview/mockup-6.66.html"""
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]; R = []
def ok(c, m): R.append(bool(c)); print(('PASS ' if c else 'FAIL ') + m)
SIZES = [(375, 548), (375, 647), (375, 635), (375, 768), (390, 664), (390, 797), (393, 659), (393, 793), (402, 681), (402, 814), (414, 715), (414, 848), (430, 740), (430, 873), (440, 763), (440, 896)]
# the words David agreed for 6.63: lead line, then each choice's name and the page it opens
HELP = [('It may be the text, or the page the link opens.', [('I can’t find the text', 's4-activation'), ('Something else', 's4-help')]),
        ('It may be NHS login, or the page before it.', [('NHS login problems', 's4-nhs'), ('Something else', 's4-help')]),
        ('It is usually the email address or the password.', [('I’ve forgotten my password', 's4-pw'), ('NHS login won’t let me in', 's4-cannot')]),
        ('NHS login sends the code by text to your mobile.', [('No code arrived', 's4-code'), ('My mobile number has changed', 's4-mobile')]),
        ('You should now be back in the GM Early Years App.', [('It won’t move on', 's5-2'), ('Something else', 's4-help')]),
        ('The App sends its own code to the phone number it shows.', [('The phone number isn’t mine', 's4-1b'), ('No App code arrived', 's4-appcode')]),
        ('It may be how your App account is set up.', [('App problems', 's4-gm'), ('Still need help?', 's4-help')])]
VIS = """function vis(e){ if(!e) return false; var r=e.getBoundingClientRect(); if(r.width<2||r.height<2) return false;
 for(var p=e;p&&p.nodeType===1;p=p.parentElement){ var c=getComputedStyle(p); if(c.display==='none'||c.visibility==='hidden'||+c.opacity<.5) return false } return true }"""
POS = "()=>{var S=PRES.state,x=PRES.B[S.b]; return {b:S.b,k:x.k,p:x.p,t:+S.t.toFixed(2),play:S.play,h0:x.h0||null}}"
HOLD = "()=>{" + VIS + """ var S=PRES.state,x=PRES.B[S.b], sc=document.querySelectorAll('.ps')[x.p], w=document.querySelector('#pg .sww'), np=document.getElementById('np'), v=sc?sc.querySelector('video'):null;
 return {k:x.k,p:x.p, label:document.querySelector('#pg .pg-t').innerText.trim(), ring:document.documentElement.classList.contains('cue'), mid:np.getAttribute('aria-label'), re:np.classList.contains('re'),
  link:vis(w)?w.textContent.trim():null, sub:sc?[...sc.querySelectorAll('.hs span')].filter(s=>+getComputedStyle(s).opacity>.5).map(s=>s.textContent).join('|'):'',
  vend:v&&isFinite(v.duration)?+(v.duration-v.currentTime).toFixed(2):null, vpaused:v?v.paused||v.ended:null}}"""
DOOR = "()=>{" + VIS + """ var S=PRES.state,x=PRES.B[S.b], sc=document.querySelectorAll('.ps')[x.p]; if(!sc) return null; var q=[...sc.querySelectorAll('.qr')].filter(vis)[0], tp=document.getElementById('tp').getBoundingClientRect().top;
 var low=0; if(q) q.querySelectorAll('.qr-c,.bt').forEach(e=>{ if(vis(e)) low=Math.max(low,e.getBoundingClientRect().bottom) });
 return {k:x.k,p:x.p, kick:[...sc.querySelectorAll('.qk')].filter(vis).map(e=>e.textContent.trim()).join('|'), big:[...sc.querySelectorAll('.qq')].filter(vis).map(e=>e.textContent.replace(/\\s+/g,' ').trim()).join('|'),
  head:q?q.querySelector('.qr-h').textContent.trim():null, lead:q&&vis(q.querySelector('.qr-p'))?q.querySelector('.qr-p').textContent.trim():null,
  links:q?[...q.querySelectorAll('a.bt')].filter(vis).map(a=>[(a.querySelector('.bt-l')||a).textContent.trim(),(a.getAttribute('href')||'').split('#')[1],!!vis(a.querySelector('.bt-s'))]):[],
  buttons:q?[...q.querySelectorAll('button.bt')].filter(vis).map(b=>b.textContent.trim()):[], options:[...sc.querySelectorAll('button.op')].filter(vis).length, room:Math.round(tp-low),
  sub:[...sc.querySelectorAll('.hs span')].filter(s=>+getComputedStyle(s).opacity>.5).map(s=>s.textContent).join('|')}}"""
END = "()=>{" + VIS + """ var a=document.getElementById('ag'), tp=document.getElementById('tp').getBoundingClientRect().top, low=0; [...a.querySelectorAll('.go')].filter(vis).forEach(e=>{low=Math.max(low,e.getBoundingClientRect().bottom)});
 return {head:a.querySelector('.ag-h').textContent.trim(), sub:(a.querySelector('.hs span')||{}).textContent, buttons:[...a.querySelectorAll('.go')].filter(vis).map(e=>e.textContent.trim()), rows:[...a.querySelectorAll('.ag-i')].filter(vis).length,
  next:getComputedStyle(document.getElementById('nn')).visibility!=='hidden', room:Math.round(tp-low), minh:Math.round(Math.min(...[...a.querySelectorAll('.go')].filter(vis).map(e=>e.getBoundingClientRect().height)))}}"""
FIT = "()=>{" + VIS + """ var S=PRES.state,x=PRES.B[S.b], sc=document.querySelectorAll('.ps')[x.p], R=e=>e.getBoundingClientRect(), w=document.querySelector('#pg .sww'); if(!vis(w)) return null; var wr=R(w);
 var pt=document.querySelector('#pg .pg-t'), rg=document.createRange(); rg.selectNodeContents(pt); var lr=rg.getBoundingClientRect();
 var ph=R(sc.querySelector('.phn')), bg=R(sc.querySelector('.bgb')), nb=R(document.getElementById('nb')), nn=R(document.getElementById('nn')), bx=R(document.getElementById('bx')), hs=[...sc.querySelectorAll('.hs span')].filter(s=>+getComputedStyle(s).opacity>.5)[0];
 var hit=(a,b)=>!(a.right<=b.left||b.right<=a.left||a.bottom<=b.top||b.bottom<=a.top);
 return {at:[Math.round(wr.left),Math.round(wr.top),Math.round(wr.width),Math.round(wr.height)], words:Math.round(lr.left-wr.right), back:Math.round(nb.top-wr.bottom), over:hit(wr,bg)||hit(wr,ph), inside:wr.left>=0&&wr.right<=innerWidth,
  tall:Math.round(wr.height+16), sub:hs?Math.round(bx.left-R(hs).right):-99, labelRight:Math.round(nn.right-lr.right), video:[Math.round(ph.left),Math.round(ph.top),Math.round(ph.width),Math.round(ph.height)]}}"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        async def start(size=(414, 715)):
            c = await b.new_context(viewport={'width': size[0], 'height': size[1]})
            pg = await c.new_page(); pg.errs = []; pg.on('pageerror', lambda e: pg.errs.append(str(e)))
            await pg.goto(URL + '#cover'); await pg.wait_for_timeout(900)
            await pg.evaluate("location.hash='#s3'"); await pg.wait_for_timeout(2700)
            return c, pg, await (await pg.query_selector('#hsi-ov iframe')).content_frame()
        async def page(pg): return await pg.evaluate("(document.querySelector('section.screen.on')||{}).id")
        async def to_hold(f, s, wait=1900):
            vb = await f.evaluate(f"PRES.B.findIndex(x=>x.k==='vd'&&x.p==={s})")
            await f.evaluate(f"PRES.go({vb},PRES.B[{vb}].h0||(PRES.B[{vb}].d-1.6),null,true)"); await f.wait_for_timeout(wait); return vb
        c, pg, f = await start()
        # ---- the opening
        t = await f.evaluate("document.querySelector('#pre').innerText.replace(/\\s+/g,' ')")
        ok('If a step doesn’t work, tap Something went wrong.' in t and 'we’ll ask' not in t, 'the opening says what to tap if a step does not work, and no longer says "we’ll ask"')
        # ---- a step waits when its video ends
        # (step 2 is used: on 6.65 it moved on to its question after 1.7 s. Step 1 was stuck on its video in 6.65, a fault: see below)
        vb = await f.evaluate("PRES.B.findIndex(x=>x.k==='vd'&&x.p===1)"); d = await f.evaluate(f"PRES.B[{vb}].d")
        await f.evaluate(f"PRES.go({vb},{d}-3.2,null,true)"); await f.wait_for_timeout(6500)
        st = await f.evaluate(POS); h = await f.evaluate(HOLD)
        ok(st['k'] == 'vd' and st['p'] == 1, f'step 2: 3 seconds after its video ends it is still on the step, waiting ({st["k"]} {st["p"]})')
        if st['k'] != 'vd' or not h['link']:
            ok(False, 'the step shows the "Something went wrong" link while it waits'); print(f'\n{sum(R)} of {len(R)} passed'); await b.close(); sys.exit(1)
        ok(h['label'] == 'Then tap Next.' and h['ring'] and h['sub'] == 'Do it on your phone', f'while it waits: "Do it on your phone" in the title, "Then tap Next." above the bar, the ring on Next ({h["sub"]} | {h["label"]} | {h["ring"]})')
        ok(h['link'] == 'Something went wrong', f'the link reads Something went wrong ({h["link"]})')
        ok(h['mid'] == 'Watch again' and h['re'], f'the middle button is Watch again ({h["mid"]})')
        ok(h['vpaused'] and h['vend'] is not None and h['vend'] < .7, f'the video rests on its last picture ({h["vend"]} s from its end)')
        # ---- while it waits, the page going to the background does not pause it; mid-video it still does
        await f.evaluate("Object.defineProperty(document,'hidden',{get:()=>true,configurable:true}); document.dispatchEvent(new Event('visibilitychange'))"); await f.wait_for_timeout(300)
        p1 = (await f.evaluate(POS))['play']
        await f.evaluate(f"Object.defineProperty(document,'hidden',{{get:()=>false,configurable:true}}); PRES.go({vb},4,null,true)"); await f.wait_for_timeout(500)
        await f.evaluate("Object.defineProperty(document,'hidden',{get:()=>true,configurable:true}); document.dispatchEvent(new Event('visibilitychange'))"); await f.wait_for_timeout(300)
        p2 = (await f.evaluate(POS))['play']; await f.evaluate("Object.defineProperty(document,'hidden',{get:()=>false,configurable:true})")
        ok(p1 is True and p2 is False, f'leaving the guide to do the step does not pause a waiting step; mid-video it still pauses ({p1}, {p2})')
        # ---- step 1 (its video is 16.0 s long): the clock must get past the video's end by itself (on 6.62 and 6.22 it never did)
        v0 = await f.evaluate("PRES.B.findIndex(x=>x.k==='vd'&&x.p===0)"); d0 = await f.evaluate(f"PRES.B[{v0}].d")
        await f.evaluate(f"PRES.go({v0},{d0}-3.2,null,true)"); await f.wait_for_timeout(6500); st = await f.evaluate(POS); h = await f.evaluate(HOLD)
        ok(st['k'] == 'vd' and st['p'] == 0 and st['t'] > d0 - .2 and h['label'] == 'Then tap Next.' and h['link'], f'step 1: when its video ends by itself, the step goes on to "Do it on your phone" ({st["t"]} of {d0:.2f}, {h["label"]})')
        # ---- Watch again
        await to_hold(f, 0); await f.click('#np'); await f.wait_for_timeout(1300); st = await f.evaluate(POS); h = await f.evaluate(HOLD)
        ok(st['k'] == 'vd' and st['p'] == 0 and st['t'] < 3 and h['mid'] == 'Pause' and not h['link'], f'Watch again plays the step from its start; the middle is Pause again and the link is gone ({st["t"]}, {h["mid"]})')
        # ---- Next only: seven steps, never a question, then the last screen
        await f.evaluate("PRES.go(0,9,null,false)"); await f.wait_for_timeout(400); seen = []
        for _ in range(40):
            st = await f.evaluate(POS)
            if st['k'] == 'vd': await f.evaluate(f"PRES.go({st['b']},{st['h0']},null,true)"); await f.wait_for_timeout(350)
            if st['k'] != 'ti': seen.append((st['k'], st['p']))
            if st['k'] == 'end': break
            await f.click('#nn'); await f.wait_for_timeout(900)
        ok(len(seen) == 9 and seen[0][0] == 'ag' and seen[1:] == [('vd', i) for i in range(7)] + [('end', 6)], f'Next goes: opening, steps 1 to 7, the last screen: 9 stops, no question ({[k+str(p+1) if k=="vd" else k for k,p in seen]})')
        await f.click('#nb'); await f.wait_for_timeout(900); st = await f.evaluate(POS)
        ok(st['k'] == 'vd' and st['p'] == 6, f'Back on the last screen goes to step 7 ({st["k"]} {st["p"]})')
        # ---- the link on every step opens that step's help, with the agreed words
        for s, (lead, links) in enumerate(HELP):
            await to_hold(f, s); await f.click('#pg .sww'); await f.wait_for_timeout(1500); dr = await f.evaluate(DOOR)
            good = (dr and dr['k'] == 'q' and dr['p'] == s and dr['kick'] == 'Something went wrong' and dr['big'] == 'Let’s sort this out' and dr['head'] == 'What happened?' and dr['lead'] == lead
                    and [(a, g) for a, g, _ in dr['links']] == links and all(x[2] for x in dr['links']) and dr['buttons'] == ['Back to the step'] and dr['options'] == 0 and dr['sub'] == f'Step {s+1} of 7')
            ok(good, f'step {s+1}: Something went wrong opens its help: "What happened?", the lead line, the two choices with their lines, Back to the step; no question ({dr if not good else "ok"})')
            await f.evaluate("()=>{" + VIS + " var b=[...document.querySelectorAll('[data-act=again]')].filter(vis)[0]; b&&b.click()}"); await f.wait_for_timeout(1300)
            st = await f.evaluate(POS); h = await f.evaluate(HOLD)
            ok(st['k'] == 'vd' and st['p'] == s and h['label'] == 'Then tap Next.', f'step {s+1}: Back to the step returns to the step, waiting ({st["k"]} {st["p"]} {h["label"]})')
        # Back and Next on the help screen
        await to_hold(f, 2); await f.click('#pg .sww'); await f.wait_for_timeout(1300); await f.click('#nb'); await f.wait_for_timeout(1000); st = await f.evaluate(POS)
        ok(st['k'] == 'vd' and st['p'] == 2, f'Back on the help screen goes back to the step ({st["k"]} {st["p"]})')
        await f.click('#pg .sww'); await f.wait_for_timeout(1300); await f.click('#nn'); await f.wait_for_timeout(1400); st = await f.evaluate(POS)
        ok(st['p'] == 3 and st['k'] in ('ti', 'vd'), f'Next on the help screen goes on to step 4 ({st["k"]} {st["p"]})')
        # a choice opens its page, and Done comes back to the same help screen
        await to_hold(f, 2); await f.click('#pg .sww'); await f.wait_for_timeout(1300)
        await f.evaluate("()=>{" + VIS + " [...document.querySelectorAll('a.bt.two')].filter(vis)[0].click()}"); await pg.wait_for_timeout(1800)
        at = await page(pg); ok(at == 's4-pw', f'“I’ve forgotten my password” opens the Forgot password page ({at})')
        await pg.click('#s4-pw .bnav .nav-done'); await pg.wait_for_timeout(2300); dr = await f.evaluate(DOOR)
        ok(await page(pg) == 's3' and await pg.evaluate("!!document.querySelector('#hsi-ov.on')") and dr and dr['k'] == 'q' and dr['p'] == 2 and dr['head'] == 'What happened?', 'Done on that page comes back to the same help screen')
        # ---- the last screen
        n = await f.evaluate("PRES.B.length"); await f.evaluate(f"PRES.go({n-1},0,null,true)"); await f.wait_for_timeout(2600); e = await f.evaluate(END)
        ok(e['head'] == 'How did it go?' and e['buttons'] == ['I’m signed in', 'Something went wrong'] and e['rows'] == 0 and not e['next'], f'the last screen: How did it go?, two buttons, no list, no Next ({e})')
        await f.evaluate("document.querySelector('#ag .go.wrong').click()"); await pg.wait_for_timeout(1800)
        ok(await page(pg) == 's4', f'“Something went wrong” opens Troubleshooting ({await page(pg)})')
        await pg.evaluate("location.hash='#s3'"); await pg.wait_for_timeout(2600); await f.evaluate(f"PRES.go({n-1},0,null,true)"); await f.wait_for_timeout(2000)
        await f.click('#ag .go.yes'); await f.wait_for_timeout(3800); e = await f.evaluate(END)
        ok(e['head'] == 'You’re signed in' and 'Finish' in ' '.join(e['buttons']) and e['rows'] == 7 and e['next'], f'“I’m signed in” shows You’re signed in, the seven steps ticked, and Finish ({e["head"]}, {e["buttons"]})')
        ok(not pg.errs, f'no script errors ({pg.errs[:2]})'); await c.close()
        # ---- coming back later: Welcome back carries on from the end of the step you were doing
        c, pg, f = await start(); await to_hold(f, 2, 2600); await pg.reload(); await pg.wait_for_timeout(3500)
        f = await (await pg.query_selector('#hsi-ov iframe')).content_frame(); wb = await f.evaluate("(document.querySelector('#ag .hs span')||{}).textContent")
        await f.click('#nn'); await f.wait_for_timeout(3000); st = await f.evaluate(POS); h = await f.evaluate(HOLD)
        ok(wb == 'Welcome back' and st['k'] == 'vd' and st['p'] == 2 and h['label'] == 'Then tap Next.' and h['vend'] is not None and h['vend'] < .7, f'after closing and reopening: Welcome back, then step 3 waiting on its last picture ({wb}, {st["k"]} {st["p"]}, {h["label"]}, {h["vend"]})')
        await c.close()
        # ---- every iPhone size: the link in the same place on all seven steps, clear of everything; the help and last screens fit
        async def size_run(s):
            c, pg, f = await start(s); out = {'fit': [], 'room': [], 'end': None}
            for k in range(7):
                await to_hold(f, k); out['fit'].append(await f.evaluate(FIT))
                await f.click('#pg .sww'); await f.wait_for_timeout(1300); out['room'].append((await f.evaluate(DOOR))['room'])
            n = await f.evaluate("PRES.B.length"); await f.evaluate(f"PRES.go({n-1},0,null,true)"); await f.wait_for_timeout(2300); out['end'] = await f.evaluate(END)
            await c.close(); return s, out
        bad = []; videos = {}
        for i in range(0, 16, 4):
            for s, o in await asyncio.gather(*[size_run(x) for x in SIZES[i:i+4]]):
                ft = o['fit']; videos[s] = ft[0]['video'] if ft[0] else None
                if (any(x is None for x in ft) or len({tuple(x['at']) for x in ft}) != 1 or len({tuple(x['video']) for x in ft}) != 1 or min(x['words'] for x in ft) < 12 or min(x['back'] for x in ft) < 6 or any(x['over'] or not x['inside'] for x in ft)
                        or min(x['tall'] for x in ft) < 44 or min(x['sub'] for x in ft) < 4 or min(o['room']) < 8 or o['end']['room'] < 8 or o['end']['minh'] < 44): bad.append((s, ft[:1], o['room'], o['end']))
        ok(not bad, f'at all 16 iPhone sizes: the link is in one place on all 7 steps, clear of the words, Back, the video and Bigger, 44 px to tap; the help screens and the last screen fit ({bad[:1]})')
        print('video at each size (left, top, width, height):', ' '.join(f'{s[0]}x{s[1]}:{v}' for s, v in videos.items()))
        await b.close()
    print(f'\n{sum(R)} of {len(R)} passed'); sys.exit(0 if all(R) else 1)
asyncio.run(main())
