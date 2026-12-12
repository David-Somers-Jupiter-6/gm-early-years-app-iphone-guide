"""Mock-up 5.50: Your Health Visiting team as steps on the page, in the site's frosted glass design. From 5.49.

David, 12 Dec 2026: "2 mock-ups ... one with the clear frosted glass of the design for the whole site, and one with
the dark cinema selection, both of which they actually start once you go to the page." "The first screen ... needs
to be how you use it, and then you select it." "I like the idea of having it preset to the team that you've got ...
but you need to be able to clear it, and ... get to the point where it goes to the original page."

On both Health Visiting team pages (hv, s5-hv) the steps happen right on the page, inside its title box and buttons:
  1. How it works: 1 Your area, 2 Your team, then their number and address; Find your team.
  2. Which area are you in?   3. Which is your team? (with the area's note)
  4. The team's card: Clear (forgets the team, back to step 1), the name, a tap-to-call number with its hours, what
     to say, the address and Open in Maps; Change team.
Once chosen, the page opens on the team's card (both pages). While answering, the page's Back button goes back one
question. The same movement as the presentations (screens slide, words rise, answers arrive one by one).
Writes preview/mockup-5.50.html (a whole copy of the guide) and releases/GM_Early_Years_App_iPhone_v5.50.html.
usage: python3 scripts/make550.py releases/GM_Early_Years_App_iPhone_v5.49.html"""
import json, re, sys, html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.50', '5.49'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


def span(pid):
    m = re.search(r'<section class="screen[^"]*" id="%s"' % re.escape(pid), s)
    assert m, pid
    i = m.start(); depth = 0
    for t in re.finditer(r'<(/?)section\b', s[i:]):
        depth += -1 if t.group(1) else 1
        if depth == 0:
            return i, i + t.end()


def page(pid):
    a, b = span(pid); return s[a:b]


def put(pid, new):
    global s
    a, b = span(pid); s = s[:a] + new + s[b:]


# ---------- 1. version ----------
ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = ROW(OLD, '12 Dec 2026', 'Your Health Visiting team: two quick questions find your team, and the page then shows their number (from mock-up 5.48)')
assert s.count(old_row) == 1
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '12 Dec 2026', 'Mock-up: Your Health Visiting team as steps on the page, in the frosted glass design') + old_row)

# ---------- 2. take out 5.49's card and its full-screen presentation ----------
a = s.index('<script type="application/json" id="hvt-doc">'); b = s.index('window.__hvtPaint=paint;\n})();\n</script>\n', a) + len('window.__hvtPaint=paint;\n})();\n</script>\n')
s = s[:a] + s[b:]
assert 'hvt-doc' not in s

# ---------- 3. the steps, on both pages ----------
TEAMS = json.loads((ROOT / 'scripts' / 'present548' / 'teams.json').read_text(encoding='utf-8'))
E = html.escape
SV = lambda p, w=20: f'<svg aria-hidden="true" focusable="false" width="{w}" height="{w}" viewBox="0 0 24 24">{p}</svg>'
ST = 'fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"'
TICK = SV(f'<path d="M6 12.5l4 4 8-9" {ST} stroke-width="3"/>', 18)
PLAY = SV('<path d="M8.5 5.6v12.8L18.6 12z" fill="currentColor"/>', 18)
PHONE = SV('<path fill="currentColor" d="M6.6 2.8l2 3.1c.3.5.2 1.1-.2 1.5l-1.3 1.1a10 10 0 004.4 4.4l1.1-1.3c.4-.4 1-.5 1.5-.2l3.1 2c.5.3.7 1 .4 1.5l-1 1.7c-.4.7-1.2 1-2 .9C8.5 16.7 3.3 11.5 2.5 4.4c-.1-.8.2-1.6.9-2l1.7-1c.5-.3 1.2-.1 1.5.4z"/>', 21)
SAY = SV(f'<path d="M4 5h16v11H9l-5 4z" {ST} stroke-width="2.2"/>', 19)
PIN = SV(f'<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z" {ST} stroke-width="2.2"/><circle cx="12" cy="9.5" r="2.5" {ST} stroke-width="2.2"/>', 19)
EXT = SV(f'<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5" {ST} stroke-width="2.4"/>', 16)
INFO = SV(f'<circle cx="12" cy="12" r="9" {ST} stroke-width="2.2"/><path d="M12 11v5.5M12 7.6v.01" {ST} stroke-width="2.4"/>', 19)
CLEAR = SV(f'<path d="M5 12a7 7 0 1 0 2.2-5.1M5 4.5v3.8h3.8" {ST} stroke-width="2.4"/>', 17)
LEFT = SV(f'<path d="M19 12H6M11 6.5 5.5 12l5.5 5.5" {ST} stroke-width="2.6"/>', 18)
NOTE = 'You do not need to call them now. Keep their number handy in case the checks find a problem.'
ALL = ' '.join(f'{a}: ' + ', '.join(t['name'] for t in TEAMS[a]['teams']) + '.' for a in TEAMS)
W = lambda txt: ' '.join(f'<span class="w" style="--i:{i}">{E(w)}</span>' for i, w in enumerate(txt.split(' ')))


