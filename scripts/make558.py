"""Mock-up 5.58: from mock-up 5.57. David, 13 Dec 2026: "Cover page should show only how to sign in, troubleshooting,
support, contacts ... only 3, no more than 3 ... The end of who can help ... It shouldn't be ready to call. It should be your
team ... if you need to contact your team ... If you need to call them, tap the number below ... the say you need help signing
into the early years app, that assumes they've got a problem, so let's not put that there ... the call bit needs a graphic
around it ... the number, and then the office hours ... another selectable object, which is their address in the same fashion
as the call ... Open in Maps, and that should be clickable ... Change team needs to be amber and Done needs to be green ...
You've still got an X in the top right corner ... I can't go next, next, next ... the first page needs to explain that the
transport keys allow you to do things ... professionally ... the X, exit to where?" Then: "Have a look from a UX professional
perspective. How do we make this work?"

 - Cover: three things only (How to sign in, Troubleshooting, Support and contacts); Before you sign in is no longer listed.
 - Welcome (scripts/present558/welcome.html): Part 1's last point teaches the controls - "Go at your own pace. Tap [pause] to
   pause, [back] to go back or [next] to go on." - with each button's own symbol in the words; as each symbol is typed, its
   button at the bottom lights up and says what it does. (It replaces "We'll take you through it one step at a time, at your
   own pace"; Part 3 still says one step at a time.) Next part at the last part goes on to Who can help.
 - Who can help (scripts/present558/team.html): the card is "Your team - How to contact them": the team's name, "If you need
   to call them, tap the number below.", a white tile with the phone (green), the number and the office hours, and a matching
   tile with the address (blue pin) and Open in Maps; then Change team (amber) and Done (green). "Say you need help signing
   in" and the note under it are gone (on Support and contacts, which is for people who need help, the "say" line stays).
   Next never stops: on a question with no answer it skips on to Before you sign in; on the card it is Done.
 - Every presentation (welcome, Who can help, Before you sign in, How to sign in): the cross is now "Home", which goes to
   the front of the guide (the cover).
Writes preview/mockup-5.58.html and releases/GM_Early_Years_App_iPhone_v5.58.html.
usage: python3 scripts/make558.py releases/GM_Early_Years_App_iPhone_v5.57.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.58', '5.57'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


# ---------- 1. version ----------
ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = ROW(OLD, '13 Dec 2026', 'Mock-up: Start the guide opens a welcome presentation, then Who can help, then Before you sign in')
assert s.count(old_row) == 1
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
s = s.replace(f"var VERSION='{OLD}'", f"var VERSION='{V}'")
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: three things on the cover; the welcome shows the controls; Your team card with call and '
                                   'address tiles; Next never stops; Home instead of the cross') + old_row)

# ---------- 2. the cover: three things only ----------
li = re.search(r'<li><span class="t"><svg[^<]*(?:<(?!/li>)[^<]*)*</span>Before you sign in</li>\n', s)
assert li and s.count(li.group(0)) == 1
s = s.replace(li.group(0), '')

# ---------- 3. the welcome and Who can help presentations, rebuilt from scripts/present558 ----------
guide_fonts = list(dict.fromkeys(f for f in re.findall(r'@font-face\s*\{[^}]*\}', s) if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)))[:2]
assert len(guide_fonts) == 2
TEAMS = json.loads((ROOT / 'scripts' / 'present548' / 'teams.json').read_text(encoding='utf-8'))


def embed(doc_id, name, teams=False):
    global s
    tpl = (ROOT / 'scripts' / 'present558' / name).read_text(encoding='utf-8')
    for mark in ('/*FONTS*/', '/*EMBED*/false') + (('/*TEAMS*/{}',) if teams else ()):
        assert tpl.count(mark) == 1, (name, mark)
    doc = tpl.replace('/*FONTS*/', '\n'.join(guide_fonts)).replace('/*EMBED*/false', 'true').replace('{{VERSION}}', V)
    if teams:
        doc = doc.replace('/*TEAMS*/{}', json.dumps(TEAMS, ensure_ascii=False).replace('</', '<\\/'))
    payload = json.dumps(doc, ensure_ascii=False).replace('</', '<\\/')
    a = s.index(f'<script type="application/json" id="{doc_id}">'); b = s.index('</script>', a) + len('</script>')
    s = s[:a] + f'<script type="application/json" id="{doc_id}">' + payload + '</script>' + s[b:]


embed('wel-doc', 'welcome.html')
embed('hvt-doc', 'team.html', teams=True)

# ---------- 4. Before you sign in and How to sign in: the cross becomes Home too ----------
HOME_CSS = (ROOT / 'scripts' / 'present558' / 'home.css').read_text(encoding='utf-8').strip()
OLD_CSS = ('.embed #bx{position:absolute;top:calc(env(safe-area-inset-top) + 10px);right:10px;z-index:6;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;background:rgba(255,255,255,.1);box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.22);color:#fff}\n'
           '.embed #bx:active{background:rgba(255,255,255,.2)}\n'
           '.embed #bx svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round}\n'
           '.embed .hd{right:calc(var(--pad) + 50px)}')
HOUSE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3.5 11.2 12 4l8.5 7.2"/><path d="M6 9.4V20h12V9.4"/><path d="M10 20v-5.5h4V20"/></svg>'
for doc_id in ('bys-doc', 'hsi-doc'):
    a = s.index(f'<script type="application/json" id="{doc_id}">'); a2 = a + len(f'<script type="application/json" id="{doc_id}">')
    b = s.index('</script>', a2)
    d = json.loads(s[a2:b].replace('<\\/', '</'))
    for x, y in ((OLD_CSS, HOME_CSS),
                 ('.embed .ag-k,.embed .ag-h{margin-right:50px!important}', '.embed .ag-k,.embed .ag-h{margin-right:54px!important}'),
                 ("bx.setAttribute('aria-label','Close and go back to the guide'); bx.innerHTML=svg(CROSS);",
                  "bx.setAttribute('aria-label','Home: the front of the guide'); bx.innerHTML='" + HOUSE + "<span>Home</span>';"),
                 ("bx.addEventListener('click',function(){ setPlay(false); tell({act:'close'}); });",
                  # How to sign in's guide script closes the presentation and opens the page it is asked for ('go');
                  # Before you sign in closes itself when its page is left, so it can simply ask for Home
                  "bx.addEventListener('click',function(){ setPlay(false); tell(" + ("{act:'go',id:'cover'}" if doc_id == 'hsi-doc' else "{act:'home'}") + "); });")):
        assert d.count(x) == 1, (doc_id, x[:80], d.count(x)); d = d.replace(x, y)
    s = s[:a2] + json.dumps(d, ensure_ascii=False).replace('</', '<\\/') + s[b:]

# ---------- 5. Home: from any presentation, the front of the guide ----------
JS = '''<script>
/* mock-up 5.58: Home (it was a cross) in every presentation goes to the front of the guide */
window.addEventListener('message',function(e){ var m=e.data||{}; if(m.act!=='home') return;
  var mine=[].some.call(document.querySelectorAll('iframe'),function(f){ return f.contentWindow===e.source; }); if(!mine) return;
  location.hash='#cover'; });
</script>
'''
rep('</body>', JS + '</body>')

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
