"""5.87 (mock-up): one How to sign in page. David, 14 Dec 2026: "There are 2 how to sign in pages ... make it better so that
there's just one and make it look professional and polished."
The old page (#s3: parts, Watch the whole sign-in, You will need, Begin) repeated the presentation's own first screen (the six
steps and Start). Now reaching #s3 opens the presentation at once, behind the curtain like the other presentation pages, and
Back from its first screen goes to Before you sign in. The old page stays in the file underneath, so links to #s3 keep working.
usage: python3 scripts/make587.py releases/GM_Early_Years_App_iPhone_v5.86.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.87', '5.86'
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)
def get(i):
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); return json.loads(s[a:s.index('</script>', a)])
def put(i, h):
    global s
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); b = s.index('</script>', a)
    s = s[:a] + json.dumps(h, ensure_ascii=False).replace('</', '<\\/') + s[b:]
def sec(i):
    k = s.index(f'id="{i}"'); j = s.rfind('<section', 0, k); e = s.find('<section class="screen"', k)
    return j, s.rindex('</section>', j, e) + 10   # to the page's last </section> (pages can hold inner sections)
def in_sec(i, a, b, n=1):
    global s
    x, y = sec(i); p = s[x:y]; assert p.count(a) == n, (i, a, p.count(a)); s = s[:x] + p.replace(a, b) + s[y:]

# version
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k; s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
for d_id in ('wel-doc', 'tsh-doc', 'sup-doc', 'nhs-doc', 'chk-doc', 'gmd-doc', 'hvt-doc'):
    d = get(d_id); assert d.count(f' · {OLD} · ') == 1, d_id
    d = d.replace(f' · {OLD} · ', f' · {V} · '); d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d); put(d_id, d)


# 1. the guide's own page list: #s3 is a presentation page now (the curtain covers the move, as for the others)
rep("bys:1};", "bys:1,s3:1};")
# 2. leaving the presentation's first screen with Back goes to the page before, not to a second How to sign in page
R = re.compile(r"else if\(m\.act==='close'\)\s*close\(\);(\s*else if\(m\.act==='go'\)\{\s*close\(\);)")
hits = [m for m in R.finditer(s) if 'st=m; paint();' in s[m.end():m.end() + 260]]   # the How to sign in handler only
assert len(hits) == 2, len(hits)   # the handler appears twice in the file; both get the same change
for m in reversed(hits):
    s = s[:m.start()] + "else if(m.act==='close'){ close(); if(location.hash==='#s3') location.hash='#bys'; }" + m.group(1) + s[m.end():]
# 3. reaching #s3 opens How to sign in at once: one How to sign in page, the presentation's own
JS = ("<script>/* from 5.87: How to sign in is one page. Reaching #s3 opens the presentation straight away */\n"
      "(function(){ var d=document; function go(){ if(location.hash!=='#s3') return; var ov=d.getElementById('hsi-ov');"
      " if(ov&&ov.classList.contains('on')) return; var b=d.getElementById('hsi-begin'); if(b) b.click(); }"
      " window.addEventListener('hashchange',function(){ setTimeout(go,0); });"
      " if(d.readyState==='loading') d.addEventListener('DOMContentLoaded',function(){ setTimeout(go,0); }); else setTimeout(go,0); })();</script>\n")
k = s.rindex('</body>'); s = s[:k] + JS + s[k:]
# 4. revision history
m = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.86</span>', s); assert m
s = s[:m.start()] + (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">14 Dec 2026</span>'
    '<span class="rv5-p">Mock-up: one How to sign in page. Reaching it opens the step-by-step presentation straight away; '
    'Back from its first screen goes to Before you sign in</span></span></div></li>') + s[m.start():]
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
