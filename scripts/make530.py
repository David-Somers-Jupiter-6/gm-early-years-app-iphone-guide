"""Mock-ups 5.30 and 5.31, from trial 5.29. David, 10 Dec 2026:
 Step pages: "The text needs to be on the left-hand side and the video ... on the right-hand side ... the play button and the time
  needs to be below the video ... The full screen needs to be beside the play transport key ... I want the video display to be
  as close to the text as it can be to make most of the room. The shared phone bit ... that's none of our business."
 How to sign in: "needs to be as simple as possible ... the 6 short steps, it's just too much information ... the big issue is how we
  actually show the first step, watch the whole sign in ... that needs to be the focus ... maybe the video needs to be half the screen
  ... a tiny little play thing, it's not clear whether you should tap it ... what are you getting them to try to do? ... maybe the
  you will need text needs to be part of the video ... What do you think?"

 Both mock-ups, step pages (layout d): the words on the left, numbered 1, 2, 3 going down; the video on the right, as big as the
  screen allows and right next to the words; under the video, Play, the time and a Full screen button in one row. The
  "Shared phone? Tap Not now." tip is gone (from the page, full screen and the no-script list).
 Both mock-ups, How to sign in: the "6 short steps, in 3 parts" box is gone. The page is two numbered cards:
  1 Watch the whole sign-in - a big card (most of the page) with three screens from the film, a big Play button and the length;
  2 Then, go step by step - what happens next, and it goes to step 1.
 5.30 "You'll need" is part of the film: a 7-second card at the start shows the three things one by one (each with the yellow box
  the film uses, and the words in the amber line in full screen). The page starts with one sentence saying what will happen.
 5.31 "You'll need" stays on the page, at the top, as three small tiles. The film is as before.
usage: python3 scripts/make530.py releases/GM_Early_Years_App_iPhone_v5.29.html VERSION video|need OUT [OUT...]"""
import re, sys, json, html as H
src, V, VAR, outs = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
assert VAR in ('video', 'need')
s = open(src, encoding='utf-8').read()
OLD = '5.29'
import base64, os
_A = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')
# three frames from the whole sign-in film (6 s, 14 s, 103 s), scaled down: see scripts/intro/README.txt
FAN = {k: 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(_A, f'fan-{k}.jpg'), 'rb').read()).decode() for k in ('l', 'c', 'r')}
INTRO = 7.0


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)


def bounds(id):
    m = re.search(r'<section class="screen[^"]*" id="%s"' % id, s); i = m.start(); depth = 0
    for t in re.finditer(r'<(/?)section\b', s[i:]):
        depth += -1 if t.group(1) else 1
        if depth == 0:
            return i, i + s[i:].index('>', t.start()) + 1


BULB = ('<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" '
        'stroke-linecap="round" stroke-linejoin="round"><path d="M9.2 18h5.6M10.2 21.3h3.6"/><path d="M12 2.7a6.3 6.3 0 0 0-3.9 11.3c.8.7 1.2 1.5 1.3 2.3h5.2c.1-.8.5-1.6 1.3-2.3A6.3 6.3 0 0 0 12 2.7z"/></svg>')
PLAY = lambda w: f'<svg aria-hidden="true" width="{w}" height="{w}" viewBox="0 0 24 24"><path d="M8 5.2v13.6L18.8 12z" fill="currentColor"/></svg>'
EXPAND = lambda w: (f'<svg aria-hidden="true" width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" '
                    'stroke-linecap="round" stroke-linejoin="round"><path d="M14.5 4H20v5.5M9.5 20H4v-5.5M20 4l-6.5 6.5M4 20l6.5-6.5"/></svg>')
CHEV = ('<svg class="hs-cv" aria-hidden="true" width="10" height="17" viewBox="0 0 9 15" fill="none" stroke="currentColor" stroke-width="2.2" '
        'stroke-linecap="round" stroke-linejoin="round"><path d="M1.5 1.5l6 6-6 6"/></svg>')

