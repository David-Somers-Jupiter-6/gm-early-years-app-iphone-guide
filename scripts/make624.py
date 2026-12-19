"""6.24 mock-up (from mock-up 6.23). David, 19 Dec 2026: "Perhaps the old title bars should be updated to look like the
new title bars. Then the question is, can we shorten what's there to fit on one line ... a title at the top and then a
subtitle below ... let's create some mock-ups for the older pages ... as close as possible and slick as the other pages ...
Give before and after shots."

Every fixed page's title box (header.eyt) takes the presentations' title layout, in Professional and Dark cinema (the fixed
pages are light in both); Classic pages keeps the old title box:
 - no box: a round ring at the left in the page's colour, holding its sign (or the step number on step pages), the title in
   capitals on one line, a short subtitle under it, and a fine line under both, exactly where the presentations have them
   (same sizes and places at every iPhone size, measured from the presentations);
 - Contents (from 6.23) at the top right, as the presentations' Contents; its word is 11 px and sits 2 px under the
   button so it stays clear of the line (the presentations' Contents gets the same change);
 - step pages: the line under the title is the step progress (the old progress bar), and the subtitle says STEP n OF N;
 - the stage line ("Stage 3 · ...") and the Step label go: the subtitle says where the page belongs;
 - titles too long for one line on the iPhone SE are shortened (13 pages); the others keep their words. A title that is
   only a little too long is made up to 9% smaller (never below 18.5 px), measured on the phone, so it stays on one line;
 - the Contents page: Settings and Search are round buttons with their words, where Contents is on other pages.
The Welcome lesson's list draws Contents round. Nothing else changes.
Writes preview/mockup-6.24.html and releases/GM_Early_Years_App_iPhone_v6.24.html. Trial and live stay 6.22.
usage: python3 scripts/make624.py releases/GM_Early_Years_App_iPhone_v6.23.html"""
import json, re, sys, html
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
OLD, V = '6.23', '6.24'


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

# ---- presentations: Contents' word smaller and closer, so it stays clear of the line on the iPhone SE
PCSS = """<style>/* 6.24 mock-up: Contents' word 11 px, 2 px under the button (clear of the line under the title) */
html.embed #bx::after{top:calc(100% + 2px)!important;font-size:11px!important}
.rb-bx{border-radius:50%!important}
</style>
"""
n = 0
for d_id in re.findall(r'<script type="application/json" id="([a-z]+-doc)">', s):
    d = get(d_id)
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d)
    d = d.replace('</head>', PCSS + '</head>'); n += 1
    put(d_id, d)
assert n == 8, n

