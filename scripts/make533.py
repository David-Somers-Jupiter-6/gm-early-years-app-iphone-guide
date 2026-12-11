"""Mock-ups 5.33, 5.34 and 5.35, from mock-up 5.32. David, 11 Dec 2026:
 "the pre-signing in video ... the bits that include the information about what they need to do, it doesn't need to do it in
  the iPhone window. It just needs to present the information really clearly as part of the video ... Can you do 3 versions?
  One in the style of the frosted glass, one in the style of the cinema view, and another one ... clear, professional, fresh,
  and easy to follow."

 In full screen, while the whole sign-in film is on "Before you start" or on a step's card, the iPhone frame is hidden and the
 information is drawn across the screen as real text, in time with the film (the film keeps the time; the bar, Previous/Next,
 Pause and the end screen work as before). The amber line is not shown then (it is still read out by screen readers).
 "Before you start" is now six short screens: Who can sign in - Only you can sign in - Your NHS login - Your details -
 Your Activation Link - You'll need (the kicker above says "Before you start · 2 of 6").
   glass  (5.33) a light frosted-glass panel with white cards, like How to sign in; the line being read has the yellow box.
   cinema (5.34) straight onto the dark cinema, like the "Now do it on your phone" end screen; earlier lines dim,
                 the line being read has an amber bar.
   focus  (5.35) one thing at a time: a fresh light panel with one big icon and one sentence in large type, and dots
                 showing how many there are.
usage: python3 scripts/make533.py releases/GM_Early_Years_App_iPhone_v5.32.html VERSION glass|cinema|focus OUT [OUT...]"""
import json, sys, html as H
src, V, TH, outs = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
assert TH in ('glass', 'cinema', 'focus')
s = open(src, encoding='utf-8').read()
OLD = '5.32'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)


I = lambda d: (f'<svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" '
               f'stroke-linecap="round" stroke-linejoin="round">{d}</svg>')
IC = {
    'house': I('<path d="M3.5 11 12 4l8.5 7"/><path d="M5.5 9.5V20h13V9.5"/><path d="M12 17.2s-3-1.9-3-3.9a1.6 1.6 0 0 1 3-.8 1.6 1.6 0 0 1 3 .8c0 2-3 3.9-3 3.9z"/>'),
    'person': I('<circle cx="10" cy="8" r="3.6"/><path d="M3.5 20c0-3.6 3-5.6 6.5-5.6 1.4 0 2.7.3 3.7.9"/><path d="M15 18.2l2 2 4-4.2"/>'),
    'shield': I('<path d="M12 3l7.5 3v5.5c0 4.6-3.2 8.3-7.5 9.5-4.3-1.2-7.5-4.9-7.5-9.5V6z"/><path d="M12 9.2v3.6M12 15.8h.01"/>'),
    'lock': I('<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7.5a4 4 0 0 1 8 0V11"/><path d="M12 15v2.4"/>'),
    'no': I('<circle cx="12" cy="12" r="8.5"/><path d="M6 6l12 12"/>'),
    'check': I('<circle cx="12" cy="12" r="8.5"/><path d="M8 12.3l2.7 2.7L16 9.6"/>'),
    'keys': I('<rect x="3" y="6.5" width="18" height="11" rx="2"/><path d="M7 10.5h.01M10.3 10.5h.01M13.7 10.5h.01M17 10.5h.01M7.5 14h9"/>'),
    'msg': I('<path d="M4 5.5h16v10H9.5L5.5 19v-3.5H4z"/><path d="M8 9.5h8M8 12h5"/>'),
    'phone': I('<rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M10.5 18h3"/>'),
    'link': I('<path d="M10 13.5a4 4 0 0 0 5.7.3l3-3a4 4 0 0 0-5.7-5.7l-1.3 1.3"/><path d="M14 10.5a4 4 0 0 0-5.7-.3l-3 3a4 4 0 0 0 5.7 5.7l1.3-1.3"/>'),
    'mail': I('<rect x="3" y="5.5" width="18" height="13" rx="2"/><path d="M3.5 7l8.5 6 8.5-6"/>'),
    'tick': I('<path d="M5 12.5l4.5 4.5L19 7.5"/>'),
}
# ---- the six "Before you start" screens and the six step cards, timed to the film (seconds from the start)
PRE = [
    ('who', 0.0, 9.5, 'Who can sign in', [
        (1.5, 'house', 'crim', 'Health Visiting teams usually set up the App for the child’s mother or primary carer.'),
        (6.5, 'person', 'teal', 'We call this person the <b>account holder</b>.')]),
    ('only', 9.5, 21.0, 'Only you can sign in', [
        (9.5, 'shield', 'nhs', 'The App holds private information about your child’s health.'),
        (13.0, 'lock', 'nhs', 'So the account holder signs in with their own <b>NHS login</b>.'),
        (16.5, 'no', 'grey', 'This means your partner or another family member can’t sign in to your account.')]),
    ('nhs', 21.0, 34.0, 'Your NHS login', [
        (22.5, 'lock', 'nhs', 'Use your <b>own</b> NHS login, not a partner’s or relative’s.'),
        (27.5, 'check', 'teal', 'It must work on its own first.'),
        (30.5, 'keys', 'crim', 'You sign in with your email, password and a security code.')]),
    ('details', 34.0, 46.5, 'Your details', None),
    ('link', 46.5, 56.0, 'Your Activation Link', None),
    ('need', 56.0, 63.0, 'You’ll need', [
        (57.2, 'link', 'crim', 'The text with your Activation Link'),
        (58.8, 'mail', 'nhs', 'Your <b>own</b> NHS login email and password'),
        (60.4, 'phone', 'teal', 'Your iPhone, with a signal for texts')])]