# ---------------- step pages: layout d, no "Shared phone" tip ----------------
rep('<div class="sx" data-lay="b"', '<div class="sx" data-lay="d"', 10)
rep('<span class="vp-ns-note">Shared phone? Tap Not now.</span>', '')
rep(f'<p class="sx-tip">{BULB}<span>Shared phone? Tap Not now.</span></p>', '')
rep('"notes": [null, null, null, "Shared phone? Tap Not now."]', '"notes": [null, null, null, null]')
rep('"n": "Shared phone? Tap Not now."', '"n": null')
assert 'Shared phone' not in s
# the time as "0:07" and " / 0:24", so the total can be left out where the row is narrow
n0 = len(re.findall(r'<span class="sx-tm">0:00 / (\d+:\d\d)</span>', s)); assert n0 == 10, n0
s = re.sub(r'<span class="sx-tm">0:00 / (\d+:\d\d)</span>', r'<span class="sx-tm">0:00<span class="sx-tt"> / \1</span></span>', s)
rep("      tm.textContent=fmt(ended?F.total:t)+' / '+fmt(F.total);",
    "      tm.innerHTML=fmt(ended?F.total:t)+'<span class=\"sx-tt\"> / '+fmt(F.total)+'</span>';")
rep("      g.style.setProperty('--vw',Math.max(80,Math.min(w*m,(h-k)*.4624))+'px'); }",
    "      g.style.setProperty('--vw',Math.max(80,lay==='d'?Math.min(w-190,(h-50)*.4624):Math.min(w*m,(h-k)*.4624))+'px'); }")

P = '#app#app#app#app'
css = f"""
/* 5.30 step pages, layout d: the words on the left; the video on the right, as big as it can be and close to the words;
   Play, the time and Full screen in one row under the video */
{P} .sx[data-lay="d"] .sx-g{{--vw:min(calc(100cqw - 190px),calc((100cqh - 50px) * .4624));grid-template-columns:minmax(0,1fr) var(--vw);grid-template-rows:auto 44px minmax(0,1fr);grid-template-areas:"list vid" "list ctl" "list .";column-gap:10px}}
{P} .sx[data-lay="d"] .sx-lab{{display:none}}
{P} .sx[data-lay="d"] .sx-list{{grid-row:1 / 4}}
{P} .sx[data-lay="d"] .sx-ctl{{justify-content:flex-start;gap:8px}}
{P} .sx[data-lay="d"] .sx-max{{grid-area:ctl;justify-self:end;align-self:center;width:44px;height:44px;padding:0;gap:0;justify-content:center;border-radius:50%}}
{P} .sx[data-lay="d"] .sx-max span{{display:none}}
{P} .sx[data-lay="d"] .sx-max svg{{width:19px;height:19px}}
@media (max-height:600px), (max-width:380px){{{P} .sx[data-lay="d"] .sx-tt{{display:none}}}}
"""

# ---------------- How to sign in ----------------
film_len = '1 min 51 s' if VAR == 'video' else '1 min 44 s'
film_dur = '1:51' if VAR == 'video' else '1:44'
a, b = bounds('s3'); sec = s[a:b]
need_html = ''
if VAR == 'need':
    m = re.search(r'<section class="need read".*?</section>', sec, flags=re.S).group(0)
    icons = re.findall(r'(<span class="nt (?:crim|nhs|teal)">.*?</svg></span>)', m, flags=re.S); assert len(icons) == 3
    labels = ['The text with your Activation Link', 'Your NHS login email and password', 'Your iPhone, with a signal']
    need_html = ('<section class="hs-need" aria-labelledby="hs-needT"><p class="hs-lab" id="hs-needT">You’ll need</p><ul>'
                 + ''.join(f'<li>{ic}<span>{H.escape(t)}</span></li>' for ic, t in zip(icons, labels)) + '</ul></section>')
