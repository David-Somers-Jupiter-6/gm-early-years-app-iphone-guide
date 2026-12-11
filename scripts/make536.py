"""Mock-ups 5.36 (from 5.35, one at a time), 5.37 (from 5.33, frosted glass) and 5.38 (from 5.34, cinema). David, 11 Dec 2026:
 "quite like the last one, one at a time ... for the who can sign in bit until you get to the open the activation link, all of
  those options, they need to be selectable ... using the back buttons ... could you also add fast forward and rewind buttons
  ... backwards, fast backwards, play key, fast forward, play next ... add a full screen option ... There needs to be a window
  for number 1 on its own, and then ... the bit below it ... could even be smaller ... it doesn't look like you select it ...
  when you hit the play key for the first bit ... it'd be great if the actual window didn't change at all ... at the top you'd
  still see the title box ... You still see the back and begin buttons ... the video would then show over that, and it'd be in
  the frosted glass colour ... when it gets to the point where the open your activation link happens, again, it then goes into
  the iPhone video, and then it puts up the cinema screen ... Could it cinematically fade to black, and then the iPhone display
  fades from black into view? ... You just need the transport bar ... Add to the other two models."

 How to sign in: window 1 "Watch the whole sign-in" on its own (its number and title at the top, the picture below); window 2
  "Then, go step by step" smaller, with a round arrow button so it looks like something to tap. The sentence above them is gone.
 Play: "Before you start" plays on the page, in the space between the title box and Back/Begin, in the screens' own style
  (frosted glass for one at a time and frosted glass; dark for cinema). Its top row has a Full screen button and a Close button.
 At step 1 (Open your Activation Link) the whole page fades to black and the full-screen cinema fades in. In full screen, every
  change between a step's card and the iPhone video dips to black and back; the bar and buttons stay.
 Buttons: Previous, back 10 seconds, Play/Pause, forward 10 seconds, Next (5 seconds in a single step's video). In "Before you
  start", Previous and Next go point by point (each screen and each line on it).
usage: python3 scripts/make536.py SRC VERSION OUT [OUT...]"""
import json, re, sys
src, V, outs = sys.argv[1], sys.argv[2], sys.argv[3:]
s = open(src, encoding='utf-8').read()
OLD = re.search(r"Version (5\.\d\d)", s).group(1)
TH = re.search(r"TH='(\w+)'", s).group(1)
DARK = TH == 'cinema'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)


def bounds(id):
    m = re.search(r'<section class="screen[^"]*" id="%s"' % id, s); i = m.start(); depth = 0
    for t in re.finditer(r'<(/?)section\b', s[i:]):
        depth += -1 if t.group(1) else 1
        if depth == 0:
            return i, i + s[i:].index('>', t.start()) + 1


EXPAND = ('<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" '
          'stroke-linecap="round" stroke-linejoin="round"><path d="M14.5 4H20v5.5M9.5 20H4v-5.5M20 4l-6.5 6.5M4 20l6.5-6.5"/></svg>')
ARROW = ('<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" '
         'stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h13M13 6l6 6-6 6"/></svg>')
JB = lambda d, x: ('<svg aria-hidden="true" width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" '
                   f'stroke-linecap="round" stroke-linejoin="round">{d}<text x="{x}" y="15.3" fill="currentColor" stroke="none" font-size="7.4" '
                   'font-weight="800" text-anchor="middle" font-family="Source Sans 3, system-ui, sans-serif">10</text></svg>')
REW = JB('<path d="M4.6 12a7.4 7.4 0 1 0 2.2-5.3"/><path d="M4.6 3.9v3.5h3.5"/>', 12.4)
FF = JB('<path d="M19.4 12a7.4 7.4 0 1 1-2.2-5.3"/><path d="M19.4 3.9v3.5h-3.5"/>', 11.6)

