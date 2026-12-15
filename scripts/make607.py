"""6.07 (mock-up, from mock-up 6.06). David, 15 Dec 2026: "Update Find your team in contacts to be the same as find your
team in the before you start section".

Your Health Visiting team opened from Support Contacts (page s5-hv, CTX 'support') now shows the same card as from the
start of the guide (page hv):
 - the line under the heading is "Here if you need them" (was "Call them for help");
 - no "Say you need help signing in to the GM Early Years App." line under the phone (so the card is the same, and long
   team names are no longer shortened to make room for it);
 - the same line above the buttons, saying what to do next, and the same yellow ring: here "When you're ready, tap Done to
   go back." on the green Done (the start keeps "When you're ready, tap Next to sign in." on Next).
Done now goes back to where you came from (Support Contacts, or the page you were on for a side trip). It went on to the
next page, NHS login Support, which did not match "Done".
Part 1 Find your team, the area and the team questions were already the same.

Writes preview/mockup-6.07.html and releases/GM_Early_Years_App_iPhone_v6.07.html. Trial (6.03) and live (5.63) unchanged.
usage: python3 scripts/make607.py releases/GM_Early_Years_App_iPhone_v6.06.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '6.07', '6.06'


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

# ---------- the team presentation: one card, both ways in ----------
d = get('hvt-doc')
d = drep(d, "help:'Call them for help'", "help:'Here if you need them'")   # 6.07: as from the start
d = drep(d, "upnext:'When you’re ready, tap [Next] to sign in.',",
            "upnext:'When you’re ready, tap [Next] to sign in.',upback:'When you’re ready, tap [Done] to go back.',   // 6.07: from Support Contacts\n ")
d = drep(d, "#hvp:not(.ctx-support) .say{display:none}", ".say{display:none}   /* 6.07: not from Support Contacts either: the card is the same both ways in */")
d = drep(d, "(CTX==='support'?W_.say+' ':'')", "''")
d = drep(d, "(CTX==='support'?'':' '+plain(W_.upnext))", "' '+plain(CTX==='support'?W_.upback:W_.upnext)")
d = drep(d, "pgt.classList.toggle('up',p===3&&CTX!=='support');", "pgt.classList.toggle('up',p===3);")
d = drep(d, "pgt.innerHTML=p===3&&CTX!=='support'?esc(W_.upnext)", "pgt.innerHTML=p===3?esc(CTX==='support'?W_.upback:W_.upnext)")
d = drep(d, "cueSet(w.k==='card'&&CTX!=='support');", "cueSet(w.k==='card');")
put('hvt-doc', d)

# ---------- the guide: Done from Support Contacts goes back ----------
rep("    else if(m.act==='done') leaveBy('.bnav .nav-next');\n    else if(m.act==='leave') leaveBy(owner&&owner.classList.contains('trip')?'.bnav .trip-done':'.bnav .nav-back');",
    "    else if(m.act==='done') leaveBy(ctxOf(owner)==='support'?(owner.classList.contains('trip')?'.bnav .trip-done':'.bnav .nav-back'):'.bnav .nav-next');   // 6.07: Done from Support Contacts goes back\n"
    "    else if(m.act==='leave') leaveBy(owner&&owner.classList.contains('trip')?'.bnav .trip-done':'.bnav .nav-back');")

# ---------- revision history: a mock-up row above the 6.06 row ----------
a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.06</span>')
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">15 Dec 2026</span>'
       '<span class="rv5-p">Mock-up: Your Health Visiting team from Support Contacts shows the same card as from the start '
       '(Here if you need them, no extra line, what to do next above the buttons, Done ringed); Done goes back</span></span></div></li>')
s = s[:a] + ROW + s[a:]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
