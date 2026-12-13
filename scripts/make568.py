"""Mock-up 5.68: from mock-up 5.67. David, 13 Dec 2026: "how difficult would it be to have a settings page where we could display
different types of skins ... load one skin rather than all of them? ... This dark cinema skin, I do like it ... we also need to use
a professional skin and a branded skin ... it'd be great to have a settings page anyway. And we'd get there from the contents page."
Then, to "a Settings page (from Contents) offering Dark cinema and a Professional (light) skin": "Yes please".

 - A Settings page (id `settings`, outside the numbered pages, like Search), reached from a gear button in Contents' title box
   (beside Search). Look: Dark cinema (as now) or Professional. The choice is kept on the iPhone (localStorage `gmey-skin`:
   none = Dark cinema, 'pro' = Professional). Back goes back to where you came from; Done goes to Contents.
 - Professional: every presentation (all nine) is light, like the guide's own pages: the guide's ice background, navy text,
   white cards, the guide's teal-blue buttons (green and amber stay). One small stylesheet (scripts/present568/pro.css), only
   colours and shadows, so every screen fits exactly as in Dark cinema. The guide's own pages are the same in both looks.
 - Only the chosen look is used: the guide marks the presentation (<html data-skin="pro">) as it loads it (window.gmSkin),
   and tells any presentation already open when the look is changed ({act:'skin'}; window.gmSetSkin). The overlays behind the
   presentations are light in Professional, so nothing flashes dark.
Writes preview/mockup-5.68.html and releases/GM_Early_Years_App_iPhone_v5.68.html.
usage: python3 scripts/make568.py releases/GM_Early_Years_App_iPhone_v5.67.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.68', '5.67'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


# ---------- 1. version ----------
ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.67</span>.*?</li>', s).group(0)
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(f"var VERSION='{OLD}'", f"var VERSION='{V}'", 7)
rep(f' · {OLD} · ', f' · {V} · ', 7)
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: a Settings page (from Contents) with two looks, Dark cinema and Professional') + old_row)

# ---------- 2. every presentation can take the Professional look ----------
PRO = (ROOT / 'scripts' / 'present568' / 'pro.css').read_text(encoding='utf-8')
LISTEN = ("<script>/* mock-up 5.68: the guide sets the look chosen in Settings */\n"
          "addEventListener('message',function(e){ var m=e.data||{}; if(e.source!==window.parent||m.act!=='skin') return;\n"
          " if(m.skin==='pro') document.documentElement.setAttribute('data-skin','pro'); else document.documentElement.removeAttribute('data-skin'); });\n"
          "</script>\n")
DOCS = ('bys-doc', 'hsi-doc', 'hvt-doc', 'wel-doc', 'tsh-doc', 'nhs-doc', 'chk-doc', 'gmd-doc', 'sup-doc')
for doc_id in DOCS:
    tag = f'<script type="application/json" id="{doc_id}">'
    a = s.index(tag) + len(tag); b = s.index('</script>', a)
    d = json.loads(s[a:b])
    assert d.count('</head>') == 1 and d.lstrip().lower().startswith('<!doctype html>') and d.count('<html') == 1, doc_id
    d = d.replace('</head>', '<style>\n' + PRO + '</style>\n' + LISTEN + '</head>')
    s = s[:a] + json.dumps(d, ensure_ascii=False).replace('</', '<\\/') + s[b:]

# the guide: the look, read before anything is drawn; each presentation is loaded in it
HEAD_JS = '''<script>/* mock-up 5.68: the look chosen in Settings (localStorage gmey-skin: none = Dark cinema, 'pro' = Professional) */
(function(){ var R=document.documentElement, k=''; try{ k=localStorage.getItem('gmey-skin')||''; }catch(e){}
 if(k==='pro') R.setAttribute('data-skin','pro');
 window.gmSkin=function(h){ return R.getAttribute('data-skin')==='pro'?String(h).replace(/<html\\b/i,'<html data-skin="pro"'):h; };
 window.gmSetSkin=function(v){ v=v==='pro'?'pro':''; try{ if(v) localStorage.setItem('gmey-skin',v); else localStorage.removeItem('gmey-skin'); }catch(e){}
  if(v) R.setAttribute('data-skin','pro'); else R.removeAttribute('data-skin');
  [].forEach.call(document.querySelectorAll('iframe'),function(f){ try{ f.contentWindow.postMessage({act:'skin',skin:v},'*'); }catch(e){} }); };
})();
</script>
'''
m = re.search(r'<head[^>]*>', s); s = s[:m.end()] + '\n' + HEAD_JS + s[m.end():]
for doc_id in ('bys-doc', 'hsi-doc', 'hvt-doc', 'wel-doc'):
    rep(f"fr.srcdoc=JSON.parse(d.getElementById('{doc_id}').textContent);", f"fr.srcdoc=gmSkin(JSON.parse(d.getElementById('{doc_id}').textContent));")
rep("fr.srcdoc=JSON.parse(d.getElementById(o.doc).textContent);", "fr.srcdoc=gmSkin(JSON.parse(d.getElementById(o.doc).textContent));")

# ---------- 3. the Settings page, and the gear in Contents' title box ----------
GEAR = ('<svg aria-hidden="true" width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" '
        'stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3.1"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 '
        '2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83'
        'l.06-.06A1.65 1.65 0 0 0 4.68 15a1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06'
        'A1.65 1.65 0 0 0 9 4.68a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06'
        'A1.65 1.65 0 0 0 19.4 9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>')
GEAR_W = GEAR.replace('width="21" height="21"', 'width="24" height="24"').replace('stroke="currentColor"', 'stroke="#FFFFFF"')
i = s.index('<section class="screen" id="contents"'); j = s.index('<section class="screen"', i + 10)
c = s[i:j]
a = '<a class="eyt-srch tap44" href="#search" aria-label="Search this guide">'
assert c.count(a) == 1
c = c.replace(a, f'<a class="eyt-set tap44" href="#settings" aria-label="Settings">{GEAR}</a>' + a)
s = s[:i] + c + s[j:]

i = s.index('<section class="screen" id="search"'); j = s.find('<section class="screen"', i + 10)
srch = s[i:(j if j > 0 else s.index('</main>', i))]
bn = srch[srch.index('<nav class="bnav'):srch.index('</nav>', srch.index('<nav class="bnav')) + 6]
ICON_I = bn[bn.index('<svg'):bn.index('</svg>') + 6]                     # the (i) in the hint
BACK = bn[bn.index('<a class="nav-btn nav-back"'):bn.index('</a>', bn.index('nav-back')) + 4]
MENU = bn[bn.index('<a class="menu-btn"'):bn.index('</a>', bn.index('menu-btn')) + 4].replace('<span class="count">Search</span>', '<span class="count">Settings</span>')
NEXT_SVG = bn[bn.index('<svg', bn.index('nav-next')):bn.index('</svg>', bn.index('nav-next')) + 6]
TICK = '<svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
OPT = lambda look, cls, t, d: (f'<button type="button" class="set-o" role="radio" aria-checked="false" data-look="{look}">'
                              f'<span class="set-sw {cls}" aria-hidden="true"><i></i><i></i><i></i></span>'
                              f'<span class="set-tx"><span class="set-t">{t}</span><span class="set-d">{d}</span></span>'
                              f'<span class="set-ck" aria-hidden="true">{TICK}</span></button>')
SETTINGS = (
    '<section class="screen" id="settings" data-sec="Settings" data-title="Settings" aria-label="Settings">\n'
    '<header class="eyt"><div class="eyt-r1"><span class="eyt-lead"><span class="eyt-tiles" aria-hidden="true"><span class="eyt-t eyt-t--teal">'
    + GEAR_W + '</span></span><span class="eyt-st">GM Early Years App guide</span></span></div><div class="eyt-r2"><h1 class="eyt-h" tabindex="-1">Settings</h1></div></header>\n'
    '<div class="scroll v5"><div class="v5m" style="gap:12px;padding:16px 12px 0"><section class="card set-card"><h2 class="lbl" id="set-look">Look</h2>'
    '<p class="set-p">Choose how the step-by-step screens look.</p>'
    '<div class="set-opts" role="radiogroup" aria-labelledby="set-look">'
    + OPT('', 'sw-dark', 'Dark cinema', 'Dark, with soft coloured light')
    + OPT('pro', 'sw-pro', 'Professional', 'Light, with white cards')
    + '</div><p class="set-note">Your choice is kept on this iPhone.</p></section></div></div>\n'
    '<nav class="bnav has-hint" aria-label="Page navigation"><p class="eyt-hint" aria-hidden="true">' + ICON_I + '<span>Tap a look to choose it</span></p>'
    + BACK + MENU + '<a class="nav-btn nav-next" href="#contents" aria-label="Done – back to Contents"><span>Done</span>' + NEXT_SVG + '</a></nav>\n'
    '</section>\n')
rep(srch, srch + SETTINGS)

CSS = '''<style>
/* ===== mock-up 5.68: Settings (the look) and the gear in Contents' title box ===== */
#app#app#app .stage>.screen>header.eyt .eyt-set{position:absolute;top:12px;right:62px;width:40px;height:40px;border-radius:20px;display:grid;place-items:center;background:rgba(var(--rgb-accent),.1);color:var(--c-accent)}
#app#app#app .stage>.screen>header.eyt .eyt-set:active{background:rgba(var(--rgb-accent),.2)}
#settings .set-card{padding:14px 16px;display:flex;flex-direction:column;gap:12px}
#settings .set-p{margin:0;font-size:17px;line-height:1.4;color:var(--c-text)}
#settings .set-opts{display:flex;flex-direction:column;gap:10px}
#settings .set-o{-webkit-appearance:none;appearance:none;display:flex;align-items:center;gap:14px;width:100%;min-height:76px;margin:0;padding:10px 14px 10px 10px;border:0;border-radius:16px;
 background:var(--c-sunk);box-shadow:inset 0 0 0 1.5px rgba(var(--rgb-line),.12);color:var(--c-ink);font:inherit;text-align:left;cursor:pointer;touch-action:manipulation;-webkit-tap-highlight-color:transparent}
#settings .set-o[aria-checked="true"]{background:rgba(var(--rgb-accent),.08);box-shadow:inset 0 0 0 2.5px var(--c-accent)}
#settings .set-sw{flex:none;position:relative;width:44px;height:56px;border-radius:9px;overflow:hidden;box-shadow:0 0 0 1px rgba(var(--rgb-line),.18)}
#settings .set-sw i{position:absolute;left:8px;right:8px;border-radius:3px}
#settings .set-sw i:nth-child(1){top:12px;height:5px;right:14px}
#settings .set-sw i:nth-child(2){top:22px;height:13px;border-radius:4px}
#settings .set-sw i:nth-child(3){bottom:7px;height:9px;left:13px;right:13px;border-radius:5px}
#settings .sw-dark{background:radial-gradient(circle at 26% 30%,rgba(214,46,108,.6),transparent 55%),radial-gradient(120% 85% at 50% 38%,#10263A,#04090F)}
#settings .sw-dark i:nth-child(1){background:#F2F6F9}
#settings .sw-dark i:nth-child(2){background:rgba(255,255,255,.14);box-shadow:inset 0 0 0 1px rgba(255,255,255,.3)}
#settings .sw-dark i:nth-child(3){background:#fff}
#settings .sw-pro{background:radial-gradient(circle at 15% 15%,rgba(246,196,214,.8),transparent 50%),linear-gradient(175deg,#E6F3FA,#F5FAFD)}
#settings .sw-pro i:nth-child(1){background:#0F2A3D}
#settings .sw-pro i:nth-child(2){background:#fff;box-shadow:0 1px 3px rgba(15,42,61,.18),inset 0 0 0 1px rgba(15,42,61,.1)}
#settings .sw-pro i:nth-child(3){background:linear-gradient(180deg,#1A86AB,#0E6185)}
#settings .set-tx{flex:1;min-width:0;display:flex;flex-direction:column;gap:2px}
#settings .set-t{font-size:17px;font-weight:700;line-height:1.25;color:var(--c-ink)}
#settings .set-d{font-size:16px;line-height:1.3;color:var(--c-text-2)}
#settings .set-ck{flex:none;width:28px;height:28px;border-radius:50%;display:grid;place-items:center;box-shadow:inset 0 0 0 2px rgba(var(--rgb-line),.3);color:transparent}
#settings .set-o[aria-checked="true"] .set-ck{background:var(--c-accent);box-shadow:none;color:#fff}
#settings .set-note{margin:0;font-size:16px;line-height:1.35;color:var(--c-text-3)}
/* Professional: the overlays behind the presentations are light too, so nothing flashes dark */
html[data-skin="pro"] #bys-ov,html[data-skin="pro"] #hsi-ov,html[data-skin="pro"] #hvt-ov,html[data-skin="pro"] #wel-ov,html[data-skin="pro"] #tsh-ov,
html[data-skin="pro"] #sup-ov,html[data-skin="pro"] #nhs-ov,html[data-skin="pro"] #chk-ov,html[data-skin="pro"] #gmd-ov,
html[data-skin="pro"] #bys-ov iframe,html[data-skin="pro"] #hsi-ov iframe,html[data-skin="pro"] #hvt-ov iframe,html[data-skin="pro"] #wel-ov iframe,html[data-skin="pro"] #tsh-ov iframe,
html[data-skin="pro"] #sup-ov iframe,html[data-skin="pro"] #nhs-ov iframe,html[data-skin="pro"] #chk-ov iframe,html[data-skin="pro"] #gmd-ov iframe{background:#EEF5FA}
</style>
'''
rep('</head>', CSS + '</head>')
JS = '''<script>
/* mock-up 5.68: Settings: tap a look to choose it */
(function(){ var sec=document.getElementById('settings'); if(!sec) return;
 function paint(){ var k=document.documentElement.getAttribute('data-skin')==='pro'?'pro':'';
  [].forEach.call(sec.querySelectorAll('.set-o'),function(b){ b.setAttribute('aria-checked',b.getAttribute('data-look')===k?'true':'false'); }); }
 sec.addEventListener('click',function(e){ var b=e.target.closest('.set-o'); if(!b) return; gmSetSkin(b.getAttribute('data-look')); paint(); });
 paint(); })();
</script>
'''
rep('</body>', JS + '</body>')
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