# ---------------- How to sign in: two windows ----------------
a, b = bounds('s3'); sec = s[a:b]
st = sec.index('<div class="hs" data-v="video">'); en = sec.index('</div></div></div>\n<nav', st) + len('</div>')
old = sec[st:en]
media = old[old.index('<span class="hs-media"'):old.index('<span class="hs-cap">')]
length = re.search(r'<span id="wl-mt">Play</span> · ([^<]+)</span>', old).group(1)
hs = ('<div class="hs" data-v="two">'
      '<button type="button" class="hs-card hs-watch" id="wl-open">'
      '<span class="hs-top"><span class="hs-n" aria-hidden="true">1</span><span class="hs-tx"><span class="hs-h">Watch the whole sign-in</span>'
      f'<span class="hs-m"><span id="wl-mt">Play</span> · {length}</span></span></span>{media}</button>'
      '<button type="button" class="hs-card hs-step" id="wl-step"><span class="hs-n t" aria-hidden="true">2</span>'
      '<span class="hs-tx"><span class="hs-h">Then, go step by step</span><span class="hs-s">One step at a time, each with a short video.</span></span>'
      f'<span class="hs-go" aria-hidden="true">{ARROW}</span></button></div>')
sec = sec[:st] + hs + sec[en:]
s = s[:a] + sec + s[b:]

# ---------------- the player: buttons, Full screen, the black dips ----------------
rep('<button type="button" class="wv-pp" id="wv-pp"',
    f'<button type="button" class="wv-sk wv-jb" id="wv-rew" aria-label="Back 10 seconds">{REW}</button><button type="button" class="wv-pp" id="wv-pp"')
rep('<button type="button" class="wv-sk" id="wv-next"',
    f'<button type="button" class="wv-sk wv-jb" id="wv-ff" aria-label="Forward 10 seconds">{FF}</button><button type="button" class="wv-sk" id="wv-next"')
rep('<button type="button" class="wv-x" id="wv-x"',
    f'<button type="button" class="wv-x wv-fsb" id="wv-fs" aria-label="Full screen">{EXPAND}</button><button type="button" class="wv-x" id="wv-x"')
rep('<div class="wv-end" id="wv-end"', '<div class="wv-fade" id="wv-fade" aria-hidden="true"></div><div class="wv-end" id="wv-end"')

# the film's points (for Previous/Next in Before you start) and its dips to black
i0 = s.index('var WHOLE=') + len('var WHOLE=')
W, end = json.JSONDecoder().raw_decode(s[i0:])
PE = W['segs'][1]['s']
W['stops'] = [0, 1.5, 6.5, 9.5, 13.0, 16.5, 21.0, 22.5, 27.5, 30.5, 34.0, 35.2, 41.6, 43.6, 46.5, 47.7, 51.5, 56.0, 57.2, 58.8, 60.4]
assert all(x < PE for x in W['stops'])
W['dips'] = sorted({PE} | {round(g['s'] + 4.0, 2) for g in W['segs'][1:]} | {g['e'] for g in W['segs'][1:-1]})
s = s[:i0] + json.dumps(W, ensure_ascii=False) + s[i0 + end:]

rep("if(openB) openB.addEventListener('click',function(){ open(WHOLE); });",
    "if(openB) openB.addEventListener('click',function(){ open(WHOLE,{inline:true}); });")
rep("    build(f);\n", "    build(f); jbSet(f);\n")
rep("    wv.hidden=false; d.documentElement.classList.add('wv-open'); hide(true);\n",
    "    wv.hidden=false; setInline(!!opt.inline&&f.kind==='whole');\n")
rep("    wv.hidden=true; hide(false); d.documentElement.classList.remove('wv-open');\n",
    "    wv.hidden=true; hide(false); d.documentElement.classList.remove('wv-open'); offInline();\n")
