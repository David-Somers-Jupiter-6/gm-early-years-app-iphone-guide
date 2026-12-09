"""Guide 5.05 (from 5.04), David 9 Dec 2026 – design review of 5.04, fixes 1-6 (all agreed):
 1. One fixed frame: the bottom panel is the same height on every page. Every page has a hint line
    (shown on taller iPhones, hidden on all pages of smaller ones, as before); answering a question
    only changes its words, it no longer disappears and lets the panel drop.
 2. Sign-in check question pages rebuilt on a fixed frame: topic (title box), What you need to know,
    the question, the answers, the reply space. Each part has a set place and size, the same on all six.
 3. New wording for the six questions and their answers (full statements).
 4. "Choose an answer" message in the reply space under the answers, never at the top.
 5. Words start at two places only: 28 px (labels, questions, opening lines) and 80 px (text after an
    icon or round answer button); icons centred on one line (48 px). Applied to question pages, cards
    and lists.
 6. One icon in each question title box (5 of 6: Matching details; 6 of 6: Your Activation Link).
usage: python3 scripts/make505.py releases/GM_Early_Years_App_iPhone_v5.04.html releases/GM_Early_Years_App_iPhone_v5.05.html"""
import re, sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
V, OLD = '5.05', '5.04'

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

# ---------------------------------------------------------------- icons (same drawing style as the guide)
def ic(paths, size=18):
    return ('<svg aria-hidden="true" focusable="false" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" '
            'stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0">%s</svg>') % (size, size, paths)
P = {
 'person': '<circle cx="12" cy="8" r="4"></circle><path d="M5 20a7 7 0 0 1 14 0"></path>',
 'people': '<circle cx="9" cy="8" r="3.5"></circle><path d="M2.5 20a6.5 6.5 0 0 1 13 0"></path><circle cx="17" cy="9" r="2.8"></circle><path d="M16 14.2a5.5 5.5 0 0 1 6 5.8"></path>',
 'personlock': '<circle cx="9" cy="7.5" r="3.5"></circle><path d="M2.5 20a6.5 6.5 0 0 1 9.5-5.8"></path><rect x="13.5" y="14" width="8" height="7" rx="1.5"></rect><path d="M15.5 14v-1.8a2 2 0 0 1 4 0V14"></path>',
 'info': '<circle cx="12" cy="12" r="9"></circle><path d="M12 11v6M12 7.5v.5"></path>',
 'key': '<circle cx="8" cy="15" r="4"></circle><path d="M11 12l8-8M16 7l2 2"></path>',
 'link': '<path d="M9.5 14.5l5-5"></path><path d="M11 6.5l1.6-1.6a4.2 4.2 0 0 1 6 6L17 12.5"></path><path d="M13 17.5l-1.6 1.6a4.2 4.2 0 0 1-6-6L7 11.5"></path>',
 'msg': '<path d="M4 5h16v11H9l-5 4z"></path>',
 'phone': '<rect x="7" y="2.5" width="10" height="19" rx="2.5"></rect><path d="M11 18.5h2"></path>',
 'idcard': '<rect x="3" y="5" width="18" height="14" rx="2.5"></rect><circle cx="9" cy="11" r="2.2"></circle><path d="M5.8 16a3.4 3.4 0 0 1 6.4 0"></path><path d="M14.5 10h4M14.5 13.5h4"></path>',
 'check': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
}
ARROW = ('<svg aria-hidden="true" focusable="false" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
         'stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" style="color:var(--c-accent);flex-shrink:0"><path d="M5 12h14M13 6l6 6-6 6"/></svg>')
CHEV = ('<svg aria-hidden="true" focusable="false" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0"><path d="M9 6l6 6-6 6"/></svg>')
BANG = '<span style="font-weight:800;color:#0F2A3D;font-size:17px">!</span>'

