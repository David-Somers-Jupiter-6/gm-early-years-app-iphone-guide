"""6.34 mock-up (from mock-up 6.32; 6.33 was the first build of it, shown to David as pictures, not published). Check your NHS login (page `step-a`, Troubleshooting → NHS login problems → the
first row) becomes a presentation in How to sign in's design: doc `#cnl-doc` (a copy of `#hsi-doc` with its own words
and clips), overlay `#cnl-ov`, opened whenever `step-a` becomes the current page in every look but Classic (Classic keeps
the old pages step-a … step-h-tip). Messages carry `cnl:1`; it remembers where you got to in localStorage
`gmey-check-nhs-login`. Back on the first screen goes back to the page you came from; Done on the results → `#s4-nhs`.

The opening says what it is for (sign in to NHS login on its own website, to see that it works and check the details it
holds). Six steps, each with a short video from David's recording of 19 Dec 2026 (clips/g-nhs-1 … 6, made-up details
only; how they were made: scripts/assets/nhscheck/):
  1 Open NHS login     the website opens        This is the NHS login page, Log in to your NHS account.
  2 Enter credentials  email, password          This is the NHS login page, Enter the security code.
  3 Security code      (the guide's own clip)   This is the NHS login page, Trust this device.
  4 Trust this device  Not now, the check       This is the NHS login page, Your NHS account.
  5 Your details       name, date of birth, NHS number  → if they differ: your Health Visiting team
  6 Contact details    email and mobile number
A question may carry `lk:[label, url]`: a button above it that opens the address in Safari (step 1: Open NHS login).
Also: the old Check your details picture (page step-h, Classic look; 2 copies) showed a real date of birth; it now shows
Charlotte's made-up one, 14 March 1990, as the new videos do (scripts/assets/nhscheck/step-h-your-nhs-account.jpg).
Writes preview/mockup-6.34.html and releases/GM_Early_Years_App_iPhone_v6.34.html. Trial and live stay 6.22.
usage: python3 scripts/make634.py releases/GM_Early_Years_App_iPhone_v6.32.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
OLD, V = '6.32', '6.34'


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
    i = t.index(a); j = t.index(b, i)
    assert t.count(a) == 1, a[:60]
    return t[:i] + new + t[j:]


rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 0, k; s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
for d_id in re.findall(r'<script type="application/json" id="([a-z]+-doc)">', s):
    d = get(d_id)
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d)
    put(d_id, d)

# ------------------------------------------------------------------ the new presentation: a copy of How to sign in
c = get('hsi-doc')
c = re.sub(r'<title>[^<]*</title>', f'<title>Check your NHS login · mock-up {V} · GM Early Years App iPhone guide</title>', c, count=1)
c = one(c, "var VERSION='5.47';", f"var VERSION='{V}';")
c = one(c, "var KEY='gmey-how-to-sign-in';", "var KEY='gmey-check-nhs-login';")
c = one(c, "function tell(m){ m.hsi=1;", "function tell(m){ m.cnl=1;")
c = one(c, "var m=e.data||{}; if(!m.hsi) return;", "var m=e.data||{}; if(!m.cnl) return;")
c = one(c, "         app:{n:'GM Early Years App',a:['#EE5A92','238,90,146','214,46,108']}};",
        "         app:{n:'GM Early Years App',a:['#EE5A92','238,90,146','214,46,108']},\n"
        "         det:{n:'Your details',a:['#3CC08A','60,192,138','22,138,92']}};")

PARTS = r"""var PARTS=[
 {title:'Open the NHS login website', h:'Open NHS login', g:'start', vid:'g-nhs-1', total:6.5,
  tasks:[{s:0, t:'Open the [NHS login] website in Safari.', arr:{t:'This is the NHS login page, [Log in to your NHS account].', ic:'nhs', at:2.4}}],
  qs:[{q:'Can you see the Log in to your NHS account page?', lk:['Open NHS login','https://settings.login.nhs.uk/'],
   o:[{t:'Yes, I can see it',r:'yes'},{t:'No, I can’t',r:'no'},WATCH],
   r:{yes:{k:'ok',h:'Good',p:'Next, you’ll type your email and password.',b:[['carry']]},
      no:{k:'wn',h:'What happened?',b:[['link','NHS login problems',GUIDE+'#s4-nhs'],['again','Change answer'],['carry']]}}}]},
 {title:'Enter credentials', g:'nhs', vid:'g-nhs-2', total:16.6,
  tasks:[{s:0,   t:'Tap the [Email address] box, then type your email.', n:'The same email and password as for the App.'},
         {s:5.3, t:'Tap the [Password] box, then type your password.'},
         {s:8.8, t:'Tap [✓] above the keyboard, then tap [Continue].', arr:{t:'This is the NHS login page, [Enter the security code].', ic:'nhs', at:13.6}}],
  qs:[{q:'Can you see the Enter the security code page?',
   o:[{t:'Yes, I can see it',r:'yes'},{t:'No, I can’t',r:'no'},WATCH],
   r:{yes:{k:'ok',h:'Good',p:'Next, you’ll enter the code sent to your phone.',b:[['carry']]},
      no:{k:'wn',h:'What happened?',b:[['link','I’ve forgotten my password',GUIDE+'#s4-pw'],['link','It won’t let me sign in',GUIDE+'#s4-cannot'],['again','Change answer'],['carry']]}}}]},
 {title:'Enter the security code', h:'Security code', g:'nhs', vid:'g-nhs-3', total:18.2,
  tasks:[{s:0,   t:'Wait for a [text] with your security code.'},
         {s:5.0, t:'Tap the [Security code] box, then tap your code.'},
         {s:11.2,t:'Tap [✓] above the keyboard, then tap [Continue].', arr:{t:'This is the NHS login page, [Trust this device].', ic:'nhs', at:16.0}}],
  qs:[{q:'Can you see the Trust this device page?',
   o:[{t:'Yes, I can see it',r:'yes'},{t:'No, I can’t',r:'no'},WATCH],
   r:{yes:{k:'ok',h:'Good',p:'Next, you’ll choose whether to trust this iPhone.',b:[['carry']]},
      no:{k:'wn',h:'What happened?',b:[['link','No code arrived',GUIDE+'#s4-code'],['link','My mobile number has changed',GUIDE+'#s4-mobile'],['again','Change answer'],['carry']]}}}]},
 {title:'Trust this device', g:'nhs', vid:'g-nhs-4', total:9.0,
  tasks:[{s:0,   t:'Tap [Not now], then tap [Continue].', n:'Your own iPhone? You can tap Yes instead.'},
         {s:3.6, t:'Wait while NHS login [checks your details].', arr:{t:'This is the NHS login page, [Your NHS account].', ic:'nhs', at:6.6}}],
  qs:[{q:'Can you see the Your NHS account page?',
   o:[{t:'Yes, I can see it',r:'yes'},{t:'No, I can’t',r:'no'},WATCH],
   r:{yes:{k:'ok',h:'Good',p:'You’ve signed in to NHS login. Next, you’ll check your details.',b:[['carry']]},
      no:{k:'wn',h:'What happened?',b:[['link','It won’t move on',GUIDE+'#s5-2'],['link','Something else',GUIDE+'#s4-help'],['again','Change answer'],['carry']]}}}]},
 {title:'Check your details', h:'Your details', g:'det', vid:'g-nhs-5', total:8.6,
  tasks:[{s:0,   t:'Check your [name].'},
         {s:2.9, t:'Check your [date of birth].'},
         {s:5.4, t:'Check your [NHS number].', n:'Your App account must have the same name and NHS number.'}],
  qs:[{q:'Are your name and NHS number right?',
   o:[{t:'Yes, they’re right',r:'yes'},{t:'No, they’re different',r:'no'},WATCH],
   r:{yes:{k:'ok',h:'Good',p:'Next, you’ll check your contact details.',b:[['carry']]},
      no:{k:'wn',h:'If your details differ',p:'Your App account must have the same name and NHS number. Your Health Visiting team can help.',b:[['link','Find your Health Visiting team',GUIDE+'#s5-hv'],['again','Change answer'],['carry']]}}}]},
 {title:'Check your contact details', h:'Contact details', g:'det', vid:'g-nhs-6', total:11.0,
  tasks:[{s:0,   t:'Tap [Contact details].', arr:{t:'This is the NHS login page, [Contact details].', ic:'nhs', at:5.1}},
         {s:5.5, t:'Check your [email address].'},
         {s:8.0, t:'Check your [mobile phone number].', n:'Your GP and other NHS services use these to contact you.'}],
  qs:[{q:'Are your contact details right?',
   o:[{t:'Yes, they’re right',r:'yes'},{t:'No, they’re not',r:'no'},WATCH],
   r:{yes:{k:'ok',h:'Well done',p:'Your NHS login works, and you’ve checked your details.',b:[['carry']]},
      no:{k:'wn',h:'You can change them',p:'On the Contact details page, tap Change email address or Change mobile phone number.',b:[['link','My mobile number has changed',GUIDE+'#s4-mobile'],['again','Change answer'],['carry']]}}}]}
];
"""
c = between(c, 'var PARTS=[', '/* 6.13: the introduction', PARTS)

PRE = r"""var PRE={h:'Check NHS login',s:'4 things to know',go:'When you’re ready, tap <b>Next</b> to start.',goPlain:'When you’re ready, tap Next to start.',
 pts:[['phone','Sign in to [NHS login] on its own website, in Safari.'],
      ['ask','You’ll see if your [NHS login works], and check the details it holds.'],
      ['steps','There are [6 short steps]. Watch each video, then [do the same] on your phone.'],
      ['key','Have your NHS login [email and password] ready. They’re the same as for the App.']],
 sub:{back:'Welcome back',res:'Your results'}};
