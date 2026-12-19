"""6.29 mock-up (from mock-up 6.28). Two of David's corrections:
- How to sign in, step 1 Activation Link (`#hsi-doc`): when the video reaches the App's sign-in page (13.7 s), a line
  appears under the third task with the GM Early Years App icon: "This is the GM Early Years App sign-in page." (the
  page's name in bold). Tasks may now carry `ni` (an icon in place of the tip sign: 'app') and `na` (when the line
  appears, in seconds of the video; default: just after the task is typed).
- Support Contacts (`#sup-doc`): the NHS login Support card shows the NHS logo (white NHS mark on NHS blue), as the
  NHS login problems box does on Troubleshooting.
- The Troubleshooting menus' fitter (6.27/6.28) runs at once when a page is shown, and only then (it used to set
  itself off again and refit on every other frame while one of those pages was open).
Writes preview/mockup-6.29.html and releases/GM_Early_Years_App_iPhone_v6.29.html. Trial and live stay 6.22.
usage: python3 scripts/make629.py releases/GM_Early_Years_App_iPhone_v6.28.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
OLD, V = '6.28', '6.29'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


def get(i):
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); return json.loads(s[a:s.index('</script>', a)])


def put(i, h):
    global s
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); b = s.index('</script>', a)
    s = s[:a] + json.dumps(h, ensure_ascii=False).replace('</', '<\\/') + s[b:]


def one(t, a, b, n=1):
    assert t.count(a) == n, (a[:90], t.count(a)); return t.replace(a, b)


rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 0, k; s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
for d_id in re.findall(r'<script type="application/json" id="([a-z]+-doc)">', s):
    d = get(d_id)
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d)
    put(d_id, d)


def data_url(key):
    i = s.index(key) + len(key); return s[i:s.index(')', i)]


APP = data_url('#app#app#app .v5 .v5-appi{display:block;flex-shrink:0;width:42px;height:42px;border-radius:12px;background:url(')
NHS = data_url('#app#app#app .v5 .t.logo .v5-nhs{background-image:url(')
assert APP.startswith('data:image/png;base64,') and NHS.startswith('data:image/png;base64,')

# ---- 1. How to sign in, step 1: the App's sign-in page is named, with the App icon
h = get('hsi-doc')
h = one(h, "{s:10.0,t:'Tap the [link] to open the sign-in page.'}],",
        "{s:10.0,t:'Tap the [link] to open the sign-in page.', n:'This is the [GM Early Years App sign-in page].', ni:'app', na:13.7}],")
h = one(h, "(X.n?'<p class=\"tp\">'+svg(TIP)+'<span>'+esc(X.n)+'</span></p>':'')",
        "(X.n?'<p class=\"tp'+(X.ni?' tp-'+X.ni:'')+'\">'+(X.ni?'<i class=\"tp-ic\" aria-hidden=\"true\"></i>':svg(TIP))+'<span>'+esc(X.n).replace(/\\[([^\\]]+)\\]/g,'<b>$1</b>')+'</span></p>':'')")
h = one(h, "if(r.tp){ var te=ez(pr(lt,tm.n0,tm.n0+.4));",
        "if(r.tp){ var n0=X.na!=null?VL+X.na:tm.n0, te=ez(pr(lt,n0,n0+.4));")
CSS = ('<style>/* 6.29: a line that names what the video shows, with its own sign (step 1: the App icon) */\n'
       '.tp.tp-app{align-items:flex-start;gap:10px;margin-top:12px;color:var(--ink);font-weight:400;line-height:1.3}\n'
       '.vd:not(.cmp) .tp.tp-app{margin-left:calc(-1*(var(--tn,32px) + 10px))}\n'
       '.tp.tp-app b{font-weight:700}\n'
       '.tp-ic{flex:none;width:var(--tn,32px);height:var(--tn,32px);border-radius:28%;background:url(' + APP + ') center/cover no-repeat;'
       'box-shadow:0 1px 3px rgba(0,0,0,.25)}\n</style>\n')
h = one(h, '</head>', CSS + '</head>')
put('hsi-doc', h)

# ---- 2. Support Contacts: the NHS logo on the NHS login Support card
d = get('sup-doc')
assert d.count('"go": "s5-2", "ic": "nhs"') == 1
CSS = ('<style>/* 6.29: NHS login Support shows the NHS logo, as on Troubleshooting */\n'
       '.hc[data-go="s5-2"] .hc-i{--icc:#005EB8}\n'
       '.hc[data-go="s5-2"] .hc-i svg{display:none}\n'
       '.hc[data-go="s5-2"] .hc-i::before{content:"";width:68%;height:30%;background:url(' + NHS + ') center/contain no-repeat}\n'
       '</style>\n')
d = one(d, '</head>', CSS + '</head>')
put('sup-doc', d)

# ---- 3. the Troubleshooting menus' fitter also runs at once when a page is shown (not only on the next frames), so a
#         page is never measured before it has been fitted
rep(" window.__tsgFit=fit;\n function later(){ requestAnimationFrame(function(){ requestAnimationFrame(fit); }); }",
    " window.__tsgFit=fit;\n function later(){ fit(); requestAnimationFrame(function(){ requestAnimationFrame(fit); }); }")
# the page watcher reacts only when a page is shown: before, the fitter's own changes set it off again, so it refitted
# on every other frame for as long as one of these pages was open
rep(" P.forEach(function(c){ var p=document.getElementById(c.id); if(p) new MutationObserver(later).observe(p,{attributes:true,attributeFilter:['class']}); });",
    " P.forEach(function(c){ var p=document.getElementById(c.id); if(!p) return; var was=p.classList.contains('on');\n"
    "  new MutationObserver(function(){ var on=p.classList.contains('on'); if(on!==was){ was=on; if(on) later(); } }).observe(p,{attributes:true,attributeFilter:['class']}); });")

a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.28</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">19 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6.28): How to sign in step 1 names the GM Early Years App sign-in page (with the App icon); '
       'Support Contacts shows the NHS logo on NHS login Support</span></span></div></li>')
s = s[:a] + ROW + s[a:]
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
