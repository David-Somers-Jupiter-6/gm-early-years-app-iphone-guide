"""Mock-ups 5.19 and 5.20 (from mock-up 5.18), David 10 Dec 2026:
 "For view all, add the light glass box. Can you highlight the current action text, or show it with more impact.
  The display you've created looks better. How could we implement it in the step displays?"

 5.19  the whole sign-in player (mock-up D) with
        - the pages' light glass title box (it follows the iPhone's appearance like every page: light glass, or dark
          glass in Dark Mode);
        - the current action in a highlighted "Now" card under the title box: yellow, like the yellow boxes in the
          videos, with TASK 2 OF 3, the action in larger text, any extra note (e.g. "Shared phone? Tap Not now."),
          a gentle pulse while playing and a short glow each time the action changes.
 5.20  5.19, plus the same player on every step page (6 sign-in steps and 4 install steps): Play, or tapping a task,
        opens the player for that step. The bar shows that step's tasks; Previous / Next move between tasks; at the end:
        "Now do it on your phone", Up next, Next step and Watch again. The step pages themselves do not change.
usage: python3 scripts/make519.py releases/GM_Early_Years_App_iPhone_v5.18.html"""
import re, sys, json
SRC = sys.argv[1]
base = open(SRC, encoding='utf-8').read()
OLD = '5.18'


def sec_of(h, id):
    m = re.search(r'<section class="screen[^"]*" id="%s"' % id, h); i = m.start(); depth = 0
    for t in re.finditer(r'<(/?)section\b', h[i:]):
        depth += -1 if t.group(1) else 1
        if depth == 0:
            return h[i:i + t.end() + 1]


def page_info(id):
    s = sec_of(base, id)
    part = re.sub(r'<[^>]+>', '', re.search(r'<span class="eyt-st">(.*?)</span></span>', s).group(1))
    part = re.sub(r'^Stage \d · ', '', part)
    pill = re.search(r'class="eyt-pill[^"]*"[^>]*>(.*?)</span>', s)
    title = re.sub(r'<span class="vh">.*?</span>', '', re.search(r'<h1 class="eyt-h"[^>]*>(.*?)</h1>', s).group(1))
    title = re.sub(r'<[^>]+>', '', title).strip()
    nxt = re.search(r'<a class="nav-btn nav-next[^"]*" href="#([^"]+)"', s)
    return {'part': part, 'pill': re.sub(r'<[^>]+>', '', pill.group(1)) if pill else '', 'title': title, 'next': nxt.group(1) if nxt else None}


