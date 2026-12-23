#!/usr/bin/env python3
"""Mock-up from the trial before it. Back and Next lead where you would expect (David: "rather than just going in to
predefined pages"). Found by walking every route in the trial with scripts/check_back_next.py.

What was wrong
A. Back out of a presentation was recorded as a step forward (`location.hash=`), so the next Back took you into it again:
   Troubleshooting > Troubleshooter > How to sign in > Back > Back > Back = the Troubleshooter again; Find your team and
   How to sign in swapped for ever; so did Getting set up and Install the App, and NHS login problems and Check your NHS
   login (also when reached from a troubleshooter step, so there was no way back to the step).
B. Back on How to sign in's first screen went to a remembered page (`S3FROM`), which a tap on Contents never updated:
   Contents > How to sign in > Back = Find your team.
C. The end of How to sign in always went to the cover: also at the end of a troubleshooter run, and whatever page it was
   opened from.
D. A troubleshooter run with a step answered No: the large Get help and Next went to the Troubleshooting menu (whose
   first row is the troubleshooter just done).
E. The Troubleshooter page with everything done: Next started Before you sign in again.

What it does now
- The guide's own trail of pages decides (`window.gmBack(fallback)`, `gmBackTo(id)`, `gmFrom()` beside `goBack()`):
  How to sign in, Check your NHS login and How to install the App leave by stepping back along it; the chooser pages
  (Troubleshooter, the support pages) go back TO the page they were opened from.
- `#hsi-doc` end: the way forward sends `{act:'fin',ts}`. The guide: a troubleshooter run = the Troubleshooter page (its
  Done tick shows); a run-through opened from Contents, Search or the Welcome's How can we help? = back there; otherwise
  the cover, as before. With a step answered No, the large Get help and Next open that step's What happened? list.
- `#sig-doc` with everything done: Next reads Finish and goes to the cover.

Check: scripts/check_back_next.py URL   (must fail on the trial before)
Writes preview/mockup-V.html and releases/GM_Early_Years_App_iPhone_vV.html. The trial and live are untouched.
usage: python3 scripts/make680.py releases/GM_Early_Years_App_iPhone_v6.79.html"""
import json, re, sys
OLD, V = '6.79', '6.80'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:110], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)
out = src

# ---------------------------------------------------------------------------------------------------------------------
# 1. the guide: its trail of pages can be used by the presentations' own Back
# ---------------------------------------------------------------------------------------------------------------------
out = rep(out, """    var s=screenFor(fallbackId); if(s){ trail=[s.id]; show(s); }
  }
""", """    var s=screenFor(fallbackId); if(s){ trail=[s.id]; show(s); }
  }
  /* Back from inside a presentation uses the same trail as the pages' own Back: one step back; back TO a page you came
     through; the page you came from */
  window.gmBack=function(fallbackId){ goBack(fallbackId); };
  window.gmBackTo=function(id){ var j=trail.length>1?trail.lastIndexOf(id,trail.length-2):-1; if(j<0||!byId[id]) return false; trail=trail.slice(0,j+1); show(byId[id]); return true; };
  window.gmFrom=function(){ return trail.length>1?trail[trail.length-2]:''; };
""")

# How to sign in: Back on its first screen; its end
out = rep(out, "    else if(m.act==='close'){ close(); if(location.hash==='#s3') location.hash='#'+S3FROM; }",
          "    else if(m.act==='close'){ close(); if(location.hash==='#s3') gmBack(S3FROM); }   /* one step back along the guide's trail: the page you really came from */\n"
          "    else if(m.act==='fin'){ close(); fin(m.ts); }")
out = rep(out, "  var S3FROM='hv'; window.addEventListener('hashchange',function(e){",
          """  /* The end of How to sign in. A troubleshooter run: the Troubleshooter page, where its tick shows. A run-through opened
     from a page of choices (Contents, Search, the Welcome's How can we help?): back there. Otherwise the cover. */
  function fin(ts){ if(ts){ if(!gmBackTo('signin')) location.hash='#signin'; return; }
    if(/^(contents|search|intro|how)$/.test(gmFrom())) gmBack('cover'); else location.hash='#cover'; }
  var S3FROM='hv'; window.addEventListener('hashchange',function(e){""")

# Check your NHS login and How to install the App: Back on the first screen
out = rep(out, "  else if(m.act==='close'){ close(); location.hash='#'+(from&&from!=='step-a'&&d.getElementById(from)?from:'s4-nhs'); }",
          "  else if(m.act==='close'){ close(); gmBack(from&&from!=='step-a'&&d.getElementById(from)?from:'s4-nhs'); }   /* one step back along the guide's trail */")
