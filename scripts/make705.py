#!/usr/bin/env python3
"""7.05 MOCK-UP (from mock-up 7.04). Back and Next, stage 2 of `claude/PLAN_back_next_and_text_sizes.md` (the Project):
**Before you sign in** built to the rules David was shown on 29 Dec 2026 ("Back and next buttons need to be fixed ...
create a plan first"; then, 30 Dec: "Create a mock-up, show me").

The rules, inside a section (the structure map's four rules for moving between pages are not changed):
  1. Next goes to the next thing, in order. It never jumps over something you have not seen.
  2. Back goes to the last thing you saw: the line before, the question before, or the END of the part before.
  3. After Back the guide WAITS: what you went back to is shown finished; nothing types again; nothing moves on until Next.
  4. A demonstration you go back to (an example) plays once more from its start, then waits at its end.
  5. Back from a reply goes to its question, ready to answer again.
  A. Next on a question with no answer reads Skip (as How to sign in's does).

`#bys-doc` only:
  - `S.hold` = the guide is waiting after Back (the clock does not run; no countdown on Next; the bar shows Contents, not
    Pause, as on every waiting screen). `S.demo` / `S.demoT` = an example is playing again after Back and stops at
    `S.demoT`, where `S.hold` is set. `go()` clears all three, so any move forward plays as it always did.
  - `S.mem[b]` = the answer given at question block b ({o, r}), so Back onto a question shows it as you left it (its
    reply, waiting); `again()` forgets it; `replay()` forgets them all.
  - `land(s)` (beside BACK) = arrive at a stop by Back: an example from its start (rule 4), anything else finished and
    waiting (rule 3). BACK: from a reply = `again()` (rule 5); with no earlier stop in the part = the last stop of the
    part before (rule 2; it used to be that part's title card, which played the part again).
  - NEXT: a stop inside an example that is not the block showing = that example from its start (rule 1).
  - `stopsOf()` for an example = the moment its picture is finished (compare: lead + 7.15; message: lead + G.tm.end - 2.5;
    measured: the pictures stop changing at 7.7 s and 6.9 s). The message example's old stop (lead + 3.85) was from
    before 5.93 changed its timings and landed while the message was still arriving.
  - `upd()`: `html.q-skip` and the word Skip on Next while a question has no answer (the style is How to sign in's);
    `html.wait7` while `S.hold` (the typing cursor is hidden: nothing is being typed).
Going forward by waiting is not changed: every block lasts what it did (`PRES.B` is the same, checked by the test).
Writes preview/mockup-7.05.html only.   usage: python3 scripts/make705.py preview/mockup-7.04.html
check: python3 scripts/check_back_next_rules.py URL   (must fail on 7.04)"""
import json, re, sys, pathlib
OLD, V = '7.04', '7.05'
ROOT = pathlib.Path(__file__).resolve().parent.parent
out = open(sys.argv[1], encoding='utf-8').read()
m = re.search(r'(<script type="application/json" id="bys-doc">)(.*?)(</script>)', out, re.S); d = json.loads(m.group(2))
def rep(a, b, n=1):
    global d
    assert d.count(a) == n, (a[:90], d.count(a)); d = d.replace(a, b)

