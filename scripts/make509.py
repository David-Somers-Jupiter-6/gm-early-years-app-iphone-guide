"""Guide 5.09 (from 5.08), David 9 Dec 2026 – third design review: "make titles more polished and professional".
 Titles follow one system (sentence case; short enough for one line on every iPhone; the same kind of words
 for the same kind of page):
   - sections and menus are names:            How to sign in, Troubleshooting, NHS login problems, App problems
   - steps start with what you do:            Enter email and password, Enter your App code, Check your NHS login
   - help pages name the problem plainly:     No NHS login yet, Forgotten password, No security code,
                                              Wrong account holder, Someone else signing in, No Activation Link
   - Sign-in check pages: Your App account, Your NHS login, Your details, Your Activation Link, Your results
 Menu rows, search titles and links say the same words as the page they open.
 Place lines (above the title) follow one pattern: Before you start · Stage 1 · … · Stage 2 · … · Stage 3 · … ·
   About this guide.
 Opening lines: one style everywhere (the Troubleshooting and Support menus used a larger, bolder line).
 Sign-in check start page and results use the same short question names.
usage: python3 scripts/make509.py releases/GM_Early_Years_App_iPhone_v5.08.html releases/GM_Early_Years_App_iPhone_v5.09.html"""
import re, sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
V, OLD = '5.09', '5.08'

def rep(x, y, n=1):
    global s
    assert s.count(x) == n, (x[:90], s.count(x)); s = s.replace(x, y)

def bounds(pid):
    a = re.search(r'<section class="screen[^"]*" id="%s"' % re.escape(pid), s).start()
    b = s.index('</section>\n', s.index('<nav class="bnav', a)) + 11
    return a, b

def page(pid):
    a, b = bounds(pid); return s[a:b]

def put(pid, new):
    global s
    a, b = bounds(pid); s = s[:a] + new + s[b:]

def addcss(css):
    global s
    last = s.rindex('</style>'); s = s[:last] + css + s[last:]

def title(pid, new, data_title=None, menu_old=None):
    """New visible title (keeps any hidden 'Step N of M: ' words), search title and the section's label."""
    pg = page(pid)
    m = re.search(r'(<h1 class="eyt-h"[^>]*>(?:<span class="vh">[^<]*</span>)?)(.*?)(</h1>)', pg, re.S); assert m, pid
    old = re.sub(r'<[^>]+>', ' ', m.group(2)).strip()
    old = re.sub(r'\s+', ' ', old)
    pg = pg.replace(m.group(0), m.group(1) + new + m.group(3), 1)
    if data_title is not None:
        pg = re.sub(r'data-title="[^"]*"', 'data-title="%s"' % data_title, pg, count=1)
    put(pid, pg)
    return old

def place(pids, new):
    for pid in pids:
        pg = page(pid); m = re.search(r'<span class="eyt-st">[^<]*</span>', pg); assert m, pid
        put(pid, pg.replace(m.group(0), '<span class="eyt-st">%s</span>' % new, 1))

def row(old, new, n=1):
    rep('<span class="ti">%s</span>' % old, '<span class="ti">%s</span>' % new, n)

