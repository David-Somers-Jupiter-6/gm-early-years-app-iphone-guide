"""5.29 (trial), from mock-up 5.27. David, 10 Dec 2026: "Implement 27 in the trial."

 The trial gets the 5.27 step pages exactly as they are (layout b of make526.py):
   - the video on the left, with Play and the time just above it;
   - every task on the right, numbered 1, 2, 3 going down, with all its words and any tip;
   - the "Full screen" button in the right-hand corner just below the title box, off the video;
   - at the end, "Now do it on your phone" on the video and in the hint above Back and Next.
 How to sign in keeps the 5.26 changes (bigger icons, 17 px list, Full screen badge), which 5.27 already has.
 Only the version number changes, plus a revision row for 5.29 and one for 5.26 (the trial before it).
usage: python3 scripts/make529.py releases/GM_Early_Years_App_iPhone_v5.27.html"""
import sys
s = open(sys.argv[1], encoding='utf-8').read()
V, OLD = '5.29', '5.27'


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)


ROW = lambda v, d, p: (f'<li><div class="li cmp rv5"><span class="rv5-v">{v}</span><span class="tx"><span class="de rv5-d">{d}</span>'
                       f'<span class="rv5-p">{p}</span></span></div></li>')
old_row = ROW(OLD, '10 Dec 2026', 'Mock-up: step pages with the video on the left')
assert s.count(old_row) == 1
n_old = s.count(OLD)

rep('Version ' + OLD, 'Version ' + V, 2)              # page description and cover
k = s.count('?v=' + OLD); assert k > 20, k          # videos, pictures and the films' data
s = s.replace('?v=' + OLD, '?v=' + V)
rep(OLD + ' (iPhone edition)', V + ' (iPhone edition)')
rep(old_row, ROW(V, '10 Dec 2026', 'Step pages: the video on the left and every task on the right, with a Full screen button (from mock-up 5.27)')
    + old_row
    + ROW('5.26', '10 Dec 2026', 'Step pages: every task on the left and a small video on the right; bigger icons on How to sign in'))
assert s.count(OLD) == 2, s.count(OLD)              # only the 5.27 revision row and the words "from mock-up 5.27" are left
assert n_old == 2 + k + 1 + 1, (n_old, k)           # every 5.27 was one of the marks above
for o in ('releases/GM_Early_Years_App_iPhone_v5.29.html', 'preview/index.html'):
    open(o, 'w', encoding='utf-8').write(s)
print('written', V, 'from', OLD)
