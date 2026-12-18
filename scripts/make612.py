"""6.12 (mock-up, from the 6.11 trial). David, 18 Dec 2026: "the old format for the help pages was a lot clearer. The new
format for the help pages is so busy, I don't think you can see the wood for the trees ... I want to keep them the way they
were previously ... the page for troubleshooting needs to be clear like the previous version ... static, and ... in what the
issue is, who can help, what to do next ... both the NHS login page, the GM Early Years app page, and it should be GM Early
Years app, not just app ... the selection at the top ... before you check, and the sign in page."
His answers: the top row is the **Sign-in troubleshooter**; Check your NHS login also goes back to its step pages; the App
page is called **GM Early Years App**.

Troubleshooting is fixed pages again, whatever the look in Settings:
 - Troubleshooting (s4), NHS login problems (s4-nhs), GM Early Years App (s4-gm) and Check your NHS login (step-a, then
   its step pages) no longer open presentations. Their chooser() calls, their four presentations (tsh-doc, nhs-doc,
   chk-doc, app-doc: about 0.75 MB), their hiding rules, their IDS and PRESPAGE entries (the curtain) are removed.
   Every help page reached from them was already a fixed page with The issue / Who can help / What to do.
 - Troubleshooting's list: Sign-in troubleshooter ("5 quick checks, then sign in step by step", to Let's sign in with its
   two stages) in place of Before you sign in; GM Early Years App ("Account, Activation Link, installing") in place of
   App problems; Still need help? "Contact GM Early Years App Support" (was the GMDP Support Team).
 - App problems is called GM Early Years App: its title box, and the stage line on its eight help pages
   ("Stage 3 · GM Early Years App"); Contents: "NHS login and GM Early Years App".
 - Still need help? (s4-help): Who can help **GM Early Years App Support**; "Email GM Early Years App Support".
Nothing moves on any page. The other presentations, and Classic pages in Settings, are unchanged.
Writes preview/mockup-6.12.html and releases/GM_Early_Years_App_iPhone_v6.12.html. Trial 6.11, live 5.63.
usage: python3 scripts/make612.py releases/GM_Early_Years_App_iPhone_v6.11.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '6.12', '6.11'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


def get(i):
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); return json.loads(s[a:s.index('</script>', a)])


def put(i, h):
    global s
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); b = s.index('</script>', a)
    s = s[:a] + json.dumps(h, ensure_ascii=False).replace('</', '<\\/') + s[b:]


def span(i):
    m = re.search(r'<section class="screen[^"]*" id="%s"' % re.escape(i), s); assert m, i
    a = m.start(); b = s.find('<section class="screen', a + 10); return a, (b if b > 0 else len(s))


def secrep(i, a, b, n=1):
    global s
    x, y = span(i); t = s[x:y]; assert t.count(a) == n, (i, a[:80], t.count(a)); s = s[:x] + t.replace(a, b) + s[y:]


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

# ---------- 1. Troubleshooting's pages are fixed pages: their presentations go ----------
rep("  chooser({sec:'s4',doc:'tsh-doc',ov:'tsh-ov',cls:'tsh-pres',label:'Troubleshooting',go:['bys','s4-nhs','s4-gm','s4-help']});\n",
    "  // 6.12: Troubleshooting, NHS login problems, GM Early Years App and Check your NHS login are fixed pages again (no presentation)\n")
rep("  // from 5.64: Help with NHS login (coming back from the check steps, NHS login Support or your Health Visiting team: where you were)\n"
    "  chooser({sec:'s4-nhs',doc:'nhs-doc',ov:'nhs-ov',cls:'nhs-pres',label:'Help with NHS login',go:['step-a','s5-2','s5-hv'],\n"
    "    back:['step-a','step-c','step-d','step-e','step-f','step-g','step-h','step-h-tip','s5-2','s5-hv']});\n"
    "  // from 5.65: Check your NHS login (Done: back to Help with NHS login)\n"
    "  chooser({sec:'step-a',doc:'chk-doc',ov:'chk-ov',cls:'chk-pres',label:'Check your NHS login',go:['s5-hv','s5-2','hsi'],done:'s4-nhs',next:'s4-nhs',\n"
    "    back:['s5-hv','s5-2','s3']});\n", "")
rep("  // from 6.06: Help with the App (App problems): the problems, then Getting set up (Install the App, Add to Home Screen)\n"
    "  chooser({sec:'s4-gm',doc:'app-doc',ov:'app-ov',cls:'app-pres',label:'Help with the App',go:['s5-hv','inst','a2hs'],\n"
    "    back:['s5-hv','inst','inst-1','inst-3','inst-4','inst-6','inst-7-tip','a2hs']});\n", "")
for d_id in ('tsh-doc', 'nhs-doc', 'chk-doc', 'app-doc'):
    t = f'<script type="application/json" id="{d_id}">'; assert s.count(t) == 1, d_id
    a = s.index(t); b = s.index('</script>', a) + len('</script>')
    if s[b:b + 1] == '\n': b += 1
    s = s[:a] + s[b:]
rep('IDS=["wel", "tsh", "sup", "nhs", "chk", "gmd", "hvt", "bys", "hsi", "sig", "nls", "app"], '
    "PRESPAGE={intro:1,how:1,hv:1,signin:1,'s5-2':1,'s4-gm':1,s4:1,'s4-nhs':1,'step-a':1,s5:1,'s5-gmdp':1,'s5-hv':1,bys:1,s3:1};",
    'IDS=["wel", "sup", "gmd", "hvt", "bys", "hsi", "sig", "nls"], '
    "PRESPAGE={intro:1,how:1,hv:1,signin:1,'s5-2':1,s5:1,'s5-gmdp':1,'s5-hv':1,bys:1,s3:1};   // 6.12: not Troubleshooting's pages")
for r in ('html.app-pres:not([data-skin="classic"]) #app #s4-gm{visibility:hidden!important}',
          'html.chk-pres:not([data-skin="classic"]) #app #step-a{visibility:hidden!important}',
          'html.nhs-pres:not([data-skin="classic"]) #app #s4-nhs{visibility:hidden!important}'):
    rep(r, '')
rep('html.tsh-pres:not([data-skin="classic"]) #app #s4,html.sup-pres:not([data-skin="classic"]) #app #s5{visibility:hidden!important}',
    'html.sup-pres:not([data-skin="classic"]) #app #s5{visibility:hidden!important}')

# ---------- 2. Troubleshooting's list ----------
secrep('s4', '<a class="li " href="#bys">', '<a class="li " href="#signin">')
secrep('s4', '<span class="ti">Before you sign in</span><span class="de">Not sure what is wrong? Do the 5 checks</span>',
             '<span class="ti">Sign-in troubleshooter</span><span class="de">5 quick checks, then sign in step by step</span>')
secrep('s4', '<span class="ti">App problems</span><span class="de">GM Early Years App: account, Activation Link, installing</span>',
             '<span class="ti">GM Early Years App</span><span class="de">Account, Activation Link, installing</span>')
secrep('s4', '<span class="de">Contact the GMDP Support Team</span>', '<span class="de">Contact GM Early Years App Support</span>')

# ---------- 3. App problems is called GM Early Years App ----------
secrep('s4-gm', 'data-title="App problems" aria-label="App problems"', 'data-title="GM Early Years App" aria-label="GM Early Years App"')
secrep('s4-gm', '<h1 class="eyt-h" tabindex="-1">App problems</h1>', '<h1 class="eyt-h" tabindex="-1">GM Early Years App</h1>')
for i in ('s4-who', 's4-2', 's4-1b', 's4-problems', 's4-activation', 's4-activation-2', 'inst', 'a2hs'):
    secrep(i, '<span class="st-n">Stage 3 · </span>App problems</span>', '<span class="st-n">Stage 3 · </span>GM Early Years App</span>')
secrep('contents', '<span class="ti">3 · Troubleshooting</span><span class="de">NHS login and App problems</span>',
                   '<span class="ti">3 · Troubleshooting</span><span class="de">NHS login and GM Early Years App</span>')

# ---------- 4. Still need help? names the team as the rest of the guide does ----------
secrep('s4-help', '<p><span class="sub">Who can help</span><b>GMDP Support Team</b></p>',
                  '<p><span class="sub">Who can help</span><b>GM Early Years App Support</b></p>')
secrep('s4-help', '<span>Email GMDP Support<br>', '<span>Email GM Early Years App Support<br>')

# ---------- revision history ----------
a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.11</span>')
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">18 Dec 2026</span>'
       '<span class="rv5-p">Mock-up: Troubleshooting is clear fixed pages again (Troubleshooting, NHS login problems, GM Early '
       'Years App, Check your NHS login), each problem set out as The issue, Who can help, What to do; the Sign-in '
       'troubleshooter is at the top of the list</span></span></div></li>')
s = s[:a] + ROW + s[a:]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
