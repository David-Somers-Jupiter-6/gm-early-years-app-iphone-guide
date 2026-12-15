"""6.06 (mock-up, from mock-up 6.05). David, 15 Dec 2026, on Stage 3 Troubleshooting, App problems (page s4-gm):
"How can we do that in the current format? ... there's an awful lot of options ... Maybe it needs separating out ... there's
two there which are like additions rather than problems: How to install the App and Add to Home Screen ... See if you can come
up with something that looks easy to use and is polished and professional."

App problems was still an old-style page: a list of seven links (five problems, then "How to" with two). Now it is a
presentation, "Help with the App", in the same design as Help with NHS login:
 Part 1 The App (3 things to know): your Health Visiting team sets up your account; it is for the account holder, the
   child's mother or primary carer; most App problems are quick to put right.
 Part 2 What's happening? Three choices: It's about the account holder (opens three more: the wrong person, a partner's
   details were used, someone else wants to sign in) / My details don't match / No Activation Link.
   Under them, set apart with its own heading "Getting set up", two smaller tiles: Install the App and Add to Home Screen
   (the existing step pages).
 Part 3 What to do: the answer for the choice (the words of the old problem pages), with your Health Visiting team as the
   way forward; No Activation Link also says "Don't set up another App account while you wait." (from While you wait).
The old problem pages stay (Contents, Search and other links still use them).
New doc #app-doc (overlay #app-ov, html.app-pres) made from #nhs-doc: words from present606/words-app.json, the "Getting set up"
row (a set's `setup`, `.su`), two icons (install, homeadd), present606/setup.css. Fonts as in 6.05 (/*GMFONTS*/).
Writes preview/mockup-6.06.html and releases/GM_Early_Years_App_iPhone_v6.06.html. Trial (6.03) and live (5.63) unchanged.
usage: python3 scripts/make606.py releases/GM_Early_Years_App_iPhone_v6.05.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
HERE = ROOT / 'scripts' / 'present606'
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '6.06', '6.05'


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
DOCS = re.findall(r'<script type="application/json" id="([a-z]+-doc)">', s)
n = 0
for d_id in DOCS:
    d = get(d_id)
    if f' · {OLD} · ' not in d and f"'{OLD}'" not in d: continue
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d); put(d_id, d); n += 1
assert n >= 9, n
# every heading list gains "The App" (shorter than the longest, so no size changes)
for d_id in DOCS:
    d = get(d_id)
    if '"NHS login", "What’s happening?"' in d: put(d_id, drep(d, '"NHS login", "What’s happening?"', '"NHS login", "The App", "What’s happening?"'))

# ---------- 1. the new doc, from Help with NHS login's ----------
d = get('nhs-doc')
d = drep(d, f'<title>Help with NHS login · {V} · GM Early Years App iPhone guide</title>', f'<title>Help with the App · {V} · GM Early Years App iPhone guide</title>')
a = d.index('var W_='); b = d.index('\n', a); assert d[b - 1] == ';'
d = d[:a] + 'var W_=' + json.dumps(json.loads((HERE / 'words-app.json').read_text(encoding='utf-8')), ensure_ascii=False) + ';' + d[b:]
d = drep(d, "var ICONS={",
         "var ICONS={\n"
         " install:'<path d=\"M12 3.5v11\"/><path class=\"x\" d=\"M7.5 10.5 12 15l4.5-4.5\"/><path d=\"M4.5 15.5v2a2.5 2.5 0 0 0 2.5 2.5h10a2.5 2.5 0 0 0 2.5-2.5v-2\"/>',\n"
         " homeadd:'<path d=\"M6 3.5h12A2.5 2.5 0 0 1 20.5 6v12a2.5 2.5 0 0 1-2.5 2.5H6A2.5 2.5 0 0 1 3.5 18V6A2.5 2.5 0 0 1 6 3.5z\"/><path class=\"x\" d=\"M12 8v8M8 12h8\"/>',")
# the question screen gets a place for the "Getting set up" row, filled from the set's `setup`
d = drep(d, """h+='<div class="scr ask" data-s="p'+p+'"><div class="in"><p class="hq-lead"></p><div class="hcs" role="group" aria-label="'+esc(P.title)+'"></div></div></div>'; return; }""",
            """h+='<div class="scr ask" data-s="p'+p+'"><div class="in"><p class="hq-lead"></p><div class="hcs" role="group" aria-label="'+esc(P.title)+'"></div><div class="su" role="group"></div></div></div>'; return; }""")
d = drep(d, "ld.style.display=X.lead?'':'none';",
            "ld.style.display=X.lead?'':'none';\n"
            " var su=$('.su',sc); su.style.display=X.setup?'':'none';   // 6.06: the set-up guides, apart from the problems\n"
            " su.innerHTML=X.setup?'<p class=\"su-h\">'+esc(X.setup.h)+'</p><div class=\"su-r\">'+X.setup.items.map(function(T,i){\n"
            "  return '<button type=\"button\" class=\"tile su-t\" data-go=\"'+T.go+'\" style=\"--i:'+(X.opts.length+i)+'\"><span class=\"ci\">'+svg(ICONS[T.ic])+'</span><span class=\"tt\"><b>'+esc(T.t)+'</b></span></button>'; }).join('')+'</div>':'';\n"
            " if(X.setup) su.setAttribute('aria-label',X.setup.h);")
d = drep(d, "live.textContent=(X.sub||P.title)+'. '+(X.lead?plain(X.lead)+' ':'')+X.opts.map(function(o){ return o.t+': '+o.d; }).join(' ');",
            "live.textContent=(X.sub||P.title)+'. '+(X.lead?plain(X.lead)+' ':'')+X.opts.map(function(o){ return o.t+': '+o.d; }).join(' ')+(X.setup?' '+X.setup.h+': '+X.setup.items.map(function(T){ return T.t; }).join(', ')+'.':'');")
d = drep(d, '<script>/* mock-up 5.68: the guide sets the look chosen in Settings */',
         '<style>\n' + (HERE / 'setup.css').read_text(encoding='utf-8') + '</style>\n'
         "<script>addEventListener('keydown',function(e){ if(/^(Tab|Arrow|Enter| )/.test(e.key)) document.documentElement.classList.add('kb'); },true);</script>\n"
         '<script>/* mock-up 5.68: the guide sets the look chosen in Settings */')
# going back from an answer forgets it, so coming back from a page chosen on the question opens the question, not the old answer
d = drep(d, " if(answering()){ endOf(QP); return; }", " if(answering()){ A=null; endOf(QP); return; }   // 6.06: the answer is left")
d = drep(d, "else if(answering()) endOf(QP); else if(asking()) backOnAsk();", "else if(answering()){ A=null; endOf(QP); } else if(asking()) backOnAsk();")
d = drep(d, "if(e.target.closest('[data-act=\"again\"]')){ endOf(QP); return; }", "if(e.target.closest('[data-act=\"again\"]')){ A=null; endOf(QP); return; }")
assert d.count('/*GMFONTS*/') == 1 and '@font-face' not in d
t = '<script type="application/json" id="nhs-doc">'; a = s.index(t); b = s.index('</script>', a) + 9
s = s[:b] + '<script type="application/json" id="app-doc">' + json.dumps(d, ensure_ascii=False).replace('</', '<\\/') + '</script>' + s[b:]

# ---------- 2. the guide ----------
rep('html.nls-pres #app #s5-2{visibility:hidden!important}\n',
    'html.nls-pres #app #s5-2{visibility:hidden!important}\n'
    '/* 6.06: Help with the App (App problems) is a presentation */\n'
    '#app-ov{position:fixed;left:0;right:0;top:0;height:100vh;height:100dvh;z-index:2147483000;display:none;background:#07111B;\n'
    '  padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left);box-sizing:border-box}\n'
    '#app-ov.on{display:block}\n'
    '#app-ov iframe{display:block;width:100%;height:100%;border:0;background:#07111B}\n'
    'html.app-ov-open,html.app-ov-open body{overflow:hidden!important}\n'
    'html.app-pres #app #s4-gm{visibility:hidden!important}\n'
    'html[data-skin="pro"] #app-ov,html[data-skin="pro"] #app-ov iframe{background:#EEF5FA}\n')
rep('#sig-ov,#nls-ov{opacity:0;transition:opacity .2s ease}', '#sig-ov,#nls-ov,#app-ov{opacity:0;transition:opacity .2s ease}')
rep('#sig-ov.gm-shown,#nls-ov.gm-shown{opacity:1}', '#sig-ov.gm-shown,#nls-ov.gm-shown,#app-ov.gm-shown{opacity:1}')
rep('#sig-ov,#nls-ov,#gm-curtain{transition:none!important}', '#sig-ov,#nls-ov,#app-ov,#gm-curtain{transition:none!important}')
rep("  chooser({sec:'s5-2',doc:'nls-doc',ov:'nls-ov',cls:'nls-pres',label:'NHS login Support',go:[],done:'back'});",
    "  chooser({sec:'s5-2',doc:'nls-doc',ov:'nls-ov',cls:'nls-pres',label:'NHS login Support',go:[],done:'back'});\n"
    "  // from 6.06: Help with the App (App problems): the problems, then Getting set up (Install the App, Add to Home Screen)\n"
    "  chooser({sec:'s4-gm',doc:'app-doc',ov:'app-ov',cls:'app-pres',label:'Help with the App',go:['s5-hv','inst','a2hs'],\n"
    "    back:['s5-hv','inst','inst-1','inst-3','inst-4','inst-6','inst-7-tip','a2hs']});")
rep('IDS=["wel", "tsh", "sup", "nhs", "chk", "gmd", "hvt", "bys", "hsi", "sig", "nls"], PRESPAGE={intro:1,how:1,hv:1,signin:1,\'s5-2\':1,',
    'IDS=["wel", "tsh", "sup", "nhs", "chk", "gmd", "hvt", "bys", "hsi", "sig", "nls", "app"], PRESPAGE={intro:1,how:1,hv:1,signin:1,\'s5-2\':1,\'s4-gm\':1,')

# ---------- revision history: a mock-up row above the 6.05 row ----------
a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.05</span>')
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">15 Dec 2026</span>'
       '<span class="rv5-p">Mock-up: App problems in the new design, as Help with the App: three things to know, then What’s '
       'happening? (the account holder, details don’t match, no Activation Link) and What to do; Install the App and Add to '
       'Home Screen set apart under Getting set up</span></span></div></li>')
s = s[:a] + ROW + s[a:]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
