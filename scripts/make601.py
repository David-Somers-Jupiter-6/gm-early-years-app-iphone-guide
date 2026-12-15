"""6.01 (mock-up, from mock-up 6.00). David, 15 Dec 2026, on the team's card: the important information about the team first
(the team's name, then the number, then the address), make it clear that you tap the number to call and tap the address to
see it in Maps ("maybe a little map icon"), give Maps more impact ("a really cool feature, not just something tagged along
the bottom"); then what they can do for you as bullet points (a new Activation Link, the email address, the mobile number);
then "when you're ready, tap Next". "Some kind of flow ... clear, professional and calm" for people who are frustrated
because they have not been able to sign in.

The card, top to bottom (the order you read it in, and the order it appears in):
 1. the team's name;
 2. the phone tile: "TAP TO CALL" above the number and the hours (the small arrow stays on the right);
 3. the Maps tile: a small drawn map with a pin across the top (the pin drops in, then a soft pulse), then a map sign,
    "TAP TO OPEN IN MAPS" above the address, and the arrow;
 4. under the card: "They can:" and three ticks: Send you a new Activation Link / Change the email address in your account /
    Change the mobile number in your account;
 5. above the buttons (from the start): "When you're ready, tap Next to sign in.", and Next's yellow ring (now 2.2 s after the
    card appears, once everything above has appeared).
The line above the number (5.99) has gone: the tiles now say what tapping them does. From Support Contacts the card is the same
apart from "Say you need help signing in to the GM Early Years App." under the phone tile, and Done.
On smaller iPhones, if the card does not fit: tighter spacing, a lower map, the team's short name, no arrows, no box round
the card, a small square map beside the address in place of the wide one, then 16 px address and ticks. The words are never left out.

Writes preview/mockup-6.01.html and releases/GM_Early_Years_App_iPhone_v6.01.html. Trial (5.98) and live (5.63) unchanged.
usage: python3 scripts/make601.py releases/GM_Early_Years_App_iPhone_v6.00.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '6.01', '6.00'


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

# a small drawn map: land, a park, water, roads, a few buildings, and a pin in the middle (it stays in view however the
# picture is cropped: the picture covers the tile's width and is cut top and bottom)
MAP = ('<svg viewBox="0 0 360 96" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
       '<rect width="360" height="96" fill="#EDF1EB"/>'
       '<rect x="14" y="6" width="86" height="34" rx="7" fill="#D3E9CC"/><rect x="262" y="58" width="90" height="34" rx="7" fill="#D3E9CC"/>'
       '<path d="M-10 80C50 70 92 96 150 90S250 70 300 78 360 84 372 80V106H-10Z" fill="#C7DFF5"/>'
       '<g fill="#DFE5EA"><rect x="112" y="8" width="26" height="18" rx="3"/><rect x="200" y="8" width="34" height="20" rx="3"/>'
       '<rect x="248" y="10" width="22" height="22" rx="3"/><rect x="40" y="56" width="30" height="16" rx="3"/>'
       '<rect x="206" y="58" width="24" height="16" rx="3"/><rect x="296" y="12" width="40" height="18" rx="3"/></g>'
       '<g fill="none" stroke-linecap="round"><g stroke="#D6DDE3" stroke-width="13"><path d="M-10 47H372"/>'
       '<path d="M158 -10 186 106"/></g><g stroke="#fff" stroke-width="9.5"><path d="M-10 47H372"/><path d="M158 -10 186 106"/></g>'
       '<g stroke="#fff" stroke-width="5"><path d="M96 -10C104 20 92 60 108 106"/><path d="M244 -10C236 30 258 64 248 106"/>'
       '<path d="M-10 22C60 26 120 18 180 24"/><path d="M190 70C240 66 300 74 372 68"/></g></g>'
       '<ellipse cx="180" cy="61" rx="9" ry="3.2" fill="rgba(15,42,61,.22)"/>'
       '<circle class="pl" cx="180" cy="61" r="7" fill="#E5484D"/>'
       '<g class="pn"><path d="M180 61c-1.6-6.6-12-12.2-12-21.6a12 12 0 0 1 24 0c0 9.4-10.4 15-12 21.6z" fill="#E5484D" stroke="#fff" stroke-width="2.2"/>'
       '<circle cx="180" cy="39.6" r="4.4" fill="#fff"/></g></svg>')
MAPSIGN = '<path d="M9 4 3 6.5v13.5L9 17.5l6 2.5 6-2.5V4l-6 2.5z"/><path d="M9 4v13.5M15 6.5V20"/>'
THUMB = ('<svg viewBox="0 0 48 48" aria-hidden="true"><rect width="48" height="48" fill="#EDF1EB"/>'
         '<rect x="-4" y="-4" width="20" height="16" rx="4" fill="#D3E9CC"/><path d="M-2 40C10 36 22 44 50 38V52H-2Z" fill="#C7DFF5"/>'
         '<rect x="31" y="3" width="12" height="9" rx="2" fill="#DFE5EA"/><rect x="4" y="27" width="10" height="7" rx="2" fill="#DFE5EA"/>'
         '<g fill="none" stroke-linecap="round"><g stroke="#D6DDE3" stroke-width="7.5"><path d="M-4 21H52"/><path d="M27 -4 34 52"/></g>'
         '<g stroke="#fff" stroke-width="5.5"><path d="M-4 21H52"/><path d="M27 -4 34 52"/></g></g>'
         '<ellipse cx="24" cy="38" rx="6" ry="2.2" fill="rgba(15,42,61,.22)"/>'
         '<path d="M24 38c-1.1-4.6-8.4-8.5-8.4-15.1a8.4 8.4 0 0 1 16.8 0c0 6.6-7.3 10.5-8.4 15.1z" fill="#E5484D" stroke="#fff" stroke-width="1.8"/>'
         '<circle cx="24" cy="22.9" r="3.1" fill="#fff"/></svg>')

d = get('hvt-doc')
# the words
d = drep(d, "maps:'Open in Maps',upnext:",
         "maps:'Open in Maps',kcall:'Tap to call',kmaps:'Tap to open in Maps',\n"
         " can:{h:'They can:',items:['Send you a new [Activation Link]','Change the [email address] in your account','Change the [mobile number] in your account']},   // 6.01\n"
         " upnext:")
# the card: name, phone tile (Tap to call), [Say ...], Maps tile (map, map sign, Tap to open in Maps, address), then They can
d = drep(d, """'<a class="tile call" href="#"><span class="ci">'+svg(PHONE)+'</span><span class="tt"><b></b><small></small></span><span class="go">'+svg(CHEV)+'</span></a>'+""",
            """'<a class="tile call" href="#"><span class="ci">'+svg(PHONE)+'</span><span class="tt"><span class="k">'+esc(W_.kcall)+'</span><b></b><small></small></span><span class="go">'+svg(CHEV)+'</span></a>'+""")
d = drep(d, """'<a class="tile maps" href="#" target="_blank" rel="noopener"><span class="ci">'+svg(PIN)+'</span><span class="tt"><span class="ad"></span><em>'+esc(W_.maps)+svg(EXT)+'</em></span></a></div>'+\n '</div></div>';""",
            """'<a class="tile maps" href="#" target="_blank" rel="noopener"><span class="mp">'+MAPART+'</span><span class="mr"><span class="ci">'+svg(MAPSIGN)+'</span><span class="th">'+THUMB+'</span><span class="tt"><span class="k">'+esc(W_.kmaps)+'</span><span class="ad"></span></span><span class="go">'+svg(CHEV)+'</span></span></a></div>'+\n"""
            """ '<div class="can"><p class="can-h">'+esc(W_.can.h)+'</p><ul>'+W_.can.items.map(function(x,i){ return '<li style="--i:'+i+'">'+svg(TICK)+'<span>'+esc(x).replace(/\\[([^\\]]+)\\]/g,'<b>$1</b>')+'</span></li>'; }).join('')+'</ul></div>'+   // 6.01: what they can do, after how to reach them\n"""
            """ '</div></div>';""")
