"""5.32: the text cards in the whole sign-in film (drawn in the guide's fonts and colours, 418 x 904 at 2x = 836 x 1808).
Writes card-nhs.html, card-details.html, card-link.html and card-step1..6.html next to this file.
card-who.html and card-need.html are written by hand (see README.txt). Each card has setT(t) and a still: setT(99,true)."""
import re, os
D = os.path.dirname(os.path.abspath(__file__))
base = open(os.path.join(D, 'card-who.html'), encoding='utf-8').read()
FF = '\n'.join(re.findall(r'@font-face\s*\{[^}]*\}', base))
BG = ("background:radial-gradient(120% 60% at 15% 8%,#DDEFF8 0%,rgba(221,239,248,0) 60%),radial-gradient(110% 55% at 95% 92%,#F9E3EC 0%,"
      "rgba(249,227,236,0) 60%),linear-gradient(170deg,#EEF6FB 0%,#F6F9FC 50%,#FBF1F5 100%)")
S = lambda d, w=26: f'<svg width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
LOCK = S('<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7.5a4 4 0 0 1 8 0V11"/><path d="M12 15v2.4"/>')
CHECK = S('<circle cx="12" cy="12" r="8.5"/><path d="M8 12.3l2.7 2.7L16 9.6"/>')
KEYS = S('<rect x="3" y="6.5" width="18" height="11" rx="2"/><path d="M7 10.5h.01M10.3 10.5h.01M13.7 10.5h.01M17 10.5h.01M7.5 14h9"/>')
MSG = S('<path d="M4 5.5h16v10H9.5L5.5 19v-3.5H4z"/><path d="M8 9.5h8M8 12h5"/>')
PHONE = S('<rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M10.5 18h3"/>')
COMMON = f"""@font-face-placeholder
html,body{{margin:0;width:418px;height:904px;overflow:hidden}}
body{{{BG};font-family:'Source Sans 3',sans-serif;color:#0F2A3D}}
.w{{position:absolute;left:22px;right:22px}}
.k{{font:800 21px/1 'Source Sans 3';letter-spacing:.11em;text-transform:uppercase;color:#A3124F;margin:0 0 14px 4px}}
h1{{font:800 40px/1.05 'Montserrat',sans-serif;margin:0 0 26px 2px;letter-spacing:-.015em;white-space:nowrap}}
.it{{position:relative;display:flex;align-items:flex-start;gap:16px;padding:17px 18px 17px 16px;margin:0 0 15px;border-radius:24px;background:rgba(255,255,255,.95);box-shadow:0 16px 36px rgba(15,42,61,.12),0 0 0 1px rgba(255,255,255,.9)}}
.ring::after{{content:"";position:absolute;inset:-6px;border-radius:29px;border:5px solid #F8C800;opacity:0}}
.ring[data-on="1"]::after{{opacity:1}}
.ic{{flex:none;width:50px;height:50px;border-radius:15px;display:grid;place-items:center}}
.nhs{{background:#005EB8}}.teal{{background:linear-gradient(160deg,#2B9AA6,#167784)}}.crim{{background:linear-gradient(160deg,#CC2A63,#A3124F)}}.grey{{background:linear-gradient(160deg,#7A8A96,#5B6B78)}}.green{{background:linear-gradient(160deg,#25A36A,#17814F)}}
.tx{{font:600 23px/1.22 'Source Sans 3';padding-top:1px}}
.tx b{{font-weight:800}}
""".replace('@font-face-placeholder', FF)
JS = """<script>
const E=t=>1-Math.pow(1-Math.max(0,Math.min(1,t)),3);
function show(el,t0,t,dy){const p=E((t-t0)/0.45);el.style.opacity=p;el.style.transform='translateY('+(1-p)*(dy==null?18:dy)+'px)';}
function ring(el,a,b,t,no){el.dataset.on=(!no&&t>=a+0.15&&t<b)?1:0;}
function out(t,a){document.getElementById('w').style.opacity=t>a?Math.max(0,1-(t-a)/0.4):1;}
%s
</script>"""


def page(body, script, extra_css=''):
    return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{COMMON}{extra_css}</style></head><body>{body}{JS % script}</body></html>'


