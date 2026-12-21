#!/usr/bin/env python3
"""6.63 and 6.64 mock-ups (both from the 6.62 trial, for comparing). Stage 1 of the route to version 7.

1. The fault (on the trial and on live 6.22): tap "No, I can't", then Change answer, and "No, I can't" came back crossed
   out and locked, so a carer could not get back to the help it led to. In all four guides with questions
   (`#hsi-doc`, `#cnl-doc`, `#ins-doc`, `#bys-doc`): `again()` set `S.tried[o]=1`, `answer()` refused a tried answer,
   and the drawing code disabled it.
   Now `S.tried[o]` is 2 = ruled out (crossed out, faint, locked: class `tried lock`) only when the reply's button is
   **Try again** (the practice question in Before you sign in, which has a right answer).
   * 6.63: after Change answer nothing is marked: the question is as it first was.
   * 6.64: after Change answer `S.tried[o]=1`: the line stays (class `tried`), full strength, and it can be tapped.
2. The 11 reply screens that said only "What happened?" (`#hsi-doc` 7, `#cnl-doc` 4) lead the carer: the reply has
   `wh:1`, a lead line `p`, and each link carries a fourth item, the line under its name
   (`a.bt.two` > `.bt-x` > `.bt-l` + `.bt-s`). Words agreed by David on 21 Dec 2026, written from the page each opens.
   Nothing else is resized for them: both fitting routines measure with the new words hidden (`html.wh-off`), exactly
   as 6.62, then `wh1`…`wh4` tighten only these reply cards until they fit (`data-wh` on <html> = the level used);
   `wh5` (only the iPhone SE in Safari, 375 x 548) leaves out the lead line.
3. Search: the presentations' words are read again (`search_words.py`).
Writes preview/mockup-V.html and releases/GM_Early_Years_App_iPhone_vV.html. Trial (6.62) and live (6.22) untouched.
Check: scripts/check_change_answer.py URL [--line]   (fails on 6.62)
usage: python3 scripts/make663.py releases/GM_Early_Years_App_iPhone_v6.62.html 6.63|6.64"""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from search_words import entries
OLD, V = '6.62', sys.argv[2]; assert V in ('6.63', '6.64')
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:70], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)

# ---------------------------------------------------------------- 1. an answer can be chosen again
LOCK = "PARTS[x.p].qs[x.i].r[S.ans.r].b.some(function(b){return b[0]==='again'&&b[1]==='Try again'})"
def fault(d):
    d = rep(d, "S.tried[S.ans.o]=1;",
            ("if(%s) S.tried[S.ans.o]=2;" % LOCK if V == '6.63' else "S.tried[S.ans.o]=%s?2:1;" % LOCK)
            + "   /* %s: 2 = ruled out (Try again, the practice question)%s */ " % (V, '' if V == '6.63' else '; 1 = line only, can be tapped'))
    d = rep(d, "if(S.tried[oi]) return;", "if(S.tried[oi]===2) return;")
    d = rep(d, "b.disabled=tried}", "b.disabled=tried&&S.tried[k]===2;b.classList.toggle('lock',b.disabled)}")
    d = rep(d, ".op.tried{opacity:.42}", ".op.tried.lock{opacity:.42}")
    return d

# ---------------------------------------------------------------- 2. the "What happened?" screens lead the carer
G = "GUIDE+'#%s'"
PW = ('It is usually the email address or the password.',
      [('I’ve forgotten my password', 's4-pw', 'You are not sure of your password. You can reset it.'),
       ('NHS login won’t let me in', 's4-cannot', 'You typed both, but NHS login shows an error.')])
CODE = ('NHS login sends the code by text to your mobile.',
        [('No code arrived', 's4-code', 'You waited, but no text with a code came.'),
         ('My mobile number has changed', 's4-mobile', 'Your number has changed, or you no longer have that phone.')])
