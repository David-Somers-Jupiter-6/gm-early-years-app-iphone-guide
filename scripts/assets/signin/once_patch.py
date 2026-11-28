import sys
p=sys.argv[1]; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(p,a[:70],s.count(a)); s=s.replace(a,b)
# play once, then stop on the last frame with Watch again
rep("runs++; if(runs<2){ play(0); return; }                    /* plays through twice, then stops on the last frame */\n      show(c.lines.length-1,true); ring(); overlay('Watch again',AGAIN); });",
    "runs=2;                                                      /* plays once, then stops on the last frame */\n      show(c.lines.length-1,true); ring(); overlay('Watch again',AGAIN); hint(); });")
# a gentle glow on the play button (3 pulses), and on Watch again
rep("    function lineAt(t){",
    "    function hint(){ bp.classList.remove('hint'); big.classList.remove('hint'); void bp.offsetWidth; bp.classList.add('hint'); big.classList.add('hint'); }\n"
    "    function lineAt(t){")
rep("v.addEventListener('play',function(){ ", "v.addEventListener('play',function(){ bp.classList.remove('hint'); big.classList.remove('hint'); ")
rep("@media (prefers-reduced-motion:reduce){",
    ".t-pause.hint{animation:glow 1.6s ease-in-out 3}\n.big.hint{animation:glowB 1.6s ease-in-out 3}\n"
    "@keyframes glow{0%,100%{box-shadow:0 0 0 0 rgba(0,132,61,0)}50%{box-shadow:0 0 0 8px rgba(0,132,61,.22)}}\n"
    "@keyframes glowB{0%,100%{box-shadow:0 4px 14px rgba(0,0,0,.25),0 0 0 0 rgba(255,255,255,0)}50%{box-shadow:0 4px 14px rgba(0,0,0,.25),0 0 0 8px rgba(255,255,255,.45)}}\n"
    "@media (prefers-reduced-motion:reduce){.t-pause.hint,.big.hint{animation:none}")
open(p,'w').write(s); print('ok',p)
