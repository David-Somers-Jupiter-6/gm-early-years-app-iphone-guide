"""6.63: after Change answer, the same answer can be chosen again (How to sign in, Check your NHS login,
How to install the App, Before you sign in). The practice question in Before you sign in (Try again) still
rules out its wrong answer. Must FAIL on trial 6.62 and PASS on 6.63 (and on 6.64 with --line).
Served over http with Range support (the step videos).
usage: python3 scripts/check_change_answer.py http://127.0.0.1:PORT/preview/mockup-6.63.html [--line]
  --line  = mock-up 6.64: the answer chosen before keeps its line through, but can be tapped"""
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]; LINE = '--line' in sys.argv; R = []
def ok(c, m): R.append(bool(c)); print(('PASS ' if c else 'FAIL ') + m)
GUIDES = [('hsi', 's3', 'How to sign in'), ('cnl', 'step-a', 'Check your NHS login'), ('ins', 'inst', 'How to install the App'), ('bys', 'bys', 'Before you sign in')]
VIS = """function vis(e){ var r=e.getBoundingClientRect(); if(r.width<2||r.height<2) return false;
 for(var p=e;p&&p.nodeType===1;p=p.parentElement){ var c=getComputedStyle(p); if(c.display==='none'||c.visibility==='hidden'||+c.opacity<.5) return false } return true }"""
OPS = "()=>{" + VIS + " return [...document.querySelectorAll('button.op')].filter(vis).map(b=>({o:+b.dataset.o,k:b.dataset.k,t:b.textContent.trim()}))}"
TAP = "(o)=>{" + VIS + " var b=[...document.querySelectorAll('button.op')].filter(vis).filter(b=>+b.dataset.o===o)[0]; if(!b) return 'gone'; b.click(); return 'tapped'}"
OPT = """(o)=>{""" + VIS + """ var b=[...document.querySelectorAll('button.op')].filter(vis).filter(b=>+b.dataset.o===o)[0]; if(!b) return null;
 return {dis:b.disabled, tried:b.classList.contains('tried'), line:/line-through/.test(getComputedStyle(b.querySelector('.op-t')).textDecorationLine), op:+getComputedStyle(b).opacity}}"""
AGAIN = "()=>{" + VIS + " var b=[...document.querySelectorAll('[data-act=again]')].filter(vis)[0]; if(!b) return null; var t=b.textContent.trim(); b.click(); return t}"
VIA = "()=>{" + VIS + " var b=[...document.querySelectorAll('.qr .bt')].filter(vis).filter(b=>/can.t sign in/.test(b.textContent))[0]; if(b) b.click(); return !!b}"
ANS = "()=>{var a=PRES.state.ans; return a?{o:a.o,r:a.r}:null}"
REPLY = "()=>{" + VIS + " var q=[...document.querySelectorAll('.qr')].filter(vis)[0]; return q?q.querySelector('.qr-h').textContent.trim():null}"

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        c = await b.new_context(viewport={'width': 414, 'height': 715})
        pg = await c.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL + '#cover'); await pg.wait_for_timeout(1200)
        n_change = n_try = 0; asks_nothing = []
        for d, page, name in GUIDES:
            await pg.evaluate("h=>{location.hash='#'+h}", page); await pg.wait_for_timeout(2600)
            el = await pg.query_selector(f'#{d}-ov iframe')
            if not el: ok(False, f'{name}: opens'); continue
            f = await el.content_frame()
            qbs = await f.evaluate("PRES.B.map((x,i)=>x.k==='q'?i:-1).filter(i=>i>=0)")
            # from 6.66 How to sign in is a demonstration: it asks nothing (its help screens open already showing their choices; see check_demonstration.py)
            await f.evaluate(f"PRES.go({qbs[0]},3,null,false)"); await f.wait_for_timeout(450)
            if await f.evaluate("!!PRES.state.ans"):
                asks_nothing.append(name); ok(len(await f.evaluate(OPS)) == 0, f'{name}: asks nothing (a demonstration from 6.66), so there is no answer to change'); await pg.evaluate("location.hash='#cover'"); await pg.wait_for_timeout(900); continue
            for qb in qbs:
                await f.evaluate(f"PRES.go({qb},3,null,false)"); await f.wait_for_timeout(450)
                ops = await f.evaluate(OPS)
                for o in [x for x in ops if x['k'] not in ('ok', 'rp')]:
                    await f.evaluate(f"PRES.go({qb},3,null,false)"); await f.wait_for_timeout(450)
                    await f.evaluate(TAP, o['o']); await f.wait_for_timeout(1300)
                    h1 = await f.evaluate(REPLY)
                    lab = await f.evaluate(AGAIN); await f.wait_for_timeout(700)
                    if lab is None:   # a reply with its own choices (Before you sign in, "I'll check it now"): take the one that has Change answer
                        await f.evaluate(VIA); await f.wait_for_timeout(1300); h1 = None
                        lab = await f.evaluate(AGAIN); await f.wait_for_timeout(700)
                    st = await f.evaluate(OPT, o['o'])
                    await f.evaluate(TAP, o['o']); await f.wait_for_timeout(1300)
                    a = await f.evaluate(ANS); h2 = await f.evaluate(REPLY)
                    what = f'{name}, question {qbs.index(qb)+1} “{o["t"]}”'
                    if lab == 'Try again':   # the practice question: the wrong answer stays ruled out
                        n_try += 1
                        ok(st and st['dis'] and st['line'] and a is None, f'{what}: after Try again it stays crossed out and locked ({st}, {a})')
                        good = [x for x in ops if x['k'] == 'ok'][0]
                        await f.evaluate(TAP, good['o']); await f.wait_for_timeout(900); a2 = await f.evaluate(ANS)
                        ok(a2 and a2['o'] == good['o'], f'{what}: the right answer can then be chosen ({a2})')
                    else:
                        n_change += 1
                        ok(lab == 'Change answer' and a and a['o'] == o['o'] and h2 and (h1 is None or h2 == h1), f'{what}: after Change answer it can be chosen again, and its reply shows ({lab}, {a}, {h2!r})')
                        if LINE: ok(st and not st['dis'] and st['line'] and st['op'] > .99, f'{what}: keeps its line, full strength, can be tapped ({st})')
                        else: ok(st and not st['dis'] and not st['tried'] and not st['line'] and st['op'] > .99, f'{what}: the question is as it first was, nothing crossed out ({st})')
            await pg.evaluate("location.hash='#cover'"); await pg.wait_for_timeout(900)
        want = 20 if asks_nothing == ['How to sign in'] else 27     # How to sign in had 7
        ok(n_change == want and n_try == 1 and asks_nothing in ([], ['How to sign in']), f'{want} Change answer replies and 1 Try again reply were tested ({n_change}, {n_try}; asks nothing: {asks_nothing})')
        ok(not errs, f'no script errors ({errs[:2]})')
        await b.close()
    print(f'\n{sum(R)} of {len(R)} passed'); sys.exit(0 if all(R) else 1)
asyncio.run(main())