cards = {}
# ---- Your NHS login (13.0 s)
cards['nhs'] = page(
    '<div class="w" id="w" style="top:150px"><p class="k" id="k">Before you start</p><h1 id="h">Your NHS login</h1>'
    f'<div class="it ring" id="i1"><span class="ic nhs">{LOCK}</span><span class="tx">You sign in to the App with your <b>own</b> NHS login, not a partner’s or relative’s.</span></div>'
    f'<div class="it ring" id="i2"><span class="ic teal">{CHECK}</span><span class="tx">Your NHS login must work on its own first.</span></div>'
    f'<div class="it ring" id="i3"><span class="ic crim">{KEYS}</span><span class="tx">You sign in with:<span class="ch"><i id="c1">Email</i><i id="c2">Password</i><i id="c3">Security code</i></span></span></div></div>',
    "window.setT=function(t,no){show(k,0.05,t);show(h,0.15,t);show(i1,1.5,t);show(i2,6.5,t);show(i3,9.5,t);show(c1,9.9,t,8);show(c2,10.4,t,8);show(c3,10.9,t,8);"
    "ring(i1,1.5,6.5,t,no);ring(i2,6.5,9.5,t,no);ring(i3,9.5,99,t,no);out(t,12.6);};",
    ".ch{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}.ch i{font:700 20px/1 'Source Sans 3';font-style:normal;padding:9px 13px;border-radius:999px;background:#EAF2F8;color:#0E6185;box-shadow:inset 0 0 0 1.5px rgba(14,97,133,.25)}")
# ---- Your details (12.5 s): the same details in NHS login and in the App
ROWS = [('Name', 'Charlotte Somers'), ('NHS number', '123 456 7890'), ('Mobile', '07700 900123'), ('Email', 'c.somers@example.com')]
def box(id, title, cls):
    rows = ''.join(f'<div class="r ring" id="{id}r{n}"><span>{a}</span><b>{b}</b></div>' for n, (a, b) in enumerate(ROWS))
    return f'<div class="bx" id="{id}"><p class="bh"><span class="tag {cls}">{title}</span></p>{rows}</div>'
cards['details'] = page(
    '<div class="w" id="w" style="top:92px"><p class="k" id="k">Before you start</p><h1 id="h">Your details</h1>'
    + box('a', 'NHS login', 'nhs') + '<p class="eq" id="eq">=</p>' + box('b', 'GM Early Years App', 'crim')
    + f'<div class="ok" id="ok"><span class="ic green">{CHECK}</span><span class="tx">Same in both: you can sign in.</span></div>'
    + '<p class="no" id="dif">Different? Ask your Health Visiting team.</p></div>',
    "window.setT=function(t,no){show(k,0.05,t);show(h,0.15,t);show(a,1.2,t);show(eq,1.5,t);show(b,1.7,t);"
    "for(let n=0;n<4;n++){const s=2.2+n*1.3,e=n<3?s+1.3:7.6;ring(document.getElementById('ar'+n),s,e,t,no);ring(document.getElementById('br'+n),s,e,t,no);}"
    "show(ok,7.6,t);show(dif,9.6,t);out(t,12.1);};",
    ".bx{background:rgba(255,255,255,.95);border-radius:22px;padding:10px 12px 8px;box-shadow:0 14px 30px rgba(15,42,61,.11)}"
    ".bh{margin:0 0 4px 4px}.tag{display:inline-block;font:800 17px/1 'Source Sans 3';color:#fff;padding:7px 11px;border-radius:9px;letter-spacing:.02em}"
    ".r{position:relative;display:flex;justify-content:space-between;align-items:baseline;gap:10px;padding:8px 8px;border-radius:12px;font:600 18px/1.2 'Source Sans 3';color:#4F6472}"
    ".r b{font:700 20px/1.2 'Source Sans 3';color:#0F2A3D}.r.ring::after{inset:-2px;border-radius:13px;border-width:4px}"
    ".eq{margin:2px 0;text-align:center;font:800 34px/1 'Montserrat';color:#17814F}"
    ".ok{display:flex;align-items:center;gap:14px;margin:16px 0 0;padding:12px 16px 12px 12px;border-radius:20px;background:#E6F5EC;box-shadow:inset 0 0 0 1.5px rgba(23,129,79,.28)}"
    ".ok .ic{width:44px;height:44px;border-radius:50%}.ok .tx{font-weight:700;font-size:21px;color:#0F4D31}"
    ".no{margin:12px 6px 0;font:600 21px/1.25 'Source Sans 3';color:#4F6472}")
