"""5.26 (trial) and mock-ups 5.27 / 5.28, built from mock-up 5.25. David 10 Dec 2026:
 "put the mock-up into the trial ... the maximize [button]: can that be below the title box in the right hand corner instead
  ... [so it is] not talking about the video ... the numbers and the ticks ... and the information box is just taking up too
  much room ... it's almost as if those pages should have each of the steps and then a small video to the right ... it doesn't
  display the information ... Come up with some alternatives ... a maximize button in the main page where it does all of them
  ... comprehensive review ... make it even more professional ... some of the icons [on How to sign in] are a little small."

 Step pages (sign in steps 1-6, install steps 1-4), three layouts from one set of markup:
   a  5.26 (trial)  "Checklist and video": every task, numbered 1, 2, 3 going down, with all its words and any tip, on the
                    left; a small video on the right with Play and the time under it; a "Full screen" button at the right,
                    just below the title box, off the video.
   b  5.27 mock-up  "Video and checklist": the video on the left with Play and the time above it, the checklist on the right.
   c  5.28 mock-up  "Bigger video": the numbers 1, 2, 3 going down on the right of the video (no words), and one slim box
                    at the bottom with Play and what to do now.
 All three: at the end the video shows "Now do it on your phone" and the hint above Back/Next says
 "Now do it on your phone, then tap Next". Full screen opens the 5.24 cinema for that step, as in 5.25.
 How to sign in page: bigger icons, the "You will need" list in 17 px, and a Full screen badge on the video picture.
usage: python3 scripts/make526.py releases/GM_Early_Years_App_iPhone_v5.25.html VERSION LAYOUT OUT [OUT...]"""
import re, sys, json, html as H
src, V, LAY, outs = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
assert LAY in ('a', 'b', 'c')
s = open(src, encoding='utf-8').read()
OLD = '5.25'
NAME = {'a': 'Step pages: checklist and small video, Full screen button (trial)',
        'b': 'Mock-up: step pages with the video on the left',
        'c': 'Mock-up: step pages with a bigger video and the numbers on the right'}[LAY]


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)


def bounds(id):
    m = re.search(r'<section class="screen[^"]*" id="%s"' % id, s); i = m.start(); depth = 0
    for t in re.finditer(r'<(/?)section\b', s[i:]):
        depth += -1 if t.group(1) else 1
        if depth == 0:
            return i, i + s[i:].index('>', t.start()) + 1


i = s.index('PAGES=') + len('PAGES=')
PAGES, _ = json.JSONDecoder().raw_decode(s[i:])

TICK = lambda w, sw: (f'<svg aria-hidden="true" width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" '
                      'stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>')
PLAY = lambda w: f'<svg class="i-play" aria-hidden="true" width="{w}" height="{w}" viewBox="0 0 24 24"><path d="M8 5.2v13.6L18.8 12z" fill="currentColor"/></svg>'
PAUSE = lambda w: (f'<svg class="i-pause" aria-hidden="true" width="{w}" height="{w}" viewBox="0 0 24 24" fill="currentColor">'
                   '<rect x="6" y="5" width="4.2" height="14" rx="1.2"/><rect x="13.8" y="5" width="4.2" height="14" rx="1.2"/></svg>')
AGAIN = lambda w: (f'<svg class="i-again" aria-hidden="true" width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" '
                   'stroke-linecap="round" stroke-linejoin="round"><path d="M4 12a8 8 0 1 0 2.4-5.7"/><path d="M4 4v4.5h4.5"/></svg>')
EXPAND = lambda w: (f'<svg aria-hidden="true" width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" '
                    'stroke-linecap="round" stroke-linejoin="round"><path d="M14.5 4H20v5.5M9.5 20H4v-5.5M20 4l-6.5 6.5M4 20l6.5-6.5"/></svg>')
BULB = ('<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" '
        'stroke-linecap="round" stroke-linejoin="round"><path d="M9.2 18h5.6M10.2 21.3h3.6"/><path d="M12 2.7a6.3 6.3 0 0 0-3.9 11.3c.8.7 1.2 1.5 1.3 2.3h5.2c.1-.8.5-1.6 1.3-2.3A6.3 6.3 0 0 0 12 2.7z"/></svg>')

