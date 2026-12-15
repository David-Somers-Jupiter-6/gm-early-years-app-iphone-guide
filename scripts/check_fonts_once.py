# From 6.05: every presentation gets the two fonts from the guide (they are kept once). Compares 6.04 and 6.05 screens.
# usage: python3 scripts/check_fonts_once.py http://127.0.0.1:PORT   (serves preview/mockup-6.04.html and mockup-6.05.html)
# open each presentation page in 6.04 and 6.05; check the frame has both fonts loaded, and the screen is the same
import asyncio, sys
from playwright.async_api import async_playwright
from PIL import Image, ImageChops
B=sys.argv[1]; res=[]
PAGES=['intro','hv','signin','bys','s3','s4','s5','s4-nhs','step-a','s5-gmdp','s5-2']
async def shot(b,ver,page,skin):
    c=await b.new_context(viewport={'width':390,'height':664},reduced_motion='reduce')
    await c.add_init_script("try{localStorage.setItem('gmey-skin','%s')}catch(e){}"%skin)
    pg=await c.new_page(); await pg.route('**/*google*/**',lambda r:r.abort())
    await pg.goto(f'{B}/preview/mockup-{ver}.html#{page}'); await pg.wait_for_timeout(2600)
    info=None
    for f in pg.frames:
        if f.url=='about:srcdoc':
            try:
                vis=await f.evaluate("!!(window.frameElement&&window.frameElement.offsetParent!==null)")
                n=await f.evaluate("[...document.styleSheets].reduce((a,s)=>{try{return a+[...s.cssRules].filter(r=>r.constructor.name==='CSSFontFaceRule').length}catch(e){return a}},0)")
                ok=await f.evaluate("document.fonts.ready.then(()=>[document.fonts.check('700 20px Montserrat'),document.fonts.check('17px \"Source Sans 3\"'),[...document.fonts].filter(x=>x.status==='loaded').map(x=>x.family)])")
                if vis: info=(n,ok)
            except Exception as e: pass
    await pg.screenshot(path=f'/tmp/ux/fc-{ver}-{page}-{skin or "dark"}.png'); await c.close(); return info
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for skin in ('','pro'):
            for page in PAGES:
                i4=await shot(b,'6.04',page,skin); i5=await shot(b,'6.05',page,skin)
                a=Image.open(f'/tmp/ux/fc-6.04-{page}-{skin or "dark"}.png').convert('RGB'); c=Image.open(f'/tmp/ux/fc-6.05-{page}-{skin or "dark"}.png').convert('RGB')
                diff=ImageChops.difference(a,c).getbbox()
                ok= i5 and i5[0]>=2 and i5[1][0] and i5[1][1]
                print(('PASS ' if ok else 'FAIL ')+f'{skin or "dark"} {page}: 6.05 font rules {i5 and i5[0]}, loaded {i5 and i5[1]}; 6.04 {i4 and i4[0]}; screens differ at {diff}')
                res.append(bool(ok))
        await b.close()
    print(f'{sum(res)}/{len(res)} pass')
asyncio.run(main())
