"""5.88 (mock-up): How to sign in, fixed and made a bigger moment. David, 14 Dec 2026: "From contents, if you go to how to sign
in, it shows the old sign in page. That's wrong ... it is a big issue that you're now signing into the app. Make it look polished
and professional."
 - Contents (and anything else that shows #s3 without a hash change) now opens the presentation too: it watches #s3 becoming
   the page on show. The old page's content is never shown while scripts run.
 - The first screen says it is the big step: "You're ready to sign in" in green with a tick, the heading in capitals like the
   other presentations, and "This is the big step. Watch each short video, then do the same on your phone."
usage: python3 scripts/make588.py releases/GM_Early_Years_App_iPhone_v5.87.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.88', '5.87'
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



# 1. #s3 shown by Contents (no hash change) opens How to sign in too; the old page's content stays hidden
JS = ("<script>/* from 5.88: whatever shows #s3 (Contents moves pages without a hash change) opens How to sign in */\n"
      "(function(){ var d=document, s3=d.getElementById('s3'); if(!s3||!window.MutationObserver) return; function go(){"
      " if(!s3.classList.contains('on')) return; var ov=d.getElementById('hsi-ov'); if(ov&&ov.classList.contains('on')) return;"
      " var b=d.getElementById('hsi-begin'); if(b) b.click(); } new MutationObserver(function(){ setTimeout(go,0); })"
      ".observe(s3,{attributes:true,attributeFilter:['class']}); setTimeout(go,0); })();</script>\n"
      "<style>/* from 5.88: one How to sign in page: the old one is never seen */ html.jsnav #s3>*{visibility:hidden!important}</style>\n")
k = s.rindex('</body>'); s = s[:k] + JS + s[k:]
# 2. the first screen: the big step
d = get('hsi-doc')
a = "var AG={k:'GM Early Years App',h:'How to sign in',p:'Six short videos. After each one, do the same on your phone.',"
assert d.count(a) == 1; d = d.replace(a, "var AG={k:'You\u2019re ready to sign in',h:'How to sign in',p:'This is the big step. Watch each short video, then do the same on your phone.',")
k = d.index('</style>')
d = d[:k] + ("\n/* from 5.88: the big step */ .ag-h{text-transform:uppercase} .ag-k{color:var(--ok);display:flex;align-items:center;gap:8px}"
             " .ag-k::before{content:'';flex:none;width:20px;height:20px;border-radius:50%;background:var(--ok) url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'%3E%3Cpath d='M5.5 10.5l3 3 6-7' fill='none' stroke='%2306160E' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E\") center/20px no-repeat} html[data-skin=pro] .ag-k{color:#0B6B45}\n") + d[k:]
put('hsi-doc', d)
# 3. revision history
m = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.87</span>', s); assert m
s = s[:m.start()] + (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">14 Dec 2026</span>'
    '<span class="rv5-p">Mock-up: How to sign in opens from Contents too, and its first screen marks the big step: '
    'You\u2019re ready to sign in, the heading in capitals</span></span></div></li>') + s[m.start():]
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
