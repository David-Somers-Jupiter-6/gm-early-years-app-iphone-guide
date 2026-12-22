#!/usr/bin/env python3
"""Mock-up 6.72 (6.71 with Repeat): How to sign in on one page. The phone stays where it is from the first step to the last; each
step's video carries on inside it from the picture the step before ended on; only the words change. Each step: a card
before it (Up next, its name, a bar), the step itself, then on to the next step by itself.
Repeat: a button above Next that is always there, and a Repeat step n button under each Up next card. A step that
repeats plays again and again until Next (or Repeat again). The Watch again label on the video has gone.
Checked at the iPhone 11's two sizes and at David's own phone: his iPhone 11 is set to Display Zoom, so the guide is
375 wide on it (about 375x676 in Safari). Real Safari breaks the instructions onto more lines than Chromium does.
usage: python3 scripts/check_demo_672.py http://127.0.0.1:PORT/preview/mockup-6.72.html
Serve the repository over http with Range support (the videos need it)."""
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1]
SIZES = [('iPhone 11 Safari', 414, 715), ('iPhone 11 Home Screen', 414, 848), ('David’s iPhone 11 (Display Zoom) Safari', 375, 676)]
N = [0, 0]
def ok(c, m):
    N[1] += 1; N[0] += 1 if c else 0; print(('PASS ' if c else 'FAIL ') + m)
TITLES = ['Open your Activation Link', 'Sign in with NHS login', 'Email and password', 'Enter the security code', 'Trust this device', 'Enter your App code', 'You are signed in']
SHOWN = """function shown(e){ if(!e) return false; var r=e.getBoundingClientRect(), c=getComputedStyle(e); if(r.width<2||r.height<2||c.visibility!=='visible') return false;
   for(var n=e;n&&n.nodeType===1;n=n.parentElement){ if(parseFloat(getComputedStyle(n).opacity)<.5) return false; } return true; }
  function rc(e){ var r=e.getBoundingClientRect(); return [Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height)]; }"""
POS = "()=>{var s=PRES.state,x=PRES.B[s.b];return {k:x.k,p:x.p,t:+s.t.toFixed(2),play:!!s.play,rep:s.rep}}"
PLAYING = "()=>[...document.querySelectorAll('video')].map((v,i)=>v.paused?-1:i).filter(i=>i>=0)"
OPEN = "()=>{" + SHOWN + """ var pre=document.getElementById('pre'), c=pre.querySelector('.o7-card'), nn=document.getElementById('nn');
  return {sub:pre.querySelector('.hs span').textContent.trim(), pts:[...pre.querySelectorAll('.pr-x .vh')].map(e=>e.textContent), marks:[...pre.querySelectorAll('.pr-p')].map(li=>li.querySelectorAll('.ty mark').length),
          card:shown(c)?c.textContent.trim():null, line:shown(document.querySelector('#pg .pg-t')), ring:document.documentElement.classList.contains('cue'),
          room:Math.round(nn.getBoundingClientRect().top-c.getBoundingClientRect().bottom), wide:document.documentElement.scrollWidth-innerWidth}; }"""