# ---- the fixed pages' new titles: (short title or None to keep the words, subtitle, colour, number in the ring)
NHS, APP, TEAL, BLUE = ('#1F7BD6', '31,123,214'), ('#D4306C', '212,48,108'), ('#47707F', '71,112,127'), ('#4FA6F2', '79,166,242')
T = {
    'contents':      (None, 'Choose where to go', APP, None),
    's4':            (None, 'Find the problem', APP, None),
    's4-nhs':        (None, 'Choose your problem', NHS, None),
    'step-a':        ('Check NHS login', 'Step 1 of 7', NHS, 1),
    'step-c':        (None, 'Step 2 of 7', NHS, 2),
    'step-d':        ('Security code', 'Step 3 of 7', NHS, 3),
    'step-e':        ('Find the code', 'Step 4 of 7', NHS, 4),
    'step-f':        ('Enter the code', 'Step 5 of 7', NHS, 5),
    'step-g':        (None, 'Step 6 of 7', NHS, 6),
    'step-h':        (None, 'Step 7 of 7', NHS, 7),
    'step-h-tip':    ('Details differ', 'Step 7 of 7', NHS, 7),
    's4-setup':      (None, 'NHS login problems', NHS, None),
    's4-cannot':     (None, 'NHS login problems', NHS, None),
    's4-pw':         ('Forgot password', 'NHS login problems', NHS, None),
    's4-code':       (None, 'NHS login problems', NHS, None),
    's4-email':      ('Can\u2019t open email', 'NHS login problems', NHS, None),
    's4-mobile':     ('Mobile changed', 'NHS login problems', NHS, None),
    's4-name':       (None, 'NHS login problems', NHS, None),
    's4-gm':         (None, 'Choose your problem', APP, None),
    's4-activation': (None, 'GM Early Years App', APP, None),
    's4-activation-2': (None, 'GM Early Years App', APP, None),
    'inst':          ('Install the App', '4 short steps', APP, None),
    'inst-1':        (None, 'Step 1 of 4', APP, 1),
    'inst-3':        (None, 'Step 2 of 4', APP, 2),
    'inst-4':        (None, 'Step 3 of 4', APP, 3),
    'inst-6':        (None, 'Step 4 of 4', APP, 4),
    'inst-7-tip':    (None, 'Step 4 of 4', APP, 4),
    'a2hs':          (None, 'GM Early Years App', APP, None),
    's4-who':        ('Account holder', 'GM Early Years App', APP, None),
    's4-problems':   ('Details don\u2019t match', 'GM Early Years App', APP, None),
    's4-1b':         ('Partner\u2019s details', 'GM Early Years App', APP, None),
    's4-2':          ('Someone else', 'GM Early Years App', APP, None),
    's4-help':       (None, 'Troubleshooting', APP, None),
    'a11y':          (None, 'Support Contacts', BLUE, None),
    's6':            (None, 'Choose a page', TEAL, None),
    'doc-control':   (None, 'About this guide', TEAL, None),
    'a11y-stmt':     ('Accessibility', 'Statement \u00b7 page 1 of 4', TEAL, 1),
    'a11y-stmt-2':   (None, 'Statement \u00b7 page 2 of 4', TEAL, 2),
    'a11y-stmt-3':   ('Feedback', 'Statement \u00b7 page 3 of 4', TEAL, 3),
    'a11y-stmt-4':   (None, 'Statement \u00b7 page 4 of 4', TEAL, 4),
    'privacy':       (None, 'About this guide', TEAL, None),
    'revisions':     (None, 'About this guide', TEAL, None),
    'search':        (None, 'Type or say a word', TEAL, None),
    'settings':      (None, 'How the guide looks', TEAL, None),
}
done = []
for sid, (short, sub, (hexa, rgb), num) in T.items():
    a = s.index(f'id="{sid}"'); h0 = s.index('<header class="eyt"', a); h1 = s.index('</header>', h0) + len('</header>')
    assert s.index('</section>', a) > h1, sid
    hd = s[h0:h1]
    hd = hd.replace('<header class="eyt"', f'<header class="eyt nt" style="--a:{hexa};--a-rgb:{rgb}"', 1)
    m = re.search(r'(<h1 class="eyt-h"[^>]*>)((?:<span class="vh">.*?</span>)?)(.*?)(</h1>)', hd, re.S)
    assert m, sid
    old = m.group(3)
    new = html.escape(short) if short else old
    hd = hd[:m.start()] + m.group(1) + m.group(2) + f'<span class="tx-o">{old}</span><span class="tx-n">{new}</span>' + m.group(4) + hd[m.end():]
    ring = f'<span class="nt-n" aria-hidden="true">{num}</span>' if num else ''
    if ring:
        t0 = re.search(r'<span class="eyt-t(?: [^"]*)?"', hd).start(); t1 = hd.index('>', t0) + 1
        hd = hd[:t1] + ring + hd[t1:]
    hd = hd.replace('</header>', f'<span class="nt-s" aria-hidden="true">{html.escape(sub)}</span></header>')
    s = s[:h0] + hd + s[h1:]; done.append(sid)
assert len(done) == 44, len(done)