CHIPS = '<span class="ws-chips"><i>Email</i><i>Password</i><i>Security code</i></span>'


def item(t, u, ic, c, x, extra=''):
    return (f'<li class="ws-i" data-t="{t}" data-u="{u}"><span class="ws-ic {c}">{IC[ic]}</span>'
            f'<span class="ws-x">{x}{extra}</span></li>')


slides = []
for n, (id, s0, e0, head, items) in enumerate(PRE, 1):
    k = f'Before you start · {n} of {len(PRE)}'
    if items:
        body = f'<p class="ws-ti" data-t="{s0}" data-u="{items[0][0]}"><span>{k}</span>{H.escape(head)}</p><ul class="ws-l">'
        for j, (t, ic, c, x) in enumerate(items):
            u = items[j + 1][0] if j + 1 < len(items) else e0
            body += item(t, u, ic, c, x, CHIPS if id == 'nhs' and j == 2 else '')
        body += '</ul><p class="ws-dots">' + '<i></i>' * len(items) + '</p>'
        slides.append({'id': id, 's': s0, 'e': e0, 'k': k, 'h': head, 'type': 'list', 'html': body})
    elif id == 'details':
        rows = [(36.4, 'Name'), (37.7, 'NHS number'), (39.0, 'Mobile number'), (40.3, 'Email address')]
        body = ('<p class="ws-lead" data-t="35.2">These must be exactly the same in NHS login and the App:</p>'
                '<p class="ws-pair" data-t="35.2"><span class="ws-tag nhs">NHS login</span><span class="ws-eq">=</span><span class="ws-tag crim">GM Early Years App</span></p><ul class="ws-rows">')
        for j, (t, lab) in enumerate(rows):
            u = rows[j + 1][0] if j + 1 < len(rows) else 41.6
            body += f'<li class="ws-r" data-t="{t}" data-u="{u}"><span>{lab}</span><b>{IC["tick"]}Same</b></li>'
        body += ('</ul><p class="ws-v" data-t="41.6"><span class="ws-ic green">' + IC['check'] + '</span>Same in both: you can sign in.</p>'
                 '<p class="ws-no" data-t="43.6">Different? Ask your Health Visiting team.</p>')
        slides.append({'id': id, 's': s0, 'e': e0, 'k': k, 'h': head, 'type': 'details', 'html': body})
    else:
        body = ('<ul class="ws-l">' + item(47.7, 48.7, 'msg', 'crim', 'Your Health Visiting team texts you an <b>Activation Link</b>.') + '</ul>'
                '<div class="ws-bub" data-t="48.7"><p class="ws-from">GMCA</p><p>Dear Charlotte, your account for the GM Early Years App has been activated. '
                'To access the app please visit <u class="ws-lk" data-t="48.7" data-u="51.5">identity.greatermanchester.org.uk/invite/…</u></p></div>'
                '<ul class="ws-l">' + item(51.5, e0, 'phone', 'teal', 'It goes to the mobile number on your App account.') + '</ul>')
        slides.append({'id': id, 's': s0, 'e': e0, 'k': k, 'h': head, 'type': 'link', 'html': body})