def body(pid):
    lead = ('Two quick questions find your team and how to contact them.' if pid == 'hv'
            else 'They can help with your App account details and your Activation Link.')
    note = lambda fit: f'<p class="hvl-note" data-fit="{fit}" style="--i:3">{E(NOTE)}</p>' if pid == 'hv' else ''
    op = lambda attrs, label, i: (f'<button type="button" class="hvl-op" {attrs} style="--i:{i}"><span class="hvl-r" aria-hidden="true">{TICK}</span>'
                                  f'<span class="hvl-ot">{E(label)}</span></button>')
    teams = ''.join(f'''<section class="hvl-s" data-s="team-{a}" aria-label="Which is your team?">
<p class="hvl-k" style="--i:0">Question 2 of 2</p>
<h2 class="hvl-q">{W('Which is your team?')}</h2>
<p class="hvl-h" data-fit="1" style="--i:2">{INFO}<span>{E(TEAMS[a]['hint'])}</span></p>
<div class="hvl-ops{' two' if len(TEAMS[a]['teams']) > 6 else ''}" style="--i:3">{''.join(op(f'data-a="{a}" data-t="{i}"', t['name'], i) for i, t in enumerate(TEAMS[a]['teams']))}</div>
</section>
''' for a in TEAMS)
    return f'''<div class="scroll v5 hvl-scroll"><div class="v5m hvl-m"><div class="hvl-stage">
<section class="hvl-s" data-s="how" aria-label="Find your team">
<p class="lead hvl-lead" data-fit="1" style="--i:0">{E(lead)}</p>
<div class="hvl-card" style="--i:1"><ol class="hvl-steps" aria-label="How it works">
<li><span class="hvl-t">1</span><span class="hvl-tx"><b>Your area</b><small>Bury, Rochdale or Stockport</small></span></li>
<li><span class="hvl-t">2</span><span class="hvl-tx"><b>Your team</b><small>From a short list</small></span></li>
<li><span class="hvl-t ok">{TICK}</span><span class="hvl-tx"><b>Their number and address</b><small>Ready to call</small></span></li>
</ol></div>
<button type="button" class="hvl-go" data-go="area" style="--i:2"><span class="hvl-pl" aria-hidden="true">{PLAY}</span><span>Find your team</span></button>
{note(2)}
</section>
<section class="hvl-s" data-s="area" aria-label="Which area are you in?">
<p class="hvl-k" style="--i:0">Question 1 of 2</p>
<h2 class="hvl-q">{W('Which area are you in?')}</h2>
<div class="hvl-ops" style="--i:3">{''.join(op(f'data-a="{a}"', a, i) for i, a in enumerate(TEAMS))}</div>
</section>
{teams}<section class="hvl-s" data-s="card" aria-label="Your team">
<div class="hvl-card hvl-tc" style="--i:0">
<div class="hvl-tk"><span>Your team</span><span class="hvl-acts"><button type="button" class="hvl-chg" aria-label="Change team">{LEFT}<span>Change</span></button><button type="button" class="hvl-clear" aria-label="Clear your team and start again">{CLEAR}<span>Clear</span></button></span></div>
<h2 class="hvl-n"></h2>
<a class="hvl-call" href="#"><span class="ci" aria-hidden="true">{PHONE}</span><span class="cx"><b></b><small></small></span></a>
<p class="hvl-say" data-fit="3">{SAY}<span>Say you need help signing in to the GM Early Years App.</span></p>
<p class="hvl-ad" data-fit="2">{PIN}<span></span></p>
<a class="hvl-maps" data-fit="2" href="#" target="_blank" rel="noopener">Open in Maps{EXT}</a>
</div>
{note(4)}
</section>
</div>
<p class="vh">The Health Visiting teams. {E(ALL)}</p>
</div></div>
'''


