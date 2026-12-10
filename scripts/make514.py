"""Guide 5.14 (from 5.13), David 9 Dec 2026, How to sign in page:
 "the centre section says watch each video, then do the same on your iPhone ... the information icon doesn't line up
  with the 3 icons in the You will need section ... say something along the lines of: watch the video of the full
  process, and then below it, watch each short video to take you through the process step by step ... when it says
  watch everything, you play the whole video, all the sections together. When you finish watching, prompt watch it
  again, or let's go through it step by step ... really cool, easy to follow, professional and polished."

 - The tip card is replaced by a two-row card in the same style as You will need (same icon size and column, so every
   icon and every line of text on the page lines up):
     1. First, watch the whole sign-in  (Play · 1 min 45 s, with a picture of the sign-in screen)
     2. Then, go step by step           (Watch a short video, then do it on your phone)  -> step 1
 - Play opens a full-screen player with the whole sign-in: all 6 steps in one video (clips/g-sign2-all.mp4, the six
   step clips joined, nothing re-recorded). It shows which step is playing, what to tap, a bar split into the 6 steps
   (tap one to jump to it), Previous step / Play-Pause / Next step, and Close.
 - At the end: "That's the whole sign-in" with Go step by step (opens step 1) and Watch again.
 - Closing part-way keeps your place: the card then says Resume, or Watch again once finished.
usage: python3 scripts/make514.py releases/GM_Early_Years_App_iPhone_v5.13.html releases/GM_Early_Years_App_iPhone_v5.14.html"""
import re, sys, json
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
V, OLD = '5.14', '5.13'


def rep(x, y, n=1):
    global s
    assert s.count(x) == n, (x[:90], s.count(x)); s = s.replace(x, y)


def bounds(id):
    m = re.search(r'<section class="screen[^"]*" id="%s"' % id, s); i = m.start(); depth = 0
    for t in re.finditer(r'<(/?)section\b', s[i:]):
        depth += -1 if t.group(1) else 1
        if depth == 0:
            return i, i + s[i:].index('>', t.start()) + 1


