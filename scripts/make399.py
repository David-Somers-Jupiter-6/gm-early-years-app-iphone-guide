"""Guide 3.99 (from 3.98) – David, 28 Nov:
 - step 2 "Search for the App" clip from his recording only (modern App Store), highlight-and-hold style; the old Today screenshot
   is no longer used. Built by scripts/assets/install/v399/build_clip_search.py
 - every install clip plays through twice before the screenshot shows (Play again also plays it twice)
usage: python3 make399.py v3.98.html v3.99.html"""
import re, sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(x, y, n=1):
    global s
    assert s.count(x) == n, (x[:90], s.count(x)); s = s.replace(x, y)
rep('content="Version 3.98. A screen-by-screen', 'content="Version 3.99. A screen-by-screen')
rep('>3.98 (iPhone edition)<', '>3.99 (iPhone edition)<')
rep('<span class="cv-ver">Version 3.98</span>', '<span class="cv-ver">Version 3.99</span>')
old = re.search(r'<div class="rr"><span class="rv">3\.93</span>.*?</div>\n', s)
if old: s = s.replace(old.group(0), '')
rep('<div class="rr"><span class="rv">3.98</span>', '<div class="rr"><span class="rv">3.99</span><span class="rd">28 Nov 2026</span><p>Installing the App: clips play twice; new step 2 clip</p></div>\n<div class="rr"><span class="rv">3.98</span>')
rep("return base()+n+'.mp4?v=3.98';", "return base()+n+'.mp4?v=3.99';")
# play twice: the first end starts it again; the second end shows the screenshot
rep("shot.classList.remove('clip-done'); label(shot,'Play again');",
    "shot.classList.remove('clip-done'); label(shot,'Play again'); shot.setAttribute('data-runs','1');")
rep("v.addEventListener('ended',function(){ done(shot); });",
    "v.addEventListener('ended',function(){   /* 3.99: each clip plays through twice */\n"
    "      if(shot.getAttribute('data-runs')==='1'&&z.checked){ shot.setAttribute('data-runs','2'); try{ v.currentTime=0; }catch(x){} var p=v.play(); if(p&&p.catch) p.catch(function(){ done(shot); }); return; }\n"
    "      done(shot); });")
open(dst, 'w', encoding='utf-8').write(s); print('written', dst, len(s))
