"""Mock-up 5.21 (from mock-up 5.20), David 10 Dec 2026:
 "I like the black version, but the highlighted box takes up too much screen space. Keep the text, but remove the box.
  The box [title box] again needs to be the clear glass version. In the top right corner below there, put a full
  screen icon; if you click on full screen, it goes to full screen with the display, but displays the transport bar."

 - The Now card loses its box: the text stays (yellow dot, NOW · TASK 2 OF 3, the action in 19-point text, any note),
   lined up under the title box: the hand icon under the title box's icon, the words under its label. When the action
   changes, the words light up yellow for a moment instead of the box glowing.
 - The title box is always the pages' clear (light) glass box, also when the iPhone is in Dark Mode.
 - A Full screen button sits at the right, under the title box's Close button. Full screen hides the title box and the
   text, so the video fills the screen with the controls and times still at the bottom; an Exit full screen button sits
   in the top right corner. Escape, the end of the video and Close all leave full screen.
 - The extra tips ("Shared phone? Tap Not now.", "Or choose your own cookies.") show in a small yellow label at the top
   of the video while that task plays, so they never squeeze the text.
 - Everything else as 5.20 (the same player on the How to sign in page and on every step page).
usage: python3 scripts/make521.py releases/GM_Early_Years_App_iPhone_v5.20.html"""
import sys
src = sys.argv[1]
s = open(src, encoding='utf-8').read()
V, OLD = '5.21', '5.20'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)


EXPAND = ('<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" '
          'stroke-linecap="round" stroke-linejoin="round"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg>')
SHRINK = ('<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" '
          'stroke-linecap="round" stroke-linejoin="round"><path d="M9 4v5H4M15 4v5h5M9 20v-5H4M15 20v-5h5"/></svg>')

# ---- markup: the text without its box, a Full screen button beside it, an Exit full screen button
rep('<div class="e-now" id="wv-nowc">', '<div class="e-nowr"><div class="e-now" id="wv-nowc">')
rep('<span id="wv-cap" aria-live="polite"></span></p></div>',
    f'<span id="wv-cap" aria-live="polite"></span></p></div><button type="button" class="e-fs" id="wv-fs" aria-label="Full screen" aria-pressed="false">{EXPAND}</button></div>'
    f'<button type="button" class="e-fsx" id="wv-fsx" aria-label="Exit full screen">{SHRINK}</button>')

# ---- the extra note ("Shared phone? Tap Not now.") moves from the text row onto the top of the video, so it never
#      squeezes the text or makes anything move
rep('<span id="wv-tk">Task 1 of 3</span><span class="e-nn" id="wv-note"></span>', '<span id="wv-tk">Task 1 of 3</span>')
rep('<video id="wv-v" playsinline webkit-playsinline muted preload="none"></video>',
    '<video id="wv-v" playsinline webkit-playsinline muted preload="none"></video><span class="e-tip" id="wv-note"></span>')

# ---- the title box stays clear (light) glass in Dark Mode too
rep('@media (prefers-color-scheme:dark){#app #wv.vE{--e-box:linear-gradient(135deg,rgba(28,56,72,.9),rgba(21,42,55,.62));--e-boxb:rgba(98,140,162,.55);--e-ink:#F2F7FA;--e-lbl:#FF8DB8;--e-x:#fff;--e-xb:rgba(255,255,255,.2);--e-done:#6CC4E6;--e-cur:#FF5C99;--e-pend:rgba(108,196,230,.18)}}', '')
rep('@media (prefers-color-scheme:dark){#app #wv.vE[data-state="ended"] .e-lbl{color:#6CD69A}}', '')