# ---- state
rep("var S={b:0,t:0,play:false,rel:false,ans:null,prevAns:null,tried:{},ret:9,", "var S={b:0,t:0,play:false,rel:false,ans:null,prevAns:null,tried:{},ret:9,hold:false,demo:false,demoT:0,mem:{},")
rep("S.b=nb5; S.t=t||0; S.rel=false; S.ans=null; S.tried={}; S.ret=9;", "S.b=nb5; S.t=t||0; S.rel=false; S.ans=null; S.tried={}; S.ret=9; S.hold=false; S.demo=false;   /* 7.05: any move starts fresh; BACK sets hold or demo after it */")
# ---- the answer given at each question is remembered, so Back can show the question as you left it
rep("S.ans={o:oi,r:o.r,at:0,from:null}; if(S.t<x.w) S.t=x.w; record(x.p,qi,o.r); dirty=true;", "S.ans={o:oi,r:o.r,at:0,from:null}; S.mem[S.b]={o:oi,r:o.r}; S.hold=false; if(S.t<x.w) S.t=x.w; record(x.p,qi,o.r); dirty=true;")
rep("function toResp(id){ if(!S.ans) return; var x=cur(); S.ans={o:S.ans.o,r:id,at:.42,from:S.ans.r};", "function toResp(id){ if(!S.ans) return; var x=cur(); S.mem[S.b]={o:S.ans.o,r:id}; S.ans={o:S.ans.o,r:id,at:.42,from:S.ans.r};")
rep("S.ans=null; S.ret=0; S.res[x.p][x.i]=null; dirty=true }", "delete S.mem[S.b]; S.hold=false; S.ans=null; S.ret=0; S.res[x.p][x.i]=null; dirty=true }")
rep("function replay(){ S.res=PARTS.map(function(P){return P.qs.map(function(){return null})});", "function replay(){ S.mem={}; S.res=PARTS.map(function(P){return P.qs.map(function(){return null})});")
# ---- the clock: it does not run while the guide waits; an example played again after Back stops when it is finished
rep("if(S.ans){ S.ans.at+=dt; dirty=true; if(S.play&&respOK()&&S.ans.at>=AUTO){ next(true); } }", "if(S.ans){ S.ans.at+=dt; dirty=true; if(S.play&&!S.hold&&respOK()&&S.ans.at>=AUTO){ next(true); } }")
rep("var adv=S.play||(x.k==='ag'&&S.t<x.w);", "var adv=(S.play&&!S.hold)||(x.k==='ag'&&S.t<x.w);   /* 7.05 */")
rep("if(x.d!=null&&S.t>=x.d) next(true);\n  }", "if(S.demo&&S.t>=S.demoT){ S.t=S.demoT; S.demo=false; S.hold=true; dirty=true; }   /* 7.05: played again, now it waits */\n   else if(x.d!=null&&S.t>=x.d) next(true);\n  }")
rep("function cdown(x){ if(x.k==='out') return pr(S.t,0,x.d);", "function cdown(x){ if(S.hold||S.demo) return 0;   /* 7.05: no countdown unless you are going forward */\n if(x.k==='out') return pr(S.t,0,x.d);")
# ---- the bar
rep("function upd(){ var x=cur(), w=x.k==='ti'||x.k==='pt'||x.k==='gx'||x.k==='vd'||x.k==='out';",
    "function upd(){ var x=cur(), w=(x.k==='ti'||x.k==='pt'||x.k==='gx'||x.k==='vd'||x.k==='out')&&!S.hold;   /* 7.05: a screen that waits has no Pause */\n"
    "  if(S.hold!==upd.hd){ upd.hd=S.hold; document.documentElement.classList.toggle('wait7',!!S.hold); }   /* the typing cursor goes while the guide waits */\n"
    "  var sk=x.k==='q'&&!S.ans; if(sk!==upd.sk){ upd.sk=sk; document.documentElement.classList.toggle('q-skip',sk); nn.querySelector('span').textContent=sk?'Skip':'Next'; if(sk) nn.setAttribute('aria-label','Skip this question'); else nn.removeAttribute('aria-label'); }")
# ---- the stops, Next and Back
rep("if(x.k==='gx'){ var G=P.gx; return [G.lead+(G.kind==='compare'?7.04:3.85+(G.notes.length-1)*1.4)]; }  // the example, finished",
    "if(x.k==='gx'){ var G=P.gx; return [G.lead+(G.kind==='compare'?7.15:G.tm.end-2.5)]; }  // 7.05: the example, finished (its picture has stopped changing)")