i0 = s.index('var WHOLE=') + len('var WHOLE=')
W, end = json.JSONDecoder().raw_decode(s[i0:])
LINES = [g['c'][0] for g in W['segs'][1:]]
PARTS = [('Get started', 'teal'), ('Get started', 'teal'), ('NHS login', 'nhs'), ('NHS login', 'nhs'), ('GM Early Years', 'crim'), ('GM Early Years', 'crim')]
for n, g in enumerate(W['segs'][1:], 1):
    part, c = PARTS[n - 1]
    body = (f'<span class="ws-bd {c}" data-t="{g["s"]}">{n}</span><p class="ws-pt" data-t="{g["s"]}">Step {n} of 6 · {part}</p>'
            f'<p class="ws-sh" data-t="{round(g["s"] + .15, 2)}">{H.escape(g["t"])}</p><p class="ws-ln" data-t="{round(g["s"] + .4, 2)}">{H.escape(LINES[n - 1])}</p>')
    slides.append({'id': f'step{n}', 's': g['s'], 'e': round(g['s'] + 4.0, 2), 'type': 'step', 'html': body})
# the title above the video follows the screens
pre = W['segs'][0]
pre['tt'] = [next(h for (id, a, b, h, _) in PRE if a - .01 <= t < b) for t in pre['ch']]
s = s[:i0] + json.dumps(W, ensure_ascii=False) + s[i0 + end:]

# ---- full screen: draw the screens
rep("    now.textContent=fmt(ended?F.total:t);\n  }",
    "    now.textContent=fmt(ended?F.total:t);\n    slides(t);\n  }")
