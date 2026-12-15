"""6.08 (mock-up, from mock-up 6.07). David, 15 Dec 2026, on Help with the App, Part 3 What to do (Partner's details used):
"I prefer the older format ... split up into the issue, who can help, what to do. That works far better ... than the new
format ... they're just points ... for problems, that I think works a lot better. So can you change it to that kind of format?"

Help with the App's answers (Part 3 What to do) now read like the old problem pages:
 - the reassuring line above the card ("Your team can put this right."), with the old "i" sign;
 - one card with three labelled rows, each with its own sign: THE ISSUE (slate "i"), WHO CAN HELP (magenta people,
   the name in bold), WHAT TO DO (green tick); thin lines between them;
 - then, inside the card, the way forward: Your Health Visiting team, Find their number (as before).
No Activation Link keeps "Don't set up another App account while you wait." under What to do.
Words from the old pages (present608/words-app.json), with two issues made into real issues: "Your App account was set up
for the wrong person." and "Your Activation Link hasn't arrived." (What to do starts "Check your texts").
fitAns gains levels for small screens: tightr (closer rows), nook (no line above the card), nosm (no small line on the
tile), tightr2 (closer still, for No Activation Link on the iPhone SE in Safari).
Only #app-doc changes. Help with NHS login keeps its numbered steps (to ask David).
Writes preview/mockup-6.08.html and releases/GM_Early_Years_App_iPhone_v6.08.html. Trial (6.03) and live (5.63) unchanged.
usage: python3 scripts/make608.py releases/GM_Early_Years_App_iPhone_v6.07.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
HERE = ROOT / 'scripts' / 'present608'
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '6.08', '6.07'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


def get(i):
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); return json.loads(s[a:s.index('</script>', a)])


def put(i, h):
    global s
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); b = s.index('</script>', a)
    s = s[:a] + json.dumps(h, ensure_ascii=False).replace('</', '<\\/') + s[b:]


def drep(d, a, b, n=1):
    assert d.count(a) == n, (a[:100], d.count(a)); return d.replace(a, b)


# ---------- version ----------
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 0, k; s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
n = 0
for d_id in re.findall(r'<script type="application/json" id="([a-z]+-doc)">', s):
    d = get(d_id)
    if f' · {OLD} · ' not in d and f"'{OLD}'" not in d: continue
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d); put(d_id, d); n += 1
assert n >= 9, n

# ---------- Help with the App: the answers as The issue / Who can help / What to do ----------
d = get('app-doc')
a = d.index('var W_='); b = d.index('\n', a); assert d[b - 1] == ';'
d = d[:a] + 'var W_=' + json.dumps(json.loads((HERE / 'words-app.json').read_text(encoding='utf-8')), ensure_ascii=False) + ';' + d[b:]

# the answer screen: the reassuring line above the card, then the three rows, the warning and the way forward in the card
d = drep(d, """ if(P.ans){ h+='<div class="scr ansr" data-s="p'+p+'"><div class="in"><div class="cd an"><p class="an-ok">'+svg(TICK)+'<span></span></p>'+
   '<ol class="an-st"></ol><p class="an-w">'+svg(ICONS.shield)+'<span></span></p><div class="an-tl"></div></div>'+
   '</div></div>'; return; }""",
         """ if(P.ans){ h+='<div class="scr ansr" data-s="p'+p+'"><div class="in"><p class="an-ld">'+svg(INFO)+'<span></span></p><div class="cd an"><p class="an-ok">'+svg(TICK)+'<span></span></p>'+
   '<ol class="an-st"></ol><div class="an-rs"></div><p class="an-w">'+svg(ICONS.shield)+'<span></span></p><div class="an-tl"></div></div>'+
   '</div></div>'; return; }""")
d = drep(d, "var TICK='<path d=\"M6 12.5l4 4 8-9\"/>',",
         "var INFO='<path d=\"M12 2.5a9.5 9.5 0 1 0 0 19a9.5 9.5 0 1 0 0-19\"/><path d=\"M12 11v6M12 7.6v.1\"/>';   // 6.08: the old pages' sign\n"
         "var TICK='<path d=\"M6 12.5l4 4 8-9\"/>',")
d = drep(d, """ $('.an-ok span',sc).textContent=X.ok;
 $('.an-st',sc).innerHTML=X.steps.map(function(t){ return '<li>'+esc(t)+'</li>'; }).join('');
 $('.an-st',sc).classList.toggle('one',X.steps.length===1);""",
         """ var rows=!!X.issue; sc.classList.toggle('rows',rows);   // 6.08: The issue / Who can help / What to do, as on the old pages
 $('.an-ok span',sc).textContent=rows?'':X.ok; $('.an-ld span',sc).textContent=rows?X.ok:'';
 function hb(t){ return esc(t).replace(/\\[([^\\]]+)\\]/g,'<b>$1</b>'); }
 $('.an-rs',sc).innerHTML=rows?
  '<div class="an-r ri"><span class="an-i">'+svg(INFO)+'</span><p><span class="an-rk">The issue</span>'+hb(X.issue)+'</p></div>'+
  '<div class="an-r rw"><span class="an-i">'+svg(ICONS.people)+'</span><p><span class="an-rk">Who can help</span><b>'+esc(X.who)+'</b>'+(X.whoD?'<small>'+esc(X.whoD)+'</small>':'')+'</p></div>'+
  '<div class="an-r rd"><span class="an-i">'+svg(TICK)+'</span><p><span class="an-rk">What to do</span>'+hb(X.todo)+'</p></div>':'';
 $('.an-st',sc).innerHTML=rows?'':X.steps.map(function(t){ return '<li>'+esc(t)+'</li>'; }).join('');
 $('.an-st',sc).classList.toggle('one',!rows&&X.steps.length===1);""")
d = drep(d, "live.textContent='What to do. '+X.sub+'. '+X.ok+' '+X.steps.join(' ')+' '+(X.warn?X.warn+' ':'')",
            "live.textContent='What to do. '+X.sub+'. '+X.ok+' '+(rows?'The issue: '+plain(X.issue)+' Who can help: '+X.who+'. '+(X.whoD?X.whoD+' ':'')+'What to do: '+plain(X.todo):X.steps.join(' '))+' '+(X.warn?X.warn+' ':'')")
# small screens: closer rows first, then no line above the card, then no small line on the tile
d = drep(d, "function fitAns(sc){ var avail=H-parseFloat(sc.style.top||0)-12, L=['','tighta','nosm'];",
            "function fitAns(sc){ var avail=H-parseFloat(sc.style.top||0)-12, L=['','tighta','tightr','nook','nosm','tightr2'];   // 6.08: tightr, nook, tightr2")
CSS = """
/* 6.08: answers as The issue / Who can help / What to do (the old pages' layout) */
.an-ld{display:none;align-items:flex-start;gap:10px;margin:0 4px 12px;font-size:17px;line-height:1.3;font-weight:600;color:#EEF3F7}
.ansr.rows .an-ld{display:flex}
.an-ld svg{flex:none;width:22px;height:22px;margin-top:-1px;fill:none;stroke:var(--hl);stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
.ansr.rows .an-ok,.ansr.rows .an-st{display:none}
.an-rs{display:none}
.ansr.rows .an-rs{display:block;margin:-3px 0 12px}
.an-r{display:flex;gap:13px;align-items:flex-start;padding:11px 2px 12px}
.an-r+.an-r{border-top:1px solid rgba(255,255,255,.13)}
.an-i{flex:none;width:32px;height:32px;margin-top:1px;border-radius:10px;display:grid;place-items:center;color:#fff}
.an-i svg{width:19px;height:19px;fill:none;stroke:currentColor;stroke-width:2.3;stroke-linecap:round;stroke-linejoin:round}
.an-r.ri .an-i{background:linear-gradient(180deg,#6E8DA3,#4C687D)}
.an-r.rw .an-i{background:linear-gradient(180deg,#E25891,#B8255F)}
.an-r.rd .an-i{background:linear-gradient(180deg,#3FC184,#24935F)}
.an-r p{flex:1;min-width:0;margin:0;font-size:17px;line-height:1.3;color:#EEF3F7}
.an-r p b{font-weight:700;color:#fff}
.an-r p small{display:block;margin-top:2px;font-size:15px;line-height:1.3;color:#B9C8D4}
.an-rk{display:block;margin:0 0 3px;font:800 12.5px/1.25 Montserrat,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#A9BECE}
.ansr.rows .an-w{margin-top:-2px}
.tightr .an-rs{margin-bottom:9px}.tightr .an-r{padding:8px 2px 9px}.tightr .an-rk{margin-bottom:2px}
.nook .an-ld{display:none!important}
.tightr2 .an{padding:10px 12px 9px}.tightr2 .an-rs{margin:-4px 0 6px}.tightr2 .an-r{padding:6px 2px 7px}.tightr2 .an-rk{margin-bottom:1px}
.tightr2 .an-w{margin-bottom:8px}.tightr2 .tile{min-height:50px;padding-top:3px;padding-bottom:3px}
.scr.on.anim .an-ld{animation:fIn .25s ease both}
html[data-skin="pro"] .an-ld{color:#1B2B36}
html[data-skin="pro"] .an-ld svg{stroke:#0E6185}
html[data-skin="pro"] .an-r+.an-r{border-top-color:rgba(15,42,61,.11)}
html[data-skin="pro"] .an-r p{color:#1B2B36}
html[data-skin="pro"] .an-r p b{color:#0F2A3D}
html[data-skin="pro"] .an-r p small{color:#4A5E6E}
html[data-skin="pro"] .an-rk{color:#3E5566}
html[data-skin="pro"] .an-r.ri .an-i{background:linear-gradient(180deg,#5D7A8F,#3E5566)}
html[data-skin="pro"] .an-r.rw .an-i{background:linear-gradient(180deg,#D23B78,#A8174F)}
html[data-skin="pro"] .an-r.rd .an-i{background:linear-gradient(180deg,#3CAE67,#25884A)}
"""
d = drep(d, '<script>/* mock-up 5.68: the guide sets the look chosen in Settings */',
         '<style>' + CSS + '</style>\n<script>/* mock-up 5.68: the guide sets the look chosen in Settings */')
put('app-doc', d)

# ---------- revision history: a mock-up row above the 6.07 row ----------
a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.07</span>')
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">15 Dec 2026</span>'
       '<span class="rv5-p">Mock-up: Help with the App’s answers set out as on the old pages: The issue, Who can help, '
       'What to do, then the way forward</span></span></div></li>')
s = s[:a] + ROW + s[a:]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