lead = ('<p class="hs-lead">First, watch the whole sign-in. Then we’ll go through it with you, one step at a time.</p>'
        if VAR == 'video' else '')
hs = (f'<div class="hs" data-v="{VAR}">{need_html}{lead}'
      f'<button type="button" class="hs-card hs-watch" id="wl-open" aria-haspopup="dialog">'
      f'<span class="hs-media" aria-hidden="true"><span class="hs-fan">'
      f'<img class="hs-ph l" alt="" src="{FAN["l"]}"><img class="hs-ph r" alt="" src="{FAN["r"]}"><img class="hs-ph c" alt="" src="{FAN["c"]}"></span>'
      f'<span class="hs-play">{PLAY(30)}</span><span class="hs-dur">{film_dur}</span></span>'
      f'<span class="hs-cap"><span class="hs-n" aria-hidden="true">1</span><span class="hs-tx"><span class="hs-h">Watch the whole sign-in</span>'
      f'<span class="hs-m"><span id="wl-mt">Play</span> · {film_len}</span><span class="vh"> Opens full screen.</span></span>'
      f'<span class="hs-fs" aria-hidden="true">{EXPAND(18)}</span></span></button>'
      f'<button type="button" class="hs-card hs-step" id="wl-step"><span class="hs-n t" aria-hidden="true">2</span>'
      f'<span class="hs-tx"><span class="hs-h">Then, go step by step</span><span class="hs-s">Each step has a short video. Watch it, then do it on your phone.</span></span>{CHEV}</button>'
      f'</div>')
st = sec.index('<div class="ibody">'); en = sec.index('</div></div></div>\n<nav', st)
sec = sec[:st] + hs + sec[en + len('</div>'):]
s = s[:a] + sec + s[b:]