CSS = r"""<style>/* 6.24 mock-up: the fixed pages' title in the presentations' layout (Professional and Dark cinema; Classic keeps the old box) */
#app .tx-n{display:none}
html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt{
 --pad:22px;--T:16px;--rs:46px;--fs:24px;--hdh:50px;--sep:79px;
 position:relative!important;flex:none!important;height:calc(var(--sep) + 1px)!important;min-height:0!important;margin:0!important;padding:0!important;
 background:none!important;border:0!important;border-radius:0!important;box-shadow:none!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important;overflow:visible!important}
@media (max-width:429px){html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt{--fs:22.6px;--hdh:48px;--sep:77px}}
@media (max-width:413px){html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt{--pad:18px;--fs:21.3px;--hdh:47px;--sep:76px}}
@media (max-width:389px){html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt{--fs:20px;--hdh:46px;--sep:75px}}
@media (max-width:389px) and (max-height:570px){html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt{--T:12px;--rs:42px;--fs:20.3px;--hdh:46px;--sep:71px}}
html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt::before{content:'';position:absolute;left:var(--pad);right:var(--pad);top:var(--sep);height:1px;
 background:linear-gradient(90deg,rgba(var(--a-rgb),.95),rgba(15,42,61,.12) 55%,rgba(15,42,61,0))}
html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt:has(.eyt-prog)::before{display:none}
html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt .eyt-r1{position:static!important;height:0!important;padding:0!important;margin:0!important}
html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt .eyt-st,
html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt .eyt-pill{display:none!important}
html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt .eyt-lead{position:static!important}
html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt .eyt-tiles{position:absolute!important;left:var(--pad);top:calc(var(--T) + (var(--hdh) - var(--rs)) / 2);width:var(--rs);height:var(--rs);display:block!important}
html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt .eyt-t{position:absolute!important;inset:0!important;width:var(--rs)!important;height:var(--rs)!important;border-radius:50%!important;
 display:grid!important;place-items:center!important;background:rgba(var(--a-rgb),.13)!important;border:0!important;
 box-shadow:inset 0 0 0 1.5px rgba(15,42,61,.08),inset 0 0 0 2.6px var(--a)!important}
html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt .eyt-t svg{width:calc(var(--rs) * .46)!important;height:calc(var(--rs) * .46)!important;stroke:#0F2A3D!important;stroke-width:2.6!important}
html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt .eyt-t svg *{stroke:#0F2A3D}
html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt .eyt-nhsmark{display:block!important;width:calc(var(--rs) * .62)!important;height:calc(var(--rs) * .25)!important}
html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt .eyt-t:has(.nt-n)>:not(.nt-n){display:none!important}
html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt .nt-n{font:800 calc(var(--rs) * .46)/1 Montserrat,sans-serif;color:#0F2A3D;padding-top:1px}
#app .nt-n{display:none}
html:not([data-skin="classic"]) #app .nt .nt-n{display:block}
html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt .eyt-r2{position:absolute!important;left:calc(var(--pad) + var(--rs) + 13px);right:67px;
 top:calc(var(--T) + (var(--hdh) - (var(--fs) * 1.12 + 21.3px)) / 2);height:calc(var(--fs) * 1.12)!important;padding:0!important;margin:0!important;display:block!important}
html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt .eyt-h{display:block!important;margin:0!important;padding:0!important;
 font:800 var(--fs)/1.12 Montserrat,sans-serif!important;text-transform:uppercase;letter-spacing:0!important;color:#0F2A3D!important;white-space:nowrap!important;
 overflow:visible!important;text-overflow:clip!important;-webkit-line-clamp:unset!important;max-width:none!important}
html:not([data-skin="classic"]) #app .nt .tx-o{display:none}
html:not([data-skin="classic"]) #app .nt .tx-n{display:inline}
#app .nt-s{display:none}
html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt .nt-s{display:block;position:absolute;left:calc(var(--pad) + var(--rs) + 13px);
 top:calc(var(--T) + (var(--hdh) - (var(--fs) * 1.12 + 21.3px)) / 2 + var(--fs) * 1.12 + 5px);height:16.3px;
 font:700 var(--ss,13px)/1.25 Montserrat,sans-serif;letter-spacing:var(--ls,.17em);text-transform:uppercase;color:#A3124F;white-space:nowrap}
html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt .eyt-prog{position:absolute!important;left:var(--pad)!important;right:var(--pad)!important;
 top:calc(var(--sep) - 1px)!important;bottom:auto!important;gap:4px!important}
html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt .eyt-prog span{height:3px!important;border-radius:2px!important;background:rgba(var(--a-rgb),.16)!important;box-shadow:none!important}
html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt .eyt-prog span.d{background:rgba(var(--a-rgb),.55)!important}
html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt .eyt-prog span.c{background:var(--a)!important}
/* Contents at the top right, as on the presentations */
html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt .eyt-cnt{top:10px!important;right:10px!important;width:62px;gap:2px}
html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt .eyt-cnt i{background:#fff;color:#0E6185;box-shadow:0 2px 8px rgba(15,42,61,.12),inset 0 0 0 1px rgba(15,42,61,.10)}
html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt .eyt-cnt b{font-size:11px;color:#0E6185}
/* the Contents page: Settings and Search where Contents is on other pages */
html:not([data-skin="classic"]) #app#app#app .stage>#contents.screen>header.eyt.nt .eyt-r2{right:129px}
html:not([data-skin="classic"]) #app#app#app .stage>#contents.screen>header.eyt.nt :is(.eyt-set,.eyt-srch){top:10px!important;width:44px!important;height:44px!important;
 border-radius:50%!important;background:#fff!important;color:#0E6185!important;box-shadow:0 2px 8px rgba(15,42,61,.12),inset 0 0 0 1px rgba(15,42,61,.10)!important;overflow:visible!important}
html:not([data-skin="classic"]) #app#app#app .stage>#contents.screen>header.eyt.nt .eyt-srch{right:19px!important}
html:not([data-skin="classic"]) #app#app#app .stage>#contents.screen>header.eyt.nt .eyt-set{right:81px!important}
html:not([data-skin="classic"]) #app#app#app .stage>#contents.screen>header.eyt.nt :is(.eyt-set,.eyt-srch)::after{position:absolute;left:50%;top:calc(100% + 2px);transform:translateX(-50%);
 font:700 11px/1 Montserrat,sans-serif;letter-spacing:.02em;color:#0E6185;white-space:nowrap}
html:not([data-skin="classic"]) #app#app#app .stage>#contents.screen>header.eyt.nt .eyt-set::after{content:'Settings'}
html:not([data-skin="classic"]) #app#app#app .stage>#contents.screen>header.eyt.nt .eyt-srch::after{content:'Search'}
</style>
"""
JS = r"""<script>/* 6.24 mock-up: keep each new title on one line (up to 9% smaller, never below 18.5 px) and each subtitle within its room */
(function(){
 var c=document.createElement('canvas').getContext('2d');
 function fit(){ if(document.documentElement.getAttribute('data-skin')==='classic') return;
  document.querySelectorAll('#app header.eyt.nt').forEach(function(h){
   var t=h.querySelector('.tx-n'), r2=h.querySelector('.eyt-r2'), sb=h.querySelector('.nt-s'); if(!t||!r2) return;
   var cs=getComputedStyle(h), fs=parseFloat(cs.getPropertyValue('--fs'))||24, pad=parseFloat(cs.getPropertyValue('--pad'))||22, rs=parseFloat(cs.getPropertyValue('--rs'))||46;
   var left=pad+rs+13, right=h.parentElement.id==='contents'?129:67, room=window.innerWidth-left-right;
   c.font='800 '+fs+'px Montserrat'; var w=c.measureText(t.textContent.toUpperCase()).width, f=fs;
   if(w>room){ f=Math.max(18.5,Math.max(fs*.91,fs*room/w)); }
   var h1=h.querySelector('.eyt-h'); h1.style.setProperty('font-size',f<fs?f.toFixed(2)+'px':'','important'); h1.dataset.fit=(f<fs?'small':'');
   h1.dataset.over=(c.measureText(t.textContent.toUpperCase()).width*f/fs>room+.5)?'1':'';
   if(sb){ var SS=[[13,.17],[13,.12],[12.5,.1],[12,.08],[11.5,.06]], txt=sb.textContent.toUpperCase(), sroom=window.innerWidth-left-(right===129?129:16);
    for(var i=0;i<SS.length;i++){ c.font='700 '+SS[i][0]+'px Montserrat'; var sw=c.measureText(txt).width+txt.length*SS[i][0]*SS[i][1]; sb.style.setProperty('--ss',SS[i][0]+'px'); sb.style.setProperty('--ls',SS[i][1]+'em'); if(sw<=sroom) break; } }
  }); }
 window.__ntFit=fit;
 function go(){ fit(); }
 if(document.fonts&&document.fonts.ready) document.fonts.ready.then(go); window.addEventListener('load',go); window.addEventListener('resize',go);
 new MutationObserver(go).observe(document.documentElement,{attributes:true,attributeFilter:['data-skin']});
})();
</script>
"""
# the NHS mark in the ring: the official one (NHS blue box, white letters), as on the guide's other NHS signs
mk = re.search(r'\.eyt-nhsmark:not\(:is\(\.v5,\.vpx\) \*\)\{[^}]*?url\((data:image/png;base64,[A-Za-z0-9+/=]+)\)', s).group(1)
CSS = CSS.replace('</style>', 'html:not([data-skin="classic"]) #app#app#app .stage>.screen>header.eyt.nt .eyt-nhsmark{background:url(' + mk + ') center/contain no-repeat!important}\n</style>')
rep('</head>', CSS + '</head>')
rep('</body>', JS + '</body>')

a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.23</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">19 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6.23): the pages\u2019 titles look like the presentations\u2019 titles: round sign, one-line title, '
       'subtitle and a fine line, with Contents at the top right</span></span></div></li>')
s = s[:a] + ROW + s[a:]
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB', 'title boxes:', len(done))
