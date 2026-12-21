#!/usr/bin/env python3
"""6.62 TRIAL (from mock-up 6.61): everything David agreed in mock-ups 6.46 to 6.61 goes on the trial, with the
last three points of the review (the fix plan's "6.45" build). David, 21 Dec 2026: "Fix all other issues now, and
then add to the trial up to the version 7 rebuild." Classic pages and Dark cinema were not part of this build.

A1  Search. It read the fixed pages only, so nothing said inside a presentation could be found ("trust" found
    nothing), and it offered old pages the Professional look never shows (the Classic step pages), with button
    words in the result ("Close Tap anywhere to close"). Now, in every look but Classic: the words of each
    presentation (scripts/search_words.py -> PRESW in the Search script) stand in for the page that opens it; the
    Classic-only pages (OLDP) are left out; the list is built again when the look changes. In every look: the
    full-screen picture's own words, and the second copy of a lead line (.tsg-short), are not read; a space is kept
    after bold words.
C5  Accessibility. scripts/check_accessibility.py (axe-core) run on every page and presentation screen in the
    Professional look, light and Dark Mode, with a contrast scan and a cut-off scan (results in CHANGELOG.md).
    Found and put right:
    - Dark Mode: the page title, its small line, the Contents / Settings / Search labels and Back were drawn in the
      light look's fixed colours (6.23-6.25), so on the dark page the title could not be read (contrast 1.2 to 1)
      and Back was pale blue on white (2 to 1). They now use the design's own colour names, which Dark Mode
      already changes. Nothing changes with the iPhone in light mode.
    - Revision history's list can be reached from a keyboard (tabindex).
    - Your team card (#hvt-doc): the spoken names of the call and Maps tiles start with the words shown on them.
    - Buttons with a title and a line under it (Support Contacts, App Support, Let's sign in, the team card): a space
      between the two in the page, so their own words no longer run together ("accountYou"). Nothing moves (measured).
    After these the tool finds nothing on any of the 73 screens, in light or Dark Mode.
    The accessibility statement (pages a11y-stmt, -2, -4) says what is true now: pinch to zoom (the old "200% zoom"
    and "landscape" lines were measured and no longer hold inside the presentations), videos have no sound and
    every action is written beside them, Pause stops the words and videos, the Bigger button; checked 21 Dec 2026.
K6  (not in this file) real details taken out of six older working scripts.

Revision history: the 6.47-6.61 mock-up rows become one 6.62 row.
Writes preview/index.html and releases/GM_Early_Years_App_iPhone_v6.62.html. The live guide (index.html) stays at 6.22.
usage: python3 scripts/make662.py releases/GM_Early_Years_App_iPhone_v6.61.html"""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from search_words import entries
OLD, V = '6.61', '6.62'
ROOT = pathlib.Path(__file__).resolve().parent.parent
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:70], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)
def sec(s, i):
    """one page, sliced by its id (rule 8): (start, end)"""
    m = re.search(r'<section class="screen[^"]*" id="%s"' % re.escape(i), s); assert m, i
    b = re.search(r'<section class="screen[^"]*" id="', s[m.end():]); return m.start(), m.end() + b.start()
def in_page(s, i, a, b, n=1):
    x, y = sec(s, i); return s[:x] + rep(s[x:y], a, b, n) + s[y:]
out = src

# ================================================================== C5: the team card's spoken names (#hvt-doc)
d = get(out, 'hvt-doc')
d = rep(d, "Z.call.setAttribute('aria-label','Call '+X.h+' on '+X.tel[0][1]+'. '+(X.hours[0]||''));",
        "Z.call.setAttribute('aria-label',W_.kcall+' '+X.tel[0][1]+'. '+(X.hours[0]?X.hours[0]+'. ':'')+X.h);   /* 6.62: the spoken name starts with the words shown */")
d = rep(d, "Z.maps.setAttribute('aria-label','Open in Maps: '+X.addr);", "Z.maps.setAttribute('aria-label',W_.kmaps+': '+X.addr);")
# a space between a button's title and the line under it: nothing moves (measured), but the words no longer run together
# ("accountYou") for a tool or a reader that takes the button's own text
d = rep(d, "</span><b></b><small></small>", "</span> <b></b> <small></small>")
d = rep(d, "'+esc(W_.kmaps)+'</span><span class=\"ad\"></span>", "'+esc(W_.kmaps)+'</span> <span class=\"ad\"></span>")
out = put(out, 'hvt-doc', d)
for i, n in (('sup-doc', 2), ('gmd-doc', 2), ('sig-doc', 3)):
    d = get(out, i); d = rep(d, "</b><small>'+esc(o.d)+'</small>", "</b> <small>'+esc(o.d)+'</small>", n); out = put(out, i, d)
d = get(out, 'sig-doc'); d = rep(d, "'rd-wn')+'</span><span class=\"hc-t\">", "'rd-wn')+'</span> <span class=\"hc-t\">"); out = put(out, 'sig-doc', d)   # and after the card's number