rep("    cur=-1; draw(); state(); play();\n", "    cur=-1; draw(); state(); play(); requestAnimationFrame(slPlace);\n")
JS = r'''  /* 5.33: "Before you start" and the step cards drawn across the screen, in time with the film */
  var SL=%s, TH='%s', slEl=null, slOn=null;
  function slBuild(){
    if(slEl) return; slEl=d.createElement('div'); slEl.className='ws'; slEl.id='wv-slide'; slEl.setAttribute('data-theme',TH); slEl.setAttribute('aria-hidden','true');
    slEl.innerHTML=SL.map(function(p){ return '<div class="ws-p ws-'+p.type+'" data-id="'+p.id+'">'+p.html+'</div>'; }).join('');
    wv.insertBefore(slEl,end); slEl.addEventListener('click',function(){ pp.click(); });
  }
  function slPlace(){
    if(!slEl||wv.hidden) return; var w=wv.getBoundingClientRect(), a=wv.querySelector('.wv-stage').getBoundingClientRect(), c=cap.getBoundingClientRect(), r=bar.getBoundingClientRect();
    slEl.style.top=(a.top-w.top)+'px'; slEl.style.height=Math.max(140,Math.min(c.bottom,r.top-2)-a.top)+'px';
    [].forEach.call(slEl.children,function(p){ p.classList.remove('tight','tighter'); p.classList.add('meas');
      [].forEach.call(p.querySelectorAll('[data-t]'),function(x){ x.setAttribute('data-m',''); });
      if(p.scrollHeight>p.clientHeight+1){ p.classList.add('tight'); if(p.scrollHeight>p.clientHeight+1) p.classList.add('tighter'); }
      [].forEach.call(p.querySelectorAll('[data-m]'),function(x){ x.removeAttribute('data-m'); }); p.classList.remove('meas'); });
  }
  function slides(t){
    var p=null;
    if(F.kind==='whole'&&!ended){ for(var j=0;j<SL.length;j++){ if(t>=SL[j].s-0.02&&t<SL[j].e-0.02){ p=SL[j]; break; } } }
    if(!p){ if(slOn){ slOn.classList.remove('on'); slOn=null; } wv.removeAttribute('data-slide'); return; }
    slBuild(); var el=slEl.querySelector('[data-id="'+p.id+'"]');
    if(el!==slOn){ if(slOn) slOn.classList.remove('on'); el.classList.add('on'); slOn=el; }
    if(!wv.hasAttribute('data-slide')){ wv.setAttribute('data-slide',''); slPlace(); }
    var on=-1;
    [].forEach.call(el.querySelectorAll('[data-t]'),function(x){ var a=+x.getAttribute('data-t'), u=x.getAttribute('data-u');
      if(t>=a) x.setAttribute('data-in',''); else x.removeAttribute('data-in');
      if(u!=null){ if(t>=a&&t<+u) x.setAttribute('data-on',''); else x.removeAttribute('data-on'); } });
    [].forEach.call(el.querySelectorAll('.ws-i'),function(x,j){ if(x.hasAttribute('data-on')) on=j; else if(on<0&&x.hasAttribute('data-in')) on=j; });
    var dots=el.querySelector('.ws-dots'); if(dots) [].forEach.call(dots.children,function(x,j){ x.className=j===on?'on':j<on?'done':''; });
    if(p.k&&kick.textContent!==p.k) kick.textContent=p.k;
  }
  window.addEventListener('resize',function(){ if(!wv.hidden) slPlace(); });
''' % (json.dumps(slides, ensure_ascii=False), TH)
rep('  function loop(){ draw(); if(!v.paused) raf=requestAnimationFrame(loop); }\n  function state(){ var s=ended',
    JS + '  function loop(){ draw(); if(!v.paused) raf=requestAnimationFrame(loop); }\n  function state(){ var s=ended')

