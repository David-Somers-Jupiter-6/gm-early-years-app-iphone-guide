"""6.04 (mock-up, from the 6.03 trial). David, 15 Dec 2026:
1. "before I even entered the page ... Let's sign in, it says all done ... it's saving what you've done from previous instances
   rather than the current instance ... I really like the fact that it updates ... But when you first go in there, you don't
   want it to do that ... because it's not accurate."
   The Done ticks were kept on the iPhone for good (localStorage 'gmey-stages'). Now they are kept for this visit only
   (sessionStorage, same key): opening the guide afresh (a new Safari tab, or the Home Screen app started again) begins with
   no ticks; moving around within the visit, and going back to Let's sign in, keeps them. The old, lasting copy is removed
   when the guide opens.
2. "add to home screen ... once you've added it, it doesn't show the information. I want it to show the information anyway,
   because you don't know what you don't know."
   Opened from the Home Screen, Add to Home Screen now shows the steps as well: a short green line in place of the opening
   sentence says the guide is already on the Home Screen, then the same steps as in Safari.

Writes preview/mockup-6.04.html and releases/GM_Early_Years_App_iPhone_v6.04.html. Trial (6.03) and live (5.63) unchanged.
usage: python3 scripts/make604.py releases/GM_Early_Years_App_iPhone_v6.03.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '6.04', '6.03'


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

# ---------- 1. the Done ticks belong to this visit ----------
rep("(function(){ var KEY='gmey-stages';\n",
    "(function(){ var KEY='gmey-stages';\n"
    " /* 6.04: kept for this visit only (sessionStorage), so a new visit starts with no ticks; the lasting copy (5.92-6.03) is removed */\n"
    " try{ localStorage.removeItem(KEY); }catch(err){}\n")
rep("  var x=null; try{ x=JSON.parse(localStorage.getItem(KEY)||'null'); }catch(err){} if(!x||x.v!==1) x={v:1};",
    "  var x=null; try{ x=JSON.parse(sessionStorage.getItem(KEY)||'null'); }catch(err){} if(!x||x.v!==1) x={v:1};")
rep("  try{ localStorage.setItem(KEY,JSON.stringify(x)); }catch(err){} });",
    "  try{ sessionStorage.setItem(KEY,JSON.stringify(x)); }catch(err){} });")
d = get('sig-doc')
d = drep(d, "function stages(){ try{ var x=JSON.parse(localStorage.getItem('gmey-stages')||'null');",
            "function stages(){ try{ var x=JSON.parse(sessionStorage.getItem('gmey-stages')||'null');   /* 6.04: this visit only */")
d = drep(d, "try{ localStorage.setItem('gmey-stages',JSON.stringify(x)); }catch(e){}",
            "try{ sessionStorage.setItem('gmey-stages',JSON.stringify(x)); }catch(e){}")
d = drep(d, "The guide keeps the result in localStorage 'gmey-stages'", "The guide keeps the result for this visit (6.04: sessionStorage) in 'gmey-stages'")
assert 'localStorage' not in re.sub(r'/\*.*?\*/', '', d, flags=re.S).replace("localStorage.getItem('gmey-skin')", ''), 'sig-doc still uses localStorage'
put('sig-doc', d)
assert s.count("localStorage.getItem('gmey-stages')") == 0 and s.count("localStorage.setItem('gmey-stages'") == 0

# ---------- 2. Add to Home Screen shows its steps from the Home Screen too ----------
rep("html.ah-home #app #a2hs :is(.ah-steps,.ah-safari,.ah-lead):not(:is(.v5,.vpx) *){display:none}",
    "html.ah-home #app #a2hs :is(.ah-safari,.ah-lead):not(:is(.v5,.vpx) *){display:none}   /* 6.04: the steps show here too */")
rep('<p><strong>This guide is on your Home Screen.</strong> You are using it now, so there is nothing more to do.</p>',
    '<p><strong>This guide is already on your Home Screen.</strong> Here is how it was done, if you ever need it again.</p>')

# ---------- revision history: a mock-up row above the 6.03 row ----------
a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.03</span>')
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">15 Dec 2026</span>'
       '<span class="rv5-p">Mock-up: Let’s sign in’s Done ticks are kept for this visit only, so a new visit starts without them; '
       'Add to Home Screen shows its steps even when the guide is already on the Home Screen</span></span></div></li>')
s = s[:a] + ROW + s[a:]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
