"""Mock-ups 5.22 and 5.23 (from mock-up 5.21), David 10 Dec 2026:
 "Below the X, the exit button, could you have the maximize button? ... the text ... could you display it in amber?
  Let's try it: one with amber, one without ... Can you make it look even better?"

 Both:
 - Full screen keeps the two corner buttons exactly where they were: Close (X) stays where the title box's X was, and
   the Exit full screen button sits exactly where the Full screen button was, just below it. Nothing jumps.
 - Full screen also shows a slim bar of the steps (or tasks) just above the controls, so you still see where you are;
   tap it to jump, as in the title box.
 - Going in and out of full screen is a smooth zoom of the video where the iPhone supports it (iOS 18 and later);
   otherwise it switches at once. Off with Reduce Motion.
 - Each new action fades up gently instead of flashing.
 - Small finish: the time so far is brighter than the total time, and the controls press in slightly when tapped.
 5.22  the action text in amber (the label above it in soft white).
 5.23  the action text in white (the label above it in amber), as in 5.21.
usage: python3 scripts/make522.py releases/GM_Early_Years_App_iPhone_v5.21.html"""
import sys, re
SRC = sys.argv[1]
base = open(SRC, encoding='utf-8').read()
OLD = '5.21'
X = re.search(r'<button type="button" class="wv-close e-x" aria-label="Close the video">(<svg.*?</svg>)</button>', base).group(1)


