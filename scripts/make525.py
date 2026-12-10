"""Mock-up 5.25 (from mock-up 5.24), David 10 Dec 2026:
 "it needs to be the cinema for the whole thing, and then for the step-by-step, I want it to try and look like the C
  ... you keep the box at the top, and then below that you have, instead of the progress bar, those 1, 2, 3, 4, 5 ...
  the smaller iPhone image ... box at the bottom, with information in it ... a maximize button that puts it into
  this dark cinema mode ... Make it look professional."

 The 10 step-by-step pages (sign in: steps 1-6; install: steps 1-4) get a new calm, light layout:
   - the page's title box at the top, unchanged
   - numbered task dots 1, 2, 3 ... (one dot per task in the video, joined by a line that fills as it plays;
     a done task shows a tick, the task playing now has a ring). Tap a dot to watch that task.
   - a smaller iPhone video in a soft white frame, with a big Play button and a Full screen button (top right)
   - a box at the bottom with Play/Pause, "Task 2 of 4", the time, and what to do (the same words as the video).
     A tip for a task ("Shared phone? Tap Not now.") shows as a small yellow label just above the box.
   - Full screen opens the dark cinema from 5.24 for that step: its tasks in the bar, the instruction in amber,
     Previous/Next task, and at the end "Now do it on your phone" with Next step / Watch again. Closing it keeps
     your place in the small video.
 The whole sign-in (How to sign in page) is the same cinema as 5.24.
usage: python3 scripts/make525.py releases/GM_Early_Years_App_iPhone_v5.24.html"""
import re, sys, json, html as H
src = sys.argv[1]
s = open(src, encoding='utf-8').read()
V, OLD = '5.25', '5.24'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)


def bounds(id):
    m = re.search(r'<section class="screen[^"]*" id="%s"' % id, s); i = m.start(); depth = 0
    for t in re.finditer(r'<(/?)section\b', s[i:]):
        depth += -1 if t.group(1) else 1
        if depth == 0:
            return i, i + s[i:].index('>', t.start()) + 1


def nov(u):
    return u.split('?')[0]


i = s.index('const SETS = ') + len('const SETS = ')
SETS, _ = json.JSONDecoder().raw_decode(s[i:])