for pid in ('hv', 's5-hv'):
    blk = page(pid)
    a = blk.index('<div class="scroll v5 hvt-scroll">'); b = blk.index('<nav class="bnav')
    old = blk[a:b]
    assert old.count('<div') == old.count('</div>'), pid
    put(pid, blk[:a] + body(pid) + blk[b:])
assert 'hvt-card' not in page('hv')

CSS = '''
/* ===== mock-up 5.50: Your Health Visiting team as steps on the page (frosted glass) ===== */
#app :is(#hv,#s5-hv){--hk:#A3124F;--hink:#0F2A3D;--htx:#1B2B36;--hsub:#3D4D59;--hcard:rgba(255,255,255,.94);--hline:rgba(15,42,61,.07);--hin:#fff;
  --hop:rgba(255,255,255,.9);--hopb:rgba(15,42,61,.12);--h2:#0E6185;--h2b:rgba(14,97,133,.45);--h2bg:rgba(255,255,255,.65);--hsel:#E7F7EF;--hok:#22A06B}
@media (prefers-color-scheme:dark){#app :is(#hv,#s5-hv){--hk:#FF8DB8;--hink:#F2F7FA;--htx:#DCE7EE;--hsub:#AEBFCA;--hcard:rgba(21,42,55,.94);--hline:rgba(200,225,240,.07);--hin:rgb(52,82,100);
  --hop:rgba(21,42,55,.9);--hopb:rgba(108,196,230,.22);--h2:#6CC4E6;--h2b:rgba(108,196,230,.45);--h2bg:rgba(21,42,55,.65);--hsel:rgba(47,179,126,.2);--hok:#36C891}}
#app :is(#hv,#s5-hv) .hvl-m{padding:14px 12px 0}
#app :is(#hv,#s5-hv) .hvl-stage{position:relative}
#app :is(#hv,#s5-hv) .hvl-s{display:none;flex-direction:column;gap:12px;margin:0}
#app :is(#hv,#s5-hv) .hvl-s.on,#app :is(#hv,#s5-hv) .hvl-s.leave{display:flex}
#app :is(#hv,#s5-hv) .hvl-s.leave{position:absolute;left:0;right:0;top:0;pointer-events:none;animation:hvlOut .36s cubic-bezier(.4,0,.2,1) both}
#app :is(#hv,#s5-hv) .hvl-s.leave.back{animation-name:hvlOutR}
@keyframes hvlOut{to{opacity:0;transform:translateX(-26px);filter:blur(4px)}}
@keyframes hvlOutR{to{opacity:0;transform:translateX(26px);filter:blur(4px)}}
#app :is(#hv,#s5-hv) .hvl-s.on.anim>*{animation:hvlIn .5s cubic-bezier(.2,.8,.2,1) both;animation-delay:calc(.08s + var(--i,0)*.07s)}
#app :is(#hv,#s5-hv) .hvl-s.on.anim>.hvl-q{animation:none}
#app :is(#hv,#s5-hv) .hvl-s.on.anim .hvl-q .w{display:inline-block;animation:hvlW .5s cubic-bezier(.2,.8,.2,1) both;animation-delay:calc(.12s + var(--i)*.05s)}
#app :is(#hv,#s5-hv) .hvl-s.on.anim .hvl-ops{animation:none}
#app :is(#hv,#s5-hv) .hvl-s.on.anim .hvl-op{animation:hvlIn .45s cubic-bezier(.2,.8,.2,1) both;animation-delay:calc(.34s + var(--i)*.05s)}
#app :is(#hv,#s5-hv) .hvl-s.on.anim .hvl-call{animation:hvlPop .5s cubic-bezier(.3,1.4,.5,1) both;animation-delay:.32s}
@keyframes hvlIn{from{opacity:0;transform:translateY(12px)}}
@keyframes hvlW{from{opacity:0;transform:translateY(7px);filter:blur(3px)}}
@keyframes hvlPop{from{opacity:0;transform:scale(.9)}}
@media (prefers-reduced-motion:reduce){#app :is(#hv,#s5-hv) .hvl-s *,#app :is(#hv,#s5-hv) .hvl-s{animation:none!important}}
#app :is(#hv,#s5-hv) .hvl-lead{margin:0 4px}
#app :is(#hv,#s5-hv) .hvl-card{position:relative;border-radius:20px;background:var(--hcard);border:1px solid var(--hline);box-shadow:0 8px 24px rgba(15,42,61,.07),inset 0 1px 0 var(--hin)}
#app :is(#hv,#s5-hv) .hvl-steps{list-style:none;margin:0;padding:4px 0}
#app :is(#hv,#s5-hv) .hvl-steps li{display:flex;align-items:center;gap:13px;min-height:54px;padding:6px 16px}
#app :is(#hv,#s5-hv) .hvl-steps li+li{border-top:1px solid var(--hline)}
#app :is(#hv,#s5-hv) .hvl-t{flex:none;width:34px;height:34px;border-radius:10px;display:grid;place-items:center;font:800 16px/1 Montserrat,sans-serif;color:#fff!important;
  background:linear-gradient(160deg,#CC2A63,#A3124F);box-shadow:0 3px 8px rgba(184,18,74,.28),inset 0 1px 0 rgba(255,255,255,.28)}
#app :is(#hv,#s5-hv) .hvl-t.ok{background:linear-gradient(160deg,#34BE85,#1E8F62);box-shadow:0 3px 8px rgba(30,143,98,.28),inset 0 1px 0 rgba(255,255,255,.28)}
#app :is(#hv,#s5-hv) .hvl-tx{display:flex;flex-direction:column;gap:1px;min-width:0}
#app :is(#hv,#s5-hv) .hvl-tx b{font-size:17px!important;line-height:1.25!important;font-weight:700;color:var(--hink)!important}
#app :is(#hv,#s5-hv) .hvl-tx small{font-size:15px!important;line-height:1.3!important;color:var(--hsub)!important}
#app :is(#hv,#s5-hv) .hvl-go{display:flex;align-items:center;justify-content:center;gap:11px;width:100%;min-height:56px;border:0;border-radius:14px;cursor:pointer;
  font:700 18px/1 var(--font-body,inherit);color:#fff;background:linear-gradient(#1A86AB,#0E6185);box-shadow:0 8px 20px rgba(14,97,133,.3),inset 0 1px 0 rgba(255,255,255,.35)}
#app :is(#hv,#s5-hv) .hvl-go,#app :is(#hv,#s5-hv) .hvl-go>span:last-child{color:#fff!important;font-weight:700!important;font-size:18px!important}
#app :is(#hv,#s5-hv) .hvl-pl{width:30px;height:30px;border-radius:50%;background:#fff;color:#0E6185;display:grid;place-items:center}
#app :is(#hv,#s5-hv) .hvl-pl svg{margin-left:2px}
#app :is(#hv,#s5-hv) .hvl-go:active,#app :is(#hv,#s5-hv) .hvl-call:active{transform:scale(.98)}
#app :is(#hv,#s5-hv) .hvl-note{margin:0 4px;font-size:17px!important;line-height:1.35!important;color:var(--htx)!important}
#app :is(#hv,#s5-hv) .hvl-k{margin:2px 4px 0;font-family:var(--font-body,inherit)!important;font-size:12.5px!important;line-height:1.2!important;font-weight:800!important;letter-spacing:.08em!important;text-transform:uppercase!important;color:var(--hk)!important}
#app :is(#hv,#s5-hv) .hvl-q{margin:-4px 4px 0;font:800 var(--hq,23px)/1.18 Montserrat,sans-serif!important;letter-spacing:-.012em;color:var(--hink)!important}
#app :is(#hv,#s5-hv) .hvl-h{display:flex;gap:8px;align-items:flex-start;margin:-2px 4px 0;font-size:17px!important;line-height:1.3!important;color:var(--hsub)!important}
#app :is(#hv,#s5-hv) .hvl-h svg{flex:none;margin-top:1px;color:var(--h2)}
#app :is(#hv,#s5-hv) .hvl-ops{display:flex;flex-direction:column;gap:9px}
#app :is(#hv,#s5-hv) .hvl-ops.two{display:grid;grid-template-columns:1fr 1fr;gap:8px}
#app :is(#hv,#s5-hv) .hvl-op{display:flex;align-items:center;gap:12px;width:100%;min-height:var(--oh,54px);padding:8px 14px;text-align:left;border-radius:16px;cursor:pointer;
  background:var(--hop);border:1px solid var(--hopb);box-shadow:0 4px 14px rgba(15,42,61,.06),inset 0 1px 0 var(--hin);color:var(--hink);transition:background .2s,border-color .2s,box-shadow .2s}
#app :is(#hv,#s5-hv) .hvl-ot{font-size:17px!important;line-height:1.2!important;font-weight:700;color:var(--hink)!important}
#app :is(#hv,#s5-hv) .hvl-r{flex:none;width:24px;height:24px;border-radius:50%;box-shadow:inset 0 0 0 2px #9FB3C2;display:grid;place-items:center;color:#fff;transition:background .2s}
#app :is(#hv,#s5-hv) .hvl-r svg{width:15px;height:15px;opacity:0;transition:opacity .15s .08s}
#app :is(#hv,#s5-hv) .two .hvl-op{min-height:var(--gh,50px);padding:6px 12px;border-radius:14px}
#app :is(#hv,#s5-hv) .two .hvl-r{display:none}
#app :is(#hv,#s5-hv) .hvl-op.sel{background:var(--hsel);border-color:var(--hok);box-shadow:inset 0 0 0 1px var(--hok)}
#app :is(#hv,#s5-hv) .hvl-op.sel .hvl-r{background:var(--hok);box-shadow:none}
#app :is(#hv,#s5-hv) .hvl-op.sel .hvl-r svg{opacity:1}
#app :is(#hv,#s5-hv) .hvl-op.mine::after{content:'Your team';position:absolute;right:8px;top:-9px;font:800 11px/1 var(--font-body,inherit);letter-spacing:.06em;text-transform:uppercase;padding:4px 7px 3px;border-radius:8px;background:#FFD23F;color:#3A2A00}
#app :is(#hv,#s5-hv) .hvl-op{position:relative}
#app :is(#hv,#s5-hv) .hvl-tc{padding:12px 16px 16px}
#app :is(#hv,#s5-hv) .hvl-tk{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:0 -6px 2px 0}
#app :is(#hv,#s5-hv) .hvl-tk>span:first-child{font-family:var(--font-body,inherit)!important;font-size:12.5px!important;line-height:1!important;font-weight:800!important;letter-spacing:.08em!important;text-transform:uppercase!important;color:var(--hk)!important}
#app :is(#hv,#s5-hv) :is(.hvl-clear,.hvl-chg,.hvl-maps){display:inline-flex;align-items:center;gap:7px;min-height:44px;padding:0 15px;border-radius:14px;cursor:pointer;
  font:700 16px/1 var(--font-body,inherit);color:var(--h2)!important;background:var(--h2bg);border:1px solid var(--h2b);box-shadow:inset 0 1px 0 var(--hin);text-decoration:none!important}
#app :is(#hv,#s5-hv) .hvl-acts{display:flex;gap:8px}
#app :is(#hv,#s5-hv) :is(.hvl-chg,.hvl-clear){padding:0 13px 0 11px}
#app :is(#hv,#s5-hv) .hvl-n{margin:4px 0 12px;font:800 19px/1.2 Montserrat,sans-serif!important;letter-spacing:-.01em;color:var(--hink)!important;text-wrap:balance}
#app :is(#hv,#s5-hv) .hvl-call{display:flex;align-items:center;gap:12px;min-height:62px;padding:8px 16px 8px 9px;border-radius:16px;text-decoration:none!important;
  background:linear-gradient(#1A86AB,#0E6185);box-shadow:0 8px 20px rgba(14,97,133,.3),inset 0 1px 0 rgba(255,255,255,.35)}
#app :is(#hv,#s5-hv) .hvl-call .ci{flex:none;width:44px;height:44px;border-radius:50%;background:#fff;color:#0E6185;display:grid;place-items:center}
#app :is(#hv,#s5-hv) .hvl-call .cx{display:flex;flex-direction:column;gap:3px;min-width:0}
#app :is(#hv,#s5-hv) .hvl-call b{font:800 20px/1.1 Montserrat,sans-serif!important;letter-spacing:.01em;color:#fff!important}
#app :is(#hv,#s5-hv) .hvl-call small{font-size:16px!important;line-height:1.2!important;font-weight:600;color:#D6ECF5!important}
#app :is(#hv,#s5-hv) :is(.hvl-say,.hvl-ad){display:flex;gap:8px;align-items:flex-start;margin:11px 0 0;font-size:17px!important;line-height:1.3!important;color:var(--htx)!important}
#app :is(#hv,#s5-hv) :is(.hvl-say,.hvl-ad) svg{flex:none;margin-top:1px}
#app :is(#hv,#s5-hv) .hvl-say svg{color:var(--hk)}
#app :is(#hv,#s5-hv) .hvl-ad svg{color:var(--h2)}
#app :is(#hv,#s5-hv) .hvl-maps{margin:8px 0 0 27px}
#app :is(#hv,#s5-hv) .hvl-s[data-fit-l="1"] [data-fit="1"],#app :is(#hv,#s5-hv) .hvl-s[data-fit-l="2"] :is([data-fit="1"],[data-fit="2"]),
#app :is(#hv,#s5-hv) .hvl-s[data-fit-l="3"] :is([data-fit="1"],[data-fit="2"],[data-fit="3"]),#app :is(#hv,#s5-hv) .hvl-s[data-fit-l="4"] [data-fit]{display:none!important}
#app :is(#hv,#s5-hv) .hvl-s:is([data-fit-l="2"],[data-fit-l="3"],[data-fit-l="4"]) .hvl-maps{margin-left:0}
#app :is(#hv,#s5-hv) .hvl-s.tight{gap:9px}
#app :is(#hv,#s5-hv) .hvl-s.tight .hvl-q{--hq:19px}
#app :is(#hv,#s5-hv) .hvl-s.tight .hvl-ops.two{gap:6px}
#app :is(#hv,#s5-hv) .hvl-s.tight .two .hvl-op{--gh:44px;padding:4px 10px}
#app :is(#hv,#s5-hv) .hvl-s.tight .two .hvl-ot{line-height:1.12!important}
'''
rep('</style>\n</head>', CSS + '</style>\n</head>')

