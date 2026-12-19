"""6.27 mock-up (from mock-up 6.26). The two Troubleshooting menus, NHS login problems and GM Early Years App, are set
out like Contents: a short line saying who runs the service and who supports it, then labelled white blocks, iPhone
Settings style, each with its own label above it (as Contents has Start here, The guide in 4 stages, About).
- NHS login problems: the line now names the team ("Only the NHS login Support team can see or change your account");
  PROBLEMS above the 8 problems; a separate SUPPORT CONTACTS block at the bottom with one row, NHS login Support team
  (the same NHS login logo and name as on the Support Contacts page), opening that page.
- GM Early Years App: a new line, "The GM Early Years App is run by the GMCA. Its Support team is the Greater Manchester
  Digital Platform Support team (GMDP Support)."; the old single block with PROBLEMS / HOW TO rows inside is split into
  two blocks with the labels above them; a SUPPORT CONTACTS block with GM Early Years App Support (App icon, as on the
  Support Contacts page). Subtitle and hint unchanged (to ask David).
- The contacts rows are side trips (existing 3.87 script): on the contacts page Done brings the carer back here.
- Fitting: these two pages get their own fitter instead of the general one. Everything shows when there is room; on
  shorter screens, step by step: the row descriptions go, the spacing closes up, the labels get smaller, the line gives
  way to a short one (also when the long one would take 4 lines), rows 44 -> 42, NHS loses the Problems label (it repeats
  the title), and only then (the smallest Safari screens) the line goes.
Every look (the blocks are the same markup in Classic). Writes preview/mockup-6.27.html and
releases/GM_Early_Years_App_iPhone_v6.27.html. Trial and live stay 6.22.
usage: python3 scripts/make627.py releases/GM_Early_Years_App_iPhone_v6.26.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
OLD, V = '6.26', '6.27'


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
k = s.count('?v=' + OLD); assert k > 0, k; s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
for d_id in re.findall(r'<script type="application/json" id="([a-z]+-doc)">', s):
    d = get(d_id)
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d)
    put(d_id, d)


def section(i):
    a = s.index(f'<section class="screen" id="{i}"'); return a, s.index('</section>', a)


MARK = '<i class="fit-opt fit-opt2" style="display:none" aria-hidden="true"></i>'
NHS_LEAD = 'NHS login is run by the NHS. Only the NHS login Support team can see or change your account.'
GM_LEAD = ('The GM Early Years App is run by the GMCA. Its Support team is the Greater Manchester Digital Platform '
           'Support team (GMDP Support).')
GM_SHORT = 'The GM Early Years App is run by the GMCA. Its Support team is GMDP Support.'
NHS_SHORT = 'Only the NHS login Support team can see or change your account.'


def body(i):
    a, b = section(i); sec = s[a:b]
    x = sec.index('<div class="scroll v5">'); y = sec.index('<nav class="bnav', x)
    return a + x, a + y, sec[x:y]


def rows(html):
    return re.findall(r'<li><a class="li cmp".*?</a></li>', html, flags=re.S)


def block(label, items, extra=''):
    return (f'<h2 class="lbl tsg-l">{label}</h2><nav class="card tsg-c{extra}" aria-label="{label}">'
            f'<ul class="list">{"".join(items)}</ul></nav>')


# ---- NHS login problems
x, y, old = body('s4-nhs')
R = rows(old); assert len(R) == 8, len(R)
CHEV = re.search(r'<svg[^>]*><path d="M9 6l6 6-6 6"/></svg>', R[0]).group(0)
NHS_C = ('<li><a class="li cmp" href="#s5-2"><span class="t t34 logo"><span class="v5-nhs" aria-hidden="true"></span></span>'
         '<span class="tx"><span class="ti">NHS login Support team</span></span>' + CHEV + '</a></li>')
new = ('<div class="scroll v5"><div class="v5m tsg">'
       f'<p class="body tsg-lead tsg-long">{NHS_LEAD}</p><p class="body tsg-lead tsg-short">{NHS_SHORT}</p>'
       + block('Problems', R) + block('Support Contacts', [NHS_C], ' tsg-k') + '</div></div>\n')
assert old.count('NHS login is run by the NHS. Only its Support team can see or change your account.') == 1
s = s[:x] + new + s[y:]

# ---- GM Early Years App
x, y, old = body('s4-gm')
R = rows(old); assert len(R) == 7, len(R)
assert [re.search(r'href="#([^"]+)"', r).group(1) for r in R] == ['s4-who', 's4-2', 's4-1b', 's4-problems', 's4-activation', 'inst', 'a2hs']
GM_C = ('<li><a class="li cmp" href="#s5-gmdp"><span class="v5-appi" aria-hidden="true" style="width:34px;height:34px;'
        'border-radius:10px;flex-shrink:0"></span><span class="tx"><span class="ti">GM Early Years App Support</span>'
        '<span class="de">Email GMDP Support</span></span>' + CHEV + '</a></li>')
new = ('<div class="scroll v5"><div class="v5m tsg">'
       f'<p class="body tsg-lead tsg-long">{GM_LEAD}</p><p class="body tsg-lead tsg-short">{GM_SHORT}</p>'
       + block('Problems', R[:5], ' gm5') + block('How to', R[5:], ' gm5') + block('Support Contacts', [GM_C], ' gm5 tsg-k')
       + '</div></div>\n')
s = s[:x] + new + s[y:]

CSS = """<style>/* 6.27 mock-up: NHS login problems and GM Early Years App set out like Contents (line, labelled blocks, Support
   Contacts block). The fitter below adds f1 ... f9 one at a time until the page fits. */