# ---------------------------------------------------------------- titles
title('s3', 'How to sign in', 'How to sign in')
title('step-5', 'Enter email and password', 'Step 3 · Enter email and password')
title('step-10', 'Enter your App code', 'Step 5 · Enter your App code')
title('ts4', 'Your details')
title('step-a', 'Check your NHS login', 'Step 1 · Check your NHS login')
title('step-c', 'Enter email and password', 'Step 2 · Enter email and password')
title('step-d', 'The security code page', 'Step 3 · The security code page')
title('step-e', 'Find the security code', 'Step 4 · Find the security code')
title('step-g', 'Wait for the check', 'Step 6 · Wait for the check')
title('step-h', 'Check your details', 'Step 7 · Check your details')
title('step-h-tip', 'If your details differ', 'Step 7 · If your details differ')
title('s4-setup', 'No NHS login yet', 'No NHS login yet')
title('s4-pw', 'Forgotten password', 'Forgotten password')
title('s4-code', 'No security code', 'No security code')
title('s4-email', 'Cannot open your email', 'Cannot open your email')
title('s4-mobile', 'Mobile number changed', 'Mobile number changed')
title('s4-name', 'Name has changed', 'Name has changed')
title('s4-gm', 'App problems', 'App problems')
title('s4-activation', 'No Activation Link', 'No Activation Link')
title('s4-activation-2', 'While you wait', 'No Activation Link: while you wait')
title('inst-7-tip', 'App installed', 'Install step 4 · App installed')
title('s4-who', 'Wrong account holder', 'Wrong account holder')
title('s4-2', 'Someone else signing in', 'Someone else signing in')
title('s5', 'Support and contacts', 'Support and contacts')
# the hidden words some steps read out before the title
rep('<span class="vh">Installation complete – Step 4 of 4: </span>', '<span class="vh">Step 4 of 4: </span>')
rep('<span class="vh">Note – Step 7 of 7: </span>', '<span class="vh">Step 7 of 7: </span>')
# the pages' own labels for screen readers
for pid, lab in [('s4-who', 'Wrong account holder'), ('s4-2', 'Someone else signing in'), ('s4-activation', 'No Activation Link'),
                 ('s4-activation-2', 'No Activation Link: while you wait'), ('s4-setup', 'No NHS login yet'), ('s4-pw', 'Forgotten password'),
                 ('s4-code', 'No security code'), ('s4-email', 'Cannot open your email'), ('s4-mobile', 'Mobile number changed'),
                 ('s4-name', 'Name has changed'), ('s4-gm', 'App problems')]:
    pg = page(pid); pg = re.sub(r'(<section class="screen[^"]*" id="%s"[^>]*? aria-label=")[^"]*(")' % re.escape(pid), r'\g<1>%s\2' % lab, pg, count=1); put(pid, pg)

# Sign-in check question pages: search titles say the new questions
for pid, q in [('ts1', 'Are you the child’s mother or primary carer?'), ('ts1b', 'Will you sign in to the App yourself?'),
               ('ts2', 'Do you have your own NHS login?'), ('ts3', 'Can you sign in to your NHS login?'),
               ('ts4', 'Are your details the same in both?'), ('ts5', 'Has your Activation Link arrived?')]:
    pg = page(pid); pg = re.sub(r'data-title="[^"]*"', 'data-title="Sign-in check · %s"' % q, pg, count=1); put(pid, pg)

# ---------------------------------------------------------------- menu rows say the page titles
row('Check your NHS login details', 'Check your NHS login')
row('Set up NHS login', 'No NHS login yet')
row('Forgotten your password', 'Forgotten password')
row('Security code not arriving', 'No security code')
row('Cannot get into your email', 'Cannot open your email')
row('Mobile number problems', 'Mobile number changed')
row('My name has changed', 'Name has changed')
row('GM Early Years App problems', 'App problems')
rep('<span class="de">Account details, Activation Link, installing</span>', '<span class="de">GM Early Years App: account, Activation Link, installing</span>')
row('The account is in someone else’s name', 'Wrong account holder')
rep('<span class="de">It must be the mother or primary carer</span>', '<span class="de">The account is in someone else’s name</span>')
row('Someone else is trying to sign in', 'Someone else signing in')
row('Activation Link problems', 'No Activation Link')
rep('<span class="de">Not arrived, or what to do with it</span>', '<span class="de">The text has not arrived</span>')
rep('<span class="de">Signing in to the GM Early Years App</span>', '<span class="de">Six short video steps</span>')
rep('aria-label="Next – Signing in to the GM Early Years App"', 'aria-label="Next – How to sign in"')
rep('To sign in to the App, follow <b>Signing in to the GM Early Years App</b>.', 'To sign in to the App, follow <b>How to sign in</b>.')
rep('See <b style="color:var(--c-accent)">NHS login problems</b>', 'See <b style="color:var(--c-accent)">NHS login problems</b>')

# ---------------------------------------------------------------- place lines: one pattern
place(['s3'], 'Stage 1 · Sign in')
place(['step-a', 'step-c', 'step-d', 'step-e', 'step-f', 'step-g', 'step-h', 'step-h-tip',
       's4-setup', 's4-cannot', 's4-pw', 's4-code', 's4-email', 's4-mobile', 's4-name'], 'Stage 2 · NHS login problems')