# ---- the six sign-in steps, from the player's own data
i = s.index('const SETS = ') + len('const SETS = ')
SETS, _ = json.JSONDecoder().raw_decode(s[i:])
steps, t0 = [], 0.0
for k, st in enumerate(SETS['sign']['steps']):
    steps.append({'t': st['title'], 's': round(t0, 2), 'e': round(t0 + st['dur'], 2), 'ch': st['ch'], 'c': st['caps'], 'g': k // 2})
    t0 += st['dur']
TOTAL = round(t0, 2)
assert abs(TOTAL - 104.3) < 0.05, TOTAL   # = ffprobe of clips/g-sign2-all.mp4
mins, secs = int(TOTAL // 60), int(round(TOTAL % 60))
LEN = f'{mins} min {secs} s'                       # 1 min 44 s
LENA = f'{mins} minute {secs} seconds'

thumb = open('/tmp/thumb.b64').read().strip()
PLAY = '<svg aria-hidden="true" width="15" height="15" viewBox="0 0 24 24"><path d="M8 5.2v13.6L18.8 12z" fill="#fff"/></svg>'
STEPS_ICON = ('<svg aria-hidden="true" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" '
              'stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 19.5h5v-5h5v-5h5v-5h2"/></svg>')
CHEV = ('<svg class="wl-cv" aria-hidden="true" width="9" height="15" viewBox="0 0 9 15" fill="none" stroke="currentColor" '
        'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M1.5 1.5l6 6-6 6"/></svg>')

card = f'''<section class="wl read" aria-label="Watch first, then go step by step">
      <button type="button" class="wl-r wl-play" id="wl-open" aria-haspopup="dialog"><span class="nt crim">{PLAY}</span><span class="wl-tx"><span class="wl-h">First, watch the whole sign-in</span><span class="wl-m"><span id="wl-mt">Play</span> · {LEN}</span></span><span class="wl-th" aria-hidden="true"><img alt="" width="52" height="112" src="data:image/jpeg;base64,{thumb}"><i><svg width="13" height="13" viewBox="0 0 24 24"><path d="M8 5.2v13.6L18.8 12z" fill="currentColor"/></svg></i></span></button>
      <button type="button" class="wl-r wl-sb" id="wl-step"><span class="nt teal">{STEPS_ICON}</span><span class="wl-tx"><span class="wl-h">Then, go step by step</span><span class="wl-s">Watch a short video, then do it on your phone</span></span>{CHEV}</button>
    </section>'''

a, b = bounds('s3'); sec = s[a:b]
old_tip = re.search(r'<p class="vp-tip">.*?</p>', sec, flags=re.S).group(0)
assert sec.count(old_tip) == 1
sec = sec.replace(old_tip, card)
sec = sec.replace('<span>Tap Begin to start step 1</span>', '<span>Watch the video first, then tap Begin</span>')
assert 'Watch the video first' in sec
s = s[:a] + sec + s[b:]

# ---- the full-screen player (outside the pages, so swipes and arrow keys do not turn the page)
segs = ''.join(f'<button type="button" class="wv-seg g{st["g"]}" data-i="{k}" aria-label="Step {k + 1}: {st["t"]}"><span><i></i></span></button>'
               for k, st in enumerate(steps))
X = '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
PREV = '<svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="currentColor"><path d="M6 5.5h2.4v13H6zM19 5.8v12.4L9.6 12z"/></svg>'
NEXT = '<svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="currentColor"><path d="M15.6 5.5H18v13h-2.4zM5 5.8v12.4L14.4 12z"/></svg>'
PP = ('<svg class="i-play" aria-hidden="true" width="26" height="26" viewBox="0 0 24 24"><path d="M8 5.2v13.6L18.8 12z" fill="currentColor"/></svg>'
      '<svg class="i-pause" aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><rect x="6" y="5" width="4.2" height="14" rx="1.2"/><rect x="13.8" y="5" width="4.2" height="14" rx="1.2"/></svg>')
TICK = '<svg aria-hidden="true" width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
ARROW = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
AGAIN = '<svg aria-hidden="true" width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12a8 8 0 1 0 2.4-5.7"/><path d="M4 4v4.5h4.5"/></svg>'

overlay = f'''<div class="wv" id="wv" role="dialog" aria-modal="true" aria-label="The whole sign-in, all 6 steps" hidden>
  <div class="wv-top"><div class="wv-hd"><p class="wv-k" id="wv-k">Step 1 of 6</p><h2 class="wv-t" id="wv-t" tabindex="-1">{steps[0]["t"]}</h2></div><button type="button" class="wv-x" id="wv-x" aria-label="Close the video">{X}</button></div>
  <div class="wv-stage"><div class="wv-f" id="wv-f"><video id="wv-v" playsinline webkit-playsinline muted preload="none" aria-label="Video of the whole sign-in, all 6 steps"></video><button type="button" class="wv-big" id="wv-big" aria-label="Play">{PP}</button><span class="wv-spin" aria-hidden="true"></span></div></div>
  <p class="wv-cap" id="wv-cap" aria-live="polite">{steps[0]["c"][0]}</p>
  <div class="wv-bar" id="wv-bar">{segs}</div>
  <div class="wv-tm" aria-hidden="true"><span id="wv-now">0:00</span><span>{mins}:{secs:02d}</span></div>
  <div class="wv-ctl"><button type="button" class="wv-sk" id="wv-prev" aria-label="Previous step">{PREV}</button><button type="button" class="wv-pp" id="wv-pp" aria-label="Play">{PP}</button><button type="button" class="wv-sk" id="wv-next" aria-label="Next step">{NEXT}</button></div>
  <div class="wv-end" id="wv-end" hidden><div class="wv-ec"><span class="wv-tick">{TICK}</span><h3 class="wv-eh" id="wv-eh" tabindex="-1">That’s the whole sign-in</h3><p class="wv-ep">Now let’s do it together, one step at a time. Each step has its own short video: watch it, then do the same on your phone.</p><button type="button" class="wv-go" id="wv-go"><span>Go step by step</span>{ARROW}</button><button type="button" class="wv-again" id="wv-again">{AGAIN}<span>Watch again</span></button></div></div>
</div>'''
rep('</main>', '</main>\n' + overlay)

css = """
/* 5.14 How to sign in: watch the whole sign-in, then go step by step */
#app#app#app .vpx .wl{border-radius:18px;padding:4px 12px;display:flex;flex-direction:column}
#app#app#app .vpx .wl-r{-webkit-appearance:none;appearance:none;display:flex;align-items:center;gap:11px;width:100%;margin:0;padding:8px 0;border:0;background:none;font:inherit;color:inherit;text-align:left;cursor:pointer;-webkit-tap-highlight-color:transparent;border-radius:12px;position:relative;touch-action:manipulation}
#app#app#app .vpx .wl-r+.wl-r::before{content:"";position:absolute;top:0;left:37px;right:0;height:1px;background:rgba(var(--rgb-line),.10)}
#app#app#app .vpx .wl-r:active .wl-tx{opacity:.6}
#app#app#app .vpx .wl-r:focus-visible{outline:3px solid #1A86AB;outline-offset:2px}
#app#app#app .vpx .wl-tx{flex:1;min-width:0;display:flex;flex-direction:column;gap:3px}
#app#app#app .vpx .wl-h{font:700 17px/1.22 'Source Sans 3',system-ui,sans-serif;color:var(--text)}
#app#app#app .vpx .wl-m{font:700 15px/1.2 'Source Sans 3',system-ui,sans-serif;color:#0E6185}
#app#app#app .vpx .wl-s{font:400 15px/1.25 'Source Sans 3',system-ui,sans-serif;color:var(--muted)}
#app#app#app .vpx .wl-cv{flex:none;color:rgba(var(--rgb-line),.45);margin-right:2px}
#app#app#app .vpx .wl-th{flex:none;position:relative;width:42px;height:90px;border-radius:9px;overflow:hidden;box-shadow:0 6px 16px rgba(14,40,60,.22),0 0 0 1px rgba(14,40,60,.10)}
#app#app#app .vpx .wl-th img{display:block;width:100%;height:100%;object-fit:cover}
#app#app#app .vpx .wl-th i{position:absolute;left:50%;top:50%;width:30px;height:30px;margin:-15px 0 0 -15px;border-radius:50%;background:rgba(255,255,255,.95);color:#A3124F;display:grid;place-items:center;box-shadow:0 3px 10px rgba(0,0,0,.28)}
#app#app#app .vpx .wl-th i svg{margin-left:2px}
@media (prefers-color-scheme:dark){#app#app#app .vpx .wl-m{color:#7FD0DB}}
@media (max-height:749px), (max-width:380px) and (max-height:800px){#app#app#app .vpx .wl{padding:2px 12px}#app#app#app .vpx .wl-r{padding:7px 0}#app#app#app .vpx .wl-th{width:37px;height:80px;border-radius:8px}#app#app#app .vpx .wl-r+.wl-r::before{left:34px}}
@media (max-height:700px){#app#app#app .vpx .wl-th{width:36px;height:78px}#app#app#app .vpx .wl-s,#app#app#app .vpx .wl-m{font-size:14.5px}#app#app#app .vpx .wl-r+.wl-r::before{left:32px}}
@media (max-height:600px){#app#app#app .vpx .wl{padding:2px 12px}#app#app#app .vpx .wl-r{padding:6px 0;gap:10px}#app#app#app .vpx .wl-th{width:31px;height:66px;border-radius:7px}#app#app#app .vpx .wl-th i{width:24px;height:24px;margin:-12px 0 0 -12px}#app#app#app .vpx .wl-h{font-size:16px}#app#app#app .vpx .wl-s,#app#app#app .vpx .wl-m{font-size:14px}}

/* the full-screen player: always dark, like the iPhone's own video player */
#app #wv{position:fixed;inset:0;z-index:3000;display:flex;flex-direction:column;padding:calc(env(safe-area-inset-top) + 10px) 18px calc(env(safe-area-inset-bottom) + 14px);background:radial-gradient(130% 70% at 50% 0%,#1C4257 0%,#0C1C27 58%,#071017 100%);color:#fff;font-family:'Source Sans 3',system-ui,sans-serif;-webkit-user-select:none;user-select:none;animation:wvIn .22s ease-out}
#app #wv[hidden]{display:none}
@keyframes wvIn{from{opacity:0}to{opacity:1}}
#app #wv button{-webkit-appearance:none;appearance:none;border:0;margin:0;padding:0;font:inherit;color:inherit;background:none;cursor:pointer;-webkit-tap-highlight-color:transparent;touch-action:manipulation}
#app #wv button:focus-visible,#app #wv h2:focus-visible,#app #wv h3:focus-visible{outline:3px solid #7FD0DB;outline-offset:3px}
#app #wv h2:focus,#app #wv h3:focus{outline:none}
#app #wv .wv-top{display:flex;align-items:center;gap:12px;min-height:52px}
#app #wv .wv-hd{flex:1;min-width:0}
#app #wv .wv-k{margin:0 0 3px;font:800 12px/1.2 'Source Sans 3',system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#7FD0DB}
#app #wv[data-part="1"] .wv-k{color:#8FC1F2}
#app #wv[data-part="2"] .wv-k{color:#F49ABD}
#app #wv .wv-t{margin:0;font:700 19px/1.2 Montserrat,sans-serif;letter-spacing:-.01em;color:#fff;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#app #wv .wv-x{flex:none;width:44px;height:44px;border-radius:50%;background:rgba(255,255,255,.14);display:grid;place-items:center}
#app #wv .wv-x:active{background:rgba(255,255,255,.24)}
#app #wv .wv-stage{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;margin:10px 0 12px}
#app #wv .wv-f{position:relative;height:100%;aspect-ratio:836/1808;max-width:100%;border-radius:22px;overflow:hidden;background:#000;box-shadow:0 24px 60px rgba(0,0,0,.55),0 0 0 1px rgba(255,255,255,.10)}
#app #wv video{display:block;width:100%;height:100%;object-fit:contain;background:#000}
#app #wv .wv-big{position:absolute;left:50%;top:50%;width:76px;height:76px;margin:-38px 0 0 -38px;border-radius:50%;background:rgba(255,255,255,.94);color:#A3124F;display:grid;place-items:center;box-shadow:0 8px 28px rgba(0,0,0,.4)}
#app #wv .wv-big .i-play{margin-left:4px}
#app #wv .wv-big .i-pause,#app #wv .wv-pp .i-pause{display:none}
#app #wv[data-state="playing"] .wv-big{display:none}
#app #wv[data-state="playing"] .wv-pp .i-play{display:none}
#app #wv[data-state="playing"] .wv-pp .i-pause{display:block}
#app #wv .wv-spin{display:none;position:absolute;left:50%;top:50%;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;border:4px solid rgba(255,255,255,.25);border-top-color:#fff;animation:wvSpin .9s linear infinite}
#app #wv[data-load="1"][data-state="playing"] .wv-spin{display:block}
@keyframes wvSpin{to{transform:rotate(360deg)}}
#app #wv .wv-cap{margin:0 0 12px;min-height:2.6em;display:flex;align-items:center;justify-content:center;text-align:center;font:600 17px/1.3 'Source Sans 3',system-ui,sans-serif;color:#fff}
#app #wv .wv-bar{display:flex;gap:4px;height:44px;margin:-10px 0 -10px;align-items:stretch;position:relative;z-index:1}
#app #wv .wv-seg{flex:1 1 0;min-width:0;display:flex;align-items:center;padding:0}
#app #wv .wv-seg span{display:block;width:100%;height:6px;border-radius:3px;background:rgba(255,255,255,.20);overflow:hidden}
#app #wv .wv-seg i{display:block;height:100%;width:100%;transform:scaleX(0);transform-origin:0 50%;border-radius:3px;background:#5CC3CF}
#app #wv .wv-seg.g1 i{background:#4C9BE8}
#app #wv .wv-seg.g2 i{background:#EE6A9B}
#app #wv .wv-seg.on span{height:8px;border-radius:4px}
#app #wv .wv-tm{pointer-events:none;display:flex;justify-content:space-between;margin:4px 1px 0;font:600 13px/1 'Source Sans 3',system-ui,sans-serif;color:rgba(255,255,255,.62);font-variant-numeric:tabular-nums}
#app #wv .wv-ctl{display:flex;align-items:center;justify-content:center;gap:34px;margin-top:8px}
#app #wv .wv-sk{width:52px;height:52px;border-radius:50%;display:grid;place-items:center;color:#fff}
#app #wv .wv-sk:active{background:rgba(255,255,255,.14)}
#app #wv .wv-pp{width:66px;height:66px;border-radius:50%;background:#fff;color:#0C1C27;display:grid;place-items:center;box-shadow:0 8px 24px rgba(0,0,0,.35)}
#app #wv .wv-pp .i-play{margin-left:3px}
#app #wv .wv-end{position:absolute;inset:0;z-index:2;display:flex;align-items:center;justify-content:center;padding:calc(env(safe-area-inset-top) + 74px) 22px calc(env(safe-area-inset-bottom) + 22px);background:rgba(7,16,23,.84);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);animation:wvIn .25s ease-out}
#app #wv .wv-end[hidden]{display:none}
#app #wv .wv-ec{width:100%;max-width:360px;display:flex;flex-direction:column;align-items:center;text-align:center}
#app #wv .wv-tick{width:64px;height:64px;border-radius:50%;background:linear-gradient(160deg,#2DB36B,#178A4C);display:grid;place-items:center;box-shadow:0 10px 30px rgba(23,138,76,.45)}
#app #wv .wv-eh{margin:18px 0 8px;font:700 24px/1.2 Montserrat,sans-serif;letter-spacing:-.015em;color:#fff}
#app #wv .wv-ep{margin:0 0 26px;font:400 17px/1.4 'Source Sans 3',system-ui,sans-serif;color:rgba(255,255,255,.84)}
#app #wv .wv-go{width:100%;height:56px;border-radius:16px;background:linear-gradient(#1A86AB,#0E6185);color:#fff;display:flex;align-items:center;justify-content:center;gap:10px;font:700 18px/1 'Source Sans 3',system-ui,sans-serif;box-shadow:0 10px 26px rgba(14,97,133,.45),inset 0 1px 0 rgba(255,255,255,.3)}
#app #wv .wv-again{width:100%;height:52px;margin-top:12px;border-radius:16px;border:1.5px solid rgba(255,255,255,.34)!important;color:#fff;display:flex;align-items:center;justify-content:center;gap:9px;font:700 17px/1 'Source Sans 3',system-ui,sans-serif}
#app #wv .wv-go:active,#app #wv .wv-again:active{opacity:.8}
@media (max-height:600px){#app #wv{padding-top:calc(env(safe-area-inset-top) + 6px);padding-bottom:calc(env(safe-area-inset-bottom) + 8px)}#app #wv .wv-t{font-size:17px}#app #wv .wv-stage{margin:6px 0 8px}#app #wv .wv-cap{margin-bottom:6px}#app #wv .wv-ctl{margin-top:2px}#app #wv .wv-pp{width:58px;height:58px}#app #wv .wv-sk{width:48px;height:48px}#app #wv .wv-end{padding-top:calc(env(safe-area-inset-top) + 60px)}#app #wv .wv-eh{margin-top:12px;font-size:21px}#app #wv .wv-ep{margin-bottom:18px}#app #wv .wv-tick{width:54px;height:54px}}
@media (prefers-reduced-motion:reduce){#app #wv,#app #wv .wv-end{animation:none}#app #wv .wv-spin{animation-duration:2.4s}}
@media (prefers-reduced-transparency:reduce){#app #wv .wv-end{background:#0C1C27;-webkit-backdrop-filter:none;backdrop-filter:none}}
html.wv-open,html.wv-open body{overflow:hidden}
"""
last = s.rindex('</style>'); s = s[:last] + css + s[last:]

data = json.dumps([{k: st[k] for k in ('t', 's', 'e', 'ch', 'c', 'g')} for st in steps], ensure_ascii=False)
js = '''<script>
/* 5.14 How to sign in: the whole sign-in in one full-screen video, then step by step */
(function(){
  var d=document, wv=d.getElementById('wv'), v=d.getElementById('wv-v'), openB=d.getElementById('wl-open'), stepB=d.getElementById('wl-step');
  if(!wv||!v||!openB) return;
  var S=%(data)s, TOTAL=%(total)s, LEN='%(len)s';
  var BASE=/\\/preview\\/[^/]*$/.test(location.pathname)?'../':'';
  var $=function(id){ return d.getElementById(id); };
  var segs=[].slice.call(wv.querySelectorAll('.wv-seg')), fills=segs.map(function(b){ return b.querySelector('i'); });
  var cap=$('wv-cap'), kick=$('wv-k'), title=$('wv-t'), now=$('wv-now'), pp=$('wv-pp'), big=$('wv-big'), end=$('wv-end'), mt=$('wl-mt');
  var cur=-1, capK=-1, raf=0, ended=false, back=null, err=false;
  function fmt(t){ t=Math.max(0,Math.floor(t+0.001)); return Math.floor(t/60)+':'+('0'+t%%60).slice(-2); }
  function stepAt(t){ for(var i=S.length-1;i>0;i--){ if(t>=S[i].s-0.03) return i; } return 0; }
  function draw(){
    var t=Math.min(v.currentTime||0,TOTAL), i=ended?S.length-1:stepAt(t), st=S[i];
    if(i!==cur){ cur=i; kick.textContent='Step '+(i+1)+' of '+S.length; title.textContent=st.t; wv.setAttribute('data-part',st.g); capK=-1;
      segs.forEach(function(b,j){ b.classList.toggle('on',j===i); }); }
    var loc=t-st.s, k=0; for(var j=st.ch.length-1;j>=0;j--){ if(loc>=st.ch[j]-0.03){ k=j; break; } }
    if(k!==capK&&!err){ capK=k; cap.textContent=st.c[k]; }
    for(var n=0;n<S.length;n++){ var f=ended||n<i?1:n>i?0:Math.max(0,Math.min(1,(t-S[n].s)/(S[n].e-S[n].s))); fills[n].style.transform='scaleX('+f.toFixed(4)+')'; }
    now.textContent=fmt(ended?TOTAL:t);
  }
  function loop(){ draw(); if(!v.paused) raf=requestAnimationFrame(loop); }
  function state(){ var s=ended?'ended':(v.paused?'paused':'playing'); wv.setAttribute('data-state',s); pp.setAttribute('aria-label',s==='playing'?'Pause':'Play'); }
  function play(){ ended=false; end.hidden=true; if(err){ err=false; capK=-1; var t=v.currentTime; v.load(); try{ v.currentTime=t; }catch(x){} }
    var p=v.play(); if(p&&p.catch) p.catch(function(){ state(); }); }
  function seek(t){ ended=false; end.hidden=true; try{ v.currentTime=t+0.01; }catch(x){} draw(); play(); }
  function finish(){ ended=true; try{ v.pause(); }catch(x){} state(); draw(); end.hidden=false; meta(); setTimeout(function(){ try{ $('wv-eh').focus({preventScroll:true}); }catch(x){} },60); }
  function meta(){ var t=v.currentTime||0;
    mt.textContent=ended?'Watch again':(t>1?'Resume from '+fmt(t):'Play'); }
  function hide(on){ [d.getElementById('stage'),d.querySelector('#app>header')].forEach(function(el){ if(!el) return;
    if(on){ el.setAttribute('inert',''); el.setAttribute('aria-hidden','true'); } else { el.removeAttribute('inert'); el.removeAttribute('aria-hidden'); } }); }
  function open(){
    back=d.activeElement;
    if(!v.getAttribute('src')){ v.poster=BASE+'clips/g-sign2-1.jpg?v=%(v)s'; v.src=BASE+'clips/g-sign2-all.mp4?v=%(v)s'; }
    if(ended){ ended=false; try{ v.currentTime=0; }catch(x){} }
    end.hidden=true; wv.hidden=false; d.documentElement.classList.add('wv-open'); hide(true);
    cur=-1; draw(); state(); play();
    setTimeout(function(){ try{ title.focus({preventScroll:true}); }catch(x){} },60);
  }
  function close(){ if(wv.hidden) return; try{ v.pause(); }catch(x){} cancelAnimationFrame(raf); wv.hidden=true; hide(false); d.documentElement.classList.remove('wv-open'); meta();
    if(back&&back.focus){ try{ back.focus({preventScroll:true}); }catch(x){} } }
  function begin(){ var b=d.querySelector('#s3 .bnav .nav-next'); if(b) b.click(); }
  openB.addEventListener('click',open);
  if(stepB) stepB.addEventListener('click',begin);
  $('wv-x').addEventListener('click',close);
  $('wv-go').addEventListener('click',function(){ close(); begin(); });
  $('wv-again').addEventListener('click',function(){ seek(0); try{ title.focus({preventScroll:true}); }catch(x){} });
  pp.addEventListener('click',function(){ if(v.paused) play(); else v.pause(); });
  big.addEventListener('click',play);
  $('wv-f').addEventListener('click',function(e){ if(e.target===v){ if(v.paused) play(); else v.pause(); } });
  $('wv-prev').addEventListener('click',function(){ var t=v.currentTime||0, i=ended?S.length-1:stepAt(t); seek(!ended&&(t-S[i].s>2||i===0)?S[i].s:S[Math.max(0,i-1)].s); });
  $('wv-next').addEventListener('click',function(){ var i=stepAt(v.currentTime||0); if(ended) return; if(i<S.length-1) seek(S[i+1].s); else finish(); });
  segs.forEach(function(b){ b.addEventListener('click',function(){ seek(S[+b.getAttribute('data-i')].s); }); });
  v.addEventListener('play',function(){ state(); cancelAnimationFrame(raf); loop(); });
  v.addEventListener('pause',function(){ if(!ended) state(); draw(); });
  v.addEventListener('ended',finish);
  v.addEventListener('waiting',function(){ wv.setAttribute('data-load','1'); });
  ['playing','canplay','seeked','pause'].forEach(function(e){ v.addEventListener(e,function(){ wv.removeAttribute('data-load'); }); });
  v.addEventListener('error',function(){ err=true; wv.removeAttribute('data-load'); state(); cap.textContent='The video could not load. Check your signal, then tap Play to try again.'; });
  d.addEventListener('keydown',function(e){
    if(wv.hidden) return;
    if(e.key==='Escape'){ e.preventDefault(); close(); }
    else if(e.key==='ArrowRight'){ $('wv-next').click(); }
    else if(e.key==='ArrowLeft'){ $('wv-prev').click(); }
    else if(e.key===' '&&e.target===title){ e.preventDefault(); pp.click(); }
    e.stopPropagation();
  },true);
  ['touchstart','touchend','touchmove'].forEach(function(t){ wv.addEventListener(t,function(e){ e.stopPropagation(); },{passive:true}); });
  window.addEventListener('hashchange',function(){ if(!wv.hidden&&location.hash!=='#s3') close(); });
  d.addEventListener('visibilitychange',function(){ if(d.hidden&&!v.paused) v.pause(); });
})();
</script>''' % {'data': data, 'total': TOTAL, 'len': LEN, 'v': V}
last = s.rindex('</body>'); s = s[:last] + js + s[last:]

# ---- version
s = s.replace('Version ' + OLD, 'Version ' + V)
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep('<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>',
    '<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">9 Dec 2026</span>'
    '<span class="rv5-p">How to sign in: watch the whole sign-in first, then go step by step</span></span></div></li>'
    '<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>')
open(dst, 'w', encoding='utf-8').write(s)
print('written', dst, 'total', TOTAL, LEN)
