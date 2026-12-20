"""6.36 mock-up (from the 6.35 trial). David, 20 Dec 2026: "Please update the GM Early Years App install presentation to
the current design format of: overall explanation of what we are doing; explanation of the current step (or while showing
the video); then ask a question to confirm that the current step was completed … use the format used by the GM Early Years
App sign in … Improve the text so the explanations and directions are clear, easy to follow and professional."

How to install the App (page `inst`, Troubleshooting → Getting set up → How to install the App) becomes a presentation in
How to sign in's design: doc `#ins-doc` (a copy of `#hsi-doc` with its own words), overlay `#ins-ov`, opened whenever
`inst` becomes the current page in every look but Classic (Classic keeps the old pages inst … inst-7-tip). Messages carry
`ins:1`; it remembers where you got to in localStorage `gmey-install-app`. Back on its first screen goes back to the page
you came from (not a side trip); its links close it and open that guide page.
  Opening  Install the App: what it is for, 4 short steps, a question after each, what you need.
  1 Open the App Store       This is the App Store.                         Is the App Store open?
  2 Search for the App       This is the GM Early Years App in the results. Can you see GM Early Years in the results?
  3 Download the App         The GM Early Years App is now installed.       Does the button say Open?
  4 Open the App             This is the GM Early Years App sign-in page.   Can you see the GM Early Years App sign-in page?
  Results  The App is installed → Sign in (How to sign in); Get help → GM Early Years App Support.
The videos are the guide's own install videos (clips/g-inst-1 … 4) with the task times they already had.
Writes preview/mockup-6.36.html and releases/GM_Early_Years_App_iPhone_v6.36.html. Trial stays 6.35, live 6.22.
usage: python3 scripts/make636.py releases/GM_Early_Years_App_iPhone_v6.35.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
OLD, V = '6.35', '6.36'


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


def between(t, a, b, new):
    assert t.count(a) == 1, a[:60]
    i = t.index(a); j = t.index(b, i)
    return t[:i] + new + t[j:]


rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 0, k; s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
for d_id in re.findall(r'<script type="application/json" id="([a-z]+-doc)">', s):
    d = get(d_id)
    if f' · {OLD} · ' not in d and f"'{OLD}'" not in d: continue
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d); put(d_id, d)

# ------------------------------------------------------------------ the new presentation: a copy of How to sign in
c = get('hsi-doc')
c = re.sub(r'<title>[^<]*</title>', f'<title>How to install the App · mock-up {V} · GM Early Years App iPhone guide</title>', c, count=1)
c = one(c, "var VERSION='5.47';", f"var VERSION='{V}';")
c = one(c, "var KEY='gmey-how-to-sign-in';", "var KEY='gmey-install-app';")
c = one(c, "function tell(m){ m.hsi=1;", "function tell(m){ m.ins=1;")
c = one(c, "var m=e.data||{}; if(!m.hsi) return;", "var m=e.data||{}; if(!m.ins) return;")
c = one(c, "var GRP={start:{n:'Get started',a:['#3FC3CF','63,195,207','24,140,150']},",
        "var GRP={store:{n:'App Store',a:['#4C9DFF','76,157,255','24,108,226']},\n         start:{n:'Get started',a:['#3FC3CF','63,195,207','24,140,150']},")
# the opening's ring shows the install sign (a download arrow), not the sign-in sign
c = one(c, "'+svg(PICO.signin)+'</b></div>'+\n  '<div class=\"hx\">", "'+svg(PICO.inst)+'</b></div>'+\n  '<div class=\"hx\">")

PARTS = r"""var PARTS=[
 {title:'Open the App Store', h:'Open App Store', g:'store', vid:'g-inst-1', total:16.2,
  tasks:[{s:0,     t:'Find the [App Store] on your Home Screen.', n:'It’s a blue square with a white letter A.'},
         {s:6.37,  t:'Tap the [App Store].'},
         {s:11.43, t:'Wait a moment for it to open.', arr:{t:'This is the [App Store].', ic:'store', at:13.0}}],
  qs:[{q:'Is the App Store open on your iPhone?',
   o:[{t:'Yes, it’s open',r:'yes'},{t:'No, it isn’t',r:'no'},WATCH],
   r:{yes:{k:'ok',h:'Good',p:'Next, you’ll search for the App.',b:[['carry']]},
      no:{k:'wn',h:'Can’t find the App Store?',p:'Swipe down in the middle of your Home Screen, type App Store, then tap it.',b:[['again','Change answer'],['carry']]}}}]},
 {title:'Search for the App', h:'Find the App', g:'store', vid:'g-inst-2', total:35.07,
  tasks:[{s:0,     t:'Tap [Search] at the bottom, then tap the [search box] at the top.'},
         {s:13.2,  t:'Type [gm early years], then tap [search] on the keyboard.'},
         {s:27.93, t:'Look for [GM Early Years] in the results.', n:'Not Early Years Training: that’s another App.',
          arr:{t:'This is the [GM Early Years App] in the App Store.', ic:'app', at:30.5}}],
  qs:[{q:'Can you see GM Early Years in the results?',
   o:[{t:'Yes, I can see it',r:'yes'},{t:'No, I can’t',r:'no'},WATCH],
   r:{yes:{k:'ok',h:'Good',p:'Next, you’ll download it.',b:[['carry']]},
      no:{k:'wn',h:'Not in the results?',p:'Check the spelling, gm early years, then tap search again.',b:[['again','Change answer'],['carry']]}}}]},
 {title:'Download the App', h:'Get the App', g:'store', vid:'g-inst-3', total:20.87,
  tasks:[{s:0,     t:'Next to [GM Early Years], tap [Get].', n:'See a cloud instead? Tap the cloud.'},
         {s:5.57,  t:'Wait while the App [downloads].', n:'You may need Face ID or your Apple ID password.'},
         {s:12.77, t:'When it’s ready, the button says [Open].', arr:{t:'The [GM Early Years App] is now installed.', ic:'app', at:14.6}}],
  qs:[{q:'Does the button next to GM Early Years say Open?',
   o:[{t:'Yes, it says Open',r:'yes'},{t:'No, it doesn’t',r:'no'},WATCH],
   r:{yes:{k:'ok',h:'Good',p:'The App is installed. Next, you’ll open it.',b:[['carry']]},
      no:{k:'wn',h:'Still downloading?',p:'Give it a little longer. Downloads need an internet connection.',b:[['link','Get help',GUIDE+'#s5-gmdp'],['again','Change answer'],['carry']]}}}]},
 {title:'Open the App', g:'app', vid:'g-inst-4', total:23.2,
  tasks:[{s:0,     t:'Tap [Open].'},
         {s:7.23,  t:'When the App asks about notifications, tap [Allow].', n:'It asks twice. Tap Allow both times.'},
         {s:19.4,  t:'Wait for the App to open.', arr:{t:'This is the [GM Early Years App sign-in page].', ic:'app', at:20.9}}],
  qs:[{q:'Can you see the GM Early Years App sign-in page?',
   o:[{t:'Yes, I can see it',r:'yes'},{t:'No, I can’t',r:'no'},WATCH],
   r:{yes:{k:'ok',h:'Well done',p:'The App is installed and ready. Next, you can sign in.',b:[['carry']]},
      no:{k:'wn',h:'What happened?',b:[['link','Get help',GUIDE+'#s5-gmdp'],['again','Change answer'],['carry']]}}}]}
];
"""
c = between(c, 'var PARTS=[', '/* 6.13: the introduction', PARTS)

PRE = r"""var PRE={h:'Install the App',s:'4 things to know',go:'When you’re ready, tap <b>Next</b> to start.',goPlain:'When you’re ready, tap Next to start.',
 pts:[['phone','Install the [GM Early Years App] on your iPhone. It’s free from the App Store.'],
      ['steps','There are [4 short steps]. Watch each video, then [do the same] on your phone.'],
      ['ask','After each step, we’ll ask [if it worked]. If not, we’ll show you what to do.'],
      ['key','You need your [Apple ID] signed in on your iPhone, and an [internet connection].']],
 sub:{back:'Welcome back',res:'Your results'}};