"""
c = between(c, "var PRE={h:'How to sign in'", 'var PICO=', PRE)

AG = r"""var AG={k:'Check your NHS login',h:'Check NHS login',p:'Sign in to NHS login on its own website, then check your details.',
 between:function(n,t){return 'Step '+n+' done. Next: '+t+'.'},
 back:{h:'Check NHS login',p:function(n,t){return 'You got to Step '+n+': '+t+'.'}},
 res:{ready:{h:'Your NHS login works',p:'Well done. All six steps worked.'},
      issue:{h:'Let’s sort this out',p:'Tap Get help next to the step that didn’t work.'},
      todo:{h:'Nearly there',p:'Tap Answer next to any step you skipped.'}},
 sign:['Done',GUIDE+'#s4-nhs'], help:['Get help',GUIDE+'#s4-nhs']};
"""
c = between(c, "var AG={k:'You’re ready to sign in'", '/* ===================== icons', AG + '\n\n')

# a button on a question screen that opens an address in Safari (step 1: Open NHS login → settings.login.nhs.uk)
c = one(c, "<span>Do it on your phone</span></div><h3 class=\"qq\">",
        "<span>Do it on your phone</span></div>'+(Q.lk?'<a class=\"q-lk\" href=\"'+esc(Q.lk[1])+'\" target=\"_blank\" rel=\"noopener\">'+svg(EXT)+'<span>'+esc(Q.lk[0])+'</span></a>':'')+'<h3 class=\"qq\">")
CSS = ('<style>/* 6.34: Check your NHS login: the button that opens the NHS login website in Safari (step 1, Do it on your phone) */\n'
       '.q-lk{display:flex;align-items:center;justify-content:center;gap:10px;width:100%;min-height:50px;margin:2px 0 calc(var(--qfs,23px)*.72);'
       'border-radius:999px;background:#005EB8;color:#fff;font-weight:700;font-size:18px;line-height:1;text-decoration:none;'
       'box-shadow:0 4px 14px rgba(0,40,90,.35);-webkit-tap-highlight-color:transparent}\n'
       '.q-lk:active{background:#004A93}\n'
       '.q-lk svg{flex:none;width:19px;height:19px;fill:none;stroke:currentColor;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}\n'
       'html.kb .q-lk:focus-visible{outline:3px solid #FFD84D;outline-offset:3px}\n'
       '</style>\n')
c = one(c, '</head>', CSS + '</head>')
assert 'g-sign2' not in c.split('var PARTS=[')[1].split('];')[0]

# put the new doc in after How to sign in's
t = '<script type="application/json" id="hsi-doc">'; a = s.index(t); b = s.index('</script>', a) + len('</script>')
s = s[:b] + '\n<script type="application/json" id="cnl-doc">' + json.dumps(c, ensure_ascii=False).replace('</', '<\\/') + '</script>' + s[b:]

# ------------------------------------------------------------------ the guide: the overlay, its opener, the curtain
rep("html.hsi-open,html.hsi-open body{overflow:hidden!important}\n",
    "html.hsi-open,html.hsi-open body{overflow:hidden!important}\n"
    "/* 6.34: Check your NHS login, the presentation full screen */\n"
    "#cnl-ov{position:fixed;left:0;right:0;top:0;height:100vh;height:100dvh;z-index:2147483000;display:none;background:#07111B;\n"
    "  padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left);box-sizing:border-box}\n"
    "#cnl-ov.on{display:block}\n"
    "#cnl-ov iframe{display:block;width:100%;height:100%;border:0;background:#07111B}\n"
    "html.cnl-open,html.cnl-open body{overflow:hidden!important}\n")
rep('html:is([data-skin="pro"],[data-skin="classic"]) #hsi-ov,', 'html:is([data-skin="pro"],[data-skin="classic"]) #hsi-ov,html:is([data-skin="pro"],[data-skin="classic"]) #cnl-ov,')
rep('html:is([data-skin="pro"],[data-skin="classic"]) #hsi-ov iframe,', 'html:is([data-skin="pro"],[data-skin="classic"]) #hsi-ov iframe,html:is([data-skin="pro"],[data-skin="classic"]) #cnl-ov iframe,')
rep('#bys-ov,#hsi-ov,#sig-ov,#nls-ov,#app-ov{opacity:0;transition:opacity .2s ease}', '#bys-ov,#hsi-ov,#cnl-ov,#sig-ov,#nls-ov,#app-ov{opacity:0;transition:opacity .2s ease}')
rep('#hsi-ov.gm-shown,#sig-ov.gm-shown', '#hsi-ov.gm-shown,#cnl-ov.gm-shown,#sig-ov.gm-shown')
rep('#bys-ov,#hsi-ov,#sig-ov,#nls-ov,#app-ov,#gm-curtain{transition:none!important}', '#bys-ov,#hsi-ov,#cnl-ov,#sig-ov,#nls-ov,#app-ov,#gm-curtain{transition:none!important}')
rep('IDS=["wel", "sup", "gmd", "hvt", "bys", "hsi", "sig", "nls"], PRESPAGE={intro:1,how:1,hv:1,signin:1,',
    'IDS=["wel", "sup", "gmd", "hvt", "bys", "hsi", "cnl", "sig", "nls"], PRESPAGE={intro:1,how:1,hv:1,signin:1,\'step-a\':1,')

OPENER = r"""<script>
/* 6.34: Check your NHS login (page step-a) is a presentation in How to sign in's design, in every look but Classic.
   Reaching step-a by any route opens it full screen; Back on its first screen goes back to the page you came from;
   its links (and Done on the results) close it and open that guide page; leaving step-a closes it. Messages carry cnl:1. */