#app#app#app .stage>.screen .v5 .v5m.tsg{display:flex!important;flex-direction:column!important;gap:0!important;padding:var(--t-top) 12px 0!important;
 --t-top:14px;--t-lead:16px;--t-gap:16px;--t-lb:6px;--t-row:46px;--t-row2:56px}
#app#app#app .stage>.screen .v5 .tsg .tsg-lead{margin:0 16px var(--t-lead)!important;font-size:17px;line-height:1.45}
#app#app#app .stage>.screen .v5 .tsg .tsg-short{display:none}
#app#app#app .stage>.screen .v5 .tsg .tsg-l{margin:0 16px var(--t-lb)!important;padding:0!important;font:700 12px/16px "Source Sans 3",system-ui,sans-serif!important;
 letter-spacing:.09em!important;text-transform:uppercase!important;color:var(--c-label)!important}
#app#app#app .stage>.screen .v5 .tsg .card+.tsg-l{margin-top:var(--t-gap)!important}
#app#app#app .stage>.screen .v5 .tsg .card{margin:0!important}
#app#app#app .stage>.screen .v5 .tsg .li.cmp{min-height:var(--t-row)!important;padding-top:4px!important;padding-bottom:4px!important}
#app#app#app .stage>.screen .v5 .tsg .li.cmp:has(.de){min-height:var(--t-row2)!important}
/* the fitter adds f1, f2 ... to the page, one at a time, until it fits */
#app#app#app .stage>.screen.f1 .v5 .tsg .li .de{display:none!important}
#app#app#app .stage>.screen.f1 .v5 .tsg .li.cmp:has(.de){min-height:var(--t-row)!important}
#app#app#app .stage>.screen.f2 .v5 .v5m.tsg{--t-top:10px;--t-lead:12px;--t-gap:12px;--t-lb:4px;--t-row:44px}
#app#app#app .stage>.screen.f3 .v5 .v5m.tsg{--t-top:8px;--t-lead:10px;--t-gap:9px;--t-lb:3px}
#app#app#app .stage>.screen.f3 .v5 .tsg .tsg-l{font-size:11px!important;line-height:14px!important}
#app#app#app .stage>.screen:is(.f4,.tsg-sh) .v5 .tsg .tsg-long{display:none!important}
#app#app#app .stage>.screen:is(.f4,.tsg-sh) .v5 .tsg .tsg-short{display:block!important}
#app#app#app .stage>.screen.f5 .v5 .v5m.tsg{--t-top:6px;--t-lead:8px;--t-gap:7px;--t-lb:2px}
#app#app#app .stage>.screen.f6 .v5 .v5m.tsg{--t-row:42px}
#app#app#app .stage>.screen#s4-nhs.f7 .v5 .tsg .tsg-l:first-of-type{display:none!important}
#app#app#app .stage>.screen.f8 .v5 .tsg .tsg-lead{display:none!important}
#app#app#app .stage>.screen.f9 .v5 .v5m.tsg{--t-top:4px;--t-gap:5px;--t-lb:1px}
#app#app#app .stage>.screen.f9 .v5 .tsg .tsg-l{font-size:10.5px!important;line-height:12px!important}
</style>
"""
rep('</head>', CSS + '</head>')

JS = """<script>
/* 6.27 mock-up: fit NHS login problems and GM Early Years App to the screen, giving up the least first (see the CSS) */
(function(){
 var ids=['s4-nhs','s4-gm'], N=9;
 function over(sc){ var nav=sc.parentElement.querySelector('.bnav'), last=sc.querySelector('.tsg>.card:last-child');
  var o=sc.scrollHeight-sc.clientHeight; if(nav&&last){ o=Math.max(o,last.getBoundingClientRect().bottom-nav.getBoundingClientRect().top); } return o>0; }
 function fit(){ ids.forEach(function(id){ var p=document.getElementById(id); if(!p||!p.classList.contains('on')) return;
  var sc=p.querySelector('.scroll'); if(!sc) return;
  for(var j=1;j<=N;j++) p.classList.remove('f'+j); p.classList.remove('tsg-sh');
  var L=p.querySelector('.tsg-long'); if(L&&L.getBoundingClientRect().height>3.3*parseFloat(getComputedStyle(L).lineHeight)) p.classList.add('tsg-sh');
  var k=0; while(over(sc)&&k<N){ k++; p.classList.add('f'+k); } p.setAttribute('data-fit',k); }); }
 window.__tsgFit=fit;
 function later(){ requestAnimationFrame(function(){ requestAnimationFrame(fit); }); }
 ids.forEach(function(id){ var p=document.getElementById(id); if(p) new MutationObserver(later).observe(p,{attributes:true,attributeFilter:['class']}); });
 window.addEventListener('hashchange',later); window.addEventListener('resize',later); window.addEventListener('load',later);
 if(document.fonts&&document.fonts.ready) document.fonts.ready.then(later);
 if(window.visualViewport) visualViewport.addEventListener('resize',later);
 new MutationObserver(later).observe(document.documentElement,{attributes:true,attributeFilter:['data-skin']});
 later();
})();
</script>
"""
rep('</body>', JS + '</body>')

a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.26</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">19 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6.26): NHS login problems and GM Early Years App set out like Contents, '
       'with a line on who runs each, labelled blocks and a Support Contacts block</span></span></div></li>')
s = s[:a] + ROW + s[a:]
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
