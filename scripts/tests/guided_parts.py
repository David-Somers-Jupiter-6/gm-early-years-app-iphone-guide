import asyncio, json, random, re
from playwright.async_api import async_playwright
random.seed(4)
html=open('/home/claude/gm-early-years-app-iphone-guide/preview/index.html').read()
CUES=json.loads(re.search(r'var CUES=(\{.*?\}), still=',html,re.S).group(1))
PAGES={'step-2':'g-sign-1','step-3':'g-sign-2','step-5':'g-sign-3','step-7':'g-sign-4','step-8':'g-sign-5','step-10':'g-sign-6','step-12':'g-sign-7','step-15':'g-sign-8',
       'inst-1':'g-inst-1','inst-3':'g-inst-2','inst-4':'g-inst-3','inst-6':'g-inst-4'}
ST="(pid)=>{const s=document.getElementById(pid),v=s.querySelector('video');return {t:v.currentTime,p:v.paused,cap:s.querySelector('.gp-txt').textContent,ov:s.querySelector('.gp-ov').classList.contains('show'),dots:[...s.querySelectorAll('.gp-dot')].map(d=>d.className.replace('gp-dot','').trim()||'-').join(',')}}"
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':414,'height':715}); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
    bad=[]; n=0
    for pid,g in PAGES.items():
      c=CUES[g]; cues=c['cues']; L=c['lines']
      await pg.goto(f'http://127.0.0.1:8766/preview/#{pid}'); await pg.wait_for_timeout(700)
      order=list(range(len(L)))+random.sample(range(len(L)),len(L))
      for i in order:
        seg=[q for q in cues if q[2]==i][0]; a,e=seg[0],seg[1]; last=seg is cues[-1]
        await pg.click(f'#{pid} .gp-dot[data-i="{i}"]'); await pg.wait_for_timeout(200)
        s0=await pg.evaluate(ST,pid)
        if s0['cap']!=L[i] or abs(s0['t']-a)>0.15: bad.append((pid,i,'start',s0))
        await pg.wait_for_timeout(int((e-a)*1000)+900)
        s1=await pg.evaluate(ST,pid); n+=1
        ok = s1['p'] and a<=s1['t']<=e+0.05 and (s1['cap']==L[i]) and (s1['ov']==last)
        if not ok: bad.append((pid,i,'end',round(a,2),round(e,2),s1))
      # rapid taps: 3 numbers 150 ms apart, the last one must play properly
      seq=random.sample(range(len(L)),min(3,len(L)))
      for i in seq: await pg.click(f'#{pid} .gp-dot[data-i="{i}"]'); await pg.wait_for_timeout(150)
      i=seq[-1]; seg=[q for q in cues if q[2]==i][0]; last=seg is cues[-1]
      await pg.wait_for_timeout(int((seg[1]-seg[0])*1000)+1100)
      s2=await pg.evaluate(ST,pid)
      if not (s2['p'] and seg[0]<=s2['t']<=seg[1]+0.05 and s2['cap']==L[i] and s2['ov']==last): bad.append((pid,'rapid',seq,s2))
      # Play after a part carries on
      await pg.click(f'#{pid} .gp-dot[data-i="0"]'); await pg.wait_for_timeout(300); await pg.click(f'#{pid} .gp-pause'); await pg.wait_for_timeout(500)
      s3=await pg.evaluate(ST,pid)
      if s3['ov'] : bad.append((pid,'play-after',s3))
      print(pid,'done',flush=True)
    print('checked',n,'parts; problems:',len(bad)); [print(x) for x in bad[:20]]; print('errors',errs); await b.close()
asyncio.run(main())
