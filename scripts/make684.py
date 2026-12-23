#!/usr/bin/env python3
"""Mock-up from the mock-up before it. **The NHS login pages, reworked** (David: "create a mock-up with the rework of
the NHS login pages implemented"; his rule for it: "If we are not responsible, it may be better to point at nhs login
support").

Read first: every NHS login page in the guide as it was, and NHS login's own help as it was on 23 Dec 2026
(help.login.nhs.uk, each page opened; nhs.uk; NHS England's "How NHS login works"). What that showed:

1. **Check your NHS login, step 6 looked at the wrong details.** The step opened Contact details. NHS login's own page
   says of them: "These are the details your GP and other NHS services use to contact you. These may be different from
   your login details" (it is in the step's video). NHS England: the email and mobile of an NHS login "are not linked to"
   the contact details on the NHS record; an app that uses NHS login is given the login email and mobile. So a carer
   could read a mobile number there that is not the one the App is matched with. The email they type at step 2 and the
   mobile their code comes to at step 3 ARE the login details, so the step is not needed: **five steps**. (A step that
   shows the login details on screen would need a new recording of Login and security settings; that page is behind
   sign-in and cannot be recorded from a cloud session.)
2. **Name has changed** said to ask NHS login Support. The NHS says: name, date of birth or NHS number wrong or out of
   date = ask your GP surgery, which updates the NHS record. NHS login only shows what the record holds.
3. **Security codes** do not only come by text: a phone call (landline) and authenticator apps are also offered.
4. **No security code** said to contact NHS login Support if the code still does not come. NHS login's own guide says to
   contact the mobile network. The page now only points at that guide, at the part about texts.
5. **Cannot sign in** opened the Help Centre's front page; it now opens NHS login's own page of error messages.
6. **Cannot open email** opens the guide at the part about that.

Words and links only. No page is added, removed or moved; every page keeps its layout.

`#cnl-doc`: PARTS and TSQ lose their sixth entry; "5 short steps", "All 5 steps"; step 3's first task has the tip
`n:` "Get your code another way? Type that code." (named ways made six lines in the narrow column); the lead of its list says "usually"; step 5's
choice My name has changed says the GP surgery can update it. (A place saved with six steps is not picked up: load()
asks for res.length===NP.)
`#bys-doc`: the answer "Check your details" no longer says to look at mobile and email on the NHS login website.
The guide: pages `s4-name`, `s4-code`, `s4-cannot`, `s4-email`, and `s5-2` (the fixed page of the Classic look: Change
email or mobile). Search reads the new words (scripts/search_words.py).

Check: scripts/check_nhs_rework_684.py URL [BEFORE_URL]   (must fail on the mock-up before)
Writes preview/mockup-V.html and releases/GM_Early_Years_App_iPhone_vV.html. The trial and live are untouched.
usage: python3 scripts/make684.py releases/GM_Early_Years_App_iPhone_v6.83.html"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from search_words import entries
OLD, V = '6.83', '6.84'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:110], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)
out = src
END = '</nav>\n</section>'
def secrep(i, a, b, n=1):
    """one page, sliced by its id (from its <section> to the end of its bottom bar)"""
    global out
    x = out.index('<section class="screen" id="%s"' % i); y = out.index(END, x) + len(END); t = out[x:y]
    assert t.count(a) == n, (i, a[:100], t.count(a)); out = out[:x] + t.replace(a, b) + out[y:]

# ------------------------------------------------------------------ Check your NHS login: five steps
c = get(out, 'cnl-doc')
# the sixth step (Contact details) goes: it showed the NHS record's contact details, not the login details
a = c.index(",\n {title:'Check your contact details', h:'Contact details', g:'det', vid:'g-nhs-6c'"); b = c.index("\n];", a)
assert c[a:b].count("{title:") == 1 and c[a:b].rstrip().endswith("}}}]}"), c[a:b][-80:]
c = c[:a] + c[b:]
c = rep(c, "r:{yes:{k:'ok',h:'Good',p:'Next, you’ll check your contact details.',b:[['carry']]},",
        "r:{yes:{k:'ok',h:'Well done',p:'Your NHS login works, and you’ve checked your details.',b:[['carry']]},")
a = c.index(",\n {q:'Are your details right?', p:'You can change them on the Contact details page.',"); b = c.index("\n];", a)
assert c[a:b].count("{q:") == 1 and "'s4-email']]}" in c[a:b], c[a:b]
c = c[:a] + c[b:]
assert c.count('Contact details') == 0 and c.count('g-nhs-6c') == 0, (c.count('Contact details'), c.count('g-nhs-6c'))   # (the shared list of headings never held it, so no heading changes size)
c = rep(c, "ptsT:['ask','There are [6 short steps]. After each one, we ask if it worked.'],", "ptsT:['ask','There are [5 short steps]. After each one, we ask if it worked.'],")
c = rep(c, "sub:{back:'Welcome back',res:'All 6 steps'}};", "sub:{back:'Welcome back',res:'All 5 steps'}};")
# step 3: a code does not only come by text
c = rep(c, "tasks:[{s:0,   t:'Wait for a [text] with your security code.'},",
        "tasks:[{s:0,   t:'Wait for a [text] with your security code.', n:'Get your code another way? Type that code.'},")
c = rep(c, "p:'NHS login sends the code by text to your mobile.'", "p:'NHS login usually sends the code by text to your mobile.'", 2)
# step 5: a name is put right by the GP surgery
c = rep(c, "['My name has changed','NHS login shows an old name.','s4-name'],", "['My name has changed','NHS login shows an old name. Your GP surgery can update it.','s4-name'],")
assert len(re.findall(r"\n \{title:'", c[c.index('var PARTS=['):c.index('\n];', c.index('var PARTS=['))])) == 5
assert len(re.findall(r"\n \{q:'", c[c.index('TSQ=['):c.index('\n];', c.index('TSQ=['))])) == 5
out = put(out, 'cnl-doc', c)

# ------------------------------------------------------------------ Before you sign in: the answer that sends you to the check
# (two lines at 375 wide, as the sentence before it: a third line pushed Change answer and Carry on under the bar on the iPhone SE)
y = get(out, 'bys-doc')
y = rep(y, "steps:['Sign in on the NHS login website.','Look at your name, NHS number, mobile and email.','Ask your Health Visiting team to check your App account has the same.'],",
        "steps:['Sign in on the NHS login website.','Note your name, NHS number, and the email and mobile you use.','Ask your Health Visiting team to check your App account has the same.'],")
out = put(out, 'bys-doc', y)

# ------------------------------------------------------------------ the fixed pages (sliced by id; words and links only)
# Name has changed: the GP surgery keeps the NHS record; NHS login only shows it
secrep('s4-name', 'Your name has changed and needs updating on your NHS login.', 'Your name has changed, and NHS login still shows your old name.')
secrep('s4-name', '<b>NHS login Support team</b><span class="fo2" style="display:block;font-size:15px;color:var(--c-text-2)">Only they can see or change your NHS login account.</span>',
       '<b>Your GP surgery</b><span class="fo2" style="display:block;font-size:15px;color:var(--c-text-2)">They keep your NHS record. NHS login shows the name on it.</span>')
secrep('s4-name', '1. Ask NHS login Support to update your name.<br>2. Ask your Health Visiting team to update your App account.',
       '1. Ask your GP surgery to update your name.<br>2. Then ask your Health Visiting team to update your App account.')
# No security code: NHS login's own checks, at the part about texts
secrep('s4-code', 'Follow the NHS login guide on security codes. If the code still does not arrive, contact NHS login Support.',
       'Use the NHS login guide. It lists what to check when a code does not arrive.')
secrep('s4-code', 'href="https://help.login.nhs.uk/error-messages-support"', 'href="https://help.login.nhs.uk/error-messages-support#i-have-not-received-a-text-message-with-a-security-code"')
# Cannot sign in: NHS login's own page of error messages
secrep('s4-cannot', 'Use the NHS login Help Centre. If you still cannot sign in, contact NHS login Support.',
       'Look for your error message in the NHS login guide. It says what to do.')
secrep('s4-cannot', 'href="https://help.login.nhs.uk" rel="noopener" target="_blank">NHS login Help Centre<',
       'href="https://help.login.nhs.uk/error-messages-support" rel="noopener" target="_blank">NHS login error messages<')
# Cannot open email: the part of the guide about that
secrep('s4-email', 'href="https://help.login.nhs.uk/manage/emailaddresses/"', 'href="https://help.login.nhs.uk/manage/emailaddresses#if-you-cannot-access-the-email-address-you-use-for-your-nhs-account"')
# NHS login Support (the fixed page of the Classic look): the same name as in the presentation
secrep('s5-2', '<span class="ti">Change contact details</span>', '<span class="ti">Change email or mobile</span>')

# ------------------------------------------------------------------ Search reads the new words
PRESW = entries(out)
a = out.index('  var PRESW=['); b = out.index(';\n', a)
was = json.loads(out[a + len('  var PRESW='):b].replace('<\\/', '</'))
assert [e['id'] for e in was] == [e['id'] for e in PRESW]
out = out[:a] + '  var PRESW=' + json.dumps(PRESW, ensure_ascii=False).replace('</', '<\\/') + out[b:]
t = [e for e in PRESW if e['id'] == 'step-a'][0]['text']
assert 'Get your code another way' in t and 'GP surgery' in t and 'Contact details' not in t and 'Step 6' not in t, t[:600]

# ------------------------------------------------------------------ the version, and its row in the revision history
rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[:2] == ['6.83', '6.82'], rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">6·83</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">23 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6·83): the NHS login pages reworked against NHS login’s own help. Check your NHS '
       'login has five steps: the step that opened Contact details is gone, because those are the details the GP uses, '
       'not the ones you sign in with. Name has changed points to the GP surgery. The security code step covers a code '
       'by phone call or authenticator app. No security code, Cannot sign in and Cannot open email open the right part '
       'of NHS login’s guide</span></span></div></li>')
out = out[:a] + ROW + out[a:]
n = out.count(OLD); out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace('6·83', OLD)
for o in ('preview/mockup-%s.html' % V, 'releases/GM_Early_Years_App_iPhone_v%s.html' % V):
    open(o, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
