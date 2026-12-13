"""Mock-up 5.77: from mock-up 5.76. David, 13 Dec 2026: "when you've started a section, back and next take you to the next
section rather than the next important point ... I want next to actually go to that bit where it's just highlighted ... what we're
really doing is removing the animation and getting to the important bits of information ... with the handy tip, it's where
you've highlighted everything ... and then you see the timer on the next button ... if you start a section, it should go to the
start of a section. It shouldn't go to where it picks off."

In the seven presentations built from the shared designs (the welcome, Troubleshooting, Support Contacts, Help with NHS login,
Check your NHS login, GM Early Years App Support, Who can help):
 - Next on a part's points goes to the next important point: the point fully typed with its key words highlighted (the one
   before dims, as when it plays). After the last point, Next shows every point highlighted together, where the countdown on
   Next starts. Only then does Next go to the next part.
 - Next during a part's title card goes straight to the first point, fully typed and highlighted.
 - Back goes to the previous important point the same way. Before the first point, Back goes to the start of the part before
   (its title card, then its points from the beginning), never to where it was left. On the first part, Back goes to the page
   you came from, as before.
 - Pause still stops everything at any moment; after Next or Back the presentation carries on playing from that point.
 - Questions and answers are unchanged: Next on a question still goes with the card marked Start here or to the next page.
Every presentation is changed in place; scripts/present577 = present576 with the same change, for later builds.
Writes preview/mockup-5.77.html and releases/GM_Early_Years_App_iPhone_v5.77.html.
usage: python3 scripts/make577.py releases/GM_Early_Years_App_iPhone_v5.76.html"""
import json, re, sys, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.77', '5.76'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.76</span>.*?</li>', s).group(0)
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: Next and Back go from one important point to the next; a part always starts from its beginning') + old_row)


def get(doc_id):
    tag = f'<script type="application/json" id="{doc_id}">'
    a = s.index(tag) + len(tag); b = s.index('</script>', a)
    return json.loads(s[a:b])


def put(doc_id, html):
    global s
    tag = f'<script type="application/json" id="{doc_id}">'
    a = s.index(tag) + len(tag); b = s.index('</script>', a)
    s = s[:a] + json.dumps(html, ensure_ascii=False).replace('</', '<\\/') + s[b:]


def change(doc_id, reps):
    d = get(doc_id)
    for a, b in reps:
        assert d.count(a) == 1, (doc_id, a[:90], d.count(a)); d = d.replace(a, b)
    put(doc_id, d)


