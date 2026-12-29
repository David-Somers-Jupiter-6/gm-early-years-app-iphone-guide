#!/usr/bin/env python3
"""The words inside the presentations, for Search (6.62, review point A1).

Search used to read the fixed pages only, so nothing said inside a presentation could be found ("trust" found
nothing) and it offered old pages that the Professional look never shows. entries(html) reads the words out of the
guide's own doc blocks and returns one search entry for each page that opens a presentation:
{id, title, sec, text}. `id` is the guide page (its presentation opens when the page does), `sec` is the name used
in Contents. make662.py puts the list in the Search script as PRESW; Search uses it in every look but Classic.
A build that changes a presentation's words must run this again (make662's step "A1").
usage (to read the list): python3 scripts/search_words.py releases/GM_Early_Years_App_iPhone_vX.XX.html"""
import json, re, sys
PAT = r'<script type="application/json" id="%s">(.*?)</script>'
STR = r"'((?:[^'\\]|\\.)*)'"
def doc(html, i):
    m = re.search(PAT % i, html, re.S); assert m, i; return json.loads(m.group(1))
def clean(s):
    s = s.replace("\\'", "'").replace('\\n', ' ')
    s = re.sub(r'\{[a-z]+\}', '', s)                       # {pause} {back} signs in the Welcome
    s = re.sub(r'\[\[([^\]]+)\]\]\s*', lambda m: m.group(1) + (' ' if m.group(1)[-1] in '.?!:' else '. '), s)   # 7.02: [[the fact]] the rest
    s = s.replace('[', '').replace(']', '')                # [highlighted words]
    return re.sub(r'\s+', ' ', s).strip()
def sentence(s):
    s = clean(s); return s if not s or s[-1] in '.!?:…' else s + '.'
def uniq(a):
    seen, out = set(), []
    for x in a:
        if x and x not in seen: seen.add(x); out.append(x)
    return out
def parts_js(d):
    """the PARTS array of a step guide or of Before you sign in, one piece of JavaScript text per part"""
    i = d.index('var PARTS=['); j = d.index('\n];', i); body = d[i:j]
    cuts = [m.start() for m in re.finditer(r"\n \{title:'", body)] + [len(body)]
    return [body[cuts[k]:cuts[k + 1]] for k in range(len(cuts) - 1)]
def js_part(p):
    """(title, words) of one part: instructions, tips, the screen reached, questions and replies; not the answer buttons"""
    title = clean(re.search(r"title:" + STR, p).group(1))
    a = min(x for x in (p.find('pts:['), p.find('tasks:['), len(p)) if x >= 0)
    body = re.sub(r"\bo:\[.*?\]", '', p[a:], flags=re.S)                 # o:[…] = the answers to tap
    out = [sentence(v) for k, v in re.findall(r"\b(t|n|q|p|h)\s*:\s*" + STR, body)]
    out += [sentence(v) for v in re.findall(r"\['link','[^']*',GUIDE\+'#[\w-]+'," + STR + r"\]", body)]   # 6.63: the line under a choice
    return title, ' '.join(uniq(out))
SKIPK = ('c', 'rgb', 'acc', 'ic', 'ri', 'go', 'a', 'q', 'href', 'bg', 'ids', 'tags', 'tk', 'bar', 'carry', 'rec', 'k', 'n', 'start', 'whoI')
KEEP = ('title', 'sub', 'lead', 'help', 't', 'd', 'ok', 'warn', 'issue', 'who', 'whoD', 'todo', 'steps', 'done')
def walk(o, out):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in SKIPK: continue
            if isinstance(v, str):
                if k in KEEP: out.append(sentence(v))
            else: walk(v, out)
    elif isinstance(o, list):
        for v in o:
            if isinstance(v, list) and len(v) == 2 and all(isinstance(x, str) for x in v): out.append(sentence(v[1]))   # ["icon", "words"]
            elif isinstance(v, str): out.append(sentence(v))
            else: walk(v, out)
def words_json(d):
    m = re.search(r'var W_\s*=\s*', d); o, _ = json.JSONDecoder().raw_decode(d[m.end():]); return o
