"""Mock-up 5.79: from mock-up 5.78. David, 13 Dec 2026: "Finish, or there's a restart icon ... finish is on the left hand side,
which is wrong ... finish should be on the right hand side. So if I select finish, it then goes to the how to sign in page. Well,
that doesn't make any sense at all ... If you then next, you get a watch again ... you're blocked from going forward ... If you
miss something out ... you should still be able to go to the next section."

The results screens of Before you sign in and How to sign in:
 - Always one row: Watch again on the left, the way forward on the right (green), whatever the results. Before, a skipped quick
   check or a problem left only Watch again, so there was no way forward.
 - Before you sign in: Carry on (to How to sign in), as before.
 - How to sign in: Finish goes to the front of the guide (it went back to the How to sign in page). When a step did not work it
   says Get help and goes to Troubleshooting, the guide's next stage. Watch again has its word, as in Before you sign in (it was
   a replay sign only).
 - Next in the bar does the same as the green button (from 5.78).
Both are changed in place. Writes preview/mockup-5.79.html and releases/GM_Early_Years_App_iPhone_v5.79.html.
usage: python3 scripts/make579.py releases/GM_Early_Years_App_iPhone_v5.78.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.79', '5.78'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.78</span>.*?</li>', s).group(0)
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: results screens always offer Watch again (left) and the way forward (right); Finish goes to the front of the guide') + old_row)


def get(doc_id):
    tag = f'<script type="application/json" id="{doc_id}">'
    a = s.index(tag) + len(tag); b = s.index('</script>', a)
    return json.loads(s[a:b])


def put(doc_id, html):
    global s
    tag = f'<script type="application/json" id="{doc_id}">'
    a = s.index(tag) + len(tag); b = s.index('</script>', a)
    s = s[:a] + json.dumps(html, ensure_ascii=False).replace('</', '<\\/') + s[b:]


def change(doc_id, reps):
    d = get(doc_id)
    for a, b in reps:
        assert d.count(a) == 1, (doc_id, a[:90], d.count(a)); d = d.replace(a, b)
    put(doc_id, d)


SHOW = [(" vis(AGE.e1,mode===2&&ready&&e2>.05); fx(AGE.e1,mode===2&&ready?e2:0,0,10*(1-e2),1,0);\n"
         " vis(AGE.e2,mode===2&&!ready&&e2>.05); fx(AGE.e2,mode===2&&!ready?e2:0,0,10*(1-e2),1,0);",
         " /* from 5.79: whatever the results, Watch again (left) and the way forward (right) */\n"
         " vis(AGE.e1,mode===2&&e2>.05); fx(AGE.e1,mode===2?e2:0,0,10*(1-e2),1,0);\n"
         " vis(AGE.e2,false);")]
change('bys-doc', SHOW)
change('hsi-doc', SHOW + [
    ("sign:['Finish',GUIDE+'#s3']", "sign:['Finish',GUIDE+'#cover'], help:['Get help',GUIDE+'#s4']   /* 5.79: Finish: the front of the guide; a step that did not work: Troubleshooting */"),
    ("'<div class=\"ag-e e1\"><a class=\"go sign\" href=\"'+esc(AG.sign[1])+'\">'+esc(AG.sign[0])+svg(ARR)+'</a><button type=\"button\" class=\"go ri\" aria-label=\"Watch again\">'+svg(REPLAY)+'</button></div>'+",
     "'<div class=\"ag-e e1\"><button type=\"button\" class=\"go ri\">'+svg(REPLAY)+'Watch again</button><a class=\"go sign\" href=\"'+esc(AG.sign[1])+'\">'+esc(AG.sign[0])+svg(ARR)+'</a></div>'+"),
    (" vis(AGE.e2,false);",
     " vis(AGE.e2,false);\n"
     " var sg=AGE.e1.querySelector('.go.sign'), want=ov==='issue'?AG.help:AG.sign; if(sg._w!==want[0]){ sg._w=want[0]; sg.innerHTML=esc(want[0])+svg(ARR); sg.setAttribute('href',want[1]); }"),
    ('</head>', '<style>/* from 5.79: the results row as in Before you sign in: Watch again with its word on the left, the way forward on the right */\n'
     '#ag .ag-e.e1{justify-self:stretch}#ag .ag-e.e1 .go{font-size:17px;gap:9px}#ag .ag-e.e1 .go.ri{width:auto;flex:0 0 auto;padding:0 19px 0 15px}'
     '#ag .ag-e.e1 .go.sign{flex:1 1 auto;justify-content:center;padding:0 18px 0 22px}</style>\n</head>'),
])

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
