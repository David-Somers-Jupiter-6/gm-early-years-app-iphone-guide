"""Guide 5.13 (from 5.12), David 9 Dec 2026: Apple guidelines review, quick fixes (no change to the look).
 1. Search: tapping the search box typed nothing and started voice search instead. The microphone button's
    invisible tap area (4 px round the button) had lost its anchor and covered the whole search box.
 2. Dark Mode cover: Bury, Rochdale and Stockport were dark text on the dark panel (contrast 1.02 to 1).
 3. Tasks / Video switch: tap area 34 high -> 44 (Apple's minimum), look unchanged.
 4. See an example: tap area 36 high -> 44 or more, look unchanged.
 5. Contents rows 42 high on iPhone SE -> 44 (the space comes from the gaps between the groups).
 6. Version label on the cover: contrast 4.34 to 1 -> 5.8 to 1 (Apple: 4.5 for small text).
 7. POPULAR TOPICS label on Search uses the guide's label font, not a fourth typeface.
 8. Back, Contents and Next 12 apart (was 8), as Apple suggests for buttons with an edge.
 9. Reduce Transparency: the cover's frosted panel turns solid too (it was the only one that stayed see-through).
usage: python3 scripts/make513.py releases/GM_Early_Years_App_iPhone_v5.12.html releases/GM_Early_Years_App_iPhone_v5.13.html"""
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
V, OLD = '5.13', '5.12'


def rep(x, y, n=1):
    global s
    assert s.count(x) == n, (x[:90], s.count(x)); s = s.replace(x, y)


# 8. the 5.12 rule that keeps Contents in the exact middle assumed 8 px gaps: 70 + 2 x 8 = 86
rep('flex:0 0 calc((100% - 86px) / 2)!important', 'flex:0 0 calc((100% - 94px) / 2)!important')

css = """
/* 5.13 Apple guidelines review: quick fixes */
/* 1 search: keep the microphone's tap area round the microphone, not over the whole search box */
#app#app#app #search .srch-mic{position:relative!important}
/* 2 Dark Mode cover: place names in light text */
@media (prefers-color-scheme:dark){#app#app #cover .cvx-fam .tg{color:#e6eff4!important}#app#app #cover .cvx-fam .tg+.tg::before{color:#9fb0bb}}
/* 3 Tasks / Video switch: tap area 44 high, look unchanged */
#app#app#app .vt.vt-page>button{position:relative}
#app#app#app .vt.vt-page>button::after{content:"";position:absolute;left:0;right:0;top:-5px;bottom:-5px}
/* 4 See an example: tap area 44 high or more (the card clips the top on iPhone SE, so more below), look unchanged */
#app#app#app .qf-exl::after{top:-12px!important;bottom:-16px!important}
/* 5 Contents rows at least 44 high; on iPhone SE the space comes from the gaps between groups */
#app#app#app #contents .cnt .li{min-height:44px!important}
@media (max-height:600px){#app#app#app #contents h2.tocg~h2.tocg{margin-top:4px!important}#app#app#app #contents .v5m.toc5{padding-bottom:3px!important}}
/* 6 version label on the cover: contrast 5.8 to 1 */
#app#app #cover .cv-ver{color:#4a585e}
@media (prefers-color-scheme:dark){#app#app #cover .cv-ver{color:#9fb0bb}}
/* 7 one typeface for labels */
#app#app#app #search .srch-tk{font-family:'Source Sans 3',system-ui,sans-serif!important}
/* 8 Back, Contents and Next 12 apart */
#app#app#app .stage>.screen:not(#cover)>nav.bnav{column-gap:12px!important}
/* 9 Reduce Transparency: the cover panel turns solid */
@media (prefers-reduced-transparency:reduce){#app#app #cover .cvx-glass{background:var(--c-glass-solid)!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important}}
"""
last = s.rindex('</style>'); s = s[:last] + css + s[last:]

# ---- version
s = s.replace('Version ' + OLD, 'Version ' + V)
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep('<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>',
    '<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">9 Dec 2026</span>'
    '<span class="rv5-p">Search box types again; place names show in Dark Mode; small buttons easier to tap</span></span></div></li>'
    '<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>')
open(dst, 'w', encoding='utf-8').write(s)
print('written', dst)