d = drep(d, "var LV=['','tightc','nogo','shortn','mapsr','notap'], lv=0;",
            "var LV=['','tightc','mapm','shortn','nogo','cdS','nomap','adS','canc','sayS'], lv=0;   // 6.01: index 3 is still the short name")
d = drep(d, " if(Z.X) Z.cn.textContent=l>=3?Z.X.name:Z.X.h; }",
            " if(Z.X) Z.cn.textContent=l>=3?Z.X.name:Z.X.h;\n $('.say span').textContent=l>=LV.indexOf('sayS')?W_.sayS:W_.say; }   // 6.01: the shorter Say line only if nothing else is left")
d = drep(d, "say:'Say you need help signing in to the GM Early Years App.',", "say:'Say you need help signing in to the GM Early Years App.',sayS:'Say you need help signing in.',")
d = drep(d, "Z.maps.setAttribute('aria-label','Open '+X.addr+' in Maps');",
            "Z.maps.setAttribute('aria-label','Open in Maps: '+X.addr);")
# what VoiceOver reads on the card, in the same order
d = drep(d, "n==='card'?(Z.cn.textContent+'. '+W_.tap[CTX]+' Phone '+Z.num.textContent+'. '+Z.hrs.textContent+'. '+(CTX==='support'?W_.say+' ':'')+'Address: '+Z.ad.textContent+'.'+(CTX==='support'?'':' '+plain(W_.upnext)))",
            "n==='card'?(Z.cn.textContent+'. '+W_.kcall+': '+Z.num.textContent+'. '+Z.hrs.textContent+'. '+(CTX==='support'?W_.say+' ':'')+W_.kmaps+': '+Z.ad.textContent+'. '+W_.can.h+' '+W_.can.items.map(plain).join('. ')+'.'+(CTX==='support'?'':' '+plain(W_.upnext)))")
