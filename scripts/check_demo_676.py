#!/usr/bin/env python3
"""Mock-up 6.76 (Idea 6.76 A): How to sign in on one page; when a step ends ONE box comes on that step's page:
a head "Step n done" with a tick; Up next, the next step's name, a bar; and two real buttons, Watch again (one more
time) and Watch slowly (on repeat; a banner says so until Next). The box stays 8 seconds. It is the same height on
every step, so its buttons are in one place on every step, playing or paused. A repeat does not leave the page.
Checked at the iPhone 11's two sizes and at David's own phone: his iPhone 11 is set to Display Zoom, so the guide is
375 wide on it (about 375x676 in Safari). Real Safari sets words a little wider than Chromium does.
usage: python3 scripts/check_demo_676.py http://127.0.0.1:PORT/preview/mockup-6.76.html
Serve the repository over http with Range support (the videos need it)."""
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]
SIZES = [('iPhone 11 Safari', 414, 715), ('iPhone 11 Home Screen', 414, 848), ('David’s iPhone 11 (Display Zoom) Safari', 375, 676)]
N = [0, 0]
def ok(c, m):
    N[1] += 1; N[0] += 1 if c else 0; print(('PASS ' if c else 'FAIL ') + m)
TITLES = ['Open your Activation Link', 'Sign in with NHS login', 'Email and password', 'Enter the security code', 'Trust this device', 'Enter your App code', 'You are signed in', 'Finish']
SHOWN = """function shown(e){ if(!e) return false; var r=e.getBoundingClientRect(), c=getComputedStyle(e); if(r.width<2||r.height<2||c.visibility!=='visible') return false;
   for(var n=e;n&&n.nodeType===1;n=n.parentElement){ if(parseFloat(getComputedStyle(n).opacity)<.5) return false; } return true; }
  function rc(e){ var r=e.getBoundingClientRect(); return [Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height)]; }"""
POS = "()=>{var s=PRES.state,x=PRES.B[s.b];return {k:x.k,p:x.p,t:+s.t.toFixed(2),play:!!s.play,rep:s.rep}}"
PLAYING = "()=>[...document.querySelectorAll('video')].map((v,i)=>v.paused?-1:i).filter(i=>i>=0)"
# 6.99: every step may type an instruction first while its video waits. "Going" = the step's video is playing, or the step is in
# one of its waits with the video resting on the picture that wait starts from; and no other video is playing.
GOING = """(p)=>{const vs=[...document.querySelectorAll('video')]; if(vs.some((v,i)=>i!==p&&!v.paused)) return false; if(!vs[p].paused) return true;
 const sg=PRES.sg&&PRES.sg(p); if(!sg) return false; const t=PRES.state.t-PRES.VL, c=vs[p].currentTime;
 for(let k=0;k<sg.length;k++){ const g=sg[k]; if(t>=g.h0-.35&&t<g.h1+.35) return Math.abs(c-g.c0)<.35||(k>0&&Math.abs(c-sg[k-1].c1)<.35)||(k===0&&c<g.c0+.35); }
 return false}"""
OPEN = "()=>{" + SHOWN + """ var pre=document.getElementById('pre'), c=pre.querySelector('.o7-card'), nn=document.getElementById('nn');
  return {sub:pre.querySelector('.hs span').textContent.trim(), pts:[...pre.querySelectorAll('.pr-p')].filter(li=>getComputedStyle(li).display!=='none').map(li=>li.querySelector('.pr-x .vh').textContent), marks:[...pre.querySelectorAll('.pr-p')].filter(li=>getComputedStyle(li).display!=='none').map(li=>li.querySelectorAll('.ty mark').length),
          card:shown(c)?c.textContent.trim():null, line:shown(document.querySelector('#pg .pg-t')), ring:document.documentElement.classList.contains('cue'),
          room:Math.round(nn.getBoundingClientRect().top-c.getBoundingClientRect().bottom), wide:document.documentElement.scrollWidth-innerWidth}; }"""
