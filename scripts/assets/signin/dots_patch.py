import sys
p=sys.argv[1]; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(p,a[:70],s.count(a)); s=s.replace(a,b)
# 1. icon exactly in the centre of the ring
rep(".t-pause .ring{", ".t-pause .ic{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}\n.t-pause .ic svg{display:block}\n.t-pause .ring{")
# 2. a short hint under the controls
rep(".dots{display:flex;", ".dhint{flex:none;margin:-4px 0 0;text-align:center;font-size:13px;line-height:1.2;color:var(--sub)}\n.dots{display:flex;")
rep("<button class=\"tool t-full\" type=\"button\" aria-label=\"Show the clip bigger\">'+FULL+'</button></div></div>'+",
    "<button class=\"tool t-full\" type=\"button\" aria-label=\"Show the clip bigger\">'+FULL+'</button></div><p class=\"dhint\">Play shows the whole step. Tap a number to watch just that part.</p></div>'+")
rep(".screen.full .ctl .dots{visibility:hidden}", ".screen.full .ctl .dots,.screen.full .dhint{visibility:hidden}")
rep("@media (max-height:600px){", "@media (max-height:600px){.dhint{font-size:12px}")
# labels
rep("'<button class=\"dot\" type=\"button\" data-i=\"'+i+'\" aria-label=\"Show action '+(i+1)+': '+c.lines[i]+'\">'",
    "'<button class=\"dot\" type=\"button\" data-i=\"'+i+'\" aria-label=\"Play just part '+(i+1)+': '+c.lines[i]+'\">'")
# 3. a number plays just its own action, then stops there
rep("var pr=bp.querySelector('.pr'), C=135.1, raf=0;", "var pr=bp.querySelector('.pr'), C=135.1, raf=0, stopAt=0;")
rep("    function loop(){ ring(); if(!v.paused&&!v.ended) raf=requestAnimationFrame(loop); }",
    "    function loop(){ if(stopAt&&v.currentTime>=stopAt-0.06){ var e=stopAt; stopAt=0; v.pause(); try{ v.currentTime=e-0.05; }catch(x){} ring(); hint(); return; }\n"
    "      ring(); if(!v.paused&&!v.ended) raf=requestAnimationFrame(loop); }")
rep("for(var k2=0;k2<c.cues.length;k2++) if(c.cues[k2][2]===i){ runs=1; play(c.cues[k2][0]+0.01); break; } }); });",
    "for(var k2=0;k2<c.cues.length;k2++) if(c.cues[k2][2]===i){ runs=1; var last=k2<c.cues.length-1;\n"
    "        stopAt=last?c.cues[k2][1]:0; play(c.cues[k2][0]+0.01); break; } }); });")
# Play (button, tap on the clip, Watch again) carries on normally and cancels a single-part stop
rep("bp.addEventListener('click',function(e){ e.stopPropagation(); ", "bp.addEventListener('click',function(e){ e.stopPropagation(); stopAt=0; ")
rep("big.addEventListener('click',function(e){ e.stopPropagation(); ", "big.addEventListener('click',function(e){ e.stopPropagation(); stopAt=0; ")
rep("s._enter=function(){ runs=0;", "s._enter=function(){ stopAt=0; runs=0;")
open(p,'w').write(s); print('ok',p)