def ts_words(d):
    """from 6.78: How to sign in's troubleshooter questions (TSQ): per step, the question, the line that leads, and each
    choice with the line under it"""
    i = d.index('var TSQ=['); j = d.index('\n];', i); body = d[i:j]
    cuts = [m.start() for m in re.finditer(r"\n \{q:'", body)] + [len(body)]; out = []
    for k in range(len(cuts) - 1):
        e = body[cuts[k]:cuts[k + 1]]
        w = [sentence(re.search(r"q:" + STR, e).group(1)), sentence(re.search(r"\bp:" + STR, e).group(1))]
        for a, b in re.findall(r"\[" + STR + r"," + STR + r",'[\w-]+'\]", e): w += [sentence(a), sentence(b)]
        out.append(' '.join(uniq(w)))
    return out
def steps(html, did):
    out = []; d = doc(html, did); ts = ts_words(d) if 'var TSQ=[' in d else None
    for k, p in enumerate(parts_js(d)):
        if ts: p = p[:p.index('qs:[')]          # the old questions are no longer shown: the troubleshooter's are
        t, w = js_part(p); out.append('Step %d: %s. %s' % (k + 1, t, w + (' ' + ts[k] if ts else '')))
    return ' '.join(out)
def team_words(html):
    d = doc(html, 'hvt-doc'); a = d.index('var W_={'); b = d.index('var ICONS=', a); w = d[a:b]
    out = [sentence(x) for x in re.findall(r"\['[a-z]+'," + STR + r"\]", w)]                      # the two opening points
    m = re.search(r"can:\{h:" + STR + r",items:\[(.*?)\]\}", w, re.S)
    out.append(clean(m.group(1)) + ' ' + '; '.join(clean(x) for x in re.findall(STR, m.group(2))) + '.')
    m = re.search(r'var TEAMS=', d); T, _ = json.JSONDecoder().raw_decode(d[m.end():])
    for area, A in T.items():
        out.append('%s: %s' % (area, sentence(A.get('hint', ''))))
        for t in A['teams']:
            out.append('%s, %s, %s.' % (t['h'], t['addr'], ' or '.join(x[1] for x in t['tel'])))
    return ' '.join(uniq(out))
def entries(html):
    E = [dict(id='s3', title='How to sign in', sec='How to sign in', text=steps(html, 'hsi-doc')),
         dict(id='step-a', title='Check your NHS login', sec='Troubleshooting', text=steps(html, 'cnl-doc')),
         dict(id='inst', title='How to install the App', sec='Troubleshooting', text=steps(html, 'ins-doc'))]
    out = []
    for p in parts_js(doc(html, 'bys-doc')):
        t, w = js_part(p); out.append('%s. %s' % (t, w))
    E.append(dict(id='bys', title='Before you sign in', sec='Troubleshooting', text=' '.join(out)))
    W = words_json(doc(html, 'wel-doc')); intro, how = [], []
    for part in W['parts']:
        o = []; walk(part, o); (how if part['title'] == 'Using this guide' else intro).extend(o)
    L = W.get('lead')                                      # 7.02: the Professional look's own words for the Welcome and A handy tip
    if L: intro.extend(sentence(x[1]) for x in L['pts'] + [L['line']] + L['tip'])
    E.append(dict(id='intro', title='Welcome', sec='Start here', text=' '.join(uniq(intro))))
    E.append(dict(id='how', title='Using this guide', sec='Start here', text=' '.join(uniq(how))))
    tw = team_words(html)
    E.append(dict(id='hv', title='Your Health Visiting team', sec='Start here', text=tw))
    E.append(dict(id='s5-hv', title='Your Health Visiting team', sec='Support Contacts', text=tw))
    for did, page, sec in (('sig-doc', 'signin', 'Troubleshooting'), ('sup-doc', 's5', 'Support Contacts'), ('gmd-doc', 's5-gmdp', 'Support Contacts'), ('nls-doc', 's5-2', 'Support Contacts')):
        W = words_json(doc(html, did)); o = []; walk(W, o)
        E.append(dict(id=page, title=clean(W['title']), sec=sec, text=' '.join(uniq(o[1:]))))
    for e in E: assert e['text'] and '<' not in e['text'] and 'undefined' not in e['text'], e['id']
    return E
if __name__ == '__main__':
    for e in entries(open(sys.argv[1], encoding='utf-8').read()):
        print('## %s | %s | %s | %d\n%s\n' % (e['id'], e['title'], e['sec'], len(e['text']), e['text'] if '-v' in sys.argv else e['text'][:600]))