rep("    slides(t);\n  }", "    slides(t); dips(t); edge(t);\n  }")
rep("  window.addEventListener('resize',function(){ if(!wv.hidden) slPlace(); });\n",
    "  window.addEventListener('resize',function(){ if(wv.hidden) return; if(inl) inlPlace(); else { slPlace(); placeFade(); } });\n" + r'''
  /* 5.36: Before you start plays on the How to sign in page, then fades into full screen; dips to black; back/forward; point by point */
  var inl=false, fade=$('wv-fade'), pgf=null;
  function pgFade(){ if(!pgf){ pgf=d.createElement('div'); pgf.id='pgfade'; pgf.setAttribute('aria-hidden','true'); d.body.appendChild(pgf); } return pgf; }
  function hsInert(on){ var p=F&&$(F.page), h=p&&p.querySelector('.hs'); if(h){ if(on) h.setAttribute('inert',''); else h.removeAttribute('inert'); } }
  function inlPlace(){ if(!inl) return; var p=$(F.page), h=p.querySelector('header.eyt').getBoundingClientRect(), n=p.querySelector('nav.bnav').getBoundingClientRect();
    wv.style.top=(h.bottom+8)+'px'; wv.style.height=Math.max(220,n.top-h.bottom-16)+'px'; slPlace(); placeFade(); }
  function setInline(on){
    inl=on; wv.classList.toggle('inl',on);
    if(on){ wv.setAttribute('role','region'); wv.removeAttribute('aria-modal'); hide(false); d.documentElement.classList.remove('wv-open'); hsInert(true); inlPlace(); }
    else { wv.style.top=''; wv.style.height=''; wv.setAttribute('role','dialog'); wv.setAttribute('aria-modal','true'); hsInert(false); hide(true); d.documentElement.classList.add('wv-open');
      requestAnimationFrame(function(){ slPlace(); placeFade(); }); }
  }
  function offInline(){ hsInert(false); inl=false; wv.classList.remove('inl'); wv.style.top=''; wv.style.height=''; wv.setAttribute('role','dialog'); wv.setAttribute('aria-modal','true'); if(pgf){ pgf.style.transition='none'; pgf.style.opacity='0'; } }
  function goFull(){ if(!inl) return; var p=pgFade(); p.style.transition='none'; p.style.opacity='1'; setInline(false);
    requestAnimationFrame(function(){ requestAnimationFrame(function(){ p.style.transition='opacity .55s ease'; p.style.opacity='0'; }); });
    setTimeout(function(){ try{ title.focus({preventScroll:true}); }catch(x){} },80); }
  function placeFade(){ if(!fade||wv.hidden) return; var w=wv.getBoundingClientRect(), r=bar.getBoundingClientRect(); fade.style.height=Math.max(0,r.top-w.top+10)+'px'; }
  function dips(t){ if(!fade) return; var o=0; if(!inl&&F.kind==='whole'&&!ended&&F.dips){ for(var j=0;j<F.dips.length;j++){ var x=Math.abs(t-F.dips[j]); if(x<0.5) o=Math.max(o,1-x/0.5); } } fade.style.opacity=o.toFixed(3); }
  function edge(t){ if(!inl) return; var pe=S[1]?S[1].s:1e9;
    if(t>=pe-0.03){ goFull(); return; }
    if(t>pe-0.55){ var p=pgFade(); p.style.transition='none'; p.style.opacity=Math.min(1,(t-(pe-0.55))/0.52).toFixed(3); }
    else if(pgf&&pgf.style.opacity!=='0'){ pgf.style.transition='none'; pgf.style.opacity='0'; } }
  function jbSet(f){ var n=f.kind==='whole'?10:5; [['wv-rew','Back '],['wv-ff','Forward ']].forEach(function(x){ var b=$(x[0]); b.setAttribute('aria-label',x[1]+n+' seconds'); b.querySelector('text').textContent=n; }); }
  function jump(dt){ var t=v.currentTime||0; seek(Math.max(0,Math.min(F.total-0.15,t+dt))); }
  $('wv-rew').addEventListener('click',function(){ jump(-(F.kind==='whole'?10:5)); });
  $('wv-ff').addEventListener('click',function(){ if(!ended) jump(F.kind==='whole'?10:5); });
  $('wv-fs').addEventListener('click',goFull);
  function stopNav(dir){ if(!F||F.kind!=='whole'||ended||!F.stops) return false; var t=v.currentTime||0, P=F.stops, pe=S[1].s;
    if(dir>0){ if(t>=pe-0.05) return false; for(var j=0;j<P.length;j++){ if(P[j]>t+0.25){ seek(P[j]); return true; } } seek(pe); return true; }
    if(t>pe+2) return false;
    if(t>=pe-0.05){ seek(P[P.length-1]); return true; }
    var c=0; for(var k=0;k<P.length;k++){ if(P[k]<=t+0.05) c=k; }
    seek(t-P[c]>2?P[c]:P[Math.max(0,c-1)]); return true; }
  $('wv-prev').addEventListener('click',function(e){ if(stopNav(-1)) e.stopImmediatePropagation(); },true);
  $('wv-next').addEventListener('click',function(e){ if(stopNav(1)) e.stopImmediatePropagation(); },true);
''')