out = rep(out, "  else if(m.act==='close'){ close(); location.hash='#'+(from&&from!=='inst'&&d.getElementById(from)?from:'s4-set'); }",
          "  else if(m.act==='close'){ close(); gmBack(from&&from!=='inst'&&d.getElementById(from)?from:'s4-set'); }   /* one step back along the guide's trail */")

# the chooser pages: Back (and Done that means back) go back TO the page they were opened from
out = rep(out, "      else if(m.act==='done'){ if(o.done==='back'){ if(origin&&origin!==o.sec&&d.getElementById(origin)) location.hash='#'+origin; else leaveBy('.bnav .nav-back'); }",
          "      else if(m.act==='done'){ if(o.done==='back'){ if(origin&&origin!==o.sec&&d.getElementById(origin)){ if(!gmBackTo(origin)) location.hash='#'+origin; } else leaveBy('.bnav .nav-back'); }")
out = rep(out, "      else if(m.act==='back'){ if(origin&&origin!==o.sec&&d.getElementById(origin)) location.hash='#'+origin; else leaveBy('.bnav .nav-back'); }",
          "      else if(m.act==='back'){ if(origin&&origin!==o.sec&&d.getElementById(origin)){ if(!gmBackTo(origin)) location.hash='#'+origin; } else leaveBy('.bnav .nav-back'); }")
# the Troubleshooter page with everything done: Next (it reads Finish) = the cover
out = rep(out, "label:'Sign-in troubleshooter',go:['bys','s3'],next:'bys'});", "label:'Sign-in troubleshooter',go:['bys','s3'],next:'cover'});")

# ---------------------------------------------------------------------------------------------------------------------
# 2. How to sign in: its end
# ---------------------------------------------------------------------------------------------------------------------
h = get(out, 'hsi-doc')
h = rep(h, "  var m=/^index\\.html#(.+)$/.exec(a.getAttribute('href')||''); if(!m) return;\n  e.preventDefault(); e.stopPropagation(); setPlay(false); tell({act:'go',id:m[1]}); },true);",
        "  if(a.classList.contains('sign')&&a.closest('.ag-e')){ e.preventDefault(); e.stopPropagation();   /* the end's way forward */\n"
        "   if(TS&&overall()==='issue'){ for(var q7=0;q7<NP;q7++){ if(partStatus(q7).st==='issue'){ tsAsk(q7,true); return; } } }   /* a step answered No: its list of choices */\n"
        "   setPlay(false); tell({act:'fin',ts:TS?1:0}); return; }   /* the guide knows where you came from */\n"
        "  var m=/^index\\.html#(.+)$/.exec(a.getAttribute('href')||''); if(!m) return;\n  e.preventDefault(); e.stopPropagation(); setPlay(false); tell({act:'go',id:m[1]}); },true);")
out = put(out, 'hsi-doc', h)

# ---------------------------------------------------------------------------------------------------------------------
# 3. the Troubleshooter page with everything done: Next reads Finish
# ---------------------------------------------------------------------------------------------------------------------
g = get(out, 'sig-doc')
g = rep(g, "nn.classList.toggle('dn',an); $('span',nn).textContent=an?'Done':'Next';",
        "nn.classList.toggle('dn',an); $('span',nn).textContent=an?'Done':(p>=0&&W_.parts[p].road&&RD.nx<0?'Finish':'Next');")
g = rep(g, " RD.nx=signed?-1:s1?1:0;\n", " RD.nx=signed?-1:s1?1:0; try{ $('span',nn).textContent=signed?'Finish':'Next'; }catch(e){}\n")
out = put(out, 'sig-doc', g)

# ---------------------------------------------------------------------------------------------------------------------
# the version, and its row in the revision history
# ---------------------------------------------------------------------------------------------------------------------
rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[:2] == ['6.79', '6.62'], rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">6·79</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">23 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6·79): Back and Next lead where you would expect. Back out of How to sign in, Check your NHS login '
       'or Install the App no longer brings you into it again on the next Back. The end of a troubleshooter run goes to the '
       'Troubleshooter page; with a step answered No, Get help opens that step’s choices</span></span></div></li>')
out = out[:a] + ROW + out[a:]
n = out.count(OLD); out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace('6·79', OLD)
for o in ('preview/mockup-%s.html' % V, 'releases/GM_Early_Years_App_iPhone_v%s.html' % V):
    open(o, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
