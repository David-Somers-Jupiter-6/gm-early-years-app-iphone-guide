"""6.10 (mock-up, from mock-up 6.09). David, 18 Dec 2026, "Yes, please" to: "Shall I give Help with NHS login's answers the
same Issue / Who can help / What to do layout? They still use numbered steps."

Help with NHS login's answers (Part 3 What to do) are set out as in 6.08's Help with the App, and as on the old NHS login
problem pages:
 - the reassuring line above the card ("This is common, and it can be fixed.", with the old "i" sign);
 - THE ISSUE (slate "i"), WHO CAN HELP (the NHS sign on NHS blue, as on the old pages: **NHS login Support team**, then
   "Only they can see or change your NHS login account."), WHAT TO DO (green tick); when there are two things to do
   (can't open your email, mobile number changed, name has changed) they are numbered 1 and 2, as on the old pages;
 - then the way forward, as before (NHS login guide links in Safari, NHS login Support, Your Health Visiting team).
Words from the old pages, in the presentations' plainer style ("can't", "hasn't"), with each issue cut to one short
line (e.g. "You can't open your NHS login email.", "Your name has changed.") so the answers with two ways forward fit
the iPhone SE.
fitAns levels for small screens: tighta, tightr (closer rows), nook (no line above the card), nosm (no small line on the
tiles), tightr2 (closer still), nowd (no "Only they can…" line), tl44 (tiles 46 px high), as needed.
Only #nhs-doc changes. Writes preview/mockup-6.10.html and releases/GM_Early_Years_App_iPhone_v6.10.html.
Trial (6.03) and live (5.63) unchanged.
usage: python3 scripts/make610.py releases/GM_Early_Years_App_iPhone_v6.09.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
HERE = ROOT / 'scripts' / 'present610'
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '6.10', '6.09'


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

# ---------- Help with NHS login: the answers as The issue / Who can help / What to do ----------
d = get('nhs-doc')
a = d.index('var W_='); b = d.index('\n', a); assert d[b - 1] == ';'
d = d[:a] + 'var W_=' + json.dumps(json.loads((HERE / 'words-nhs.json').read_text(encoding='utf-8')), ensure_ascii=False) + ';' + d[b:]

d = drep(d, """ if(P.ans){ h+='<div class="scr ansr" data-s="p'+p+'"><div class="in"><div class="cd an"><p class="an-ok">'+svg(TICK)+'<span></span></p>'+
   '<ol class="an-st"></ol><p class="an-w">'+svg(ICONS.shield)+'<span></span></p><div class="an-tl"></div></div>'+
   '</div></div>'; return; }""",
         """ if(P.ans){ h+='<div class="scr ansr" data-s="p'+p+'"><div class="in"><p class="an-ld">'+svg(INFO)+'<span></span></p><div class="cd an"><p class="an-ok">'+svg(TICK)+'<span></span></p>'+
   '<ol class="an-st"></ol><div class="an-rs"></div><p class="an-w">'+svg(ICONS.shield)+'<span></span></p><div class="an-tl"></div></div>'+
   '</div></div>'; return; }""")
d = drep(d, "var TICK='<path d=\"M6 12.5l4 4 8-9\"/>',",
         "var INFO='<path d=\"M12 2.5a9.5 9.5 0 1 0 0 19a9.5 9.5 0 1 0 0-19\"/><path d=\"M12 11v6M12 7.6v.1\"/>';   // 6.10: the old pages' sign\n"
         "var TICK='<path d=\"M6 12.5l4 4 8-9\"/>',")
d = drep(d, """ $('.an-ok span',sc).textContent=X.ok;
 $('.an-st',sc).innerHTML=X.steps.map(function(t){ return '<li>'+esc(t)+'</li>'; }).join('');
 $('.an-st',sc).classList.toggle('one',X.steps.length===1);""",
         """ var rows=!!X.issue; sc.classList.toggle('rows',rows);   // 6.10: The issue / Who can help / What to do, as on the old pages
 $('.an-ok span',sc).textContent=rows?'':X.ok; $('.an-ld span',sc).textContent=rows?X.ok:'';
 function hb(t){ return esc(t).replace(/\\[([^\\]]+)\\]/g,'<b>$1</b>'); }
 var todo=rows?(Array.isArray(X.todo)?'<ol class="an-tn">'+X.todo.map(function(t){ return '<li>'+hb(t)+'</li>'; }).join('')+'</ol>':hb(X.todo)):'';
 $('.an-rs',sc).innerHTML=rows?
  '<div class="an-r ri"><span class="an-i">'+svg(INFO)+'</span><p><span class="an-rk">The issue</span>'+hb(X.issue)+'</p></div>'+
  '<div class="an-r rw'+(X.whoI==='nhs'?' nhs':'')+'"><span class="an-i">'+(X.whoI==='nhs'?'<i class="an-nhs">NHS</i>':svg(ICONS.people))+'</span><p><span class="an-rk">Who can help</span><b>'+esc(X.who)+'</b>'+(X.whoD?'<small class="an-wd">'+esc(X.whoD)+'</small>':'')+'</p></div>'+
  '<div class="an-r rd"><span class="an-i">'+svg(TICK)+'</span><div class="an-rt"><span class="an-rk">What to do</span>'+todo+'</div></div>':'';
 $('.an-st',sc).innerHTML=rows?'':X.steps.map(function(t){ return '<li>'+esc(t)+'</li>'; }).join('');
 $('.an-st',sc).classList.toggle('one',!rows&&X.steps.length===1);""")
d = drep(d, "live.textContent='What to do. '+X.sub+'. '+X.ok+' '+X.steps.join(' ')+' '+(X.warn?X.warn+' ':'')",
            "live.textContent='What to do. '+X.sub+'. '+X.ok+' '+(rows?'The issue: '+plain(X.issue)+' Who can help: '+X.who+'. '+(X.whoD?X.whoD+' ':'')+'What to do: '+(Array.isArray(X.todo)?X.todo.map(function(t,i){ return (i+1)+'. '+plain(t); }).join(' '):plain(X.todo)):X.steps.join(' '))+' '+(X.warn?X.warn+' ':'')")
d = drep(d, "function fitAns(sc){ var avail=H-parseFloat(sc.style.top||0)-12, L=['','tighta','nosm'];",
            "function fitAns(sc){ var avail=H-parseFloat(sc.style.top||0)-12, L=['','tighta','tightr','nook','nosm','tightr2','nowd','tl44'];   // 6.10")
CSS = """
/* 6.10: answers as The issue / Who can help / What to do (the old pages' layout, as Help with the App in 6.08) */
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
.an-r.rw.nhs .an-i{background:#005EB8}
.an-nhs{font:italic 900 12.5px/1 Montserrat,Arial,sans-serif;letter-spacing:-.01em;color:#fff}
.an-r.rd .an-i{background:linear-gradient(180deg,#3FC184,#24935F)}
.an-r p,.an-rt{flex:1;min-width:0;margin:0;font-size:17px;line-height:1.3;color:#EEF3F7}
.an-r p b,.an-rt b{font-weight:700;color:#fff}
.an-r p small{display:block;margin-top:2px;font-size:15px;line-height:1.3;color:#B9C8D4}
.an-rk{display:block;margin:0 0 3px;font:800 12.5px/1.25 Montserrat,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#A9BECE}
.an-tn{margin:0;padding:0;list-style:none;counter-reset:tn}
.an-tn li{position:relative;padding-left:27px;counter-increment:tn}
.an-tn li+li{margin-top:5px}
.an-tn li::before{content:counter(tn);position:absolute;left:0;top:1px;width:20px;height:20px;border-radius:50%;background:rgba(255,255,255,.14);font:800 11.5px/20px Montserrat,sans-serif;text-align:center;color:#fff}
.ansr.rows .an-w{margin-top:-2px}
.tightr .an-rs{margin-bottom:9px}.tightr .an-r{padding:8px 2px 9px}.tightr .an-rk{margin-bottom:2px}
.nook .an-ld{display:none!important}
.tightr2 .an{padding:10px 12px 9px}.tightr2 .an-rs{margin:-4px 0 6px}.tightr2 .an-r{padding:6px 2px 7px}.tightr2 .an-rk{margin-bottom:1px}
.tightr2 .an-tn li+li{margin-top:2px}.tightr2 .an-w{margin-bottom:8px}.tightr2 .tile{min-height:50px;padding-top:3px;padding-bottom:3px}
.nowd .an-wd{display:none}
.tl44 .an-tl{gap:6px}.tl44 .tile{min-height:46px;padding-top:2px;padding-bottom:2px}.tl44 .tile .ci{width:38px;height:38px}
.scr.on.anim .an-ld{animation:fIn .25s ease both}
html[data-skin="pro"] .an-ld{color:#1B2B36}
html[data-skin="pro"] .an-ld svg{stroke:#0E6185}
html[data-skin="pro"] .an-r+.an-r{border-top-color:rgba(15,42,61,.11)}
html[data-skin="pro"] .an-r p,html[data-skin="pro"] .an-rt{color:#1B2B36}
html[data-skin="pro"] .an-r p b,html[data-skin="pro"] .an-rt b{color:#0F2A3D}
html[data-skin="pro"] .an-r p small{color:#4A5E6E}
html[data-skin="pro"] .an-rk{color:#3E5566}
html[data-skin="pro"] .an-tn li::before{background:#E3ECF2;color:#0E6185}
html[data-skin="pro"] .an-r.ri .an-i{background:linear-gradient(180deg,#5D7A8F,#3E5566)}
html[data-skin="pro"] .an-r.rw .an-i{background:linear-gradient(180deg,#D23B78,#A8174F)}
html[data-skin="pro"] .an-r.rw.nhs .an-i{background:#005EB8}
html[data-skin="pro"] .an-r.rd .an-i{background:linear-gradient(180deg,#3CAE67,#25884A)}
"""
d = drep(d, '<script>/* mock-up 5.68: the guide sets the look chosen in Settings */',
         '<style>' + CSS + '</style>\n<script>/* mock-up 5.68: the guide sets the look chosen in Settings */')
put('nhs-doc', d)

# ---------- revision history: a mock-up row above the 6.09 row ----------
a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.09</span>')
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">18 Dec 2026</span>'
       '<span class="rv5-p">Mock-up: Help with NHS login’s answers set out as on the old pages: The issue, Who can help, '
       'What to do, then the way forward</span></span></div></li>')
s = s[:a] + ROW + s[a:]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
