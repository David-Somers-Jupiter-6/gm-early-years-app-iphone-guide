"""Mock-ups 5.15, 5.16 and 5.17 (from 5.14), David 10 Dec 2026, "watch the whole sign-in" player:
 "create 3 mock-ups. One which is the version that you've just created [improved: more polished and professional,
  less empty space; should the step text sit at the top with the title, so the information is all together; maybe
  the Step 1 of 6 should be a bar], a new version which uses the skin we currently use for the pages, like Open your
  Activation Link, and another which is cool, airy ... relaxing, modern, fresh."

 5.15  A · Cinema   dark full-screen player, improved: the 6-step bar across the top, then one information block
                    (step, title and what to tap, together), the biggest video, and the controls at the bottom.
 5.16  B · Guide    the same skin as the step pages: glass title box with the 6-dash bar, the video card and the
                    step's task cards beside it, and the bottom bar with Previous / Pause / Next step.
 5.17  C · Calm     light and airy: soft colours, a numbered 1-6 step line, the video floating on a soft card and
                    the instruction in a card under it.
 Only the full-screen player changes; the How to sign in page is the same as 5.14 in all three.
 Saved as releases/..._v5.15.html etc. and published as preview/mockup-5.15.html etc.; the trial stays on 5.14.

 5.18  D · Cinema with the page title box (David, 10 Dec 2026: "mock-up A, with the dark background, with the current
                    design of other pages' title box and progress bar, text status details at the top, the new transport
                    play/stop/backwards/forwards and times display"): A's dark background and controls; the pages' own
                    title box (icon, STEP 3 OF 6 · NHS LOGIN, title, 6-dash bar), shown as it looks in Dark Mode; what to
                    tap straight under it; at the end the title box says All 6 steps watched.
usage: python3 scripts/make515.py releases/GM_Early_Years_App_iPhone_v5.14.html [5.18]   (default: build all)"""
import re, sys, json
SRC = sys.argv[1]
base = open(SRC, encoding='utf-8').read()
OLD = '5.14'