JS = '''<script>
/* mock-up 5.50: Your Health Visiting team as steps on the page. The team is remembered on the phone (both pages);
   Clear forgets it. While answering, the page's Back button goes back one question. */
(function(){
  var d=document, secs=['hv','s5-hv'].map(function(id){ return d.getElementById(id); }).filter(function(x){ return x&&x.querySelector('.hvl-stage'); });
  if(!secs.length) return;
  var DATA=''' + json.dumps(TEAMS, ensure_ascii=False).replace('</', '<\\/') + ''', KEY='gmey-hv-team', RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  var HINT={'hv':{how:'Tap Find your team',area:'Tap your area',team:'Tap your team',card:'Tap Next when you are ready'},
            's5-hv':{how:'Tap Find your team',area:'Tap your area',team:'Tap your team',card:'Tap the number to call'}};
  function saved(){ try{ var x=JSON.parse(localStorage.getItem(KEY)||'null'); if(x&&DATA[x.a]&&DATA[x.a].teams[x.t]) return x; }catch(e){} return null; }
  function keep(a,t){ try{ localStorage.setItem(KEY,JSON.stringify({a:a,t:t,v:1})); }catch(e){} }
  function forget(){ try{ localStorage.removeItem(KEY); }catch(e){} }
  function scr(sec,n){ return sec.querySelector('.hvl-s[data-s="'+n+'"]'); }
  function fill(sec,sv){ var X=DATA[sv.a].teams[sv.t], c=sec.querySelector('.hvl-call'), m=sec.querySelector('.hvl-maps');
    sec.querySelector('.hvl-n').textContent=X.h;
    c.setAttribute('href',X.tel[0][0]); c.setAttribute('aria-label','Call '+X.h+' on '+X.tel[0][1]);
    c.querySelector('b').textContent=X.tel[0][1]; c.querySelector('small').textContent=X.hours[0]||'';
    sec.querySelector('.hvl-ad span').textContent=X.addr; m.setAttribute('href',X.amap); m.setAttribute('aria-label','Open '+X.addr+' in Maps'); }
  /* everything on the screen fits without scrolling: drop the least important lines first, then go a little tighter */
  function fit(sec,s){ if(!sec.classList.contains('on')||!s) return; var sc=sec.querySelector('.scroll');
    function over(){ return sc.scrollHeight-sc.clientHeight>1; }
    s.removeAttribute('data-fit-l'); s.classList.remove('tight');
    var ops=s.querySelector('.hvl-ops'), n=ops?ops.querySelectorAll('.hvl-op').length:0;
    if(ops&&s.getAttribute('data-s')!=='area') ops.classList.toggle('two',n>6);
    if(!over()) return;
    if(ops&&s.getAttribute('data-s')!=='area'&&!ops.classList.contains('two')){ ops.classList.add('two'); if(!over()) return; }
    s.classList.add('tight'); if(!over()) return;        // a little tighter first, then leave out the least important lines
    for(var l=1;l<=4;l++){ s.setAttribute('data-fit-l',l); if(!over()) return; } }
  function show(sec,n,dir,instant){
    var nw=scr(sec,n), old=sec.querySelector('.hvl-s.on'); if(!nw) return;
    [].forEach.call(sec.querySelectorAll('.hvl-s.leave'),function(x){ x.classList.remove('leave','back'); });
    if(old&&old!==nw) old.classList.remove('on','anim');
    [].forEach.call(nw.querySelectorAll('.hvl-op.sel'),function(b){ b.classList.remove('sel'); });
    nw.classList.remove('anim'); nw.classList.add('on'); sec._cur=n; sec._busy=false;
    if(n.indexOf('team-')===0){ var sv=saved(); [].forEach.call(nw.querySelectorAll('.hvl-op'),function(b){ b.classList.toggle('mine',!!sv&&sv.a===b.getAttribute('data-a')&&+b.getAttribute('data-t')===sv.t); }); }
    fit(sec,nw);
    if(!instant&&!RM){ void nw.offsetWidth; nw.classList.add('anim');
      if(old&&old!==nw){ old.classList.add('leave'); old.classList.toggle('back',dir<0); setTimeout(function(){ old.classList.remove('leave','back'); },380); } }
    var h=sec.querySelector('.bnav .eyt-hint span'); if(h) h.textContent=HINT[sec.id][n.indexOf('team-')===0?'team':n];
    if(!instant){ var f=nw.querySelector('.hvl-q,.hvl-n,.hvl-go'); if(f&&n!=='how'){ f.setAttribute('tabindex','-1'); try{ f.focus({preventScroll:true}); }catch(e){} } } }
  function home(sec,instant){ var sv=saved(); if(sv){ fill(sec,sv); show(sec,'card',1,instant); } else show(sec,'how',-1,instant); }
  function paintAll(){ secs.forEach(function(sec){ home(sec,true); }); }
  secs.forEach(function(sec){
    sec.addEventListener('click',function(e){
      var g=e.target.closest('.hvl-go'); if(g){ show(sec,'area',1); return; }
      var b=e.target.closest('.hvl-op'); if(b){ if(sec._busy) return; sec._busy=true; b.classList.add('sel');
        var a=b.getAttribute('data-a'), t=b.getAttribute('data-t');
        setTimeout(function(){ if(t==null){ sec._a=a; show(sec,'team-'+a,1); }
          else { keep(a,+t); fill(sec,{a:a,t:+t}); show(sec,'card',1); secs.forEach(function(o){ if(o!==sec) home(o,true); }); } },RM?120:480); return; }
      if(e.target.closest('.hvl-chg')){ var sv=saved(); if(sv) show(sec,'team-'+sv.a,-1); return; }
      if(e.target.closest('.hvl-clear')){ forget(); show(sec,'how',-1); secs.forEach(function(o){ if(o!==sec) home(o,true); }); return; }
      // the page's Back button goes back one question while answering
      var bk=e.target.closest('.bnav .nav-back');
      if(bk&&(sec._cur==='area'||(sec._cur||'').indexOf('team-')===0)){ e.preventDefault(); e.stopPropagation();
        if(sec._cur==='area') show(sec,'how',-1); else show(sec,'area',-1); }
    });
    // when the page comes into view: open on the team (if there is one), otherwise where you left off
    new MutationObserver(function(){ var on=sec.classList.contains('on'); if(on!==sec._on){ sec._on=on;
      if(on){ var sv=saved(); if(sv&&sec._cur!=='card') home(sec,true); else if(!sv&&sec._cur==='card') home(sec,true); else fit(sec,sec.querySelector('.hvl-s.on')); } } })
      .observe(sec,{attributes:true,attributeFilter:['class']});
  });
  window.addEventListener('resize',function(){ secs.forEach(function(sec){ fit(sec,sec.querySelector('.hvl-s.on')); }); });
  try{ if(d.fonts&&d.fonts.ready) d.fonts.ready.then(function(){ secs.forEach(function(sec){ fit(sec,sec.querySelector('.hvl-s.on')); }); }); }catch(e){}
  paintAll();
  window.__hvtPaint=paintAll;
})();
</script>
'''
rep('</body>', JS + '</body>')

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