(function(){
 var d=document, sec=d.getElementById('step-a'), doc=d.getElementById('cnl-doc'); if(!sec||!doc) return;
 var ov=null, fr=null, ready=false, queue=[], from='s4-nhs', trip=null;   /* trip: a guide page opened from inside it */
 function ensure(){ if(ov) return;
  ov=d.createElement('div'); ov.id='cnl-ov'; ov.setAttribute('role','dialog'); ov.setAttribute('aria-modal','true'); ov.setAttribute('aria-label','Check your NHS login, step by step');
  fr=d.createElement('iframe'); fr.title='Check your NHS login, step by step'; fr.setAttribute('allow','autoplay'); fr.srcdoc=gmSkin(JSON.parse(doc.textContent));
  ov.appendChild(fr); d.body.appendChild(ov); }
 function send(m){ m.cnl=1; if(ready&&fr&&fr.contentWindow) fr.contentWindow.postMessage(m,'*'); else queue.push(m); }
 function shown(){ return !!ov&&ov.classList.contains('on'); }
 function open(){ if(gmClassic()||shown()||location.hash!=='#step-a') return; ensure(); ov.classList.add('on'); d.documentElement.classList.add('cnl-open'); send({act:'start'});
  setTimeout(function(){ try{ fr.focus(); }catch(e){} },60); }
 function close(){ if(!shown()) return; ov.classList.remove('on'); d.documentElement.classList.remove('cnl-open'); send({act:'pause'}); }
 window.addEventListener('message',function(e){ if(!fr||e.source!==fr.contentWindow) return; var m=e.data||{}; if(!m.cnl) return;
  if(m.act==='ready'){ ready=true; var q=queue; queue=[]; q.forEach(send); }
  else if(m.act==='close'){ close(); location.hash='#'+(from&&from!=='step-a'&&d.getElementById(from)?from:'s4-nhs'); }
  else if(m.act==='go'){ trip=m.id; close(); if(location.hash!=='#'+m.id) location.hash='#'+m.id; } });
 window.addEventListener('hashchange',function(e){ var o=decodeURIComponent(String(e.oldURL||'').split('#')[1]||''), n=location.hash.slice(1);
  if(n==='step-a'&&o&&o!=='step-a'){ if(o!==trip) from=o; trip=null; }   /* back from a side trip: Back on the first screen still goes where you came from */
  if(n!=='step-a') close(); else setTimeout(open,0); });
 if(window.MutationObserver) new MutationObserver(function(){ if(sec.classList.contains('on')) setTimeout(open,0); }).observe(sec,{attributes:true,attributeFilter:['class']});
 if(location.hash==='#step-a') setTimeout(open,0);
})();
</script>
"""
rep('<script>/* from 5.87: How to sign in is one page.', OPENER + '<script>/* from 5.87: How to sign in is one page.')

# ------------------------------------------------------------------ the old Check your details picture: Charlotte's made-up date of birth
import base64
i = s.index('id="step-h"'); j = s.index('<section class="screen', i + 10)
olds = set(re.findall(r'src="data:image/jpeg;base64,([^"]+)"', s[i:j])); assert len(olds) == 1, len(olds)
oldb = olds.pop(); n = s.count(oldb); assert n >= 2, n
newb = base64.b64encode((ROOT / 'scripts/assets/nhscheck/step-h-your-nhs-account.jpg').read_bytes()).decode()
s = s.replace(oldb, newb); print('Check your details picture replaced', n, 'times')

# ------------------------------------------------------------------ revision history
a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.32</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">19 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6.32): Check your NHS login is step by step with short videos, like How to sign in; Charlotte’s made-up details throughout</span>'
       '</span></div></li>')
s = s[:a] + ROW + s[a:]
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