"""
c = between(c, "var PRE={h:'How to sign in'", 'var PICO=', PRE)
c = one(c, "var PICO={steps:", "var PICO={inst:'<path d=\"M12 4v11M7 10l5 5 5-5M5 20h14\"/>',\n steps:")

AG = r"""var AG={k:'Install the App',h:'Install the App',p:'Install the GM Early Years App from the App Store.',
 between:function(n,t){return 'Step '+n+' done. Next: '+t+'.'},
 back:{h:'Install the App',p:function(n,t){return 'You got to Step '+n+': '+t+'.'}},
 res:{ready:{h:'The App is installed',p:'Well done. All four steps worked. Next, sign in to the App.'},
      issue:{h:'Let’s sort this out',p:'Tap Get help next to the step that didn’t work.'},
      todo:{h:'Nearly there',p:'Tap Answer next to any step you skipped.'}},
 sign:['Sign in',GUIDE+'#s3'], help:['Get help',GUIDE+'#s5-gmdp']};
"""
c = between(c, "var AG={k:'You’re ready to sign in'", '/* ===================== icons', AG + '\n\n')
CSS = ('<style>/* 6.36: How to install the App: the App Store sign beside "This is the App Store." */\n'
       ".tp-ic-store{background:#1C7CF0 url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' "
       "stroke='white' stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'><path d='M12 4v11M7 10l5 5 5-5M5 20h14'/></svg>\") "
       'center/62% auto no-repeat!important}\n</style>\n')
c = one(c, '</head>', CSS + '</head>')
assert 'g-sign2' not in c.split('var PARTS=[')[1].split('];')[0]

t = '<script type="application/json" id="cnl-doc">'; a = s.index(t); b = s.index('</script>', a) + len('</script>')
s = s[:b] + '\n<script type="application/json" id="ins-doc">' + json.dumps(c, ensure_ascii=False).replace('</', '<\\/') + '</script>' + s[b:]

# ------------------------------------------------------------------ the guide: the overlay, its opener, the curtain
rep("html.cnl-open,html.cnl-open body{overflow:hidden!important}\n",
    "html.cnl-open,html.cnl-open body{overflow:hidden!important}\n"
    "/* 6.36: How to install the App, the presentation full screen */\n"
    "#ins-ov{position:fixed;left:0;right:0;top:0;height:100vh;height:100dvh;z-index:2147483000;display:none;background:#07111B;\n"
    "  padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left);box-sizing:border-box}\n"
    "#ins-ov.on{display:block}\n"
    "#ins-ov iframe{display:block;width:100%;height:100%;border:0;background:#07111B}\n"
    "html.ins-open,html.ins-open body{overflow:hidden!important}\n")
rep('html:is([data-skin="pro"],[data-skin="classic"]) #cnl-ov,', 'html:is([data-skin="pro"],[data-skin="classic"]) #cnl-ov,html:is([data-skin="pro"],[data-skin="classic"]) #ins-ov,')
rep('html:is([data-skin="pro"],[data-skin="classic"]) #cnl-ov iframe,', 'html:is([data-skin="pro"],[data-skin="classic"]) #cnl-ov iframe,html:is([data-skin="pro"],[data-skin="classic"]) #ins-ov iframe,')
rep('#hsi-ov,#cnl-ov,#sig-ov,#nls-ov,#app-ov{opacity:0;transition:opacity .2s ease}', '#hsi-ov,#cnl-ov,#ins-ov,#sig-ov,#nls-ov,#app-ov{opacity:0;transition:opacity .2s ease}')
rep('#cnl-ov.gm-shown,', '#cnl-ov.gm-shown,#ins-ov.gm-shown,')
rep('#hsi-ov,#cnl-ov,#sig-ov,#nls-ov,#app-ov,#gm-curtain{transition:none!important}', '#hsi-ov,#cnl-ov,#ins-ov,#sig-ov,#nls-ov,#app-ov,#gm-curtain{transition:none!important}')
rep('"hsi", "cnl", "sig", "nls"], PRESPAGE={intro:1,how:1,hv:1,signin:1,\'step-a\':1,',
    '"hsi", "cnl", "ins", "sig", "nls"], PRESPAGE={intro:1,how:1,hv:1,signin:1,\'step-a\':1,inst:1,')

OPENER = r"""<script>
/* 6.36: How to install the App (page inst) is a presentation in How to sign in's design, in every look but Classic.
   Reaching inst by any route opens it full screen; Back on its first screen goes back to the page you came from;
   its links (and Start signing in on the results) close it and open that guide page; leaving inst closes it. Messages carry ins:1. */
