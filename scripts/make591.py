"""5.91 (mock-up, from 5.90): Help me sign in, a professional finish. David, 14 Dec 2026: "Does this look professional when
compared with professional web apps?" From the review:
 - Stage 1 had four kinds of emphasis at once (green fill, green edge, the yellow Start here label and a yellow ring round
   it). Now it is the guide's own Start here card, as on Troubleshooting and Support Contacts; the keyboard ring shows only
   when a keyboard is used (html.kb), soft, in the card's own colour.
 - The small coloured bars read as progress already made (five full green bars look like "5 of 5 done"). They are gone;
   the counts are in the words: "5 quick checks ..." and "6 short steps. Watch each one, then do the same."
 - The short joining line between the cards looked like a stray mark; gone (the numbers 1 and 2 give the order).
 - The help line sat in a box that looked like a button but did nothing. It is plain words now.
Only #sig-doc changes (its words and its road styles). Writes preview/mockup-5.91.html and releases/…v5.91.html.
usage: python3 scripts/make591.py releases/GM_Early_Years_App_iPhone_v5.90.html"""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
HERE = ROOT / 'scripts' / 'present591'
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.91', '5.90'
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:100], s.count(a)); s = s.replace(a, b)
def get(i):
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); return json.loads(s[a:s.index('</script>', a)])
def put(i, h):
    global s
    t = f'<script type="application/json" id="{i}">'; a = s.index(t) + len(t); b = s.index('</script>', a)
    s = s[:a] + json.dumps(h, ensure_ascii=False).replace('</', '<\\/') + s[b:]

rep('Version ' + OLD, 'Version ' + V, 2)
k = s.count('?v=' + OLD); assert k > 20, k; s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
for d_id in ('wel-doc', 'tsh-doc', 'sup-doc', 'nhs-doc', 'chk-doc', 'gmd-doc', 'hvt-doc', 'sig-doc'):
    d = get(d_id); assert d.count(f' · {OLD} · ') == 1, d_id
    d = d.replace(f' · {OLD} · ', f' · {V} · ')
    d = re.sub(r"(VERSION\s*=\s*)'" + re.escape(OLD) + "'", lambda m: m.group(1) + f"'{V}'", d); put(d_id, d)

d = get('sig-doc')
a = d.index('var W_='); b = d.index('\n', a); assert d[b - 1] == ';'
d = d[:a] + 'var W_=' + json.dumps(json.loads((HERE / 'words-signin.json').read_text(encoding='utf-8')), ensure_ascii=False) + ';' + d[b:]
a = d.index('<style>\n/* ===== 5.90: Help me sign in is a presentation screen'); b = d.index('</style>', a)
d = d[:a] + '<style>\n' + (HERE / 'road.css').read_text(encoding='utf-8') + d[b:]
# the keyboard ring shows only after a key is pressed (Tab, arrows, Enter, Space)
b = d.index('</style>', a) + 8
d = d[:b] + "\n<script>addEventListener('keydown',function(e){ if(/^(Tab|Arrow|Enter| )/.test(e.key)) document.documentElement.classList.add('kb'); },true);</script>" + d[b:]
assert d.count('5.91 (professional finish)') == 1 and 'Watch each one' in d
put('sig-doc', d)

m = re.search(r'<li><div class="li cmp rv5"><span class="rv5-v">5\.90</span>', s); assert m
s = s[:m.start()] + (f'<li><div class="li cmp rv5"><span class="rv5-v">{V}</span><span class="tx"><span class="de rv5-d">14 Dec 2026</span>'
    '<span class="rv5-p">Mock-up: Help me sign in, a cleaner finish. One emphasis on Stage 1, no small bars or joining line, '
    'the step count in the words, and the help line as plain words</span></span></div></li>') + s[m.start():]
for o in (f'releases/GM_Early_Years_App_iPhone_v{V}.html', f'preview/mockup-{V}.html'):
    (ROOT / o).write_text(s, encoding='utf-8')
print('written', V, f'{len(s)/1e6:.2f} MB')