P = '#app #wv'
css = f"""
/* 5.33 full screen: "Before you start" and the step cards drawn across the screen (theme: {TH}) */
{P} .ws{{position:absolute;left:16px;right:16px;z-index:1;font-family:'Source Sans 3',system-ui,sans-serif;cursor:pointer;-webkit-tap-highlight-color:transparent}}
{P}:not([data-slide]) .ws{{display:none}}
{P}[data-slide] #wv-f{{opacity:0;pointer-events:none}}
{P}[data-slide] #wv-cap{{color:transparent}}
{P}[data-slide] .wv-note{{display:none}}
{P} .ws :where(p,ul){{margin:0}}
{P} .ws ul{{list-style:none;padding:0}}
{P} .ws-p{{position:absolute;inset:0;display:none;flex-direction:column;justify-content:center;gap:14px;overflow:hidden;padding:18px}}
{P} .ws-p.on,{P} .ws-p.meas{{display:flex}}
{P} .ws-p.meas:not(.on){{visibility:hidden}}
{P} .ws [data-t]{{opacity:0;transform:translateY(10px);transition:opacity .45s ease,transform .45s ease}}
{P} .ws [data-t][data-in],{P} .ws [data-t][data-m]{{opacity:1;transform:none}}
{P} .ws-ti,{P} .ws-dots{{display:none}}
{P} .ws-l{{display:flex;flex-direction:column;gap:12px}}
{P} .ws-i{{position:relative;display:flex;align-items:flex-start;gap:14px;padding:14px 16px 14px 14px;border-radius:18px}}
{P} .ws-ic{{flex:none;width:40px;height:40px;border-radius:12px;display:grid;place-items:center;color:#fff}}
{P} .crim{{background:linear-gradient(160deg,#CC2A63,#A3124F)}}{P} .nhs{{background:#005EB8}}{P} .teal{{background:linear-gradient(160deg,#2B9AA6,#167784)}}{P} .grey{{background:linear-gradient(160deg,#7A8A96,#5B6B78)}}{P} .green{{background:linear-gradient(160deg,#25A36A,#17814F)}}
{P} .ws-x{{flex:1;min-width:0;padding-top:8px;font:600 18px/1.3 'Source Sans 3',system-ui,sans-serif}}
{P} .ws-x b{{font-weight:800}}
{P} .ws-chips{{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}}
{P} .ws-chips i{{font:700 15px/1 'Source Sans 3',system-ui,sans-serif;font-style:normal;padding:8px 11px;border-radius:999px}}
/* Your details */
{P} .ws-lead{{font:600 18px/1.3 'Source Sans 3',system-ui,sans-serif}}
{P} .ws-pair{{display:flex;align-items:center;gap:8px;flex-wrap:wrap}}
{P} .ws-tag{{font:800 15px/1 'Source Sans 3',system-ui,sans-serif;color:#fff;padding:8px 11px;border-radius:9px}}
{P} .ws-eq{{font:800 22px/1 Montserrat,sans-serif;color:#2DB36B}}
{P} .ws-rows{{display:flex;flex-direction:column;gap:7px}}
{P} .ws-r{{position:relative;display:flex;justify-content:space-between;align-items:center;gap:10px;padding:10px 14px;border-radius:14px;font:700 18px/1.2 'Source Sans 3',system-ui,sans-serif}}
{P} .ws-r b{{display:inline-flex;align-items:center;gap:5px;font:800 15px/1 'Source Sans 3',system-ui,sans-serif;color:#17814F}}
{P} .ws-r b svg{{width:17px;height:17px}}
{P} .ws-v{{display:flex;align-items:center;gap:12px;padding:10px 14px 10px 10px;border-radius:16px;font:700 18px/1.25 'Source Sans 3',system-ui,sans-serif}}
{P} .ws-v .ws-ic{{width:34px;height:34px;border-radius:50%}}
{P} .ws-no{{font:600 17px/1.3 'Source Sans 3',system-ui,sans-serif;padding:0 4px}}
/* Your Activation Link: the text message */
{P} .ws-bub{{margin:0 34px 0 8px;padding:12px 15px;border-radius:20px 20px 20px 6px;font:400 16px/1.32 'Source Sans 3',system-ui,sans-serif}}
{P} .ws-from{{font:700 13px/1 'Source Sans 3',system-ui,sans-serif;letter-spacing:.05em;margin:0 0 6px!important}}
{P} .ws-lk{{position:relative;text-decoration:underline;word-break:break-all;border-radius:6px;transition:box-shadow .25s}}
{P} .ws-lk[data-on]{{background:rgba(248,200,0,.38);box-shadow:0 0 0 2px rgba(248,200,0,.38)}}
/* a step's card */
{P} .ws-step{{align-items:center;text-align:center;gap:10px}}
{P} .ws-bd{{display:grid;place-items:center;width:92px;height:92px;border-radius:50%;color:#fff;font:800 46px/1 Montserrat,sans-serif;margin-bottom:8px}}
{P} .ws-pt{{font:800 14px/1.2 'Source Sans 3',system-ui,sans-serif;letter-spacing:.09em;text-transform:uppercase}}
{P} .ws-sh{{font:700 25px/1.15 Montserrat,sans-serif;letter-spacing:-.015em;max-width:340px;text-wrap:balance}}
{P} .ws-ln{{font:600 19px/1.35 'Source Sans 3',system-ui,sans-serif;max-width:330px;text-wrap:balance}}
/* smaller screens */
{P} .ws-p.tight{{gap:10px;padding:14px}}{P} .ws-p.tight .ws-l{{gap:8px}}{P} .ws-p.tight .ws-i{{padding:10px 12px 10px 10px;gap:12px}}{P} .ws-p.tight .ws-x,{P} .ws-p.tight .ws-lead,{P} .ws-p.tight .ws-v{{font-size:17px}}{P} .ws-p.tight .ws-ic{{width:36px;height:36px}}{P} .ws-p.tight .ws-x{{padding-top:7px}}
{P} .ws-p.tight .ws-r{{padding:7px 12px;font-size:17px}}{P} .ws-p.tight .ws-rows{{gap:5px}}{P} .ws-p.tight .ws-bub{{font-size:15px;padding:10px 13px}}{P} .ws-p.tight .ws-bd{{width:76px;height:76px;font-size:38px}}{P} .ws-p.tight .ws-sh{{font-size:22px}}
{P} .ws-p.tighter{{gap:8px;padding:10px 12px}}{P} .ws-p.tighter .ws-x,{P} .ws-p.tighter .ws-lead,{P} .ws-p.tighter .ws-r,{P} .ws-p.tighter .ws-v{{font-size:16px}}{P} .ws-p.tighter .ws-i{{padding:8px 10px 8px 8px}}{P} .ws-p.tighter .ws-ic{{width:32px;height:32px}}{P} .ws-p.tighter .ws-ic svg{{width:19px;height:19px}}{P} .ws-p.tighter .ws-x{{padding-top:5px}}{P} .ws-p.tighter .ws-chips{{margin-top:6px}}{P} .ws-p.tighter .ws-bub{{font-size:14px}}
@media (prefers-reduced-motion:reduce){{{P} .ws [data-t]{{transition:none;transform:none}}}}
"""
if TH in ('glass', 'focus'):
    bg = ('radial-gradient(110% 60% at 12% 6%,#DDEFF8 0%,rgba(221,239,248,0) 62%),radial-gradient(100% 55% at 95% 96%,#F9E3EC 0%,rgba(249,227,236,0) 62%),'
          'linear-gradient(170deg,#EEF6FB 0%,#F6F9FC 50%,#FBF1F5 100%)') if TH == 'glass' else \
         ('radial-gradient(110% 60% at 10% 4%,#D7F1EA 0%,rgba(215,241,234,0) 62%),radial-gradient(100% 55% at 96% 98%,#FFE6D9 0%,rgba(255,230,217,0) 62%),'
          'linear-gradient(170deg,#EEF8F5 0%,#FAFCFB 50%,#FFF4EE 100%)')
    css += f"""
{P} .ws-p{{border-radius:24px;background:{bg};box-shadow:0 22px 56px rgba(0,0,0,.42),0 0 0 1px rgba(255,255,255,.5);color:#0F2A3D}}
{P} .ws-i{{background:rgba(255,255,255,.94);box-shadow:0 8px 22px rgba(15,42,61,.10),0 0 0 1px rgba(255,255,255,.9)}}
{P} .ws-i::after{{content:"";position:absolute;inset:-5px;border-radius:22px;border:4px solid #F8C800;opacity:0;transition:opacity .25s}}
{P} .ws-i[data-on]::after{{opacity:1}}
{P} .ws-chips i{{background:#EAF2F8;color:#0E6185;box-shadow:inset 0 0 0 1.5px rgba(14,97,133,.25)}}
{P} .ws-r{{background:rgba(255,255,255,.94);color:#0F2A3D;box-shadow:0 6px 16px rgba(15,42,61,.08)}}
{P} .ws-r::after{{content:"";position:absolute;inset:-4px;border-radius:17px;border:4px solid #F8C800;opacity:0;transition:opacity .25s}}
{P} .ws-r[data-on]::after{{opacity:1}}
{P} .ws-r b{{opacity:0;transition:opacity .3s}}{P} .ws-r[data-on] b,{P} .ws-p:has(.ws-v[data-in]) .ws-r b{{opacity:1}}
{P} .ws-v{{background:#E3F4EA;color:#0F4D31;box-shadow:inset 0 0 0 1.5px rgba(23,129,79,.28)}}
{P} .ws-no{{color:#4F6472}}
{P} .ws-bub{{background:#E9E9EB;color:#111}}{P} .ws-from{{color:#6B7480}}{P} .ws-lk{{color:#0A63D6}}
{P} .ws-bd{{box-shadow:0 16px 36px rgba(15,42,61,.22),0 0 0 9px rgba(255,255,255,.65)}}
{P} .ws-pt{{color:#A3124F}}{P} .ws-sh{{color:#0F2A3D}}{P} .ws-ln{{color:#3E5363}}
"""
if TH == 'cinema':
    css += f"""
{P} .ws-p{{color:#EEF3F6;padding-left:4px;padding-right:4px}}
{P} .ws-i{{background:rgba(255,255,255,.06);box-shadow:inset 0 0 0 1px rgba(255,255,255,.08);transition:opacity .45s,background-color .3s,box-shadow .3s,transform .45s}}
{P} .ws .ws-i[data-in]:not([data-on]){{opacity:.5}}
{P} .ws-i[data-on]{{background:rgba(255,255,255,.11);box-shadow:inset 4px 0 0 #FFD84D,inset 0 0 0 1px rgba(255,216,77,.35)}}
{P} .ws-i[data-on] .ws-x{{color:#fff}}
{P} .ws-ic{{box-shadow:0 6px 18px rgba(0,0,0,.35)}}
{P} .ws-chips i{{background:rgba(108,196,230,.14);color:#BFE6F6;box-shadow:inset 0 0 0 1.5px rgba(108,196,230,.35)}}
{P} .ws-lead{{color:#fff}}
{P} .ws-r{{background:rgba(255,255,255,.06);color:#EEF3F6;box-shadow:inset 0 0 0 1px rgba(255,255,255,.08)}}
{P} .ws-r[data-on]{{background:rgba(255,255,255,.11);box-shadow:inset 4px 0 0 #FFD84D,inset 0 0 0 1px rgba(255,216,77,.35)}}
{P} .ws-r b{{color:#5FD39A;opacity:0;transition:opacity .3s}}{P} .ws-r[data-on] b,{P} .ws-p:has(.ws-v[data-in]) .ws-r b{{opacity:1}}
{P} .ws-v{{background:rgba(45,179,107,.16);color:#BFF0D4;box-shadow:inset 0 0 0 1.5px rgba(95,211,154,.4)}}
{P} .ws-v .ws-ic{{box-shadow:0 8px 22px rgba(23,138,76,.45)}}
{P} .ws-no{{color:#A9C0CC}}
{P} .ws-bub{{background:#2C2C2E;color:#F2F2F7}}{P} .ws-from{{color:#98989F}}{P} .ws-lk{{color:#5AA9FF}}
{P} .ws-bd{{box-shadow:0 10px 30px rgba(0,0,0,.45),0 0 0 10px rgba(255,255,255,.06)}}
{P} .ws-bd.teal{{box-shadow:0 10px 34px rgba(43,154,166,.5),0 0 0 10px rgba(43,154,166,.12)}}{P} .ws-bd.nhs{{box-shadow:0 10px 34px rgba(0,94,184,.55),0 0 0 10px rgba(0,94,184,.14)}}{P} .ws-bd.crim{{box-shadow:0 10px 34px rgba(204,42,99,.5),0 0 0 10px rgba(204,42,99,.13)}}
{P} .ws-pt{{color:#C9D6DF}}{P} .ws-sh{{color:#fff}}{P} .ws-ln{{color:#C6D3DB}}
"""
if TH == 'focus':
    css += f"""
{P} .ws-list{{justify-content:space-between;padding-top:22px;padding-bottom:16px}}
{P} .ws-list .ws-ti{{display:block}}
{P} .ws-list .ws-l{{display:grid;flex:1;align-items:center;justify-items:center}}
{P} .ws-list .ws-i,{P} .ws-list .ws-ti{{grid-area:1/1}}
{P} .ws-list .ws-l{{position:relative}}
{P} .ws-list .ws-ti{{position:absolute;left:18px;right:18px;top:50%;transform:translateY(-60%);text-align:center;font:700 28px/1.15 Montserrat,sans-serif;letter-spacing:-.015em;color:#0F2A3D}}
{P} .ws-list .ws-ti span{{display:block;margin-bottom:12px;font:800 14px/1.2 'Source Sans 3',system-ui,sans-serif;letter-spacing:.09em;text-transform:uppercase;color:#A3124F}}
{P} .ws-list .ws-i{{flex-direction:column;align-items:center;text-align:center;gap:18px;padding:6px 8px;background:none;box-shadow:none;max-width:330px}}
{P} .ws-list .ws-i::after{{display:none}}
{P} .ws-list .ws-ic{{width:84px;height:84px;border-radius:26px;box-shadow:0 14px 30px rgba(15,42,61,.20)}}
{P} .ws-list .ws-ic svg{{width:42px;height:42px}}
{P} .ws-list .ws-x{{padding:0;font:700 23px/1.3 'Source Sans 3',system-ui,sans-serif;text-wrap:balance}}
{P} .ws-list .ws-chips{{justify-content:center}}
{P} .ws .ws-list .ws-i[data-t],{P} .ws .ws-list .ws-ti[data-t]{{opacity:0;transform:translateY(14px)}}
{P} .ws .ws-list .ws-ti[data-on]{{opacity:1;transform:translateY(-60%)}}
{P} .ws .ws-list .ws-i[data-on],{P} .ws .ws-list .ws-i[data-m]{{opacity:1;transform:none}}
{P} .ws-list .ws-dots{{display:flex;justify-content:center;gap:8px}}
{P} .ws-dots i{{width:9px;height:9px;border-radius:5px;background:rgba(15,42,61,.18);transition:width .3s,background-color .3s}}
{P} .ws-dots i.done{{background:#0E6185}}{P} .ws-dots i.on{{width:26px;background:#A3124F}}
{P} .ws-p.tight .ws-list .ws-ic,{P} .ws-list.tight .ws-ic{{width:68px;height:68px;border-radius:22px}}{P} .ws-list.tight .ws-x{{font-size:21px}}{P} .ws-list.tighter .ws-x{{font-size:19px}}{P} .ws-list.tighter .ws-ic{{width:58px;height:58px}}
{P} .ws-details .ws-r,{P} .ws-details .ws-lead{{font-size:19px}}
"""
last = s.rindex('</style>'); s = s[:last] + css + s[last:]

NAME = {'glass': 'Mock-up: in full screen, Before you start and the step cards as frosted glass',
        'cinema': 'Mock-up: in full screen, Before you start and the step cards in the cinema style',
        'focus': 'Mock-up: in full screen, Before you start and the step cards one thing at a time'}[TH]
k = s.count('?v=' + OLD); assert k > 20
s = s.replace('?v=' + OLD, '?v=' + V)
rep('Version ' + OLD, 'Version ' + V, 2)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep('<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>',
    '<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">11 Dec 2026</span>'
    '<span class="rv5-p">' + NAME + '</span></span></div></li>'
    '<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>')
for o in outs:
    open(o, 'w', encoding='utf-8').write(s)
print('written', V, TH, len(slides), 'screens')
