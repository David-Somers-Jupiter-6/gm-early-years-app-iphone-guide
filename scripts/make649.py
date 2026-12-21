"""6.49 mock-up (from mock-up 6.47, the agreed step-screen design): the question after each step shows a PICTURE of the screen
it asks about, with that screen's name as the picture's title. How to sign in, Check your NHS login, How to install the App
(`#hsi-doc`, `#cnl-doc`, `#ins-doc`).

David, 21 Dec: the step should make clear what you should be looking at before "Can you see it?" is asked; a label under the
video was not professional (6.46) and the video must keep its size. So the step screens stay exactly as 6.47, and the
question screen gets `figure.qs` on the right (where the video was): `figcaption` = the screen's name, `.qs-p > img` = the
last frame of that step's video (`clips/<vid>-end.jpg`, made here with ffmpeg if missing). The answers sit on the left.
The picture is hidden once an answer has been chosen (the reply needs the full width). A step whose question has no
room for even the smallest picture (84 px wide) goes without one (`.qs-no`: Check your NHS login step 1 on SE Safari).
Sizing: a script before `</body>` (`qsFit`) gives the picture the same size on every step of a guide: as large as fits, at
most the video's width and 38% of the content width; it never changes the question's or the video's size.

Writes preview/mockup-6.49.html and releases/GM_Early_Years_App_iPhone_v6.49.html. Trial (6.43) and live (6.22) untouched.
usage: python3 scripts/make649.py releases/GM_Early_Years_App_iPhone_v6.47.html"""
import json, re, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
OLD, V = '6.47', '6.49'
DOCS = re.findall(r'<script type="application/json" id="([a-z]+-doc)">', s)
assert len(DOCS) == 10, DOCS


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


# ------------------------------------------------------------------ version
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 0, k; s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
for d_id in DOCS:
    d = get(d_id)
    if f' · {OLD} · ' not in d and f"'{OLD}'" not in d: continue
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d); put(d_id, d)