# ---- the step pages: new markup in place of the 5.25 .sx
for pid, F in PAGES.items():
    a, b = bounds(pid); sec = s[a:b]
    st = sec.index('<div class="sx"'); en = sec.index('</div>\n<nav', st)
    segs = F['segs']; N = len(segs); tot = F['total']
    items = ''
    for k, g in enumerate(segs):
        tip = f'<p class="sx-tip">{BULB}<span>{H.escape(g["n"])}</span></p>' if g.get('n') else ''
        items += (f'<li class="sx-it{" on" if k == 0 else ""}" data-i="{k}">'
                  f'<button type="button" class="sx-row"{" aria-current=\"step\"" if k == 0 else ""}>'
                  f'<span class="sx-dot" aria-hidden="true"><span class="sx-n">{k + 1}</span>{TICK(15, 3.2)}</span>'
                  f'<span class="sx-tx"><span class="vh">Task {k + 1}: </span>{H.escape(g["c"][0])}</span></button>{tip}</li>')
    vlabel = F['vlabel']
    new = (f'<div class="sx" data-lay="{LAY}" data-state="ready" style="--n:{N}"><div class="sx-g">'
           f'<p class="sx-lab" aria-hidden="true">What to do</p>'
           f'<button type="button" class="sx-max" aria-label="Watch the video full screen">{EXPAND(17)}<span>Full screen</span></button>'
           f'<ol class="sx-list" aria-label="What to do. Tap a task to watch it.">{items}</ol>'
           f'<div class="sx-f"><video playsinline webkit-playsinline muted preload="none" aria-label="{H.escape(vlabel)}"></video>'
           f'<button type="button" class="sx-big" aria-label="Play">{PLAY(26)}</button>'
           f'<span class="sx-spin" aria-hidden="true"></span>'
           f'<span class="sx-end" aria-hidden="true"><span class="sx-ok">{TICK(22, 3)}</span><b>Now do it on your phone</b></span></div>'
           f'<div class="sx-ctl"><button type="button" class="sx-pp" aria-label="Play">{PLAY(22)}{PAUSE(20)}{AGAIN(21)}</button>'
           f'<p class="sx-c" aria-hidden="true">{H.escape(segs[0]["c"][0])}</p>'
           f'<span class="sx-tm">0:00 / {int(tot // 60)}:{int(tot % 60):02d}</span></div>'
           f'</div></div>')
    sec = sec[:st] + new + sec[en:]
    s = s[:a] + sec + s[b:]

