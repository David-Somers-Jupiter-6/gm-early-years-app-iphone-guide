"""Mock-up 5.53: from mock-up 5.52. David, 12 Dec 2026, after trying 5.52 on his iPhone 11:
 "The page starts here [the Adswood card]. Please change so the page starts from the first page until it has been set."
 "On selection of the page the presentation begins, to be clear, you will not see the original page."
 "The presentation includes an explanation of how it works."
 "It needs to include the same cinematic presentation style as the other presentations."

 1. Same cinematic style as Before you sign in (scripts/present553/template.html, new):
    - It opens on How it works, laid out like Before you sign in's opening: "Your Health Visiting team", the big title
      "Find your team", the first line, the three rows (1 Your area, 2 Your team, then their number and address) and
      Start. A ring fills round Start (about 5 seconds), then it moves on by itself.
    - Each question has its own title card: a cut to black, the light sweep, the ring drawing round its number, the
      title rising letter by letter (YOUR AREA, YOUR TEAM, then READY TO CALL with a tick), the yellow line under it,
      then it all lifts into the header. Each part has its own colour (pink, blue, green), and the background light
      changes with it.
    - The questions and the area notes are typed with the yellow caret, and the key words are highlighted
      (for example "where you live"); the answers come in once the question has been typed. A tap gets there sooner.
    - The bar at the bottom says where you are, as in Before you sign in ("Question 1 of 2  Your area").
 2. The page underneath is never seen: it is hidden, and the presentation covers the screen at once (no fade) when the
    page is reached; it goes when the next page is already showing.
 3. Starts from the first page until a team is picked in this version: the team is kept under its own key
    (gmey-hv-team-2), so a team picked while trying the trial or an earlier mock-up is not used.
Writes preview/mockup-5.53.html and releases/GM_Early_Years_App_iPhone_v5.53.html.
usage: python3 scripts/make553.py releases/GM_Early_Years_App_iPhone_v5.52.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.53', '5.52'
KEY_OLD, KEY_NEW = 'gmey-hv-team', 'gmey-hv-team-2'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


# ---------- 1. version ----------
ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = ROW(OLD, '12 Dec 2026', 'Mock-up: the Health Visiting team presentation begins by itself; Find your team is in Contents')
assert s.count(old_row) == 1
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '12 Dec 2026', 'Mock-up: Your Health Visiting team in the same cinematic style as Before you sign in') + old_row)

# ---------- 2. the presentation (template 5.53) ----------
TEAMS = json.loads((ROOT / 'scripts' / 'present548' / 'teams.json').read_text(encoding='utf-8'))
guide_fonts = list(dict.fromkeys(f for f in re.findall(r'@font-face\s*\{[^}]*\}', s) if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)))[:2]
assert len(guide_fonts) == 2
tpl = (ROOT / 'scripts' / 'present553' / 'template.html').read_text(encoding='utf-8')
for mark in ('/*FONTS*/', '/*TEAMS*/{}', '/*EMBED*/false', f"var KEY='{KEY_OLD}';"):
    assert tpl.count(mark) == 1, mark
tj = json.dumps(TEAMS, ensure_ascii=False).replace('</', '<\\/')
doc = (tpl.replace('/*FONTS*/', '\n'.join(guide_fonts)).replace('/*TEAMS*/{}', tj).replace('/*EMBED*/false', 'true')
       .replace('{{VERSION}}', V).replace(f"var KEY='{KEY_OLD}';", f"var KEY='{KEY_NEW}';"))
payload = json.dumps(doc, ensure_ascii=False).replace('</', '<\\/')
a = s.index('<script type="application/json" id="hvt-doc">')
b = s.index('</script>', a) + len('</script>')
s = s[:a] + '<script type="application/json" id="hvt-doc">' + payload + '</script>' + s[b:]

# ---------- 3. the guide: never show the page underneath; the presentation covers the screen at once ----------
rep(", KEY='gmey-hv-team', RM=", f", KEY='{KEY_NEW}', RM=")
rep('/* mock-ups 5.51-5.52: reaching either Health Visiting team page opens the presentation full screen.',
    '/* mock-ups 5.51-5.53: reaching either Health Visiting team page opens the presentation full screen (from 5.53 the page\n   itself is never seen).')
rep("  if(!secs.length) return;\n  var DATA=", "  if(!secs.length) return;\n  d.documentElement.classList.add('hvt-pres');\n  var DATA=")
rep("    if(!again){ ov.classList.remove('out','on'); void ov.offsetWidth; ov.classList.add('on'); }",
    "    clearTimeout(hideT); ov.classList.remove('out'); ov.classList.add('on');")
rep("function close(){ if(!shown()) return; owner=null; send({act:'hide'}); ov.classList.add('out'); d.documentElement.classList.remove('hvt-open'); paint();\n"
    "    clearTimeout(hideT); hideT=setTimeout(function(){ ov.classList.remove('on','out'); },RM?0:320); }",
    "function close(){ if(!shown()) return; owner=null; send({act:'hide'}); ov.classList.remove('on','out'); d.documentElement.classList.remove('hvt-open'); paint(); }")
# leave by the page's own button and keep covering the screen until the next page is showing (the page's watcher closes it)
rep("    close(); if(btn) btn.click(); }",
    "    if(!btn){ close(); return; } btn.click(); clearTimeout(hideT); hideT=setTimeout(function(){ if(owner===sec&&!sec.classList.contains('on')) close(); },800); }")
rep("  window.__hvtPaint=paint;\n})();", f"  window.__hvtPaint=paint; window.__hvtKey='{KEY_NEW}';\n}})();")
assert s.count(KEY_OLD + "'") == 0, s.count(KEY_OLD + "'")

a = s.index('/* mock-up 5.51: the presentation fades in when the page is reached, and out when you leave */')
b = s.index('@media (prefers-reduced-motion:reduce){#hvt-ov.on,#hvt-ov.out{animation:none}}\n', a) + len('@media (prefers-reduced-motion:reduce){#hvt-ov.on,#hvt-ov.out{animation:none}}\n')
s = s[:a] + '''/* mock-up 5.53: the Health Visiting team pages are never seen: the presentation covers the screen at once */
html.hvt-pres #app :is(#hv,#s5-hv){visibility:hidden!important}
''' + s[b:]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
