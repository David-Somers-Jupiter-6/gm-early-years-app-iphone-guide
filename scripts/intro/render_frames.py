from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':418,'height':904},device_scale_factor=2)
    pg.goto('file:///home/claude/intro/card.html'); pg.wait_for_timeout(600)
    os.makedirs('/home/claude/intro/f',exist_ok=True)
    N=210
    for n in range(N):
        pg.evaluate(f"setT({n/30:.4f})"); pg.screenshot(path=f'/home/claude/intro/f/{n:04d}.jpg',type='jpeg',quality=93)
    pg.evaluate("setT(10,true)"); pg.screenshot(path='/home/claude/intro/poster.jpg',type='jpeg',quality=86)
    b.close()
print('frames done')