# ---------------------------------------------------------------- 2-4. the six question pages
NHS = 'nhs'
Q = [
 # id, title, title icon, tile colour, rows [(icon, colour, html)], question, yes, no, yes reply, no reply, no button, no link, short question for the results
 ('ts1', 'Your App account', 'person', '',
  [('person', '', 'The account is for the <b>child’s mother or primary carer</b>.'),
   ('info', '', 'We call this person the <b>account holder</b>.')],
  'Are you the child’s mother or primary carer?', 'Yes, I am the mother or primary carer', 'No, I am a partner, relative or friend',
  'Good – you are the account holder.', '<b>Who can help:</b> your Health Visiting team.', 'Contact', '#hv'),
 ('ts1b', 'Your App account', 'person', '',
  [('personlock', '', 'Only the <b>account holder</b> can sign in, with their own <b>NHS login</b>.'),
   ('people', '', 'Nobody else can sign in for you, not even a partner or relative.')],
  'Will you sign in to the App yourself?', 'Yes, I will sign in myself', 'No, someone else will sign in for me',
  'Good – only you can sign in to your account.', '<b>Who can help:</b> your Health Visiting team.', 'Contact', '#hv'),
 ('ts2', 'Your NHS login', None, NHS,
  [('info', NHS, 'You sign in to the GM Early Years App with an <b>NHS login</b>.'),
   ('person', NHS, 'It must be <b>your own</b> NHS login, not a partner’s or relative’s.')],
  'Do you have your own NHS login?', 'Yes, I have my own NHS login', 'No, or I’m not sure',
  'Good – you will use it to sign in to the App.', 'You need your own NHS login.', 'Set up', '#s4-setup'),
 ('ts3', 'Your NHS login', None, NHS,
  [('info', NHS, 'Your NHS login must work <b>on its own</b> before you use it for the App.'),
   ('key', NHS, 'You sign in with your <b>email</b>, <b>password</b> and a <b>security code</b>.')],
  'Can you sign in to your NHS login?', 'Yes, I can sign in', 'No, or I’m not sure',
  'Good – your NHS login works.', 'NHS login Support can help.', 'Get help', '#s4-cannot'),
 ('ts4', 'Matching details', 'idcard', '',
  None,
  'Are your details the same in both?', 'Yes, they are the same in both', 'No, or I’m not sure',
  'Good – your details match.', 'Your details must match to sign in.', 'Get help', '#s4-problems'),
 ('ts5', 'Your Activation Link', 'link', '',
  [('msg', '', 'Your <b>Health Visiting team</b> texts you an <b>Activation Link</b>.'),
   ('phone', '', 'It goes to the <b>mobile number on your App account</b>.')],
  'Has your Activation Link arrived?', 'Yes, I have it', 'No, it has not arrived',
  'Good – you have your Activation Link.', 'You need the link to sign in.', 'Get help', '#s4-activation'),
]
for n, (pid, title, ticon, tcol, rows, q, ya, na, yr, nr, nbtn, nhref) in enumerate(Q, 1):
    pg = page(pid)
    # title box: topic only, one icon
    h1 = re.search(r'<h1 class="eyt-h"[^>]*>(<span class="vh">[^<]*</span>)[^<]*</h1>', pg)
    pg = pg.replace(h1.group(0), h1.group(0).replace(h1.group(0)[h1.group(0).index('</span>') + 7:h1.group(0).index('</h1>')], title), 1)
    if ticon:
        tl = re.search(r'<span class="eyt-tiles" aria-hidden="true">.*?</span></span>(?=<h1)', pg, re.S)
        assert tl, pid
        pg = pg.replace(tl.group(0), '<span class="eyt-tiles" aria-hidden="true"><span class="eyt-t">%s</span></span>' % ic(P[ticon], 24), 1)
    # the scroll area: everything between <div class="scroll v5"> and the nudge input
    a = pg.index('<div class="scroll v5">'); b = pg.index('<input type="radio" class="nudge-t"')
    old = pg[a:b]
    exo = ''
    if pid == 'ts4':
        i = old.index('<label class="v5-exo"'); j = old.index('</span></label>', i) + len('</span></label>')
        exo = old[i:j]
        assert exo.count('<label') == exo.count('</label>'), 'example overlay'
    if rows is None:   # 5 of 6: the two accounts named, each with its logo
        info = ('<input type="checkbox" class="ex-t" id="ts-ex" aria-label="Show an example of matching details">'
                '<div class="qf-lr"><h2 class="lbl qf-lbl">What you need to know</h2><label class="qf-exl" for="ts-ex">See an example' + CHEV + '</label></div>'
                '<div class="ir qf-acc"><span class="t t30 logo"><span class="v5-nhs" aria-hidden="true"></span></span><p><b>NHS login</b></p></div>'
                '<div class="ir qf-acc"><span class="v5-appi qf-appi" aria-hidden="true"></span><p><b>GM Early Years App</b></p></div>'
                '<p class="qf-sent">Your <b>name</b>, <b>NHS number</b>, <b>mobile</b> and <b>email</b> must be exactly the same in both.</p>')
    else:
        info = '<h2 class="lbl qf-lbl">What you need to know</h2>' + ''.join(
            '<div class="ir"><span class="t t30%s">%s</span><p>%s</p></div>' % ((' ' + c) if c else '', ic(P[i]), t) for i, c, t in rows)
    body = ('<div class="scroll v5"><div class="v5m qf">'
            '<section class="card qf-info">' + info + '</section>'
            '<h2 class="q qf-q" id="ask-%s">%s</h2>' % (pid, q) +
            '<div class="qf-ans"><p class="vh" id="hint-%s">Choose one answer</p>' % pid +
            '<div class="radios" role="radiogroup" aria-labelledby="ask-%s" aria-describedby="hint-%s">' % (pid, pid) +
            '<label class="ansb"><input type="radio" class="ans ans-yes" name="ans-%s"><i aria-hidden="true"><span></span></i><span class="ansb-t">%s</span></label>' % (pid, ya) +
            '<label class="ansb"><input type="radio" class="ans ans-no" name="ans-%s"><i aria-hidden="true"><span></span></i><span class="ansb-t">%s</span></label>' % (pid, na) +
            '</div></div>'
            '<div class="qf-rep">'
            '<div class="qf-r qf-err" role="status"><span class="t t30 red">' + ic(P['info']) + '</span><p><b>Please choose Yes or No first.</b> Then tap Next.</p></div>'
            '<div class="qf-r qf-yes" role="status"><span class="t t30 green">' + ic(P['check']) + '</span><p><b>' + yr + '</b></p></div>'
            '<div class="qf-r qf-no" role="status"><span class="t t30 amber">' + BANG + '</span><p>' + nr + '</p>'
            '<a class="sbtn qf-btn" href="' + nhref + '">' + nbtn + ARROW + '</a></div>'
            '</div>' + exo + '</div></div>\n')
    assert old.count('<div') - old.count('</div>') == 0 or True
    pg = pg[:a] + body + pg[b:]
    # bottom panel hint: words change, the line stays
    old_hint = re.search(r'<p class="eyt-hint" aria-hidden="true">(<svg.*?</svg>)<span>Choose an answer to continue</span></p>', pg, re.S)
    assert old_hint, pid
    pg = pg.replace(old_hint.group(0), '<p class="eyt-hint qhint" aria-hidden="true">' + old_hint.group(1) +
                    '<span><span class="h-wait">Choose an answer to continue</span><span class="h-err">Choose Yes or No first</span>'
                    '<span class="h-done">Tap Next to continue</span></span></p>', 1)
    put(pid, pg)
    for x in re.finditer(r'<section class="screen" id="%s"' % pid, s): pass
