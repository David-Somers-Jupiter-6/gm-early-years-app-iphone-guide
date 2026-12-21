"""Automatic accessibility check (axe-core, WCAG 2 A and AA rules) of the guide in the Professional look:
every fixed page that look shows, and the screens of every presentation (opening, a video step, a question,
an answer, the results). 6.62, review point C5: the accessibility statement says what this found.

usage: python3 scripts/check_accessibility.py URL AXE_JS [out.json] [--dark]
  URL     the guide, served over http with Range support, e.g. http://127.0.0.1:8765/preview/index.html
  AXE_JS  axe.min.js (npm install axe-core; it is not kept in this repository)
  --dark  the iPhone in Dark Mode
It is a first check only: an automatic tool finds some problems, not all, and it is Chromium, not Safari."""
import asyncio, json, sys
from playwright.async_api import async_playwright
URL, AXE = sys.argv[1], sys.argv[2]
OUT = next((a for a in sys.argv[3:] if not a.startswith('--')), None); DARK = '--dark' in sys.argv
RUN = """async()=>{ var r=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']},resultTypes:['violations']});
 return r.violations.map(v=>({id:v.id,impact:v.impact,help:v.help,n:v.nodes.length,ex:v.nodes.slice(0,3).map(x=>({t:x.target.join(' '),h:x.html.slice(0,140),s:(x.any[0]||x.all[0]||x.none[0]||{}).message||''}))})) }"""
CLASSIC_ONLY = 'step-c step-d step-e step-f step-g step-h step-h-tip inst-1 inst-3 inst-4 inst-6 inst-7-tip'.split()
# page -> (overlay, [ (name, script run inside the presentation) ])
STEPS = lambda n: ([('opening', 'PRES.go(0,0)'), ('step 1 video', 'PRES.go(2,PRES.VL+3)'), ('step 1 question', 'PRES.go(3,9)'),
                    ('step 1 answered yes', "PRES.go(3,9,'yes')"), ('step 1 answered no', "PRES.go(3,9,'no')"),
                    ('last step video', f'PRES.go({3*n-1},PRES.VL+2)'), ('results', 'PRES.go(PRES.B.length-1,3)')])
PRES = {'intro': ('wel', [('part 1', 'PRES.show(0)'), ('part 2', 'PRES.show(1)'), ('part 3', 'PRES.show(2)')]),
        'hv': ('hvt', [('points', "PRES.show('pts')"), ('area', "PRES.show('area')"), ('team', "PRES.show('team-Bury','Bury')"), ('card', "PRES.show('card','Bury',0)")]),
        'signin': ('sig', [('the two parts', 'PRES.show(0)')]),
        'bys': ('bys', [('opening', 'PRES.go(0,0)'), ('points', 'PRES.go(2,6)'), ('question', 'PRES.go(3,9)'), ('example', 'PRES.go(10,6)'), ('results', 'PRES.go(PRES.B.length-1,3)')]),
        's3': ('hsi', STEPS(7)), 'step-a': ('cnl', STEPS(6)), 'inst': ('ins', STEPS(4)),
        's5': ('sup', [('choices', 'PRES.show(0)')]),
        's5-gmdp': ('gmd', [('choices', 'PRES.show(0)'), ('an answer', "PRES.answer('signin')")]),
        's5-2': ('nls', [('links', 'PRES.show(0)')])}
async def main():
    res = []
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        c = await b.new_context(viewport={'width': 414, 'height': 715}, color_scheme='dark' if DARK else 'light')
        await c.add_init_script("try{if(!sessionStorage.getItem('__t')){sessionStorage.setItem('__t','1');localStorage.setItem('gmey-skin','pro')}}catch(e){}")
        pg = await c.new_page(); await pg.goto(URL + '#cover'); await pg.wait_for_timeout(1500)
        ids = await pg.evaluate("[...document.querySelectorAll('.stage>.screen')].map(s=>s.id)")
        await pg.add_script_tag(path=AXE)
        for i in ids:
            if i in CLASSIC_ONLY: continue
            await pg.evaluate("h=>{location.hash='#'+h}", i); await pg.wait_for_timeout(1500 if i in PRES else 500)
            if i not in PRES:
                res.append((i, 'page', await pg.evaluate(RUN))); continue
            ov, screens = PRES[i]
            el = await pg.query_selector(f'#{ov}-ov iframe'); f = await el.content_frame() if el else None
            if not f: res.append((i, 'NOT OPENED', [])); continue
            await f.wait_for_function("window.PRES", timeout=8000); await f.add_script_tag(path=AXE)
            for name, js in screens:
                try: await f.evaluate(js)
                except Exception as e: res.append((i, name + ' (could not be shown: ' + str(e)[:80] + ')', [])); continue
                await pg.wait_for_timeout(700); res.append((i, name, await f.evaluate(RUN)))
        await b.close()
    rules = {}
    for i, name, v in res:
        for x in v:
            r = rules.setdefault(x['id'], dict(impact=x['impact'], help=x['help'], n=0, where=[], ex=x['ex'])); r['n'] += x['n']; r['where'].append(f'{i} ({name})' if name != 'page' else i)
    print(f'{len(res)} screens checked ({"Dark Mode" if DARK else "light"}); {sum(1 for _, _, v in res if not v)} with nothing found')
    for k, r in sorted(rules.items(), key=lambda a: -a[1]['n']):
        print(f"\n{k} [{r['impact']}] {r['help']}: {r['n']} places on {len(r['where'])} screens"); print('   ' + ', '.join(r['where'][:14]) + (' …' if len(r['where']) > 14 else ''))
        for e in r['ex'][:2]: print('   e.g.', e['t'][:70], '|', e['h'][:110].replace('\n', ' '), '|', e['s'][:150])
    for i, name, v in res:
        if 'could not' in name or name == 'NOT OPENED': print('!!', i, name)
    if OUT: json.dump([dict(page=i, screen=n, found=v) for i, n, v in res], open(OUT, 'w'), indent=1)
asyncio.run(main())