# ---------------- the shared design (six presentations) ----------------
CHOOSE = [
    ("var pp=null, RING=4, tip=null, tipT=null;", "var pp=null, RING=4, tip=null, tipT=null, JUMP=false;   // JUMP (5.77): Next during a title card goes to the first point"),
    (" if(mode==='back'||RM){ me.lt=rA; drawP(rA); if(mode==='back') setPlay(false); }      // going back to it: every point, and Carry on, waiting\n"
     " else { scr.classList.remove('ready'); drawP(0); }\n",
     " if(mode==='back'||RM){ me.lt=rA; drawP(rA); if(mode==='back') setPlay(false); }      // going back to it: every point, and Carry on, waiting\n"
     " else { scr.classList.remove('ready'); drawP(0); }\n"
     " if(JUMP){ JUMP=false; if(mode!=='back'&&!RM){ me.lt=rows[0].he; drawP(me.lt); } }\n"),
    ("function ptsNext(){ var me=pp; if(!me) return; var nx=null; me.rows.some(function(r){ if(r.t0-.4>me.lt+.05){ nx=r; return true; } });\n"
     " if(nx) me.seek(nx.t0-.4); else if(me.lt<me.end) me.seek(me.end); else carry(); }\n"
     "function ptsPrev(){ var me=pp; if(!me) return; var k=me.lt>=me.end?me.rows.length-1:me.at()-1;\n"
     " if(k<0&&me.p>0&&me.lt<me.rows[0].t0+.4){ endOf(me.p-1); return; }\n"
     " me.seek(k<0?0:me.rows[k].t0-.4); }\n",
     "/* from 5.77: Next and Back go from one important point to the next. The stops are each point fully typed with its key words\n"
     "   highlighted, then every point highlighted together (where the countdown on Next starts); after that, the next part.\n"
     "   Before the first stop, Back goes to the start of the part before (or the page you came from). */\n"
     "function stops(me){ return me.rows.map(function(r){ return r.he; }).concat([me.rA]); }\n"
     "function ptsNext(){ var me=pp; if(!me) return; var nx=null; stops(me).some(function(x){ if(x>me.lt+.05){ nx=x; return true; } });\n"
     " if(nx!=null) me.seek(nx); else carry(); }\n"
     "/* Back: the point before the one being read (while the next one is appearing, the one just finished) */\n"
     "function ptsPrev(){ var me=pp; if(!me) return; var st=stops(me), n=me.rows.length, k=-1;\n"
     " st.forEach(function(x,i){ if(x<=me.lt+.05) k=i; });\n"
     " var until=k<0?0:k<n-1?me.rows[k+1].t0-.4:k===n-1?me.end:1e9, tg=k<0?-1:(me.lt<until?k-1:k);\n"
     " if(tg>=0){ me.seek(st[tg]); return; }\n"
     " if(me.p>0) startPart(me.p-1); else if(EMBED) tell({act:'back'}); }\n"),
    (" if(tc){ var p=tc.p; if(p>0) endOf(p-1); else if(EMBED) tell({act:'back'}); return; }\n",
     " if(tc){ var p=tc.p; if(p>0) startPart(p-1); else if(EMBED) tell({act:'back'}); return; }   // 5.77: the part before, from its start\n"),
    (" if(cur>0){ endOf(cur-1); return; }\n if(EMBED) tell({act:'back'}); });",
     " if(pp){ ptsPrev(); return; }                       // 5.77: the point before\n"
     " if(cur>0){ startPart(cur-1); return; }             // 5.77: the part before, from its start\n"
     " if(EMBED) tell({act:'back'}); });"),
    (" if(tc){ tcSkip(); return; }\n if(answering()){ finish(); return; }\n if(!asking()){ carry(); return; }",
     " if(tc){ var X0=W_.parts[tc.p]; JUMP=!!(X0.pts&&X0.pts.length&&!X0.ask&&!X0.ans&&!X0.qs); tcSkip(); return; }   // 5.77: to the first point\n"
     " if(answering()){ finish(); return; }\n"
     " if(pp){ ptsNext(); return; }                       // 5.77: the next important point\n"
     " if(!asking()){ carry(); return; }"),
]
TEAM = [
    ("var pp=null, RING=4;", "var pp=null, RING=4, JUMP=false;   // JUMP (5.77): Next during the title card goes to the first point"),
    (" if(mode==='back'||RM){ me.lt=rA; draw(rA); if(mode==='back') setPlay(false); }      // going back to it: every point, and Carry on, waiting\n"
     " else { scr.classList.remove('ready'); draw(0); }\n",
     " if(mode==='back'||RM){ me.lt=rA; draw(rA); if(mode==='back') setPlay(false); }      // going back to it: every point, and Carry on, waiting\n"
     " else { scr.classList.remove('ready'); draw(0); }\n"
     " if(JUMP){ JUMP=false; if(mode!=='back'&&!RM){ me.lt=rows[0].he; draw(me.lt); } }\n"),
    ("function ptsNext(){ var me=pp; if(!me) return; var nx=null; me.rows.some(function(r){ if(r.t0-.4>me.lt+.05){ nx=r; return true; } });\n"
     " if(nx) me.seek(nx.t0-.4); else if(me.lt<me.end) me.seek(me.end); else toArea(); }\n"
     "function ptsPrev(){ var me=pp; if(!me) return; var k=me.lt>=me.end?me.rows.length-1:me.at()-1; me.seek(k<0?0:me.rows[k].t0-.4); }\n",
     "/* from 5.77: Next and Back go from one important point to the next (each point typed and highlighted, then all of them) */\n"
     "function stops(me){ return me.rows.map(function(r){ return r.he; }).concat([me.rA]); }\n"
     "function ptsNext(){ var me=pp; if(!me) return; var nx=null; stops(me).some(function(x){ if(x>me.lt+.05){ nx=x; return true; } });\n"
     " if(nx!=null) me.seek(nx); else toArea(); }\n"
     "function ptsPrev(){ var me=pp; if(!me) return; var st=stops(me), n=me.rows.length, k=-1;   // the point before the one being read\n"
     " st.forEach(function(x,i){ if(x<=me.lt+.05) k=i; });\n"
     " var until=k<0?0:k<n-1?me.rows[k+1].t0-.4:k===n-1?me.end:1e9, tg=k<0?-1:(me.lt<until?k-1:k);\n"
     " if(tg>=0) me.seek(st[tg]); else if(EMBED) tell({act:'leave'}); }\n"
     "function startOf(p){ setPlay(true); if(p<=0){ tyStop(); ppStop(); titleCard(0,function(){ show('pts',1); }); } else endOf(p); }   // 5.77: a part from its start\n"),
    ("nb.addEventListener('click',function(){ var w=where(); setPlay(true); if(w.p>0) endOf(w.p-1); else if(EMBED) tell({act:'leave'}); });   // from 5.69: on the first screen, the page before",
     "nb.addEventListener('click',function(){ var w=where(); setPlay(true);   // 5.77: the point before; before the first point, the part before from its start\n"
     " if(w.k==='pts'){ ptsPrev(); return; }\n"
     " if(w.p>0) startOf(w.p-1); else if(EMBED) tell({act:'leave'}); });"),
    (" if(w.k==='title') tcSkip(); else if(w.k==='pts') toArea(); else if(w.k==='q'&&canPart(w.p+1)) goPart(w.p+1); else finish(); });",
     " if(w.k==='title'){ if(w.p===0) JUMP=true; tcSkip(); } else if(w.k==='pts') ptsNext(); else if(w.k==='q'&&canPart(w.p+1)) goPart(w.p+1); else finish(); });   // 5.77: point by point"),
]
for doc_id in ('wel-doc', 'tsh-doc', 'sup-doc', 'nhs-doc', 'chk-doc', 'gmd-doc'):
    change(doc_id, CHOOSE)
change('hvt-doc', TEAM)

# the seven carry the guide's version in their own title and VERSION
for doc_id in ('wel-doc', 'tsh-doc', 'sup-doc', 'nhs-doc', 'chk-doc', 'gmd-doc', 'hvt-doc'):
    d = get(doc_id); assert d.count(f' · {OLD} · ') == 1 and d.count(f"'{OLD}'") >= 1, doc_id
    d = d.replace(f' · {OLD} · ', f' · {V} · '); d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d); put(doc_id, d)

# the designs, for later builds
P7 = ROOT / 'scripts' / 'present577'
if P7.exists(): shutil.rmtree(P7)
shutil.copytree(ROOT / 'scripts' / 'present576', P7)
for name, reps in (('choose.html', CHOOSE), ('team.html', TEAM)):
    f = P7 / name; x = f.read_text(encoding='utf-8')
    for a2, b2 in reps:
        assert x.count(a2) == 1, (name, a2[:60]); x = x.replace(a2, b2)
    f.write_text(x, encoding='utf-8')

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