WORDS = {
 'hsi-doc': [
  ('It may be the text, or the page the link opens.',
   [('I can’t find the text', 's4-activation', 'No text with a link has come to your phone.'),
    ('Something else', 's4-help', 'You tapped the link, but a different page opened.')]),
  ('It may be NHS login, or the page before it.',
   [('NHS login problems', 's4-nhs', 'You have no NHS login, or NHS login shows a problem.'),
    ('Something else', 's4-help', 'Nothing happened when you tapped Continue to NHS login.')]),
  PW, CODE,
  ('You should now be back in the GM Early Years App.',
   [('It won’t move on', 's5-2', 'You are still on an NHS login page.'),
    ('Something else', 's4-help', 'A different page opened, or you see an error.')]),
  ('The App sends its own code to the phone number it shows.',
   [('The phone number isn’t mine', 's4-1b', 'It shows someone else’s number, such as your partner’s.'),
    ('No App code arrived', 's4-appcode', 'You tapped Send Code, but no code came.')]),
  ('It may be how your App account is set up.',
   [('App problems', 's4-gm', 'See the problems your Health Visiting team can fix.'),
    ('Still need help?', 's4-help', 'None of those fit. Email GM Early Years App Support.')])],
 'cnl-doc': [
  ('Open NHS login should open this page in Safari.',
   [('NHS login problems', 's4-nhs', 'A different page opened, or you have no NHS login yet.')]),
  PW, CODE,
  ('NHS login checks your details, then opens this page.',
   [('It won’t move on', 's5-2', 'You are stuck on an NHS login page.'),
    ('Something else', 's4-help', 'A different page opened, or you see an error.')])]}
CSS = r'''<style>/* %s mock-up: the "What happened?" replies lead the carer (a lead line; a line under each choice's name) */
.bt.two{justify-content:space-between;text-align:left;gap:10px;border-radius:22px}
.bt-x{display:flex;flex-direction:column;gap:3px;min-width:0}
.bt-l{font-weight:700;font-size:17px;line-height:1.15}
.bt-s{font-weight:400;font-size:15.5px;line-height:1.25;color:var(--mute)}
html[data-skin="pro"] .bt-s{color:#33495A}
html:not(.wh-off) .bt.two{padding:10px 14px 11px 18px}
html.wh-off .qr.wh .qr-p,html.wh-off .bt-s{display:none}
html.wh1 .qr.wh .qr-c{padding:12px 13px 13px}
html.wh1 .qr.wh .qr-p{margin-top:7px}
html.wh1 .qr.wh .qr-b{margin-top:10px;gap:8px}
html.wh2 .qr.wh .qr-p{font-size:16px;line-height:1.28;margin-top:5px}
html.wh2 .bt.two{padding:7px 12px 8px 15px}
html.wh2 .bt-s{font-size:14.5px;line-height:1.2}
html.wh2 .bt-x{gap:1px}
html.wh3 .qr.wh .qr-h{font-size:17px}
html.wh3 .qr.wh .qr-i{width:26px;height:26px}
html.wh3 .qr.wh .qr-c{padding:9px 11px 10px}
html.wh3 .qr.wh .qr-b{margin-top:7px;gap:6px}
html.wh3 .qr.wh+.duo,html.wh3 .qr.wh .duo{margin-top:8px}
html.wh4 .bt-l{font-size:16px}
html.wh4 .bt-s{font-size:14px}
html.wh4 .bt.two{padding:5px 11px 6px 14px}
html.wh5 .qr.wh .qr-p{display:none}   /* the smallest iPhone in Safari: no room for the lead line; the lines under the names stay */
html.wh5 .bt-l{font-size:17px}
html.wh5 .bt-s{font-size:14.5px}
</style>''' % V
LADDER = ("(function(){var R=document.documentElement,L=['wh1','wh2','wh3','wh4','wh5'],i=0;L.forEach(function(c){R.classList.remove(c)});R.classList.remove('wh-off');"
          "for(;i<L.length&&!ok();i++)R.classList.add(L[i]);R.setAttribute('data-wh',ok()?i:'x')})();")