# ---------------------------------------------------------------- data: the six steps, as the step pages show them
i = base.index('const SETS = ') + len('const SETS = ')
SETS, _ = json.JSONDecoder().raw_decode(base[i:])
steps, t0 = [], 0.0
for k, st in enumerate(SETS['sign']['steps']):
    m = re.search(r'<section class="screen[^"]*" id="%s"' % st['id'], base); sec = base[m.start():m.start() + 3000]
    lbl = re.sub(r'<[^>]+>', '', re.search(r'<span class="eyt-st">(.*?)</span></span>', sec).group(1)).replace('Stage 1 · ', '')
    title = re.sub(r'<span class="vh">.*?</span>', '', re.search(r'<h1 class="eyt-h"[^>]*>(.*?)</h1>', sec).group(1))
    steps.append({'t': title, 'p': lbl, 's': round(t0, 2), 'e': round(t0 + st['dur'], 2), 'ch': st['ch'], 'c': st['caps'],
                  'k': st['tasks'], 'g': k // 2, 'ic': st['icon']})
    t0 += st['dur']
TOTAL = round(t0, 2)
N = len(steps)
MM, SS = int(TOTAL // 60), int(TOTAL % 60)
TOT = f'{MM}:{SS:02d}'
assert [s['p'] for s in steps] == ['Get started', 'Get started', 'NHS login', 'NHS login', 'GM Early Years App', 'GM Early Years App'], [s['p'] for s in steps]

# ---------------------------------------------------------------- icons
def svg(inner, size=22, vb='0 0 24 24', extra='fill="currentColor"'):
    return f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="{vb}" {extra}>{inner}</svg>'


PLAYP = '<path d="M8 5.2v13.6L18.8 12z"/>'
PAUSEP = '<rect x="6" y="5" width="4.2" height="14" rx="1.2"/><rect x="13.8" y="5" width="4.2" height="14" rx="1.2"/>'
def PP(size=24):
    return (f'<svg class="i-play" aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="currentColor">{PLAYP}</svg>'
            f'<svg class="i-pause" aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="currentColor">{PAUSEP}</svg>')
PREV = svg('<path d="M6 5.5h2.4v13H6zM19 5.8v12.4L9.6 12z"/>')
NEXT = svg('<path d="M15.6 5.5H18v13h-2.4zM5 5.8v12.4L14.4 12z"/>')
X = svg('<path d="M6 6l12 12M18 6L6 18"/>', 18, extra='fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"')
TICK = lambda s=30, w=2.8: svg('<path d="M5 12.5l4.5 4.5L19 7.5"/>', s, extra=f'fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"')
ARROW = svg('<path d="M5 12h14M13 6l6 6-6 6"/>', 20, extra='fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"')
AGAIN = svg('<path d="M4 12a8 8 0 1 0 2.4-5.7"/><path d="M4 4v4.5h4.5"/>', 19, extra='fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"')
TAP = svg('<path d="M9.5 11.5V5.2a1.6 1.6 0 0 1 3.2 0v5.3"/><path d="M12.7 10.2a1.6 1.6 0 0 1 3.2 0v1.2"/><path d="M15.9 10.9a1.6 1.6 0 0 1 3.1.5v3.5a6 6 0 0 1-6 6h-.8a6 6 0 0 1-4.7-2.3l-2.9-3.7a1.6 1.6 0 0 1 2.4-2.1l2.2 2.1"/>',
          18, extra='fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"')
INFO = svg('<circle cx="12" cy="12" r="9"/><path d="M12 11v5.5"/><circle cx="12" cy="7.6" r=".6" fill="currentColor"/>', 16,
           extra='fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"')
def ICON(inner, size=15):
    return svg(inner, size, extra='fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"')


SEGA = ''.join(f'<button type="button" class="wv-seg g{s["g"]}" data-i="{k}" aria-label="Step {k + 1}: {s["t"]}"><span><i></i></span></button>' for k, s in enumerate(steps))
VIDEO = '<video id="wv-v" playsinline webkit-playsinline muted preload="none" aria-label="Video of the whole sign-in, all 6 steps"></video>'
SPIN = '<span class="wv-spin" aria-hidden="true"></span>'
END_P = 'Now let’s do it together, one step at a time. Each step has its own short video: watch it, then do the same on your phone.'

# ================================================================ A · Cinema (5.15)
A_HTML = f'''<div class="wv vA" id="wv" role="dialog" aria-modal="true" aria-label="The whole sign-in, all 6 steps" hidden>
  <div class="a-top"><div class="a-bar" role="group" aria-label="Steps">{SEGA}</div><button type="button" class="wv-close a-x" aria-label="Close the video">{X}</button></div>
  <div class="a-info"><p class="a-k"><span id="wv-k">Step 1 of {N}</span><span aria-hidden="true"> · </span><span id="wv-part">{steps[0]["p"]}</span></p><h2 class="a-t" id="wv-t" tabindex="-1">{steps[0]["t"]}</h2><p class="a-cap"><span class="a-tap">{TAP}</span><span id="wv-cap" aria-live="polite">{steps[0]["c"][0]}</span></p></div>
  <div class="a-stage"><div class="a-f" id="wv-f">{VIDEO}<button type="button" class="a-big" id="wv-big" aria-label="Play">{PP(30)}</button>{SPIN}</div></div>
  <div class="a-ctl"><span class="a-tm" id="wv-now">0:00</span><button type="button" class="a-sk" id="wv-prev" aria-label="Previous step">{PREV}</button><button type="button" class="a-pp" id="wv-pp" aria-label="Play">{PP(26)}</button><button type="button" class="a-sk" id="wv-next" aria-label="Next step">{NEXT}</button><span class="a-tm a-tot" aria-hidden="true">{TOT}</span></div>
  <div class="wv-end a-end"><div class="a-ec"><span class="a-tick">{TICK()}</span><h3 class="a-eh" id="wv-eh" tabindex="-1">That’s the whole sign-in</h3><p class="a-ep">{END_P}</p>
    <div class="a-up"><span class="a-upt">{ICON(steps[0]["ic"], 16)}</span><span class="a-upx"><span class="a-upk">Up next</span><b>Step 1 · {steps[0]["t"]}</b></span></div>
    <button type="button" class="a-go" id="wv-go"><span>Go step by step</span>{ARROW}</button><button type="button" class="a-again" id="wv-again">{AGAIN}<span>Watch again</span></button></div></div>
</div>'''

A_CSS = """
/* 5.15 mock-up A · Cinema: the 6-step bar on top, one information block, the biggest video, controls at the bottom */
#app #wv.vA{position:fixed;inset:0;z-index:3000;display:flex;flex-direction:column;padding:calc(env(safe-area-inset-top) + 6px) 18px calc(env(safe-area-inset-bottom) + 10px);background:radial-gradient(120% 60% at 50% -10%,#1E4A60 0%,#0D1F2B 55%,#071118 100%);color:#fff;font-family:'Source Sans 3',system-ui,sans-serif;-webkit-user-select:none;user-select:none;animation:wvIn .22s ease-out}
#app #wv[hidden]{display:none!important}
@keyframes wvIn{from{opacity:0}to{opacity:1}}
@keyframes wvSpin{to{transform:rotate(360deg)}}
#app #wv button{-webkit-appearance:none;appearance:none;border:0;margin:0;padding:0;font:inherit;color:inherit;background:none;cursor:pointer;-webkit-tap-highlight-color:transparent;touch-action:manipulation}
#app #wv button:focus-visible,#app #wv h2:focus-visible,#app #wv h3:focus-visible{outline:3px solid #7FD0DB;outline-offset:3px}
#app #wv h2:focus,#app #wv h3:focus{outline:none}
#app #wv.vA .a-top{display:flex;align-items:center;gap:14px;height:44px}
#app #wv.vA .a-bar{flex:1;display:flex;gap:5px;height:44px}
#app #wv.vA .wv-seg{flex:1 1 0;min-width:0;display:flex;align-items:center}
#app #wv.vA .wv-seg span{display:block;width:100%;height:4px;border-radius:2px;background:rgba(255,255,255,.22);overflow:hidden}
#app #wv.vA .wv-seg i{display:block;width:100%;height:100%;transform:scaleX(0);transform-origin:0 50%;background:#fff}
#app #wv.vA .wv-x,#app #wv.vA .a-x{flex:none;width:44px;height:44px;margin-right:-6px;border-radius:50%;background:rgba(255,255,255,.13);display:grid;place-items:center}
#app #wv.vA .a-x:active{background:rgba(255,255,255,.24)}
#app #wv.vA .a-info{padding:6px 2px 0}
#app #wv.vA .a-k{margin:0;font:800 12px/1.25 'Source Sans 3',system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#7FD0DB}
#app #wv.vA[data-part="1"] .a-k,#app #wv.vA[data-part="1"] .a-tap{color:#9BC8F5}
#app #wv.vA[data-part="2"] .a-k,#app #wv.vA[data-part="2"] .a-tap{color:#F7A3C3}
#app #wv.vA .a-t{margin:5px 0 0;font:700 22px/1.2 Montserrat,sans-serif;letter-spacing:-.015em;color:#fff;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#app #wv.vA .a-cap{display:flex;gap:9px;align-items:flex-start;margin:10px 0 0;min-height:2.7em;font:400 17px/1.35 'Source Sans 3',system-ui,sans-serif;color:rgba(255,255,255,.9)}
#app #wv.vA .a-tap{flex:none;margin-top:2px;color:#7FD0DB}
#app #wv.vA .a-stage{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;margin:12px 0 10px}
#app #wv.vA .a-f{position:relative;height:100%;aspect-ratio:836/1808;max-width:100%;border-radius:24px;overflow:hidden;background:#000;box-shadow:0 26px 60px rgba(0,0,0,.55),0 0 0 1px rgba(255,255,255,.12)}
#app #wv.vA video{display:block;width:100%;height:100%;object-fit:contain;background:#000;position:relative;z-index:0}
#app #wv.vA .a-big{z-index:2;position:absolute;left:50%;top:50%;width:76px;height:76px;margin:-38px 0 0 -38px;border-radius:50%;background:rgba(255,255,255,.95);color:#0D1F2B;display:grid;place-items:center;box-shadow:0 0 0 8px rgba(255,255,255,.18),0 10px 30px rgba(0,0,0,.45)}
#app #wv.vA .a-big .i-play{margin-left:4px}
#app #wv.vA .i-pause{display:none}
#app #wv.vA[data-state="playing"] .a-big{display:none}
#app #wv.vA[data-state="playing"] .a-pp .i-play{display:none}
#app #wv.vA[data-state="playing"] .a-pp .i-pause{display:block}
#app #wv .wv-spin{z-index:2;display:none;position:absolute;left:50%;top:50%;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;border:4px solid rgba(255,255,255,.25);border-top-color:#fff;animation:wvSpin .9s linear infinite}
#app #wv[data-load="1"][data-state="playing"] .wv-spin{display:block}
#app #wv.vA .a-ctl{display:grid;grid-template-columns:1fr 52px 64px 52px 1fr;align-items:center;gap:20px;height:64px}
#app #wv.vA .a-tm{font:600 14px/1 'Source Sans 3',system-ui,sans-serif;color:rgba(255,255,255,.7);font-variant-numeric:tabular-nums}
#app #wv.vA .a-tot{text-align:right}
#app #wv.vA .a-sk{width:52px;height:52px;border-radius:50%;display:grid;place-items:center;color:#fff}
#app #wv.vA .a-sk:active{background:rgba(255,255,255,.14)}
#app #wv.vA .a-pp{width:64px;height:64px;border-radius:50%;background:#fff;color:#0D1F2B;display:grid;place-items:center;box-shadow:0 8px 24px rgba(0,0,0,.35)}
#app #wv.vA .a-pp .i-play{margin-left:3px}
#app #wv .wv-end{display:none}
#app #wv[data-state="ended"] .wv-end{display:flex}
#app #wv.vA .a-end{position:absolute;inset:0;z-index:2;align-items:center;justify-content:center;padding:calc(env(safe-area-inset-top) + 56px) 24px calc(env(safe-area-inset-bottom) + 20px);background:rgba(7,17,24,.86);-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px);animation:wvIn .25s ease-out}
#app #wv.vA .a-ec{width:100%;max-width:360px;display:flex;flex-direction:column;align-items:center;text-align:center}
#app #wv.vA .a-tick{width:64px;height:64px;border-radius:50%;background:linear-gradient(160deg,#2DB36B,#178A4C);color:#fff;display:grid;place-items:center;box-shadow:0 10px 30px rgba(23,138,76,.45)}
#app #wv.vA .a-eh{margin:16px 0 8px;font:700 24px/1.2 Montserrat,sans-serif;letter-spacing:-.015em;color:#fff}
#app #wv.vA .a-ep{margin:0 0 18px;font:400 17px/1.4 'Source Sans 3',system-ui,sans-serif;color:rgba(255,255,255,.84)}
#app #wv.vA .a-up{width:100%;display:flex;align-items:center;gap:12px;padding:12px 14px;margin:0 0 16px;border-radius:16px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.12);text-align:left}
#app #wv.vA .a-upt{flex:none;width:34px;height:34px;border-radius:10px;background:linear-gradient(160deg,#CC2A63,#A3124F);display:grid;place-items:center;color:#fff}
#app #wv.vA .a-upx{display:flex;flex-direction:column;gap:2px;min-width:0}
#app #wv.vA .a-upk{font:800 12px/1.2 'Source Sans 3',system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#7FD0DB}
#app #wv.vA .a-upx b{font:700 17px/1.25 'Source Sans 3',system-ui,sans-serif;color:#fff}
#app #wv.vA .a-go{width:100%;height:56px;border-radius:16px;background:linear-gradient(#1A86AB,#0E6185);color:#fff;display:flex;align-items:center;justify-content:center;gap:10px;font:700 18px/1 'Source Sans 3',system-ui,sans-serif;box-shadow:0 10px 26px rgba(14,97,133,.45),inset 0 1px 0 rgba(255,255,255,.3)}
#app #wv.vA .a-again{width:100%;height:52px;margin-top:12px;border-radius:16px;border:1.5px solid rgba(255,255,255,.34)!important;color:#fff;display:flex;align-items:center;justify-content:center;gap:9px;font:700 17px/1 'Source Sans 3',system-ui,sans-serif}
#app #wv.vA .a-go:active,#app #wv.vA .a-again:active{opacity:.8}
@media (max-height:690px){#app #wv.vA .a-t{font-size:20px}#app #wv.vA .a-stage{margin:10px 0 6px}}
@media (max-height:600px){#app #wv.vA{padding-top:calc(env(safe-area-inset-top) + 2px);padding-bottom:calc(env(safe-area-inset-bottom) + 4px)}#app #wv.vA .a-info{padding-top:2px}#app #wv.vA .a-t{font-size:19px;margin-top:3px}#app #wv.vA .a-cap{margin-top:6px;font-size:16px}#app #wv.vA .a-stage{margin:8px 0 4px}#app #wv.vA .a-ctl{height:58px;grid-template-columns:1fr 48px 58px 48px 1fr}#app #wv.vA .a-pp{width:58px;height:58px}#app #wv.vA .a-sk{width:48px;height:48px}#app #wv.vA .a-eh{font-size:21px;margin-top:12px}#app #wv.vA .a-ep{margin-bottom:12px;font-size:16px}#app #wv.vA .a-up{margin-bottom:12px;padding:9px 12px}#app #wv.vA .a-tick{width:54px;height:54px}}
@media (prefers-reduced-motion:reduce){#app #wv,#app #wv .wv-end{animation:none!important}#app #wv .wv-spin{animation-duration:2.4s}}
@media (prefers-reduced-transparency:reduce){#app #wv.vA .a-end{background:#0D1F2B;-webkit-backdrop-filter:none;backdrop-filter:none}}
html.wv-open,html.wv-open body{overflow:hidden}
"""

# ================================================================ B · Guide skin (5.16)
groups = ''
for g in range(3):
    groups += '<span class="b-g">' + ''.join(
        f'<button type="button" class="wv-seg" data-i="{k}" aria-label="Step {k + 1}: {steps[k]["t"]}"><span><i></i></span></button>' for k in (2 * g, 2 * g + 1)) + '</span>'
recap = ''.join(f'<li><span class="b-rt">{TICK(14, 3)}</span><span>{k + 1}. {s["t"]}</span></li>' for k, s in enumerate(steps))
B_HTML = f'''<div class="wv vB" id="wv" role="dialog" aria-modal="true" aria-label="The whole sign-in, all 6 steps" hidden>
  <header class="b-hdr">
    <div class="b-r1"><span class="b-tile" id="wv-ic">{ICON(steps[0]["ic"])}</span><p class="b-lbl"><span class="b-play"><span id="wv-k">Step 1 of {N}</span> · <span id="wv-part">{steps[0]["p"]}</span></span><span class="b-endl">All 6 steps watched</span></p><button type="button" class="wv-close b-x" aria-label="Close the video">{X}</button></div>
    <h2 class="b-t" tabindex="-1"><span class="b-play" id="wv-t">{steps[0]["t"]}</span><span class="b-endl">Now go step by step</span></h2>
    <div class="b-prog" role="group" aria-label="Steps">{groups}</div>
  </header>
  <div class="b-body">
    <figure class="b-clip" id="wv-f">{VIDEO}<button type="button" class="b-big" id="wv-big" aria-label="Play"><span class="b-bpi">{PP(30)}</span><span class="b-bpl">Play</span></button>{SPIN}
      <div class="b-capc"><span class="b-num" id="wv-kn">1</span><span id="wv-cap" aria-live="polite">{steps[0]["c"][0]}</span></div></figure>
    <div class="b-col"><p class="b-gl">In this step</p><ol class="b-list" id="wv-tasks" aria-label="Tasks in this step"></ol>
      <div class="b-up"><p class="b-gl">Up next</p><p class="b-upc" id="wv-up">{steps[1]["t"]}</p></div></div>
    <div class="wv-end b-end"><div class="b-ec"><span class="b-et">{TICK(26)}</span><h3 class="b-eh" id="wv-eh" tabindex="-1">That’s the whole sign-in</h3><p class="b-ep">Now do it on your phone, one step at a time. Each step has its own short video.</p><ol class="b-recap">{recap}</ol></div></div>
  </div>
  <nav class="b-nav" aria-label="Video controls">
    <p class="b-hint">{INFO}<span class="b-play">Watching the whole sign-in · <span id="wv-now">0:00</span> of {TOT}</span><span class="b-endl">Tap Begin to go step by step</span></p>
    <button type="button" class="b-btn b-back b-play" id="wv-prev">{PREV}<span>Previous</span></button><button type="button" class="b-btn b-back b-endl" id="wv-again">{AGAIN}<span>Watch again</span></button>
    <button type="button" class="b-menu b-play" id="wv-pp" aria-label="Play">{PP(22)}<span class="ml" id="wv-ppl">Play</span></button>    <button type="button" class="b-btn b-next b-play" id="wv-next"><span>Next step</span>{NEXT}</button><button type="button" class="b-btn b-next b-endl" id="wv-go"><span>Begin</span>{ARROW}</button>
  </nav>
</div>'''

B_CSS = """
/* 5.16 mock-up B · the step pages' own skin */
#app #wv.vB{--bx-ink:#0F2A3D;--bx-sub:#3D4D59;--bx-acc:#0E6185;--bx-crim:#A3124F;--bx-done:#0E6185;--bx-cur:#B8124A;--bx-pend:rgba(14,97,133,.16);--bx-glass:linear-gradient(135deg,rgba(255,255,255,.8),rgba(255,255,255,.46));--bx-gb:rgba(255,255,255,.92);--bx-card:rgba(255,255,255,.94);--bx-cb:rgba(15,42,61,.06);--bx-nav:rgba(255,255,255,.6);--bx-bk:rgba(255,255,255,.65);--bx-bkb:rgba(14,97,133,.45);--bx-bar:rgba(15,42,61,.12);--bx-fill:#1E7A46;
  position:fixed;inset:0;z-index:3000;display:flex;flex-direction:column;padding:calc(env(safe-area-inset-top) + 12px) 12px calc(env(safe-area-inset-bottom) + 12px);color:var(--bx-ink);font-family:'Source Sans 3',system-ui,sans-serif;-webkit-user-select:none;user-select:none;animation:wvIn .2s ease-out;
  background:radial-gradient(circle at 8% 18%,rgba(150,212,236,.7),transparent 40%),radial-gradient(circle at 96% 46%,rgba(246,196,214,.5),transparent 36%),radial-gradient(circle at 18% 96%,rgba(176,224,242,.85),transparent 44%),linear-gradient(175deg,#E6F3FA 0%,#F5FAFD 55%,#EAF4FA 100%)}
@media (prefers-color-scheme:dark){#app #wv.vB{--bx-ink:#F2F7FA;--bx-sub:#AEBFCA;--bx-acc:#6CC4E6;--bx-crim:#FF8DB8;--bx-done:#6CC4E6;--bx-cur:#FF5C99;--bx-pend:rgba(108,196,230,.16);--bx-glass:linear-gradient(135deg,rgba(21,42,55,.8),rgba(21,42,55,.46));--bx-gb:rgba(62,98,118,.92);--bx-card:rgba(21,42,55,.94);--bx-cb:rgba(200,225,240,.06);--bx-nav:rgba(21,42,55,.6);--bx-bk:rgba(21,42,55,.65);--bx-bkb:rgba(108,196,230,.45);--bx-bar:rgba(200,225,240,.12);--bx-fill:#6CD69A;
  background:radial-gradient(circle at 8% 18%,rgba(26,134,171,.3),transparent 40%),radial-gradient(circle at 96% 46%,rgba(184,18,74,.16),transparent 36%),radial-gradient(circle at 18% 96%,rgba(26,134,171,.22),transparent 44%),linear-gradient(175deg,#0B1A24 0%,#0F2230 55%,#0C1C27 100%)}}
#app #wv[hidden]{display:none!important}
@keyframes wvIn{from{opacity:0}to{opacity:1}}
@keyframes wvSpin{to{transform:rotate(360deg)}}
#app #wv button{-webkit-appearance:none;appearance:none;border:0;margin:0;padding:0;font:inherit;color:inherit;background:none;cursor:pointer;-webkit-tap-highlight-color:transparent;touch-action:manipulation}
#app #wv button:focus-visible,#app #wv h2:focus-visible,#app #wv h3:focus-visible{outline:3px solid #1A86AB;outline-offset:3px}
#app #wv h2:focus,#app #wv h3:focus{outline:none}
#app #wv.vB:not([data-state="ended"]) .b-endl{display:none!important}
#app #wv.vB[data-state="ended"] .b-play{display:none!important}
#app #wv.vB .b-hdr{flex:none;display:flex;flex-direction:column;gap:6px;padding:12px 16px 0;border-radius:26px;background:var(--bx-glass);border:1px solid var(--bx-gb);box-shadow:0 14px 36px rgba(15,42,61,.11),inset 0 1px 0 rgba(255,255,255,.9);-webkit-backdrop-filter:blur(24px) saturate(1.8);backdrop-filter:blur(24px) saturate(1.8)}
#app #wv.vB .b-r1{display:flex;align-items:center;gap:10px;min-height:26px}
#app #wv.vB .b-tile{flex:none;width:26px;height:26px;border-radius:8px;display:grid;place-items:center;color:#fff;background:linear-gradient(160deg,#CC2A63,#A3124F);box-shadow:0 3px 8px rgba(184,18,74,.28),inset 0 1px 0 rgba(255,255,255,.28)}
#app #wv.vB[data-state="ended"] .b-tile{background:linear-gradient(160deg,#2DB36B,#178A4C);box-shadow:0 3px 8px rgba(23,138,76,.3)}
#app #wv.vB .b-lbl{flex:1;min-width:0;margin:0;font:800 12px/16px 'Source Sans 3',system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--bx-crim);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#app #wv.vB .b-x{flex:none;width:36px;height:36px;margin:-6px -6px -6px 0;border-radius:50%;display:grid;place-items:center;color:var(--bx-acc);background:var(--bx-bk);border:1px solid var(--bx-bkb)!important;position:relative}
#app #wv.vB .b-x::after{content:"";position:absolute;inset:-5px}
#app #wv.vB .b-t{margin:2px 0 0;font:800 24.7px/1.12 Montserrat,system-ui,sans-serif;letter-spacing:-.02em;color:var(--bx-ink);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#app #wv.vB .b-prog{display:flex;gap:12px;height:24px;margin:0 2px}
#app #wv.vB .b-g{flex:1;display:grid;grid-template-columns:1fr 1fr;gap:5px}
#app #wv.vB .wv-seg{position:relative;display:flex;align-items:center}
#app #wv.vB .wv-seg::after{content:"";position:absolute;left:0;right:0;top:-10px;bottom:-10px}
#app #wv.vB .wv-seg span{display:block;width:100%;height:5px;border-radius:3px;background:var(--bx-pend);overflow:hidden}
#app #wv.vB .wv-seg i{display:block;width:100%;height:100%;transform:scaleX(0);transform-origin:0 50%;background:var(--bx-done)}
#app #wv.vB .wv-seg.on span{height:7px;border-radius:4px;box-shadow:0 0 0 3px rgba(184,18,74,.15)}
#app #wv.vB .wv-seg.on i{background:var(--bx-cur)}
#app #wv.vB .b-body{flex:1;min-height:0;display:flex;gap:10px;margin:12px 0;position:relative}
#app #wv.vB .b-clip{position:relative;flex:none;height:100%;aspect-ratio:836/1808;max-width:56%;margin:0;border-radius:22px;overflow:hidden;background:#9E9E9E;border:1px solid rgba(15,42,61,.14);box-shadow:0 14px 32px rgba(15,42,61,.2)}
#app #wv.vB video{display:block;width:100%;height:100%;object-fit:cover;background:#9E9E9E;position:relative;z-index:0}
#app #wv.vB .b-big{z-index:2;position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;background:radial-gradient(circle,rgba(8,20,30,.18),rgba(8,20,30,.42));color:#1E7A46}
#app #wv.vB .b-bpi{width:78px;height:78px;border-radius:50%;background:#fff;display:grid;place-items:center;box-shadow:0 0 0 6px rgba(255,255,255,.5),0 10px 26px rgba(0,0,0,.35)}
#app #wv.vB .b-bpi .i-play{margin-left:4px}
#app #wv.vB .b-bpl{padding:7px 14px;border-radius:999px;background:rgba(255,255,255,.95);color:#0F2A3D;font:700 15px/1.4 'Source Sans 3',system-ui,sans-serif;box-shadow:0 4px 12px rgba(0,0,0,.2)}
#app #wv.vB .i-pause{display:none}
#app #wv.vB[data-state="playing"] .b-big{display:none}
#app #wv.vB[data-state="playing"] .b-menu .i-play{display:none}
#app #wv.vB[data-state="playing"] .b-menu .i-pause{display:block}
#app #wv .wv-spin{z-index:2;display:none;position:absolute;left:50%;top:50%;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;border:4px solid rgba(255,255,255,.35);border-top-color:#fff;animation:wvSpin .9s linear infinite}
#app #wv[data-load="1"][data-state="playing"] .wv-spin{display:block}
#app #wv.vB .b-capc{z-index:2;position:absolute;left:8px;right:8px;bottom:8px;display:flex;gap:8px;align-items:flex-start;padding:9px 10px;border-radius:14px;background:rgba(255,255,255,.96);color:#0F2A3D;font:600 15px/1.3 'Source Sans 3',system-ui,sans-serif;box-shadow:0 6px 18px rgba(0,0,0,.22)}
#app #wv.vB .b-num{flex:none;width:22px;height:22px;border-radius:7px;display:grid;place-items:center;background:#0E6185;color:#fff;font:700 13px/1 'Source Sans 3',system-ui,sans-serif}
#app #wv.vB[data-state="paused"] .b-capc{display:none}
#app #wv.vB .b-col{flex:1;min-width:0;display:flex;flex-direction:column;gap:8px}
#app #wv.vB .b-gl{margin:0;padding:2px 4px 0;font:700 12.5px/1 'Source Sans 3',system-ui,sans-serif;letter-spacing:.07em;text-transform:uppercase;color:var(--bx-sub)}
#app #wv.vB .b-list{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:7px}
#app #wv.vB .b-list button{width:100%;display:flex;flex-direction:column;padding:7px 9px;border-radius:14px;background:var(--bx-card);border:2px solid var(--bx-cb)!important;box-shadow:0 8px 24px rgba(15,42,61,.07);text-align:left;min-height:44px}
#app #wv.vB .b-list .row{display:flex;gap:9px;align-items:center}
#app #wv.vB .b-list .badge{flex:none;width:26px;height:26px;border-radius:8px;display:grid;place-items:center;background:transparent;border:1px solid rgba(14,97,133,.35);color:var(--bx-acc);font:700 15px/1 'Source Sans 3',system-ui,sans-serif}
#app #wv.vB .b-list .tx{font:700 16px/1.2 'Source Sans 3',system-ui,sans-serif;color:var(--bx-ink)}
#app #wv.vB .b-list .bar{display:block;height:5px;margin:6px 0 0;border-radius:3px;background:var(--bx-bar);overflow:hidden}
#app #wv.vB .b-list .bar i{display:block;height:100%;transform:scaleX(0);transform-origin:0 50%;background:var(--bx-fill)}
#app #wv.vB .b-list button.on{border-color:#1A86AB!important;box-shadow:0 8px 24px rgba(14,97,133,.18)}
#app #wv.vB .b-list button.on .badge{background:#0E6185;border-color:#0E6185;color:#fff}
#app #wv.vB .b-list button.done .badge{background:#1E7A46;border-color:#1E7A46;color:#fff}
#app #wv.vB .b-up{margin-top:auto;display:flex;flex-direction:column;gap:6px}
#app #wv.vB .b-upc{margin:0;padding:9px 11px;border-radius:14px;border:1.5px dashed rgba(14,97,133,.3);font:600 15px/1.25 'Source Sans 3',system-ui,sans-serif;color:var(--bx-sub)}
#app #wv .wv-end{display:none}
#app #wv.vB[data-state="ended"] .wv-end{display:flex}
#app #wv.vB[data-state="ended"] .b-clip,#app #wv.vB[data-state="ended"] .b-col{visibility:hidden}
#app #wv.vB .b-end{position:absolute;inset:0;align-items:center;justify-content:center;border-radius:22px;background:var(--bx-card);border:1px solid var(--bx-gb);box-shadow:0 14px 36px rgba(15,42,61,.12);padding:18px;animation:wvIn .25s ease-out}
#app #wv.vB .b-ec{width:100%;max-width:340px;display:flex;flex-direction:column;align-items:center;text-align:center}
#app #wv.vB .b-et{width:56px;height:56px;border-radius:18px;background:linear-gradient(160deg,#2DB36B,#178A4C);color:#fff;display:grid;place-items:center;box-shadow:0 8px 22px rgba(23,138,76,.35)}
#app #wv.vB .b-eh{margin:14px 0 6px;font:800 22px/1.2 Montserrat,system-ui,sans-serif;letter-spacing:-.015em;color:var(--bx-ink)}
#app #wv.vB .b-ep{margin:0 0 14px;font:400 17px/1.4 'Source Sans 3',system-ui,sans-serif;color:var(--bx-sub)}
#app #wv.vB .b-recap{list-style:none;margin:0;padding:0;width:100%;display:flex;flex-direction:column;gap:7px;text-align:left}
#app #wv.vB .b-recap li{display:flex;gap:9px;align-items:center;font:600 16px/1.2 'Source Sans 3',system-ui,sans-serif;color:var(--bx-ink)}
#app #wv.vB .b-rt{flex:none;width:22px;height:22px;border-radius:50%;background:#1E7A46;color:#fff;display:grid;place-items:center}
#app #wv.vB .b-nav{flex:none;display:flex;flex-wrap:wrap;align-items:center;column-gap:12px;row-gap:8px;padding:10px 12px;border-radius:24px;background:var(--bx-nav);border:1px solid var(--bx-gb);box-shadow:0 10px 30px rgba(15,42,61,.08),inset 0 1px 0 rgba(255,255,255,.6);-webkit-backdrop-filter:blur(24px) saturate(1.8);backdrop-filter:blur(24px) saturate(1.8)}
#app #wv.vB .b-hint{flex:0 0 100%;margin:0;display:flex;align-items:center;justify-content:center;gap:6px;font:400 15px/19px 'Source Sans 3',system-ui,sans-serif;color:var(--bx-sub);font-variant-numeric:tabular-nums}
#app #wv.vB .b-btn{flex:1 1 0;height:50px;border-radius:14px;display:flex;align-items:center;justify-content:center;gap:8px;padding:0 8px;font:700 17px/1 'Source Sans 3',system-ui,sans-serif}
#app #wv.vB .b-back{background:var(--bx-bk);border:1px solid var(--bx-bkb)!important;color:var(--bx-acc);box-shadow:inset 0 1px 0 rgba(255,255,255,.6)}
#app #wv.vB .b-next{background:linear-gradient(#1A86AB,#0E6185);color:#fff;box-shadow:0 8px 20px rgba(14,97,133,.3),inset 0 1px 0 rgba(255,255,255,.35)}
#app #wv.vB .b-menu{flex:0 0 70px;height:50px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;color:var(--bx-acc);font:700 13px/13px 'Source Sans 3',system-ui,sans-serif}
#app #wv.vB .b-btn:active,#app #wv.vB .b-menu:active{opacity:.75}
@media (max-height:749px), (max-width:380px) and (max-height:800px){#app #wv.vB .b-t{font-size:min(24.7px,calc((100vw - 60px)/14.5))}}
@media (max-height:690px){#app #wv.vB .b-hint{display:none}#app #wv.vB .b-capc{display:none}#app #wv.vB .b-t{font-size:min(23px,calc((100vw - 60px)/14.5))}#app #wv.vB .b-body{margin:10px 0}}
@media (max-height:600px){#app #wv.vB{padding-top:calc(env(safe-area-inset-top) + 8px);padding-bottom:calc(env(safe-area-inset-bottom) + 8px)}#app #wv.vB .b-hdr{padding:10px 14px 0;gap:4px}#app #wv.vB .b-t{font-size:min(21px,calc((100vw - 60px)/14.5))}#app #wv.vB .b-body{margin:8px 0}#app #wv.vB .b-list button{padding:5px 8px}#app #wv.vB .b-list .tx{font-size:15px}#app #wv.vB .b-list .bar{margin-top:5px}#app #wv.vB .b-capc{font-size:14px;padding:7px 8px}#app #wv.vB .b-nav{padding:8px 10px}#app #wv.vB .b-btn,#app #wv.vB .b-menu{height:46px}#app #wv.vB .b-up{display:none}#app #wv.vB .b-et{width:46px;height:46px}#app #wv.vB .b-eh{font-size:20px;margin-top:10px}#app #wv.vB .b-ep{font-size:16px;margin-bottom:10px}#app #wv.vB .b-recap{gap:4px}#app #wv.vB .b-recap li{font-size:15px}}
@media (prefers-reduced-motion:reduce){#app #wv,#app #wv .wv-end{animation:none!important}#app #wv .wv-spin{animation-duration:2.4s}}
@media (prefers-reduced-transparency:reduce){#app #wv.vB .b-hdr,#app #wv.vB .b-nav{background:var(--c-glass-solid);-webkit-backdrop-filter:none;backdrop-filter:none}}
html.wv-open,html.wv-open body{overflow:hidden}
"""

# ================================================================ C · Calm (5.17)
dots = ''.join(f'<button type="button" class="wv-seg c-dot g{s["g"]}" data-i="{k}" aria-label="Step {k + 1}: {s["t"]}"><span class="c-n">{k + 1}</span><span class="c-dt">{TICK(14, 3.2)}</span></button>' for k, s in enumerate(steps))
C_HTML = f'''<div class="wv vC" id="wv" role="dialog" aria-modal="true" aria-label="The whole sign-in, all 6 steps" hidden>
  <div class="c-top"><p class="c-lbl">The whole sign-in <span class="c-len">· {MM} min {SS} s</span></p><button type="button" class="wv-close c-x" aria-label="Close the video">{X}</button></div>
  <div class="c-steps" role="group" aria-label="Steps"><span class="c-line" data-total><i></i></span>{dots}</div>
  <div class="c-head"><p class="c-k"><span id="wv-k">Step 1 of {N}</span> · <span id="wv-part">{steps[0]["p"]}</span></p><h2 class="c-t" id="wv-t" tabindex="-1">{steps[0]["t"]}</h2></div>
  <div class="c-stage"><div class="c-f" id="wv-f">{VIDEO}<button type="button" class="c-big" id="wv-big" aria-label="Play">{PP(30)}</button>{SPIN}</div></div>
  <div class="c-cap"><span class="c-ci">{TAP}</span><p id="wv-cap" aria-live="polite">{steps[0]["c"][0]}</p></div>
  <div class="c-ctl"><span class="c-tm" id="wv-now">0:00</span><button type="button" class="c-sk" id="wv-prev" aria-label="Previous step">{PREV}</button><button type="button" class="c-pp" id="wv-pp" aria-label="Play">{PP(26)}</button><button type="button" class="c-sk" id="wv-next" aria-label="Next step">{NEXT}</button><span class="c-tm c-tot" aria-hidden="true">{TOT}</span></div>
  <div class="wv-end c-end"><div class="c-ec"><span class="c-tick">{TICK(30, 2.6)}</span><h3 class="c-eh" id="wv-eh" tabindex="-1">You’ve seen the whole sign-in</h3><p class="c-ep">Well done. Now we’ll go through it together, one step at a time, at your own pace.</p><button type="button" class="c-go" id="wv-go"><span>Go step by step</span>{ARROW}</button><button type="button" class="c-again" id="wv-again">{AGAIN}<span>Watch again</span></button></div></div>
</div>'''

C_CSS = """
/* 5.17 mock-up C · Calm: light, airy and soft */
#app #wv.vC{--c-ink:#1E2F3A;--c-sub:#56666F;--c-acc:#17767A;--c-card:#fff;--c-cardb:rgba(30,47,58,.06);--c-pend:#C9D6DA;
  position:fixed;inset:0;z-index:3000;display:flex;flex-direction:column;padding:calc(env(safe-area-inset-top) + 6px) 20px calc(env(safe-area-inset-bottom) + 10px);color:var(--c-ink);font-family:'Source Sans 3',system-ui,sans-serif;-webkit-user-select:none;user-select:none;animation:wvIn .25s ease-out;
  background:radial-gradient(circle at 0% 0%,rgba(178,232,221,.55),transparent 45%),radial-gradient(circle at 100% 38%,rgba(255,221,204,.45),transparent 40%),radial-gradient(circle at 20% 100%,rgba(191,226,247,.6),transparent 50%),linear-gradient(180deg,#F5FBFB 0%,#F2F8F7 50%,#F6F9FC 100%)}
@media (prefers-color-scheme:dark){#app #wv.vC{--c-ink:#EAF3F4;--c-sub:#A9BCC2;--c-acc:#7FD8D2;--c-card:#18272F;--c-cardb:rgba(255,255,255,.06);--c-pend:#3A4D55;
  background:radial-gradient(circle at 0% 0%,rgba(45,140,130,.28),transparent 45%),radial-gradient(circle at 100% 38%,rgba(190,110,90,.16),transparent 40%),radial-gradient(circle at 20% 100%,rgba(50,110,160,.25),transparent 50%),linear-gradient(180deg,#0F1A20 0%,#111E24 50%,#0E1A21 100%)}}
#app #wv[hidden]{display:none!important}
@keyframes wvIn{from{opacity:0}to{opacity:1}}
@keyframes wvSpin{to{transform:rotate(360deg)}}
#app #wv button{-webkit-appearance:none;appearance:none;border:0;margin:0;padding:0;font:inherit;color:inherit;background:none;cursor:pointer;-webkit-tap-highlight-color:transparent;touch-action:manipulation}
#app #wv button:focus-visible,#app #wv h2:focus-visible,#app #wv h3:focus-visible{outline:3px solid #2BA3A8;outline-offset:3px}
#app #wv h2:focus,#app #wv h3:focus{outline:none}
#app #wv.vC .c-top{display:flex;align-items:center;justify-content:space-between;height:44px}
#app #wv.vC .c-lbl{margin:0;font:700 15px/1.2 'Source Sans 3',system-ui,sans-serif;color:var(--c-acc)}
#app #wv.vC .c-len{font-weight:600;color:var(--c-sub)}
#app #wv.vC .c-x{width:44px;height:44px;margin-right:-6px;border-radius:50%;display:grid;place-items:center;background:var(--c-card);color:var(--c-ink);box-shadow:0 6px 18px rgba(30,70,80,.12),0 0 0 1px var(--c-cardb)}
#app #wv.vC .c-steps{position:relative;display:flex;justify-content:space-between;align-items:center;height:44px;margin:4px 0 0}
#app #wv.vC .c-line{position:absolute;left:14px;right:14px;top:50%;height:3px;margin-top:-1.5px;border-radius:2px;background:var(--c-pend);overflow:hidden}
#app #wv.vC .c-line i{display:block;height:100%;transform:scaleX(0);transform-origin:0 50%;background:linear-gradient(90deg,#45B6B0,#5C9BE0 50%,#E07A9E)}
#app #wv.vC .c-dot{position:relative;z-index:1;width:28px;height:28px;border-radius:50%;display:grid;place-items:center;background:var(--c-card);box-shadow:0 0 0 1.5px var(--c-pend);color:var(--c-sub);font:700 14px/1 'Source Sans 3',system-ui,sans-serif;transition:box-shadow .25s,background .25s}
#app #wv.vC .c-dot::after{content:"";position:absolute;inset:-8px}
#app #wv.vC .c-dt{display:none}
#app #wv.vC .c-dot.done{background:#45B6B0;box-shadow:none;color:#fff}
#app #wv.vC .c-dot.g1.done{background:#5C9BE0}
#app #wv.vC .c-dot.g2.done{background:#E07A9E}
#app #wv.vC .c-dot.done .c-n{display:none}
#app #wv.vC .c-dot.done .c-dt{display:block}
#app #wv.vC .c-dot.on{box-shadow:0 0 0 2.5px #45B6B0,0 0 0 8px rgba(69,182,176,.16);color:#17767A}
#app #wv.vC .c-dot.g1.on{box-shadow:0 0 0 2.5px #5C9BE0,0 0 0 8px rgba(92,155,224,.16);color:#2F6DB5}
#app #wv.vC .c-dot.g2.on{box-shadow:0 0 0 2.5px #E07A9E,0 0 0 8px rgba(224,122,158,.16);color:#B23D68}
#app #wv.vC .c-head{margin:10px 2px 0;text-align:center}
#app #wv.vC .c-k{margin:0;font:600 15px/1.25 'Source Sans 3',system-ui,sans-serif;color:var(--c-sub)}
#app #wv.vC .c-t{margin:3px 0 0;font:700 22px/1.2 Montserrat,sans-serif;letter-spacing:-.015em;color:var(--c-ink);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#app #wv.vC .c-stage{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;margin:14px 0 12px}
#app #wv.vC .c-f{position:relative;height:100%;aspect-ratio:836/1808;max-width:100%;border-radius:28px;overflow:hidden;background:#EEF2F3;border:5px solid var(--c-card);box-shadow:0 26px 54px rgba(30,80,90,.18),0 2px 6px rgba(30,80,90,.08)}
#app #wv.vC video{display:block;width:100%;height:100%;object-fit:cover;background:#EEF2F3;position:relative;z-index:0}
#app #wv.vC .c-big{z-index:2;position:absolute;left:50%;top:50%;width:74px;height:74px;margin:-37px 0 0 -37px;border-radius:50%;background:rgba(255,255,255,.96);color:#17767A;display:grid;place-items:center;box-shadow:0 0 0 10px rgba(255,255,255,.35),0 12px 30px rgba(30,80,90,.25)}
#app #wv.vC .c-big .i-play{margin-left:4px}
#app #wv.vC .i-pause{display:none}
#app #wv.vC[data-state="playing"] .c-big{display:none}
#app #wv.vC[data-state="playing"] .c-pp .i-play{display:none}
#app #wv.vC[data-state="playing"] .c-pp .i-pause{display:block}
#app #wv .wv-spin{z-index:2;display:none;position:absolute;left:50%;top:50%;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;border:4px solid rgba(23,118,122,.2);border-top-color:#17767A;animation:wvSpin .9s linear infinite}
#app #wv[data-load="1"][data-state="playing"] .wv-spin{display:block}
#app #wv.vC .c-cap{display:flex;gap:12px;align-items:center;min-height:68px;padding:10px 16px;border-radius:20px;background:var(--c-card);box-shadow:0 10px 28px rgba(30,70,80,.1),0 0 0 1px var(--c-cardb)}
#app #wv.vC .c-ci{flex:none;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:rgba(69,182,176,.14);color:#17767A}
#app #wv.vC[data-part="1"] .c-ci{background:rgba(92,155,224,.14);color:#2F6DB5}
#app #wv.vC[data-part="2"] .c-ci{background:rgba(224,122,158,.14);color:#B23D68}
#app #wv.vC .c-cap p{margin:0;font:600 17px/1.3 'Source Sans 3',system-ui,sans-serif;color:var(--c-ink)}
#app #wv.vC .c-ctl{display:grid;grid-template-columns:1fr 50px 64px 50px 1fr;align-items:center;gap:20px;height:64px;margin-top:10px}
#app #wv.vC .c-tm{font:600 14px/1 'Source Sans 3',system-ui,sans-serif;color:var(--c-sub);font-variant-numeric:tabular-nums}
#app #wv.vC .c-tot{text-align:right}
#app #wv.vC .c-sk{width:50px;height:50px;border-radius:50%;display:grid;place-items:center;background:var(--c-card);color:var(--c-ink);box-shadow:0 6px 16px rgba(30,70,80,.1),0 0 0 1px var(--c-cardb)}
#app #wv.vC .c-pp{width:64px;height:64px;border-radius:50%;display:grid;place-items:center;color:#fff;background:linear-gradient(160deg,#3DB5B0,#17767A);box-shadow:0 12px 26px rgba(23,118,122,.35)}
#app #wv.vC .c-pp .i-play{margin-left:3px}
#app #wv.vC .c-sk:active,#app #wv.vC .c-pp:active{transform:scale(.96)}
#app #wv .wv-end{display:none}
#app #wv[data-state="ended"] .wv-end{display:flex}
#app #wv.vC .c-end{position:absolute;inset:0;z-index:2;align-items:center;justify-content:center;padding:calc(env(safe-area-inset-top) + 30px) 22px calc(env(safe-area-inset-bottom) + 22px);background:rgba(244,250,250,.82);-webkit-backdrop-filter:blur(18px);backdrop-filter:blur(18px);animation:wvIn .3s ease-out}
@media (prefers-color-scheme:dark){#app #wv.vC .c-end{background:rgba(14,24,30,.85)}#app #wv.vC .c-dot.on{color:#7FD8D2}#app #wv.vC .c-dot.g1.on{color:#9BC8F5}#app #wv.vC .c-dot.g2.on{color:#F7A3C3}#app #wv.vC .c-ci{color:#7FD8D2!important}#app #wv.vC .c-tick{color:#5FD3A8}#app #wv.vC .c-x{color:#EAF3F4}}
#app #wv.vC .c-ec{width:100%;max-width:360px;display:flex;flex-direction:column;align-items:center;text-align:center;padding:28px 22px 22px;border-radius:28px;background:var(--c-card);box-shadow:0 24px 60px rgba(30,70,80,.16),0 0 0 1px var(--c-cardb)}
#app #wv.vC .c-tick{width:68px;height:68px;border-radius:50%;display:grid;place-items:center;color:#1E8A6B;background:rgba(69,182,150,.16);box-shadow:0 0 0 10px rgba(69,182,150,.07)}
#app #wv.vC .c-eh{margin:18px 0 8px;font:700 23px/1.2 Montserrat,sans-serif;letter-spacing:-.015em;color:var(--c-ink)}
#app #wv.vC .c-ep{margin:0 0 22px;font:400 17px/1.4 'Source Sans 3',system-ui,sans-serif;color:var(--c-sub)}
#app #wv.vC .c-go{width:100%;height:56px;border-radius:999px;display:flex;align-items:center;justify-content:center;gap:10px;color:#fff;background:linear-gradient(160deg,#3DB5B0,#17767A);font:700 18px/1 'Source Sans 3',system-ui,sans-serif;box-shadow:0 12px 26px rgba(23,118,122,.32)}
#app #wv.vC .c-again{width:100%;height:52px;margin-top:10px;border-radius:999px;display:flex;align-items:center;justify-content:center;gap:9px;color:var(--c-acc);font:700 17px/1 'Source Sans 3',system-ui,sans-serif}
#app #wv.vC .c-go:active,#app #wv.vC .c-again:active{opacity:.8}
@media (max-height:690px){#app #wv.vC .c-t{font-size:20px}#app #wv.vC .c-stage{margin:10px 0 8px}#app #wv.vC .c-cap{min-height:62px}}
@media (max-height:600px){#app #wv.vC{padding-top:calc(env(safe-area-inset-top) + 2px);padding-bottom:calc(env(safe-area-inset-bottom) + 4px)}#app #wv.vC .c-steps{margin-top:0;height:40px}#app #wv.vC .c-head{margin-top:4px}#app #wv.vC .c-k{font-size:14px}#app #wv.vC .c-t{font-size:19px}#app #wv.vC .c-stage{margin:8px 0 6px}#app #wv.vC .c-cap{min-height:56px;padding:7px 12px;gap:10px}#app #wv.vC .c-cap p{font-size:16px}#app #wv.vC .c-ci{width:30px;height:30px}#app #wv.vC .c-ctl{height:56px;margin-top:6px;grid-template-columns:1fr 46px 56px 46px 1fr}#app #wv.vC .c-pp{width:56px;height:56px}#app #wv.vC .c-sk{width:46px;height:46px}#app #wv.vC .c-ec{padding:20px 18px 16px}#app #wv.vC .c-tick{width:56px;height:56px}#app #wv.vC .c-eh{font-size:20px;margin-top:14px}#app #wv.vC .c-ep{font-size:16px;margin-bottom:16px}}
@media (prefers-reduced-motion:reduce){#app #wv,#app #wv .wv-end{animation:none!important}#app #wv.vC .c-dot{transition:none}#app #wv .wv-spin{animation-duration:2.4s}}
@media (prefers-reduced-transparency:reduce){#app #wv.vC .c-end{background:#F4FAFA;-webkit-backdrop-filter:none;backdrop-filter:none}}
html.wv-open,html.wv-open body{overflow:hidden}
"""

# ================================================================ one script for all three
def JS(v):
    data = json.dumps(steps, ensure_ascii=False)
    return '''<script>
/* %(v)s mock-up: the whole sign-in in one full-screen video, then step by step */
(function(){
  var d=document, wv=d.getElementById('wv'), v=d.getElementById('wv-v'), openB=d.getElementById('wl-open'), stepB=d.getElementById('wl-step');
  if(!wv||!v||!openB) return;
  var S=%(data)s, N=S.length, TOTAL=%(total)s;
  var BASE=/\\/preview\\/[^/]*$/.test(location.pathname)?'../':'';
  var $=function(id){ return d.getElementById(id); };
  var segs=[].slice.call(wv.querySelectorAll('.wv-seg')), tot=[].slice.call(wv.querySelectorAll('[data-total] i'));
  var K=$('wv-k'), P=$('wv-part'), T=$('wv-t'), C=$('wv-cap'), NOW=$('wv-now'), IC=$('wv-ic'), TK=$('wv-tasks'), UP=$('wv-up'), PPL=$('wv-ppl'), KN=$('wv-kn'), pp=$('wv-pp');
  var cur=-1, capK=-1, raf=0, ended=false, back=null, err=false, tasks=[];
  function fmt(t){ t=Math.max(0,Math.floor(t+0.001)); return Math.floor(t/60)+':'+('0'+t%%60).slice(-2); }
  function txt(el,s){ if(el&&el.textContent!==s) el.textContent=s; }
  function esc(s){ return String(s).replace(/[&<>"]/g,function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
  function stepAt(t){ for(var i=N-1;i>0;i--){ if(t>=S[i].s-0.03) return i; } return 0; }
  function setStep(i){ var st=S[i];
    txt(K,'Step '+(i+1)+' of '+N); txt(P,st.p); txt(T,st.t); wv.setAttribute('data-part',st.g);
    if(IC) IC.innerHTML='<svg aria-hidden="true" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'+st.ic+'</svg>';
    if(UP) txt(UP, i<N-1 ? 'Step '+(i+2)+' · '+S[i+1].t : 'You are signed in');
    if(TK){ TK.innerHTML=st.k.map(function(x,n){ return '<li><button type="button" data-k="'+n+'" aria-label="Task '+(n+1)+' of '+st.k.length+': '+esc(st.c[n])+'"><span class="row"><span class="badge">'+(n+1)+'</span><span class="tx">'+esc(x)+'</span></span><span class="bar"><i></i></span></button></li>'; }).join('');
      tasks=[].slice.call(TK.querySelectorAll('button'));
      tasks.forEach(function(b){ b.addEventListener('click',function(){ seek(S[cur].s+S[cur].ch[+b.getAttribute('data-k')]); }); }); }
  }
  function draw(){
    var t=Math.min(v.currentTime||0,TOTAL), i=ended?N-1:stepAt(t), st=S[i];
    if(i!==cur){ cur=i; setStep(i); capK=-1; }
    var loc=t-st.s, k=0; for(var j=st.ch.length-1;j>=0;j--){ if(loc>=st.ch[j]-0.03){ k=j; break; } }
    if(ended) k=st.ch.length-1;
    if(k!==capK){ capK=k; if(!err) txt(C,st.c[k]); txt(KN,String(k+1)); tasks.forEach(function(b,n){ b.classList.toggle('on',n===k&&!ended); b.classList.toggle('done',n<k||ended); }); }
    for(var n=0;n<N;n++){ var f=ended||n<i?1:n>i?0:Math.max(0,Math.min(1,(t-S[n].s)/(S[n].e-S[n].s))), b=segs[n]; if(!b) continue;
      b.classList.toggle('done',ended||n<i); b.classList.toggle('on',!ended&&n===i);
      var fi=b.querySelector('i'); if(fi){ fi.style.transform='scaleX('+f.toFixed(4)+')'; fi.style.setProperty('--f',f.toFixed(4)); } }
    for(var m=0;m<tasks.length;m++){ var a=st.ch[m], z=m+1<st.ch.length?st.ch[m+1]:st.e-st.s, g=ended||m<k?1:m>k?0:Math.max(0,Math.min(1,(loc-a)/(z-a))); var bi=tasks[m].querySelector('.bar i'); if(bi) bi.style.transform='scaleX('+g.toFixed(4)+')'; }
    tot.forEach(function(e){ e.style.transform='scaleX('+(ended?1:t/TOTAL).toFixed(4)+')'; });
    txt(NOW, fmt(ended?TOTAL:t));
  }
  function loop(){ draw(); if(!v.paused) raf=requestAnimationFrame(loop); }
  function state(){ var s=ended?'ended':(v.paused?'paused':'playing'); wv.setAttribute('data-state',s); if(pp) pp.setAttribute('aria-label',s==='playing'?'Pause':'Play'); txt(PPL,s==='playing'?'Pause':'Play'); }
  function play(){ ended=false; state(); if(err){ err=false; capK=-1; var t=v.currentTime; v.load(); try{ v.currentTime=t; }catch(x){} }
    var p=v.play(); if(p&&p.catch) p.catch(function(){ state(); }); }
  function seek(t){ ended=false; try{ v.currentTime=t+0.01; }catch(x){} draw(); play(); }
  function finish(){ ended=true; try{ v.pause(); }catch(x){} state(); draw(); meta(); setTimeout(function(){ try{ $('wv-eh').focus({preventScroll:true}); }catch(x){} },60); }
  function meta(){ var t=v.currentTime||0, m=$('wl-mt'); if(m) m.textContent=ended?'Watch again':(t>1?'Resume from '+fmt(t):'Play'); }
  function hide(on){ [d.getElementById('stage'),d.querySelector('#app>header')].forEach(function(el){ if(!el) return;
    if(on){ el.setAttribute('inert',''); el.setAttribute('aria-hidden','true'); } else { el.removeAttribute('inert'); el.removeAttribute('aria-hidden'); } }); }
  function open(){
    back=d.activeElement;
    if(!v.getAttribute('src')){ v.poster=BASE+'clips/g-sign2-1.jpg?v=%(v)s'; v.src=BASE+'clips/g-sign2-all.mp4?v=%(v)s'; }
    if(ended){ ended=false; try{ v.currentTime=0; }catch(x){} }
    wv.hidden=false; d.documentElement.classList.add('wv-open'); hide(true);
    cur=-1; capK=-1; draw(); state(); play();
    setTimeout(function(){ var h=wv.querySelector('h2[tabindex]'); try{ h.focus({preventScroll:true}); }catch(x){} },60);
  }
  function close(){ if(wv.hidden) return; try{ v.pause(); }catch(x){} cancelAnimationFrame(raf); wv.hidden=true; hide(false); d.documentElement.classList.remove('wv-open'); meta();
    if(back&&back.focus){ try{ back.focus({preventScroll:true}); }catch(x){} } }
  function begin(){ var b=d.querySelector('#s3 .bnav .nav-next'); if(b) b.click(); }
  openB.addEventListener('click',open);
  if(stepB) stepB.addEventListener('click',begin);
  [].forEach.call(wv.querySelectorAll('.wv-close'),function(b){ b.addEventListener('click',close); });
  $('wv-go').addEventListener('click',function(){ close(); begin(); });
  $('wv-again').addEventListener('click',function(){ seek(0); setTimeout(function(){ var h=wv.querySelector('h2[tabindex]'); try{ h.focus({preventScroll:true}); }catch(x){} },30); });
  pp.addEventListener('click',function(){ if(v.paused) play(); else v.pause(); });
  $('wv-big').addEventListener('click',function(){ play(); try{ pp.focus({preventScroll:true}); }catch(x){} });
  $('wv-f').addEventListener('click',function(e){ if(e.target===v){ if(v.paused) play(); else v.pause(); } });
  $('wv-prev').addEventListener('click',function(){ var t=v.currentTime||0, i=ended?N-1:stepAt(t); seek(!ended&&(t-S[i].s>2||i===0)?S[i].s:S[Math.max(0,i-1)].s); });
  $('wv-next').addEventListener('click',function(){ var i=stepAt(v.currentTime||0); if(ended) return; if(i<N-1) seek(S[i+1].s); else finish(); });
  segs.forEach(function(b){ b.addEventListener('click',function(){ seek(S[+b.getAttribute('data-i')].s); }); });
  v.addEventListener('play',function(){ state(); cancelAnimationFrame(raf); loop(); });
  v.addEventListener('pause',function(){ if(!ended) state(); draw(); });
  v.addEventListener('ended',finish);
  v.addEventListener('waiting',function(){ wv.setAttribute('data-load','1'); });
  ['playing','canplay','seeked','pause'].forEach(function(e){ v.addEventListener(e,function(){ wv.removeAttribute('data-load'); }); });
  v.addEventListener('error',function(){ err=true; wv.removeAttribute('data-load'); state(); txt(C,'The video could not load. Check your signal, then tap Play to try again.'); });
  d.addEventListener('keydown',function(e){
    if(wv.hidden) return;
    if(e.key==='Escape'){ e.preventDefault(); close(); }
    else if(e.key==='ArrowRight'){ $('wv-next').click(); }
    else if(e.key==='ArrowLeft'){ $('wv-prev').click(); }
    e.stopPropagation();
  },true);
  ['touchstart','touchend','touchmove'].forEach(function(t){ wv.addEventListener(t,function(e){ e.stopPropagation(); },{passive:true}); });
  window.addEventListener('hashchange',function(){ if(!wv.hidden&&location.hash!=='#s3') close(); });
  d.addEventListener('visibilitychange',function(){ if(d.hidden&&!v.paused) v.pause(); });
})();
</script>''' % {'data': data, 'total': TOTAL, 'v': v}


# ---------------------------------------------------------------- build the three files
ov = re.search(r'<div class="wv" id="wv".*?<div class="wv-end".*?</div></div>\n</div>', base, flags=re.S)
assert ov, 'overlay not found'
c0 = base.index('/* the full-screen player: always dark'); c1 = base.index('html.wv-open,html.wv-open body{overflow:hidden}') + len('html.wv-open,html.wv-open body{overflow:hidden}')
j0 = base.index('<script>\n/* 5.14 How to sign in: the whole sign-in'); j1 = base.index('</script>', j0) + len('</script>')
assert ov.end() < c0 or True


# ================================================================ D · Cinema with the guide's title box (5.18)
D_HTML = f'''<div class="wv vD" id="wv" role="dialog" aria-modal="true" aria-label="The whole sign-in, all 6 steps" hidden>
  <header class="d-hdr">
    <div class="d-r1"><span class="d-tile" id="wv-ic">{ICON(steps[0]["ic"])}</span><p class="d-lbl"><span class="d-play"><span id="wv-k">Step 1 of {N}</span> · <span id="wv-part">{steps[0]["p"]}</span></span><span class="d-endl">All 6 steps watched</span></p><button type="button" class="wv-close d-x" aria-label="Close the video">{X}</button></div>
    <h2 class="d-t" tabindex="-1"><span class="d-play" id="wv-t">{steps[0]["t"]}</span><span class="d-endl">Now go step by step</span></h2>
    <div class="d-prog" role="group" aria-label="Steps">{groups}</div>
  </header>
  <p class="d-cap d-play"><span class="d-tap">{TAP}</span><span id="wv-cap" aria-live="polite">{steps[0]["c"][0]}</span></p>
  <div class="d-stage d-play"><div class="d-f" id="wv-f">{VIDEO}<button type="button" class="d-big" id="wv-big" aria-label="Play">{PP(30)}</button>{SPIN}</div></div>
  <div class="d-ctl d-play"><span class="d-tm" id="wv-now">0:00</span><button type="button" class="d-sk" id="wv-prev" aria-label="Previous step">{PREV}</button><button type="button" class="d-pp" id="wv-pp" aria-label="Play">{PP(26)}</button><button type="button" class="d-sk" id="wv-next" aria-label="Next step">{NEXT}</button><span class="d-tm d-tot" aria-hidden="true">{TOT}</span></div>
  <div class="wv-end d-end"><div class="d-ec"><span class="d-tick">{TICK()}</span><h3 class="d-eh" id="wv-eh" tabindex="-1">That’s the whole sign-in</h3><p class="d-ep">{END_P}</p>
    <div class="d-up"><span class="d-upt">{ICON(steps[0]["ic"], 16)}</span><span class="d-upx"><span class="d-upk">Up next</span><b>Step 1 · {steps[0]["t"]}</b></span></div>
    <button type="button" class="d-go" id="wv-go"><span>Go step by step</span>{ARROW}</button><button type="button" class="d-again" id="wv-again">{AGAIN}<span>Watch again</span></button></div></div>
</div>'''

D_CSS = """
/* 5.18 mock-up D · Cinema (A) with the pages' own title box and progress bar, status text at the top, A's controls */
#app #wv.vD{position:fixed;inset:0;z-index:3000;display:flex;flex-direction:column;padding:calc(env(safe-area-inset-top) + 12px) 12px calc(env(safe-area-inset-bottom) + 10px);background:radial-gradient(120% 60% at 50% -10%,#1E4A60 0%,#0D1F2B 55%,#071118 100%);color:#fff;font-family:'Source Sans 3',system-ui,sans-serif;-webkit-user-select:none;user-select:none;animation:wvIn .22s ease-out}
#app #wv[hidden]{display:none!important}
@keyframes wvIn{from{opacity:0}to{opacity:1}}
@keyframes wvSpin{to{transform:rotate(360deg)}}
#app #wv button{-webkit-appearance:none;appearance:none;border:0;margin:0;padding:0;font:inherit;color:inherit;background:none;cursor:pointer;-webkit-tap-highlight-color:transparent;touch-action:manipulation}
#app #wv button:focus-visible,#app #wv h2:focus-visible,#app #wv h3:focus-visible{outline:3px solid #7FD0DB;outline-offset:3px}
#app #wv h2:focus,#app #wv h3:focus{outline:none}
#app #wv.vD:not([data-state="ended"]) .d-endl{display:none!important}
#app #wv.vD[data-state="ended"] .d-play{display:none!important}
/* the title box: the pages' own design (as it looks in Dark Mode) */
#app #wv.vD .d-hdr{flex:none;display:flex;flex-direction:column;gap:6px;padding:12px 16px 0;border-radius:26px;background:linear-gradient(135deg,rgba(28,56,72,.86),rgba(21,42,55,.56));border:1px solid rgba(98,140,162,.55);box-shadow:0 14px 36px rgba(0,0,0,.28),inset 0 1px 0 rgba(255,255,255,.10);-webkit-backdrop-filter:blur(24px) saturate(1.6);backdrop-filter:blur(24px) saturate(1.6)}
#app #wv.vD .d-r1{display:flex;align-items:center;gap:10px;min-height:26px}
#app #wv.vD .d-tile{flex:none;width:26px;height:26px;border-radius:8px;display:grid;place-items:center;color:#fff;background:linear-gradient(160deg,#CC2A63,#A3124F);box-shadow:0 3px 8px rgba(184,18,74,.35),inset 0 1px 0 rgba(255,255,255,.28)}
#app #wv.vD[data-state="ended"] .d-tile{background:linear-gradient(160deg,#2DB36B,#178A4C);box-shadow:0 3px 8px rgba(23,138,76,.35)}
#app #wv.vD .d-lbl{flex:1;min-width:0;margin:0;font:800 12px/16px 'Source Sans 3',system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#FF8DB8;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#app #wv.vD[data-state="ended"] .d-lbl{color:#6CD69A}
#app #wv.vD .d-x{flex:none;width:36px;height:36px;margin:-6px -6px -6px 0;border-radius:50%;display:grid;place-items:center;color:#fff;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.18)!important;position:relative}
#app #wv.vD .d-x::after{content:"";position:absolute;inset:-5px}
#app #wv.vD .d-x:active{background:rgba(255,255,255,.22)}
#app #wv.vD .d-t{margin:2px 0 0;font:800 24.7px/1.12 Montserrat,system-ui,sans-serif;letter-spacing:-.02em;color:#F2F7FA;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#app #wv.vD .d-prog{display:flex;gap:12px;height:24px;margin:0 2px}
#app #wv.vD .b-g{flex:1;display:grid;grid-template-columns:1fr 1fr;gap:5px}
#app #wv.vD .wv-seg{position:relative;display:flex;align-items:center}
#app #wv.vD .wv-seg::after{content:"";position:absolute;left:0;right:0;top:-10px;bottom:-10px}
#app #wv.vD .wv-seg span{display:block;width:100%;height:5px;border-radius:3px;background:rgba(108,196,230,.18);overflow:hidden}
#app #wv.vD .wv-seg i{display:block;width:100%;height:100%;transform:scaleX(0);transform-origin:0 50%;background:#6CC4E6}
#app #wv.vD .wv-seg.on span{height:7px;border-radius:4px;box-shadow:0 0 0 3px rgba(255,92,153,.18)}
#app #wv.vD .wv-seg.on i{background:#FF5C99}
/* what to tap, at the top under the title box */
#app #wv.vD .d-cap{display:flex;gap:10px;align-items:flex-start;margin:0;padding:12px 8px 0 17px;min-height:calc(2.7em + 12px);font:400 17px/1.35 'Source Sans 3',system-ui,sans-serif;color:rgba(255,255,255,.92)}
#app #wv.vD .d-tap{flex:none;width:26px;display:flex;justify-content:center;margin-top:2px;color:#FF8DB8}
/* the video */
#app #wv.vD .d-stage{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;margin:10px 0 8px}
#app #wv.vD .d-f{position:relative;height:100%;aspect-ratio:836/1808;max-width:100%;border-radius:24px;overflow:hidden;background:#000;box-shadow:0 26px 60px rgba(0,0,0,.55),0 0 0 1px rgba(255,255,255,.12)}
#app #wv.vD video{display:block;width:100%;height:100%;object-fit:contain;background:#000;position:relative;z-index:0}
#app #wv.vD .d-big{z-index:2;position:absolute;left:50%;top:50%;width:76px;height:76px;margin:-38px 0 0 -38px;border-radius:50%;background:rgba(255,255,255,.95);color:#0D1F2B;display:grid;place-items:center;box-shadow:0 0 0 8px rgba(255,255,255,.18),0 10px 30px rgba(0,0,0,.45)}
#app #wv.vD .d-big .i-play{margin-left:4px}
#app #wv.vD .i-pause{display:none}
#app #wv.vD[data-state="playing"] .d-big{display:none}
#app #wv.vD[data-state="playing"] .d-pp .i-play{display:none}
#app #wv.vD[data-state="playing"] .d-pp .i-pause{display:block}
#app #wv .wv-spin{z-index:2;display:none;position:absolute;left:50%;top:50%;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;border:4px solid rgba(255,255,255,.25);border-top-color:#fff;animation:wvSpin .9s linear infinite}
#app #wv[data-load="1"][data-state="playing"] .wv-spin{display:block}
/* A's controls and times */
#app #wv.vD .d-ctl{display:grid;grid-template-columns:1fr 52px 64px 52px 1fr;align-items:center;gap:20px;height:64px;padding:0 6px}
#app #wv.vD .d-tm{font:600 14px/1 'Source Sans 3',system-ui,sans-serif;color:rgba(255,255,255,.7);font-variant-numeric:tabular-nums}
#app #wv.vD .d-tot{text-align:right}
#app #wv.vD .d-sk{width:52px;height:52px;border-radius:50%;display:grid;place-items:center;color:#fff}
#app #wv.vD .d-sk:active{background:rgba(255,255,255,.14)}
#app #wv.vD .d-pp{width:64px;height:64px;border-radius:50%;background:#fff;color:#0D1F2B;display:grid;place-items:center;box-shadow:0 8px 24px rgba(0,0,0,.35)}
#app #wv.vD .d-pp .i-play{margin-left:3px}
/* the end: the title box stays, the rest becomes the end card */
#app #wv .wv-end{display:none}
#app #wv.vD[data-state="ended"] .wv-end{display:flex}
#app #wv.vD .d-end{flex:1;min-height:0;align-items:center;justify-content:center;padding:14px 12px 4px;animation:wvIn .25s ease-out}
#app #wv.vD .d-ec{width:100%;max-width:360px;display:flex;flex-direction:column;align-items:center;text-align:center}
#app #wv.vD .d-tick{width:64px;height:64px;border-radius:50%;background:linear-gradient(160deg,#2DB36B,#178A4C);color:#fff;display:grid;place-items:center;box-shadow:0 10px 30px rgba(23,138,76,.45)}
#app #wv.vD .d-eh{margin:16px 0 8px;font:700 24px/1.2 Montserrat,sans-serif;letter-spacing:-.015em;color:#fff}
#app #wv.vD .d-ep{margin:0 0 18px;font:400 17px/1.4 'Source Sans 3',system-ui,sans-serif;color:rgba(255,255,255,.84)}
#app #wv.vD .d-up{width:100%;display:flex;align-items:center;gap:12px;padding:12px 14px;margin:0 0 16px;border-radius:16px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.12);text-align:left}
#app #wv.vD .d-upt{flex:none;width:34px;height:34px;border-radius:10px;background:linear-gradient(160deg,#CC2A63,#A3124F);display:grid;place-items:center;color:#fff}
#app #wv.vD .d-upx{display:flex;flex-direction:column;gap:2px;min-width:0}
#app #wv.vD .d-upk{font:800 12px/1.2 'Source Sans 3',system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#FF8DB8}
#app #wv.vD .d-upx b{font:700 17px/1.25 'Source Sans 3',system-ui,sans-serif;color:#fff}
#app #wv.vD .d-go{width:100%;height:56px;border-radius:16px;background:linear-gradient(#1A86AB,#0E6185);color:#fff;display:flex;align-items:center;justify-content:center;gap:10px;font:700 18px/1 'Source Sans 3',system-ui,sans-serif;box-shadow:0 10px 26px rgba(14,97,133,.45),inset 0 1px 0 rgba(255,255,255,.3)}
#app #wv.vD .d-again{width:100%;height:52px;margin-top:12px;border-radius:16px;border:1.5px solid rgba(255,255,255,.34)!important;color:#fff;display:flex;align-items:center;justify-content:center;gap:9px;font:700 17px/1 'Source Sans 3',system-ui,sans-serif}
#app #wv.vD .d-go:active,#app #wv.vD .d-again:active{opacity:.8}
@media (max-height:749px), (max-width:380px) and (max-height:800px){#app #wv.vD .d-t{font-size:min(24.7px,calc((100vw - 60px)/14.5))}}
@media (max-height:690px){#app #wv.vD .d-t{font-size:min(23px,calc((100vw - 60px)/14.5))}#app #wv.vD .d-stage{margin:8px 0 6px}}
@media (max-height:600px){#app #wv.vD{padding-top:calc(env(safe-area-inset-top) + 8px);padding-bottom:calc(env(safe-area-inset-bottom) + 4px)}#app #wv.vD .d-hdr{padding:10px 14px 0;gap:4px}#app #wv.vD .d-t{font-size:min(21px,calc((100vw - 60px)/14.5))}#app #wv.vD .d-cap{padding-top:8px;padding-left:15px;min-height:calc(2.7em + 8px);font-size:16px}#app #wv.vD .d-stage{margin:6px 0 4px}#app #wv.vD .d-ctl{height:58px;grid-template-columns:1fr 48px 58px 48px 1fr}#app #wv.vD .d-pp{width:58px;height:58px}#app #wv.vD .d-sk{width:48px;height:48px}#app #wv.vD .d-tick{width:52px;height:52px}#app #wv.vD .d-eh{font-size:21px;margin-top:10px}#app #wv.vD .d-ep{font-size:16px;margin-bottom:12px}#app #wv.vD .d-up{margin-bottom:12px;padding:9px 12px}#app #wv.vD .d-go{height:52px}#app #wv.vD .d-again{height:48px;margin-top:10px}}
@media (prefers-reduced-motion:reduce){#app #wv,#app #wv .wv-end{animation:none!important}#app #wv .wv-spin{animation-duration:2.4s}}
@media (prefers-reduced-transparency:reduce){#app #wv.vD .d-hdr{background:#17303F;-webkit-backdrop-filter:none;backdrop-filter:none}}
html.wv-open,html.wv-open body{overflow:hidden}
"""

NAMES = {'5.15': ('A · Cinema', A_HTML, A_CSS), '5.16': ('B · Guide skin', B_HTML, B_CSS), '5.17': ('C · Calm', C_HTML, C_CSS), '5.18': ('D · Cinema with the page title box', D_HTML, D_CSS)}
ONLY = sys.argv[2].split(',') if len(sys.argv) > 2 else list(NAMES)
for V, (name, html, css) in NAMES.items():
    if V not in ONLY: continue
    s = base
    # order matters: replace from the end of the file backwards so the indexes stay right
    parts = sorted([(ov.start(), ov.end(), html), (c0, c1, css.strip()), (j0, j1, JS(V))], key=lambda x: -x[0])
    for a, b, r in parts:
        s = s[:a] + r + s[b:]
    s = s.replace('Version ' + OLD, 'Version ' + V)
    s = s.replace('?v=' + OLD, '?v=' + V)
    assert s.count(OLD + ' (iPhone edition)') == 1
    s = s.replace(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
    s = s.replace('<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>',
                  '<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">10 Dec 2026</span>'
                  f'<span class="rv5-p">Mock-up {name}: the whole sign-in player</span></span></div></li>'
                  '<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>', 1)
    out = f'releases/GM_Early_Years_App_iPhone_v{V}.html'
    open(out, 'w', encoding='utf-8').write(s)
    open(f'preview/mockup-{V}.html', 'w', encoding='utf-8').write(s)
    print('written', out, 'and preview/mockup-' + V + '.html', name)
