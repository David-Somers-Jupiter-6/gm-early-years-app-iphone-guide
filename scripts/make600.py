"""6.00 (mock-up, from mock-up 5.99). David, 15 Dec 2026, on the team's card: "If there's a pause ... when your team
information is displayed, then the user needs to know to click next on the button ... If they don't know they've got to
select next, they won't do it. They'll get frustrated. Keep it professional and make it clear and easy to use."

The card (from the start of the guide) is the one screen in this journey that waits without a question to answer, so it
now says what to do and shows where:
 - the line above the buttons says "When you're ready, tap Next to sign in." (Next highlighted, as in the Welcome's lesson),
   in larger, darker words than the part labels, in place of 5.99's small "Up next  Let's sign in" and the three progress
   lines (the same height, so nothing moves);
 - a moment after the card appears (1.2 s, time to read the team's name), Next gets the same yellow ring the Welcome uses to
   teach the buttons, gently breathing (still with Reduce Motion);
 - VoiceOver reads the same sentence at the end of the card.
From Support Contacts the card is as before (Done).

Version 6.00 follows 5.99, as 4.00 followed 3.99.
Writes preview/mockup-6.00.html and releases/GM_Early_Years_App_iPhone_v6.00.html. Trial (5.98) and live (5.63) unchanged.
usage: python3 scripts/make600.py releases/GM_Early_Years_App_iPhone_v5.99.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '6.00', '5.99'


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


# ---------- version ----------
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 0, k; s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
n = 0
for d_id in re.findall(r'<script type="application/json" id="([a-z]+-doc)">', s):
    d = get(d_id)
    if f' · {OLD} · ' not in d and f"'{OLD}'" not in d: continue
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d); put(d_id, d); n += 1
assert n >= 9, n

# ---------- the team's card says what to do next, and shows where ----------
d = get('hvt-doc')
d = drep(d, "upnext:['Up next','Let’s sign in'],", "upnext:'When you’re ready, tap [Next] to sign in.',")
d = drep(d, "pgt.innerHTML=p===3&&CTX!=='support'?'<b>'+esc(W_.upnext[0])+'</b><span>'+esc(W_.upnext[1])+'</span>':   // 5.99: the next step, said plainly\n",
            "pgt.innerHTML=p===3&&CTX!=='support'?esc(W_.upnext).replace(/\\[([^\\]]+)\\]/g,'<mark>$1</mark>'):   // 6.00: what to do next, said plainly\n")
d = drep(d, "#pg .t.up span{font-weight:700}",
         "/* 6.00: on the card (from the start) the line above the buttons says what to do: larger and darker than the part labels,\n"
         "   in the room of the label and the three progress lines (25 px either way, so nothing moves); Next gets the Welcome's yellow ring */\n"
         "#pg .t.up{height:25px;line-height:25px;margin-bottom:0;font-size:16px;font-weight:600}\n"
         "#pg:has(.t.up) .bars{display:none}\n"
         "#pg .t.up mark{color:#13202B;background:var(--hl);border-radius:.3em;padding:2px .35em;font-weight:800}\n"
         "@media (max-width:359px){#pg .t.up{font-size:15px}}\n"
         "html.cue #nn{outline:3px solid var(--hl);outline-offset:4px;animation:cueP 1.8s ease-in-out infinite}\n"
         "@keyframes cueP{50%{outline-offset:7px}}\n"
         "@media (prefers-reduced-motion:reduce){html.cue #nn{animation:none}}")
d = drep(d, "var dn=w.k==='card'&&CTX==='support'; nn.classList.toggle('dn',dn); $('span',nn).textContent=dn?'Done':'Next';",
            "var dn=w.k==='card'&&CTX==='support'; nn.classList.toggle('dn',dn); $('span',nn).textContent=dn?'Done':'Next';\n"
            " cueSet(w.k==='card'&&CTX!=='support');   // 6.00: ring Next a moment after the card appears")
d = drep(d, "function finish(){",
            "/* 6.00: the card waits for Next, so Next is ringed (as in the Welcome's lesson) once the card has had a moment to be read */\n"
            "var cueT=0;\n"
            "function cueSet(on){ var R=D.documentElement;\n"
            " if(!on){ clearTimeout(cueT); cueT=0; R.classList.remove('cue'); return; }\n"
            " if(!R.classList.contains('cue')&&!cueT) cueT=setTimeout(function(){ cueT=0; R.classList.add('cue'); },1200); }\n"
            "function finish(){")
d = drep(d, "(CTX==='support'?W_.say+' ':'')+'Address: '+Z.ad.textContent+'.')",
            "(CTX==='support'?W_.say+' ':'')+'Address: '+Z.ad.textContent+'.'+(CTX==='support'?'':' '+plain(W_.upnext)))")
put('hvt-doc', d)

# ---------- revision history: a mock-up row above the 5.99 row ----------
a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">5.99</span>')
ROW = (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">15 Dec 2026</span>'
       '<span class="rv5-p">Mock-up: the Health Visiting team’s card says what to do next (“When you’re ready, tap Next to sign '
       'in.”) and Next is ringed in yellow, as in the Welcome’s lesson</span></span></div></li>')
s = s[:a] + ROW + s[a:]

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
