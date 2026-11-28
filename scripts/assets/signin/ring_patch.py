import sys
p=sys.argv[1]; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(p,a[:70],s.count(a)); s=s.replace(a,b)
# CSS: the pause button carries a progress ring for the current action
rep(".tool{flex:none;width:40px;height:40px;border-radius:50%;border:1.5px solid var(--line);",
    ".t-pause{position:relative;width:48px!important;height:48px!important;border:0!important;background:#fff!important}\n"
    ".t-pause .ring{position:absolute;inset:0;width:48px;height:48px;transform:rotate(-90deg);pointer-events:none}\n"
    ".t-pause .ring .tr{fill:none;stroke:var(--line);stroke-width:3}\n"
    ".t-pause .ring .pr{fill:none;stroke:var(--ok);stroke-width:3.5;stroke-linecap:round}\n"
    ".tool{flex:none;width:40px;height:40px;border-radius:50%;border:1.5px solid var(--line);")
rep("<button class=\"tool t-pause\" type=\"button\" aria-label=\"Pause\">'+PAUSE+'</button>",
    "<button class=\"tool t-pause\" type=\"button\" aria-label=\"Pause\"><svg class=\"ring\" viewBox=\"0 0 48 48\" aria-hidden=\"true\"><circle class=\"tr\" cx=\"24\" cy=\"24\" r=\"21.5\"/><circle class=\"pr\" cx=\"24\" cy=\"24\" r=\"21.5\" stroke-dasharray=\"135.1\" stroke-dashoffset=\"135.1\"/></svg><span class=\"ic\">'+PAUSE+'</span></button>")
# the icon now lives in .ic (the ring must stay)
s=s.replace("bp.innerHTML=PAUSE;","bp.querySelector('.ic').innerHTML=PAUSE;").replace("bp.innerHTML=PLAY;","bp.querySelector('.ic').innerHTML=PLAY;")
assert "bp.innerHTML" not in s
# ring progress: fills from 12 o'clock over each action, restarts at the next one
rep("    function lineAt(t){",
    "    var pr=bp.querySelector('.pr'), C=135.1, raf=0;\n"
    "    function ring(){ var t=v.currentTime, f=0;\n"
    "      if(cap.classList.contains('done')) f=1; else for(var q=0;q<c.cues.length;q++){ var a=c.cues[q][0], b=c.cues[q][1]; if(t>=a-0.01&&t<b){ f=(t-a)/Math.max(0.1,b-a); break; } }\n"
    "      pr.setAttribute('stroke-dashoffset',(C*(1-Math.min(1,Math.max(0,f)))).toFixed(2)); }\n"
    "    function loop(){ ring(); if(!v.paused&&!v.ended) raf=requestAnimationFrame(loop); }\n"
    "    v.addEventListener('playing',function(){ cancelAnimationFrame(raf); loop(); });\n"
    "    v.addEventListener('seeked',ring); v.addEventListener('pause',ring);\n"
    "    function lineAt(t){")
rep("show(c.lines.length-1,true); overlay('Watch again',AGAIN); });","show(c.lines.length-1,true); ring(); overlay('Watch again',AGAIN); });")
open(p,'w').write(s); print('ok',p)