# the screens: the same timing edge as the film's parts, the step label always put back, and a smallest size for small windows
rep("if(t>=SL[j].s-0.02&&t<SL[j].e-0.02){ p=SL[j]; break; }", "if(t>=SL[j].s-0.03&&t<SL[j].e-0.03){ p=SL[j]; break; }")
n = s.count("kick.textContent=I?F.intro.k:"); assert n == 1, n
s = s.replace("kick.textContent=I?F.intro.k:", "kick.textContent=kick.dataset.k=I?F.intro.k:")
rep("    if(p.k&&kick.textContent!==p.k) kick.textContent=p.k;", "    if(p.k){ if(kick.textContent!==p.k) kick.textContent=p.k; } else if(kick.dataset.k&&kick.textContent!==kick.dataset.k) kick.textContent=kick.dataset.k;")
rep("p.classList.remove('tight','tighter');", "p.classList.remove('tight','tighter','tightest');")
rep("if(p.scrollHeight>p.clientHeight+1){ p.classList.add('tight'); if(p.scrollHeight>p.clientHeight+1) p.classList.add('tighter'); }",
    "if(p.scrollHeight>p.clientHeight+1){ p.classList.add('tight'); if(p.scrollHeight>p.clientHeight+1){ p.classList.add('tighter'); if(p.scrollHeight>p.clientHeight+1) p.classList.add('tightest'); } }")