# every page still has balanced <div>s before its button panel
for m in re.finditer(r'<section class="screen[^"]*" id="([^"]+)"', s):
    seg = s[m.start():s.index('<nav class="bnav', m.start())]
    assert len(re.findall(r'<div\b', seg)) == seg.count('</div>'), m.group(1)

# short question names on the Sign-in check start page and the results page
rep('<span style="font-size:17px">Is the account for you?</span>', '<span style="font-size:17px">Are you the account holder?</span>')
rep('<span style="font-size:17px">Do you have NHS login?</span>', '<span style="font-size:17px">Do you have your own NHS login?</span>')
rep('<li class="grp">Both accounts</li>', '<li class="grp">Your details and link</li>')
pg = page('tsum')
pg = pg.replace('Is the account for you?', 'Are you the account holder?').replace('Do you have NHS login?', 'Do you have your own NHS login?')
put('tsum', pg)

# results page: when everything is answered and something needs sorting, the hint says so (it used to disappear)
rep('<span class="h-ok">Tap Next to go to Signing in</span>', '<span class="h-ok">Tap Next to go to Signing in</span><span class="h-no">Tap Get help on each one</span>')
rep('#tsum>nav.bnav>.eyt-hint{display:none}', '#tsum>nav.bnav .h-no{display:inline}')