# ================================================================== A1: Search
PRESW = entries(out)
OLDP = 'step-c step-d step-e step-f step-g step-h step-h-tip inst-1 inst-3 inst-4 inst-6 inst-7-tip'.split()
for i in OLDP + [e['id'] for e in PRESW]: sec(out, i)
out = rep(out, "var index=null, probe=null, timer=0;",
          "var index=null, probe=null, timer=0, built='';\n"
          "  /* 6.62 (A1): the words inside the presentations (made by scripts/search_words.py), used in every look but Classic\n"
          "     in place of the page that opens each one; OLDP = pages only the Classic look shows */\n"
          "  var PRESW=" + json.dumps(PRESW, ensure_ascii=False).replace('</', '<\\/') + ";\n"
          "  var OLDP=" + json.dumps({i: 1 for i in OLDP}) + ";\n"
          "  function look(){ return (window.gmClassic&&window.gmClassic())?'c':'p'; }")
out = rep(out, "    index=[];\n",
          "    index=[]; vocab=null; built=look(); var pw={}; if(built!=='c') PRESW.forEach(function(e){ (pw[e.id]=pw[e.id]||[]).push(e); });\n")
out = rep(out, "if(s.id==='search'||s.id==='cover'||s.id==='revisions'||s.id==='doc-control') return;",
          "if(s.id==='search'||s.id==='cover'||s.id==='revisions'||s.id==='doc-control') return;\n"
          "      if(built!=='c'&&OLDP[s.id]) return;\n"
          "      if(pw[s.id]){ pw[s.id].forEach(function(e){ index.push({id:e.id,title:e.title,sec:e.sec,text:e.text,nt:norm(e.text),ntitle:norm(e.title)}); }); return; }")
out = rep(out, ".hv-tips,.pbox,.tp-card'", ".hv-tips,.pbox,.tp-card,.v5big,.tsg-short'")
out = rep(out, "'p,div,li,h1,h2,h3,h4,label,a,br,td,th,dt,dd,small,span,strong'", "'p,div,li,h1,h2,h3,h4,label,a,br,td,th,dt,dd,small,span,strong,b,i,em'")
out = rep(out, "if(!index) build();", "if(!index||built!==look()) build();", 2)
out = rep(out, "'faceid':['face id'],", "'faceid':['face id'],'credentials':['password'],'trusted':['trust'],")   # words carers may use for what the guide calls Email and password / Trust this device

# ================================================================== C5: Revision history can be reached from a keyboard
out = rep(out, '<nav class="card rv5-card" aria-label="Revision history">', '<nav class="card rv5-card" aria-label="Revision history" tabindex="0">')

# ================================================================== C5: Dark Mode, the new title and Back (6.23-6.25 used the light look's fixed colours)
H = 'html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt'
N = 'html:not([data-skin="classic"]) #app#app#app .stage>.screen:not(#cover)>nav.bnav .nav-back'
DARK = f'''<style>/* {V} (C5): with the iPhone in Dark Mode the pages are dark, so the title, its small line, the round buttons' labels
   and Back take the design's own colours (they were fixed to the light look's). No change in light mode. */
@media (prefers-color-scheme:dark){{
{H}::before{{background:linear-gradient(90deg,rgba(var(--a-rgb),.95),rgba(var(--rgb-line),.16) 55%,rgba(var(--rgb-line),0))}}
{H} .eyt-h{{color:var(--c-ink)!important}}
{H} .nt-s{{color:var(--c-app-ink)}}
{H} .nt-n{{color:var(--c-ink)}}
{H} .eyt-t{{box-shadow:inset 0 0 0 1.5px rgba(var(--rgb-line),.10),inset 0 0 0 2.6px var(--a)!important}}
{H} .eyt-t svg{{stroke:var(--c-ink)!important}}
{H} .eyt-t svg *{{stroke:var(--c-ink)}}
{H} .eyt-cnt b{{color:var(--c-accent)}}
{H} .eyt-cnt i{{background:var(--c-surface-solid);color:var(--c-accent);box-shadow:0 2px 8px rgba(0,0,0,.3),inset 0 0 0 1px rgba(var(--rgb-line),.18)}}
html:not([data-skin="classic"]) #app#app#app .stage>#contents.screen>header.eyt.nt :is(.eyt-set,.eyt-srch){{background:var(--c-surface-solid)!important;color:var(--c-accent)!important;box-shadow:0 2px 8px rgba(0,0,0,.3),inset 0 0 0 1px rgba(var(--rgb-line),.18)!important}}
{N}{{background:var(--c-surface-solid)!important;color:var(--c-accent)!important;box-shadow:0 2px 8px rgba(0,0,0,.3),inset 0 0 0 1.5px rgba(var(--rgb-accent),.45)!important}}
{N}:active{{background:var(--c-sunk)!important}}
}}
</style>
'''
a = out.index('<script>/* 6.24 mock-up: keep each new title on one line'); out = out[:a] + DARK + out[a:]

