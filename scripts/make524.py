"""Mock-up 5.24 (from the trial, 5.14), David 10 Dec 2026:
 "I prefer the full screen that's in the trial, 5.14. But I'd like to see it with the text amber and maybe a little
  closer to the bottom. The progress bar as it was ... The box at the top removed [as in the trial]."

 The whole sign-in player exactly as on the trial (5.14: no title box, the step and title at the top, the 6-step bar
 in the part colours), with one change: the instruction under the video ("Tap the Password box, then type your
 password.") is amber, the same amber as the boxes in the videos, and sits a little lower, just above the step bar
 (a one-line instruction now sits on the lower line of its space instead of in the middle).
usage: python3 scripts/make524.py releases/GM_Early_Years_App_iPhone_v5.14.html"""
import sys
src = sys.argv[1]
s = open(src, encoding='utf-8').read()
V, OLD = '5.24', '5.14'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)


# the instruction: amber, and a little lower (bottom of its two-line space, closer to the step bar)
rep("#app #wv .wv-cap{margin:0 0 12px;min-height:2.6em;display:flex;align-items:center;justify-content:center;text-align:center;font:600 17px/1.3 'Source Sans 3',system-ui,sans-serif;color:#fff}",
    "#app #wv .wv-cap{margin:0 0 4px;min-height:2.6em;display:flex;align-items:flex-end;justify-content:center;text-align:center;font:600 17px/1.3 'Source Sans 3',system-ui,sans-serif;color:#FFD84D}")
rep("#app #wv .wv-stage{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;margin:10px 0 12px}",
    "#app #wv .wv-stage{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;margin:10px 0 14px}")
rep("#app #wv .wv-stage{margin:6px 0 8px}#app #wv .wv-cap{margin-bottom:6px}",
    "#app #wv .wv-stage{margin:6px 0 10px}#app #wv .wv-cap{margin-bottom:2px}")

# ---- version
s = s.replace('Version ' + OLD, 'Version ' + V).replace('?v=' + OLD, '?v=' + V).replace("'v=" + OLD, "'v=" + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
s = s.replace('<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>',
              '<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">10 Dec 2026</span>'
              '<span class="rv5-p">Mock-up: the trial’s whole sign-in player with the instruction in amber</span></span></div></li>'
              '<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>', 1)
open(f'releases/GM_Early_Years_App_iPhone_v{V}.html', 'w', encoding='utf-8').write(s)
open(f'preview/mockup-{V}.html', 'w', encoding='utf-8').write(s)
print('written', V)