STEP = "(p)=>{" + SHOWN + """ var ps=document.querySelectorAll('.ps')[p], vd=ps.querySelector('.vd'), card=ps.querySelector('.in6 .up'), ph=ps.querySelector('.phn'), V=ps.querySelector('video'), wa=ps.querySelector('.wa7'), np=document.getElementById('np'), rcb=ps.querySelector('.rc7'), rsb=ps.querySelector('.rs7'), gp=ps.querySelector('.gp7'), lt=document.querySelector('#pg .pg-t'), rg=document.createRange(); rg.selectNodeContents(lt);
  var tr=rg.getBoundingClientRect(), lb=lt.getBoundingClientRect();
  var rows=[...ps.querySelectorAll('li.ti')], low=0; rows.forEach(function(li){ if(shown(li)) low=Math.max(low,li.getBoundingClientRect().bottom); });
  return {card:shown(card)?{label:card.querySelector('.up-l').textContent.trim(),title:card.querySelector('.up-t').textContent.trim(),line:card.querySelector('.up-s').textContent.trim(),num:!!card.querySelector('.up-n'),
            fill:parseFloat((card.querySelector('.up-b i').style.transform||'').replace('scaleX(','')||0), r:rc(card)}:null,
          rows:rows.filter(shown).length, ticks:rows.filter(function(li){ var d=li.querySelector('.tn .dn'); return d&&parseFloat(d.style.opacity||0)>.9; }).length, listBottom:Math.round(low),
          phone:rc(ph), video:rc(V), vt:+V.currentTime.toFixed(2), vpaused:V.paused, bigger:shown(ps.querySelector('.bgb')), biggerTop:Math.round(ps.querySelector('.bgb').getBoundingClientRect().top), biggerBottom:Math.round(ps.querySelector('.bgb').getBoundingClientRect().bottom),
          label:shown(document.querySelector('#pg .pg-t')), labelTop:Math.round(document.querySelector('#pg .pg-t').getBoundingClientRect().top), low:document.documentElement.classList.contains('walow'), bars:Math.round(document.querySelector('#pg .pg-bars').getBoundingClientRect().top), colBottom:Math.round(vd.getBoundingClientRect().bottom),
          wa:shown(wa)?{t:wa.textContent.trim(), r:rc(wa)}:null,
          pillGone:!document.getElementById('rp7'), gp:shown(gp)?rc(gp):null, rs:shown(rsb)?{t:[...rsb.children].map(function(e){return e.textContent.trim()}).join(' / '), r:rc(rsb)}:null,
          cyc:lt.classList.contains('cyc'), done:shown(ps.querySelector('.dn7'))?ps.querySelector('.dn7').textContent.trim().replace(/\u00a0/g,' '):'', one:[getComputedStyle(ps.querySelector('.in6')).backgroundColor,getComputedStyle(ps.querySelector('.in6 .up')).backgroundColor,getComputedStyle(gp).backgroundColor],
          spare:[].map.call(ps.querySelectorAll('.in6 .gp7 button > *, .in6 .dn7 span'),function(s){var g=document.createRange(); g.selectNodeContents(s); var b=s.closest('button')||s.parentNode, cs=getComputedStyle(b), w=g.getBoundingClientRect().width, room=b.getBoundingClientRect().right-parseFloat(cs.paddingRight)-g.getBoundingClientRect().left; return +((room-w)/w).toFixed(3)}), head:ps.querySelector('.hh .vh').textContent, play:shown(ps.querySelector('.vpl')), box:shown(ps.querySelector('.in6'))?rc(ps.querySelector('.in6')):null, line:rc(lt), clipped:lt.scrollWidth>lt.clientWidth+1, rate:V.playbackRate,
          rc:shown(rcb)?{t:[...rcb.children].map(function(e){return e.textContent.trim()}).join(' / '), r:rc(rcb)}:null, words:lt.textContent, textRight:Math.round(tr.right), lineRight:Math.round(lb.right), listRight:Math.round(Math.max.apply(null,[0].concat(rows.filter(shown).map(function(li){return li.getBoundingClientRect().right})))),
          cover:+parseFloat(getComputedStyle(ps.querySelector('.p7')).opacity).toFixed(2), rowsOp:rows.map(function(li){return +parseFloat(getComputedStyle(li).opacity).toFixed(2)}), next:document.querySelector('#nn span').textContent,
          fill:parseFloat((document.querySelector('#nn .nf').style.transform||'').replace('scaleX(','')||0), mid:shown(np)?np.getAttribute('aria-label'):null, wide:document.documentElement.scrollWidth-innerWidth}; }"""
END = "()=>{" + SHOWN + """ var ag=document.getElementById('ag'), tp=document.getElementById('tp').getBoundingClientRect().top, low=0, small=99;
  ag.querySelectorAll('*').forEach(function(e){ if(shown(e)){ low=Math.max(low,e.getBoundingClientRect().bottom); } });
  var bs=[...ag.querySelectorAll('.ag-e.e1 .go')].filter(shown); bs.forEach(function(b){ small=Math.min(small,b.getBoundingClientRect().height); });
  return {head:ag.querySelector('.ag-h').textContent.trim(), p:ag.querySelector('.ag-p').textContent.trim(), sub:ag.querySelector('.hs span').textContent.trim(),
          ticks:[...ag.querySelectorAll('.ag-i .dn')].filter(function(e){return parseFloat(e.style.opacity||0)>.9}).length, buttons:bs.map(function(b){return b.textContent.trim()}),
          room:Math.round(tp-low), wide:document.documentElement.scrollWidth-innerWidth, small:small}; }"""

ONE = "()=>{" + SHOWN + """ var s=PRES.state, x=PRES.B[s.b], st=document.getElementById('st'), cs=getComputedStyle(st), all=[...document.querySelectorAll('.ps')];
  var vis=all.map(function(e,i){ return getComputedStyle(e).visibility==='visible'?i:-1; }).filter(function(i){ return i>=0; });
  return {k:x.k, p:x.p, t:+s.t.toFixed(2), vis:vis, stage:[cs.transform, cs.opacity],
          phones:vis.map(function(i){ var ph=all[i].querySelector('.phn'), c=getComputedStyle(ph); return {p:i, r:rc(ph), o:+parseFloat(c.opacity).toFixed(2), x7:ph.classList.contains('x7'), frame:c.boxShadow!=='none', big:ph.classList.contains('big')}; }),
          rows:vis.map(function(i){ return [...all[i].querySelectorAll('li.ti')].map(function(li){ return +parseFloat(getComputedStyle(li).opacity).toFixed(2); }); }),
          title:vis.map(function(i){ return all[i].querySelector('.hh .vh').textContent; }), card:vis.map(function(i){ var c=all[i].querySelector('.in6'); return getComputedStyle(c).visibility==='visible'?+parseFloat(c.style.opacity===''?1:c.style.opacity).toFixed(2):0; }), tabs:[...document.querySelectorAll('.bgb')].filter(shown).length,
          line:document.querySelector('#pg .pg-t').textContent, bigv:document.documentElement.classList.contains('bigv')}; }"""
SAME = """async (names)=>{ function load(u){ return new Promise(function(ok,no){ var i=new Image(); i.onload=function(){ok(i)}; i.onerror=function(){no(u)}; i.src=u; }); }
  var base=/\\/preview\\/[^/]*$/.test(location.pathname)?'../clips/':'clips/', out=[];
  for(var k=0;k<names.length-1;k++){ var a=await load(base+names[k]+'-end.jpg'), b=await load(base+names[k+1]+'.jpg'), c=document.createElement('canvas'); c.width=120; c.height=260; var g=c.getContext('2d');
   g.drawImage(a,0,0,120,260); var A=g.getImageData(0,0,120,260).data; g.drawImage(b,0,0,120,260); var Bd=g.getImageData(0,0,120,260).data, sum=0;
   for(var i=0;i<A.length;i+=4){ sum+=Math.abs(A[i]-Bd[i])+Math.abs(A[i+1]-Bd[i+1])+Math.abs(A[i+2]-Bd[i+2]); } out.push(+(sum/(120*260*3)).toFixed(2)); }
  return out; }"""