# ------------------------------------------------------------------ the picture on the question screen
NAMES = {   # the picture's title, where the bold words of the step's last line are not a name on their own
    'This is the GM Early Years App, with [Send Code].': 'Send Code',
    'The [GM Early Years App] opens, with a message on top.': 'The App, with a message',
    'This is the [GM Early Years App] in the results.': 'The App in the results',
    'The [GM Early Years App] is now installed.': 'The App, now installed',
    'The App is on your Home Screen, called [Early Years].': 'Early Years on your Home Screen',
}
CSS = r'''<style>/* 6.49 mock-up: the question shows a picture of the screen it asks about, titled with the screen's name */
.qa.qa2{grid-template-columns:minmax(0,1fr) auto;column-gap:14px;align-items:start}
.qa.qa2>.qo{grid-area:1/1}
.qa.qa2>.qr{grid-area:1/1/2/3}
.qa.qa2>.qs{grid-area:1/2;margin:0;display:flex;flex-direction:column;gap:8px;transition:opacity .25s ease;pointer-events:none}
.qs figcaption{font:700 15px/1.2 "Source Sans 3",system-ui,sans-serif;color:#eef3f7;text-align:center;text-wrap:balance}
html[data-skin="pro"] .qs figcaption{color:#0f2a3d}
.qs-p{position:relative;border-radius:16px;overflow:hidden;background:#0c1822;box-shadow:0 0 0 3px #1b2a37,0 0 0 4.5px rgba(255,255,255,.16),0 14px 30px rgba(0,0,0,.4)}
html[data-skin="pro"] .qs-p{box-shadow:0 0 0 3px #1b2a37,0 0 0 4.5px rgba(15,42,61,.12),0 12px 26px rgba(15,42,61,.2)}
.qs-p img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
.qa.qa2:not(.qs-no) .op{padding:11px 10px;gap:9px}
.qa.qa2.qs-no{grid-template-columns:minmax(0,1fr)}
.qa.qa2.qs-no>.qs{display:none}
.qa.qa2.qs-no>.qr{grid-area:1/1}
</style>'''
JS = r'''<script>/* 6.49 mock-up: sizes the picture on the question screens (the same on every step) and hides it once answered */
(function(){
 var AR=836/1808, sig='';
 function $$(q,e){return [].slice.call((e||document).querySelectorAll(q))}
 function fit(){ var qas=$$('.qa.qa2'); if(!qas.length) return;
  var vd=document.querySelector('.vd'), ph=document.querySelector('.vd .phn'); if(!vd||!ph||!ph.offsetWidth) return;
  var avail=vd.clientHeight, CW=vd.clientWidth, w0=Math.round(Math.min(ph.offsetWidth, CW*.38));
  function set(w){ qas.forEach(function(qa){ var p=qa.querySelector('.qs-p'); p.style.width=w+'px'; p.style.height=Math.round(w/AR)+'px'; qa.querySelector('.qs').style.width=w+'px'; }); }
  function ok(){ return $$('.qcs').every(function(c){ return c.getBoundingClientRect().height<=avail-1; }); }
  qas.forEach(function(qa){ qa.style.setProperty('--ofs','17px'); });
  /* a step whose question cannot take even the smallest picture goes without one; the rest share one size */
  qas.forEach(function(qa){ qa.classList.remove('qs-no'); }); set(84);
  qas.forEach(function(qa){ var c=qa.closest('.qcs'); if(c.getBoundingClientRect().height>avail-1) qa.classList.add('qs-no'); });
  var w=w0; set(w); while(!ok()&&w>84){ w-=4; set(w); }
  document.documentElement.setAttribute('data-qs-w',w); document.documentElement.setAttribute('data-qs-ok',ok()?1:0); }
 function tick(){ var vd=document.querySelector('.vd'), ph=document.querySelector('.vd .phn');
  if(vd&&ph){ var g=ph.offsetWidth+'x'+vd.clientHeight+'x'+innerWidth+'x'+getComputedStyle(document.querySelector('.qq')||vd).fontSize; if(g!==sig){ sig=g; fit(); } }
  $$('.qa.qa2').forEach(function(qa){ var qo=qa.querySelector('.qo'), f=qa.querySelector('.qs'); if(!qo||!f) return;
   var o=qo.style.visibility==='hidden'?0:parseFloat(qo.style.opacity===''?1:qo.style.opacity); f.style.opacity=o<.5?0:1; });
  requestAnimationFrame(tick); }
 if(document.fonts&&document.fonts.ready) document.fonts.ready.then(function(){ sig=''; });
 requestAnimationFrame(tick);
})();</script>'''
QA_OLD = """'</h3><div class="qa"><div class="qo">';"""
QA_NEW = ("""'</h3><div class="qa'+(QSN?' qa2':'')+'">'+(QSN?'<figure class="qs"><figcaption>'+esc(QSN)+'</figcaption><div class="qs-p"><img src="'+CLIPS+P.vid+'-end.jpg?v='+VERSION+'" alt="Picture of the screen: '+esc(QSN)+'" decoding="async"></div></figure>':'')+'<div class="qo">';""")
PRE_OLD = " P.qs.forEach(function(Q,qi){\n  h+='<div class=\"qc\" data-q=\"'+qi+'\">"
PRE_NEW = (" var QSA=null; P.tasks.forEach(function(X){ if(X.arr) QSA=X.arr; });   /* 6.49: the screen this step ends on */\n"
           " var QSN=QSA?(QSNAMES[QSA.t]||(/\\[([^\\]]+)\\]/.exec(QSA.t)||[0,''])[1]):'';\n"
           " P.qs.forEach(function(Q,qi){\n  h+='<div class=\"qc\" data-q=\"'+qi+'\">")
vids = []
for d_id in ('hsi-doc', 'cnl-doc', 'ins-doc'):
    d = get(d_id)
    vids += re.findall(r"vid:'([^']+)'", d)
    d = drep(d, QA_OLD, QA_NEW)
    d = drep(d, PRE_OLD, PRE_NEW)
    d = drep(d, "var GUIDE='index.html', CLIPS=", "var QSNAMES=" + json.dumps(NAMES, ensure_ascii=False) + ";\nvar GUIDE='index.html', CLIPS=")
    i = d.rindex('</head>'); d = d[:i] + CSS + d[i:]
    i = d.rindex('</body>'); d = d[:i] + JS + d[i:]
    put(d_id, d)

# the last frame of each step's video (made-up details only, as in the videos themselves)
for v in vids:
    out = ROOT / 'clips' / f'{v}-end.jpg'
    if not out.exists():
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-sseof', '-0.2', '-i', str(ROOT / 'clips' / f'{v}.mp4'), '-frames:v', '1',
                        '-vf', 'scale=418:-2', '-q:v', '4', str(out)], check=True)
    assert out.stat().st_size > 5000, out

# ------------------------------------------------------------------ revision history: a row for the mock-up, above 6.47's
a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.47</span>')
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">21 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6.47): the question after each step shows a picture of the screen it asks about, '
       'with the screen’s name as its title</span></span></div></li>')
s = s[:a] + ROW + s[a:]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB', len(vids), 'stills')
