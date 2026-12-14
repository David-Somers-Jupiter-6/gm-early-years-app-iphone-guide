"""5.94 (mock-up, from 5.93): NHS login Support in the new design. David, 14 Dec 2026: "Update the NHS login Support team page."
The page (s5-2, "NHS login Support team") was still in the old page style: a title box, a line of text and a list of four
links. Its partner, GM Early Years App Support, became a presentation in 5.66. Now NHS login Support is one too, in the same
design (both looks, the heading in capitals with its ring, Contents at the top right, the one bar), with GM Early Years App
Support's answer card: "NHS login has its own Help Centre and support team." / "Each link below opens the NHS login website."
/ "The GMDP Support Team can't see or change NHS login accounts." and the four links as tiles (Help Centre, Contact NHS login
Support, Change your email or mobile, Set up an NHS login). Done and Back go back to where you came from.
It is a new doc #nls-doc (overlay #nls-ov, html.nls-pres), made from #gmd-doc with: `W_.start` (the answer shown at once),
Back on it sends `back`, extra fitting levels `nost` and `nook`, the keyboard ring only under `html.kb`. The guide's chooser() learns done:'back' (Done = where you came from).
Writes preview/mockup-5.94.html and releases/GM_Early_Years_App_iPhone_v5.94.html. Trial (5.89) and live (5.63) stay.
usage: python3 scripts/make594.py releases/GM_Early_Years_App_iPhone_v5.93.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
HERE = ROOT / 'scripts' / 'present594'
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.94', '5.93'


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
for d_id in ('wel-doc', 'tsh-doc', 'sup-doc', 'nhs-doc', 'chk-doc', 'gmd-doc', 'hvt-doc', 'sig-doc'):
    d = get(d_id); assert d.count(f' · {OLD} · ') == 1, d_id
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d); put(d_id, d)

# ---------- 1. the new doc, from GM Early Years App Support's ----------
d = get('gmd-doc')


def drep(a, b, n=1):
    global d
    assert d.count(a) == n, ('nls', a[:90], d.count(a)); d = d.replace(a, b)


drep(f'<title>GM Early Years App Support · {V} · GM Early Years App iPhone guide</title>', f'<title>NHS login Support · {V} · GM Early Years App iPhone guide</title>')
a = d.index('var W_='); b = d.index('\n', a); assert d[b - 1] == ';'
d = d[:a] + 'var W_=' + json.dumps(json.loads((HERE / 'words-nls.json').read_text(encoding='utf-8')), ensure_ascii=False) + ';' + d[b:]
# the answer card is shown at once (there is no question before it)
drep("var Q='main', QB=[], A=null, ANS=-1, QP=-1;", "var Q='main', QB=[], A=W_.start||null, ANS=-1, QP=-1;   // 5.94: W_.start = the answer shown at once")
drep("function home(){ tcStop(true); ppStop(); setPlay(true); prog=0; Q='main'; QB=[]; A=null;", "function home(){ tcStop(true); ppStop(); setPlay(true); prog=0; Q='main'; QB=[]; A=W_.start||null;")
# Back on it: where you came from (there is no question to go back to)
drep(" if(answering()){ endOf(QP); return; }", " if(answering()){ if(QP>=0) endOf(QP); else if(EMBED) tell({act:'back'}); return; }")
# smaller iPhones: closer together, then without the line about the website, then the links' titles only
drep("function fitAns(sc){ var avail=H-parseFloat(sc.style.top||0)-12, L=['','tighta','nosm'];", "function fitAns(sc){ var avail=H-parseFloat(sc.style.top||0)-12, L=['','tighta','nost','nook','nosm'];")
drep("L.forEach(function(c){ if(c) sc.classList.remove(c); });", "L.forEach(function(c){ if(c) sc.classList.remove(c); });")
drep('var HEADS=[', 'var HEADS=["NHS login Support", ')
drep('<script>/* mock-up 5.68: the guide sets the look chosen in Settings */', '<style>\n' + (HERE / 'nls.css').read_text(encoding='utf-8') + '</style>\n'
     "<script>addEventListener('keydown',function(e){ if(/^(Tab|Arrow|Enter| )/.test(e.key)) document.documentElement.classList.add('kb'); },true);</script>\n"
     '<script>/* mock-up 5.68: the guide sets the look chosen in Settings */')
t = '<script type="application/json" id="gmd-doc">'; a = s.index(t); b = s.index('</script>', a) + 9
s = s[:b] + '<script type="application/json" id="nls-doc">' + json.dumps(d, ensure_ascii=False).replace('</', '<\\/') + '</script>' + s[b:]

# ---------- 2. the guide ----------
rep('html.sig-pres #app #signin{visibility:hidden!important}\n',
    'html.sig-pres #app #signin{visibility:hidden!important}\n'
    '/* 5.94: NHS login Support is a presentation */\n'
    '#nls-ov{position:fixed;left:0;right:0;top:0;height:100vh;height:100dvh;z-index:2147483000;display:none;background:#07111B;\n'
    '  padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left);box-sizing:border-box}\n'
    '#nls-ov.on{display:block}\n'
    '#nls-ov iframe{display:block;width:100%;height:100%;border:0;background:#07111B}\n'
    'html.nls-ov-open,html.nls-ov-open body{overflow:hidden!important}\n'
    'html.nls-pres #app #s5-2{visibility:hidden!important}\n'
    'html[data-skin="pro"] #nls-ov,html[data-skin="pro"] #nls-ov iframe{background:#EEF5FA}\n')
rep('#hvt-ov,#bys-ov,#hsi-ov,#sig-ov{opacity:0;transition:opacity .2s ease}', '#hvt-ov,#bys-ov,#hsi-ov,#sig-ov,#nls-ov{opacity:0;transition:opacity .2s ease}')
rep('#hsi-ov.gm-shown,#sig-ov.gm-shown{opacity:1}', '#hsi-ov.gm-shown,#sig-ov.gm-shown,#nls-ov.gm-shown{opacity:1}')
rep('#hsi-ov,#sig-ov,#gm-curtain{transition:none!important}', '#hsi-ov,#sig-ov,#nls-ov,#gm-curtain{transition:none!important}')
rep("      else if(m.act==='done'){ if(o.done) location.hash='#'+o.done; else leaveBy('.bnav .nav-next'); }",
    "      else if(m.act==='done'){ if(o.done==='back'){ if(origin&&origin!==o.sec&&d.getElementById(origin)) location.hash='#'+origin; else leaveBy('.bnav .nav-back'); }   // 5.94: done:'back' = where you came from\n"
    "        else if(o.done) location.hash='#'+o.done; else leaveBy('.bnav .nav-next'); }")
rep("  chooser({sec:'signin',doc:'sig-doc',ov:'sig-ov',cls:'sig-pres',label:'Help me sign in',go:['bys','s3'],next:'bys'});",
    "  chooser({sec:'signin',doc:'sig-doc',ov:'sig-ov',cls:'sig-pres',label:'Help me sign in',go:['bys','s3'],next:'bys'});\n"
    "  // from 5.94: NHS login Support (one screen; Done and Back: where you came from)\n"
    "  chooser({sec:'s5-2',doc:'nls-doc',ov:'nls-ov',cls:'nls-pres',label:'NHS login Support',go:[],done:'back'});")
rep('IDS=["wel", "tsh", "sup", "nhs", "chk", "gmd", "hvt", "bys", "hsi", "sig"], PRESPAGE={intro:1,how:1,hv:1,signin:1,',
    'IDS=["wel", "tsh", "sup", "nhs", "chk", "gmd", "hvt", "bys", "hsi", "sig", "nls"], PRESPAGE={intro:1,how:1,hv:1,signin:1,\'s5-2\':1,')

m = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.93</span>', s); assert m
s = s[:m.start()] + (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">14 Dec 2026</span>'
    '<span class="rv5-p">Mock-up: NHS login Support in the new design, in both looks, like GM Early Years App Support: who can help, '
    'that the GMDP Support Team can’t see NHS login accounts, and the four NHS login links</span></span></div></li>') + s[m.start():]
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
