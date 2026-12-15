"""5.99 (mock-up, from the 5.98 trial). David, 15 Dec 2026, on what comes after Your Health Visiting team:
"I'm trying to get away from it just being a problem rather than just being this is how you do it ... Are you ready to sign
into your account? ... really professional, really clear and easy to use."  Then: "mock-up the new changes".

1. Your Health Visiting team finds the team first. Part 1 is "Find your team" with two lines (who they are, then what to do:
   choose your area, then your team). What they can do moves to the card, where it is about *your* team.
2. The card (from the start of the guide only; from Support Contacts it stays as it is): the line under the heading says
   "Here if you need them"; the line above the number says what they can do (a new Activation Link, a new email or mobile
   number), with a tick, in place of "If you need to call them, tap the number below."
3. The next step is said plainly: on the card the bar's right button is Next (not Done), and the line above the bar says
   "Up next  Let's sign in" (in place of the team's name, which is on the card).
4. Help me sign in is called Let's sign in. It starts "You're ready to sign in. It takes two short stages." (was "Most
   sign-in problems come from a few simple things"), and ends "If anything doesn't work, we'll show you what to do".

Writes preview/mockup-5.99.html and releases/GM_Early_Years_App_iPhone_v5.99.html. Trial (5.98) and live (5.63) unchanged.
usage: python3 scripts/make599.py releases/GM_Early_Years_App_iPhone_v5.98.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.99', '5.98'
LS = 'Let’s sign in'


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

# every presentation sizes its headings from the same list: Part 1's heading is now Find your team
for d_id in DOCS:
    d = get(d_id)
    if '"App Support", "Who can help"' in d: put(d_id, drep(d, '"App Support", "Who can help"', '"App Support", "Find your team"'))

# ---------- 1-3: Your Health Visiting team ----------
d = get('hvt-doc')
d = drep(d, "pts:[['people','Your [Health Visiting team] set up your GM Early Years App account.'],\n"
            "  ['badge','They can update your account and send you a new [Activation Link].'],\n"
            "  ['pin','Each area has its own teams. First choose [your area, then your team].'],\n"
            "  ['call','You will then see their number and address. [Tap the number to call].']],",
         "pts:[['people','First, let’s find your [Health Visiting team]. They set up your account.'],\n"
         "  ['pin','Choose [your area], then [your team]. We’ll show you how to contact them.']],   // 5.99: what they can do is on the card")
d = drep(d, "parts:[{tk:'Part 1',title:'Who can help',bar:'Part 1 of 3'}", "parts:[{tk:'Part 1',title:'Find your team',bar:'Part 1 of 3'}")
d = drep(d, "keep:'How to contact them'", "keep:'Here if you need them'")
d = drep(d, "tap:{start:'If you need to call them, tap the number below.',",
            "tap:{start:'They can send you a new [Activation Link], or change your [email or mobile number].',")
d = drep(d, "maps:'Open in Maps',", "maps:'Open in Maps',upnext:['Up next','" + LS + "'],")
# the line above the number: a tick and what they can do (start), or the arrow down to the number (Support Contacts)
d = drep(d, '<p class="tap">\'+svg(DOWN)+\'<span>\'+esc(W_.tap.start)+\'</span></p>',
            '<p class="tap">\'+svg(DOWN,\'i-dn\')+svg(TICK,\'i-ok\')+\'<span></span></p>')
d = drep(d, "$('.tap span').textContent=W_.tap[CTX];",
            "$('.tap span').innerHTML=esc(W_.tap[CTX]).replace(/\\[([^\\]]+)\\]/g,'<mark>$1</mark>');")
# Next, not Done, when the guide goes on to Let's sign in
d = drep(d, "nn.classList.toggle('dn',w.k==='card'); $('span',nn).textContent=w.k==='card'?'Done':'Next';",
            "var dn=w.k==='card'&&CTX==='support'; nn.classList.toggle('dn',dn); $('span',nn).textContent=dn?'Done':'Next';   // 5.99: from the start, the card's Next goes on to Let's sign in")
d = drep(d, "pgt.innerHTML='<b>'+esc(W_.parts[p].bar)+'</b>'+(p===3&&S.a&&S.t!=null?esc(TEAMS[S.a].teams[S.t].name):esc(W_.parts[p].title));",
            "pgt.classList.toggle('up',p===3&&CTX!=='support');\n pgt.innerHTML=p===3&&CTX!=='support'?'<b>'+esc(W_.upnext[0])+'</b><span>'+esc(W_.upnext[1])+'</span>':   // 5.99: the next step, said plainly\n"
            " '<b>'+esc(W_.parts[p].bar)+'</b>'+(p===3&&S.a&&S.t!=null?esc(TEAMS[S.a].teams[S.t].name):esc(W_.parts[p].title));")
d = drep(d, "function setCtx(c){ c=c==='support'?'support':'start'; if(c===CTX) return; CTX=c; Z.hvp.classList.toggle('ctx-support',CTX==='support'); fit(); if(P===3) setSub(subOf(3),false); }",
            "function setCtx(c){ c=c==='support'?'support':'start'; if(c===CTX) return; CTX=c; Z.hvp.classList.toggle('ctx-support',CTX==='support'); fit(); if(P===3) setSub(subOf(3),false); bar(); ctl(); }")
d = drep(d, "#hvp:not(.ctx-support) .say{display:none}",
         "#hvp:not(.ctx-support) .say{display:none}\n"
         "/* 5.99: the line above the number: from the start, a tick and what the team can do; from Support Contacts, the arrow down to the number */\n"
         "#hvp:not(.ctx-support) .tap .i-dn,#hvp.ctx-support .tap .i-ok{display:none}\n"
         ".tap mark{color:#13202B;background:var(--hl);border-radius:.18em;padding:0 .06em;margin:0 -.06em;-webkit-box-decoration-break:clone;box-decoration-break:clone}\n"
         "#pg .t.up span{font-weight:700}")
assert 'function ctl(' in d and 'function bar(' in d
put('hvt-doc', d)

# ---------- 4: Let's sign in ----------
d = get('sig-doc')
d = drep(d, '<title>Help me sign in · ', f'<title>{LS} · ')
d = drep(d, '"title": "Help me sign in", "parts": [{"tk": "Help me sign in", "title": "Help me sign in"',
            f'"title": "{LS}", "parts": [{{"tk": "{LS}", "title": "{LS}"')
d = drep(d, '"lead": "Most sign-in problems come from a few simple things. So [we check those first]."',
            '"lead": "You’re ready to sign in. It takes [two short stages]."')
d = drep(d, '"help": "Stuck at any point? We’ll show you what to do, and who can help."',
            '"help": "If anything doesn’t work, we’ll show you what to do, and who can help."')
d = drep(d, '"Help me sign in"', f'"{LS}"')   # its heading list
put('sig-doc', d)
rep('data-sec="Section 3 · Help me sign in" data-title="Help me sign in" aria-label="Help me sign in"',
    f'data-sec="Section 3 · {LS}" data-title="{LS}" aria-label="{LS}"')
rep('<h1 class="eyt-h" tabindex="-1">Help me sign in</h1>', f'<h1 class="eyt-h" tabindex="-1">{LS}</h1>')
rep('<p class="lead bys-lead">Most sign-in problems come from a few simple things. We check those first, then show you each sign-in screen.</p>',
    '<p class="lead bys-lead">You’re ready to sign in. It takes two short stages: 5 quick checks, then each sign-in screen in turn.</p>')
rep("label:'Help me sign in',go:['bys','s3']", f"label:'{LS}',go:['bys','s3']")

# ---------- revision history: a mock-up row above the 5.98 row ----------
a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">5.98</span>')
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">15 Dec 2026</span>'
       '<span class="rv5-p">Mock-up: Your Health Visiting team finds your team first; its card says what they can do and that '
       'they are here if you need them, and the next step is said plainly (Up next: Let’s sign in); Help me sign in is called '
       'Let’s sign in and starts “You’re ready to sign in.”</span></span></div></li>')
s = s[:a] + ROW + s[a:]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