css = """
/* 5.21: the action text without its box; Full screen */
#app #wv.vE .e-nowr{flex:none;display:flex;align-items:flex-start;gap:6px;margin:14px 0 0;padding:0 0 0 21px}
#app #wv.vE .e-now{flex:1;min-width:0;margin:0;padding:0;background:none;border:0;border-radius:0;box-shadow:none}
#app #wv.vE .e-now.glow{animation:none}
#app #wv.vE .e-nk{gap:14px;white-space:nowrap}
#app #wv.vE .e-tip{position:absolute;z-index:3;left:50%;top:10px;transform:translateX(-50%);width:max-content;max-width:calc(100% - 16px);padding:7px 11px;border-radius:12px;background:rgba(10,24,34,.86);border:1.5px solid rgba(255,204,0,.7);color:#FFD84D;font:700 14px/1.25 'Source Sans 3',system-ui,sans-serif;text-align:center;box-shadow:0 6px 18px rgba(0,0,0,.35)}
#app #wv.vE .e-tip:empty{display:none}
#app #wv.vE.fs .e-tip{font-size:16px;top:14px}
#app #wv.vE .e-dot{margin:0 4.5px}
#app #wv.vE .e-nt{gap:14px;margin-top:6px;min-height:2.6em}
#app #wv.vE .e-now.glow #wv-cap{animation:eTxt 1.1s ease-out}
@keyframes eTxt{0%{color:#FFD84D}100%{color:#fff}}
#app #wv.vE .e-fs{flex:none;width:44px;height:44px;margin:-10px 7px 0 0;border-radius:50%;display:grid;place-items:center;color:#fff;background:rgba(255,255,255,.13);border:1px solid rgba(255,255,255,.18)!important}
#app #wv.vE .e-fs:active,#app #wv.vE .e-fsx:active{background:rgba(255,255,255,.24)}
#app #wv.vE .e-fsx{display:none;position:absolute;z-index:5;top:calc(env(safe-area-inset-top) + 12px);right:12px;width:44px;height:44px;border-radius:50%;place-items:center;color:#fff;background:rgba(10,24,34,.62);border:1px solid rgba(255,255,255,.22)!important;-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px)}
#app #wv.vE.fs .e-hdr,#app #wv.vE.fs .e-nowr{display:none}
#app #wv.vE.fs .e-fsx{display:grid}
#app #wv.vE.fs .e-stage{margin:0 0 8px}
#app #wv.vE.fs[data-state="ended"] .e-fsx{display:none}
@media (max-height:600px){#app #wv.vE .e-nowr{margin-top:10px;padding-left:19px}#app #wv.vE .e-nt{margin-top:4px}#app #wv.vE .e-fs{margin-top:-11px;margin-right:5px}}
@media (prefers-reduced-motion:reduce){#app #wv.vE .e-now.glow #wv-cap{animation:none}}
@media (prefers-reduced-transparency:reduce){#app #wv.vE .e-fsx{background:#0A1822;-webkit-backdrop-filter:none;backdrop-filter:none}}
"""
last = s.rindex('</style>'); s = s[:last] + css + s[last:]

# ---- behaviour
rep("function finish(){ ended=true; try{ v.pause(); }catch(x){} endText();",
    "function fsOn(on){ wv.classList.toggle('fs',!!on); var b=$('wv-fs'); if(b) b.setAttribute('aria-pressed',on?'true':'false'); }\n"
    "  function finish(){ ended=true; fsOn(false); try{ v.pause(); }catch(x){} endText();")
rep("function close(){ if(wv.hidden) return; try{ v.pause(); }catch(x){}",
    "function close(){ if(wv.hidden) return; fsOn(false); try{ v.pause(); }catch(x){}")
rep("    if(e.key==='Escape'){ e.preventDefault(); close(); }",
    "    if(e.key==='Escape'){ e.preventDefault(); if(wv.classList.contains('fs')){ fsOn(false); try{ $('wv-fs').focus({preventScroll:true}); }catch(x){} } else close(); }")
rep("  pp.addEventListener('click',function(){ if(v.paused) play(); else v.pause(); });",
    "  pp.addEventListener('click',function(){ if(v.paused) play(); else v.pause(); });\n"
    "  $('wv-fs').addEventListener('click',function(){ fsOn(true); try{ $('wv-fsx').focus({preventScroll:true}); }catch(x){} });\n"
    "  $('wv-fsx').addEventListener('click',function(){ fsOn(false); try{ $('wv-fs').focus({preventScroll:true}); }catch(x){} });")
rep("/* 5.20 mock-up: one player for the whole sign-in", "/* 5.21 mock-up: one player for the whole sign-in")
rep("var F=", "var F=")  # sanity: one player script

# ---- version
s = s.replace('Version ' + OLD, 'Version ' + V).replace('?v=' + OLD, '?v=' + V).replace("VER='" + OLD + "'", "VER='" + V + "'")
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
s = s.replace('<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>',
              '<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">10 Dec 2026</span>'
              '<span class="rv5-p">Mock-up: action text without its box, clear glass title box, Full screen</span></span></div></li>'
              '<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>', 1)
open(f'releases/GM_Early_Years_App_iPhone_v{V}.html', 'w', encoding='utf-8').write(s)
open(f'preview/mockup-{V}.html', 'w', encoding='utf-8').write(s)
print('written', V)