def words(d, i):
    W = WORDS[i]
    hits = list(re.finditer(r"no:\{k:'wn',h:'What happened\?',b:\[((?:\['link','[^']*',GUIDE\+'#[\w-]+'\],)+)\['again','Change answer'\],\['carry'\]\]\}", d))
    assert len(hits) == len(W), (i, len(hits))
    for m, (lead, links) in reversed(list(zip(hits, W))):
        old = re.findall(r"\['link','([^']*)',GUIDE\+'#([\w-]+)'\]", m.group(1))
        assert old == [(a, b) for a, b, _ in links], (i, old)          # names and pages unchanged
        new = "no:{k:'wn',wh:1,h:'What happened?',p:'%s',b:[%s,['again','Change answer'],['carry']]}" % (
            lead, ','.join("['link','%s',%s,'%s']" % (a, G % b, c) for a, b, c in links))
        assert "'" not in lead and all("'" not in c for _, _, c in links)
        d = d[:m.start()] + new + d[m.end():]
    d = rep(d, "'<div class=\"qr '+R.k+'\"", "'<div class=\"qr '+R.k+(R.wh?' wh':'')+'\"")
    d = rep(d, "return '<a class=\"bt sec full\" href=\"'+esc(b[2])+'\" target=\"_blank\" rel=\"noopener\">'+esc(b[1])+svg(k==='ext'?EXT:ARR)+'</a>';",
            "return '<a class=\"bt sec full'+(b[3]?' two':'')+'\" href=\"'+esc(b[2])+'\" target=\"_blank\" rel=\"noopener\">'+(b[3]?'<span class=\"bt-x\"><span class=\"bt-l\">'+esc(b[1])+'</span> <span class=\"bt-s\">'+esc(b[3])+'</span></span>':esc(b[1]))+svg(k==='ext'?EXT:ARR)+'</a>';")
    # both fitting routines measure as 6.62 did (new words hidden), so nothing else changes size
    d = rep(d, " var QF=18, OF=17, got=false;", " document.documentElement.classList.add('wh-off');   /* %s */\n var QF=18, OF=17, got=false;" % V)
    a = " PS.forEach(function(Z){ Z.el.style.setProperty('--qfs',QF+'px'); Z.el.style.setProperty('--ofs',OF+'px');\n  // title layout"
    d = rep(d, a, " document.documentElement.classList.remove('wh-off');\n" + a)
    d = rep(d, "  var avail=vd.clientHeight, CW=vd.clientWidth, w0=", "  document.documentElement.classList.add('wh-off');   /* %s */\n  var avail=vd.clientHeight, CW=vd.clientWidth, w0=" % V)
    a = "document.documentElement.setAttribute('data-qs-ok',ok()?1:0); }"
    d = rep(d, a, "document.documentElement.setAttribute('data-qs-ok',ok()?1:0);\n  " + LADDER + " }")
    return rep(d, '</head>', CSS + '</head>')

out = src
for i in ('hsi-doc', 'cnl-doc', 'ins-doc', 'bys-doc'):
    d = fault(get(out, i))
    if i in WORDS: d = words(d, i)
    out = put(out, i, d)

# ---------------------------------------------------------------- 3. Search reads the presentations' words again
m = re.search(r'var PRESW=(\[.*?\]);\n', out, re.S); assert m
PRESW = entries(out)
out = out[:m.start(1)] + json.dumps(PRESW, ensure_ascii=False).replace('</', '<\\/') + out[m.end(1):]

# ---------------------------------------------------------------- revision history: a row for the mock-up, above 6.62
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">6.62</span>')
WHAT = ('the question comes back as it first was, with nothing crossed out' if V == '6.63'
        else 'the answer you chose keeps its line, and can be tapped again')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">%s</span><span class="tx"><span class="de rv5-d">21 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6·62): after Change answer %s; the “What happened?” replies say what it could be, '
       'with a line under each choice</span></span></div></li>' % ('@@V@@', WHAT))
out = out[:a] + ROW + out[a:]
keep = '<span class="rv5-v">6.62</span>'; assert out.count(keep) == 1     # the trial's own row keeps its number
out = out.replace(keep, '<span class="rv5-v">6·62</span>')
n = out.count(OLD); out = out.replace(OLD, V).replace('@@V@@', V).replace('6·62', OLD)
for o in ('preview/mockup-%s.html' % V, 'releases/GM_Early_Years_App_iPhone_v%s.html' % V):
    open(o, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB', len(PRESW), 'search entries')
