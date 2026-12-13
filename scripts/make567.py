"""Mock-up 5.67: from mock-up 5.66. David, 13 Dec 2026: Support and contacts "changes to get in touch, choose your way to contact.
It should say support and contacts ... the media transport buttons at the bottom for that page ... needs the back, contents and
next buttons ... that the previous display had ... when you go to the GM Early Years app support page, again it needs back,
contents and next buttons ... when you select an option like unable to sign into an account, again ... back, contents and next
... if you've got the back, contents and next buttons, you don't need the choose again and done ... It could say done ... the
email GMDP support ... link doesn't [open your email app] ... contact details ... a note ... to update your contact details
you'll need to contact your health visiting team, and then give a button ... contact your health visiting team ... have a look
through the pages and see which ones need transport and which ones don't ... the transport ones are ones where it's ...
showing you something and it's media."

 - Choosing screens (questions, cards and answers) have Back · Contents · Next at the bottom, in place of the media controls,
   in every presentation that has them: the welcome's How can we help?, Troubleshooting, Support and contacts, Help with NHS
   login, Check your NHS login, GM Early Years App Support and Who can help (area, team and the team's card). On an answer (and
   the team's card) Next says Done. Choose again / Done and Change team / Done are gone. Watching screens (title cards of
   watching parts, typed points, picture steps; Before you sign in and How to sign in) keep the media controls.
   Back: the answer's cards, the cards before, the part before; on the first screen, the page you came from (otherwise the
   page's own Back). Contents: Contents. Next: the card marked Start here if there is one, otherwise the page's own Next.
 - Support and contacts: the heading is Support and contacts (was Get in touch).
 - GM Early Years App Support: Email GMDP Support now opens the email app (the guide opens it; a link inside the presentation's
   frame did nothing on an iPhone). Contact details incorrect or changed: "To update your contact details, you'll need to
   contact your Health Visiting team." and a Contact your Health Visiting team tile (in place of the email).
All seven presentations are rebuilt from scripts/present567 (choose.html, team.html; words-*.json).
Writes preview/mockup-5.67.html and releases/GM_Early_Years_App_iPhone_v5.67.html.
usage: python3 scripts/make567.py releases/GM_Early_Years_App_iPhone_v5.66.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.67', '5.66'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


# ---------- 1. version ----------
ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.66</span>.*?</li>', s).group(0)
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: Back · Contents · Next on every choosing screen; Support and contacts heading; '
                                   'App Support email and contact details') + old_row)

# ---------- 2. the seven presentations, rebuilt ----------
guide_fonts = list(dict.fromkeys(f for f in re.findall(r'@font-face\s*\{[^}]*\}', s) if re.search(r"font-family:\s*['\"]?(Montserrat|Source Sans 3)", f)))[:2]
assert len(guide_fonts) == 2
starts = [(m.start(), m.group(1)) for m in re.finditer(r'<section class="screen[^"]*" id="([^"]+)"', s)]
def page(i):
    k = [n for n, (p, x) in enumerate(starts) if x == i][0]; return s[starts[k][0]:starts[k + 1][0]]
D = ROOT / 'scripts' / 'present567'
CHOOSE = (D / 'choose.html').read_text(encoding='utf-8')


def put(doc_id, html):
    global s
    tag = f'<script type="application/json" id="{doc_id}">'
    a = s.index(tag) + len(tag); b = s.index('</script>', a)
    s = s[:a] + json.dumps(html, ensure_ascii=False).replace('</', '<\\/') + s[b:]


for doc_id, words in (('wel-doc', 'welcome'), ('tsh-doc', 'troubleshooting'), ('sup-doc', 'support'), ('nhs-doc', 'nhs'),
                      ('chk-doc', 'check'), ('gmd-doc', 'gmdp')):
    w = json.loads((D / f'words-{words}.json').read_text(encoding='utf-8'))
    for P in w['parts']:
        if P.get('shot'):
            m = re.search(r'<img class="shot" alt="([^"]*)" src="(data:image/[^"]+)"', page(P['shot'])); assert m, P['shot']
            P['alt'] = m.group(1).replace('&amp;', '&'); P['shot'] = m.group(2)
    put(doc_id, CHOOSE.replace('/*FONTS*/', '\n'.join(guide_fonts)).replace('/*EMBED*/false', 'true').replace('{{VERSION}}', V)
        .replace('{{TITLE}}', w['title']).replace('/*WORDS*/null', json.dumps(w, ensure_ascii=False)))
TEAM = (D / 'team.html').read_text(encoding='utf-8')
TEAMS = json.loads((ROOT / 'scripts' / 'present548' / 'teams.json').read_text(encoding='utf-8'))
for mark in ('/*FONTS*/', '/*EMBED*/false', '/*TEAMS*/{}'):
    assert TEAM.count(mark) == 1, mark
put('hvt-doc', TEAM.replace('/*FONTS*/', '\n'.join(guide_fonts)).replace('/*EMBED*/false', 'true').replace('{{VERSION}}', V)
    .replace('/*TEAMS*/{}', json.dumps(TEAMS, ensure_ascii=False).replace('</', '<\\/')))

# ---------- 3. the guide: Back (to where you came from) and Next (the page's own) for the presentations that are pages;
#               Contents, and the email app, for every presentation ----------
rep("""    var ov=null, fr=null, ready=false, queue=[], opens=0, owner=null, lastOn=null, now=null;""",
    """    var ov=null, fr=null, ready=false, queue=[], opens=0, owner=null, lastOn=null, now=null, origin=null;""")
rep("""      send({act:'open',ctx:o.sec,n:opens,view:(o.back||o.go).indexOf(lastOn)>=0?'end':'start'});""",
    """      var ret=(o.back||o.go).indexOf(lastOn)>=0; if(!ret) origin=lastOn;      // from 5.67: where Back goes from the first screen
      send({act:'open',ctx:o.sec,n:opens,view:ret?'end':'start'});""")
rep("""      else if(m.act==='leave') leaveBy('.bnav .nav-back'); });""",
    """      else if(m.act==='leave') leaveBy('.bnav .nav-back');
      else if(m.act==='back'){ if(origin&&origin!==o.sec&&d.getElementById(origin)) location.hash='#'+origin; else leaveBy('.bnav .nav-back'); }
      else if(m.act==='next'){ if(o.next) location.hash='#'+o.next; else leaveBy('.bnav .nav-next'); } });""")
rep("""chooser({sec:'step-a',doc:'chk-doc',ov:'chk-ov',cls:'chk-pres',label:'Check your NHS login',go:['s5-hv','s5-2','hsi'],done:'s4-nhs',""",
    """chooser({sec:'step-a',doc:'chk-doc',ov:'chk-ov',cls:'chk-pres',label:'Check your NHS login',go:['s5-hv','s5-2','hsi'],done:'s4-nhs',next:'s4-nhs',""")
rep("""label:'GM Early Years App Support',go:['s5-2'],done:'s5',back:['s5-2']});""",
    """label:'GM Early Years App Support',go:['s5-2','s5-hv'],done:'s5',back:['s5-2','s5-hv']});""")
# the welcome (its own script, from 5.57): Back on its first screen and Next on a question, as the page's own buttons
rep("""    else if(m.act==='done') leaveBy('.bnav .nav-next');
    else if(m.act==='leave') leaveBy(owner&&owner.classList.contains('trip')?'.bnav .trip-done':'.bnav .nav-back'); });""",
    """    else if(m.act==='done'||m.act==='next') leaveBy('.bnav .nav-next');
    else if(m.act==='leave'||m.act==='back') leaveBy(owner&&owner.classList.contains('trip')?'.bnav .trip-done':'.bnav .nav-back'); });""")
JS = '''<script>
/* mock-up 5.67: from any presentation, Contents opens Contents, and an email tile opens the email app */
window.addEventListener('message',function(e){ var m=e.data||{}; if(m.act!=='contents'&&m.act!=='mail') return;
  var mine=[].some.call(document.querySelectorAll('iframe'),function(f){ return f.contentWindow===e.source; }); if(!mine) return;
  if(m.act==='contents') location.hash='#contents';
  else if(/^mailto:/.test(m.href||'')) location.href=m.href; });
</script>
'''
rep('</body>', JS + '</body>')
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