i = base.index('const SETS = ') + len('const SETS = ')
SETS, _ = json.JSONDecoder().raw_decode(base[i:])
FILMS = {}
# whole sign-in
whole, t0 = [], 0.0
for k, st in enumerate(SETS['sign']['steps']):
    pi = page_info(st['id'])
    whole.append({'t': pi['title'], 'l': f"{pi['pill']} · {pi['part']}", 's': round(t0, 2), 'e': round(t0 + st['dur'], 2), 'ch': st['ch'], 'c': st['caps'],
                  'n': [x or '' for x in (st.get('notes') or [])] + [''] * (len(st['ch']) - len(st.get('notes') or [])), 'g': k // 2, 'ic': st['icon']})
    t0 += st['dur']
FILMS['whole'] = {'kind': 'whole', 'src': 'clips/g-sign2-all.mp4', 'poster': 'clips/g-sign2-1.jpg', 'total': round(t0, 2), 'steps': whole,
                  'groups': [[0, 1], [2, 3], [4, 5]], 'page': 's3'}
WHOLE_TOTAL = round(t0, 2)
# one film per step page
for set_name in ('sign', 'inst'):
    sts = SETS[set_name]['steps']
    for k, st in enumerate(sts):
        pi = page_info(st['id'])
        nxt = pi['next']; up = None
        if nxt:
            npi = None
            try:
                npi = page_info(nxt)
            except Exception:
                pass
            nic = sts[k + 1]['icon'] if k + 1 < len(sts) else None
            if npi:
                up = {'t': (npi['pill'] + ' · ' if npi['pill'] and k + 1 < len(sts) else '') + npi['title'], 'ic': nic}
        one = {'t': pi['title'], 'l': f"{pi['pill']} · {pi['part']}", 's': 0, 'e': st['dur'], 'ch': st['ch'], 'c': st['caps'],
               'n': [x or '' for x in (st.get('notes') or [])] + [''] * (len(st['ch']) - len(st.get('notes') or [])), 'g': 0, 'ic': st['icon']}
        FILMS[st['id']] = {'kind': 'step', 'src': st['src'].split('?')[0], 'poster': st['poster'].split('?')[0], 'total': st['dur'], 'steps': [one],
                           'groups': [list(range(len(st['ch'])))], 'page': st['id'], 'last': k + 1 == len(sts), 'up': up, 'pill': pi['pill']}
print('films:', list(FILMS))


def svg(inner, size=22, extra='fill="currentColor"'):
    return f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" {extra}>{inner}</svg>'


PLAYP = '<path d="M8 5.2v13.6L18.8 12z"/>'
PAUSEP = '<rect x="6" y="5" width="4.2" height="14" rx="1.2"/><rect x="13.8" y="5" width="4.2" height="14" rx="1.2"/>'
def PP(size=24):
    return (f'<svg class="i-play" aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="currentColor">{PLAYP}</svg>'
            f'<svg class="i-pause" aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="currentColor">{PAUSEP}</svg>')
PREV = svg('<path d="M6 5.5h2.4v13H6zM19 5.8v12.4L9.6 12z"/>')
NEXT = svg('<path d="M15.6 5.5H18v13h-2.4zM5 5.8v12.4L14.4 12z"/>')
X = svg('<path d="M6 6l12 12M18 6L6 18"/>', 18, 'fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"')
TICK = svg('<path d="M5 12.5l4.5 4.5L19 7.5"/>', 30, 'fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"')
ARROW = svg('<path d="M5 12h14M13 6l6 6-6 6"/>', 20, 'fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"')
AGAIN = svg('<path d="M4 12a8 8 0 1 0 2.4-5.7"/><path d="M4 4v4.5h4.5"/>', 19, 'fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"')
TAP = svg('<path d="M9.5 11.5V5.2a1.6 1.6 0 0 1 3.2 0v5.3"/><path d="M12.7 10.2a1.6 1.6 0 0 1 3.2 0v1.2"/><path d="M15.9 10.9a1.6 1.6 0 0 1 3.1.5v3.5a6 6 0 0 1-6 6h-.8a6 6 0 0 1-4.7-2.3l-2.9-3.7a1.6 1.6 0 0 1 2.4-2.1l2.2 2.1"/>',
          18, 'fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"')

HTML = f'''<div class="wv vE" id="wv" role="dialog" aria-modal="true" aria-labelledby="wv-t" hidden>
  <header class="e-hdr">
    <div class="e-r1"><span class="e-tile" id="wv-ic"></span><p class="e-lbl" id="wv-lbl"></p><button type="button" class="wv-close e-x" aria-label="Close the video">{X}</button></div>
    <h2 class="e-t" id="wv-t" tabindex="-1"></h2>
    <div class="e-prog" id="wv-prog" role="group" aria-label="Progress"></div>
  </header>
  <div class="e-now" id="wv-nowc"><p class="e-nk"><span class="e-dot" aria-hidden="true"></span><span id="wv-tk">Task 1 of 3</span><span class="e-nn" id="wv-note"></span></p><p class="e-nt"><span class="e-tap">{TAP}</span><span id="wv-cap" aria-live="polite"></span></p></div>
  <div class="e-stage"><div class="e-f" id="wv-f"><video id="wv-v" playsinline webkit-playsinline muted preload="none"></video><button type="button" class="e-big" id="wv-big" aria-label="Play">{PP(30)}</button><span class="wv-spin" aria-hidden="true"></span></div></div>
  <div class="e-ctl"><span class="e-tm" id="wv-now">0:00</span><button type="button" class="e-sk" id="wv-prev" aria-label="Previous">{PREV}</button><button type="button" class="e-pp" id="wv-pp" aria-label="Play">{PP(26)}</button><button type="button" class="e-sk" id="wv-next" aria-label="Next">{NEXT}</button><span class="e-tm e-tot" id="wv-tot" aria-hidden="true">0:00</span></div>
  <div class="wv-end e-end"><div class="e-ec"><span class="e-tick">{TICK}</span><h3 class="e-eh" id="wv-eh" tabindex="-1"></h3><p class="e-ep" id="wv-ep"></p>
    <div class="e-up" id="wv-upc"><span class="e-upt" id="wv-upi"></span><span class="e-upx"><span class="e-upk">Up next</span><b id="wv-up"></b></span></div>
    <button type="button" class="e-go" id="wv-go"><span id="wv-gol">Go step by step</span>{ARROW}</button><button type="button" class="e-again" id="wv-again">{AGAIN}<span>Watch again</span></button></div></div>
</div>'''

CSS = """
/* 5.19 the whole sign-in player: the pages' light glass title box, and the current action in a highlighted Now card */
#app #wv.vE{--e-box:linear-gradient(135deg,rgba(255,255,255,.94),rgba(255,255,255,.80));--e-boxb:rgba(255,255,255,.96);--e-ink:#0F2A3D;--e-lbl:#A3124F;--e-x:#0E6185;--e-xb:rgba(14,97,133,.4);--e-done:#0E6185;--e-cur:#B8124A;--e-pend:rgba(14,97,133,.16);
  position:fixed;inset:0;z-index:3000;display:flex;flex-direction:column;padding:calc(env(safe-area-inset-top) + 12px) 12px calc(env(safe-area-inset-bottom) + 10px);background:radial-gradient(120% 60% at 50% -10%,#1E4A60 0%,#0D1F2B 55%,#071118 100%);color:#fff;font-family:'Source Sans 3',system-ui,sans-serif;-webkit-user-select:none;user-select:none;animation:wvIn .22s ease-out}
@media (prefers-color-scheme:dark){#app #wv.vE{--e-box:linear-gradient(135deg,rgba(28,56,72,.9),rgba(21,42,55,.62));--e-boxb:rgba(98,140,162,.55);--e-ink:#F2F7FA;--e-lbl:#FF8DB8;--e-x:#fff;--e-xb:rgba(255,255,255,.2);--e-done:#6CC4E6;--e-cur:#FF5C99;--e-pend:rgba(108,196,230,.18)}}
#app #wv[hidden]{display:none!important}
@keyframes wvIn{from{opacity:0}to{opacity:1}}
@keyframes wvSpin{to{transform:rotate(360deg)}}
@keyframes eGlow{0%{background-color:rgba(255,204,0,.32);box-shadow:0 0 0 4px rgba(255,204,0,.30),0 10px 30px rgba(0,0,0,.3)}100%{background-color:rgba(255,204,0,.11);box-shadow:0 0 0 0 rgba(255,204,0,0),0 10px 30px rgba(0,0,0,.3)}}
@keyframes eDot{0%,100%{box-shadow:0 0 0 0 rgba(255,204,0,.6)}50%{box-shadow:0 0 0 6px rgba(255,204,0,0)}}
#app #wv button{-webkit-appearance:none;appearance:none;border:0;margin:0;padding:0;font:inherit;color:inherit;background:none;cursor:pointer;-webkit-tap-highlight-color:transparent;touch-action:manipulation}
#app #wv button:focus-visible,#app #wv h2:focus-visible,#app #wv h3:focus-visible{outline:3px solid #7FD0DB;outline-offset:3px}
#app #wv h2:focus,#app #wv h3:focus{outline:none}
/* the title box: the pages' own (light glass; dark glass in Dark Mode) */
#app #wv.vE .e-hdr{flex:none;display:flex;flex-direction:column;gap:6px;padding:12px 16px 0;border-radius:26px;background:var(--e-box);border:1px solid var(--e-boxb);box-shadow:0 14px 36px rgba(0,0,0,.30),inset 0 1px 0 rgba(255,255,255,.6);-webkit-backdrop-filter:blur(24px) saturate(1.6);backdrop-filter:blur(24px) saturate(1.6);color:var(--e-ink)}
#app #wv.vE .e-r1{display:flex;align-items:center;gap:10px;min-height:26px}
#app #wv.vE .e-tile{flex:none;width:26px;height:26px;border-radius:8px;display:grid;place-items:center;color:#fff;background:linear-gradient(160deg,#CC2A63,#A3124F);box-shadow:0 3px 8px rgba(184,18,74,.28),inset 0 1px 0 rgba(255,255,255,.28)}
#app #wv.vE[data-state="ended"] .e-tile{background:linear-gradient(160deg,#2DB36B,#178A4C);box-shadow:0 3px 8px rgba(23,138,76,.3)}
#app #wv.vE .e-lbl{flex:1;min-width:0;margin:0;font:800 12px/16px 'Source Sans 3',system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--e-lbl);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#app #wv.vE[data-state="ended"] .e-lbl{color:#1E7A46}
@media (prefers-color-scheme:dark){#app #wv.vE[data-state="ended"] .e-lbl{color:#6CD69A}}
#app #wv.vE .e-x{flex:none;width:36px;height:36px;margin:-6px -6px -6px 0;border-radius:50%;display:grid;place-items:center;color:var(--e-x);background:rgba(255,255,255,.5);border:1px solid var(--e-xb)!important;position:relative}
#app #wv.vE .e-x::after{content:"";position:absolute;inset:-5px}
#app #wv.vE .e-t{margin:2px 0 0;font:800 24.7px/1.12 Montserrat,system-ui,sans-serif;letter-spacing:-.02em;color:var(--e-ink);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#app #wv.vE .e-prog{display:flex;gap:12px;height:24px;margin:0 2px}
#app #wv.vE .e-g{flex:1;display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:5px}
#app #wv.vE .wv-seg{position:relative;display:flex;align-items:center}
#app #wv.vE .wv-seg::after{content:"";position:absolute;left:0;right:0;top:-10px;bottom:-10px}
#app #wv.vE .wv-seg span{display:block;width:100%;height:5px;border-radius:3px;background:var(--e-pend);overflow:hidden}
#app #wv.vE .wv-seg i{display:block;width:100%;height:100%;transform:scaleX(0);transform-origin:0 50%;background:var(--e-done)}
#app #wv.vE .wv-seg.on span{height:7px;border-radius:4px;box-shadow:0 0 0 3px rgba(184,18,74,.15)}
#app #wv.vE .wv-seg.on i{background:var(--e-cur)}
/* the Now card: the current action, highlighted in the yellow of the boxes in the videos */
#app #wv.vE .e-now{flex:none;margin:12px 0 0;padding:10px 14px 12px;border-radius:18px;background:rgba(255,204,0,.11);border:1.5px solid rgba(255,204,0,.62);box-shadow:0 10px 30px rgba(0,0,0,.3)}
#app #wv.vE .e-now.glow{animation:eGlow .9s ease-out}
#app #wv.vE .e-nk{display:flex;align-items:center;gap:8px;margin:0;min-height:18px;font:800 12px/1.2 'Source Sans 3',system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#FFD84D}
#app #wv.vE .e-dot{flex:none;width:9px;height:9px;border-radius:50%;background:#FFCC00}
#app #wv.vE[data-state="playing"] .e-dot{animation:eDot 1.6s ease-in-out infinite}
#app #wv.vE .e-nn{margin-left:auto;padding-left:8px;font:600 14px/1.2 'Source Sans 3',system-ui,sans-serif;letter-spacing:0;text-transform:none;color:rgba(255,255,255,.86);text-align:right;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#app #wv.vE .e-nt{display:flex;gap:10px;align-items:flex-start;margin:6px 0 0;min-height:2.6em;font:600 19px/1.3 'Source Sans 3',system-ui,sans-serif;color:#fff}
#app #wv.vE .e-tap{flex:none;margin-top:2px;color:#FFD84D}
/* the video */
#app #wv.vE .e-stage{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;margin:12px 0 8px}
#app #wv.vE .e-f{position:relative;height:100%;aspect-ratio:836/1808;max-width:100%;border-radius:24px;overflow:hidden;background:#000;box-shadow:0 26px 60px rgba(0,0,0,.55),0 0 0 1px rgba(255,255,255,.12)}
#app #wv.vE video{display:block;width:100%;height:100%;object-fit:contain;background:#000;position:relative;z-index:0}
#app #wv.vE .e-big{z-index:2;position:absolute;left:50%;top:50%;width:76px;height:76px;margin:-38px 0 0 -38px;border-radius:50%;background:rgba(255,255,255,.95);color:#0D1F2B;display:grid;place-items:center;box-shadow:0 0 0 8px rgba(255,255,255,.18),0 10px 30px rgba(0,0,0,.45)}
#app #wv.vE .e-big .i-play{margin-left:4px}
#app #wv.vE .i-pause{display:none}
#app #wv.vE[data-state="playing"] .e-big{display:none}
#app #wv.vE[data-state="playing"] .e-pp .i-play{display:none}
#app #wv.vE[data-state="playing"] .e-pp .i-pause{display:block}
#app #wv .wv-spin{z-index:2;display:none;position:absolute;left:50%;top:50%;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;border:4px solid rgba(255,255,255,.25);border-top-color:#fff;animation:wvSpin .9s linear infinite}
#app #wv[data-load="1"][data-state="playing"] .wv-spin{display:block}
/* controls and times */
#app #wv.vE .e-ctl{display:grid;grid-template-columns:1fr 52px 64px 52px 1fr;align-items:center;gap:20px;height:64px;padding:0 6px}
#app #wv.vE .e-tm{font:600 14px/1 'Source Sans 3',system-ui,sans-serif;color:rgba(255,255,255,.7);font-variant-numeric:tabular-nums}
#app #wv.vE .e-tot{text-align:right}
#app #wv.vE .e-sk{width:52px;height:52px;border-radius:50%;display:grid;place-items:center;color:#fff}
#app #wv.vE .e-sk:active{background:rgba(255,255,255,.14)}
#app #wv.vE .e-pp{width:64px;height:64px;border-radius:50%;background:#fff;color:#0D1F2B;display:grid;place-items:center;box-shadow:0 8px 24px rgba(0,0,0,.35)}
#app #wv.vE .e-pp .i-play{margin-left:3px}
/* the end */
#app #wv .wv-end{display:none}
#app #wv.vE[data-state="ended"] .wv-end{display:flex}
#app #wv.vE[data-state="ended"] .e-now,#app #wv.vE[data-state="ended"] .e-stage,#app #wv.vE[data-state="ended"] .e-ctl{display:none}
#app #wv.vE .e-end{flex:1;min-height:0;align-items:center;justify-content:center;padding:14px 12px 4px;animation:wvIn .25s ease-out}
#app #wv.vE .e-ec{width:100%;max-width:360px;display:flex;flex-direction:column;align-items:center;text-align:center}
#app #wv.vE .e-tick{width:64px;height:64px;border-radius:50%;background:linear-gradient(160deg,#2DB36B,#178A4C);color:#fff;display:grid;place-items:center;box-shadow:0 10px 30px rgba(23,138,76,.45)}
#app #wv.vE .e-eh{margin:16px 0 8px;font:700 24px/1.2 Montserrat,sans-serif;letter-spacing:-.015em;color:#fff}
#app #wv.vE .e-ep{margin:0 0 18px;font:400 17px/1.4 'Source Sans 3',system-ui,sans-serif;color:rgba(255,255,255,.84)}
#app #wv.vE .e-up{width:100%;display:flex;align-items:center;gap:12px;padding:12px 14px;margin:0 0 16px;border-radius:16px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.12);text-align:left}
#app #wv.vE .e-up[hidden]{display:none}
#app #wv.vE .e-upt{flex:none;width:34px;height:34px;border-radius:10px;background:linear-gradient(160deg,#CC2A63,#A3124F);display:grid;place-items:center;color:#fff}
#app #wv.vE .e-upx{display:flex;flex-direction:column;gap:2px;min-width:0}
#app #wv.vE .e-upk{font:800 12px/1.2 'Source Sans 3',system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#FF8DB8}
#app #wv.vE .e-upx b{font:700 17px/1.25 'Source Sans 3',system-ui,sans-serif;color:#fff}
#app #wv.vE .e-go{width:100%;height:56px;border-radius:16px;background:linear-gradient(#1A86AB,#0E6185);color:#fff;display:flex;align-items:center;justify-content:center;gap:10px;font:700 18px/1 'Source Sans 3',system-ui,sans-serif;box-shadow:0 10px 26px rgba(14,97,133,.45),inset 0 1px 0 rgba(255,255,255,.3)}
#app #wv.vE .e-again{width:100%;height:52px;margin-top:12px;border-radius:16px;border:1.5px solid rgba(255,255,255,.34)!important;color:#fff;display:flex;align-items:center;justify-content:center;gap:9px;font:700 17px/1 'Source Sans 3',system-ui,sans-serif}
#app #wv.vE .e-go:active,#app #wv.vE .e-again:active{opacity:.8}
@media (max-height:749px), (max-width:380px) and (max-height:800px){#app #wv.vE .e-t{font-size:min(24.7px,calc((100vw - 60px)/14.5))}}
@media (max-height:690px){#app #wv.vE .e-t{font-size:min(23px,calc((100vw - 60px)/14.5))}#app #wv.vE .e-stage{margin:10px 0 6px}#app #wv.vE .e-nt{font-size:18px}}
@media (max-height:600px){#app #wv.vE{padding-top:calc(env(safe-area-inset-top) + 8px);padding-bottom:calc(env(safe-area-inset-bottom) + 4px)}#app #wv.vE .e-hdr{padding:10px 14px 0;gap:4px}#app #wv.vE .e-t{font-size:min(21px,calc((100vw - 60px)/14.5))}#app #wv.vE .e-now{margin-top:8px;padding:8px 12px 9px}#app #wv.vE .e-nt{font-size:17px;margin-top:4px}#app #wv.vE .e-nn{font-size:13px}#app #wv.vE .e-stage{margin:8px 0 4px}#app #wv.vE .e-ctl{height:58px;grid-template-columns:1fr 48px 58px 48px 1fr}#app #wv.vE .e-pp{width:58px;height:58px}#app #wv.vE .e-sk{width:48px;height:48px}#app #wv.vE .e-tick{width:52px;height:52px}#app #wv.vE .e-eh{font-size:21px;margin-top:10px}#app #wv.vE .e-ep{font-size:16px;margin-bottom:12px}#app #wv.vE .e-up{margin-bottom:12px;padding:9px 12px}#app #wv.vE .e-go{height:52px}#app #wv.vE .e-again{height:48px;margin-top:10px}}
@media (prefers-reduced-motion:reduce){#app #wv,#app #wv .wv-end,#app #wv.vE .e-now.glow,#app #wv.vE .e-dot{animation:none!important}#app #wv .wv-spin{animation-duration:2.4s}}
@media (prefers-reduced-transparency:reduce){#app #wv.vE .e-hdr{background:var(--c-glass-solid);-webkit-backdrop-filter:none;backdrop-filter:none}}
html.wv-open,html.wv-open body{overflow:hidden}
"""


def JS(v, steps_on):
    films = FILMS if steps_on else {'whole': FILMS['whole']}
    return '''<script>
/* %(v)s mock-up: one player for the whole sign-in%(also)s */
(function(){
  var d=document, wv=d.getElementById('wv'), v=d.getElementById('wv-v'), openB=d.getElementById('wl-open'), stepB=d.getElementById('wl-step');
  if(!wv||!v) return;
  var F=%(films)s, VER='%(v)s';
  var BASE=/\\/preview\\/[^/]*$/.test(location.pathname)?'../':'';
  var $=function(id){ return d.getElementById(id); };
  var IC=$('wv-ic'), LBL=$('wv-lbl'), T=$('wv-t'), PROG=$('wv-prog'), TK=$('wv-tk'), NOTE=$('wv-note'), CAP=$('wv-cap'), NOWC=$('wv-nowc'), NOW=$('wv-now'), TOT=$('wv-tot'), pp=$('wv-pp');
  var film=null, key='', S=[], units=[], segs=[], cur=-1, curU=-1, capK='', raf=0, ended=false, back=null, err=false;
  function fmt(t){ t=Math.max(0,Math.floor(t+0.001)); return Math.floor(t/60)+':'+('0'+t%%60).slice(-2); }
  function txt(el,s){ if(el&&el.textContent!==s) el.textContent=s; }
  function icon(p){ return '<svg aria-hidden="true" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'+p+'</svg>'; }
  function stepAt(t){ for(var i=S.length-1;i>0;i--){ if(t>=S[i].s-0.03) return i; } return 0; }
  function unitAt(t){ for(var i=units.length-1;i>0;i--){ if(t>=units[i].s-0.03) return i; } return 0; }
  function load(k){
    key=k; film=F[k]; S=film.steps; ended=false; cur=-1; curU=-1; capK='';
    units=[]; if(film.kind==='whole'){ S.forEach(function(st){ units.push({s:st.s,e:st.e,label:st.t}); }); }
    else { var st=S[0]; st.ch.forEach(function(c,n){ units.push({s:st.s+c,e:n+1<st.ch.length?st.s+st.ch[n+1]:st.e,label:'Task '+(n+1)}); }); }
    PROG.innerHTML=film.groups.map(function(g){ return '<span class="e-g">'+g.map(function(n){ var u=units[n]; return '<button type="button" class="wv-seg" data-u="'+n+'" aria-label="'+(film.kind==='whole'?'Step '+(n+1)+': '+u.label:'Task '+(n+1)+': '+S[0].c[n])+'"><span><i></i></span></button>'; }).join('')+'</span>'; }).join('');
    segs=[].slice.call(PROG.querySelectorAll('.wv-seg'));
    segs.forEach(function(b){ b.addEventListener('click',function(){ seek(units[+b.getAttribute('data-u')].s); }); });
    $('wv-prev').setAttribute('aria-label',film.kind==='whole'?'Previous step':'Previous task');
    $('wv-next').setAttribute('aria-label',film.kind==='whole'?'Next step':'Next task');
    txt(TOT,fmt(film.total)); wv.setAttribute('aria-label',film.kind==='whole'?'The whole sign-in, all 6 steps':'Video: '+S[0].t);
    v.setAttribute('aria-label',film.kind==='whole'?'Video of the whole sign-in, all 6 steps':'Video of '+S[0].t);
    var src=BASE+film.src+'?v='+VER; if(v.getAttribute('data-src')!==src){ v.setAttribute('data-src',src); v.poster=BASE+film.poster+'?v='+VER; v.src=src; }
  }
  function draw(){
    if(!film) return;
    var t=Math.min(v.currentTime||0,film.total), i=ended?S.length-1:stepAt(t), st=S[i], u=ended?units.length-1:unitAt(t);
    if(i!==cur){ cur=i; if(IC) IC.innerHTML=icon(st.ic); }
    if(ended){ txt(LBL, film.kind==='whole'?'All 6 steps watched':S[0].l.split(' · ')[0]+' · Watched'); txt(T, film.kind==='whole'?'Now go step by step':S[0].t); }
    else { txt(LBL,st.l); txt(T,st.t); }
    var loc=t-st.s, k=0; for(var j=st.ch.length-1;j>=0;j--){ if(loc>=st.ch[j]-0.03){ k=j; break; } }
    var ck=i+':'+k;
    if(ck!==capK&&!ended){ capK=ck; txt(TK,'Now · Task '+(k+1)+' of '+st.ch.length); txt(NOTE,(st.n&&st.n[k])||''); if(!err) txt(CAP,st.c[k]);
      NOWC.classList.remove('glow'); void NOWC.offsetWidth; NOWC.classList.add('glow'); }
    for(var n=0;n<units.length;n++){ var f=ended||n<u?1:n>u?0:Math.max(0,Math.min(1,(t-units[n].s)/(units[n].e-units[n].s))), b=segs[n]; if(!b) continue;
      b.classList.toggle('done',ended||n<u); b.classList.toggle('on',!ended&&n===u); b.querySelector('i').style.transform='scaleX('+f.toFixed(4)+')'; }
    txt(NOW, fmt(ended?film.total:t));
  }
  function loop(){ draw(); if(!v.paused) raf=requestAnimationFrame(loop); }
  function state(){ var s=ended?'ended':(v.paused?'paused':'playing'); wv.setAttribute('data-state',s); pp.setAttribute('aria-label',s==='playing'?'Pause':'Play'); }
  function play(){ ended=false; state(); if(err){ err=false; capK=''; var t=v.currentTime; v.load(); try{ v.currentTime=t; }catch(x){} }
    var p=v.play(); if(p&&p.catch) p.catch(function(){ state(); }); }
  function seek(t){ ended=false; try{ v.currentTime=t+0.01; }catch(x){} draw(); play(); }
  function endText(){
    var up=$('wv-upc');
    if(film.kind==='whole'){ txt($('wv-eh'),'That’s the whole sign-in'); txt($('wv-ep'),'Now let’s do it together, one step at a time. Each step has its own short video: watch it, then do the same on your phone.');
      up.hidden=false; $('wv-upi').innerHTML=icon(S[0].ic); txt($('wv-up'),'Step 1 · '+S[0].t); txt($('wv-gol'),'Go step by step'); }
    else { txt($('wv-eh'),'Now do it on your phone'); txt($('wv-ep'),'Do the same on your iPhone. When you have done it, tap '+(film.last?'Next':'Next step')+'.');
      if(film.up){ up.hidden=false; $('wv-upi').innerHTML=icon(film.up.ic||S[0].ic); txt($('wv-up'),film.up.t); } else up.hidden=true;
      txt($('wv-gol'),film.last?'Next':'Next step'); }
  }
  function finish(){ ended=true; try{ v.pause(); }catch(x){} endText(); state(); draw(); meta(); setTimeout(function(){ try{ $('wv-eh').focus({preventScroll:true}); }catch(x){} },60); }
  function meta(){ if(!film||film.kind!=='whole') return; var t=v.currentTime||0, m=$('wl-mt'); if(m) m.textContent=ended?'Watch again':(t>1?'Resume from '+fmt(t):'Play'); }
  function hide(on){ [d.getElementById('stage'),d.querySelector('#app>header')].forEach(function(el){ if(!el) return;
    if(on){ el.setAttribute('inert',''); el.setAttribute('aria-hidden','true'); } else { el.removeAttribute('inert'); el.removeAttribute('aria-hidden'); } }); }
  function open(k,startAt){
    back=d.activeElement;
    var same=(key===k);
    load(k);
    [].forEach.call(d.querySelectorAll('.vpx video'),function(x){ try{ x.pause(); }catch(e){} });
    wv.hidden=false; d.documentElement.classList.add('wv-open'); hide(true);
    var from=(typeof startAt==='number')?startAt:(same&&!ended&&(v.currentTime||0)<film.total-0.3?(v.currentTime||0):0);
    try{ v.currentTime=from; }catch(x){}
    draw(); state(); play();
    setTimeout(function(){ try{ T.focus({preventScroll:true}); }catch(x){} },60);
  }
  function close(){ if(wv.hidden) return; try{ v.pause(); }catch(x){} cancelAnimationFrame(raf); wv.hidden=true; hide(false); d.documentElement.classList.remove('wv-open'); meta();
    if(back&&back.focus){ try{ back.focus({preventScroll:true}); }catch(x){} } }
  function next(){ var b=d.querySelector('#'+film.page+' .bnav .nav-next'); if(b) b.click(); }
  if(openB) openB.addEventListener('click',function(){ open('whole'); });
  if(stepB) stepB.addEventListener('click',function(){ var b=d.querySelector('#s3 .bnav .nav-next'); if(b) b.click(); });
  [].forEach.call(wv.querySelectorAll('.wv-close'),function(b){ b.addEventListener('click',close); });
  $('wv-go').addEventListener('click',function(){ close(); next(); });
  $('wv-again').addEventListener('click',function(){ seek(0); setTimeout(function(){ try{ T.focus({preventScroll:true}); }catch(x){} },30); });
  pp.addEventListener('click',function(){ if(v.paused) play(); else v.pause(); });
  $('wv-big').addEventListener('click',function(){ play(); try{ pp.focus({preventScroll:true}); }catch(x){} });
  $('wv-f').addEventListener('click',function(e){ if(e.target===v){ if(v.paused) play(); else v.pause(); } });
  $('wv-prev').addEventListener('click',function(){ var t=v.currentTime||0, u=ended?units.length-1:unitAt(t); seek(!ended&&(t-units[u].s>2||u===0)?units[u].s:units[Math.max(0,u-1)].s); });
  $('wv-next').addEventListener('click',function(){ var u=unitAt(v.currentTime||0); if(ended) return; if(u<units.length-1) seek(units[u+1].s); else finish(); });
  v.addEventListener('play',function(){ state(); cancelAnimationFrame(raf); loop(); });
  v.addEventListener('pause',function(){ if(!ended) state(); draw(); });
  v.addEventListener('ended',finish);
  v.addEventListener('waiting',function(){ wv.setAttribute('data-load','1'); });
  ['playing','canplay','seeked','pause'].forEach(function(e){ v.addEventListener(e,function(){ wv.removeAttribute('data-load'); }); });
  v.addEventListener('error',function(){ err=true; wv.removeAttribute('data-load'); state(); txt(CAP,'The video could not load. Check your signal, then tap Play to try again.'); });
  d.addEventListener('keydown',function(e){
    if(wv.hidden) return;
    if(e.key==='Escape'){ e.preventDefault(); close(); }
    else if(e.key==='ArrowRight'){ $('wv-next').click(); }
    else if(e.key==='ArrowLeft'){ $('wv-prev').click(); }
    e.stopPropagation();
  },true);
  ['touchstart','touchend','touchmove'].forEach(function(t){ wv.addEventListener(t,function(e){ e.stopPropagation(); },{passive:true}); });
  window.addEventListener('hashchange',function(){ if(!wv.hidden&&film&&location.hash!=='#'+film.page) close(); });
  d.addEventListener('visibilitychange',function(){ if(d.hidden&&!v.paused) v.pause(); });
  /* step pages: Play, the picture, or a task opens this player for that step */
  d.addEventListener('click',function(e){
    var scr=e.target.closest&&e.target.closest('section.screen'); if(!scr||!F[scr.id]||F[scr.id].kind!=='step') return;
    var hit=e.target.closest('.bigp, .vpx .list button[data-i], figure.clip'); if(!hit) return;
    if(e.target.closest('.vt, .tbar')) return;
    e.preventDefault(); e.stopPropagation();
    var st=F[scr.id].steps[0], at=0;
    if(hit.matches('.vpx .list button[data-i]')){ var n=+hit.getAttribute('data-i'); at=st.ch[n]||0; }
    open(scr.id,at);
  },true);
})();
</script>''' % {'v': v, 'films': json.dumps(films, ensure_ascii=False), 'also': ', and the same player on every step page' if steps_on else ''}


ov = re.search(r'<div class="wv vD" id="wv".*?<div class="wv-end d-end">.*?</div></div>\n</div>', base, flags=re.S)
assert ov
c0 = base.index('/* 5.18 mock-up D'); c1 = base.index('html.wv-open,html.wv-open body{overflow:hidden}', c0) + len('html.wv-open,html.wv-open body{overflow:hidden}')
j0 = base.index('<script>\n/* 5.18 mock-up:'); j1 = base.index('</script>', j0) + len('</script>')

for V, steps_on, note in (('5.19', False, 'Whole sign-in player: light glass title box and highlighted action'),
                          ('5.20', True, 'The same player on every step page')):
    s = base
    for a, b, r in sorted([(ov.start(), ov.end(), HTML), (c0, c1, CSS.strip()), (j0, j1, JS(V, steps_on))], key=lambda x: -x[0]):
        s = s[:a] + r + s[b:]
    s = s.replace('Version ' + OLD, 'Version ' + V).replace('?v=' + OLD, '?v=' + V)
    assert s.count(OLD + ' (iPhone edition)') == 1
    s = s.replace(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
    s = s.replace('<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>',
                  '<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">10 Dec 2026</span>'
                  f'<span class="rv5-p">Mock-up: {note}</span></span></div></li>'
                  '<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>', 1)
    open(f'releases/GM_Early_Years_App_iPhone_v{V}.html', 'w', encoding='utf-8').write(s)
    open(f'preview/mockup-{V}.html', 'w', encoding='utf-8').write(s)
    print('written', V, note)