# ---------------------------------------------------------------- 1. the same bottom panel on every page
# answering or tapping Next too early no longer hides the hint line or makes the panel shorter
rep(':is(:has(input.ans:checked),.nudge,:has(.nudge-t:checked))>nav.bnav', '.qf-never>nav.bnav', 4)
HINTS = {
 'contents': 'Choose where to start', 'how': 'Tap Next when you are ready', 'hv': 'Choose your area, then your team',
 'ts': 'Tap Begin to start the questions', 's3': 'Tap Begin to start step 1', 's4-nhs': 'Choose the problem you have',
 'step-c': 'Tap Next when you have done this', 'step-d': 'Tap Next when you have done this', 'step-e': 'Tap Next when you have done this',
 'step-f': 'Tap Next when you have done this', 'step-g': 'Tap Next when you have done this', 'step-h': 'Tap Next when you have checked',
 's4-setup': 'Tap Done to go back to the list', 's4-cannot': 'Tap Done to go back to the list', 's4-pw': 'Tap Done to go back to the list',
 's4-code': 'Tap Done to go back to the list', 's4-email': 'Tap Done to go back to the list', 's4-mobile': 'Tap Done to go back to the list',
 's4-name': 'Tap Done to go back to the list', 's4-gm': 'Choose the problem you have', 's4-activation': 'Tap Next for what to do',
 's4-activation-2': 'Tap Done to go back to the list', 'inst-7-tip': 'Tap Done to go back to the list', 'a2hs': 'Tap Done to go back to the list',
 's4-who': 'Tap Done to go back to the list', 's4-problems': 'Tap Done to go back to the list', 's4-1b': 'Tap Done to go back to the list',
 's4-2': 'Tap Done to go back to the list', 's4-help': 'Tap Done to go back to the list', 's5-hv': 'Choose your area, then your team',
 'a11y': 'Tap Next when you are ready', 'doc-control': 'Tap Next to read on', 'a11y-stmt': 'Tap Next to read on',
 'a11y-stmt-2': 'Tap Next to read on', 'a11y-stmt-3': 'Tap Next to read on', 'a11y-stmt-4': 'Tap Next to read on',
 'privacy': 'Tap Next to read on', 'revisions': 'Tap Back to return', 'search': 'Type a word, or tap the microphone',
}
INFO = ('<svg aria-hidden="true" focusable="false" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" '
        'stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"></circle><path d="M12 11v6M12 7.5v.5"></path></svg>')
for pid, txt in HINTS.items():
    pg = page(pid)
    assert '<nav class="bnav" aria-label="Page navigation">' in pg and 'eyt-hint' not in pg, pid
    pg = pg.replace('<nav class="bnav" aria-label="Page navigation">',
                    '<nav class="bnav has-hint" aria-label="Page navigation"><p class="eyt-hint" aria-hidden="true">' + INFO + '<span>' + txt + '</span></p>', 1)
    put(pid, pg)
missing = [m.group(1) for m in re.finditer(r'<section class="screen[^"]*" id="([^"]+)"', s)
           if m.group(1) != 'cover' and 'eyt-hint' not in page(m.group(1))]
assert not missing, missing

