"""5.97 (mock-up, from 5.96): the Welcome teaches the buttons properly. David, 14 Dec 2026: "Can you have a look at the welcome
page? Make it a lot more professional ... it goes through the controls, but it doesn't do it very well. Since it's really
important to get that information over and it's clear, easy to understand ... see if you can make it a lot better."
Review (5.96, both looks): the buttons were the third point of "Welcome", squeezed into one sentence with three small symbols
inside the words ("Tap (pause) to pause, (back) to go back or (next) to go on"); the bar's buttons lit up for a moment each, as
the symbols were typed, so the lesson was over before it had been read; the labels sat over the part's name; Contents (top
right) was never explained.
Now the Welcome has three parts: 1 Welcome (two points), 2 Using this guide (new), 3 A handy tip. Using this guide takes one
button at a time, each with its own line, typed as every point is: "Tap Pause to stop and read. Tap it again to carry on." /
"Tap Back to go back a step." / "Tap Next when you're ready to go on." / "Tap Contents to see every part of the guide." While a
line is read (about 0.4 s a word, as everywhere), that button is ringed in yellow with its name above it (Contents: below it)
and the other buttons step back. At the end all four names show together while Next counts down. Next and Back still go line
by line; Pause pauses it. The page How this guide works opens at Using this guide.
Writes preview/mockup-5.97.html and releases/GM_Early_Years_App_iPhone_v5.97.html. Trial (5.95) and live (5.63) stay.
usage: python3 scripts/make597.py releases/GM_Early_Years_App_iPhone_v5.96.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
HERE = ROOT / 'scripts' / 'present597'
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.97', '5.96'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


def get(i):
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); return json.loads(s[a:s.index('</script>', a)])


def put(i, h):
    global s
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); b = s.index('</script>', a)
    s = s[:a] + json.dumps(h, ensure_ascii=False).replace('</', '<\\/') + s[b:]


rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k; s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
for d_id in re.findall(r'<script type="application/json" id="([a-z0-9]+-doc)">', s):
    d = get(d_id)
    if d.count(f' · {OLD} · ') == 1:
        d = d.replace(f' · {OLD} · ', f' · {V} · ')
        d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d); put(d_id, d)

d = get('wel-doc')


def drep(a, b, n=1):
    global d
    assert d.count(a) == n, ('wel', a[:90], d.count(a)); d = d.replace(a, b)


a = d.index('var W_='); b = d.index('\n', a); assert d[b - 1] == ';'
d = d[:a] + 'var W_=' + json.dumps(json.loads((HERE / 'words-welcome.json').read_text(encoding='utf-8')), ensure_ascii=False) + ';' + d[b:]
# the buttons' own signs, drawn line by line as every icon is
drep(" ctl:'<path", " bpause:'<path d=\"M9.5 7v10\"/><path d=\"M14.5 7v10\"/>',\n bback:'<path d=\"M18.5 12H6\"/><path d=\"M11 6.5 5.5 12l5.5 5.5\"/>',\n"
     " bnext:'<path d=\"M5.5 12H18\"/><path d=\"M13 6.5l5.5 5.5-5.5 5.5\"/>',\n bmenu:'<path d=\"M5 7h14\"/><path d=\"M5 12h14\"/><path d=\"M5 17h14\"/>',\n ctl:'<path")
TOUR = r"""/* ===================== 5.97: Using this guide: the button being explained is ringed, with its name; the others step back ===================== */
var TOUR={k:-3,tags:[]};
function tourOff(){ if(TOUR.k===-3) return; TOUR.k=-3; var R=D.documentElement; R.classList.remove('touring','tour-all');
 $$('.spot').forEach(function(e){ e.classList.remove('spot'); }); TOUR.tags.forEach(function(t){ t.classList.remove('on'); }); }
function tourTag(i,txt){ var t=TOUR.tags[i]; if(!t){ t=D.createElement('div'); t.className='tourtag'; t.setAttribute('aria-hidden','true'); $('#app').appendChild(t); TOUR.tags[i]=t; } t.textContent=txt; return t; }
function tourPlace(t,el){ var r=el.getBoundingClientRect(), w=t.offsetWidth, h=t.offsetHeight, top=el.id==='bx', l;
 t.classList.toggle('dn',top); t.classList.toggle('up',!top);
 if(top){ l=Math.max(8,r.right-w); t.style.top=(r.bottom+10)+'px'; }
 else { l=Math.max(8,Math.min(innerWidth-w-8,r.left+r.width/2-w/2)); t.style.top=(r.top-h-12)+'px'; }
 t.style.left=l+'px'; t.style.setProperty('--ax',(r.left+r.width/2-l)+'px'); }
function tourSpot(T,k){   // k: the button being explained; -1: all four (the end of the part); -3: none yet
 if(k===-3){ tourOff(); return; } if(TOUR.k===k) return; TOUR.k=k;
 var R=D.documentElement; R.classList.add('touring'); R.classList.toggle('tour-all',k===-1);
 T.ids.forEach(function(id,i){ var el=D.getElementById(id); if(!el) return; var on=k===-1||i===k; el.classList.toggle('spot',i===k);
  var t=tourTag(i,T.tags[i]); tourPlace(t,el); t.classList.toggle('on',on); }); }
window.addEventListener('resize',function(){ if(TOUR.k===-3) return; var T=null; W_.parts.forEach(function(x){ if(x.tour) T=x.tour; });
 if(T) T.ids.forEach(function(id,i){ var el=D.getElementById(id); if(el&&TOUR.tags[i]) tourPlace(TOUR.tags[i],el); }); });
"""
drep("function ppStop(){ if(!pp) return;", TOUR + "function ppStop(){ tourOff(); if(!pp) return;")
drep("  var act=null; rows.forEach(function(r){ if(lt>=r.t0-.2) act=r; });",
     "  var act=null; rows.forEach(function(r){ if(lt>=r.t0-.2) act=r; });\n"
     "  if(W_.parts[p].tour) tourSpot(W_.parts[p].tour, lt>=end?-1:act?rows.indexOf(act):-3);   // 5.97")
# How this guide works opens at Using this guide
drep("var FROM=window.name==='how'?ASK:0;", "var HOWP=ASK; W_.parts.forEach(function(x,i){ if(x.tour) HOWP=i; });   // 5.97: How this guide works opens at Using this guide\nvar FROM=window.name==='how'?HOWP:0;")
drep("  FROM=m.ctx==='how'?ASK:0;", "  FROM=m.ctx==='how'?HOWP:0;")
# the last button (Contents) gets its reading time on its own too, as the others do, before all four names show together
drep("end=last.he+.4,", "end=last.he+(W_.parts[p].tour?last.hold:.4),")
drep('var HEADS=[', 'var HEADS=["Using this guide", ')
drep('<script>/* mock-up 5.68: the guide sets the look chosen in Settings */', '<style>\n' + (HERE / 'tour.css').read_text(encoding='utf-8') + '</style>\n<script>/* mock-up 5.68: the guide sets the look chosen in Settings */')
put('wel-doc', d)

m = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.96</span>', s); assert m
s = s[:m.start()] + (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">14 Dec 2026</span>'
    '<span class="rv5-p">Mock-up: the Welcome has a part of its own for the buttons, Using this guide: one button at a time, '
    'with its own line, the button itself ringed and named while the line is read, then all four named together</span></span></div></li>') + s[m.start():]
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