# ---- Your Activation Link (9.5 s)
cards['link'] = page(
    '<div class="w" id="w" style="top:150px"><p class="k" id="k">Before you start</p><h1 id="h" style="font-size:35px">Your Activation Link</h1>'
    f'<div class="it ring" id="i1"><span class="ic crim">{MSG}</span><span class="tx">Your Health Visiting team texts you an Activation Link.</span></div>'
    '<div class="bub" id="bub"><p class="from">GMCA</p><p>Dear Charlotte, your account for the GM Early Years App has been activated. To access the app please visit '
    '<u class="lk ring" id="lk">identity.greatermanchester.org.uk/invite/…</u></p></div>'
    f'<div class="it ring" id="i2"><span class="ic teal">{PHONE}</span><span class="tx">It goes to the mobile number on your App account.</span></div></div>',
    "window.setT=function(t,no){show(k,0.05,t);show(h,0.15,t);show(i1,1.2,t);show(bub,2.2,t);show(i2,5.0,t);"
    "ring(i1,1.2,2.9,t,no);ring(lk,2.9,5.0,t,no);ring(i2,5.0,99,t,no);out(t,9.1);};",
    ".bub{margin:4px 30px 20px 8px;padding:14px 16px;border-radius:22px 22px 22px 6px;background:#E9E9EB;font:400 19px/1.3 'Source Sans 3';color:#111}"
    ".bub p{margin:0}.bub .from{font:700 15px/1 'Source Sans 3';color:#6B7480;margin:0 0 6px;letter-spacing:.04em}"
    ".lk{position:relative;color:#0A63D6;text-decoration:underline;word-break:break-all}.lk.ring::after{inset:-5px -6px;border-radius:8px;border-width:4px}")
# ---- one card before each step (4.0 s)
STEPS = [('Open your Activation Link', 'Open the text from your Health Visiting team, then tap the link.', 'Get started', 'teal'),
         ('Sign in with NHS login', 'The App’s sign-in page opens. You go on to NHS login.', 'Get started', 'teal'),
         ('Enter your email and password', 'Type the email and password for your own NHS login.', 'NHS login', 'nhs'),
         ('Enter the security code', 'NHS login texts you a 6‑digit code. Type it in.', 'NHS login', 'nhs'),
         ('Get and enter your App code', 'The App texts you a code too. Type it in.', 'GM Early Years', 'crim'),
         ('You are signed in', 'The App opens. Close the two messages.', 'GM Early Years', 'crim')]
for n, (title, line, part, cls) in enumerate(STEPS, 1):
    cards[f'step{n}'] = page(
        f'<div class="w c" id="w" style="top:0;bottom:0"><div class="in"><span class="bd {cls}" id="bd">{n}</span>'
        f'<p class="k" id="k">Step {n} of 6 · {part}</p><h1 id="h">{title}</h1><p class="ln" id="ln">{line}</p></div></div>',
        "window.setT=function(t){const p=E(t/0.45);bd.style.opacity=p;bd.style.transform='scale('+(0.7+0.3*p)+')';show(k,0.15,t);show(h,0.25,t);show(ln,0.55,t);out(t,3.6);};",
        ".c{display:flex;align-items:center;justify-content:center;text-align:center}.in{width:100%;margin-top:-40px}"
        ".bd{display:inline-grid;place-items:center;width:112px;height:112px;border-radius:50%;color:#fff;font:800 58px/1 'Montserrat';box-shadow:0 18px 40px rgba(15,42,61,.22),0 0 0 10px rgba(255,255,255,.6);margin-bottom:30px}"
        ".c .k{margin:0 0 14px}.c h1{white-space:normal;font-size:38px;line-height:1.1;margin:0 auto 18px;max-width:360px;text-wrap:balance}"
        ".ln{margin:0 auto;max-width:340px;font:600 25px/1.3 'Source Sans 3';color:#3E5363;text-wrap:balance}")
for k, v in cards.items():
    open(os.path.join(D, f'card-{k}.html'), 'w', encoding='utf-8').write(v)
print('cards:', ', '.join(cards))