place(['s4-activation', 's4-activation-2', 'inst', 'a2hs', 's4-who', 's4-problems', 's4-1b', 's4-2'], 'Stage 2 · App problems')
place(['inst-1', 'inst-3', 'inst-4', 'inst-6', 'inst-7-tip'], 'Stage 2 · Installing the App')

# ---------------------------------------------------------------- same short question names on the start page and the results
pg = page('ts')
pg = pg.replace('<span style="font-size:17px">Do you have your own NHS login?</span>', '<span style="font-size:17px">Do you have NHS login?</span>', 1)
pg = pg.replace('<span style="font-size:17px">Has your Activation Link arrived?</span>', '<span style="font-size:17px">Has your link arrived?</span>', 1)
put('ts', pg)
pg = page('tsum')
assert pg.count('Do you have your own NHS login?') == 5, pg.count('Do you have your own NHS login?')
pg = pg.replace('Do you have your own NHS login?', 'Do you have NHS login?')
put('tsum', pg)

# shorter wording so the Still stuck? bar fits on the iPhone SE too
def pr(pid, x, y):
    pg = page(pid); assert pg.count(x) == 1, (pid, x[:60]); put(pid, pg.replace(x, y))
pr('s4-who', '<span class="sub">The issue</span>Your Health Visiting team creates the App account for the <b>child’s mother or primary carer</b> – the <b>account holder</b>.',
   '<span class="sub">The issue</span>The App account is for the <b>child’s mother or primary carer</b> – the <b>account holder</b>.')
pr('s4-who', '<span class="sub">What to do</span>If an account has been set up for the wrong person, contact your Health Visiting team.',
   '<span class="sub">What to do</span>If it was set up for the wrong person, contact your Health Visiting team.')
pr('s4-2', '<span class="sub">The issue</span>The App account is for the child’s mother or primary carer. A partner cannot sign in to it.',
   '<span class="sub">The issue</span>Only the account holder can sign in. A partner or relative cannot sign in for them.')
pr('s4-2', '<span class="sub">What to do</span>The person named on the account must sign in with their own NHS login. If the account is for the wrong person, ask your Health Visiting team.',
   '<span class="sub">What to do</span>The account holder signs in with their own NHS login.')
# buttons name the page they open, in the same words
rep('</svg>Go to Signing in</a>', '</svg>Start signing in</a>')
rep('</svg>Return to the sign-in check</a>', '</svg>Back to the Sign-in check</a>')
# every App problem page ends with the same Still stuck? bar (three of them had none)
pp = page('s4-problems')
stuck = pp[pp.index('<div style="flex:1"></div><div class="stuck">'):pp.index('</div></div></div>', pp.index('<div class="stuck">')) + 6]
assert stuck.endswith('</div>') and 'Still stuck?' in stuck
for pid in ['s4-who', 's4-1b', 's4-2']:
    pg = page(pid); i = pg.rindex('</section></div></div>\n<nav')
    put(pid, pg[:i] + '</section>' + stuck + '</div></div>\n<nav' + pg[i + len('</section></div></div>\n<nav'):])
for m in re.finditer(r'<section class="screen[^"]*" id="([^"]+)"', s):
    seg = s[m.start():s.index('<nav class="bnav', m.start())]
    assert len(re.findall(r'<div\b', seg)) == seg.count('</div>'), m.group(1)

CSS = '''
/* ===== 5.09 titles and opening lines ===== */
/* one style for every opening line (the menus' lead line was larger and bolder) */
#app#app#app .stage>.screen .v5 .v5m>p.lead{font-size:17px!important;font-weight:400!important;line-height:1.35!important;color:var(--c-text)!important;margin-top:0!important;margin-bottom:0!important}
'''
addcss(CSS)

# ---------------------------------------------------------------- version
s = s.replace('Version ' + OLD, 'Version ' + V)
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep('<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>',
    '<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">9 Dec 2026</span>'
    '<span class="rv5-p">Shorter, clearer page titles that follow one pattern</span></span></div></li>'
    '<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>')
open(dst, 'w', encoding='utf-8').write(s)
print('written', dst)