(function(){
 var d=document, sec=d.getElementById('inst'), doc=d.getElementById('ins-doc'); if(!sec||!doc) return;
 var ov=null, fr=null, ready=false, queue=[], from='s4-set', trip=null;   /* trip: a guide page opened from inside it */
 function ensure(){ if(ov) return;
  ov=d.createElement('div'); ov.id='ins-ov'; ov.setAttribute('role','dialog'); ov.setAttribute('aria-modal','true'); ov.setAttribute('aria-label','How to install the App, step by step');
  fr=d.createElement('iframe'); fr.title='How to install the App, step by step'; fr.setAttribute('allow','autoplay'); fr.srcdoc=gmSkin(JSON.parse(doc.textContent));
  ov.appendChild(fr); d.body.appendChild(ov); }
 function send(m){ m.ins=1; if(ready&&fr&&fr.contentWindow) fr.contentWindow.postMessage(m,'*'); else queue.push(m); }
 function shown(){ return !!ov&&ov.classList.contains('on'); }
 function open(){ if(gmClassic()||shown()||location.hash!=='#inst') return; ensure(); ov.classList.add('on'); d.documentElement.classList.add('ins-open'); send({act:'start'});
  setTimeout(function(){ try{ fr.focus(); }catch(e){} },60); }
 function close(){ if(!shown()) return; ov.classList.remove('on'); d.documentElement.classList.remove('ins-open'); send({act:'pause'}); }
 window.addEventListener('message',function(e){ if(!fr||e.source!==fr.contentWindow) return; var m=e.data||{}; if(!m.ins) return;
  if(m.act==='ready'){ ready=true; var q=queue; queue=[]; q.forEach(send); }
  else if(m.act==='close'){ close(); location.hash='#'+(from&&from!=='inst'&&d.getElementById(from)?from:'s4-set'); }
  else if(m.act==='go'){ trip=m.id; close(); if(location.hash!=='#'+m.id) location.hash='#'+m.id; } });
 window.addEventListener('hashchange',function(e){ var o=decodeURIComponent(String(e.oldURL||'').split('#')[1]||''), n=location.hash.slice(1);
  if(n==='inst'&&o&&o!=='inst'){ if(o!==trip) from=o; trip=null; }   /* back from a side trip: Back on the first screen still goes where you came from */
  if(n!=='inst') close(); else setTimeout(open,0); });
 if(window.MutationObserver) new MutationObserver(function(){ if(sec.classList.contains('on')) setTimeout(open,0); }).observe(sec,{attributes:true,attributeFilter:['class']});
 if(location.hash==='#inst') setTimeout(open,0);
})();
</script>
"""
rep('<script>/* from 5.87: How to sign in is one page.', OPENER + '<script>/* from 5.87: How to sign in is one page.')

# ------------------------------------------------------------------ revision history
a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.35</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">20 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6.35): How to install the App is step by step like How to sign in: an opening, each step '
       'with its video, then a question to check it worked</span></span></div></li>')
s = s[:a] + ROW + s[a:]
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
