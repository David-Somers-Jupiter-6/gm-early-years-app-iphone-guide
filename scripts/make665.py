#!/usr/bin/env python3
"""6.65 mock-up (from mock-up 6.63, the design David chose on 21 Dec 2026). Step one of his idea: the screen alone.

After the Welcome and Using this guide (and A handy tip), the Welcome presentation (`#wel-doc`) ends on a simple
**How can we help?** screen, so the carer chooses where to go:
  1. Show me how to sign in (marked Start here)  -> How to sign in (`#s3`)
  2. Something went wrong                        -> Troubleshooting (`#s4`)
  3. Find my Health Visiting team                -> Your Health Visiting team (`#s5-hv`)
  and a smaller row, Search this guide           -> Search (`#search`)
It is an `ask` part (the design the Welcome had in 5.61-5.85): `opts` with `go`; an option with `sm:1` is the small
row (`.hc.sm`, no line under its name). Next on it = the card marked Start here. The guide's Welcome script lets the
four pages through, and coming back to the Welcome from one of them opens it at the question.
Not changed (that is step two, once the words are agreed): where Back, Done and Contents lead, and Contents itself.
Search reads the Welcome's words again.
Writes preview/mockup-6.65.html and releases/GM_Early_Years_App_iPhone_v6.65.html. Trial (6.62) and live (6.22) untouched.
usage: python3 scripts/make665.py releases/GM_Early_Years_App_iPhone_v6.63.html"""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from search_words import entries
OLD, V = '6.63', '6.65'
src = open(sys.argv[1], encoding='utf-8').read()
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:70], s.count(a)); return s.replace(a, b)
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'
def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))
def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)

ASK = {"tk": "Part 4", "title": "How can we help?", "sub": "Tap what you need", "bar": "Part 4 of 4", "ask": True, "pts": [],
       "rec": "Start here", "acc": ["#36C891", "54,200,145"], "bg": 1, "ri": "help",
       "opts": [{"go": "s3", "ic": "signin", "c": "#36C891", "t": "Show me how to sign in", "d": "Step by step, with videos."},
                {"go": "s4", "ic": "wrong", "c": "#FFB547", "t": "Something went wrong", "d": "Find your problem and who can fix it."},
                {"go": "s5-hv", "ic": "people", "c": "#4FA6F2", "t": "Find my Health Visiting team", "d": "The team that set up your account."},
                {"go": "search", "ic": "search", "c": "#A68CF6", "t": "Search this guide", "d": "Type or say a word.", "sm": 1}]}
CSS = r'''<style>/* 6.65 mock-up: How can we help? - the small Search row under the three choices */
.hc.sm{min-height:52px;padding:6px 14px 6px 12px;margin-top:4px}
.hc.sm .hc-i{width:36px;height:36px}
.hc.sm .hc-i svg{width:20px;height:20px}
.hc.sm .hc-t b{font-size:17px}
.hc.sm .hc-t small{display:none}
.ask.tight2 .hc.sm{min-height:46px;padding:4px 12px 4px 10px;margin-top:2px}
.ask.tight2 .hc.sm .hc-i{width:32px;height:32px}
</style>'''
d = get(src, 'wel-doc')
m = re.search(r'var W_\s*=\s*', d); W, n = json.JSONDecoder().raw_decode(d[m.end():])
assert [p['title'] for p in W['parts']] == ['Welcome', 'Using this guide', 'A handy tip'], W['parts']
for k, p in enumerate(W['parts']):
    assert p['bar'] == 'Part %d of 3' % (k + 1); p['bar'] = 'Part %d of 4' % (k + 1)      # the bar has four parts now
W['parts'].append(ASK)
d = d[:m.end()] + json.dumps(W, ensure_ascii=False) + d[m.end() + n:]
d = rep(d, "return '<button type=\"button\" class=\"hc'+(i===0&&P.rec?' rec':'')+'\" data-go=\"'+o.go+'\"",
        "return '<button type=\"button\" class=\"hc'+(i===0&&P.rec?' rec':'')+(o.sm?' sm':'')+'\" data-go=\"'+o.go+'\"")   # 6.65: the small row
d = rep(d, '</head>', CSS + '</head>')
assert 'How can we help?' in re.search(r'var HEADS=\[(.*?)\];', d, re.S).group(1)      # already one of the headings: sizes do not change
out = put(src, 'wel-doc', d)

# the guide's Welcome script: let the four pages through; coming back from one opens the Welcome at the question
out = rep(out, "if(m.act==='go'&&/^(bys|s4|s5)$/.test(m.id||'')){ location.hash='#'+m.id; return; }",
          "if(m.act==='go'&&/^(bys|s3|s4|s5|s5-hv|search)$/.test(m.id||'')){ location.hash='#'+m.id; return; }   /* 6.65 */")
out = rep(out, "var BACK=/^(bys|s4|s5|hv|s5-hv)$/;", "var BACK=/^(bys|s3|s4|s5|hv|s5-hv|search)$/;   /* 6.65 */")

m = re.search(r'var PRESW=(\[.*?\]);\n', out, re.S); assert m
PRESW = entries(out)
out = out[:m.start(1)] + json.dumps(PRESW, ensure_ascii=False).replace('</', '<\\/') + out[m.end(1):]

a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">6.63</span>')
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">21 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from 6·63): after the Welcome, a “How can we help?” screen: Show me how to sign in, '
       'Something went wrong, Find my Health Visiting team, and Search</span></span></div></li>')
out = out[:a] + ROW + out[a:]
# the 6.63 row stays 6.63; every other version string becomes 6.65
keep = '<span class="rv5-v">6.63</span>'; assert out.count(keep) == 1
out = out.replace(keep, '<span class="rv5-v">6·63</span>')
n = out.count(OLD); out = out.replace(OLD, V).replace('@@V@@', V).replace('6·63', OLD)
for o in ('preview/mockup-%s.html' % V, 'releases/GM_Early_Years_App_iPhone_v%s.html' % V):
    open(o, 'w', encoding='utf-8').write(out)
print('written', V, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB', len(PRESW), 'search entries')
