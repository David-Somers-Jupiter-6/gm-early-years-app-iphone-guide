"""Mock-up 5.32, from mock-up 5.30. David, 11 Dec 2026:
 "Health visiting teams typically set up an account ... for the child's mother or the primary carer. We call this person the
  account holder. Because private medical information is accessible ... users need to authenticate their identity using an
  NHS login account. This means that your partner or another family member will not be able to access your account ...
  the account holder will need an NHS login account."  (placed in the video's opening card, his choice)
 "we need to get over the information that's in the sign-in check section ... Then ... go through the steps of the sign-in.
  Perhaps we need to start doing more text within the video that can be read, and then the actions performed."

 The whole sign-in film (now 3 min 11 s) is rebuilt as clips/g-sign2-all-v2.mp4 (see scripts/intro/README.txt):
   Before you start (1 min 3 s), the Sign-in check in four cards, then You'll need:
     Who can sign in (the account holder, own NHS login, a partner can't sign in) - Your NHS login (own, works on its own,
     email + password + security code) - Your details (the same in NHS login and the App, shown side by side) -
     Your Activation Link (texted to the mobile on your App account) - You'll need (now "Your own NHS login ...").
   Then for each of the 6 steps: a 4-second card to read ("Step 1 of 6 · Get started", the step's name, one line on what
   you'll do), then the actions as before.
 Full screen: the bar has a first part, "Before you start", then the 6 steps; the title above the video follows the card
 (Who can sign in, Your NHS login ...); the amber line reads every card. How to sign in shows the new length.
usage: python3 scripts/make532.py releases/GM_Early_Years_App_iPhone_v5.30.html"""
import json, sys
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.32', '5.30'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)


# ---- the film's data
i = s.index('const SETS = ') + len('const SETS = ')
SETS, _ = json.JSONDecoder().raw_decode(s[i:])
PRE = [  # (title above the video, start, [(time from start, amber line)]) - the cards' timings are in scripts/intro/make_cards.py
    ('Who can sign in', 0.0, [(0, 'Before you start: who can sign in to the App?'),
                              (1.5, 'Health Visiting teams usually set up the App for the child’s mother or primary carer.'),
                              (6.5, 'We call this person the account holder.'),
                              (9.5, 'The App holds private information about your child’s health.'),
                              (13.0, 'So the account holder signs in with their own NHS login.'),
                              (16.5, 'This means your partner or another family member can’t sign in to your account.')]),
    ('Your NHS login', 21.0, [(0, 'Next, your NHS login.'),
                              (1.5, 'You sign in to the App with your own NHS login, not a partner’s or relative’s.'),
                              (6.5, 'Your NHS login must work on its own first.'),
                              (9.5, 'You sign in with your email, password and a security code.')]),
    ('Your details', 34.0, [(0, 'Next, your details.'),
                            (1.2, 'Your name, NHS number, mobile and email must be exactly the same in both.'),
                            (7.6, 'When they are the same, you can sign in.'),
                            (9.6, 'If they are different, ask your Health Visiting team.')]),
    ('Your Activation Link', 46.5, [(0, 'Next, your Activation Link.'),
                                    (1.2, 'Your Health Visiting team texts you an Activation Link.'),
                                    (5.0, 'It goes to the mobile number on your App account.')]),
    ('You’ll need', 56.0, [(0, 'So before you start, you’ll need three things.'),
                           (1.2, 'The text with your Activation Link.'),
                           (2.8, 'Your own NHS login email and password.'),
                           (4.4, 'Your iPhone, with a signal for texts.')])]
PRE_LEN, CARD = 63.0, 4.0
LINES = ['Open the text from your Health Visiting team, then tap the link.',
         'The App’s sign-in page opens. You go on to NHS login.',
         'Type the email and password for your own NHS login.',
         'NHS login texts you a 6‑digit code. Type it in.',
         'The App texts you a code too. Type it in.',
         'The App opens. Close the two messages.']
pre = {'t': 'Before you start', 'pre': 1, 's': 0, 'e': PRE_LEN, 'g': 'pre', 'ch': [], 'c': [], 'tt': []}
for title, t0, caps in PRE:
    for dt, c in caps:
        pre['ch'].append(round(t0 + dt, 2)); pre['c'].append(c); pre['tt'].append(title)
