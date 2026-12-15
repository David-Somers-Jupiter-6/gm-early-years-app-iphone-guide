"""6.09 (mock-up, from mock-up 6.08). David, 15 Dec 2026: "is there any way we could ... have another option in settings
for the previous format, as in the early years app title boxes and the rest of it, the icons and everything else? ... See if
it's feasible. See how we would do it."

Settings > Look gains a third choice, **Classic pages** ("The earlier pages, with title boxes and icons"). It is kept on
the iPhone like the other two (localStorage gmey-skin = 'classic'; <html data-skin="classic">).
In Classic pages the guide shows its own pages instead of opening the presentations when a page is reached:
 - every page that is a presentation (Welcome intro/how, Your Health Visiting team hv/s5-hv, Let's sign in, Troubleshooting,
   Help with NHS login, Check your NHS login, Help with the App, Support Contacts, NHS login Support, GM Early Years App
   Support) shows its old page (the `X-pres` hiding rules get `:not([data-skin="classic"])`), and the presentation does not
   open by itself (`gmClassic()` checked in chooser open, the welcome, the team, Before you sign in's arrive and How to sign
   in's two openers); the curtain is not used for pages that no longer open a presentation;
 - Before you sign in and How to sign in have no pages of their own to go back to (their old pages only open them), so they
   show their page with its Begin button, and the presentation opens when it is tapped (in the light look).
The presentations that still open (Before you sign in, How to sign in, Find your team from the old pages' cards) use the
Professional look in Classic pages, to match.
Writes preview/mockup-6.09.html and releases/GM_Early_Years_App_iPhone_v6.09.html. Trial (6.03) and live (5.63) unchanged.
usage: python3 scripts/make609.py releases/GM_Early_Years_App_iPhone_v6.08.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '6.09', '6.08'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


def get(i):
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); return json.loads(s[a:s.index('</script>', a)])


def put(i, h):
    global s
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); b = s.index('</script>', a)
    s = s[:a] + json.dumps(h, ensure_ascii=False).replace('</', '<\\/') + s[b:]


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

# ---------- 1. the look: 'classic' kept like the others; presentations still opened use the light look ----------
rep("/* mock-up 5.68: the look chosen in Settings (localStorage gmey-skin: none = Dark cinema, 'pro' = Professional) */",
    "/* mock-up 5.68: the look chosen in Settings (localStorage gmey-skin: none = Dark cinema, 'pro' = Professional,\n"
    "   from 6.09 'classic' = Classic pages: the guide's own pages, no presentations opening by themselves) */")
rep(" if(k==='pro') R.setAttribute('data-skin','pro');",
    " if(k==='pro'||k==='classic') R.setAttribute('data-skin',k);\n"
    " window.gmClassic=function(){ return R.getAttribute('data-skin')==='classic'; };   // 6.09")
rep("  return R.getAttribute('data-skin')==='pro'?h.replace(/<html\\b/i,'<html data-skin=\"pro\"'):h; };",
    "  var k=R.getAttribute('data-skin'); return k==='pro'||k==='classic'?h.replace(/<html\\b/i,'<html data-skin=\"pro\"'):h; };   // 6.09: Classic pages use the light look")
rep(" window.gmSetSkin=function(v){ v=v==='pro'?'pro':''; try{ if(v) localStorage.setItem('gmey-skin',v); else localStorage.removeItem('gmey-skin'); }catch(e){}\n"
    "  if(v) R.setAttribute('data-skin','pro'); else R.removeAttribute('data-skin');\n"
    "  [].forEach.call(document.querySelectorAll('iframe'),function(f){ try{ f.contentWindow.postMessage({act:'skin',skin:v},'*'); }catch(e){} }); };",
    " window.gmSetSkin=function(v){ v=v==='pro'||v==='classic'?v:''; try{ if(v) localStorage.setItem('gmey-skin',v); else localStorage.removeItem('gmey-skin'); }catch(e){}\n"
    "  if(v) R.setAttribute('data-skin',v); else R.removeAttribute('data-skin');\n"
    "  var p=v==='classic'?'pro':v;\n"
    "  [].forEach.call(document.querySelectorAll('iframe'),function(f){ try{ f.contentWindow.postMessage({act:'skin',skin:p},'*'); }catch(e){} }); };")

# the guide's own light-look rules (overlay backgrounds, the curtain) apply to Classic pages too. Only the guide's styles:
# the presentations keep theirs (in their JSON the quotes are escaped, so they do not match).
k = s.count('html[data-skin="pro"]'); assert k >= 20, k
s = s.replace('html[data-skin="pro"]', 'html:is([data-skin="pro"],[data-skin="classic"])')

# ---------- 2. the old pages show; the presentations do not open by themselves ----------
k = len(re.findall(r'html\.([a-z]+)-pres #app', s)); assert k == 11, k
s = re.sub(r'html\.([a-z]+)-pres #app', r'html.\1-pres:not([data-skin="classic"]) #app', s)
rep("html.jsnav #s3>*{visibility:hidden!important}", "html.jsnav:not([data-skin=\"classic\"]) #s3>*{visibility:hidden!important}")
rep("    function open(){ owner=sec; ensure(); ov.classList.add('on'); d.documentElement.classList.add(o.ov+'-open'); opens++;",
    "    function open(){ if(gmClassic()) return;   // 6.09: Classic pages\n"
    "      owner=sec; ensure(); ov.classList.add('on'); d.documentElement.classList.add(o.ov+'-open'); opens++;")
rep("  function open(sec){ owner=sec; ensure(sec); ov.classList.add('on'); d.documentElement.classList.add('wel-open'); opens++;",
    "  function open(sec){ if(gmClassic()) return;   // 6.09: Classic pages\n"
    "    owner=sec; ensure(sec); ov.classList.add('on'); d.documentElement.classList.add('wel-open'); opens++;")
rep("  function arrive(){ var back=help&&lastOn===help; help=null;",
    "  function arrive(){ var back=help&&lastOn===help; help=null; if(gmClassic()) return;   // 6.09: Classic pages: the page, with Begin")
rep("(function(){ var d=document; function go(){ if(location.hash!=='#s3') return;",
    "(function(){ var d=document; function go(){ if(location.hash!=='#s3'||gmClassic()) return;")
rep("function go(){ if(!s3.classList.contains('on')) return; var ov=d.getElementById('hsi-ov');",
    "function go(){ if(!s3.classList.contains('on')||gmClassic()) return; var ov=d.getElementById('hsi-ov');")
# Your Health Visiting team: reaching the page does not open it; tapping the page's card still does (view 'start')
rep("      if(on){ fitSec(sec); open(sec); } else if(owner===sec) close(); } }).observe(sec,{attributes:true,attributeFilter:['class']});\n"
    "    if(sec.classList.contains('on')){ sec._hvtOn=true; open(sec); } });",
    "      if(on){ fitSec(sec); if(!gmClassic()) open(sec); } else if(owner===sec) close(); } }).observe(sec,{attributes:true,attributeFilter:['class']});\n"
    "    if(sec.classList.contains('on')){ sec._hvtOn=true; if(!gmClassic()) open(sec); } });   // 6.09: Classic pages: only the page's card opens it")

# the curtain is only for pages that open a presentation
rep("    if(anyOn()||PRESPAGE[page()]) curtain(true,true);", "    if(anyOn()||(PRESPAGE[page()]&&!gmClassic())) curtain(true,true);")
rep("  if(PRESPAGE[p]&&!anyOn()) curtain(true);", "  if(PRESPAGE[p]&&!anyOn()&&!gmClassic()) curtain(true);")

# ---------- 3. Settings: the third choice ----------
OPT_PRO = ('<button type="button" class="set-o" role="radio" aria-checked="false" data-look="pro"><span class="set-sw sw-pro" aria-hidden="true"><i></i><i></i><i></i></span>'
           '<span class="set-tx"><span class="set-t">Professional</span><span class="set-d">Light, with white cards</span></span>')
assert s.count(OPT_PRO) == 1
a = s.index(OPT_PRO); b = s.index('</button>', a) + 9
pro_btn = s[a:b]
cls_btn = (pro_btn.replace('data-look="pro"', 'data-look="classic"').replace('set-sw sw-pro', 'set-sw sw-cls')
           .replace('<span class="set-t">Professional</span><span class="set-d">Light, with white cards</span>',
                    '<span class="set-t">Classic pages</span><span class="set-d">Pages with title boxes</span>'))
s = s[:b] + cls_btn + s[b:]
rep('<p class="set-p">Choose how the step-by-step screens look.</p>', '<p class="set-p">Choose how the guide looks.</p>')
rep("#settings .set-o[aria-checked=\"true\"]{", "#settings .sw-cls{background:linear-gradient(180deg,#F4F8FB,#E3ECF2)}\n"
    "#settings .sw-cls i:nth-child(1){background:#1F6FC9}#settings .sw-cls i:nth-child(2){background:#C2185B}#settings .sw-cls i:nth-child(3){background:#2E9E5B}\n"
    "@media (max-height:600px){#settings .set-o{min-height:66px;padding-top:6px;padding-bottom:6px}}   /* 6.09: three looks on the iPhone SE */\n"
    "#settings .set-o[aria-checked=\"true\"]{")

rep(" function paint(){ var k=document.documentElement.getAttribute('data-skin')==='pro'?'pro':'';",
    " function paint(){ var k=document.documentElement.getAttribute('data-skin')||''; if(k!=='pro'&&k!=='classic') k='';   // 6.09: three looks")

# ---------- revision history ----------
a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.08</span>')
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">15 Dec 2026</span>'
       '<span class="rv5-p">Mock-up: Settings has a third look, Classic pages: the earlier pages with title boxes and icons '
       'instead of the step-by-step presentations</span></span></div></li>')
s = s[:a] + ROW + s[a:]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