# ---- CSS: replace the 5.25 step-page block
c0 = s.index('\n/* 5.25 mock-up: the step pages in the calm style (C)')
c1 = s.index('/* the cinema: a tip for a task, at the bottom of the video */')
P = '#app#app#app#app'
css = f"""
/* 5.26 step pages: what to do, the video, Full screen (layout a = checklist and video, b = video and checklist, c = bigger video) */
html:not(.jsnav) #app .sx{{display:none}}
{P} .sx{{--sx-ink:#0F2A3D;--sx-sub:#4F6472;--sx-acc:#0E6185;--sx-crim:#B8124A;--sx-ring:rgba(14,97,133,.30);--sx-pend:rgba(14,97,133,.16);--sx-dot:#fff;--sx-frame:#fff;--sx-c1:rgba(255,255,255,.95);--sx-c2:rgba(255,255,255,.80);--sx-cb:rgba(255,255,255,.95);--sx-sh:rgba(15,42,61,.12);--sx-on:rgba(184,18,74,.075);--sx-tipb:#FFF1BD;--sx-tipc:#4A3800;--sx-tipi:#9A6B00;
  flex:1 1 auto;min-height:0;container-type:size;padding:0 12px;font-family:'Source Sans 3',system-ui,sans-serif;color:var(--sx-ink)}}
@media (prefers-color-scheme:dark){{{P} .sx{{--sx-ink:#F2F7FA;--sx-sub:#A9C0CC;--sx-acc:#6CC4E6;--sx-crim:#FF5C99;--sx-ring:rgba(108,196,230,.34);--sx-pend:rgba(108,196,230,.18);--sx-dot:#152A37;--sx-frame:#203D4D;--sx-c1:rgba(24,46,60,.94);--sx-c2:rgba(21,42,55,.80);--sx-cb:rgba(62,98,118,.92);--sx-sh:rgba(0,0,0,.30);--sx-on:rgba(255,92,153,.11);--sx-tipb:#3B3312;--sx-tipc:#FFE58A;--sx-tipi:#FFD84D}}}}
{P} .sx :where(button){{-webkit-appearance:none;appearance:none;border:0;margin:0;padding:0;font:inherit;color:inherit;background:none;cursor:pointer;-webkit-tap-highlight-color:transparent;touch-action:manipulation;min-width:0;min-height:0;box-shadow:none;text-align:left}}
{P} .sx :where(button):focus-visible{{outline:3px solid #1A86AB;outline-offset:2px}}
{P} .sx :where(p,ol){{margin:0}}
{P} .sx-g{{height:100%;display:grid;column-gap:12px;row-gap:6px;min-height:0}}
/* the label and the Full screen button: one row just below the title box */
{P} .sx-lab{{grid-area:lab;align-self:center;font:800 13px/1.2 'Source Sans 3',system-ui,sans-serif;letter-spacing:.07em;text-transform:uppercase;color:var(--sx-sub);padding-left:2px}}
{P} .sx-max{{grid-area:max;justify-self:end;align-self:center;height:40px;display:inline-flex;align-items:center;gap:7px;padding:0 14px 0 12px;border-radius:999px;white-space:nowrap;color:var(--sx-acc);font:700 15px/1 'Source Sans 3',system-ui,sans-serif;background:linear-gradient(135deg,var(--sx-c1),var(--sx-c2));box-shadow:0 0 0 1px var(--sx-ring),0 6px 16px var(--sx-sh)}}
{P} .sx-max::after{{content:"";position:absolute;left:0;right:0;top:50%;height:44px;margin-top:-22px}}
{P} .sx-max{{position:relative}}
{P} .sx-max:active{{transform:scale(.97)}}
{P} .sx-max svg{{flex:none}}
/* the checklist */
{P} .sx-list{{grid-area:list;list-style:none;padding:0;min-height:0;display:flex;flex-direction:column;--dt:6px;--lg:0px}}
{P} .sx-it{{position:relative;margin-bottom:var(--lg)}}
{P} .sx-it:not(:last-child)::before,{P} .sx-it:not(:last-child)::after{{content:"";position:absolute;left:12.5px;width:3px;top:calc(var(--dt) + 30px);bottom:calc(-1 * (var(--lg) + var(--dt) - 2px));border-radius:2px;background:var(--sx-pend)}}
{P} .sx-it:not(:last-child)::after{{background:var(--sx-acc);transform:scaleY(var(--f,0));transform-origin:50% 0}}
{P} .sx-row{{position:relative;display:flex;align-items:flex-start;gap:4px;width:100%;min-height:44px;padding:var(--dt) 0}}
{P} .sx-dot{{flex:none;position:relative;z-index:1;width:28px;height:28px;border-radius:50%;display:grid;place-items:center;background:var(--sx-dot);color:var(--sx-sub);font:700 15px/1 'Source Sans 3',system-ui,sans-serif;box-shadow:0 0 0 1.5px var(--sx-ring),0 2px 6px rgba(15,42,61,.08);transition:box-shadow .25s,background-color .25s,color .25s}}
{P} .sx-dot svg{{display:none}}
{P} .sx-it.done .sx-dot{{background:var(--sx-acc);color:#fff;box-shadow:0 2px 6px rgba(14,97,133,.25)}}
{P} .sx-it.done .sx-n{{display:none}}
{P} .sx-it.done .sx-dot svg{{display:block}}
{P} .sx-it.on .sx-dot{{color:var(--sx-crim);box-shadow:0 0 0 2.5px var(--sx-crim),0 0 0 7px rgba(184,18,74,.13)}}
@media (prefers-color-scheme:dark){{{P} .sx-it.done .sx-dot{{color:#0B1A24}}{P} .sx-it.on .sx-dot{{box-shadow:0 0 0 2.5px var(--sx-crim),0 0 0 7px rgba(255,92,153,.16)}}}}
{P} .sx-tx{{flex:1;min-width:0;padding:3px 8px;border-radius:10px;font:600 17px/1.3 'Source Sans 3',system-ui,sans-serif;color:var(--sx-ink);transition:background-color .25s,color .25s}}
{P} .sx-it.done .sx-tx{{color:var(--sx-sub)}}
{P} .sx-it.on .sx-tx{{background:var(--sx-on)}}
{P} .sx-row:active .sx-tx{{background:var(--sx-on)}}
{P} .sx-tip{{position:relative;z-index:1;margin:-2px 0 4px 40px;width:fit-content;max-width:calc(100% - 40px);display:flex;align-items:flex-start;gap:6px;padding:5px 11px 5px 8px;border-radius:12px;background:var(--sx-tipb);color:var(--sx-tipc);font:600 15px/1.3 'Source Sans 3',system-ui,sans-serif;box-shadow:0 0 0 1px rgba(196,148,0,.26)}}
{P} .sx-tip svg{{flex:none;margin-top:2px;color:var(--sx-tipi)}}
/* the video */
{P} .sx-f{{grid-area:vid;position:relative;width:100%;aspect-ratio:836/1808;min-height:0;border-radius:20px;overflow:hidden;background:#E9EEF0;border:4px solid var(--sx-frame);box-shadow:0 18px 40px var(--sx-sh),0 3px 8px rgba(15,42,61,.08)}}
{P} .sx-f video{{display:block;position:relative;z-index:0;width:100%;height:100%;object-fit:cover;background:#E9EEF0}}
{P} .sx-big{{position:absolute;z-index:2;left:50%;top:50%;width:54px;height:54px;margin:-27px 0 0 -27px;border-radius:50%;background:rgba(255,255,255,.96);color:#A3124F;display:grid;place-items:center;box-shadow:0 0 0 7px rgba(255,255,255,.38),0 10px 24px rgba(15,42,61,.28)}}
{P} .sx-big .i-play{{margin-left:3px}}
{P} .sx[data-state="playing"] .sx-big,{P} .sx[data-state="ended"] .sx-big{{display:none}}
{P} .sx-spin{{display:none;position:absolute;z-index:2;left:50%;top:50%;width:36px;height:36px;margin:-18px 0 0 -18px;border-radius:50%;border:4px solid rgba(255,255,255,.45);border-top-color:#A3124F;animation:wvSpin .9s linear infinite}}
{P} .sx[data-load="1"][data-state="playing"] .sx-spin{{display:block}}
{P} .sx-end{{display:none;position:absolute;z-index:3;inset:0;flex-direction:column;align-items:center;justify-content:center;gap:10px;padding:12px;text-align:center;background:rgba(255,255,255,.86);-webkit-backdrop-filter:blur(3px);backdrop-filter:blur(3px);color:var(--sx-ink);font:700 17px/1.25 'Source Sans 3',system-ui,sans-serif}}
@media (prefers-color-scheme:dark){{{P} .sx-end{{background:rgba(11,26,36,.86)}}}}
{P} .sx[data-state="ended"] .sx-end{{display:flex}}
{P} .sx-ok{{width:44px;height:44px;border-radius:50%;display:grid;place-items:center;color:#fff;background:linear-gradient(160deg,#25A36A,#17814F);box-shadow:0 8px 18px rgba(23,129,79,.3)}}
/* Play and the time */
{P} .sx-ctl{{grid-area:ctl;min-width:0;display:flex;align-items:center;justify-content:center;gap:10px}}
{P} .sx-pp{{flex:none;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;color:#fff;background:linear-gradient(160deg,#CC2A63,#A3124F);box-shadow:0 6px 16px rgba(163,18,79,.30)}}
{P} .sx-pp .i-play{{margin-left:3px}}
{P} .sx-pp:active,{P} .sx-big:active{{transform:scale(.96)}}
{P} .sx .i-pause,{P} .sx .i-again{{display:none}}
{P} .sx[data-state="playing"] .sx-pp .i-play{{display:none}}
{P} .sx[data-state="playing"] .sx-pp .i-pause{{display:block}}
{P} .sx[data-state="ended"] .sx-pp .i-play{{display:none}}
{P} .sx[data-state="ended"] .sx-pp .i-again{{display:block}}
{P} .sx-c{{display:none}}
{P} .sx-tm{{flex:none;font:600 15px/1.2 'Source Sans 3',system-ui,sans-serif;color:var(--sx-sub);font-variant-numeric:tabular-nums}}
/* layout a: checklist on the left, video on the right */
{P} .sx[data-lay="a"] .sx-g{{--vw:min(44cqw,calc((100cqh - 106px) * .4624));grid-template-columns:minmax(0,1fr) var(--vw);grid-template-rows:44px auto 44px minmax(0,1fr);grid-template-areas:"lab max" "list vid" "list ctl" "list ."}}
{P} .sx[data-lay="a"] .sx-max{{grid-column:1 / -1}}
/* layout b: video on the left (Play and the time above it), checklist on the right */
{P} .sx[data-lay="b"] .sx-g{{--vw:min(46cqw,calc((100cqh - 56px) * .4624));grid-template-columns:var(--vw) minmax(0,1fr);grid-template-rows:44px auto minmax(0,1fr);grid-template-areas:"ctl max" "vid list" ". list"}}
{P} .sx[data-lay="b"] .sx-lab{{display:none}}
{P} .sx[data-lay="b"] .sx-ctl{{justify-content:flex-start}}
{P} .sx[data-lay="b"] .sx-list{{grid-row:2 / 4}}
/* layout c: a bigger video with the numbers going down on its right, and one slim box for Play and what to do now */
{P} .sx[data-lay="c"] .sx-g{{grid-template-columns:minmax(0,1fr) 44px;grid-template-rows:44px minmax(0,1fr) auto;grid-template-areas:"max max" "vid list" "ctl ctl";row-gap:8px}}
{P} .sx[data-lay="c"] .sx-lab,{P} .sx[data-lay="c"] .sx-tx,{P} .sx[data-lay="c"] .sx-tip{{display:none}}
{P} .sx[data-lay="c"] .sx-f{{width:auto;height:100%;max-width:100%;justify-self:center;margin-left:44px;border-width:5px;border-radius:24px}}
{P} .sx[data-lay="c"] .sx-list{{--dt:8px;--lg:10px;justify-content:center;align-items:center}}
{P} .sx[data-lay="c"] .sx-it{{width:44px}}
{P} .sx[data-lay="c"] .sx-row{{justify-content:center;padding:var(--dt) 0}}
{P} .sx[data-lay="c"] .sx-it:not(:last-child)::before,{P} .sx[data-lay="c"] .sx-it:not(:last-child)::after{{left:20.5px}}
{P} .sx[data-lay="c"] .sx-ctl{{justify-content:flex-start;gap:12px;height:72px;padding:0 14px 0 12px;border-radius:18px;background:linear-gradient(135deg,var(--sx-c1),var(--sx-c2));border:1px solid var(--sx-cb);box-shadow:0 12px 30px var(--sx-sh);-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px)}}
{P} .sx[data-lay="c"] .sx-c{{display:block;flex:1;min-width:0;font:600 17px/1.3 'Source Sans 3',system-ui,sans-serif;color:var(--sx-ink)}}
{P} .sx[data-lay="c"] .sx-tm{{display:none}}
/* smaller screens */
@media (max-height:690px){{{P} .sx-g{{row-gap:5px}}{P} .sx[data-lay="a"] .sx-g{{--vw:min(44cqw,calc((100cqh - 99px) * .4624));grid-template-rows:40px auto 44px minmax(0,1fr)}}{P} .sx[data-lay="b"] .sx-g{{--vw:min(46cqw,calc((100cqh - 49px) * .4624));grid-template-rows:44px auto minmax(0,1fr)}}
  {P} .sx-max{{height:38px}}{P} .sx-big{{width:48px;height:48px;margin:-24px 0 0 -24px}}{P} .sx[data-lay="c"] .sx-ctl{{height:68px}}{P} .sx[data-lay="c"] .sx-list{{--lg:6px}}}}
@media (max-height:600px){{{P} .sx-list{{--dt:3px}}{P} .sx-tip{{padding:3px 10px 3px 7px;margin-bottom:2px}}{P} .sx[data-lay="a"] .sx-g{{--vw:min(42cqw,calc((100cqh - 97px) * .4624));grid-template-rows:38px auto 44px minmax(0,1fr)}}{P} .sx[data-lay="b"] .sx-g{{--vw:min(40cqw,calc((100cqh - 47px) * .4624));row-gap:3px}}
  {P} .sx-max{{height:36px;padding:0 12px 0 10px}}{P} .sx-f{{border-radius:16px;border-width:3px}}{P} .sx-big{{width:44px;height:44px;margin:-22px 0 0 -22px;box-shadow:0 0 0 5px rgba(255,255,255,.38),0 8px 18px rgba(15,42,61,.28)}}{P} .sx-big svg{{width:22px;height:22px}}
  {P} .sx-end{{gap:8px;padding:8px;font-size:16px}}{P} .sx-ok{{width:38px;height:38px}}{P} .sx[data-lay="c"] .sx-ctl{{height:64px}}{P} .sx[data-lay="c"] .sx-list{{--lg:2px;--dt:6px}}{P} .sx[data-lay="c"] .sx-c{{line-height:1.25}}}}
@media (prefers-reduced-motion:reduce){{{P} .sx-dot,{P} .sx-tx{{transition:none}}{P} .sx-spin{{animation-duration:2.4s}}}}
@media (prefers-reduced-transparency:reduce){{{P} .sx-max,{P} .sx[data-lay="c"] .sx-ctl{{background:var(--sx-c1);-webkit-backdrop-filter:none;backdrop-filter:none}}{P} .sx-end{{-webkit-backdrop-filter:none;backdrop-filter:none}}}}

/* 5.26 How to sign in: bigger icons, the "You will need" list in 17 px, a Full screen badge on the video picture */
#app#app#app#app #s3 .wl .nt{{width:34px;height:34px;border-radius:10px}}
#app#app#app#app #s3 .wl .nt svg{{width:19px;height:19px}}
#app#app#app#app #s3 .wl-r+.wl-r::before{{left:45px}}
#app#app#app#app #s3 .need li{{font-size:17px;line-height:1.25;gap:12px}}
#app#app#app#app #s3 .need .nt{{width:32px;height:32px;border-radius:9px}}
#app#app#app#app #s3 .need .nt svg{{width:18px;height:18px}}
#app#app#app#app #s3 .wl-th .wl-fs{{position:absolute;z-index:2;top:3px;right:3px;width:18px;height:18px;border-radius:50%;display:grid;place-items:center;background:rgba(10,24,33,.66);color:#fff}}
@media (max-height:749px), (max-width:380px) and (max-height:800px){{#app#app#app#app #s3 .need li{{line-height:1.2}}#app#app#app#app #s3 .need .nt{{width:29px;height:29px;border-radius:8px}}#app#app#app#app #s3 .need .nt svg{{width:17px;height:17px}}}}
@media (max-height:690px){{#app#app#app#app #s3 .wl .nt{{width:32px;height:32px}}#app#app#app#app #s3 .need li{{font-size:16px}}#app#app#app#app #s3 .need .nt{{width:28px;height:28px}}#app#app#app#app #s3 .need .nt svg{{width:16px;height:16px}}}}
@media (max-height:600px){{#app#app#app#app #s3 .wl .nt{{width:30px;height:30px;border-radius:9px}}#app#app#app#app #s3 .wl .nt svg{{width:17px;height:17px}}#app#app#app#app #s3 .wl-r+.wl-r::before{{left:41px}}#app#app#app#app #s3 .need li{{font-size:15px;gap:10px}}#app#app#app#app #s3 .need .nt{{width:26px;height:26px;border-radius:8px}}#app#app#app#app #s3 .need .nt svg{{width:15px;height:15px}}#app#app#app#app #s3 .wl-th .wl-fs{{display:none}}}}
"""
s = s[:c0] + css + s[c1:]