async def open_guide(b, w, h, clear=True):
    c = await b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2); pg = await c.new_page()
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(URL + '#cover'); await pg.wait_for_timeout(900)
    if clear: await pg.evaluate("localStorage.clear()")
    await pg.evaluate("location.hash='#s3'"); await pg.wait_for_timeout(2800)
    f = await (await pg.query_selector('#hsi-ov iframe')).content_frame()
    return c, pg, f, errs

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        c, pg, f, errs = await open_guide(b, 414, 715)
        kinds = await f.evaluate("PRES.B.map(x=>x.k)"); VL = await f.evaluate("PRES.VL"); TK = await f.evaluate("PRES.TK"); CD = await f.evaluate("PRES.CD"); LOOP = await f.evaluate("PRES.LOOP"); SLOW = await f.evaluate("PRES.SLOW")
        async def vd(p_): return await f.evaluate(f"PRES.B.findIndex(x=>x.k==='vd'&&x.p==={p_})")
        async def tot(p_): return await f.evaluate(f"PRES.total({p_})")
        ok('q' not in kinds and 'hv' not in kinds and kinds.count('vd') == 7 and kinds.count('ti') == 7 and kinds[-1] == 'end', f'the running order is seven steps and the last screen: no question, no separate "Step done" screen ({len(kinds)} blocks)')
        # ---- the opening
        w0 = await f.evaluate("PRES.B[0].w"); await f.evaluate(f"PRES.go(0,{w0}+1,null,true)"); await pg.wait_for_timeout(700); o = await f.evaluate(OPEN)
        leads = await f.evaluate("document.querySelectorAll('#pre .pr-p mark.ld').length")       # from 7.02 each point starts with its fact (mark.ld), and other key words are bold
        ok(o['sub'].lower() == '3 things to know' and len(o['pts']) == 3 and (leads >= 3 if leads else o['marks'] == [1, 1, 1]),
           (f'the opening has three points, each starting with its fact ({o["sub"]}, {leads} facts)' if leads else f'the opening has three points with one highlight each ({o["sub"]}, {o["marks"]})'))
        ok(o['card'] == 'When you’re ready, tap Next to start.' and not o['line'] and o['ring'], f'one card under the points says When you’re ready, tap Next to start; no line above the buttons; Next has its ring ({o["card"]}, line {o["line"]}, ring {o["ring"]})')
        # ---- step 1 starts with the step itself: no card first
        tf0 = int(1000 * await f.evaluate("PRES.sg&&PRES.sg(0)?PRES.sg(0)[0].h1:0"))      # 6.95: a step may type its first instruction before its video starts
        await f.click('#nn'); await pg.wait_for_timeout(700); early = await f.evaluate(STEP, 0); await pg.wait_for_timeout(1900 + tf0); st = await f.evaluate(POS); s = await f.evaluate(STEP, 0); pl = await f.evaluate(PLAYING)
        ok(st['k'] == 'vd' and st['p'] == 0 and not early['card'] and not s['card'] and pl == [0] and 0 < s['vt'] < 2.2 and s['rows'] == 3,
           f'Next on the opening: step 1 starts with the step itself, no card first: 2.6 s later its video is playing and its instructions are there ({st}, video at {s["vt"]} s, rows {s["rows"]}, card {s["card"]})')
        ok(s['bigger'] and s['label'] and s['words'].startswith('Step 1 of 7') and s['fill'] == 0 and s['mid'] == 'Pause' and s['next'] == 'Next' and not s['wa'] and s['pillGone'], f'while it plays: the Bigger tab and the step line are there, Next does not fill, the middle button is Pause, nothing else sits on the video ({s["bigger"]}, "{s["words"]}", {s["fill"]}, {s["mid"]})')
        r0 = s['phone']
        # ---- the end of step 1: ticks, then the card on step 1's own page, then step 2 by itself
        vb = await vd(0); t0 = await tot(0); d = await f.evaluate(f"PRES.B[{vb}].d"); E0 = VL + t0; C0 = E0 + TK
        ok(abs(d - (C0 + CD)) < .01, f'a step is: {VL} s, its video, {TK} s, then {CD} s of the card ({d} = {VL} + {t0} + {TK} + {CD})')
        await f.evaluate(f"PRES.go({vb},{E0}-1.0,null,true)"); seen = []; done = None; card = None; nxt = None
        for i in range(80):
            await pg.wait_for_timeout(250); st = await f.evaluate(POS); seen.append(st['k'] + str(st['p']))
            if st['k'] == 'vd' and st['p'] == 0 and E0 + .25 < st['t'] < C0 - .1 and done is None: done = await f.evaluate(STEP, 0)
            if st['k'] == 'vd' and st['p'] == 0 and C0 + 2 < st['t'] < C0 + 4 and card is None: card = await f.evaluate(STEP, 0)
            if st['k'] == 'vd' and st['p'] == 1 and st['t'] > VL + 1.2: nxt = await f.evaluate(STEP, 1); break
        pl = await f.evaluate(PLAYING); go1 = await f.evaluate(GOING, 1); order = [k for i, k in enumerate(seen) if i == 0 or seen[i - 1] != k]
        ok(done and done['ticks'] == 3 and not done['card'] and done['rows'] == 3, f'when step 1\'s video ends its three instructions are ticked, and for a moment nothing else changes ({done and (done["ticks"], done["rows"], done["card"])})')
        ok(card and card['card'] and card['card']['label'] == 'Up next' and card['card']['title'] == TITLES[1] and card['card']['line'] == 'Starts in a moment' and 0 < card['card']['fill'] < 1 and card['rows'] == 0
           and card['head'].startswith('Step 1:') and card['words'].startswith('Step 1 of 7') and card['phone'] == r0 and card['box'][1] == r0[1] and card['done'] == 'Step 1 done',
           f'then, on step 1\'s own page (title and step line still say step 1), the instructions make way for a box level with the phone: Step 1 done; Up next, Sign in with NHS login, Starts in a moment, a bar filling ({card and card["card"]}, "{card and card["head"]}")')
        bx = card and card['box']; inside = lambda q: bx and q[0] >= bx[0] and q[0] + q[2] <= bx[0] + bx[2] and q[1] >= bx[1] and q[1] + q[3] <= bx[1] + bx[3]
        ok(card and card['rc'] and card['rc']['t'] == 'Watch again / one more time' and card['rs'] and card['rs']['t'] == 'Watch slowly / on repeat' and card['rc']['r'][3] >= 44 and card['rs']['r'][3] >= 44
           and inside(card['rc']['r']) and inside(card['rs']['r']) and card['rs']['r'][1] >= card['rc']['r'][1] + card['rc']['r'][3] + 6 and bx[0] + bx[2] <= r0[0] - 6,
           f'in the same box two buttons for the step just shown: Watch again, one more time; and Watch slowly, on repeat ({card and card["rc"]}, {card and card["rs"]})')
        clear = ('rgba(0, 0, 0, 0)', 'transparent')
        ok(card and card['one'][0] not in clear and card['one'][1] in clear and card['one'][2] in clear and inside(card['card']['r']), f'it is one box: the box has the background; Up next and the buttons have none of their own ({card and card["one"]})')
        ok(card and 0 < card['fill'] < 1 and card['bigger'] and not card['wa'] and card['pillGone'] and not card['cyc'], f'while the card shows, Next fills with the card\'s bar; nothing new is on the video or above Next (Next {card and card["fill"]})')
        ok(order in (['vd0', 'ti1', 'vd1'], ['vd0', 'vd1']) and go1 and nxt and not nxt['card'] and nxt['head'].startswith('Step 2:') and nxt['rows'] >= 1,
           f'then step 2 starts by itself, with its own video and instructions and no card ({order}, playing {pl})')
        # ---- one page: the change from step 1 to step 2, held still
        vids = await f.evaluate("[...document.querySelectorAll('.ps video')].map(v=>v.getAttribute('src').replace(/^.*\\//,'').replace(/\\.mp4.*$/,''))")
        diff = await pg.evaluate(SAME, vids)
        ok(len(diff) == 6 and max(diff) < 6, f'each step\'s video starts on the picture the step before ended on (difference out of 255, step by step: {diff})')
        ti1 = await f.evaluate("PRES.B.findIndex(x=>x.k==='ti'&&x.p===1)"); TI = await f.evaluate(f"PRES.B[{ti1}].d")
        await f.evaluate(f"PRES.go({vb},{d}-.3,null,false)"); await pg.wait_for_timeout(300); before = await f.evaluate(ONE)
        await f.evaluate(f"PRES.go({ti1},{TI}*.2,null,false)"); await pg.wait_for_timeout(300); soon = await f.evaluate(ONE)
        await f.evaluate(f"PRES.go({vb},{d}-.3,null,false)"); await f.evaluate(f"PRES.go({ti1},{TI}*.45,null,false)"); await pg.wait_for_timeout(300); mid = await f.evaluate(ONE)
        await f.evaluate(f"PRES.go({ti1 + 1},.3,null,false)"); await pg.wait_for_timeout(300); after = await f.evaluate(ONE)
        ok(before['phones'][0]['r'] == r0 and mid['vis'] == [0, 1] and mid['stage'] == ['none', '1'] and before['stage'] == ['none', '1'] and after['stage'] == ['none', '1'],
           f'half way through the change both steps are drawn and the page itself neither moves nor fades (steps drawn {mid["vis"]}, page {mid["stage"]})')
        ok(len(mid['phones']) == 2 and mid['phones'][0]['r'] == r0 and mid['phones'][1]['r'] == r0 and after['phones'][0]['r'] == r0 and mid['phones'][0]['o'] == 1,
           f'the phone does not move or fade: before, half way and after it is at {r0} ({[q["r"] for q in mid["phones"]]}, {after["phones"][0]["r"]}; the old phone\'s opacity {mid["phones"][0]["o"]})')
        ok(mid['phones'][1]['x7'] and not mid['phones'][1]['frame'] and 0 < mid['phones'][1]['o'] < 1 and mid['phones'][0]['frame'] and mid['tabs'] == 1,
           f'the new step\'s video fades in inside the same phone: it has no frame or shadow of its own yet, and one Bigger tab shows (opacity {mid["phones"][1]["o"]}, own frame {mid["phones"][1]["frame"]}, tabs {mid["tabs"]})')
        ok(before['card'] == [1] and 0 < soon['card'][0] < 1 and soon['card'][1] == 0 and max(mid['rows'][1]) == 0 and mid['line'].startswith('Step 2 of 7'), f'the card fades away as the title changes, the new instructions are not there yet, and the step line already says step 2 (card {before["card"]} then {soon["card"]}, "{mid["line"]}")')
        ok(after['vis'] == [1] and not after['phones'][0]['x7'] and after['phones'][0]['frame'] and after['phones'][0]['o'] == 1 and after['card'] == [0], f'after the change only step 2 is drawn, with the phone\'s own frame and no card ({after["vis"]}, card {after["card"]})')
        # ---- running: step 3 into step 4, looked at every 40 ms
        v2 = await vd(2); t2 = await tot(2); d2 = await f.evaluate(f"PRES.B[{v2}].d"); E2 = VL + t2; C2 = E2 + TK
        await f.evaluate(f"PRES.go({v2},{d2}-.5,null,true)"); seen = []
        for i in range(45):
            await pg.wait_for_timeout(40); seen.append(await f.evaluate(ONE))
        rects = set(tuple(q['r']) for z in seen for q in z['phones']); stages = set(tuple(z['stage']) for z in seen); both = [z for z in seen if len(z['vis']) == 2]
        ok(len(rects) == 1 and stages == {('none', '1')} and len(both) >= 3 and seen[-1]['k'] == 'vd' and seen[-1]['p'] == 3 and all(any(q['o'] == 1 and q['frame'] for q in z['phones']) for z in seen),
           f'running from step 3 into step 4: the phone is in one place the whole time, there is always one whole phone on the page, and the page never moves ({len(rects)} place, {len(both)} looks during the change, page {sorted(stages)})')
        # ---- Back at the start of a step: the step before, the same way
        v1 = await vd(1); await f.evaluate(f"PRES.go({v1},{VL}+1,null,true)"); await pg.wait_for_timeout(300); await f.click('#nb'); await pg.wait_for_timeout(180); bk = await f.evaluate(ONE)
        ok(bk['k'] == 'vd' and bk['p'] == 0 and bk['vis'] == [0] and all(q['r'] == r0 for q in bk['phones']) and bk['stage'] == ['none', '1'], f'Back at the start of step 2 goes to the END of step 1 (from 7.07; it was its start): the phone stays, the page does not move ({bk["k"]}{bk["p"]}, {[q["r"] for q in bk["phones"]]})')
        # ---- a video made Bigger stays Bigger from step to step
        await f.evaluate(f"PRES.go({vb},{VL}+2,null,true)"); await pg.wait_for_timeout(400); await f.click('.ps .bgb >> visible=true'); await pg.wait_for_timeout(300); g0 = await f.evaluate(ONE)
        await f.evaluate(f"PRES.go({vb},{d}-.4,null,true)"); await pg.wait_for_timeout(700); g1 = await f.evaluate(ONE); await pg.wait_for_timeout(900); g2 = await f.evaluate(ONE)
        ok(g0['bigv'] and g0['phones'][0]['big'] and g2['bigv'] and g2['p'] == 1 and g2['phones'][0]['big'] and g2['phones'][0]['r'] == g0['phones'][0]['r'] and all(q['r'] == g0['phones'][0]['r'] for q in g1['phones']),
           f'a video made Bigger stays Bigger, in the same place, into the next step ({g0["phones"][0]["r"]} then {[q["r"] for q in g1["phones"]]} then {g2["phones"][0]["r"]})')
        await f.click('.ps .bgb >> visible=true'); await pg.wait_for_timeout(300); g3 = await f.evaluate(ONE)
        ok(not g3['bigv'] and g3['phones'][0]['r'] == r0, f'Smaller puts it back where it was ({g3["phones"][0]["r"]})')
        # ---- Pause on the card; Next on the card starts the next step
        await f.evaluate(f"PRES.go({v2},{C2}+2,null,true)"); await pg.wait_for_timeout(300)
        await f.click('#np'); await pg.wait_for_timeout(300); a = await f.evaluate(POS); await pg.wait_for_timeout(2200); b2 = await f.evaluate(POS); s = await f.evaluate(STEP, 2)
        ok(abs(a['t'] - b2['t']) < .05 and s['card'] and s['card']['title'] == TITLES[3] and s['card']['line'] == 'Tap Next to start step 4', f'Pause holds the card, and it says what to tap ({a["t"]} then {b2["t"]}, "{s["card"] and s["card"]["line"]}")')
        await f.click('#nn'); await pg.wait_for_timeout(2300); st = await f.evaluate(POS); pl = await f.evaluate(GOING, 3); s = await f.evaluate(STEP, 3)
        ok(st['k'] == 'vd' and st['p'] == 3 and pl and s['vt'] < 2.2 and not s['card'] and s['head'].startswith('Step 4:'), f'Next on the card starts step 4 from the beginning of its video, with no card first ({st}, video at {s["vt"]} s)')
        # ---- Repeat step 3: once more, on the same page, then on
        await f.evaluate(f"PRES.go({v2},{C2}+2,null,true)"); await pg.wait_for_timeout(350); s = await f.evaluate(STEP, 2)
        await f.click('.ps .rc7 >> visible=true'); await pg.wait_for_timeout(200); mid = await f.evaluate(ONE); m2 = await f.evaluate(STEP, 2); await pg.wait_for_timeout(1700); st = await f.evaluate(POS); z = await f.evaluate(STEP, 2); pl = await f.evaluate(GOING, 2)
        ok(s['done'] == 'Step 3 done' and s['rc'] and s['rc']['t'] == 'Watch again / one more time' and st['k'] == 'vd' and st['p'] == 2 and st['rep'] == -1 and VL - .4 < st['t'] < VL + 2.2 and pl and z['vt'] < 2 and z['rate'] == 1 and not z['card'] and not z['cyc'] and z['head'].startswith('Step 3:'),
           f'on step 3\'s box, Watch again plays step 3 again from the start at its usual speed, with no box and no banner ({s["rc"]}, {st}, video at {z["vt"]} s, speed {z["rate"]})')
        ok(mid['k'] == 'vd' and mid['p'] == 2 and mid['vis'] == [2] and mid['stage'] == ['none', '1'] and mid['phones'][0]['r'] == r0 and 0 < m2['cover'] <= 1 and mid['card'][0] < 1,
           f'it does not leave the page: the card goes and the video dissolves back to its first picture; the phone and the title stay ({mid["k"]}{mid["p"]}, drawn {mid["vis"]}, first picture {m2["cover"]}, card {mid["card"]})')
        await f.evaluate(f"PRES.go({v2},{E2}-.4,null,true)"); await pg.wait_for_timeout(int((.4 + TK + 2) * 1000)); st = await f.evaluate(POS); z = await f.evaluate(STEP, 2)
        ok(st['k'] == 'vd' and st['p'] == 2 and st['rep'] == -1 and z['card'] and z['card']['title'] == TITLES[3] and z['gp'], f'after that one more look the card comes again, with the two choices ({st}, {z["card"] and z["card"]["title"]})')
        # ---- Repeat it slowly, again and again
        await f.click('.ps .rs7 >> visible=true'); await pg.wait_for_timeout(2100); st = await f.evaluate(POS); z = await f.evaluate(STEP, 2); pl = await f.evaluate(GOING, 2)
        ok(st['k'] == 'vd' and st['p'] == 2 and st['rep'] == 2 and pl and not z['card'] and z['cyc'] and z['words'] == 'Repeating slowlyTap Next to move on' and z['fill'] == 0 and z['head'].startswith('Step 3:'),
           f'Watch slowly plays step 3 again; a banner reads Repeating slowly, Tap Next to move on; Next does not fill ({st}, "{z["words"]}", banner {z["cyc"]}, {z["fill"]})')
        for _ in range(120):      # 6.99: its first instruction is typed first (slowly too); measure once the video is moving
            if await f.evaluate(PLAYING) == [2]: break
            await pg.wait_for_timeout(100)
        await pg.wait_for_timeout(300); a = (await f.evaluate(STEP, 2))['vt']; await pg.wait_for_timeout(2000); z2 = await f.evaluate(STEP, 2); moved = z2['vt'] - a
        ok(z2['rate'] == SLOW and SLOW * 2 - .35 < moved < SLOW * 2 + .35, f'it plays slowly: at {z2["rate"]} of its speed, the video moved {moved:.2f} s in 2 s')
        await f.evaluate(f"PRES.go({v2},{E2}-.3,null,true)"); await pg.wait_for_timeout(int((.3 / SLOW + 2.2) * 1000)); rest = await f.evaluate(STEP, 2); rs = await f.evaluate(POS)
        await pg.wait_for_timeout(int((LOOP - 2.2 + 2.2) * 1000)); st = await f.evaluate(POS); z = await f.evaluate(STEP, 2); pl = await f.evaluate(GOING, 2)
        ok(rs['rep'] == 2 and rs['t'] > E2 + 1.5 and not rest['card'] and rest['ticks'] == 3 and rest['cyc'], f'when its video ends there is no card: the ticked instructions rest for {LOOP} s under the banner ({rs}, card {rest["card"]}, ticks {rest["ticks"]})')
        ok(st['k'] == 'vd' and st['p'] == 2 and st['rep'] == 2 and st['t'] < VL + 2.8 and pl and z['vt'] < 2.5 and z['cyc'], f'then the step starts again by itself and does not move on ({st}, video at {z["vt"]} s)')
        await f.evaluate(f"PRES.go({v2},{E2}+{LOOP}-.22,null,false)"); await pg.wait_for_timeout(300); z = await f.evaluate(STEP, 2)
        ok(0 < z['cover'] < 1 and max(z['rowsOp']) < 1, f'starting again is a dissolve, not a jump: the video\'s first picture is fading in over its last, and the instructions are lifting away (picture {z["cover"]}, instructions {z["rowsOp"]})')
        # Next during the rest between rounds
        await f.evaluate(f"PRES.go({v2},{E2}+2.2,null,true)"); await pg.wait_for_timeout(300); await f.click('#nn'); await pg.wait_for_timeout(120); lv = await f.evaluate(ONE); await pg.wait_for_timeout(2200); st = await f.evaluate(POS); z = await f.evaluate(STEP, 3); pl = await f.evaluate(GOING, 3)
        ok(st['p'] == 3 and st['k'] == 'vd' and st['rep'] == -1 and not z['cyc'] and z['words'].startswith('Step 4 of 7') and not z['card'] and pl and z['rate'] == 1 and lv['k'] == 'ti' and len(lv['card']) == 2 and max(lv['card']) == 0,
           f'Next while repeating moves on to step 4, at its usual speed; the banner goes and no card flashes up on the way ({st}, "{z["words"]}", speed {z["rate"]}, card on the way {lv["card"]})')
        await f.evaluate(f"PRES.go({v2},{VL}+2,null,true)"); await pg.wait_for_timeout(700); z3 = await f.evaluate(STEP, 2)
        ok(z3['rate'] == 1, f'step 3 plays at its usual speed when it is next played (speed {z3["rate"]})')
        # ---- Back on the card
        await f.evaluate(f"PRES.go({v2},{C2}+2,null,true)"); await pg.wait_for_timeout(400); await f.click('#nb'); await pg.wait_for_timeout(700); st = await f.evaluate(POS); z = await f.evaluate(STEP, 2)
        ok(st['k'] == 'vd' and st['p'] == 2 and VL + 2 < st['t'] < E2 - .1 and not z['card'] and z['rows'] == 3, f'Back on the card goes back to the step\'s last instruction: the card goes, the instructions return ({st}, rows {z["rows"]})')
        # ---- the last step has the card too
        v6 = await vd(6); t6 = await tot(6); await f.evaluate(f"PRES.go({v6},{VL}+{t6}+{TK}+2,null,true)"); await pg.wait_for_timeout(400); z = await f.evaluate(STEP, 6)
        ok(z['card'] and z['card']['label'] == 'Up next' and z['card']['title'] == 'Finish' and z['card']['line'] == 'Finishes in a moment' and z['done'] == 'Step 7 done' and z['rc'] and z['rc']['t'] == 'Watch again / one more time' and z['rs'], f'step 7 ends with the same box: Step 7 done, Up next, Finish, and Watch again / Watch slowly ({z["card"]}, {z["rc"]})')
        await pg.wait_for_timeout(int((CD - 2.4 + 1.2) * 1000)); st = await f.evaluate(POS)
        ok(st['k'] == 'end', f'then the last screen comes by itself ({st})')
        # ---- Next only, from the opening to the last screen
        await f.evaluate("PRES.go(0,PRES.B[0].w+1,null,true)"); await pg.wait_for_timeout(400); walk = []
        for i in range(70):
            await f.click('#nn'); await pg.wait_for_timeout(330); st = await f.evaluate(POS); walk.append(st['k'] + str(st['p']))
            if st['k'] == 'end': break
        ok(walk[-1] == 'end6' and not any(k.startswith('q') for k in walk), f'Next alone goes through every step to the last screen, with no question ({len(walk)} taps)')
        await pg.wait_for_timeout(3600); e = await f.evaluate(END)
        ok(e['head'] == 'That’s how to sign in' and e['sub'] == 'All 7 steps' and e['ticks'] == 7 and e['buttons'] == ['Watch again', 'Finish', 'Still can’t sign in? Get help'], f'the last screen: That’s how to sign in, seven ticks, Watch again, Finish, Still can’t sign in? Get help ({e})')
        await f.click('#ag .go.help6'); await pg.wait_for_timeout(1500); cur = await pg.evaluate("(document.querySelector('.screen.on')||{}).id")
        ok(cur == 'signin', f'Still can’t sign in? Get help opens the Sign-in troubleshooter (from 7.07; it was Troubleshooting) ({cur})')
        ok(not errs, f'no script errors ({errs})'); await c.close()
        # ---- coming back later
        c, pg, f, errs = await open_guide(b, 414, 715)
        for s_ in (0, 1):
            v = await f.evaluate(f"PRES.B.findIndex(x=>x.k==='vd'&&x.p==={s_})"); dd = await f.evaluate(f"PRES.B[{v}].d"); await f.evaluate(f"PRES.go({v},{dd}-1.2,null,true)"); await pg.wait_for_timeout(700)
        await f.evaluate("PRES.go(PRES.B.findIndex(x=>x.k==='vd'&&x.p===2),6,null,true)"); await pg.wait_for_timeout(600)
        await pg.reload(); await pg.wait_for_timeout(4000)
        f = await (await pg.query_selector('#hsi-ov iframe')).content_frame(); await pg.wait_for_timeout(2500)
        r = await f.evaluate("()=>({head:document.querySelector('#ag .ag-h').textContent.trim(), ticks:[...document.querySelectorAll('#ag .ag-i .dn')].filter(e=>parseFloat(e.style.opacity||0)>.9).length, cont:getComputedStyle(document.querySelector('.go.cont')).visibility})")
        if r['cont'] == 'visible': await f.click('#ag .go.cont'); await pg.wait_for_timeout(2600)
        st = await f.evaluate(POS); s = await f.evaluate(STEP, 2); pl = await f.evaluate(GOING, 2)
        ok(r['head'].lower() == 'account sign in' and r['ticks'] == 2 and st['p'] == 2 and st['k'] == 'vd' and st['t'] < 4 and not s['card'] and pl and s['vt'] < 2.5, f'after closing and reopening: steps 1 and 2 are ticked and Carry on starts step 3 from its beginning ({r}, {st}, video at {s["vt"]} s)')
        ok(not errs, f'no script errors after reopening ({errs})'); await c.close()
        # ---- it fits; the video has not changed size
        for nm, w, h in SIZES:
            c, pg, f, errs = await open_guide(b, w, h); bad = []; offs = set(); phs = set(); tops = set(); place = set()
            hit = lambda A, Bx: not (A[0] + A[2] <= Bx[0] or Bx[0] + Bx[2] <= A[0] or A[1] + A[3] <= Bx[1] or Bx[1] + Bx[3] <= A[1])
            w0 = await f.evaluate("PRES.B[0].w"); await f.evaluate(f"PRES.go(0,{w0}+1,null,false)"); await pg.wait_for_timeout(600); o = await f.evaluate(OPEN)
            if o['room'] < 12 or o['wide'] > 0 or not o['card']: bad.append(('opening', o))
            vrec = None
            for s_ in range(7):
                v = await f.evaluate(f"PRES.B.findIndex(x=>x.k==='vd'&&x.p==={s_})"); tt = await f.evaluate(f"PRES.total({s_})"); E = VL + tt
                await f.evaluate(f"PRES.go({v},{E}+{TK}+2.2,null,false)"); await pg.wait_for_timeout(450); a = await f.evaluate(STEP, s_)
                cr = a['card'] and a['card']['r']; phs.add(tuple(a['phone'])); bx = a['box']; tops.add(bx[1] if bx else None)
                if not cr or not bx or a['card']['title'] != TITLES[s_ + 1] or a['done'] != 'Step ' + str(s_ + 1) + ' done' or bx[1] != a['phone'][1] or bx[0] + bx[2] > a['phone'][0] - 6 or a['wide'] > 0 or a['rows'] != 0: bad.append((s_ + 1, 'box', bx, a['done'], a['card'], a['phone'], a['rows']))
                if (not a['rc'] or not a['rs'] or a['rc']['t'] != 'Watch again / one more time' or a['rs']['t'] != 'Watch slowly / on repeat' or a['rc']['r'][3] < 44 or a['rs']['r'][3] < 44
                        or (bx and (bx[1] + bx[3] > a['colBottom'] or bx[1] + bx[3] > a['labelTop'] - 8)) or min(a['spare']) < .04): bad.append((s_ + 1, 'the two buttons', bx, a['rc'], a['rs'], 'column ends', a['colBottom'], 'step line', a['labelTop'], 'room to spare', a['spare']))
                place.add((tuple(bx or []), tuple(a['rc']['r']) if a['rc'] else None, tuple(a['rs']['r']) if a['rs'] else None))
                await f.evaluate(f"PRES.go({v},{E}+{TK}+2.2,null,true)"); await pg.wait_for_timeout(350); a2 = await f.evaluate(STEP, s_)   # playing: the same places
                place.add((tuple(a2['box'] or []), tuple(a2['rc']['r']) if a2['rc'] else None, tuple(a2['rs']['r']) if a2['rs'] else None))
                await f.evaluate(f"PRES.go({v},{VL}+3,null,false)"); await pg.wait_for_timeout(450); z = await f.evaluate(STEP, s_)
                phs.add(tuple(z['phone']))
                if z['wa'] or not z['pillGone'] or z['wide'] > 0 or z['card']: bad.append((s_ + 1, 'while it plays: a button on the video or above Next, or a card', z['wa'], z['pillGone'], z['card']))
                # the banner while this step repeats (measured paused, at the rest between rounds: Paused shows in its place then, but it keeps its place)
                await f.evaluate(f"PRES.go({v},{E}+.6,null,false); PRES.state.rep={s_}; PRES.render()"); await pg.wait_for_timeout(300); y = await f.evaluate(STEP, s_); ln = y['line']; offs.add(tuple(ln))
                if (not y['cyc'] or y['card'] or y['clipped'] or ln[0] + ln[2] > w - 8 or ln[1] < y['biggerBottom'] + 4 or ln[1] < y['listBottom'] + 4 or ln[1] + ln[3] > y['bars'] - 2): bad.append((s_ + 1, 'the banner', ln, 'card', y['card'], 'clipped', y['clipped'], 'Bigger tab ends', y['biggerBottom'], 'instructions end', y['listBottom'], 'bars', y['bars']))
                await f.evaluate("PRES.state.rep=-1; PRES.render()")
                vrec = z['video'] if s_ == 0 else vrec
            # the video made Bigger: the card sits on the large video; the banner is clear of it and of its Smaller tab
            v0 = await f.evaluate("PRES.B.findIndex(x=>x.k==='vd'&&x.p===0)"); t0_ = await f.evaluate("PRES.total(0)"); await f.evaluate(f"PRES.go({v0},{VL}+2,null,false)"); await pg.wait_for_timeout(300); await f.click('.ps .bgb >> visible=true'); await pg.wait_for_timeout(450)
            TAB = "(()=>{var e=[...document.querySelectorAll('.ps .bgb')].filter(function(b){return getComputedStyle(b).visibility==='visible'})[0], r=e.getBoundingClientRect(); return [Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height)]})()"
            await f.evaluate(f"PRES.go({v0},{VL}+{t0_}+{TK}+2.2,null,false)"); await pg.wait_for_timeout(500); g = await f.evaluate(STEP, 0); tab = await f.evaluate(TAB); bx = g['box']; ph = g['phone']
            if (not bx or not g['card'] or not g['rc'] or not g['rs'] or bx[0] < ph[0] + 8 or bx[0] + bx[2] > ph[0] + ph[2] - 8 or bx[1] < ph[1] + 8 or bx[1] + bx[3] > tab[1] - 6 or g['rc']['r'][3] < 44 or g['rs']['r'][3] < 44 or g['play'] or hit(bx, g['line'])):
                bad.append(('Bigger: the card on the large video', bx, 'large video', ph, 'Smaller tab', tab, g['rc'], g['rs'], 'play button', g['play']))
            await f.evaluate(f"PRES.go({v0},{VL}+2,null,false); PRES.state.rep=0; PRES.render()"); await pg.wait_for_timeout(250); g = await f.evaluate(STEP, 0); tab = await f.evaluate(TAB)
            if not g['cyc'] or hit(g['line'], g['phone']) or hit(g['line'], tab) or g['clipped']: bad.append(('Bigger: the banner', g['line'], 'large video', g['phone'], 'Smaller tab', tab))
            await f.evaluate("PRES.state.rep=-1; PRES.render()"); await f.click('.ps .bgb >> visible=true'); await pg.wait_for_timeout(300)
            await f.evaluate("PRES.go(PRES.B.length-1,6,null,false)"); await pg.wait_for_timeout(700); e = await f.evaluate(END)
            if e['room'] < 8 or e['wide'] > 0 or e['small'] < 44: bad.append(('end', e))
            if len(offs) != 1: bad.append(('the banner is not in the same place on every step', sorted(offs, key=str)))
            if len(phs) != 1: bad.append(('the phone is not in the same place on every step', sorted(phs)))
            if len(tops) != 1: bad.append(('the box does not start at the same height on every step', sorted(tops, key=str)))
            if len(place) != 1: bad.append(('the box or its buttons are not in the same place on every step, playing and paused', sorted(place, key=str)))
            ok(not bad, f'{nm} {w}x{h}: the opening, the seven boxes and the last screen fit; nothing too wide; the box is level with the phone, and it and its two buttons are in the same place on every step, playing or paused; every line of words in it has room to spare; each button at least 44 px tall; the box inside the left column and clear of the step line; the phone in the same place on every step, playing or not; nothing but the Bigger tab on the video; the banner in the same place on every step, clear of the instructions, the Bigger tab and the small bars; with the video made Bigger the box sits inside the large video, above its Smaller tab, and the banner is clear of both {bad}')
            print(f'   {nm}: the step video is at (left, top, width, height) {vrec}'); await c.close()
        await b.close()
    print(f'\n{N[0]} of {N[1]} passed'); sys.exit(0 if N[0] == N[1] else 1)
asyncio.run(main())