rep("function NEXT(){ var x=cur(); setPlay(true);", "function NEXT(){ var x=cur(); S.hold=false; S.demo=false; setPlay(true);")
rep("if(nx){ go(nx[0],nx[1],true); kk(); return; }\n  if(x.p<NP-1) go(bi('ti',x.p+1),0,true); else go(B.length-1,0,true); kk(); }",
    "if(nx){ if(B[nx[0]].k==='gx'&&nx[0]!==S.b) go(nx[0],0,true);   /* 7.05, rule 1: an example is always seen from its start */\n   else go(nx[0],nx[1],true); kk(); return; }\n"
    "  if(x.p<NP-1) go(bi('ti',x.p+1),0,true); else go(B.length-1,0,true); kk(); }\n"
    " /* 7.05: arrive at a stop by Back */\n"
    " function land(s){ var y=B[s[0]];\n"
    "  if(y.k==='gx'){ go(s[0],0,true); S.demo=true; S.demoT=s[1]; return; }                                  // rule 4: a demonstration plays once more, then waits\n"
    "  go(s[0],s[1],true); S.hold=true;                                                                      // rule 3: shown finished, and it waits\n"
    "  if(y.k==='q'&&S.mem[s[0]]){ var q=S.mem[s[0]]; S.ans={o:q.o,r:q.r,at:99,from:null}; }                 // a question as you left it\n"
    "  dirty=true; }")
rep("  // the moment before the one being read (while the next thing is appearing, the one just finished)\n  var st=partStops(x.p), k=-1;",
    "  if(x.k==='q'&&S.ans){ again(); kk(); return; }   /* 7.05, rule 5: from a reply to its question, ready to answer again */\n"
    "  // the moment before the one being read (while the next thing is appearing, the one just finished)\n  var st=partStops(x.p), k=-1;")
rep("if(tg>=0){ go(st[tg][0],st[tg][1],true); kk(); return; }\n  if(x.p>0){ go(bi('ti',x.p-1),0,true); kk(); }",
    "if(tg>=0){ land(st[tg]); kk(); return; }\n  if(x.p>0){ var ps=partStops(x.p-1); land(ps[ps.length-1]); kk(); }   /* 7.05, rule 2: the end of the part before, not its start */")
rep("</head>", "<style>/* 7.05: Next reads Skip while a question has no answer (How to sign in's style) */\n"
    "html[data-skin=\"pro\"].q-skip #nv #nn{background:#fff!important;color:#0E6185!important;box-shadow:inset 0 0 0 1.5px rgba(14,97,133,.45),0 2px 6px rgba(15,42,61,.10)!important}\n"
    "html[data-skin=\"pro\"].q-skip #nv #nn svg path{stroke:#0E6185!important}\nhtml.q-skip #nv #nn .nf{display:none}\n"
    "/* 7.05: while the guide waits after Back nothing is being typed, so there is no typing cursor */\nhtml.wait7 .ty i.cur::after{display:none}\n</style>\n</head>")
out = out[:m.start(2)] + json.dumps(d, ensure_ascii=False).replace('</', '<\\/') + out[m.end(2):]

# ---- the version, and its row in the revision history (the 7.04 row keeps its number)
row0 = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">7\.04</span>', out)
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">30 Dec 2026</span><span class="rv5-p">Mock-up. '
       'Before you sign in: after Back the guide waits; Back goes to the last thing you saw; an example always plays from its start; '
       'Back from a reply goes to its question; Next reads Skip on a question with no answer</span></span></div></li>')
out = out[:row0.start()] + '@@ROW@@' + out[row0.start():]
n = len(re.findall(r'(?<![\d.])7\.04(?!\d)', out)); assert n == out.count(OLD), (n, out.count(OLD))
keep = out.index('@@ROW@@'); e = out.index('</li>', keep) + 5
out = out[:keep].replace(OLD, V) + '@@ROW@@' + out[keep + 7:e] + out[e:].replace(OLD, V)
out = out.replace('@@ROW@@', ROW.replace('@@V@@', V))
assert re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out)[:4] == ['7.05', '7.04', '7.03', '6.92']
json.loads(re.search(r'<script type="application/json" id="bys-doc">(.*?)</script>', out, re.S).group(1))
(ROOT / 'preview/mockup-7.05.html').write_text(out, encoding='utf-8'); print('written', V, f'{len(out.encode())/1e6:.2f} MB')
