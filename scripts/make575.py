"""Mock-up 5.75: from mock-up 5.74. David, 13 Dec 2026, to "shortening 'The account holder' to 'Account holder' would let every
heading be a little larger": "Set as account holder".

 - Before you sign in, Part 1: the heading is ACCOUNT HOLDER (it was THE ACCOUNT HOLDER). As with the headings shortened in
   5.70, the full name stays where the part is listed (the progress line, the list of the five checks), and sentences such as
   "only the account holder can sign in" are unchanged.
 - THE ACCOUNT HOLDER was the widest heading, so it set the size of every heading. The widest is now WHAT'S HAPPENING?
   (Troubleshooting), so every heading in all nine presentations is about 7% larger: about 18.4 px on iPhones 375 px wide
   (was 17.2), 19.6 at 390, 21 at 414 and 23 at 440.
 - Every presentation's list of headings (HEADS) is updated in place.
 - Fix: the size is now worked out letter by letter, as headings are drawn, so WHAT'S HAPPENING? (now the widest) stays on one
   line. The designs with this fix are in scripts/present575 (present573 plus the fix; words unchanged).
Writes preview/mockup-5.75.html and releases/GM_Early_Years_App_iPhone_v5.75.html.
usage: python3 scripts/make575.py releases/GM_Early_Years_App_iPhone_v5.74.html"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.75', '5.74'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)


ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.74</span>.*?</li>', s).group(0)
rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '13 Dec 2026', 'Mock-up: Before you sign in Part 1 heading is Account holder, so every heading is a little larger') + old_row)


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


# the heading (letters and what a screen reader hears use P.h; lists and labels keep P.title)
change('bys-doc', [("{title:'The account holder', sub:", "{title:'The account holder', h:'Account holder', sub:")])

# every presentation's list of headings
for doc_id in ('wel-doc', 'tsh-doc', 'sup-doc', 'nhs-doc', 'chk-doc', 'gmd-doc', 'hvt-doc', 'bys-doc', 'hsi-doc'):
    change(doc_id, [('"The account holder"', '"Account holder"')])

# from 5.75: capSize measures each heading letter by letter, as it is drawn (each letter is its own box, so letter pairs
# such as "AT" do not tuck together and the drawn heading is a little wider than the word measured whole)
CAPFILL = ("function capFill(m,t){ m.textContent=''; t.split(' ').forEach(function(w,i){ if(i) m.appendChild(document.createTextNode(' '));"
           " var a=document.createElement('span'); a.style.display='inline-block'; w.split('').forEach(function(c){ var l=document.createElement('span');"
           " l.style.display='inline-block'; l.textContent=c; a.appendChild(l); }); m.appendChild(a); }); }\n")
for doc_id in ('wel-doc', 'tsh-doc', 'sup-doc', 'nhs-doc', 'chk-doc', 'gmd-doc', 'hvt-doc', 'bys-doc', 'hsi-doc'):
    change(doc_id, [('function capSize(room){', CAPFILL + 'function capSize(room){'),
                    ('HEADS.forEach(function(t){ m.textContent=t;', 'HEADS.forEach(function(t){ capFill(m,t);')])
# the same in the designs, for later builds (scripts/present575 = present573 with this fix)
import shutil
P5 = ROOT / 'scripts' / 'present575'
if P5.exists(): shutil.rmtree(P5)
shutil.copytree(ROOT / 'scripts' / 'present573', P5)
for name in ('choose.html', 'team.html'):
    f = P5 / name; x = f.read_text(encoding='utf-8')
    for a2, b2 in (('function capSize(room){', CAPFILL + 'function capSize(room){'), ('HEADS.forEach(function(t){ m.textContent=t;', 'HEADS.forEach(function(t){ capFill(m,t);')):
        assert x.count(a2) == 1, (name, a2); x = x.replace(a2, b2)
    f.write_text(x, encoding='utf-8')

# the heading list is still exactly what the presentations show (as make573 works it out)
heads = []
for words in ('welcome', 'troubleshooting', 'support', 'nhs', 'check', 'gmdp'):
    heads += [P['title'] for P in json.loads((ROOT / 'scripts' / 'present573' / f'words-{words}.json').read_text(encoding='utf-8'))['parts']]
heads += ['Who can help', 'Your area', 'Your team']
for doc_id in ('bys-doc', 'hsi-doc'):
    heads += [m.group(2) or m.group(1) for m in re.finditer(r"\{title:'([^']+)'(?:, h:'([^']+)')?,", get(doc_id))]
HEADS = json.dumps(list(dict.fromkeys(heads)), ensure_ascii=False)
for doc_id in ('wel-doc', 'tsh-doc', 'sup-doc', 'nhs-doc', 'chk-doc', 'gmd-doc', 'hvt-doc', 'bys-doc', 'hsi-doc'):
    assert get(doc_id).count('var HEADS=' + HEADS + ';') == 1, doc_id

for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, 'from', OLD, f'{len(s)/1e6:.2f} MB')
