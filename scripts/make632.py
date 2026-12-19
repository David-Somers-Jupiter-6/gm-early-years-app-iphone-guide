"""6.32 mock-up (from mock-up 6.29; the 6.30/6.31 list sizes are not in it). How to sign in (`#hsi-doc`): every step
ends by naming the screen the video has reached, with that service's sign (GM Early Years App icon or NHS logo), and
the question after it asks about that same screen, so the question is set up before it is asked:
  1 Activation Link   This is the GM Early Years App sign-in page.        Can you see the GM Early Years App sign-in page?
  2 NHS login         This is the NHS login page, Log in to GM Identity.   Can you see the Log in to GM Identity page?
  3 Enter credentials This is the NHS login page, Enter the security code. Can you see the Enter the security code page?
  4 Security code     (task 3) This is the NHS login page, Trust this device.
                      This is the GM Early Years App, with Send Code.      Can you see the Send Code button?
  5 App code          This is the GM Early Years App, open at last.        Has the GM Early Years App opened?
  6 Signed in         This is your My details page. You're signed in.      Can you see the My details page?
Each line appears when the screen appears in the video (times measured from the clips). A task may now carry `arr`
({t, ic:'app'|'nhs', at}); it shows under the task's tip, with the sign in the number column, and does not fade
when the task is ticked.
Writes preview/mockup-6.32.html and releases/GM_Early_Years_App_iPhone_v6.32.html. Trial and live stay 6.22.
usage: python3 scripts/make632.py releases/GM_Early_Years_App_iPhone_v6.29.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
OLD, V = '6.29', '6.32'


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


rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 0, k; s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
for d_id in re.findall(r'<script type="application/json" id="([a-z]+-doc)">', s):
    d = get(d_id)
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d)
    put(d_id, d)

key = '#app#app#app .v5 .t.logo .v5-nhs{background-image:url('
i = s.index(key) + len(key); NHS = s[i:s.index(')', i)]
assert NHS.startswith('data:image/png;base64,')

h = get('hsi-doc')
# ---- the words: lines naming each screen, and questions about that screen
W = [
 ("{s:10.0,t:'Tap the [link] to open the sign-in page.', n:'This is the [GM Early Years App sign-in page].', ni:'app', na:13.7}],",
  "{s:10.0,t:'Tap the [link] to open the sign-in page.', arr:{t:'This is the [GM Early Years App sign-in page].', ic:'app', at:13.7}}],"),
 ("{q:'Did the sign-in page open?',\n   o:[{t:'Yes, it opened',r:'yes'},{t:'No, it didn’t',r:'no'},WATCH],",
  "{q:'Can you see the GM Early Years App sign-in page?',\n   o:[{t:'Yes, I can see it',r:'yes'},{t:'No, I can’t',r:'no'},WATCH],"),
 ("{s:4.2,t:'Tap [Accept all cookies].', n:'Or choose your own cookies.'}],",
  "{s:4.2,t:'Tap [Accept all cookies].', n:'Or choose your own cookies.', arr:{t:'This is the NHS login page, [Log in to GM Identity].', ic:'nhs', at:7.0}}],"),
 ("{q:'Can you see the NHS login page?',",
  "{q:'Can you see the Log in to GM Identity page?',"),
 ("{s:11.6,t:'Tap [✓] above the keyboard, then tap [Continue].'}],\n  qs:[{q:'Is it asking for a security code?',\n   o:[{t:'Yes, it is',r:'yes'},{t:'No, it isn’t',r:'no'},WATCH],",
  "{s:11.6,t:'Tap [✓] above the keyboard, then tap [Continue].', arr:{t:'This is the NHS login page, [Enter the security code].', ic:'nhs', at:16.0}}],\n  qs:[{q:'Can you see the Enter the security code page?',\n   o:[{t:'Yes, I can see it',r:'yes'},{t:'No, I can’t',r:'no'},WATCH],"),
 ("{s:11.2,t:'Tap [✓] above the keyboard, then tap [Continue].'},\n         {s:16.2,t:'Tap [Yes, trust this device], then tap [Continue].', n:'Shared phone? Tap Not now.'}],\n  qs:[{q:'Did your security code work?',\n   o:[{t:'Yes, it worked',r:'yes'},{t:'No, it didn’t',r:'no'},WATCH],",
  "{s:11.2,t:'Tap [✓] above the keyboard, then tap [Continue].', arr:{t:'This is the NHS login page, [Trust this device].', ic:'nhs', at:16.7}},\n         {s:16.2,t:'Tap [Yes, trust this device], then tap [Continue].', n:'Shared phone? Tap Not now.', arr:{t:'This is the GM Early Years App, with [Send Code].', ic:'app', at:23.1}}],\n  qs:[{q:'Can you see the Send Code button?',\n   o:[{t:'Yes, I can see it',r:'yes'},{t:'No, I can’t',r:'no'},WATCH],"),
 ("{s:18.2,t:'Tap [Verify Code].'}],\n  qs:[{q:'Did your App code work?',\n   o:[{t:'Yes, it worked',r:'yes'},{t:'No, it didn’t',r:'no'},WATCH],",
  "{s:18.2,t:'Tap [Verify Code].', arr:{t:'The [GM Early Years App] opens, with a message on top.', ic:'app', at:22.0}}],\n  qs:[{q:'Has the GM Early Years App opened?',\n   o:[{t:'Yes, it’s open',r:'yes'},{t:'No, it hasn’t',r:'no'},WATCH],"),
 ("{s:8.2,t:'Tap [Close] on the Assessment Forms message.'}],\n  qs:[{q:'Can you see your child’s details?',",
  "{s:8.2,t:'Tap [Close] on the Assessment Forms message.', arr:{t:'This is your [My details] page. You’re signed in.', ic:'app', at:10.6}}],\n  qs:[{q:'Can you see the My details page?',"),
]
for a, b in W:
    h = one(h, a, b)

# ---- drawing: the line under the task (after its tip), the sign in the number column
i = h.index("(X.n?'<p class=\"tp'+(X.ni?' tp-'+X.ni:'')+'\">'"); END = "'</span></p>':'')"; j = h.index(END, i) + len(END)
h = h[:j] + "+(X.arr?'<p class=\"tp tp-arr\"><i class=\"tp-ic tp-ic-'+X.arr.ic+'\" aria-hidden=\"true\"></i><span>'+esc(X.arr.t).replace(/\\[([^\\]]+)\\]/g,'<b>$1</b>')+'</span></p>':'')" + h[j:]
h = one(h, "tp:$('.tp',li),n:-1,", "tp:$('.tp:not(.tp-arr)',li),ta:$('.tp-arr',li),n:-1,")
h = one(h, "if(r.tp){ var n0=X.na!=null?VL+X.na:tm.n0, te=ez(pr(lt,n0,n0+.4)); fx(r.tp,te*dim,0,6*(1-te),1,0); }",
        "if(r.tp){ var n0=X.na!=null?VL+X.na:tm.n0, te=ez(pr(lt,n0,n0+.4)); fx(r.tp,te*dim,0,6*(1-te),1,0); }\n"
        "   if(r.ta){ var a0=VL+X.arr.at, ta=ez(pr(lt,a0,a0+.4)); fx(r.ta,ta,0,6*(1-ta),1,0); }")
CSS = ('<style>/* 6.32: the line naming the screen the video has reached, with its service\'s sign */\n'
       '.tp.tp-arr{align-items:flex-start;gap:10px;margin-top:10px;color:var(--ink);font-weight:400;line-height:1.3}\n'
       '.vd:not(.cmp) .tp.tp-arr{margin-left:calc(-1*(var(--tn,32px) + 10px))}\n'
       '.tp.tp-arr b{font-weight:700}\n'
       '.tp-ic-nhs{background:#005EB8 url(' + NHS + ') center/74% auto no-repeat!important}\n'
       '</style>\n')
h = one(h, '</head>', CSS + '</head>')
put('hsi-doc', h)

a = s.index('<li><div class="li cmp rv5"><span class="rv5-v">6.29</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">' + V + '</span><span class="tx"><span class="de rv5-d">19 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6.29): How to sign in names the screen each step ends on, and asks about that '
       'screen</span></span></div></li>')
s = s[:a] + ROW + s[a:]
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