css += f"""
/* 5.30 How to sign in: 1 watch the whole sign-in (a big card), 2 then go step by step */
{P} #s3 .hs{{--hs-ink:#0F2A3D;--hs-sub:#4F6472;--hs-acc:#0E6185;--hs-c1:rgba(255,255,255,.95);--hs-c2:rgba(255,255,255,.80);--hs-cb:rgba(255,255,255,.95);--hs-sh:rgba(15,42,61,.12);
  --hs-m1:#E3F1F7;--hs-m2:#F6EDF3;--hs-b1:rgba(92,195,207,.38);--hs-b2:rgba(238,106,155,.30);
  flex:1 1 auto;min-width:0;min-height:0;display:flex;flex-direction:column;gap:10px;padding:8px 12px 4px;font-family:'Source Sans 3',system-ui,sans-serif;color:var(--hs-ink)}}
@media (prefers-color-scheme:dark){{{P} #s3 .hs{{--hs-ink:#F2F7FA;--hs-sub:#A9C0CC;--hs-acc:#6CC4E6;--hs-c1:rgba(24,46,60,.94);--hs-c2:rgba(21,42,55,.80);--hs-cb:rgba(62,98,118,.92);--hs-sh:rgba(0,0,0,.32);--hs-m1:#16303D;--hs-m2:#2A2233;--hs-b1:rgba(92,195,207,.22);--hs-b2:rgba(238,106,155,.18)}}}}
{P} #s3 .hs :where(p,ul){{margin:0}}
{P} #s3 .hs .vh{{position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}}
{P} #s3 .hs-lead{{flex:none;padding:0 2px;font:600 17px/1.35 'Source Sans 3',system-ui,sans-serif;color:var(--hs-ink)}}
{P} #s3 .hs-card{{-webkit-appearance:none;appearance:none;margin:0;font:inherit;color:inherit;text-align:left;cursor:pointer;-webkit-tap-highlight-color:transparent;touch-action:manipulation;
  display:flex;width:100%;border-radius:20px;border:1px solid var(--hs-cb);background:linear-gradient(135deg,var(--hs-c1),var(--hs-c2));box-shadow:0 14px 34px var(--hs-sh);-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px);padding:0}}
{P} #s3 .hs-card:focus-visible{{outline:3px solid #1A86AB;outline-offset:3px}}
{P} #s3 .hs-card:active{{transform:scale(.985)}}
{P} #s3 .hs-watch{{flex:1 1 auto;min-height:0;flex-direction:column;overflow:hidden}}
{P} #s3 .hs-media{{position:relative;flex:1 1 auto;min-height:0;container-type:size;overflow:hidden;border-radius:19px 19px 0 0;
  background:radial-gradient(70% 90% at 12% 8%,var(--hs-b1),transparent 62%),radial-gradient(70% 90% at 92% 96%,var(--hs-b2),transparent 62%),linear-gradient(160deg,var(--hs-m1),var(--hs-m2))}}
{P} #s3 .hs-fan{{position:absolute;inset:0;--o:min(33cqh,25cqw)}}
{P} #s3 .hs-ph{{position:absolute;left:50%;display:block;width:auto;max-width:none;aspect-ratio:836/1808;object-fit:cover;border-radius:14px;border:3px solid #fff;background:#fff;box-shadow:0 14px 30px rgba(15,42,61,.24)}}
{P} #s3 .hs-ph.c{{z-index:2;height:90cqh;bottom:-7cqh;transform:translateX(-50%)}}
{P} #s3 .hs-ph.l,{P} #s3 .hs-ph.r{{z-index:1;height:74cqh;bottom:-6cqh;opacity:.96}}
{P} #s3 .hs-ph.l{{transform:translateX(-50%) translateX(calc(-1 * var(--o))) rotate(-8deg)}}
{P} #s3 .hs-ph.r{{transform:translateX(-50%) translateX(var(--o)) rotate(8deg)}}
@supports not (height:1cqh){{{P} #s3 .hs-ph.c{{height:230px;bottom:-16px}}{P} #s3 .hs-ph.l,{P} #s3 .hs-ph.r{{height:190px;bottom:-14px}}{P} #s3 .hs-fan{{--o:84px}}}}
{P} #s3 .hs-play{{position:absolute;z-index:3;left:50%;top:50%;width:68px;height:68px;margin:-34px 0 0 -34px;border-radius:50%;display:grid;place-items:center;background:#fff;color:#A3124F;box-shadow:0 0 0 10px rgba(255,255,255,.42),0 14px 30px rgba(15,42,61,.30)}}
{P} #s3 .hs-play svg{{margin-left:4px}}
{P} #s3 .hs-dur{{position:absolute;z-index:3;right:10px;bottom:10px;padding:5px 9px;border-radius:999px;background:rgba(10,24,33,.74);color:#fff;font:700 14px/1 'Source Sans 3',system-ui,sans-serif;font-variant-numeric:tabular-nums}}
{P} #s3 .hs-cap{{flex:none;display:flex;align-items:center;gap:12px;padding:12px 14px 12px 12px}}
{P} #s3 .hs-n{{flex:none;width:32px;height:32px;border-radius:50%;display:grid;place-items:center;color:#fff;font:800 16px/1 'Source Sans 3',system-ui,sans-serif;background:linear-gradient(160deg,#CC2A63,#A3124F);box-shadow:0 4px 10px rgba(163,18,79,.25)}}
{P} #s3 .hs-n.t{{background:linear-gradient(160deg,#2B9AA6,#167784);box-shadow:0 4px 10px rgba(22,119,132,.25)}}
{P} #s3 .hs-tx{{flex:1;min-width:0;display:flex;flex-direction:column;gap:3px}}
{P} #s3 .hs-h{{font:700 19px/1.2 'Source Sans 3',system-ui,sans-serif;color:var(--hs-ink)}}
{P} #s3 .hs-m{{font:700 16px/1.2 'Source Sans 3',system-ui,sans-serif;color:var(--hs-acc)}}
{P} #s3 .hs-s{{font:400 16px/1.3 'Source Sans 3',system-ui,sans-serif;color:var(--hs-sub)}}
{P} #s3 .hs-fs{{flex:none;width:40px;height:40px;border-radius:50%;display:grid;place-items:center;color:var(--hs-acc);box-shadow:0 0 0 1.5px rgba(14,97,133,.25)}}
{P} #s3 .hs-step{{flex:none;flex-direction:row;align-items:center;gap:12px;padding:12px 14px 12px 12px;min-height:72px}}
{P} #s3 .hs-cv{{flex:none;color:var(--hs-sub)}}
/* 5.31: You'll need, three small tiles at the top */
{P} #s3 .hs-need{{flex:none;padding:10px 12px 12px;border-radius:18px;border:1px solid var(--hs-cb);background:linear-gradient(135deg,var(--hs-c1),var(--hs-c2));box-shadow:0 10px 26px var(--hs-sh)}}
{P} #s3 .hs-lab{{font:800 13px/1.2 'Source Sans 3',system-ui,sans-serif;letter-spacing:.07em;text-transform:uppercase;color:var(--hs-sub);margin:0 0 8px 2px}}
{P} #s3 .hs-need ul{{list-style:none;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:10px}}
{P} #s3 .hs-need li{{display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center;font:700 15px/1.2 'Source Sans 3',system-ui,sans-serif;color:var(--hs-ink)}}
{P} #s3 .hs-need .nt{{width:34px;height:34px;border-radius:10px}}
{P} #s3 .hs-need .nt svg{{width:19px;height:19px}}
@media (max-height:690px){{{P} #s3 .hs{{gap:8px;padding-top:6px}}{P} #s3 .hs-cap{{padding:10px 12px 10px 10px;gap:10px}}{P} #s3 .hs-h{{font-size:18px}}{P} #s3 .hs-step{{min-height:64px;padding:10px 12px 10px 10px;gap:10px}}{P} #s3 .hs-play{{width:60px;height:60px;margin:-30px 0 0 -30px}}
  {P} #s3 .hs-need{{padding:8px 10px 10px}}{P} #s3 .hs-need li{{font-size:14px;gap:5px}}{P} #s3 .hs-need .nt{{width:30px;height:30px}}{P} #s3 .hs-need .nt svg{{width:17px;height:17px}}}}
@media (max-height:600px){{{P} #s3 .hs{{gap:7px;padding-top:4px}}{P} #s3 .hs-lead{{font-size:16px;line-height:1.3}}{P} #s3 .hs-cap{{padding:8px 10px 8px 9px}}{P} #s3 .hs-h{{font-size:17px}}{P} #s3 .hs-m,{P} #s3 .hs-s{{font-size:15px}}{P} #s3 .hs-n{{width:30px;height:30px;font-size:15px}}
  {P} #s3 .hs-step{{min-height:60px;padding:8px 12px 8px 9px}}{P} #s3 .hs-play{{width:54px;height:54px;margin:-27px 0 0 -27px;box-shadow:0 0 0 7px rgba(255,255,255,.42),0 10px 24px rgba(15,42,61,.3)}}{P} #s3 .hs-play svg{{width:26px;height:26px}}{P} #s3 .hs-fs{{width:36px;height:36px}}
  {P} #s3 .hs-need ul{{gap:6px}}{P} #s3 .hs-lab{{margin-bottom:6px}}}}
@media (prefers-reduced-transparency:reduce){{{P} #s3 .hs-card,{P} #s3 .hs-need{{background:var(--hs-c1);-webkit-backdrop-filter:none;backdrop-filter:none}}}}
"""
last = s.rindex('</style>'); s = s[:last] + css + s[last:]

