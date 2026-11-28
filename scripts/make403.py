"""Guide 4.03 (from 4.02) – David, 28 Nov: Open the App Store page text as numbered steps:
1. On your iPhone, find the App Store.  2. Tap the App Store.  (abc-steps list, as on Search for the App; Tap chip removed)
usage: python3 make403.py v4.02.html v4.03.html"""
import re, sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(x, y, n=1):
    global s
    assert s.count(x) == n, (x[:90], s.count(x)); s = s.replace(x, y)
rep('content="Version 4.02. A screen-by-screen', 'content="Version 4.03. A screen-by-screen')
rep('>4.02 (iPhone edition)<', '>4.03 (iPhone edition)<')
rep('<span class="cv-ver">Version 4.02</span>', '<span class="cv-ver">Version 4.03</span>')
old = re.search(r'<div class="rr"><span class="rv">3\.97</span>.*?</div>\n', s)
if old: s = s.replace(old.group(0), '')
rep('<div class="rr"><span class="rv">4.02</span>', '<div class="rr"><span class="rv">4.03</span><span class="rd">28 Nov 2026</span><p>Open the App Store: numbered steps</p></div>\n<div class="rr"><span class="rv">4.02</span>')
rep("return base()+n+'.mp4?v=4.02';", "return base()+n+'.mp4?v=4.03';")
rep('<p>On your iPhone, find the <strong>App Store</strong> and tap it.</p>\n<div class="tap"><span class="lbl">Tap</span><span class="chip">App Store</span></div>\n',
    '<ol class="abc-steps inst-steps"><li>On your iPhone, find the <strong>App Store</strong>.</li><li>Tap the <strong>App Store</strong>.</li></ol>\n')
open(dst, 'w', encoding='utf-8').write(s); print('written', dst, len(s))
