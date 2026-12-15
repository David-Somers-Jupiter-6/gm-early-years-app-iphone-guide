"""6.05 (mock-up, from mock-up 6.04): the two fonts are kept once, not eleven times. Nothing on screen changes.
Each of the eleven presentations carried its own copy of the guide's two fonts (Source Sans 3 and Montserrat, about 100 KB
together), so the guide was 4.96 MB, close to the 5 MB that validate_site.py allows. A new presentation (App problems, asked
for by David on 15 Dec 2026) would have taken it over.
Now each presentation has a marker /*GMFONTS*/ where its fonts were, and the guide's window.gmSkin(), which every
presentation already passes through as it is loaded (all five `fr.srcdoc=` lines), puts in the same two @font-face rules,
taken once from the guide's own <style>. The fonts, and so every screen, are exactly the same.
Writes preview/mockup-6.05.html and releases/GM_Early_Years_App_iPhone_v6.05.html. Trial (6.03) and live (5.63) unchanged.
usage: python3 scripts/make605.py releases/GM_Early_Years_App_iPhone_v6.04.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '6.05', '6.04'
before = len(s)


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
DOCS = re.findall(r'<script type="application/json" id="([a-z]+-doc)">', s)
n = 0
for d_id in DOCS:
    d = get(d_id)
    if f' · {OLD} · ' not in d and f"'{OLD}'" not in d: continue
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d); put(d_id, d); n += 1
assert n >= 9, n

# ---------- the guide's own copy of the two fonts ----------
outside = re.sub(r'<script type="application/json" id="[a-z]+-doc">.*?</script>', '', s, flags=re.S)
FF = re.findall(r"@font-face\{font-family:'(?:Source Sans 3|Montserrat)'[^}]*\}", outside)
assert len(FF) == 2, len(FF)

# ---------- each presentation: its fonts become a marker ----------
for d_id in DOCS:
    d = get(d_id)
    a, b = d.index(FF[0]), d.index(FF[1])
    assert d.count(FF[0]) == 1 and d.count(FF[1]) == 1 and b > a, d_id
    mid = d[a + len(FF[0]):b]
    assert mid.strip() == '', (d_id, mid[:80])   # the two rules sit together
    d = d[:a] + '/*GMFONTS*/' + d[b + len(FF[1]):]
    put(d_id, d)

# ---------- gmSkin puts them back as each presentation is loaded ----------
rep("window.gmSkin=function(h){ return R.getAttribute('data-skin')==='pro'?String(h).replace(/<html\\b/i,'<html data-skin=\"pro\"'):h; };",
    "var GMF=null;   /* 6.05: the presentations' two fonts, kept once: taken from the guide's own <style> the first time they are needed */\n"
    " function gmFonts(){ if(GMF!==null) return GMF; var got={}, out=[]; try{ [].forEach.call(document.querySelectorAll('style'),function(st){\n"
    "  (st.textContent.match(/@font-face\\{font-family:'(?:Source Sans 3|Montserrat)'[^}]*\\}/g)||[]).forEach(function(r){ var f=r.slice(24,r.indexOf(\"'\",24)); if(!got[f]){ got[f]=1; out.push(r); } }); }); }catch(e){}\n"
    "  GMF=out.join('\\n'); return GMF; }   // both fonts, once each, wherever the guide keeps them\n"
    " window.gmSkin=function(h){ h=String(h).replace('/*GMFONTS*/',function(){ return gmFonts(); });\n"
    "  return R.getAttribute('data-skin')==='pro'?h.replace(/<html\\b/i,'<html data-skin=\"pro\"'):h; };")

# ---------- revision history: a mock-up row above the 6.04 row ----------
a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.04</span>')
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">15 Dec 2026</span>'
       '<span class="rv5-p">Mock-up: the guide keeps its two fonts once instead of eleven times (about 1 MB smaller); '
       'nothing on screen changes</span></span></div></li>')
s = s[:a] + ROW + s[a:]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{before/1e6:.2f} MB -> {len(s)/1e6:.2f} MB')