# ---- the whole sign-in film (as 5.14/5.24)
whole_segs, t0 = [], 0.0
for k, st in enumerate(SETS['sign']['steps']):
    whole_segs.append({'t': st['title'], 's': round(t0, 2), 'e': round(t0 + st['dur'], 2), 'ch': st['ch'], 'c': st['caps'], 'g': k // 2})
    t0 += st['dur']
TOTAL = round(t0, 2)
assert abs(TOTAL - 104.3) < 0.05, TOTAL
WHOLE = {'id': 'whole', 'kind': 'whole', 'page': 's3', 'src': 'clips/g-sign2-all.mp4', 'poster': 'clips/g-sign2-1.jpg', 'total': TOTAL,
         'title': '', 'label': 'The whole sign-in, all 6 steps', 'vlabel': 'Video of the whole sign-in, all 6 steps',
         'endH': 'That’s the whole sign-in',
         'endP': 'Now let’s do it together, one step at a time. Each step has its own short video: watch it, then do the same on your phone.',
         'go': 'Go step by step', 'next': '#s3 .bnav .nav-next', 'segs': whole_segs}

# ---- icons
TICK = lambda w, sw: (f'<svg aria-hidden="true" width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" '
                      'stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>')
PLAY = lambda w, cls='i-play': f'<svg class="{cls}" aria-hidden="true" width="{w}" height="{w}" viewBox="0 0 24 24"><path d="M8 5.2v13.6L18.8 12z" fill="currentColor"/></svg>'
PAUSE = lambda w: (f'<svg class="i-pause" aria-hidden="true" width="{w}" height="{w}" viewBox="0 0 24 24" fill="currentColor">'
                   '<rect x="6" y="5" width="4.2" height="14" rx="1.2"/><rect x="13.8" y="5" width="4.2" height="14" rx="1.2"/></svg>')
AGAIN = lambda w: (f'<svg class="i-again" aria-hidden="true" width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" '
                   'stroke-linecap="round" stroke-linejoin="round"><path d="M4 12a8 8 0 1 0 2.4-5.7"/><path d="M4 4v4.5h4.5"/></svg>')
EXPAND = ('<svg aria-hidden="true" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" '
          'stroke-linecap="round" stroke-linejoin="round"><path d="M14.5 4H20v5.5M9.5 20H4v-5.5M20 4l-6.5 6.5M4 20l6.5-6.5"/></svg>')
BULB = ('<svg aria-hidden="true" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" '
        'stroke-linecap="round" stroke-linejoin="round"><path d="M9.2 18h5.6M10.2 21.3h3.6"/><path d="M12 2.7a6.3 6.3 0 0 0-3.9 11.3c.8.7 1.2 1.5 1.3 2.3h5.2c.1-.8.5-1.6 1.3-2.3A6.3 6.3 0 0 0 12 2.7z"/></svg>')

# ---- the step pages
PAGES = {}
for set_name, S in SETS.items():
    for n, st in enumerate(S['steps']):
        pid = st['id']
        a, b = bounds(pid); sec = s[a:b]
        tag = re.match(r'<section [^>]*>', sec).group(0)
        assert ' data-vp="' in tag and 'class="screen gp-screen vp-page"' in tag, pid
        pill = re.search(r'class="eyt-pill">(.*?)</span>', sec).group(1)                 # Step 4 of 6
        h1 = re.sub(r'<span class="vh">.*?</span>', '', re.search(r'class="eyt-h"[^>]*>(.*?)</h1>', sec, flags=re.S).group(1)).strip()
        nxt = re.search(r'<a class="nav-btn nav-next" href="([^"]+)"', sec).group(1)
        g = n // 2 if set_name == 'sign' else 0
        caps, tasks, notes, ch, dur = st['caps'], st['tasks'], st['notes'] or [None] * len(st['caps']), st['ch'], st['dur']
        N = len(caps)
        segs = [{'t': tasks[k], 's': ch[k], 'e': ch[k + 1] if k + 1 < N else dur, 'ch': [0], 'c': [caps[k]], 'g': g, 'n': notes[k]} for k in range(N)]
        last = nxt in ('#gotin', '#inst-7-tip')
        PAGES[pid] = {'id': pid, 'kind': 'step', 'page': pid, 'src': nov(st['src']), 'poster': nov(st['poster']), 'total': dur, 'title': h1,
                      'label': f'{pill}: {h1}, {N} tasks', 'vlabel': f'Video of {pill.lower()}: {h1}',
                      'endH': 'Now do it on your phone',
                      'endP': 'Do the same on your phone, one task at a time. Then go on to the next step.',
                      'go': 'Continue' if last else 'Next step', 'next': f'#{pid} .bnav .nav-next',
                      'done': 'Now do the same on your phone, then tap Next.', 'segs': segs}
        mins, secs = int(dur // 60), int(dur % 60)
        dots = ''.join(f'<button type="button" class="sx-dot" data-i="{k}" aria-label="Task {k + 1}: {H.escape(tasks[k])}"'
                       f'{" aria-current=\"step\"" if k == 0 else ""}><span class="sx-n">{k + 1}</span>{TICK(15, 3.2)}</button>' for k in range(N))
        note0 = notes[0] or ''
        sx = (f'<div class="sx" data-state="ready" style="--n:{N}">'
              f'<div class="sx-dots" role="group" aria-label="Tasks in this video"><span class="sx-line" aria-hidden="true"><i></i></span>{dots}</div>'
              f'<div class="sx-stage"><div class="sx-f"><video playsinline webkit-playsinline muted preload="none" aria-label="Video of {pill.lower()}: {H.escape(h1)}"></video>'
              f'<button type="button" class="sx-big" aria-label="Play">{PLAY(30)}{AGAIN(28)}</button>'
              f'<button type="button" class="sx-max" aria-label="Watch full screen"><span>{EXPAND}</span></button>'
              f'<span class="sx-spin" aria-hidden="true"></span></div></div>'
              f'<div class="sx-cap"><p class="sx-note"{"" if note0 else " hidden"}>{BULB}<span>{H.escape(note0)}</span></p>'
              f'<button type="button" class="sx-pp" aria-label="Play">{PLAY(24)}{PAUSE(22)}{AGAIN(22)}</button>'
              f'<div class="sx-tx"><p class="sx-kr"><span class="sx-k">Task 1 of {N}</span><span class="sx-tm">0:00 / {mins}:{secs:02d}</span></p>'
              f'<p class="sx-c" aria-live="polite">{H.escape(caps[0])}</p></div></div>'
              f'</div>')
        new = sec.replace(tag, tag.replace(re.search(r' data-vp="[^"]*"', tag).group(0), '').replace('class="screen gp-screen vp-page"', 'class="screen gp-screen vp-page sx-page"'), 1)
        assert new.count('</ol></div></div>\n<nav') == 1, pid
        new = new.replace('</ol></div></div>\n<nav', '</ol></div>' + sx + '</div>\n<nav')
        s = s[:a] + new + s[b:]

# the old step player no longer attaches to these pages (they have no data-vp now)
rep("document.querySelectorAll('.stage>.screen.vp-page')", "document.querySelectorAll('.stage>.screen.vp-page[data-vp]')")

# ---- the cinema: a few parts named so one player can show the whole sign-in or one step
rep('<span>1:44</span>', '<span id="wv-tot">1:44</span>')
rep('<p class="wv-ep">', '<p class="wv-ep" id="wv-ep">')
rep('<button type="button" class="wv-go" id="wv-go"><span>Go step by step</span>', '<button type="button" class="wv-go" id="wv-go"><span id="wv-gol">Go step by step</span>')
rep('<span class="wv-spin" aria-hidden="true"></span></div></div>',
    f'<span class="wv-spin" aria-hidden="true"></span><p class="wv-note" id="wv-note" hidden>{BULB}<span></span></p></div></div>')

css = """
/* 5.25 mock-up: the step pages in the calm style (C): task dots, a smaller video, the instruction box, Full screen */
html:not(.jsnav) #app .sx{display:none}
#app#app#app#app .sx{--sx-ink:#0F2A3D;--sx-sub:#4F6472;--sx-acc:#0E6185;--sx-crim:#B8124A;--sx-ring:rgba(14,97,133,.30);--sx-pend:rgba(14,97,133,.16);--sx-dot:#fff;--sx-frame:#fff;--sx-c1:rgba(255,255,255,.95);--sx-c2:rgba(255,255,255,.80);--sx-cb:rgba(255,255,255,.95);--sx-sh:rgba(15,42,61,.12);
  flex:1 1 auto;min-height:0;display:flex;flex-direction:column;padding:2px 12px 0;font-family:'Source Sans 3',system-ui,sans-serif;color:var(--sx-ink)}
@media (prefers-color-scheme:dark){#app#app#app#app .sx{--sx-ink:#F2F7FA;--sx-sub:#A9C0CC;--sx-acc:#6CC4E6;--sx-crim:#FF5C99;--sx-ring:rgba(108,196,230,.34);--sx-pend:rgba(108,196,230,.18);--sx-dot:#152A37;--sx-frame:#203D4D;--sx-c1:rgba(24,46,60,.94);--sx-c2:rgba(21,42,55,.80);--sx-cb:rgba(62,98,118,.92);--sx-sh:rgba(0,0,0,.30)}}
#app#app#app#app .sx :where(button){-webkit-appearance:none;appearance:none;border:0;margin:0;padding:0;font:inherit;color:inherit;background:none;cursor:pointer;-webkit-tap-highlight-color:transparent;touch-action:manipulation;min-width:0;min-height:0;box-shadow:none}
#app#app#app#app .sx :where(button):focus-visible{outline:3px solid #1A86AB;outline-offset:3px}
#app#app#app#app .sx :where(p){margin:0}
/* the task dots */
#app#app#app#app .sx-dots{flex:none;position:relative;display:flex;justify-content:space-between;align-items:center;height:44px;width:min(100%,calc(64px * (var(--n) - 1) + 28px));margin:0 auto}
#app#app#app#app .sx-line{position:absolute;left:14px;right:14px;top:50%;height:3px;margin-top:-1.5px;border-radius:2px;background:var(--sx-pend);overflow:hidden}
#app#app#app#app .sx-line i{display:block;height:100%;transform:scaleX(0);transform-origin:0 50%;background:var(--sx-acc)}
#app#app#app#app .sx-dot{position:relative;z-index:1;width:28px;height:28px;border-radius:50%;display:grid;place-items:center;background:var(--sx-dot);color:var(--sx-sub);font:700 15px/1 'Source Sans 3',system-ui,sans-serif;box-shadow:0 0 0 1.5px var(--sx-ring),0 2px 6px rgba(15,42,61,.08);transition:box-shadow .25s,background-color .25s,color .25s}
#app#app#app#app .sx-dot::after{content:"";position:absolute;inset:-8px;border-radius:50%}
#app#app#app#app .sx-dot svg{display:none}
#app#app#app#app .sx-dot.done{background:var(--sx-acc);color:#fff;box-shadow:0 2px 6px rgba(14,97,133,.25)}
#app#app#app#app .sx-dot.done .sx-n{display:none}
#app#app#app#app .sx-dot.done svg{display:block}
#app#app#app#app .sx-dot.on{color:var(--sx-crim);box-shadow:0 0 0 2.5px var(--sx-crim),0 0 0 8px rgba(184,18,74,.13)}
@media (prefers-color-scheme:dark){#app#app#app#app .sx-dot.done{color:#0B1A24}#app#app#app#app .sx-dot.on{box-shadow:0 0 0 2.5px var(--sx-crim),0 0 0 8px rgba(255,92,153,.16)}}
/* the video */
#app#app#app#app .sx-stage{flex:1 1 auto;min-height:0;display:flex;justify-content:center;margin:6px 0 12px}
#app#app#app#app .sx-f{position:relative;height:100%;aspect-ratio:836/1808;max-width:100%;border-radius:26px;overflow:hidden;background:#E9EEF0;border:5px solid var(--sx-frame);box-shadow:0 22px 46px var(--sx-sh),0 3px 8px rgba(15,42,61,.08)}
#app#app#app#app .sx-f video{display:block;position:relative;z-index:0;width:100%;height:100%;object-fit:cover;background:#E9EEF0}
#app#app#app#app .sx[data-state="ended"] .sx-f::after{content:"";position:absolute;inset:0;z-index:1;background:rgba(255,255,255,.55);pointer-events:none}
@media (prefers-color-scheme:dark){#app#app#app#app .sx[data-state="ended"] .sx-f::after{background:rgba(11,26,36,.55)}}
#app#app#app#app .sx-big{position:absolute;z-index:2;left:50%;top:50%;width:64px;height:64px;margin:-32px 0 0 -32px;border-radius:50%;background:rgba(255,255,255,.96);color:#A3124F;display:grid;place-items:center;box-shadow:0 0 0 9px rgba(255,255,255,.38),0 12px 28px rgba(15,42,61,.28)}
#app#app#app#app .sx-big .i-play{margin-left:4px}
#app#app#app#app .sx-max{position:absolute;z-index:2;top:4px;right:4px;width:44px;height:44px;display:grid;place-items:center}
#app#app#app#app .sx-max span{width:34px;height:34px;border-radius:50%;display:grid;place-items:center;color:#fff;background:rgba(10,24,33,.58);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);box-shadow:0 2px 8px rgba(0,0,0,.22)}
#app#app#app#app .sx-max:active span{background:rgba(10,24,33,.78)}
#app#app#app#app .sx-spin{display:none;position:absolute;z-index:2;left:50%;top:50%;width:40px;height:40px;margin:-20px 0 0 -20px;border-radius:50%;border:4px solid rgba(255,255,255,.45);border-top-color:#A3124F;animation:wvSpin .9s linear infinite}
#app#app#app#app .sx[data-load="1"][data-state="playing"] .sx-spin{display:block}
/* the instruction box */
#app#app#app#app .sx-cap{flex:none;position:relative;height:88px;display:flex;align-items:center;gap:12px;padding:0 14px 0 12px;border-radius:20px;background:linear-gradient(135deg,var(--sx-c1),var(--sx-c2));border:1px solid var(--sx-cb);box-shadow:0 14px 34px var(--sx-sh);-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px)}
#app#app#app#app .sx-pp{flex:none;width:48px;height:48px;border-radius:50%;display:grid;place-items:center;color:#fff;background:linear-gradient(160deg,#CC2A63,#A3124F);box-shadow:0 8px 20px rgba(163,18,79,.30)}
#app#app#app#app .sx-pp .i-play{margin-left:3px}
#app#app#app#app .sx-pp:active,#app#app#app#app .sx-big:active{transform:scale(.96)}
#app#app#app#app .sx .i-pause,#app#app#app#app .sx .i-again{display:none}
#app#app#app#app .sx[data-state="playing"] .sx-big{display:none}
#app#app#app#app .sx[data-state="playing"] .sx-pp .i-play{display:none}
#app#app#app#app .sx[data-state="playing"] .sx-pp .i-pause{display:block}
#app#app#app#app .sx[data-state="ended"] .sx-big{background:linear-gradient(160deg,#CC2A63,#A3124F);color:#fff;box-shadow:0 0 0 8px rgba(184,18,74,.16),0 12px 28px rgba(163,18,79,.32)}
#app#app#app#app .sx[data-state="ended"] .i-play{display:none}
#app#app#app#app .sx[data-state="ended"] .i-again{display:block}
#app#app#app#app .sx-tx{flex:1;min-width:0}
#app#app#app#app .sx-kr{display:flex;justify-content:space-between;align-items:baseline;gap:10px;margin:0 0 3px}
#app#app#app#app .sx-k{font:800 13px/1.2 'Source Sans 3',system-ui,sans-serif;letter-spacing:.07em;text-transform:uppercase;color:var(--sx-acc)}
#app#app#app#app .sx[data-state="ended"] .sx-k{color:#17814F}
@media (prefers-color-scheme:dark){#app#app#app#app .sx[data-state="ended"] .sx-k{color:#5FD39A}}
#app#app#app#app .sx-tm{flex:none;font:600 14px/1.2 'Source Sans 3',system-ui,sans-serif;color:var(--sx-sub);font-variant-numeric:tabular-nums}
#app#app#app#app .sx-c{font:600 17px/1.3 'Source Sans 3',system-ui,sans-serif;color:var(--sx-ink)}
/* a tip for a task: a small yellow label just above the box */
#app#app#app#app .sx-note{position:absolute;z-index:3;left:50%;bottom:calc(100% - 7px);transform:translateX(-50%);width:max-content;max-width:calc(100% - 24px);display:flex;align-items:center;gap:7px;padding:6px 13px 6px 10px;border-radius:999px;background:#FFF1BD;color:#4A3800;font:600 15px/1.25 'Source Sans 3',system-ui,sans-serif;box-shadow:0 6px 16px rgba(120,90,0,.18),0 0 0 1px rgba(196,148,0,.28)}
#app#app#app#app .sx-note[hidden]{display:none}
#app#app#app#app .sx-note svg{flex:none;color:#9A6B00}
@media (prefers-color-scheme:dark){#app#app#app#app .sx-note{background:#3B3312;color:#FFE58A;box-shadow:0 6px 16px rgba(0,0,0,.3),0 0 0 1px rgba(255,216,77,.35)}#app#app#app#app .sx-note svg{color:#FFD84D}}
@media (max-height:749px), (max-width:380px) and (max-height:800px){#app#app#app#app .sx-stage{margin:5px 0 11px}#app#app#app#app .sx-cap{height:84px}}
@media (max-height:690px){#app#app#app#app .sx-stage{margin:4px 0 10px}#app#app#app#app .sx-cap{height:80px;gap:11px;padding:0 12px 0 11px}#app#app#app#app .sx-pp{width:46px;height:46px}#app#app#app#app .sx-big{width:56px;height:56px;margin:-28px 0 0 -28px;box-shadow:0 0 0 7px rgba(255,255,255,.38),0 10px 24px rgba(15,42,61,.28)}#app#app#app#app .sx-f{border-radius:22px;border-width:4px}}
@media (max-height:600px){#app#app#app#app .sx{padding-top:0}#app#app#app#app .sx-dots{height:40px;width:min(100%,calc(60px * (var(--n) - 1) + 26px))}#app#app#app#app .sx-dot{width:26px;height:26px;font-size:14px}#app#app#app#app .sx-dot::after{inset:-9px}#app#app#app#app .sx-line{left:13px;right:13px}
  #app#app#app#app .sx-stage{margin:2px 0 9px}#app#app#app#app .sx-cap{height:76px;padding:0 11px 0 10px;gap:10px;border-radius:18px}#app#app#app#app .sx-pp{width:44px;height:44px}#app#app#app#app .sx-c{line-height:1.25}#app#app#app#app .sx-kr{margin-bottom:2px}
  #app#app#app#app .sx-f{border-radius:18px;border-width:4px}#app#app#app#app .sx-big{width:50px;height:50px;margin:-25px 0 0 -25px}#app#app#app#app .sx-big svg{width:24px;height:24px}#app#app#app#app .sx-max{top:0;right:0}#app#app#app#app .sx-max span{width:30px;height:30px}#app#app#app#app .sx-max svg{width:15px;height:15px}}
@media (prefers-reduced-motion:reduce){#app#app#app#app .sx-dot{transition:none}#app#app#app#app .sx-spin{animation-duration:2.4s}}
@media (prefers-reduced-transparency:reduce){#app#app#app#app .sx-cap{background:var(--sx-c1);-webkit-backdrop-filter:none;backdrop-filter:none}#app#app#app#app .sx-max span{background:#0A1821;-webkit-backdrop-filter:none;backdrop-filter:none}}
/* the cinema: a tip for a task, at the bottom of the video */
#app #wv .wv-note{position:absolute;z-index:2;left:50%;bottom:12px;transform:translateX(-50%);width:max-content;max-width:calc(100% - 16px);margin:0;display:flex;align-items:center;gap:7px;padding:7px 13px 7px 10px;border-radius:14px;background:rgba(7,16,23,.84);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);box-shadow:0 0 0 1px rgba(255,216,77,.5);color:#FFE58A;font:600 15px/1.25 'Source Sans 3',system-ui,sans-serif;text-align:left}
#app #wv .wv-note[hidden]{display:none}
#app #wv .wv-note svg{flex:none;color:#FFD84D}
@media (prefers-reduced-transparency:reduce){#app #wv .wv-note{background:#071017;-webkit-backdrop-filter:none;backdrop-filter:none}}
"""
last = s.rindex('</style>'); s = s[:last] + css + s[last:]

# ---- one script for the cinema (whole sign-in or one step) and the small videos on the step pages
a = s.index('/* 5.14 How to sign in: the whole sign-in in one full-screen video')
st0 = s.rindex('<script>', 0, a); en0 = s.index('</script>', a) + len('</script>')
js = r'''<script>
/* 5.25 videos: the full-screen cinema (the whole sign-in, or one step) and the small videos on the step pages */
(function(){
  var d=document, $=function(id){ return d.getElementById(id); };
  var BASE=/\/preview\/[^/]*$/.test(location.pathname)?'../':'', Q='?v=%(v)s';
  var WHOLE=%(whole)s, PAGES=%(pages)s;
  function fmt(t){ t=Math.max(0,Math.floor(t+0.001)); return Math.floor(t/60)+':'+('0'+t%%60).slice(-2); }
  function setT(v,t){ if(v.readyState>=1){ try{ v.currentTime=t; }catch(x){} } else { v.addEventListener('loadedmetadata',function(){ try{ v.currentTime=t; }catch(x){} },{once:true}); } }
  function segAt(S,t){ for(var i=S.length-1;i>0;i--){ if(t>=S[i].s-0.03) return i; } return 0; }
  function capAt(st,t){ var loc=t-st.s,k=0; for(var j=st.ch.length-1;j>=0;j--){ if(loc>=st.ch[j]-0.03){ k=j; break; } } return k; }

  /* ---------------- the cinema ---------------- */
  var wv=$('wv'), v=$('wv-v'); if(!wv||!v) return;
  var bar=$('wv-bar'), cap=$('wv-cap'), kick=$('wv-k'), title=$('wv-t'), now=$('wv-now'), tot=$('wv-tot'), pp=$('wv-pp'), big=$('wv-big'), end=$('wv-end'), note=$('wv-note'), mt=$('wl-mt');
  var F=null, S=[], segs=[], fills=[], cur=-1, capK=-1, raf=0, ended=false, back=null, err=false, owner=null, wholeT=0, wholeEnded=false;
  function build(f){
    F=f; S=f.segs; var w=f.kind==='whole'?'Step ':'Task ';
    bar.innerHTML=S.map(function(st,k){ return '<button type="button" class="wv-seg g'+st.g+'" data-i="'+k+'" aria-label="'+w+(k+1)+': '+st.t.replace(/&/g,'&amp;').replace(/"/g,'&quot;')+'"><span><i></i></span></button>'; }).join('');
    segs=[].slice.call(bar.children); fills=segs.map(function(b){ return b.querySelector('i'); });
    segs.forEach(function(b){ b.addEventListener('click',function(){ seek(S[+b.getAttribute('data-i')].s); }); });
    tot.textContent=fmt(f.total); wv.setAttribute('aria-label',f.label);
    $('wv-prev').setAttribute('aria-label',f.kind==='whole'?'Previous step':'Previous task');
    $('wv-next').setAttribute('aria-label',f.kind==='whole'?'Next step':'Next task');
    $('wv-eh').textContent=f.endH; $('wv-ep').textContent=f.endP; $('wv-gol').textContent=f.go;
    v.setAttribute('aria-label',f.vlabel);
    if(v.getAttribute('data-f')!==f.id){ v.setAttribute('data-f',f.id); v.poster=BASE+f.poster+Q; v.src=BASE+f.src+Q; }
    cur=-1; capK=-1;
  }
  function draw(){
    if(!F) return;
    var t=Math.min(v.currentTime||0,F.total), i=ended?S.length-1:segAt(S,t), st=S[i];
    if(i!==cur){ cur=i; kick.textContent=(F.kind==='whole'?'Step ':'Task ')+(i+1)+' of '+S.length; title.textContent=F.kind==='whole'?st.t:F.title; wv.setAttribute('data-part',st.g); capK=-1;
      segs.forEach(function(b,j){ b.classList.toggle('on',j===i); if(j===i) b.setAttribute('aria-current','step'); else b.removeAttribute('aria-current'); });
      if(st.n){ note.lastChild.textContent=st.n; note.hidden=false; } else note.hidden=true; }
    var k=capAt(st,t); if(k!==capK&&!err){ capK=k; cap.textContent=st.c[k]; }
    for(var n=0;n<S.length;n++){ var f=ended||n<i?1:n>i?0:Math.max(0,Math.min(1,(t-S[n].s)/(S[n].e-S[n].s))); fills[n].style.transform='scaleX('+f.toFixed(4)+')'; }
    now.textContent=fmt(ended?F.total:t);
  }
  function loop(){ draw(); if(!v.paused) raf=requestAnimationFrame(loop); }
  function state(){ var s=ended?'ended':(v.paused?'paused':'playing'); wv.setAttribute('data-state',s); pp.setAttribute('aria-label',s==='playing'?'Pause':'Play'); }
  function play(){ ended=false; end.hidden=true; if(err){ err=false; capK=-1; var t=v.currentTime; v.load(); setT(v,t); }
    var p=v.play(); if(p&&p.catch) p.catch(function(){ state(); }); }
  function seek(t){ ended=false; end.hidden=true; setT(v,t+0.01); cur=-1; draw(); play(); }
  function finish(){ ended=true; try{ v.pause(); }catch(x){} state(); draw(); end.hidden=false; if(F.kind==='whole'){ wholeEnded=true; meta(); }
    setTimeout(function(){ try{ $('wv-eh').focus({preventScroll:true}); }catch(x){} },60); }
  function meta(){ if(mt) mt.textContent=wholeEnded?'Watch again':(wholeT>1?'Resume from '+fmt(wholeT):'Play'); }
  function hide(on){ [$('stage'),d.querySelector('#app>header')].forEach(function(el){ if(!el) return;
    if(on){ el.setAttribute('inert',''); el.setAttribute('aria-hidden','true'); } else { el.removeAttribute('inert'); el.removeAttribute('aria-hidden'); } }); }
  function open(f,opt){
    opt=opt||{}; back=d.activeElement; owner=opt.owner||null;
    build(f);
    var t=opt.t; if(t==null) t=f.kind==='whole'?(wholeEnded?0:wholeT):0;
    if(f.kind==='whole') wholeEnded=false;
    ended=false; err=false; end.hidden=true; setT(v,t>0.05?t+0.01:0);
    wv.hidden=false; d.documentElement.classList.add('wv-open'); hide(true);
    cur=-1; draw(); state(); play();
    setTimeout(function(){ try{ title.focus({preventScroll:true}); }catch(x){} },60);
  }
  function close(){
    if(wv.hidden) return; try{ v.pause(); }catch(x){} cancelAnimationFrame(raf);
    wv.hidden=true; hide(false); d.documentElement.classList.remove('wv-open');
    var t=v.currentTime||0;
    if(F.kind==='whole'){ wholeT=ended?0:t; wholeEnded=ended; meta(); }
    if(owner) owner.sync(t,ended);
    if(back&&back.focus){ try{ back.focus({preventScroll:true}); }catch(x){} }
  }
  $('wv-x').addEventListener('click',close);
  $('wv-go').addEventListener('click',function(){ var f=F; close(); var b=d.querySelector(f.next); if(b) b.click(); });
  $('wv-again').addEventListener('click',function(){ seek(0); try{ title.focus({preventScroll:true}); }catch(x){} });
  pp.addEventListener('click',function(){ if(v.paused) play(); else v.pause(); });
  big.addEventListener('click',play);
  $('wv-f').addEventListener('click',function(e){ if(e.target===v){ if(v.paused) play(); else v.pause(); } });
  $('wv-prev').addEventListener('click',function(){ var t=v.currentTime||0, i=ended?S.length-1:segAt(S,t); seek(!ended&&(t-S[i].s>2||i===0)?S[i].s:S[Math.max(0,i-1)].s); });
  $('wv-next').addEventListener('click',function(){ var i=segAt(S,v.currentTime||0); if(ended) return; if(i<S.length-1) seek(S[i+1].s); else finish(); });
  v.addEventListener('play',function(){ state(); cancelAnimationFrame(raf); loop(); });
  v.addEventListener('pause',function(){ if(!ended) state(); draw(); });
  v.addEventListener('ended',finish);
  v.addEventListener('waiting',function(){ wv.setAttribute('data-load','1'); });
  ['playing','canplay','seeked','pause'].forEach(function(e){ v.addEventListener(e,function(){ wv.removeAttribute('data-load'); }); });
  v.addEventListener('error',function(){ if(!v.getAttribute('src')) return; err=true; wv.removeAttribute('data-load'); state(); cap.textContent='The video could not load. Check your signal, then tap Play to try again.'; });
  d.addEventListener('keydown',function(e){
    if(wv.hidden) return;
    if(e.key==='Escape'){ e.preventDefault(); close(); }
    else if(e.key==='ArrowRight'){ $('wv-next').click(); }
    else if(e.key==='ArrowLeft'){ $('wv-prev').click(); }
    else if(e.key===' '&&e.target===title){ e.preventDefault(); pp.click(); }
    e.stopPropagation();
  },true);
  ['touchstart','touchend','touchmove'].forEach(function(t){ wv.addEventListener(t,function(e){ e.stopPropagation(); },{passive:true}); });
  window.addEventListener('hashchange',function(){ if(wv.hidden||!F) return; var el=$(location.hash.slice(1)), sec=el&&el.closest('section.screen'); if(!sec||sec.id!==F.page) close(); });
  d.addEventListener('visibilitychange',function(){ if(d.hidden&&!v.paused) v.pause(); });
  var openB=$('wl-open'), stepB=$('wl-step');
  if(openB) openB.addEventListener('click',function(){ open(WHOLE); });
  if(stepB) stepB.addEventListener('click',function(){ var b=d.querySelector(WHOLE.next); if(b) b.click(); });

  /* ---------------- the small video on each step page ---------------- */
  function Inline(sec,F){
    var r=sec.querySelector('.sx'); if(!r) return null;
    var iv=r.querySelector('video'), dots=[].slice.call(r.querySelectorAll('.sx-dot')), fill=r.querySelector('.sx-line i'), big=r.querySelector('.sx-big'), pp=r.querySelector('.sx-pp'),
        kick=r.querySelector('.sx-k'), tm=r.querySelector('.sx-tm'), cap=r.querySelector('.sx-c'), note=r.querySelector('.sx-note'), nt=note.querySelector('span'), max=r.querySelector('.sx-max');
    var S=F.segs, N=S.length, ended=false, started=false, cur=-2, raf=0, src=false, err=false, want=null;
    function poster(){ if(!iv.getAttribute('poster')) iv.poster=BASE+F.poster+Q; }
    function load(){ poster(); if(!src){ src=true; iv.src=BASE+F.src+Q; } }
    function at(t){ want=t; setT(iv,t); }
    function time(){ return Math.min(want!=null&&iv.readyState<1?want:(iv.currentTime||0),F.total); }
    function draw(){
      var t=time(), k=ended?N:segAt(S,t), fr=ended?0:Math.max(0,Math.min(1,(t-S[k].s)/(S[k].e-S[k].s)));
      fill.style.transform='scaleX('+(N>1?Math.min(1,(Math.min(k,N-1)+fr)/(N-1)):1).toFixed(4)+')';
      if(k!==cur){ cur=k;
        dots.forEach(function(b,j){ var on=!ended&&j===k; b.classList.toggle('done',ended||j<k); b.classList.toggle('on',on); if(on) b.setAttribute('aria-current','step'); else b.removeAttribute('aria-current'); });
        if(ended){ kick.textContent='All '+N+' tasks done'; cap.textContent=F.done; note.hidden=true; }
        else { kick.textContent='Task '+(k+1)+' of '+N; if(!err) cap.textContent=S[k].c[0]; if(S[k].n){ nt.textContent=S[k].n; note.hidden=false; } else note.hidden=true; }
      }
      tm.textContent=fmt(ended?F.total:t)+' / '+fmt(F.total);
    }
    function loop(){ draw(); if(!iv.paused) raf=requestAnimationFrame(loop); }
    function state(){ var s=ended?'ended':!iv.paused?'playing':started?'paused':'ready'; r.setAttribute('data-state',s);
      var l=s==='playing'?'Pause':s==='ended'?'Watch again':'Play'; pp.setAttribute('aria-label',l); big.setAttribute('aria-label',l); }
    function play(){ load(); started=true; if(ended){ ended=false; at(0); cur=-2; }
      if(err){ err=false; var t=time(); iv.load(); at(t); cur=-2; }
      var p=iv.play(); if(p&&p.catch) p.catch(function(){ state(); }); state(); }
    function toggle(){ if(ended||iv.paused) play(); else iv.pause(); }
    function seek(t){ load(); ended=false; at(t+0.01); cur=-2; draw(); play(); }
    function finish(){ ended=true; try{ iv.pause(); }catch(x){} cur=-2; state(); draw(); }
    pp.addEventListener('click',toggle); big.addEventListener('click',toggle);
    iv.addEventListener('click',toggle);
    dots.forEach(function(b){ b.addEventListener('click',function(){ seek(S[+b.getAttribute('data-i')].s); }); });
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
      show:function(){ poster(); },
      leave:function(){ if(!iv.paused) iv.pause(); }
    };
    return api;
  }
  var ctl=[];
  Object.keys(PAGES).forEach(function(id){ var sec=$(id); if(!sec) return; var c=Inline(sec,PAGES[id]); if(!c) return; ctl.push([sec,c]);
    if(sec.classList.contains('on')) c.show();
    new MutationObserver(function(){ if(sec.classList.contains('on')) c.show(); else c.leave(); }).observe(sec,{attributes:true,attributeFilter:['class']}); });
  d.addEventListener('visibilitychange',function(){ if(d.hidden) ctl.forEach(function(p){ p[1].leave(); }); });
})();
</script>''' % {'v': V, 'whole': json.dumps(WHOLE, ensure_ascii=False), 'pages': json.dumps(PAGES, ensure_ascii=False)}
s = s[:st0] + js + s[en0:]

# ---- version
s = s.replace('Version ' + OLD, 'Version ' + V).replace('?v=' + OLD, '?v=' + V).replace("'v=" + OLD, "'v=" + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep('<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>',
    '<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">10 Dec 2026</span>'
    '<span class="rv5-p">Mock-up: the step pages in the calm style, with Full screen</span></span></div></li>'
    '<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>')
open(f'releases/GM_Early_Years_App_iPhone_v{V}.html', 'w', encoding='utf-8').write(s)
open(f'preview/mockup-{V}.html', 'w', encoding='utf-8').write(s)
print('written', V, 'pages', len(PAGES))