STEP = "(p)=>{" + SHOWN + """ var ps=document.querySelectorAll('.ps')[p], vd=ps.querySelector('.vd'), card=ps.querySelector('.in6 .up'), ph=ps.querySelector('.phn'), V=ps.querySelector('video'), wa=ps.querySelector('.wa7'), np=document.getElementById('np'), rp=document.getElementById('rp7'), rcb=ps.querySelector('.rc7'), lt=document.querySelector('#pg .pg-t'), rg=document.createRange(); rg.selectNodeContents(lt);
  var tr=rg.getBoundingClientRect(), lb=lt.getBoundingClientRect(), pr_=rp.getBoundingClientRect(), cx=pr_.left+pr_.width/2, up=0, dn=0;
  while(up<30&&document.elementFromPoint(cx,pr_.top-up-1)===rp) up++; while(dn<30&&document.elementFromPoint(cx,pr_.bottom+dn)===rp) dn++;
  var rows=[...ps.querySelectorAll('li.ti')], low=0; rows.forEach(function(li){ if(shown(li)) low=Math.max(low,li.getBoundingClientRect().bottom); });
  return {card:shown(card)?{label:card.querySelector('.up-l').textContent.trim(),title:card.querySelector('.up-t').textContent.trim(),line:card.querySelector('.up-s').textContent.trim(),num:!!card.querySelector('.up-n'),
            fill:parseFloat((card.querySelector('.up-b i').style.transform||'').replace('scaleX(','')||0), r:rc(card)}:null,
          rows:rows.filter(shown).length, ticks:rows.filter(function(li){ var d=li.querySelector('.tn .dn'); return d&&parseFloat(d.style.opacity||0)>.9; }).length, listBottom:Math.round(low),
          phone:rc(ph), video:rc(V), vt:+V.currentTime.toFixed(2), vpaused:V.paused, bigger:shown(ps.querySelector('.bgb')), biggerTop:Math.round(ps.querySelector('.bgb').getBoundingClientRect().top), biggerBottom:Math.round(ps.querySelector('.bgb').getBoundingClientRect().bottom),
          label:shown(document.querySelector('#pg .pg-t')), labelTop:Math.round(document.querySelector('#pg .pg-t').getBoundingClientRect().top), low:document.documentElement.classList.contains('walow'), bars:Math.round(document.querySelector('#pg .pg-bars').getBoundingClientRect().top), colBottom:Math.round(vd.getBoundingClientRect().bottom),
          wa:shown(wa)?{t:wa.textContent.trim(), r:rc(wa)}:null,
          pill:shown(rp)?{t:rp.textContent.trim(), r:rc(rp), on:rp.classList.contains('on'), pressed:rp.getAttribute('aria-pressed'), say:rp.getAttribute('aria-label'), tap:Math.round(pr_.height+up+dn)}:null,
          rc:shown(rcb)?{t:rcb.textContent.replace(/\u00a0/g,' ').trim(), r:rc(rcb)}:null, words:lt.textContent, textRight:Math.round(tr.right), lineRight:Math.round(lb.right), listRight:Math.round(Math.max.apply(null,[0].concat(rows.filter(shown).map(function(li){return li.getBoundingClientRect().right})))),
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
          title:vis.map(function(i){ return all[i].querySelector('.hh .vh').textContent; }), tabs:[...document.querySelectorAll('.bgb')].filter(shown).length,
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
        kinds = await f.evaluate("PRES.B.map(x=>x.k)"); VL = await f.evaluate("(()=>{var b=PRES.B.findIndex(x=>x.k==='vd'); PRES.go(b,0,null,false); return PRES.VL})()"); HOLD = await f.evaluate("PRES.HOLD"); LOOP = await f.evaluate("PRES.LOOP")
        ok('q' not in kinds and 'hv' not in kinds and kinds.count('vd') == 7 and kinds.count('ti') == 7 and kinds[-1] == 'end', f'the running order is seven steps and the last screen: no question, no separate "Step done" screen ({len(kinds)} blocks)')
        # ---- the opening
        w0 = await f.evaluate("PRES.B[0].w"); await f.evaluate(f"PRES.go(0,{w0}+1,null,true)"); await pg.wait_for_timeout(700); o = await f.evaluate(OPEN)
        ok(o['sub'].lower() == '3 things to know' and len(o['pts']) == 3 and o['marks'] == [1, 1, 1], f'the opening has three points with one highlight each ({o["sub"]}, {o["marks"]})')
        ok(o['pts'] == ['There are 7 short steps. Watch each one, then do the same on your phone.', 'Each step moves on by itself. Tap Pause if you need more time.', 'Have ready: your Activation Link text, and your NHS login email and password.'], f'the three points read as agreed ({o["pts"]})')
        ok(o['card'] == 'When you’re ready, tap Next to start.' and not o['line'] and o['ring'], f'one card under the points says When you’re ready, tap Next to start; no line above the buttons; Next has its ring ({o["card"]}, line {o["line"]}, ring {o["ring"]})')
        # ---- step 1: the card, then the step, then step 2: no taps after the first
        await f.click('#nn'); await pg.wait_for_timeout(2300); st = await f.evaluate(POS); s = await f.evaluate(STEP, 0); pl = await f.evaluate(PLAYING)
        ok(st['k'] == 'vd' and st['p'] == 0 and s['card'] and s['card']['label'] == 'Up next' and s['card']['title'] == TITLES[0] and s['card']['line'] == 'Starts in a moment' and not s['card']['num'] and 0 < s['card']['fill'] < 1,
           f'before step 1: a card reads Up next, Open your Activation Link, Starts in a moment, with a bar filling and no number ({s["card"]})')
        ok(s['card'] and s['card']['r'][1] == s['phone'][1] and s['rows'] == 0 and pl == [] and s['vt'] < .3, f'the card is level with the phone, the instructions are not shown yet and the phone is still (card top {s["card"] and s["card"]["r"][1]}, phone top {s["phone"][1]}, rows {s["rows"]}, playing {pl})')
        ok(s['bigger'] and s['label'] and s['fill'] == 0 and s['mid'] == 'Pause' and s['next'] == 'Next', f'while the card shows: the Bigger tab and the step line stay, Next does not fill, the middle button is Pause ({s["bigger"]}, {s["label"]}, {s["fill"]}, {s["mid"]})')
        await pg.wait_for_timeout(4700); st = await f.evaluate(POS); s = await f.evaluate(STEP, 0); pl = await f.evaluate(PLAYING)
        ok(not s['card'] and s['rows'] == 3 and pl == [0] and s['bigger'] and s['label'], f'then the card goes, the three instructions show, the video plays, Bigger and the line still there ({st}, rows {s["rows"]}, playing {pl})')
        vb = await f.evaluate("PRES.B.findIndex(x=>x.k==='vd'&&x.p===0)"); d = await f.evaluate(f"PRES.B[{vb}].d")
        await f.evaluate(f"PRES.go({vb},{d}-5.5,null,true)"); seen = []; done = None; card2 = None
        for i in range(34):
            await pg.wait_for_timeout(500); st = await f.evaluate(POS); seen.append(st['k'] + str(st['p']))
            if st['k'] == 'vd' and st['p'] == 0 and st['t'] > d - 1.6 and done is None: done = await f.evaluate(STEP, 0)
            if st['k'] == 'vd' and st['p'] == 1 and 1.5 < st['t'] < 3 and card2 is None: card2 = await f.evaluate(STEP, 1)
            if st['k'] == 'vd' and st['p'] == 1 and st['t'] > VL + 1.2: break
        pl = await f.evaluate(PLAYING); order = [k for i, k in enumerate(seen) if i == 0 or seen[i - 1] != k]
        ok(order in (['vd0', 'ti1', 'vd1'], ['vd0', 'vd1']) and pl == [1], f'step 1 (16.0 s, the one that stuck) ends and step 2 starts by itself, with no tap ({order}, playing {pl})')
        ok(done and done['ticks'] == 3 and not done['wa'] and done['label'] and done['pill'] and done['pill']['t'] == 'Repeat' and not done['pill']['on'] and 0 < done['fill'] < 1 and not done['card'],
           f'after step 1: three ticks, the step line shows, Repeat is above Next, nothing sits on the video, Next filling ({done and (done["ticks"], done["pill"], done["wa"], done["fill"])})')
        ok(card2 and card2['card'] and card2['card']['title'] == TITLES[1] and card2['card']['label'] == 'Up next' and card2['rows'] == 0 and card2['phone'] == done['phone'] and card2['label'] and not card2['wa']
           and card2['rc'] and card2['rc']['t'] == 'Repeat step 1' and card2['rc']['r'][3] >= 44 and card2['rc']['r'][1] >= card2['card']['r'][1] + card2['card']['r'][3] + 6 and card2['rc']['r'][0] + card2['rc']['r'][2] <= card2['phone'][0] - 6,
           f'before step 2: the same card, for Sign in with NHS login, and under it a button Repeat step 1; the phone is in the same place ({card2 and card2["card"]}, {card2 and card2["rc"]}, {card2 and card2["phone"]})')
        # ---- 6.71: one page. The change from step 1 to step 2, held still half way
        vids = await f.evaluate("[...document.querySelectorAll('.ps video')].map(v=>v.getAttribute('src').replace(/^.*\\//,'').replace(/\\.mp4.*$/,''))")
        diff = await pg.evaluate(SAME, vids)
        ok(len(diff) == 6 and max(diff) < 6, f'each step\'s video starts on the picture the step before ended on (difference out of 255, step by step: {diff})')
        ti1 = await f.evaluate("PRES.B.findIndex(x=>x.k==='ti'&&x.p===1)"); TI = await f.evaluate(f"PRES.B[{ti1}].d")
        await f.evaluate(f"PRES.go({vb},{d}-.3,null,false)"); await pg.wait_for_timeout(300); before = await f.evaluate(ONE)
        await f.evaluate(f"PRES.go({ti1},{TI}*.45,null,false)"); await pg.wait_for_timeout(300); mid = await f.evaluate(ONE)
        await f.evaluate(f"PRES.go({ti1 + 1},.3,null,false)"); await pg.wait_for_timeout(300); after = await f.evaluate(ONE)
        r0 = before['phones'][0]['r']
        ok(mid['vis'] == [0, 1] and mid['stage'] == ['none', '1'] and before['stage'] == ['none', '1'] and after['stage'] == ['none', '1'],
           f'half way through the change both steps are drawn and the page itself neither moves nor fades (steps drawn {mid["vis"]}, page {mid["stage"]})')
        ok(len(mid['phones']) == 2 and mid['phones'][0]['r'] == r0 and mid['phones'][1]['r'] == r0 and after['phones'][0]['r'] == r0 and mid['phones'][0]['o'] == 1,
           f'the phone does not move or fade: before, half way and after it is at {r0} ({[q["r"] for q in mid["phones"]]}, {after["phones"][0]["r"]}; the old phone\'s opacity {mid["phones"][0]["o"]})')
        ok(mid['phones'][1]['x7'] and not mid['phones'][1]['frame'] and 0 < mid['phones'][1]['o'] < 1 and mid['phones'][0]['frame'] and mid['tabs'] == 1,
           f'the new step\'s video fades in inside the same phone: it has no frame or shadow of its own yet, and one Bigger tab shows (opacity {mid["phones"][1]["o"]}, own frame {mid["phones"][1]["frame"]}, tabs {mid["tabs"]})')
        ok(max(mid['rows'][0]) < 1 and max(mid['rows'][1]) == 0 and mid['line'].startswith('Step 2 of 7'), f'the old instructions are leaving, the new ones are not there yet, and the step line already says step 2 ({mid["rows"]}, "{mid["line"]}")')
        ok(after['vis'] == [1] and not after['phones'][0]['x7'] and after['phones'][0]['frame'] and after['phones'][0]['o'] == 1, f'after the change only step 2 is drawn, with the phone\'s own frame ({after["vis"]}, {after["phones"]})')
        # ---- running: step 3 into step 4, looked at every 40 ms
        v2 = await f.evaluate("PRES.B.findIndex(x=>x.k==='vd'&&x.p===2)"); d2 = await f.evaluate(f"PRES.B[{v2}].d"); await f.evaluate(f"PRES.go({v2},{d2}-.5,null,true)"); seen = []
        for i in range(45):
            await pg.wait_for_timeout(40); seen.append(await f.evaluate(ONE))
        rects = set(tuple(q['r']) for z in seen for q in z['phones']); stages = set(tuple(z['stage']) for z in seen); both = [z for z in seen if len(z['vis']) == 2]
        ok(len(rects) == 1 and stages == {('none', '1')} and len(both) >= 3 and seen[-1]['k'] == 'vd' and seen[-1]['p'] == 3 and all(any(q['o'] == 1 and q['frame'] for q in z['phones']) for z in seen),
           f'running from step 3 into step 4: the phone is in one place the whole time, there is always one whole phone on the page, and the page never moves ({len(rects)} place, {len(both)} looks during the change, page {sorted(stages)})')
        # ---- Back to the step before: the same, the other way
        v1 = await f.evaluate("PRES.B.findIndex(x=>x.k==='vd'&&x.p===1)"); await f.evaluate(f"PRES.go({v1},4.4,null,true)"); await pg.wait_for_timeout(300); await f.click('#nb'); await pg.wait_for_timeout(180); bk = await f.evaluate(ONE)
        ok(bk['k'] == 'ti' and bk['p'] == 0 and bk['vis'] == [0, 1] and all(q['r'] == r0 for q in bk['phones']) and bk['stage'] == ['none', '1'], f'Back at the start of step 2 goes to step 1 the same way: the phone stays, the page does not move ({bk["k"]}{bk["p"]}, {[q["r"] for q in bk["phones"]]})')
        # ---- a video made Bigger stays Bigger from step to step
        await f.evaluate(f"PRES.go({vb},{VL}+2,null,true)"); await pg.wait_for_timeout(400); await f.click('.ps .bgb >> visible=true'); await pg.wait_for_timeout(300); g0 = await f.evaluate(ONE)
        await f.evaluate(f"PRES.go({vb},{d}-.4,null,true)"); await pg.wait_for_timeout(700); g1 = await f.evaluate(ONE); await pg.wait_for_timeout(900); g2 = await f.evaluate(ONE)
        ok(g0['bigv'] and g0['phones'][0]['big'] and g2['bigv'] and g2['p'] == 1 and g2['phones'][0]['big'] and g2['phones'][0]['r'] == g0['phones'][0]['r'] and all(q['r'] == g0['phones'][0]['r'] for q in g1['phones']),
           f'a video made Bigger stays Bigger, in the same place, into the next step ({g0["phones"][0]["r"]} then {[q["r"] for q in g1["phones"]]} then {g2["phones"][0]["r"]})')
        await f.click('.ps .bgb >> visible=true'); await pg.wait_for_timeout(300); g3 = await f.evaluate(ONE)
        ok(not g3['bigv'] and g3['phones'][0]['r'] == r0, f'Smaller puts it back where it was ({g3["phones"][0]["r"]})')
        # ---- Pause on the card; Next on the card starts the step
        vb3 = await f.evaluate("PRES.B.findIndex(x=>x.k==='vd'&&x.p===2)"); await f.evaluate(f"PRES.go({vb3},1.5,null,true)"); await pg.wait_for_timeout(300)
        await f.click('#np'); await pg.wait_for_timeout(300); a = await f.evaluate(POS); await pg.wait_for_timeout(2200); b2 = await f.evaluate(POS); s = await f.evaluate(STEP, 2)
        ok(abs(a['t'] - b2['t']) < .05 and s['card'] and s['card']['line'] == 'Tap Next to start step 3', f'Pause holds the card, and it says what to tap ({a["t"]} then {b2["t"]}, "{s["card"] and s["card"]["line"]}")')
        await f.click('#nn'); await pg.wait_for_timeout(1800); st = await f.evaluate(POS); pl = await f.evaluate(PLAYING); s = await f.evaluate(STEP, 2)
        ok(st['k'] == 'vd' and st['p'] == 2 and pl == [2] and s['vt'] < 2.2 and not s['card'], f'Next on the card starts step 3 from the beginning of its video ({st}, video at {s["vt"]} s)')
        # ---- 6.72: Repeat
        v4 = await f.evaluate("PRES.B.findIndex(x=>x.k==='vd'&&x.p===3)"); d3 = await f.evaluate(f"PRES.B[{vb3}].d"); E3 = d3 - HOLD
        await f.evaluate(f"PRES.go({vb},2,null,true)"); await pg.wait_for_timeout(350); s1 = await f.evaluate(STEP, 0)
        ok(s1['card'] and not s1['rc'] and s1['pill'], f'step 1\'s card has no Repeat step button (there is no step before it); the Repeat button above Next is there ({s1["rc"]}, {s1["pill"]})')
        await f.evaluate(f"PRES.go({v4},2,null,true)"); await pg.wait_for_timeout(350); s = await f.evaluate(STEP, 3)
        await f.click('.ps .rc7 >> visible=true'); await pg.wait_for_timeout(200); mid = await f.evaluate(ONE); await pg.wait_for_timeout(1500); st = await f.evaluate(POS); z = await f.evaluate(STEP, 2); pl = await f.evaluate(PLAYING)
        ok(s['rc'] and s['rc']['t'] == 'Repeat step 3' and st['k'] == 'vd' and st['p'] == 2 and st['rep'] == 2 and VL - .4 < st['t'] < VL + 2 and pl == [2] and z['vt'] < 1.8 and not z['card'],
           f'on step 4\'s card, Repeat step 3 goes back to step 3 and plays it from the start, without its card ({s["rc"]}, {st}, video at {z["vt"]} s)')
        ok(mid['k'] == 'ti' and mid['p'] == 2 and mid['stage'] == ['none', '1'] and all(q['r'] == r0 for q in mid['phones']), f'going back to it is the same smooth change: the phone stays, the page does not move ({mid["k"]}{mid["p"]}, {[q["r"] for q in mid["phones"]]})')
        ok(z['pill'] and z['pill']['on'] and z['pill']['pressed'] == 'true' and z['words'] == 'RepeatingTap Next to move on' and z['fill'] == 0,
           f'while it repeats: the Repeat button is filled, the step line reads Repeating, Tap Next to move on, and Next does not fill ({z["pill"]}, "{z["words"]}", {z["fill"]})')
        await f.evaluate(f"PRES.go({vb3},{E3}-.5,null,true)"); await pg.wait_for_timeout(int((.5 + LOOP + 1.6) * 1000)); st = await f.evaluate(POS); z = await f.evaluate(STEP, 2); pl = await f.evaluate(PLAYING)
        ok(st['k'] == 'vd' and st['p'] == 2 and st['rep'] == 2 and st['t'] < VL + 2.5 and pl == [2] and z['vt'] < 2.5, f'when its video ends, the step starts again by itself and does not move on ({st}, video at {z["vt"]} s)')
        await f.evaluate(f"PRES.go({vb3},{E3}+{LOOP}-.22,null,false)"); await pg.wait_for_timeout(300); z = await f.evaluate(STEP, 2)
        ok(0 < z['cover'] < 1 and max(z['rowsOp']) < 1, f'starting again is a dissolve, not a jump: the video\'s first picture is fading in over its last, and the instructions are lifting away (picture {z["cover"]}, instructions {z["rowsOp"]})')
        await f.evaluate(f"PRES.go({vb3},{VL}+3,null,true)"); await pg.wait_for_timeout(300); await f.click('#nn'); await pg.wait_for_timeout(1300); st = await f.evaluate(POS); z = await f.evaluate(STEP, 3)
        ok(st['p'] == 3 and st['rep'] == -1 and z['pill'] and not z['pill']['on'] and z['words'].startswith('Step 4 of 7') and z['card'], f'Next while repeating moves on to step 4 and Repeat is off again ({st}, {z["pill"]}, "{z["words"]}")')
        # the Repeat button above Next
        await f.evaluate(f"PRES.go({vb3},{VL}+4,null,true)"); await pg.wait_for_timeout(400); a = await f.evaluate(POS); await f.click('#rp7'); await pg.wait_for_timeout(500); b2 = await f.evaluate(POS); z = await f.evaluate(STEP, 2)
        ok(b2['rep'] == 2 and b2['t'] > a['t'] and z['vt'] > 3.5 and z['pill']['on'], f'Repeat tapped while a step plays turns Repeat on and the step carries on from where it was ({a["t"]} then {b2["t"]}, video at {z["vt"]} s)')
        await f.click('#rp7'); await pg.wait_for_timeout(300); st = await f.evaluate(POS); z = await f.evaluate(STEP, 2)
        ok(st['rep'] == -1 and not z['pill']['on'] and z['pill']['pressed'] == 'false' and z['words'].startswith('Step 3 of 7'), f'Repeat tapped again turns it off ({st}, {z["pill"]})')
        await f.evaluate(f"PRES.go({vb3},{E3}+1.1,null,true)"); await pg.wait_for_timeout(300); await f.click('#rp7'); await pg.wait_for_timeout(1900); st = await f.evaluate(POS); z = await f.evaluate(STEP, 2); pl = await f.evaluate(PLAYING)
        ok(st['k'] == 'vd' and st['p'] == 2 and st['rep'] == 2 and st['t'] < VL + 2.5 and pl == [2] and z['vt'] < 2.5, f'Repeat tapped after a step\'s video has ended starts the step again at once ({st}, video at {z["vt"]} s)')
        await f.click('#rp7'); await f.evaluate(f"PRES.go({v4},2,null,true)"); await pg.wait_for_timeout(350); z = await f.evaluate(STEP, 3); await f.click('#rp7'); await pg.wait_for_timeout(1500); st = await f.evaluate(POS)
        ok(z['pill']['say'] == 'Repeat step 3' and st['k'] == 'vd' and st['p'] == 2 and st['rep'] == 2, f'on a card, the Repeat button above Next does the same as the card\'s own button: it repeats the step just watched ("{z["pill"]["say"]}", {st})')
        v7 = await f.evaluate("PRES.B.findIndex(x=>x.k==='vd'&&x.p===6)"); await f.evaluate(f"PRES.go({v7},{VL}+3,null,true)"); await pg.wait_for_timeout(300); await f.click('#rp7'); await pg.wait_for_timeout(200); await f.click('#nn'); await pg.wait_for_timeout(500); st = await f.evaluate(POS)
        ok(st['k'] == 'end', f'repeating the last step, Next goes to the last screen ({st})')
        # ---- Back
        await f.evaluate(f"PRES.go({vb3},{d3}-1.5,null,true)"); await pg.wait_for_timeout(400); await f.click('#nb'); await pg.wait_for_timeout(600); st = await f.evaluate(POS)
        ok(st['k'] == 'vd' and st['p'] == 2 and VL + 2 < st['t'] < d3 - HOLD - .1, f'Back at the end of a step goes back to its last instruction ({st})')
        # ---- Next only, from the opening to the last screen
        await f.evaluate("PRES.go(0,PRES.B[0].w+1,null,true)"); await pg.wait_for_timeout(400); walk = []
        for i in range(70):
            await f.click('#nn'); await pg.wait_for_timeout(330); st = await f.evaluate(POS); walk.append(st['k'] + str(st['p']))
            if st['k'] == 'end': break
        ok(walk[-1] == 'end6' and not any(k.startswith('q') for k in walk), f'Next alone goes through every step to the last screen, with no question ({len(walk)} taps)')
        await pg.wait_for_timeout(3600); e = await f.evaluate(END)
        ok(e['head'] == 'That’s how to sign in' and e['sub'] == 'All 7 steps' and e['ticks'] == 7 and e['buttons'] == ['Watch again', 'Finish', 'Still can’t sign in? Get help'], f'the last screen: That’s how to sign in, seven ticks, Watch again, Finish, Still can’t sign in? Get help ({e})')
        await f.click('#ag .go.help6'); await pg.wait_for_timeout(1500); cur = await pg.evaluate("(document.querySelector('.screen.on')||{}).id")
        ok(cur == 's4', f'Still can’t sign in? Get help opens Troubleshooting ({cur})')
        ok(not errs, f'no script errors ({errs})'); await c.close()
        # ---- coming back later
        c, pg, f, errs = await open_guide(b, 414, 715)
        for s_ in (0, 1):
            v = await f.evaluate(f"PRES.B.findIndex(x=>x.k==='vd'&&x.p==={s_})"); dd = await f.evaluate(f"PRES.B[{v}].d"); await f.evaluate(f"PRES.go({v},{dd}-1.2,null,true)"); await pg.wait_for_timeout(700)
        await f.evaluate("PRES.go(PRES.B.findIndex(x=>x.k==='vd'&&x.p===2),6,null,true)"); await pg.wait_for_timeout(600)
        await pg.reload(); await pg.wait_for_timeout(4000)
        f = await (await pg.query_selector('#hsi-ov iframe')).content_frame(); await pg.wait_for_timeout(2500)
        r = await f.evaluate("()=>({head:document.querySelector('#ag .ag-h').textContent.trim(), ticks:[...document.querySelectorAll('#ag .ag-i .dn')].filter(e=>parseFloat(e.style.opacity||0)>.9).length, cont:getComputedStyle(document.querySelector('.go.cont')).visibility})")
        if r['cont'] == 'visible': await f.click('#ag .go.cont'); await pg.wait_for_timeout(1700)
        st = await f.evaluate(POS); s = await f.evaluate(STEP, 2)
        ok(r['head'].lower() == 'account sign in' and r['ticks'] == 2 and st['p'] == 2 and st['k'] in ('ti', 'vd') and st['t'] < 3 and (st['k'] == 'ti' or s['card']), f'after closing and reopening: steps 1 and 2 are ticked and Carry on starts step 3 at its card ({r}, {st})')
        ok(not errs, f'no script errors after reopening ({errs})'); await c.close()
        # ---- it fits on an iPhone 11 (Safari and Home Screen); the video has not changed size
        for nm, w, h in SIZES:
            c, pg, f, errs = await open_guide(b, w, h); bad = []; offs = set(); phs = set(); HOLD = await f.evaluate("PRES.HOLD")
            w0 = await f.evaluate("PRES.B[0].w"); await f.evaluate(f"PRES.go(0,{w0}+1,null,false)"); await pg.wait_for_timeout(600); o = await f.evaluate(OPEN)
            if o['room'] < 12 or o['wide'] > 0 or not o['card']: bad.append(('opening', o))
            vrec = None
            for s_ in range(7):
                v = await f.evaluate(f"PRES.B.findIndex(x=>x.k==='vd'&&x.p==={s_})"); dd = await f.evaluate(f"PRES.B[{v}].d")
                await f.evaluate(f"PRES.go({v},2.2,null,false)"); await pg.wait_for_timeout(450); a = await f.evaluate(STEP, s_)
                cr = a['card'] and a['card']['r']; phs.add(tuple(a['phone']))
                if not cr or a['card']['title'] != TITLES[s_] or cr[1] != a['phone'][1] or cr[0] + cr[2] > a['phone'][0] - 6 or cr[1] + cr[3] > a['colBottom'] or a['wide'] > 0: bad.append((s_ + 1, 'card', a['card'], a['phone']))
                rb = a['rc'] and a['rc']['r']
                if s_ > 0 and (not rb or a['rc']['t'] != 'Repeat step ' + str(s_) or rb[3] < 44 or rb[1] < cr[1] + cr[3] + 6 or rb[0] < cr[0] or rb[0] + rb[2] > a['phone'][0] - 6 or rb[1] + rb[3] > a['colBottom']): bad.append((s_ + 1, 'Repeat step button', a['rc'], a['card'], a['colBottom']))
                if s_ == 0 and rb: bad.append((1, 'a Repeat step button on step 1', a['rc']))
                await f.evaluate(f"PRES.go({v},{dd}-1.0,null,false)"); await pg.wait_for_timeout(600); z = await f.evaluate(STEP, s_)
                pr = z['pill'] and z['pill']['r']; phs.add(tuple(z['phone'])); offs.add(tuple(pr) if pr else None)
                # the Repeat button: a 44 px place to tap, clear of the step line's words, the small bars, Next, the Bigger tab and the instructions (measured paused: the words are measured though Paused shows in their place)
                if (not pr or z['pill']['tap'] < 44 or z['textRight'] > z['lineRight'] or z['lineRight'] > pr[0] - 4 or pr[1] + pr[3] > z['bars'] - 2 or pr[1] < z['biggerBottom'] + 4 or (z['listBottom'] > pr[1] - 4 and z['listRight'] > pr[0] - 4)
                    or pr[0] + pr[2] > w or z['wa'] or z['wide'] > 0): bad.append((s_ + 1, 'Repeat', z['pill'], 'words end', z['textRight'], 'line box ends', z['lineRight'], 'bars', z['bars'], 'Bigger tab ends', z['biggerBottom'], z['wa']))
                vrec = z['video'] if s_ == 0 else vrec
            # the video made Bigger: Repeat is still there, clear of the large video and of its Smaller tab
            v0 = await f.evaluate("PRES.B.findIndex(x=>x.k==='vd'&&x.p===0)"); await f.evaluate(f"PRES.go({v0},PRES.VL+2,null,false)"); await pg.wait_for_timeout(300); await f.click('.ps .bgb >> visible=true'); await pg.wait_for_timeout(450); g = await f.evaluate(STEP, 0)
            gp = g['pill'] and g['pill']['r']; tab = await f.evaluate("(()=>{var e=[...document.querySelectorAll('.ps .bgb')].filter(function(b){return getComputedStyle(b).visibility==='visible'})[0], r=e.getBoundingClientRect(); return [Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height)]})()")
            hit = lambda A, Bx: not (A[0] + A[2] <= Bx[0] or Bx[0] + Bx[2] <= A[0] or A[1] + A[3] <= Bx[1] or Bx[1] + Bx[3] <= A[1])
            if not gp or hit(gp, g['phone']) or hit(gp, tab) or g['pill']['tap'] < 44: bad.append(('Bigger: Repeat', g['pill'], 'large video', g['phone'], 'Smaller tab', tab))
            await f.click('.ps .bgb >> visible=true'); await pg.wait_for_timeout(300)
            await f.evaluate("PRES.go(PRES.B.length-1,6,null,false)"); await pg.wait_for_timeout(700); e = await f.evaluate(END)
            if e['room'] < 8 or e['wide'] > 0 or e['small'] < 44: bad.append(('end', e))
            if len(offs) != 1: bad.append(('Repeat is not in the same place on every step', sorted(offs, key=str)))
            if len(phs) != 1: bad.append(('the phone is not in the same place on every step', sorted(phs)))
            ok(not bad, f'{nm} {w}x{h}: the opening, the seven cards, the six Repeat step buttons and the last screen fit; nothing too wide; each card level with the phone; the phone in the same place on every step; Repeat above Next in the same place on every step, with a 44 px place to tap, clear of the words, the small bars, the Bigger tab and the instructions, and still there, clear of the video, when the video is made Bigger; a Repeat step button under each card from step 2 {bad}')
            print(f'   {nm}: the step video is at (left, top, width, height) {vrec}'); await c.close()
        await b.close()
    print(f'\n{N[0]} of {N[1]} passed'); sys.exit(0 if N[0] == N[1] else 1)
asyncio.run(main())
