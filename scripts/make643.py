"""6.43 (trial): the first build of the fix plan agreed with David on 20 Dec 2026 after the review of mock-up 6.37
(claude/HANDOVER_build_6.43.md). Built from mock-up 6.37, so it also brings mock-ups 6.36 and 6.37 to the trial.
Words, labels, Professional as the default look and one new page. No layout changes apart from Contents and the new page.

 A2  Your privacy says what the guide really keeps; Settings gets Clear my answers.
 A3  Professional is the look when none has been chosen (Dark cinema is now stored as 'dark').
 A5  Three stages everywhere (1 How to sign in, 2 Troubleshooting, 3 Support Contacts); Contents as mock-up 6.40;
     Let's sign in says "two short parts"; No Activation Link's While you wait points to How to sign in.
 B4  A help page opened from a step says where Done really goes ("Tap Done to go back to signing in").
 B5  "Tap Yes, trust this device" in How to sign in step 4 and Check your NHS login step 4; no shared-phone tips.
     Check your NHS login step 4 gets a video that shows Yes being tapped (clips/g-nhs-4b, build_nhs4b.py).
 B6  Menus (Contents, Troubleshooting, NHS login problems, GM Early Years App, Getting set up) have Back only;
     their hint reads "Tap where you want to go".
 B7  New page No App code (s4-appcode); step 5's link is "No App code arrived" and opens it.
 B8  Add to Home Screen says the videos need a signal.
 C1  Plainer words. C2 plain arrow on links that stay in the guide. C3 one name per problem page.
 C4  Search results use the Contents names; the no-results button reads Troubleshooting.
 C6  NHS login problems: Check your NHS login in its own block, "Check first". C7 the Contents label in Using this guide.
Writes preview/index.html and releases/GM_Early_Years_App_iPhone_v6.43.html. The live guide (index.html) stays at 6.22.
usage: python3 scripts/make643.py releases/GM_Early_Years_App_iPhone_v6.37.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
OLD, V = '6.37', '6.43'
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


END = '</nav>\n</section>'


def sec(i):
    """one page, sliced by its id (from its <section> to the end of its bottom bar)"""
    a = s.index(f'<section class="screen" id="{i}"'); b = s.index(END, a) + len(END); return a, b, s[a:b]


def secrep(i, a, b, n=1):
    global s
    x, y, t = sec(i); assert t.count(a) == n, (i, a[:100], t.count(a)); s = s[:x] + t.replace(a, b) + s[y:]


def secsub(i, pat, fn, n=1):
    global s
    x, y, t = sec(i); t2, k = re.subn(pat, fn, t, flags=re.S); assert k == n, (i, pat[:80], k); s = s[:x] + t2 + s[y:]


# ------------------------------------------------------------------ version
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 0, k; s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
for d_id in DOCS:
    d = get(d_id)
    if f' · {OLD} · ' not in d and f"'{OLD}'" not in d and f'mock-up {OLD} · ' not in d: continue
    d = d.replace(f' · {OLD} · ', f' · {V} · ').replace(f'mock-up {OLD} · ', f'{V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d); put(d_id, d)

# ================================================================== A3: Professional is the default look
rep("""/* mock-up 5.68: the look chosen in Settings (localStorage gmey-skin: none = Dark cinema, 'pro' = Professional,
   from 6.09 'classic' = Classic pages: the guide's own pages, no presentations opening by themselves) */""",
    """/* mock-up 5.68: the look chosen in Settings (localStorage gmey-skin). From 6.43 Professional is the look when nothing has
   been chosen: 'dark' = Dark cinema (no data-skin), 'classic' = Classic pages (from 6.09: the guide's own pages, no
   presentations opening by themselves), anything else, or nothing = Professional (data-skin="pro") */""")
rep("if(k==='pro'||k==='classic') R.setAttribute('data-skin',k);", "R.setAttribute('data-skin',k==='classic'?'classic':'pro'); if(k==='dark') R.removeAttribute('data-skin');")
rep("window.gmSetSkin=function(v){ v=v==='pro'||v==='classic'?v:''; try{ if(v) localStorage.setItem('gmey-skin',v); else localStorage.removeItem('gmey-skin'); }catch(e){}\n"
    "  if(v) R.setAttribute('data-skin',v); else R.removeAttribute('data-skin');\n"
    "  var p=v==='classic'?'pro':v;",
    "window.gmSetSkin=function(v){ v=v==='dark'||v==='classic'?v:'pro'; try{ localStorage.setItem('gmey-skin',v); }catch(e){}\n"
    "  if(v==='dark') R.removeAttribute('data-skin'); else R.setAttribute('data-skin',v);\n"
    "  var p=v==='dark'?'':'pro';")
rep("function paint(){ var k=document.documentElement.getAttribute('data-skin')||''; if(k!=='pro'&&k!=='classic') k='';   // 6.09: three looks",
    "function paint(){ var k=document.documentElement.getAttribute('data-skin')||'dark'; if(k!=='pro'&&k!=='classic') k='dark';   // 6.09: three looks; 6.43: Dark cinema is 'dark'")
secrep('settings', '<button type="button" class="set-o" role="radio" aria-checked="false" data-look="">', '<button type="button" class="set-o" role="radio" aria-checked="false" data-look="dark">')

# ================================================================== A2: privacy words, and Clear my answers in Settings
secrep('privacy', '<span>What you type and choose stays on your iPhone. It is cleared when you close the guide.</span>',
       '<span>The guide remembers the look you chose and which steps you have done, on this iPhone only. Nothing is sent to us.</span>')
secrep('settings', '<p class="set-note">Your choice is kept on this iPhone.</p></section>',
       '<p class="set-note">Your choice is kept on this iPhone.</p></section>'
       '<section class="card set-card set-ans"><h2 class="lbl" id="set-ans">Your answers</h2>'
       '<a class="sbtn set-clear" id="set-clear" role="button" href="#settings"><span class="set-c0">Clear my answers</span>'
       '<span class="set-c1" aria-hidden="true"><svg aria-hidden="true" focusable="false" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
       'stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>Answers cleared</span></a>'
       '<p class="set-note set-ans-n">This forgets which steps you have done. Your look is kept.</p>'
       '<p class="vh" id="set-cleared" role="status" aria-live="polite"></p></section>')
rep(" sec.addEventListener('click',function(e){ var b=e.target.closest('.set-o'); if(!b) return; gmSetSkin(b.getAttribute('data-look')); paint(); });\n paint(); })();",
    " sec.addEventListener('click',function(e){ var b=e.target.closest('.set-o'); if(!b) return; gmSetSkin(b.getAttribute('data-look')); paint(); });\n paint();\n"
    " /* 6.43 (A2): Clear my answers forgets how far you got and what you answered in How to sign in, Check your NHS login and\n"
    "    How to install the App (and this visit's Done ticks). The look is kept. Presentations already open start afresh. */\n"
    " var clr=document.getElementById('set-clear'), msg=document.getElementById('set-cleared');\n"
    " function clearAnswers(){ try{ ['gmey-how-to-sign-in','gmey-check-nhs-login','gmey-install-app'].forEach(function(k){ localStorage.removeItem(k); }); }catch(e){}\n"
    "  try{ sessionStorage.removeItem('gmey-stages'); }catch(e){}\n"
    "  ['hsi','cnl','ins','sig'].forEach(function(i){ var f=document.querySelector('#'+i+'-ov iframe'); if(f){ try{ f.srcdoc=f.srcdoc; }catch(e){} } });\n"
    "  clr.classList.add('done'); if(msg) msg.textContent='Your answers have been cleared.'; }\n"
    " if(clr){ clr.addEventListener('click',function(e){ e.preventDefault(); clearAnswers(); });\n"
    "  clr.addEventListener('keydown',function(e){ if(e.key===' '||e.key==='Spacebar'){ e.preventDefault(); clearAnswers(); } }); }\n"
    " if(window.MutationObserver&&msg) new MutationObserver(function(){ if(!sec.classList.contains('on')){ msg.textContent=''; clr.classList.remove('done'); } }).observe(sec,{attributes:true,attributeFilter:['class']});\n"
    " })();")

# ================================================================== A5: three stages everywhere
# --- Contents, as mock-up 6.40
x, y, t = sec('contents')
lis = re.findall(r'<li>.*?</li>', t, flags=re.S); assert len(lis) == 8
L = {re.search(r'href="#([^"]+)"', l).group(1): l for l in lis}


def row(l, href, ti, de):
    l = re.sub(r'href="#[^"]+"', f'href="#{href}"', l, count=1)
    l, k = re.subn(r'<span class="ti">[^<]*</span><span class="de">[^<]*</span>', f'<span class="ti">{ti}</span><span class="de">{de}</span>', l); assert k == 1, ti
    return l


start = L['cover'] + row(L['intro'], 'intro', 'Welcome', 'What this guide does, and how to use it') + row(L['bys'], 'hv', 'Your Health Visiting team', 'Find your team and how to contact them')
stages = (row(L['s3'], 's3', '1 · How to sign in', 'Six short video steps') + row(L['s4'], 's4', '2 · Troubleshooting', 'Checks before you sign in, and problems')
          + row(L['s5'], 's5', '3 · Support Contacts', 'Who to contact, and other formats'))
a = t.index('<h2 class="lbl tocg">Start here</h2>'); b = t.index('<h2 class="lbl tocg">About</h2>')
t = (t[:a] + '<h2 class="lbl tocg">Start here</h2><nav class="card cnt" aria-label="Start here"><ul class="list">' + start + '</ul></nav>'
     '<h2 class="lbl tocg">The guide in 3 stages</h2><nav class="card cnt" aria-label="The guide in 3 stages"><ul class="list">' + stages + '</ul></nav>' + t[b:])
assert t.count('<li>') == 8 and '4 stages' not in t and 'Before you' not in t
s = s[:x] + t + s[y:]

# --- the stage labels in the title boxes (seen in Classic pages, read out in the others)
rep('<span class="st-n">Stage 1 · </span>Before you sign in', 'Before you sign in')            # no longer a stage of its own
rep('<span class="st-n">Stage 2 · </span>How to sign in', '<span class="st-n">Stage 1 · </span>How to sign in')
k = s.count('<span class="st-n">Stage 3 · </span>'); assert k == 33, k; s = s.replace('<span class="st-n">Stage 3 · </span>', '<span class="st-n">Stage 2 · </span>')
k = s.count('<span class="st-n">Stage 4 · </span>'); assert k == 5, k; s = s.replace('<span class="st-n">Stage 4 · </span>', '<span class="st-n">Stage 3 · </span>')
d = get('sup-doc'); d = drep(d, '"bar": "Stage 4"', '"bar": "Stage 3"'); put('sup-doc', d)

# --- Let's sign in: "two short parts" (the guide's stages are now the three in Contents)
d = get('sig-doc')
d = drep(d, '"bar": "Stages 1 and 2"', '"bar": "Parts 1 and 2"'); d = drep(d, 'It takes [two short stages].', 'It takes [two short parts].')
d = drep(d, '"k": "Stage 1"', '"k": "Part 1"'); d = drep(d, '"k": "Stage 2"', '"k": "Part 2"'); d = drep(d, 'You can go back to either stage at any time.', 'You can go back to either part at any time.')
put('sig-doc', d)
secrep('signin', 'It takes two short stages: 5 quick checks', 'It takes two short parts: 5 quick checks')

# --- How this guide works (a Classic page): three stages
x, y, t = sec('how')
t = drep(t, 'There are 4 stages:', 'There are 3 stages:')
rows = re.findall(r'<div class="hw4-r".*?</span></span></div>', t, flags=re.S); assert len(rows) == 4 and '1 · Before you sign in' in rows[0]
t = t.replace(rows[0], '')
for o, n in (('2 · How to sign in', '1 · How to sign in'), ('3 · Troubleshooting', '2 · Troubleshooting'), ('4 · Support Contacts', '3 · Support Contacts')): t = drep(t, o, n)
t = drep(t, 'If it does not work, find out why.', 'Checks before you sign in, and problems.')
s = s[:x] + t + s[y:]

# --- No Activation Link, While you wait: on to How to sign in
secrep('s4-activation-2', 'Go back to <a href="#bys">Before you sign in</a>, then follow the <a href="#s3">sign-in steps</a>.',
       'Go to <a href="#s3">How to sign in</a> and follow the steps.')
secsub('s4-activation-2', r'<a class="pbtn" href="#bys">(<svg.*?</svg>)Back to Before you sign in</a>',
       lambda m: '<a class="pbtn" href="#s3"><svg aria-hidden="true" focusable="false" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.1" '
                 'stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0"><rect x="6" y="2.5" width="12" height="19" rx="2.5"></rect><path d="M10 12l4-0M12.5 10l2 2-2 2"></path></svg>Go to How to sign in</a>')

# ================================================================== B6: a menu has Back only
OFF = '<a class="nav-btn nav-next off" href="#{0}" aria-hidden="true" tabindex="-1"><span>Next</span>'
for pid, old_hint in (('contents', 'Choose where to start'), ('s4', 'Choose where to start'), ('s4-nhs', 'Choose the problem you have'),
                      ('s4-gm', 'Choose the problem you have'), ('s4-set', 'Choose what you need help with')):
    secrep(pid, f'<span>{old_hint}</span></p>', '<span>Tap where you want to go</span></p>')
    secsub(pid, r'<a class="nav-btn nav-next(?: nav-done)?" href="#[^"]+"(?: aria-label="[^"]*")?><span>(?:Next|Done)</span>', lambda m: OFF.format(pid))

# ================================================================== C1: plainer words (fixed pages)
secrep('s4', '<p class="lead">Something did not work? Find the problem here.</p>', '<p class="lead">Something not working? Find it here.</p>')
k = s.count('Enter credentials'); assert k == 23, k; s = s.replace('Enter credentials', 'Email and password')   # How to sign in step 3, Check your NHS login step 2, wherever named
# its heading at the top of the step is "Email & password" (as mock-up 6.39): "EMAIL AND PASSWORD" is wider than every other heading,
# and one heading size is shared by all the presentations, so the longer words would have made every heading smaller
for d_id in DOCS:
    d = get(d_id); d = drep(d, '"What you’ll need", "Email and password", "App code"', '"What you’ll need", "Email & password", "App code"'); put(d_id, d)
for d_id in ('hsi-doc', 'cnl-doc'):
    d = get(d_id); d = drep(d, "{title:'Email and password', g:'nhs',", "{title:'Email and password', h:'Email & password', g:'nhs',"); put(d_id, d)

# ================================================================== C3: one name for each problem page (list, title, Search)
NAMES = {'s4-pw': ('Forgotten password', 'Forgot password', 'Forgot password'),
         's4-email': ('Cannot open your email', 'Can’t open email', 'Cannot open email'),
         's4-mobile': ('Mobile number changed', 'Mobile changed', 'New mobile number'),
         's4-who': ('Wrong account holder', 'Account holder', 'Account holder'),
         's4-2': ('Someone else signing in', 'Someone else', 'Someone else'),
         's4-1b': ('Partner’s details used', 'Partner’s details', 'Partner’s details'),
         's4-problems': ('Details do not match', 'Details don’t match', 'Details don’t match')}
for pid, (lst, ttl, new) in NAMES.items():
    secrep(pid, f'data-title="{lst}" aria-label="{lst}"', f'data-title="{new}" aria-label="{new}"')
    secrep(pid, f'<span class="tx-o">{lst}</span><span class="tx-n">{ttl}</span>', f'<span class="tx-o">{new}</span><span class="tx-n">{new}</span>')
    menu = 's4-nhs' if pid in ('s4-pw', 's4-email', 's4-mobile') else 's4-gm'
    secrep(menu, f'href="#{pid}"><span class="t t34{" nhs" if menu == "s4-nhs" else ""}">', f'href="#{pid}"><span class="t t34{" nhs" if menu == "s4-nhs" else ""}">')   # the row is there
    secsub(menu, r'(href="#%s">.*?<span class="ti">)%s(</span>)' % (re.escape(pid), re.escape(lst)), lambda m, new=new: m.group(1) + new + m.group(2))
secrep('search', '<a class="srch-tp" href="#s4-pw">Forgotten password</a>', '<a class="srch-tp" href="#s4-pw">Forgot password</a>')

# ================================================================== C6: NHS login problems, Check your NHS login in its own block
x, y, t = sec('s4-nhs')
m = re.search(r'<li><a class="li cmp" href="#step-a">.*?</li>', t, flags=re.S); chk = m.group(0)
t = t.replace(chk, '')
t = drep(t, '<h2 class="lbl tsg-l">Problems</h2>', '<h2 class="lbl tsg-l">Check first</h2><nav class="card tsg-c tsg-k" aria-label="Check first"><ul class="list">' + chk + '</ul></nav><h2 class="lbl tsg-l">Problems</h2>')
s = s[:x] + t + s[y:]

# ================================================================== B7: the new page, No App code
ICON_CODE = '<path d="M4 4.5h16a1 1 0 0 1 1 1V16a1 1 0 0 1-1 1H9l-5 4V5.5a1 1 0 0 1 1-1z"></path><path d="M8 10.8h.01M12 10.8h.01M16 10.8h.01" stroke-width="3"></path>'
x, y, t = sec('s4-help')
p = t
p = drep(p, '<section class="screen" id="s4-help" data-sec="Section 5 · Support" data-title="Still need help?" aria-label="Still need help?">',
         '<section class="screen" id="s4-appcode" data-sec="Section 5 · Support" data-title="No App code" aria-label="No App code">')
p, k = re.subn(r'(<span class="eyt-t">)<svg.*?</svg>', lambda m: m.group(1) + '<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">' + ICON_CODE + '</svg>', p, count=1, flags=re.S); assert k == 1
p = drep(p, '</span>Troubleshooting</span></span></div>', '</span>GM Early Years App</span></span></div>')
p = drep(p, '<span class="tx-o">Still need help?</span><span class="tx-n">Still need help?</span>', '<span class="tx-o">No App code</span><span class="tx-n">No App code</span>')
p = drep(p, '<span class="nt-s" aria-hidden="true">Troubleshooting</span>', '<span class="nt-s" aria-hidden="true">GM Early Years App</span>')
p = drep(p, 'You are not on your own.</p>', 'This can be put right.</p>')
p = drep(p, 'You have followed this guide but still cannot sign in to the App.', 'You tapped Send Code, but the code from the GM Early Years App did not arrive.')
p = drep(p, '<b>GM Early Years App Support</b></p>', '<b>GM Early Years App Support</b><span class="fo2" style="display:block;font-size:15px;color:var(--c-text-2)">They can check how your account is set up.</span></p>')
p = drep(p, 'Email us with the step that failed and any error message. <b>Never send passwords or security codes.</b>',
         'Email GM Early Years App Support. They will check that your account holds only your own contact details. If it does not, they will ask you to contact your Health Visiting team.')
HV_ICON = ('<svg aria-hidden="true" focusable="false" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0">'
           '<circle cx="9" cy="8" r="3.5"></circle><path d="M2.5 20a6.5 6.5 0 0 1 13 0"></path><circle cx="17" cy="9" r="2.8"></circle><path d="M16 14.2a5.5 5.5 0 0 1 6 5.8"></path></svg>')
p = drep(p, '</span></span></a></section></div></div>',
         '</span></span></a><a class="sbtn apc-hv" href="#s5-hv">' + HV_ICON + '<span>Your Health Visiting team</span></a></section></div></div>')
p = drep(p, '<a class="pbtn" style="margin:2px 0 12px" href="mailto:', '<a class="pbtn" style="margin:2px 0 10px" href="mailto:')
p = drep(p, '<a class="nav-btn nav-back" href="#s4">', '<a class="nav-btn nav-back" href="#s4-gm">')
p = drep(p, '<a class="nav-btn nav-next nav-done" href="#s4" data-start="s4-help" aria-label="Done – go back to where you were">',
         '<a class="nav-btn nav-next nav-done" href="#s4-gm" data-start="s4-appcode" aria-label="Done – go back to where you chose this topic">')
a2, b2, _ = sec('s4-2')                      # the last GM Early Years App problem page: the new page follows it (page 41)
s = s[:b2] + '\n' + p + s[b2:]
# its row in GM Early Years App > Problems, after No Activation Link
x, y, t = sec('s4-gm')
m = re.search(r'<li><a class="li cmp" href="#s4-activation">.*?</li>', t, flags=re.S); r0 = m.group(0)
r1 = r0.replace('href="#s4-activation"', 'href="#s4-appcode"')
r1, k = re.subn(r'(<span class="t t34"><svg[^>]*>).*?(</svg>)', lambda m: m.group(1) + ICON_CODE + m.group(2), r1, count=1, flags=re.S); assert k == 1
r1 = drep(r1, '<span class="ti">No Activation Link</span><span class="de">The text has not arrived</span>', '<span class="ti">No App code</span><span class="de">The App’s code has not arrived</span>')
t = t.replace(r0, r0 + r1); s = s[:x] + t + s[y:]
# page numbers: the new page is 41 of 55
def renum(m):
    n = int(m.group(2)); return m.group(1) + str(n + (1 if n >= 41 else 0)) + m.group(3) + '55'
s, k1 = re.subn(r'(aria-label="Contents \(page )(\d+)( of )54', renum, s); s, k2 = re.subn(r'(<span class="count">)(\d+)( / )54', renum, s)
assert k1 == 54 and k2 == 55, (k1, k2)   # the new page is a copy of page 41, so it is counted here too
x, y, t = sec('s4-appcode'); t = drep(t, 'aria-label="Contents (page 42 of 55)"', 'aria-label="Contents (page 41 of 55)"'); t = drep(t, '<span class="count">42 / 55</span>', '<span class="count">41 / 55</span>'); s = s[:x] + t + s[y:]
nums = [int(n) for n in re.findall(r'<span class="count">(\d+) / 55</span>', s)]; assert nums == list(range(1, 56)), nums

# with six problems the page is taller: on GM Early Years App the short names need their descriptions, so the fitter first uses the
# short line and closes the gaps (steps 4, 2, 3), and only then hides the descriptions (step 1)
rep("{id:'s4-nhs',pre:'f',N:9,last:'.tsg>.card:last-child'}", "{id:'s4-nhs',pre:'f',N:11,last:'.tsg>.card:last-child'}")
rep("{id:'s4-gm',pre:'f',N:9,last:'.tsg>.card:last-child'}", "{id:'s4-gm',pre:'f',N:9,last:'.tsg>.card:last-child',ord:[4,2,3,1,5,6,7,8,9]}")
rep("var k=0; while(over(sc,c)&&k<c.N){ k++; p.classList.add(c.pre+k); } p.setAttribute('data-fit',k); }); }",
    "var k=0; while(over(sc,c)&&k<c.N){ k++; p.classList.add(c.pre+(c.ord?c.ord[k-1]:k)); } p.setAttribute('data-fit',k); }); }   /* 6.43: a page may give things up in its own order */")

# ================================================================== B8: Add to Home Screen, the videos need a signal
secrep('a2hs', 'It then opens with one tap, like an app, even without a signal.</p>', 'It then opens with one tap, like an app, even without a signal. The videos still need a signal.</p>')

# ================================================================== C4: Search uses the Contents names
secrep('search', '<a class="srch-nb" href="#s4">Support</a>', '<a class="srch-nb" href="#s4">Troubleshooting</a>')
rep("var sc=d.createElement('span'); sc.className='srch-s'; sc.textContent=e.sec;",
    "var sc=d.createElement('span'); sc.className='srch-s'; sc.textContent=SECN[e.sec]||e.sec;   /* 6.43 (C4): the names in Contents */")
rep("  function norm(t){ return (t||'').toLowerCase()",
    "  var SECN={'Welcome':'Start here','Section 1 · How this guide works':'Start here','Section 2 · Your Health Visiting team':'Start here',\n"
    "    'Section 3 · Let’s sign in':'Troubleshooting','Section 3 · Before you sign in':'Troubleshooting','Section 4 · Signing in':'How to sign in',\n"
    "    'Section 5 · Support':'Troubleshooting','Section 6 · Contacts':'Support Contacts'};\n"
    "  function norm(t){ return (t||'').toLowerCase()")

# ================================================================== the presentations' words
# ---- How to sign in
d = get('hsi-doc')
d = drep(d, "{s:4.2,t:'Tap [Accept all cookies].', n:'Or choose your own cookies.', arr:", "{s:4.2,t:'Tap [Accept all cookies], or choose your own.', arr:")
d = drep(d, "t:'Tap the [Security code] box, then tap your code.'", "t:'Tap the [Security code] box, then tap the code shown above the keyboard.'")
d = drep(d, "t:'Tap the [code box], then tap your code.'", "t:'Tap the [code box], then tap the code shown above the keyboard.'")
d = drep(d, "t:'Tap [Yes, trust this device], then tap [Continue].', n:'Shared phone? Tap Not now.', arr:", "t:'Tap [Yes, trust this device], then tap [Continue].', arr:")
d = drep(d, "['link','It won’t let me sign in',GUIDE+'#s4-cannot']", "['link','NHS login won’t let me in',GUIDE+'#s4-cannot']")
d = drep(d, "['link','No code arrived',GUIDE+'#s4-help']", "['link','No App code arrived',GUIDE+'#s4-appcode']")
put('hsi-doc', d)
# ---- Check your NHS login
d = get('cnl-doc')
d = drep(d, "t:'Tap the [Security code] box, then tap your code.'", "t:'Tap the [Security code] box, then tap the code shown above the keyboard.'")
d = drep(d, "['link','It won’t let me sign in',GUIDE+'#s4-cannot']", "['link','NHS login won’t let me in',GUIDE+'#s4-cannot']")
d = drep(d, "p:'Next, you’ll choose whether to trust this iPhone.'", "p:'Next, you’ll trust this device.'")
d = drep(d, """ {title:'Trust this device', g:'nhs', vid:'g-nhs-4', total:9.0,
  tasks:[{s:0,   t:'Tap [Not now], then tap [Continue].', n:'Your own iPhone? You can tap Yes instead.'},
         {s:3.6, t:'Wait while NHS login [checks your details].', arr:{t:'This is the NHS login page, [Your NHS account].', ic:'nhs', at:6.6}}],""",
         """ {title:'Trust this device', g:'nhs', vid:'g-nhs-4b', total:9.4,
  tasks:[{s:0,   t:'Tap [Yes, trust this device], then tap [Continue].'},
         {s:4.2, t:'Wait while NHS login [checks your details].', arr:{t:'This is the NHS login page, [Your NHS account].', ic:'nhs', at:7.0}}],""")
put('cnl-doc', d)
for n in ('mp4', 'jpg'): assert (ROOT / f'clips/g-nhs-4b.{n}').exists(), n
# ---- C2: a plain arrow on links that stay in the guide (answer screens, results Get help); box-and-arrow only for other websites
for d_id in ('hsi-doc', 'cnl-doc', 'ins-doc'):
    d = get(d_id)
    d = drep(d, """if(k==='link'||k==='ext') return '<a class="bt sec full" href="'+esc(b[2])+'" target="_blank" rel="noopener">'+esc(b[1])+svg(EXT)+'</a>';""",
             """if(k==='link'||k==='ext') return '<a class="bt sec full" href="'+esc(b[2])+'" target="_blank" rel="noopener">'+esc(b[1])+svg(k==='ext'?EXT:ARR)+'</a>';   /* 6.43: a link that stays in the guide has a plain arrow */""")
    d = drep(d, """rel="noopener">Get help'+svg(EXT)+'</a>""", """rel="noopener">Get help'+svg(ARR)+'</a>""")
    put(d_id, d)
# ---- the Classic step data: the shared-phone tip goes there too (B5)
rep('"notes": [null, null, null, "Shared phone? Tap Not now."]', '"notes": [null, null, null, null]')
rep('"g": 1, "n": "Shared phone? Tap Not now."}', '"g": 1, "n": null}')
assert 'Shared phone' not in s and 'Not now' not in s and 'You can tap Yes instead' not in s
# ---- C7: Using this guide: the yellow Contents label takes the place of the word under the Contents button
d = get('wel-doc')
d = drep(d, 'html.touring #pg{visibility:hidden}', 'html.touring #bx::after{visibility:hidden}   /* 6.43: the yellow name stands in for the word under the button */\nhtml.touring #pg{visibility:hidden}')
put('wel-doc', d)

# ================================================================== B4: a help page opened from a step says where Done goes
STYLE = """<style>/* 6.43 */
/* B7: No App code, the second button (to Your Health Visiting team) under the email button */
#app#app#app .stage>#s4-appcode.screen .v5 a.sbtn.apc-hv{display:flex;align-items:center;justify-content:center;gap:10px;min-height:48px;margin:0 0 14px;padding:0 16px;font-size:17px;font-weight:700;text-decoration:none}
#app#app#app .stage>#s4-appcode.screen.tighter .v5 a.pbtn br,#app#app#app .stage>#s4-appcode.screen.tighter .v5 a.pbtn span span{display:none!important}   /* the smallest iPhone in Safari: the button keeps its name, the address is in the email it opens */
#app#app#app .stage>#s4-appcode.screen.tighter .v5 a.sbtn.apc-hv{min-height:44px;margin-bottom:10px}
/* C6: NHS login problems has one more block. Two more steps for the smallest iPhone: only the last label stays, then the rows give 2 px */
#app#app#app .stage>.screen#s4-nhs.f10 .v5 .tsg .tsg-l:not(:last-of-type){display:none!important}
#app#app#app .stage>.screen#s4-nhs.f10 .v5 .v5m.tsg{--t-gap:6px;--t-top:3px}
#app#app#app .stage>.screen#s4-nhs.f11 .v5 .v5m.tsg{--t-row:40px}
/* A2: Settings, Clear my answers */
#settings .set-ans{gap:10px}
#app#app#app .stage>#settings.screen .v5 a.sbtn.set-clear{display:flex;align-items:center;justify-content:center;min-height:48px;padding:0 16px;font-size:17px;font-weight:700;text-decoration:none}
#settings .set-clear .set-c1{display:none;align-items:center;gap:8px}
#settings .set-clear.done .set-c0{display:none}
#settings .set-clear.done .set-c1{display:inline-flex}
#app#app#app .stage>#settings.screen .v5 a.sbtn.set-clear.done{color:#1B7A4B;border-color:rgba(27,122,75,.45)}
#settings #set-cleared{position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
#settings .set-ans-n{display:none}
@media (min-height:790px){#settings .set-ans-n{display:block}}
/* shorter iPhones: the Look card gives up its sentence and note, and the rows a little height, so both cards fit */
@media (max-height:700px){#settings .set-card{padding-top:10px;padding-bottom:10px;gap:8px}#settings .set-card>.set-p,#settings .set-card>.set-note{display:none}#settings .set-ans{gap:6px}}
@media (max-height:600px){#app#app#app .stage>#settings.screen .v5 .v5m{gap:8px!important;padding-top:8px!important}#settings .set-o{min-height:58px;padding-top:4px;padding-bottom:4px}#settings .set-sw{height:46px}#settings .set-sw i:nth-child(1){top:8px}#settings .set-sw i:nth-child(2){top:17px;height:11px}#settings .set-sw i:nth-child(3){bottom:5px;height:8px}
 #app#app#app .stage>#settings.screen .v5 a.sbtn.set-clear{min-height:44px}#settings .set-opts{gap:8px}}
</style>
<script>/* 6.43 (B4): a help page opened from a step (How to sign in, Check your NHS login, How to install the App) has a Done
   that goes back to that step, so its hint says so. Opened from a list, it still says "back to the list". */
(function(){ var d=document, HINT='Tap Done to go back to the list', FROM={s3:'signing in','step-a':'your NHS login check',inst:'installing the App'};
 var KEEP={'s4-activation':1,hv:1,'s5-hv':1,'s5-2':1,'s5-gmdp':1}, ORG={}, last='';
 function span(s){ return s&&s.querySelector('.bnav .eyt-hint span'); }
 [].forEach.call(d.querySelectorAll('.stage>.screen'),function(s){ var h=span(s); if(h&&h.textContent===HINT&&s.querySelector('.bnav .nav-done[data-start]')){ s.setAttribute('data-hint0','1'); KEEP[s.id]=1; } });
 function now(){ var s=d.querySelector('.stage>.screen.on'); if(!s||s.id===last) return; var p=last; last=s.id;
  ORG[s.id]=FROM[p]?p:(KEEP[p]?(ORG[p]||''):'');
  if(s.hasAttribute('data-hint0')){ var h=span(s); if(h) h.textContent=ORG[s.id]?'Tap Done to go back to '+FROM[ORG[s.id]]:HINT; } }
 if(window.MutationObserver) new MutationObserver(now).observe(d.getElementById('stage'),{attributes:true,attributeFilter:['class'],subtree:true});
 now(); })();
</script>
"""
a = s.index('<script>/* 6.24 mock-up: keep each new title on one line'); s = s[:a] + STYLE + s[a:]

# ================================================================== revision history: one row for 6.43 (in place of the 6.36 and 6.37 mock-up rows)
rows = list(re.finditer(r'<li><div class="li cmp rv5"><span class="rv5-v">(?:6\.37|6\.36)</span>.*?</li>', s)); assert len(rows) == 2
assert s[rows[0].start():rows[-1].end()] == ''.join(m.group(0) for m in rows)
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">20 Dec 2026</span>'
       '<span class="rv5-p">Trial, with mock-ups 6.36 and 6.37 (How to install the App step by step, with new videos). From the review: Professional is the look '
       'unless another is chosen; the guide in 3 stages; menus have Back only; one name for each problem page; a new No App code page; '
       'plainer words in the steps; Clear my answers in Settings</span></span></div></li>')
s = s[:rows[0].start()] + ROW + s[rows[-1].end():]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', 'preview/index.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
