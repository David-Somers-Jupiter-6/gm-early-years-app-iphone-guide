"""Version 5 archive (18 Dec 2026). David: "Typically, I do not want to update older versions. I just want to save them as
they are static. So yes, please create version 5, which is 5.63."

Makes the folder v5/ = the live guide 5.63 (releases/GM_Early_Years_App_iPhone_v5.63.html) saved as it is, at
https://david-somers-jupiter-6.github.io/gm-early-years-app-iphone-guide/v5/ , like v4/ (4.16). It is never changed again.
 - v5/index.html: 5.63 word for word, with only:
   * the install clips' links pointed at v5's own copy of the videos ("../clips/" -> "clips/"), so later recordings in
     the main clips folder never change it;
   * a small notice at the top: "Earlier version of this guide (5.63) · Open the current guide", closed with its cross
     (stays closed for that visit). It floats over the page, so nothing on the pages moves.
 - v5/clips/: the 21 videos and pictures 5.63 uses (about 18 MB).
 - v5/manifest.webmanifest and v5/icons/: so it can be added to a Home Screen on its own (named "EY Guide 5.63").
   No offline copy (no sw.js in v5/): it needs a signal, like v4.
The publishing workflow copies v5/ (deploy-pages.yml). Git tag design-v5 marks the commit that adds it.
usage: python3 scripts/make_v5_archive.py"""
import json, re, shutil
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'releases' / 'GM_Early_Years_App_iPhone_v5.63.html'
OUT = ROOT / 'v5'
assert not OUT.exists(), 'v5/ already exists: it is never changed'
s = SRC.read_text(encoding='utf-8')
assert s == (ROOT / 'index.html').read_text(encoding='utf-8'), 'the live guide is no longer 5.63'

k = s.count('"../clips/'); assert k == 8, k
s = s.replace('"../clips/', '"clips/')

NOTE = """
<!-- Version 5 archive (18 Dec 2026): this copy of 5.63 is kept as it was. The note floats over the page; nothing moves. -->
<style>
#v5-note{position:fixed;z-index:2147483000;left:50%;top:calc(env(safe-area-inset-top,0px) + 8px);transform:translateX(-50%);
 width:min(calc(100% - 20px),430px);box-sizing:border-box;display:flex;align-items:center;gap:6px;padding:4px 4px 4px 14px;
 border-radius:14px;background:rgba(15,42,61,.94);color:#fff;font:600 15px/1.3 'Source Sans 3',-apple-system,sans-serif;
 box-shadow:0 6px 20px rgba(0,0,0,.25);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)}
#v5-note span{flex:1;min-width:0}
#v5-note a{color:#FFD45C;text-decoration:underline;text-underline-offset:2px;display:inline-block;padding:2px 0}
#v5-note button{flex:none;width:44px;height:44px;border:0;border-radius:10px;background:transparent;color:#fff;font:400 26px/1 sans-serif;cursor:pointer}
#v5-note button:focus-visible{outline:3px solid #FFD45C}
html.v5-closed #v5-note{display:none}
</style>
<div id="v5-note" role="note"><span>Earlier version of this guide (5.63). <a href="../">Open the current guide</a></span><button type="button" aria-label="Close this note">×</button></div>
<script>(function(){ var R=document.documentElement; try{ if(sessionStorage.getItem('gmey-v5-note')) R.classList.add('v5-closed'); }catch(e){}
 document.querySelector('#v5-note button').addEventListener('click',function(){ R.classList.add('v5-closed'); try{ sessionStorage.setItem('gmey-v5-note','1'); }catch(e){} }); })();</script>
"""
assert s.count('</body>') == 1
s = s.replace('</body>', NOTE + '</body>')

OUT.mkdir()
(OUT / 'index.html').write_text(s, encoding='utf-8')
(OUT / 'clips').mkdir()
names = sorted(set(re.findall(r'clips/(g-[\w-]+\.(?:mp4|jpg))', s)) - {'g-sign2-N.mp4'})
for n in names: shutil.copy2(ROOT / 'clips' / n, OUT / 'clips' / n)
shutil.copytree(ROOT / 'icons', OUT / 'icons')
m = json.loads((ROOT / 'manifest.webmanifest').read_text(encoding='utf-8'))
m['name'] += ' (version 5.63)'; m['short_name'] = 'EY Guide 5.63'
(OUT / 'manifest.webmanifest').write_text(json.dumps(m, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print('v5/ written:', len(names), 'clips', sum(f.stat().st_size for f in OUT.rglob('*') if f.is_file()) // 1024, 'KB')