d = drep(d, "cueT=setTimeout(function(){ cueT=0; R.classList.add('cue'); },1200);",
            "cueT=setTimeout(function(){ cueT=0; R.classList.add('cue'); },2200);")   # 6.01: once the card, the tiles and the ticks have appeared
# the map picture and the map sign are drawn once, as text the builder uses
d = drep(d, "function svg(p,c){", "var MAPART=" + json.dumps(MAP) + ", MAPSIGN=" + json.dumps(MAPSIGN) + ", THUMB=" + json.dumps(THUMB) + ";\nfunction svg(p,c){")
# the look
d = drep(d, ".scr.on.anim .maps{animation-delay:.68s}",
         ".scr.on.anim .maps{animation-delay:.68s}\n"
         "/* ===== 6.01: the card reads top to bottom: name, Tap to call, Tap to open in Maps (with a small map), They can ===== */\n"
         ".tap{display:none}                                      /* the tiles say what tapping them does */\n"
         ".tile .k{display:block;font:800 13px/1.15 Montserrat,sans-serif;letter-spacing:.07em;text-transform:uppercase;margin:0 0 3px}\n"
         ".call .k{color:#14845A}.maps .k{color:#0F6FC6}\n"
         ".maps{display:block;padding:0;overflow:hidden;align-items:stretch}\n"
         ".maps .mp{display:block;height:var(--mh,84px);border-bottom:1px solid rgba(15,42,61,.08)}\n"
         ".maps .mp svg{display:block;width:100%;height:100%}\n"
         ".maps .mr{display:flex;align-items:center;gap:12px;padding:9px 12px 10px 9px}\n"
         ".maps .ci svg{width:23px;height:23px}\n"
         ".maps .ad{padding-top:0}\n"
         ".maps .go{flex:none;width:30px;height:30px;border-radius:50%;display:grid;place-items:center;background:#EEF2F5;color:#0B1824}\n"
         ".maps .go svg{width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}\n"
         ".mp .pl{transform-box:fill-box;transform-origin:center;animation:mpP 2.6s ease-out infinite}\n"
         "@keyframes mpP{0%{transform:scale(.5);opacity:.45}100%{transform:scale(3.2);opacity:0}}\n"
         ".scr.on.anim .mp .pn{animation:pinD .6s cubic-bezier(.3,1.5,.5,1) both;animation-delay:1s}\n"
         "@keyframes pinD{from{transform:translateY(-16px);opacity:0}}\n"
         ".can{margin:14px 4px 0}\n"
         ".can-h{margin:0 0 7px;font:800 17px/1.2 Montserrat,sans-serif;color:#fff}\n"
         ".can ul{list-style:none;margin:0;padding:0;display:grid;gap:6px}\n"
         ".can li{display:flex;gap:10px;align-items:flex-start;font-size:17px;line-height:1.3;font-weight:600;color:#F2F6F9}\n"
         ".can li b{font-weight:800}\n"
         ".can li svg{flex:none;width:19px;height:19px;margin-top:1px;padding:2px;border-radius:50%;background:var(--ok);fill:none;stroke:#06160E;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}\n"
         ".scr.on.anim .can-h{animation:fUp .45s cubic-bezier(.2,.8,.2,1) both;animation-delay:.95s}\n"
         ".scr.on.anim .can li{animation:fUp .45s cubic-bezier(.2,.8,.2,1) both;animation-delay:calc(1.1s + var(--i)*.15s)}\n"
         "html[data-skin=\"pro\"] .can-h{color:#0F2A3D}html[data-skin=\"pro\"] .can li{color:#1B2B36}\n"
         "html[data-skin=\"pro\"] .maps .go{background:#E7F1F6}html[data-skin=\"pro\"] .maps .go svg{stroke:#0E6185}\n"
         "/* smaller iPhones, only as far as needed (the words stay at 17 px as long as possible; the map picture goes before they get smaller):\n"
         "   tighter, a lower map, the short name, no arrows, no box round the card, a small square map beside the address,\n"
         "   the address at 16 px, the ticks at 16 px, then the shorter Say line (Support Contacts) */\n"
         ".tightc .can{margin-top:10px}.tightc .maps .mr{padding-top:7px;padding-bottom:7px}\n"
         ".mapm .maps .mp{height:52px}\n"
         ".nogo .maps .go{display:none}\n"
         ".cdS .cd,html[data-skin=\"pro\"] .cdS .cd{padding:0;background:none;box-shadow:none}.cdS .cn{margin:0 4px 8px}\n"
         ".maps .th{display:none;flex:none;width:52px;height:52px;border-radius:12px;overflow:hidden;box-shadow:inset 0 0 0 1px rgba(15,42,61,.1)}\n"
         ".maps .th svg{display:block;width:100%;height:100%}\n"
         ".nomap .maps .mp,.nomap .maps .ci{display:none}.nomap .maps .th{display:block}   /* the map picture becomes a small square map beside the address */\n"
         ".adS .maps .ad{font-size:16px;line-height:1.22}.adS .call small{font-size:15px}\n"
         ".canc .can-h{margin-bottom:4px}.canc .can ul{gap:3px}.canc .can li{font-size:16px}\n"
         "#pg .t.up{animation:fIn .5s ease 1.5s both}   /* what to do next comes after the card has been read (Next's ring follows at 2.2 s) */\n"
         "@media (prefers-reduced-motion:reduce){.mp .pl{animation:none;opacity:0}.scr.on.anim .mp .pn{animation:none}#pg .t.up{animation:none}}")
put('hvt-doc', d)

# ---------- revision history: a mock-up row above the 6.00 row ----------
a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.00</span>')
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">15 Dec 2026</span>'
       '<span class="rv5-p">Mock-up: the Health Visiting team’s card reads top to bottom: the team, Tap to call, Tap to open in '
       'Maps (with a small map), then what they can do (a new Activation Link, the email address, the mobile number), then '
       'tap Next</span></span></div></li>')
s = s[:a] + ROW + s[a:]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