def build(V, amber):
    s = base

    def rep(a, b, n=1):
        nonlocal s
        assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)

    # ---- markup
    if amber:
        rep('<div class="wv vE" id="wv"', '<div class="wv vE amb" id="wv"')
    rep('<button type="button" class="e-fsx" id="wv-fsx" aria-label="Exit full screen">',
        f'<button type="button" class="wv-close e-fsc" id="wv-fsc" aria-label="Close the video">{X}</button><button type="button" class="e-fsx" id="wv-fsx" aria-label="Exit full screen">')
    rep('<div class="e-ctl">', '<div class="e-prog2" id="wv-prog2" aria-hidden="true"></div><div class="e-ctl">')

    # ---- behaviour
    rep("var IC=$('wv-ic')", "var segs2=[], IC=$('wv-ic')")
    rep("segs=[].slice.call(PROG.querySelectorAll('.wv-seg'));",
        "segs=[].slice.call(PROG.querySelectorAll('.wv-seg'));\n"
        "    var P2=$('wv-prog2'); if(P2){ P2.innerHTML=PROG.innerHTML; segs2=[].slice.call(P2.querySelectorAll('.wv-seg'));"
        " segs2.forEach(function(b){ b.setAttribute('tabindex','-1'); b.addEventListener('click',function(){ seek(units[+b.getAttribute('data-u')].s); }); }); }")
    rep("b.querySelector('i').style.transform='scaleX('+f.toFixed(4)+')'; }",
        "b.querySelector('i').style.transform='scaleX('+f.toFixed(4)+')';\n"
        "      var b2=segs2[n]; if(b2){ b2.classList.toggle('done',ended||n<u); b2.classList.toggle('on',!ended&&n===u); b2.querySelector('i').style.transform='scaleX('+f.toFixed(4)+')'; } }")
    rep("function fsOn(on){ wv.classList.toggle('fs',!!on); var b=$('wv-fs'); if(b) b.setAttribute('aria-pressed',on?'true':'false'); }",
        """function placeFs(){ var on=wv.classList.contains('fs'); if(on) wv.classList.remove('fs');
    var x=wv.querySelector('.e-x').getBoundingClientRect(), f=$('wv-fs').getBoundingClientRect();
    if(on) wv.classList.add('fs');
    function put(el,r){ if(!el||!r.width) return; el.style.left=Math.round(r.left+r.width/2-22)+'px'; el.style.top=Math.round(r.top+r.height/2-22)+'px'; el.style.right='auto'; }
    put($('wv-fsc'),x); put($('wv-fsx'),f); }
  function fsOn(on,anim,foc){
    var go=function(){ if(on) placeFs(); wv.classList.toggle('fs',!!on); var b=$('wv-fs'); if(b) b.setAttribute('aria-pressed',on?'true':'false');
      if(foc){ try{ $(foc).focus({preventScroll:true}); }catch(x){} } };
    if(anim&&d.startViewTransition&&!wv.hidden&&wv.classList.contains('fs')!==!!on&&!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)){ try{ d.startViewTransition(go); return; }catch(x){} }
    go(); }
  window.addEventListener('resize',function(){ if(wv.classList.contains('fs')) placeFs(); });""")
    rep("fsOn(true); try{ $('wv-fsx').focus({preventScroll:true}); }catch(x){}", "fsOn(true,true,'wv-fsx');")
    rep("fsOn(false); try{ $('wv-fs').focus({preventScroll:true}); }catch(x){}", "fsOn(false,true,'wv-fs');", 2)

    css = """
/* 5.22/5.23: full screen keeps Close and Exit full screen in the same places; steps bar in full screen; finish */
#app #wv.vE .e-fsx,#app #wv.vE .e-fsc{display:none;position:absolute;z-index:6;top:calc(env(safe-area-inset-top) + 14px);right:14px;width:44px;height:44px;border-radius:50%;place-items:center;color:#fff;background:rgba(10,24,34,.62);border:1px solid rgba(255,255,255,.24)!important;-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px)}
#app #wv.vE.fs .e-fsx,#app #wv.vE.fs .e-fsc{display:grid}
#app #wv.vE.fs[data-state="ended"] .e-fsx,#app #wv.vE.fs[data-state="ended"] .e-fsc{display:none}
#app #wv.vE .e-fsc:active{background:rgba(255,255,255,.24)}
#app #wv.vE .e-prog2{display:none}
#app #wv.vE.fs .e-prog2{display:flex;gap:10px;height:24px;margin:0 10px 4px}
#app #wv.vE .e-prog2 .e-g{flex:1;display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:4px}
#app #wv.vE .e-prog2 .wv-seg span{height:4px;background:rgba(255,255,255,.22)}
#app #wv.vE .e-prog2 .wv-seg i{background:rgba(255,255,255,.9)}
#app #wv.vE .e-prog2 .wv-seg.on span{height:6px;box-shadow:0 0 0 3px rgba(255,204,0,.16)}
#app #wv.vE .e-prog2 .wv-seg.on i{background:#FFD84D}
#app #wv.vE.fs .e-stage{margin:0 0 6px}
/* each new action fades up gently */
#app #wv.vE #wv-cap{display:block}
#app #wv.vE .e-now.glow #wv-cap{animation:eIn .5s ease-out}
@keyframes eIn{from{opacity:.15;transform:translateY(6px)}to{opacity:1;transform:none}}
/* the zoom into full screen (iOS 18+) */
#app #wv.vE .e-f{view-transition-name:wvf}
::view-transition-group(wvf){animation-duration:.36s;animation-timing-function:cubic-bezier(.2,.8,.2,1)}
::view-transition-old(root),::view-transition-new(root){animation-duration:.26s}
/* finish */
#app #wv.vE .e-tm{color:rgba(255,255,255,.88)}
#app #wv.vE .e-tot{color:rgba(255,255,255,.55)}
#app #wv.vE .e-sk,#app #wv.vE .e-pp,#app #wv.vE .e-fs,#app #wv.vE .e-fsx,#app #wv.vE .e-fsc{transition:transform .12s ease}
#app #wv.vE .e-sk:active,#app #wv.vE .e-pp:active,#app #wv.vE .e-fs:active,#app #wv.vE .e-fsx:active,#app #wv.vE .e-fsc:active{transform:scale(.92)}
@media (prefers-reduced-motion:reduce){#app #wv.vE .e-now.glow #wv-cap{animation:none}#app #wv.vE .e-sk,#app #wv.vE .e-pp,#app #wv.vE .e-fs,#app #wv.vE .e-fsx,#app #wv.vE .e-fsc{transition:none}}
"""
    if amber:
        css += """/* 5.22: the action in amber, the label above it in soft white */
#app #wv.vE.amb #wv-cap{color:#FFD84D}
#app #wv.vE.amb .e-nk{color:rgba(255,255,255,.72)}
"""
    last = s.rindex('</style>'); s = s[:last] + css + s[last:]

    # ---- version
    s = s.replace('Version ' + OLD, 'Version ' + V).replace('?v=' + OLD, '?v=' + V).replace("VER='" + OLD + "'", "VER='" + V + "'")
    s = s.replace('/* ' + OLD + ' mock-up: one player', '/* ' + V + ' mock-up: one player')
    assert s.count(OLD + ' (iPhone edition)') == 1
    s = s.replace(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
    s = s.replace('<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>',
                  '<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">10 Dec 2026</span>'
                  f'<span class="rv5-p">Mock-up: action text in {"amber" if amber else "white"}; full screen keeps its buttons in place</span></span></div></li>'
                  '<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>', 1)
    open(f'releases/GM_Early_Years_App_iPhone_v{V}.html', 'w', encoding='utf-8').write(s)
    open(f'preview/mockup-{V}.html', 'w', encoding='utf-8').write(s)
    print('written', V, 'amber' if amber else 'white')


build('5.22', True)
build('5.23', False)