# ================================================================== C5: the accessibility statement
out = in_page(out, 'a11y-stmt', '<span>zoom in up to 200% without text being cut off</span>', '<span>pinch with two fingers to make any screen bigger</span>')
out = in_page(out, 'a11y-stmt', '<span>use portrait or landscape, and Dark Mode</span>', '<span>use it with the iPhone in Dark Mode</span>')
out = in_page(out, 'a11y-stmt', '<span>move between pages with Back and Next, or by swiping</span>',
              '<span>move with Back and Next, and pause the words and videos</span>')
x, y = sec(out, 'a11y-stmt'); pg = out[x:y]
m = re.search(r'<li>(<svg(?:(?!</svg>).)*</svg>)<span>search by typing, or by voice in Safari</span></li>', pg, re.S); assert m
pg = rep(pg, m.group(0), m.group(0) + '<li>' + m.group(1) + '<span>read every step in words: the videos have no sound</span></li>')
out = out[:x] + pg + out[y:]
out = in_page(out, 'a11y-stmt-2', '<span>Text does not grow with the iPhone’s <b>Larger Text</b> setting. Zoom with Safari’s <b>aA</b> button instead.</span>',
              '<span>Text does not grow with the iPhone’s <b>Larger Text</b> setting. Pinch with two fingers to zoom instead.</span>')
x, y = sec(out, 'a11y-stmt-2'); pg = out[x:y]
m = re.search(r'<li>(<svg(?:(?!</svg>).)*</svg>)<span>Pictures of screens cannot be made bigger\. Each one has a written description, and every step is also written out\.</span></li>', pg, re.S); assert m
pg = rep(pg, m.group(0), '<li>' + m.group(1) + '<span>With Safari’s <b>aA</b> zoom above 115%, or the iPhone turned sideways, parts of some screens are cut off.</span></li>'
         '<li>' + m.group(1) + '<span>Question pictures cannot be made bigger. Step videos can: tap <b>Bigger</b>.</span></li>')
out = out[:x] + pg + out[y:]
out = in_page(out, 'a11y-stmt-4', '<h2 class="lbl">On 20 November 2026 the guide was checked</h2>', '<h2 class="lbl">On 21 December 2026 the guide was checked</h2>')
out = in_page(out, 'a11y-stmt-4', '<span>with an automated tool (axe-core) on every page, in light and Dark Mode</span>',
              '<span>with an automated tool (axe-core) on every page and every step, in light and Dark Mode</span>')
out = in_page(out, 'a11y-stmt-4', '<span>on 13 iPhone screen sizes, and at 200% zoom</span>', '<span>on 16 iPhone screen sizes, zoomed in, and turned sideways</span>')
out = in_page(out, 'a11y-stmt-4', '<span>in portrait and landscape</span>', '<span>in the Professional look. The other two looks in Settings were not checked</span>')
out = in_page(out, 'a11y-stmt-4', 'This statement was prepared on 20 November 2026. It will be reviewed by November 2027.',
              'This statement was prepared on 20 November 2026 and updated on 21 December 2026. It will be reviewed by December 2027.')

out = in_page(out, 'a11y', '<p><b>Text too small?</b> Use Safari’s <b>aA</b> button to make it bigger.</p>',
              '<p><b>Text too small?</b> Pinch the screen with two fingers to make it bigger.</p>')   # the same advice as the statement

# ================================================================== revision history: one row for 6.62 (in place of the 6.47-6.61 mock-up rows)
rows = list(re.finditer(r'<li><div class="li cmp rv5"><span class="rv5-v">(?:6\.61|6\.51|6\.50|6\.49|6\.47)</span>.*?</li>', out)); assert len(rows) == 5, len(rows)
assert out[rows[0].start():rows[-1].end()] == ''.join(m.group(0) for m in rows)
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">21 Dec 2026</span>'
       '<span class="rv5-p">Trial, with mock-ups 6.46 to 6.61. In the step-by-step guides: every instruction stays beside the video; each question shows '
       'a picture of the screen it asks about; Bigger on the videos; Tap your answer and Skip on questions; every video ends clear. How to sign in has 7 steps '
       '(Trust this device is a step of its own, as it is not always shown). How to install the App shows Get. Check your NHS login: the Open NHS login button '
       'is on step 1, which waits for Next. Also: Search finds the words inside the step-by-step guides; page titles and Back can be read in Dark Mode; '
       'the accessibility statement is up to date</span></span></div></li>')
out = out[:rows[0].start()] + '@@ROW@@' + out[rows[-1].end():]

n = out.count(OLD); out = out.replace(OLD, V); assert n == 67, n      # 69 less the two in the rows replaced above
out = rep(out, '@@ROW@@', ROW)                                          # after the version change: the row names mock-up 6.61
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', 'preview/index.html'):
    (ROOT / o).write_text(out, encoding='utf-8')
print('written', V, n, 'version strings', f'{len(out.encode())/1e6:.2f} MB', len(PRESW), 'search entries')