segs, t = [pre], PRE_LEN
for k, st in enumerate(SETS['sign']['steps']):
    segs.append({'t': st['title'], 's': round(t, 2), 'e': round(t + CARD + st['dur'], 2), 'g': k // 2,
                 'ch': [0] + [round(CARD + c, 2) for c in st['ch']], 'c': [LINES[k]] + st['caps']})
    t += CARD + st['dur']
TOTAL = round(t, 2); assert abs(TOTAL - 191.3) < .01, TOTAL

i = s.index('var WHOLE=') + len('var WHOLE=')
W, end = json.JSONDecoder().raw_decode(s[i:])
assert W['src'] == 'clips/g-sign2-all-intro.mp4'
W.pop('intro', None)
W.update({'src': 'clips/g-sign2-all-v2.mp4', 'poster': 'clips/g-sign2-all-v2.jpg', 'total': TOTAL, 'segs': segs})
s = s[:i] + json.dumps(W, ensure_ascii=False) + s[i + end:]

# ---- full screen: a "Before you start" part before the steps; its title follows the card
rep("    F=f; S=f.segs; var w=f.kind==='whole'?'Step ':'Task ';\n"
    "    bar.innerHTML=S.map(function(st,k){ return '<button type=\"button\" class=\"wv-seg g'+st.g+'\" data-i=\"'+k+'\" aria-label=\"'+w+(k+1)+': '+st.t.replace(/&/g,'&amp;').replace(/\"/g,'&quot;')+'\"><span><i></i></span></button>'; }).join('');",
    "    F=f; S=f.segs; var w=f.kind==='whole'?'Step ':'Task ', np=S.filter(function(x){ return x.pre; }).length; f.np=np;\n"
    "    bar.innerHTML=S.map(function(st,k){ return '<button type=\"button\" class=\"wv-seg g'+st.g+'\" data-i=\"'+k+'\" aria-label=\"'+(st.pre?'':w+(k+1-np)+': ')+st.t.replace(/&/g,'&amp;').replace(/\"/g,'&quot;')+'\"><span><i></i></span></button>'; }).join('');")
rep("kick.textContent=I?F.intro.k:(F.kind==='whole'?'Step ':'Task ')+(i+1)+' of '+S.length;",
    "kick.textContent=I?F.intro.k:st.pre?st.t:(F.kind==='whole'?'Step ':'Task ')+(i+1-(F.np||0))+' of '+(S.length-(F.np||0));")
rep("    var k=capAt(st,t); if(k!==capK&&!err){ capK=k; cap.textContent=st.c[k]; }",
    "    var k=capAt(st,t); if(k!==capK&&!err){ capK=k; cap.textContent=st.c[k]; if(st.tt) title.textContent=st.tt[k]; }")
css = """
/* 5.32 full screen: the "Before you start" part of the bar and its label */
#app#app #wv .wv-seg.gpre i{background:#C9D6DF}
#app#app #wv[data-part="pre"] .wv-k{color:#C9D6DF}
"""
last = s.rindex('</style>'); s = s[:last] + css + s[last:]

# ---- How to sign in: the new length
rep('<span id="wl-mt">Play</span> · 1 min 51 s', '<span id="wl-mt">Play</span> · 3 min 11 s')
rep('<span class="hs-dur">1:51</span>', '<span class="hs-dur">3:11</span>')

# ---- version
k = s.count('?v=' + OLD); assert k > 20
s = s.replace('?v=' + OLD, '?v=' + V)
rep('Version ' + OLD, 'Version ' + V, 2)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep('<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>',
    '<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">11 Dec 2026</span>'
    '<span class="rv5-p">Mock-up: the whole sign-in film starts with the Sign-in check, and each step starts with a card to read</span></span></div></li>'
    '<li><div class="li cmp rv5"><span class="rv5-v">' + OLD + '</span>')
for o in ('releases/GM_Early_Years_App_iPhone_v5.32.html', 'preview/mockup-5.32.html'):
    open(o, 'w', encoding='utf-8').write(s)
print('written', V, 'film', TOTAL, 's')