# How to sign in: a Full screen badge on the little picture of the video (it opens full screen)
a, b = bounds('s3'); sec = s[a:b]
old = '<i><svg width="13" height="13" viewBox="0 0 24 24"><path d="M8 5.2v13.6L18.8 12z" fill="currentColor"/></svg></i></span></button>'
assert sec.count(old) == 1
sec = sec.replace(old, '<i><svg width="13" height="13" viewBox="0 0 24 24"><path d="M8 5.2v13.6L18.8 12z" fill="currentColor"/></svg></i>'
                       f'<b class="wl-fs">{EXPAND(11)}</b></span></button>')
assert sec.count('<span id="wl-mt">Play</span> · 1 min 44 s') == 1
sec = sec.replace('<span id="wl-mt">Play</span> · 1 min 44 s', '<span id="wl-mt">Play</span> · 1 min 44 s · full screen')
s = s[:a] + sec + s[b:]
rep("mt.textContent=wholeEnded?'Watch again':(wholeT>1?'Resume from '+fmt(wholeT):'Play');",
    "mt.textContent=wholeEnded?'Watch again':(wholeT>1?'Resume from '+fmt(wholeT):'Play');")

# ---- JS: the small video on each step page
j0 = s.index('  /* ---------------- the small video on each step page ---------------- */')
j1 = s.index('  var ctl=[];')
js = r'''  /* ---------------- the small video on each step page (5.26) ---------------- */
  var CQ=!!(window.CSS&&CSS.supports&&CSS.supports('height','1cqh'));
  function Inline(sec,F){
    var r=sec.querySelector('.sx'); if(!r) return null;
    var g=r.querySelector('.sx-g'), lay=r.getAttribute('data-lay'), iv=r.querySelector('video'), items=[].slice.call(r.querySelectorAll('.sx-it')), rows=items.map(function(li){ return li.querySelector('.sx-row'); }),
        big=r.querySelector('.sx-big'), pp=r.querySelector('.sx-pp'), tm=r.querySelector('.sx-tm'), cap=r.querySelector('.sx-c'), max=r.querySelector('.sx-max'),
        hint=sec.querySelector('.eyt-hint span'), hint0=hint?hint.textContent:'';
    var S=F.segs, N=S.length, ended=false, started=false, cur=-2, raf=0, src=false, err=false, want=null;
    function poster(){ if(!iv.getAttribute('poster')) iv.poster=BASE+F.poster+Q; }
    function load(){ poster(); if(!src){ src=true; iv.src=BASE+F.src+Q; } }
    function fit(){ if(CQ||lay==='c') return; var h=r.clientHeight, w=r.clientWidth-24; if(!h) return;
      var sm=innerHeight<=600, k=lay==='a'?(sm?97:innerHeight<=690?99:106):(innerHeight<=690?49:56), m=lay==='a'?(sm?.42:.44):(sm?.40:.46);
      g.style.setProperty('--vw',Math.max(80,Math.min(w*m,(h-k)*.4624))+'px'); }
    function at(t){ want=t; setT(iv,t); }
    function time(){ return Math.min(want!=null&&iv.readyState<1?want:(iv.currentTime||0),F.total); }
    function draw(){
      var t=time(), k=ended?N:segAt(S,t), fr=ended?0:Math.max(0,Math.min(1,(t-S[k].s)/(S[k].e-S[k].s)));
      items.forEach(function(li,j){ li.style.setProperty('--f',(ended||j<k?1:j===k?fr:0).toFixed(3)); });
      if(k!==cur){ cur=k;
        items.forEach(function(li,j){ var on=!ended&&j===k; li.classList.toggle('done',ended||j<k); li.classList.toggle('on',on); if(on) rows[j].setAttribute('aria-current','step'); else rows[j].removeAttribute('aria-current'); });
        if(!err) cap.textContent=ended?F.done:S[k].c[0];
        if(hint) hint.textContent=ended?'Now do it on your phone, then tap Next':hint0;
      }
      tm.textContent=fmt(ended?F.total:t)+' / '+fmt(F.total);
    }
    function loop(){ draw(); if(!iv.paused) raf=requestAnimationFrame(loop); }
    function state(){ var s=ended?'ended':!iv.paused?'playing':started?'paused':'ready'; r.setAttribute('data-state',s);
      var l=s==='playing'?'Pause':s==='ended'?'Watch again':'Play'; pp.setAttribute('aria-label',l); big.setAttribute('aria-label',l); }
    function play(){ load(); started=true; if(ended){ ended=false; at(0); cur=-2; }
      if(err){ err=false; var t=time(); iv.load(); at(t); cur=-2; }
      var p=iv.play(); if(p&&p.catch) p.catch(function(){ state(); }); state(); draw(); }
    function toggle(){ if(ended||iv.paused) play(); else iv.pause(); }
    function seek(t){ load(); ended=false; at(t+0.01); cur=-2; draw(); play(); }
    function finish(){ ended=true; try{ iv.pause(); }catch(x){} cur=-2; state(); draw(); }
    pp.addEventListener('click',toggle); big.addEventListener('click',toggle);
    iv.addEventListener('click',toggle);
    rows.forEach(function(b,j){ b.addEventListener('click',function(){ seek(S[j].s); }); });
    max.addEventListener('click',function(){ var t=ended?0:time(); try{ iv.pause(); }catch(x){} open(F,{t:t,owner:api}); });
    iv.addEventListener('play',function(){ state(); cancelAnimationFrame(raf); loop(); });
    iv.addEventListener('pause',function(){ if(!ended) state(); draw(); });
    iv.addEventListener('ended',finish);
    iv.addEventListener('loadedmetadata',function(){ want=null; });
    iv.addEventListener('waiting',function(){ r.setAttribute('data-load','1'); });
    ['playing','canplay','seeked','pause'].forEach(function(e){ iv.addEventListener(e,function(){ r.removeAttribute('data-load'); }); });
    iv.addEventListener('error',function(){ if(!src) return; err=true; r.removeAttribute('data-load'); state(); cap.textContent='The video could not load. Check your signal, then tap Play to try again.'; });
    var api={
      sync:function(t,isEnded){ load(); started=true; if(isEnded){ at(F.total); finish(); } else { ended=false; at(t); cur=-2; draw(); state(); } },
      show:function(){ poster(); fit(); },
      leave:function(){ if(!iv.paused) iv.pause(); },
      fit:fit
    };
    return api;
  }
'''
s = s[:j0] + js + s[j1:]
rep("  d.addEventListener('visibilitychange',function(){ if(d.hidden) ctl.forEach(function(p){ p[1].leave(); }); });",
    "  d.addEventListener('visibilitychange',function(){ if(d.hidden) ctl.forEach(function(p){ p[1].leave(); }); });\n"
    "  window.addEventListener('resize',function(){ ctl.forEach(function(p){ if(p[0].classList.contains('on')) p[1].fit(); }); });")

# ---- version
s = s.replace('Version ' + OLD, 'Version ' + V).replace('?v=' + OLD, '?v=' + V).replace("'v=" + OLD, "'v=" + V).replace("Q='?v=" + OLD, "Q='?v=" + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep('<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>',
    '<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">10 Dec 2026</span>'
    '<span class="rv5-p">' + NAME + '</span></span></div></li>'
    '<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>')
assert ('?v=' + OLD) not in s
for o in outs:
    open(o, 'w', encoding='utf-8').write(s)
print('written', V, LAY, outs)