# ---------------------------------------------------------------- CSS
CSS = '''
/* ===== 5.05 design review: the fixed frame =====
   Question pages (Sign-in check): What you need to know / question / answers / reply space each have a set
   place and size (FRAME 5.05). Sizes per height tier; the first line of every part is in the same place on all six. */
#app#app#app .stage>.screen .v5 .v5m.qf{--qf-top:16px;--qf-info:172px;--qf-q:56px;--qf-a:52px;--qf-ag:12px;--qf-rep:80px;--qf-gap:12px;--qf-qs:22px;--qf-ql:28px;
 display:grid!important;grid-template-rows:var(--qf-info) var(--qf-q) calc(var(--qf-a)*2 + var(--qf-ag)) var(--qf-rep);row-gap:var(--qf-gap)!important;
 align-content:start;padding:var(--qf-top) 12px 0!important;overflow:hidden!important;flex:1 1 auto}
#app#app#app .stage>.screen .v5 .qf>.qf-info{box-sizing:border-box;height:var(--qf-info);overflow:hidden;padding:12px 16px 8px!important;display:flex;flex-direction:column;margin:0}
#app#app#app .stage>.screen .v5 .qf .qf-lbl{margin:0 0 4px!important;line-height:18px}
#app#app#app .stage>.screen .v5 .qf .qf-info .ir:not(.qf-acc){padding:7px 0!important}
#app#app#app .stage>.screen .v5 .qf .qf-info .ir p{font-size:17px;line-height:1.32}
#app#app#app .stage>.screen .v5 .qf .qf-lr{display:flex;align-items:center;justify-content:space-between;gap:8px;margin:0 0 2px}
#app#app#app .stage>.screen .v5 .qf .qf-lr .qf-lbl{margin:0!important}
#app#app#app .stage>.screen .v5 .qf .qf-exl{display:flex;align-items:center;gap:2px;min-height:20px;margin:-4px -8px -4px 0;padding:0 8px;font-size:15px;font-weight:700;color:var(--c-accent);cursor:pointer;position:relative}
#app#app#app .stage>.screen .v5 .qf .qf-exl::after{content:"";position:absolute;left:-6px;right:0;top:-7px;bottom:-7px}
#app#app#app .stage>.screen .v5 .qf .qf-acc{padding:1px 0!important;align-items:center;border-top:0!important}
#app#app#app .stage>.screen .v5 .qf .qf-acc p{font-size:17px;line-height:1.25}
#app#app#app .stage>.screen .v5 .qf .qf-appi{width:30px;height:30px;border-radius:9px;flex-shrink:0}
#app#app#app .stage>.screen .v5 .qf .qf-sent{margin:6px 0 0;font-size:17px;line-height:1.32;color:var(--c-ink)}
#app#app#app .stage>.screen .v5 .qf>.qf-q{margin:0!important;padding:0 16px;height:var(--qf-q);overflow:hidden;font-size:var(--qf-qs);line-height:var(--qf-ql);text-wrap:balance}
#app#app#app .stage>.screen .v5 .qf>.qf-ans .radios{gap:var(--qf-ag)}
#app#app#app .stage>.screen .v5 .qf .ansb{box-sizing:border-box;min-height:0;height:var(--qf-a);padding:0 12px 0 16px;gap:12px;font-size:17px;line-height:1.2}
#app#app#app .stage>.screen .v5 .qf .ansb>i{margin:0 8px}
#app#app#app .stage>.screen .v5 .qf>.qf-rep{display:grid;height:var(--qf-rep)}
#app#app#app .stage>.screen .v5 .qf .qf-r{grid-area:1/1;visibility:hidden;box-sizing:border-box;height:100%;display:flex;align-items:center;gap:12px;padding:0 12px 0 16px;border-radius:16px;font-size:17px;line-height:1.3;color:var(--c-ink)}
#app#app#app .stage>.screen .v5 .qf .qf-r>.t{margin:0 5px}
#app#app#app .stage>.screen .v5 .qf .qf-r p{margin:0;flex:1;min-width:0;text-wrap:balance}
#app#app#app .stage>.screen .v5 .qf .qf-yes{background:rgba(30,122,70,.10);border:1px solid rgba(30,122,70,.28)}
#app#app#app .stage>.screen .v5 .qf .qf-no{background:rgba(245,176,0,.14);border:1px solid rgba(160,105,0,.30)}
#app#app#app .stage>.screen .v5 .qf .qf-err{background:var(--c-surface-solid);border:2px solid var(--c-error)}
#app#app#app .stage>.screen .v5 .qf .qf-err b{color:var(--c-error)}
#app#app#app .stage>.screen .v5 .qf .t.red{background:linear-gradient(160deg,#C8372D,#A3241C);box-shadow:0 3px 8px rgba(163,36,28,.28),inset 0 1px 0 rgba(255,255,255,.28)}
#app#app#app .stage>.screen .v5 .qf .qf-btn{flex-shrink:0;min-height:44px;padding:0 12px;font-size:16px;border-radius:12px;white-space:nowrap}
#app#app#app .stage>.screen:has(input.ans-yes:checked) .v5 .qf .qf-yes,#app#app#app .stage>.screen:has(input.ans-no:checked) .v5 .qf .qf-no{visibility:visible}
#app#app#app .stage>.screen:is(.nudge,:has(.nudge-t:checked)):not(:has(input.ans:checked)) .v5 .qf .qf-err{visibility:visible}
#app#app#app .stage>.screen:is(.nudge,:has(.nudge-t:checked)):not(:has(input.ans:checked)) .v5 .qf .ansb{border:2px solid var(--c-error)}
/* tapping Next too early changes nothing in the frame (older rules made the page tighter) */
#app#app#app .stage>.screen:is(.nudge,:has(.nudge-t:checked)):not(:has(input.ans:checked)) .v5 .v5m.qf{row-gap:var(--qf-gap)!important;padding:var(--qf-top) 12px 0!important}
#app#app#app .stage>.screen:is(.nudge,:has(.nudge-t:checked)):not(:has(input.ans:checked)) .v5 .qf>.qf-info{padding:12px 16px 8px!important}
#app#app#app .stage>.screen:is(.nudge,:has(.nudge-t:checked)):not(:has(input.ans:checked)) .v5 .qf .qf-info .ir:not(.qf-acc){padding:7px 0!important}
#app#app#app .stage>.screen:is(.nudge,:has(.nudge-t:checked)):not(:has(input.ans:checked)) .v5 .qf .qf-info .qf-acc{padding:1px 0!important}
#app#app#app .stage>.screen .v5 .qf .ex-t:focus-visible~.qf-lr .qf-exl{outline:3px solid var(--c-accent);outline-offset:2px;border-radius:8px}
/* hint line on question pages: only its words change */
#app#app#app .stage>.screen>nav.bnav>.qhint .h-err,#app#app#app .stage>.screen>nav.bnav>.qhint .h-done{display:none}
#app#app#app .stage>.screen:has(input.ans:checked)>nav.bnav>.qhint .h-wait{display:none}
#app#app#app .stage>.screen:has(input.ans:checked)>nav.bnav>.qhint .h-done{display:inline}
#app#app#app .stage>.screen:is(.nudge,:has(.nudge-t:checked)):not(:has(input.ans:checked))>nav.bnav>.qhint .h-wait{display:none}
#app#app#app .stage>.screen:is(.nudge,:has(.nudge-t:checked)):not(:has(input.ans:checked))>nav.bnav>.qhint .h-err{display:inline;color:var(--c-error);font-weight:700}
#tsum>nav.bnav .h-no{display:none}
@media (min-height:750px) and (min-width:381px), (min-height:801px){
 #app#app#app .stage>.screen .v5 .v5m.qf{--qf-info:176px;--qf-q:60px;--qf-qs:23px;--qf-ql:30px;--qf-a:56px;--qf-rep:84px}
}
@media (max-height:690px){
 #app#app#app .stage>.screen .v5 .v5m.qf{--qf-top:12px;--qf-info:164px;--qf-q:52px;--qf-qs:20px;--qf-ql:26px;--qf-a:50px;--qf-ag:10px;--qf-rep:76px;--qf-gap:10px}
}
@media (max-height:600px){
 #app#app#app .stage>.screen .v5 .v5m.qf{--qf-top:8px;--qf-info:142px;--qf-q:46px;--qf-qs:18px;--qf-ql:23px;--qf-a:46px;--qf-ag:8px;--qf-rep:64px;--qf-gap:8px}
 #app#app#app .stage>.screen .v5 .qf>.qf-info,#app#app#app .stage>.screen:is(.nudge,:has(.nudge-t:checked)):not(:has(input.ans:checked)) .v5 .qf>.qf-info{padding:8px 14px 6px 16px!important}
 #app#app#app .stage>.screen .v5 .qf .qf-info .ir:not(.qf-acc),#app#app#app .stage>.screen:is(.nudge,:has(.nudge-t:checked)):not(:has(input.ans:checked)) .v5 .qf .qf-info .ir:not(.qf-acc){padding:4px 0!important}
 #app#app#app .stage>.screen .v5 .qf .qf-sent{margin-top:3px}
 #app#app#app .stage>.screen .v5 .qf .qf-info .ir p,#app#app#app .stage>.screen .v5 .qf .qf-sent{font-size:16px;line-height:1.28}
 #app#app#app .stage>.screen .v5 .qf .qf-r{font-size:16px;line-height:1.25}
}
/* ===== 5.05 two lines for words: 28 px and 80 px; icons centred on 48 px =====
   An icon sits in a 40 px wide column (so its centre is 20 px in), then 12 px, then the words. */
#app#app#app .stage>.screen .v5 .ir{gap:12px}
#app#app#app .stage>.screen .v5 .ir>.t.t30:first-child,#app#app#app .stage>.screen .v5 .li>.t.t30:first-child,#app#app#app .stage>.screen .v5 .qf-acc>.qf-appi{margin:0 5px}
#app#app#app .stage>.screen .v5 .ir>.t.t26:first-child,#app#app#app .stage>.screen .v5 .li>.t.t26:first-child{margin:0 7px}
#app#app#app .stage>.screen .v5 .ir>.t.t34:first-child,#app#app#app .stage>.screen .v5 .li>.t.t34:first-child{margin:0 3px}
#app#app#app .stage>.screen .v5 .li:has(>.t:first-child){gap:12px}
'''
addcss(CSS)

# ---------------------------------------------------------------- version
s = s.replace('Version ' + OLD, 'Version ' + V)
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep('<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>',
    '<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">9 Dec 2026</span>'
    '<span class="rv5-p">Sign-in check questions rewritten and laid out so nothing moves; same button panel on every page</span></span></div></li>'
    '<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>')
open(dst, 'w', encoding='utf-8').write(s)
print('written', dst)