# ---------------- 5.30: You'll need at the start of the whole film ----------------
if VAR == 'video':
    i = s.index('var WHOLE=') + len('var WHOLE=')
    W, end = json.JSONDecoder().raw_decode(s[i:])
    old_json = s[i:i + end]
    assert W['src'] == 'clips/g-sign2-all.mp4' and abs(W['total'] - 104.3) < .01
    W['src'] = 'clips/g-sign2-all-intro.mp4'; W['poster'] = 'clips/g-sign2-all-intro.jpg'; W['total'] = round(W['total'] + INTRO, 2)
    for g in W['segs']:
        g['s'] = round(g['s'] + INTRO, 2); g['e'] = round(g['e'] + INTRO, 2)
    W['intro'] = {'k': 'Before you start', 't': 'You’ll need', 's': 0, 'e': INTRO, 'g': 0, 'ch': [0, 1.2, 2.8, 4.4],
                  'c': ['Before you start, you’ll need three things.', 'The text with your Activation Link.',
                        'Your NHS login email and password.', 'Your iPhone, with a signal for texts.']}
    s = s[:i] + json.dumps(W, ensure_ascii=False) + s[i + end:]
    rep("    var t=Math.min(v.currentTime||0,F.total), i=ended?S.length-1:segAt(S,t), st=S[i];\n"
        "    if(i!==cur){ cur=i; kick.textContent=(F.kind==='whole'?'Step ':'Task ')+(i+1)+' of '+S.length; title.textContent=F.kind==='whole'?st.t:F.title; wv.setAttribute('data-part',st.g); capK=-1;\n"
        "      segs.forEach(function(b,j){ b.classList.toggle('on',j===i); if(j===i) b.setAttribute('aria-current','step'); else b.removeAttribute('aria-current'); });",
        "    var t=Math.min(v.currentTime||0,F.total), I=!ended&&!!F.intro&&t<F.intro.e-0.03, i=ended?S.length-1:segAt(S,t), st=I?F.intro:S[i], key=I?'I':i;\n"
        "    if(key!==cur){ cur=key; kick.textContent=I?F.intro.k:(F.kind==='whole'?'Step ':'Task ')+(i+1)+' of '+S.length; title.textContent=I?F.intro.t:(F.kind==='whole'?st.t:F.title); wv.setAttribute('data-part',st.g); capK=-1;\n"
        "      segs.forEach(function(b,j){ var on=!I&&j===i; b.classList.toggle('on',on); if(on) b.setAttribute('aria-current','step'); else b.removeAttribute('aria-current'); });")
    rep("var f=ended||n<i?1:n>i?0:Math.max(0,Math.min(1,(t-S[n].s)/(S[n].e-S[n].s)));",
        "var f=ended||(!I&&n<i)?1:(I||n>i)?0:Math.max(0,Math.min(1,(t-S[n].s)/(S[n].e-S[n].s)));")
    rep("$('wv-prev').addEventListener('click',function(){ var t=v.currentTime||0, i=",
        "$('wv-prev').addEventListener('click',function(){ var t=v.currentTime||0; if(F.intro&&!ended&&t<S[0].s+2){ seek(0); return; } var i=")
    rep("$('wv-next').addEventListener('click',function(){ var i=segAt(S,v.currentTime||0); if(ended) return;",
        "$('wv-next').addEventListener('click',function(){ if(ended) return; if(F.intro&&(v.currentTime||0)<F.intro.e-0.03){ seek(S[0].s); return; } var i=segAt(S,v.currentTime||0);")

# ---------------- version ----------------
NAME = {'video': 'Mock-up: step pages with the words on the left and a bigger video; How to sign in as two clear parts, with “You’ll need” in the video',
        'need': 'Mock-up: as 5.30, but “You’ll need” stays on the How to sign in page'}[VAR]
k = s.count('?v=' + OLD); assert k > 20
s = s.replace('?v=' + OLD, '?v=' + V)
rep('Version ' + OLD, 'Version ' + V, 2)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep('<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>',
    '<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">10 Dec 2026</span>'
    '<span class="rv5-p">' + NAME + '</span></span></div></li>'
    '<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>')
for o in outs:
    open(o, 'w', encoding='utf-8').write(s)
print('written', V, VAR, outs)