# ---------------- styles ----------------
P = '#app#app #wv'
css = f"""
/* 5.36 How to sign in: window 1 on its own, window 2 smaller and clearly a button */
#app#app#app#app #s3 .hs-top{{flex:none;display:flex;align-items:center;gap:12px;padding:12px 14px 11px 12px}}
#app#app#app#app #s3 .hs-watch .hs-media{{border-radius:0 0 19px 19px}}
#app#app#app#app #s3 .hs-step{{min-height:66px;padding:10px 12px 10px 12px}}
#app#app#app#app #s3 .hs-step .hs-h{{font-size:18px}}
#app#app#app#app #s3 .hs-step .hs-s{{font-size:15px;line-height:1.25}}
#app#app#app#app #s3 .hs-go{{flex:none;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;color:#fff;background:linear-gradient(160deg,#2B9AA6,#167784);box-shadow:0 6px 16px rgba(22,119,132,.32)}}
@media (max-height:600px){{#app#app#app#app #s3 .hs-top{{padding:9px 12px 8px 10px}}#app#app#app#app #s3 .hs-step{{min-height:58px;padding:7px 10px}}#app#app#app#app #s3 .hs-go{{width:40px;height:40px}}}}
/* 5.36 the player: five buttons, Full screen (on the page only), the dips to black */
{P} .wv-ctl{{gap:clamp(8px,3.6vw,20px)}}
{P} .wv-jb svg{{display:block}}
{P} .wv-fsb{{display:none}}
{P} .wv-fade{{position:absolute;left:0;right:0;top:0;z-index:1;background:#000;opacity:0;pointer-events:none;border-radius:inherit}}
#pgfade{{position:fixed;inset:0;z-index:4000;background:#000;opacity:0;pointer-events:none}}
/* on the How to sign in page */
{P}.inl{{inset:auto;left:12px;right:12px;padding:10px 12px 8px;border-radius:22px;z-index:60;animation:wvIn .25s ease-out}}
{P}.inl .wv-fsb{{display:grid}}
{P}.inl .wv-top{{min-height:44px;gap:8px}}
{P}.inl .wv-x{{width:44px;height:44px}}
{P}.inl .wv-stage{{margin:4px 0 6px}}
{P}.inl .wv-ctl{{margin-top:0}}
{P}.inl .wv-pp{{width:54px;height:54px}}
{P}.inl .wv-sk{{width:44px;height:44px}}
{P}.inl .wv-t{{font-size:17px}}
@media (max-height:600px){{{P}.inl .wv-tm{{display:none}}{P}.inl .wv-stage{{margin:0 0 4px}}{P}.inl{{padding-top:6px;padding-bottom:4px}}{P}.inl .wv-k{{display:none}}}}
/* the smallest windows: one line at a time, and Your details in two columns */
{P} .ws-p.tightest .ws-l .ws-i:not([data-on]){{display:none}}
{P} .ws-p.tightest .ws-pair{{display:none}}
{P} .ws-p.tightest .ws-rows{{display:grid;grid-template-columns:1fr 1fr;gap:5px}}
{P} .ws-p.tightest .ws-r{{padding:7px 9px;font-size:15px}}
{P} .ws-p.tightest .ws-r b{{font-size:0;gap:0}}
{P} .ws-p.tightest .ws-lead,{P} .ws-p.tightest .ws-v{{font-size:16px}}
{P} .ws-p.tightest .ws-v{{padding:6px 10px 6px 8px;gap:9px}}
{P} .ws-p.tightest .ws-v .ws-ic{{width:28px;height:28px}}
{P} .ws-p.tightest .ws-no{{font-size:15px}}
{P} .ws-p.tightest .ws-bub{{font-size:13px;padding:8px 11px;margin-right:10px}}
"""
if not DARK:
    css += f"""
{P}.inl{{color:#0F2A3D;background:radial-gradient(110% 60% at 12% 6%,#DDEFF8 0%,rgba(221,239,248,0) 62%),radial-gradient(100% 55% at 95% 96%,#F9E3EC 0%,rgba(249,227,236,0) 62%),linear-gradient(170deg,#EEF6FB 0%,#F6F9FC 50%,#FBF1F5 100%);
  border:1px solid rgba(255,255,255,.95);box-shadow:0 18px 44px rgba(15,42,61,.16)}}
{P}.inl .wv-k{{color:#A3124F}}
{P}.inl .wv-t{{color:#0F2A3D}}
{P}.inl .wv-x{{background:rgba(15,42,61,.07);color:#0F2A3D}}
{P}.inl .wv-x:active{{background:rgba(15,42,61,.14)}}
{P}.inl .wv-seg span{{background:rgba(15,42,61,.13)}}
{P}.inl .wv-seg.gpre i{{background:#5E7C8F}}
{P}.inl .wv-tm{{color:#4F6472}}
{P}.inl .wv-sk{{color:#0F2A3D}}
{P}.inl .wv-sk:active{{background:rgba(15,42,61,.08)}}
{P}.inl .wv-pp{{background:linear-gradient(160deg,#CC2A63,#A3124F);color:#fff;box-shadow:0 8px 20px rgba(163,18,79,.30)}}
{P}.inl .ws-p{{background:none;box-shadow:none;padding-left:4px;padding-right:4px}}
@media (prefers-reduced-transparency:reduce){{{P}.inl{{background:#F3F8FB}}}}
"""
else:
    css += f"""
{P}.inl{{box-shadow:0 18px 44px rgba(15,42,61,.30)}}
"""
last = s.rindex('</style>'); s = s[:last] + css + s[last:]

NAME = {'focus': 'Mock-up: one at a time, plays on the How to sign in page, then fades into full screen; back and forward 10 seconds',
        'glass': 'Mock-up: as 5.36, with the frosted glass screens',
        'cinema': 'Mock-up: as 5.36, with the cinema screens'}[TH]
k = s.count('?v=' + OLD); assert k > 20
s = s.replace('?v=' + OLD, '?v=' + V)
rep('Version ' + OLD, 'Version ' + V, 2)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep('<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>',
    '<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">11 Dec 2026</span>'
    '<span class="rv5-p">' + NAME + '</span></span></div></li>'
    '<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>')
for o in outs:
    open(o, 'w', encoding='utf-8').write(s)
print('written', V, 'from', OLD, TH, 'dips', W['dips'])
