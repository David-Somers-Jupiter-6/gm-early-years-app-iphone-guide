#!/usr/bin/env python3
"""6.99 mock-up (from mock-up 6.96). David, 28 Dec 2026, on How to sign in: "the text needs to go first, and then the video
needs to follow to show what the text was explaining ... for the first page, I think that's not bad. It does seem to wait.
I don't know whether the timing could be checked ... I don't want a huge pause ... for the second one, where NHS login starts,
basically the text is at the same time as the video. So that would be wrong."

`#hsi-doc` only (How to sign in, and the troubleshooter that plays the same steps).

1. Every step is instruction first, then the video (6.95 did step 1 only): all seven carry `tf:1`.
2. The pauses are cut to what the eye needs. For each instruction:
   - a task's `s` is now the second of video where its part starts: 0.1 s before the first thing moves (the gold box), not
     the 0.3 to 0.6 s of still picture each part began with;
   - a task's `e` is where its part stops: just after its last change (0.2 to 0.6 s), not at the next instruction's old start;
   - the beat between the highlight and the video is 0.5 s (was 0.8 s), but the video never starts before the line can have
     been read (`READ7` = 0.3 s a word), nor before a tip under the line can have been read.
   Every part's last picture and the next part's first picture were compared frame against frame: they are the same
   (the numbers are in the build's notes), so going from one to the other is never seen.
3. While an instruction is typed the video goes to the picture its next part starts from, so that it starts at once when
   the words are done (before, it looked for its place at the moment it was meant to start).
4. The step's first picture stays over the video until the video is really moving (it was taken off after 0.7 s).
5. Step 1's last part stops 0.9 s after the sign-in page has opened (it ran on for 2.6 s of still picture).

Steps 2 to 7 keep their natural ends. Writes preview/mockup-6.99.html only. The trial (6.92) and live (6.22) are untouched.
6.97 (the call button, built but not published) is not in this build; 6.98 was pictures only.
usage: python3 scripts/make699.py preview/mockup-6.96.html"""
import json, re, sys

V, OLD = '6.99', '6.96'
out = open(sys.argv[1], encoding='utf-8').read()
PAT = r'(<script type="application/json" id="%s">)(.*?)(</script>)'


def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:100], s.count(a)); return s.replace(a, b)


def get(s, i):
    m = re.search(PAT % i, s, re.S); assert m, i; return json.loads(m.group(2))


def put(s, i, d):
    return re.sub(PAT % i, lambda m: m.group(1) + json.dumps(d).replace('</', '<\\/') + m.group(3), s, count=1, flags=re.S)


d = get(out, 'hsi-doc')

# ---- 1. every step: instruction first. s = where its part of the video starts, e = where it stops
#         (measured on the clips: scripts/check_text_first_699.py --clips compares the pictures at every join)
d = rep(d, """vid:'g-sign2-1', total:16.0, tf:1,   /* 6.96: instruction first, then the video */
  tasks:[{s:0,   e:4.0, t:'Open the [Messages] app.'},
         {s:5.0, e:7.8, t:'Find the [GM Early Years] text.'},
         {s:10.0,t:'Tap the [link] to open the sign-in page.',""",
        """vid:'g-sign2-1', total:16.0, tf:1,   /* 6.99: instruction first, then the video, on every step */
  tasks:[{s:0.5, e:3.45,t:'Open the [Messages] app.'},
         {s:5.18,e:7.5, t:'Find the [GM Early Years] text.'},
         {s:9.98,e:14.3,t:'Tap the [link] to open the sign-in page.',""")
d = rep(d, """vid:'g-sign2-2', total:8.5,
  tasks:[{s:0,  t:'On the sign-in page, tap [Continue to NHS login].'},
         {s:4.2,t:'Tap [Accept all cookies], or choose your own.',""",
        """vid:'g-sign2-2', total:8.5, tf:1,
  tasks:[{s:0.35,e:3.65,t:'On the sign-in page, tap [Continue to NHS login].'},
         {s:4.48,t:'Tap [Accept all cookies], or choose your own.',""")
d = rep(d, """vid:'g-sign2-3', total:17.6,
  tasks:[{s:0,   t:'Tap the [Email address] box, then type your email.'},
         {s:6.0, t:'Tap the [Password] box, then type your password.'},
         {s:11.6,t:'Tap [✓] above the keyboard, then tap [Continue].',""",
        """vid:'g-sign2-3', total:17.6, tf:1,
  tasks:[{s:0.28,e:6.05,t:'Tap the [Email address] box, then type your email.'},
         {s:6.25,e:11.6,t:'Tap the [Password] box, then type your password.'},
         {s:11.8,t:'Tap [✓] above the keyboard, then tap [Continue].',""")
d = rep(d, """vid:'g-sign2-4a', total:16.47,
  tasks:[{s:0,   t:'Wait for a [text] with your security code.'},
         {s:5.0, t:'Tap the [Security code] box, then tap the code shown above the keyboard.'},
         {s:11.2,t:'Tap [✓] above the keyboard, then tap [Continue].',""",
        """vid:'g-sign2-4a', total:16.47, tf:1,
  tasks:[{s:0.85,e:5.05,t:'Wait for a [text] with your security code.'},
         {s:5.28,e:11.2,t:'Tap the [Security code] box, then tap the code shown above the keyboard.'},
         {s:11.4,t:'Tap [✓] above the keyboard, then tap [Continue].',""")
d = rep(d, """vid:'g-sign2-4b', total:8.4,
  tasks:[{s:0,   t:'Tap [Yes, trust this device], then tap [Continue].',""",
        """vid:'g-sign2-4b', total:8.4, tf:1,
  tasks:[{s:0.48,t:'Tap [Yes, trust this device], then tap [Continue].',""")
d = rep(d, """vid:'g-sign2-5', total:23.6,
  tasks:[{s:0,   t:'Check the [phone number] is yours.'},
         {s:4.2, t:'Tap [Send Code].'},
         {s:8.6, t:'Tap the [code box], then tap the code shown above the keyboard.'},
         {s:18.2,t:'Tap [Verify Code].',""",
        """vid:'g-sign2-5', total:23.6, tf:1,
  tasks:[{s:0.38,e:4.2, t:'Check the [phone number] is yours.'},
         {s:4.42,e:7.85,t:'Tap [Send Code].'},
         {s:8.55,e:18.2,t:'Tap the [code box], then tap the code shown above the keyboard.'},
         {s:18.42,t:'Tap [Verify Code].',""")
d = rep(d, """vid:'g-sign2-6', total:14.2,
  tasks:[{s:0,  t:'Wait for [two messages] to appear.'},
         {s:4.6,t:'Tap [OK] on the Information message.'},
         {s:8.2,t:'Tap [Close] on the Assessment Forms message.',""",
        """vid:'g-sign2-6', total:14.2, tf:1,
  tasks:[{s:0.28,e:4.65,t:'Wait for [two messages] to appear.'},
         {s:4.85,e:7.4, t:'Tap [OK] on the Information message.'},
         {s:8.45,t:'Tap [Close] on the Assessment Forms message.',""")
assert d.count(', tf:1,') == 7, d.count(', tf:1,')

# ---- 2. the wait before each part: a shorter beat, but never shorter than the reading
d = rep(d, "var BEAT7=.8, GAP7=.3;   // the beat after the words before the video; the breath after the video before the next words",
        "var BEAT7=.5, GAP7=.3, READ7=.3;   // 6.99: the beat after the highlight before the video (was .8); the breath after the video before the next words; the reading time of a word\n"
        "function wd7(q){ return String(q).replace(/[\\[\\]]/g,'').split(/\\s+/).filter(Boolean).length; }")
d = rep(d, "  var lead=i?GAP7:0, h=lead+tt+.25+.3*Math.max(0,X.T.marks-1)+.45+BEAT7, g={",
        "  var rd7=Math.max(tt+.25+.3*Math.max(0,X.T.marks-1)+.45+BEAT7,.15+READ7*wd7(s)+.25);   // typed, every highlight drawn, a beat; and never before the line can have been read\n"
        "  if(X.n&&X.na==null) rd7=Math.max(rd7,tt+.85+READ7*wd7(X.n)+.25);   // a tip under the line (it comes .45 s after the typing, over .4 s): time to read that too\n"
        "  var lead=i?GAP7:0, h=lead+rd7, g={")

# ---- 3. while the words are typed the video goes to the picture its part starts from (the same picture as where it stopped)
d = rep(d, "   if(V.paused&&!V._pend&&!V.seeking&&Math.abs(V.currentTime-s7.c0)>.3&&Math.abs(V.currentTime-s7.pe)>.3){ try{ V.currentTime=s7.c0; }catch(e){} }   // reached by Back, Next or Watch again: the picture this instruction starts from",
        "   if(V.paused&&!V._pend&&!V.seeking&&V.readyState>=1&&(V.currentTime>s7.c0+.04||V.currentTime<s7.c0-.25)){ try{ V.currentTime=s7.c0; }catch(e){} }   // 6.99: the picture this instruction's part starts from (the same picture as where the part before stopped), so the video can start at once; never left a little way into the part")

# ---- 4. the step's first picture stays over the video until the video is really moving (through the first wait)
d = rep(d, "(o===0||(o===O.vd&&(lt<VL||(lt<VL+.7&&(V7.seeking||V7.currentTime<.06||V7.currentTime>1.5)))));",
        "(o===0||(o===O.vd&&(lt<VL||(lt<VL+SG0.h1+.7&&(V7.seeking||V7.currentTime<SG0.c0+.06||V7.currentTime>SG0.c0+1.5)))));")
d = rep(d, "  var cov7=lv>=0?", "  var SG0=PARTS[P.p].sg?PARTS[P.p].sg[0]:{h1:0,c0:0};   /* 6.99: the first wait, and where the video starts */\n  var cov7=lv>=0?")

# ---- 5. a last part that stops before the video's own end: the video rests there (what is left is the same still picture)
d = rep(d, " if(!TS&&S.res[x.p][0]!=='ok'){ S.res[x.p]=S.res[x.p].map(function(){return 'ok'}); save(); }",
        " if(P7.sg&&!V.paused&&!V._pend&&!V.ended&&P7.sg[P7.sg.length-1].c1<P7.vt-.05){ try{ V.pause(); }catch(e){} }   /* 6.99 */\n"
        " if(!TS&&S.res[x.p][0]!=='ok'){ S.res[x.p]=S.res[x.p].map(function(){return 'ok'}); save(); }")

# ---- 6. for the checks
d = rep(d, "PRES.BEAT=BEAT7,", "PRES.BEAT=BEAT7,PRES.READ=READ7,PRES.GAP=GAP7,")
out = put(out, 'hsi-doc', d)

# ====================================================================== the version, and its row in the revision history
rows = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out); assert rows[0] == OLD, rows[:3]
out = re.sub(r'<span class="rv5-v">(\d+)\.(\d+)</span>', r'<span class="rv5-v">\1·\2</span>', out)
a = out.index('<li><div class="li cmp rv5"><span class="rv5-v">%s</span>' % OLD.replace('.', '·'))
ROW = ('<li><div class="li cmp rv5"><span class="rv5-v">@@V@@</span><span class="tx"><span class="de rv5-d">28 Dec 2026</span>'
       '<span class="rv5-p">Mock-up (from %s): How to sign in, every step: each instruction is typed first while the video waits, '
       'then the video plays that part. Never both at once. The pauses between the words and the video are shorter.</span></span></div></li>' % OLD.replace('.', '·'))
out = out[:a] + ROW + out[a:]
n = len(re.findall(r'(?<![\d.])6\.96(?!\d)', out)); assert n == out.count(OLD), (n, out.count(OLD))
out = out.replace(OLD, V).replace('@@V@@', V)
out = re.sub(r'<span class="rv5-v">(\d+)·(\d+)</span>', r'<span class="rv5-v">\1.\2</span>', out).replace(OLD.replace('.', '·'), OLD)
got = re.findall(r'<span class="rv5-v">(\d+\.\d+)</span>', out)[:3]; assert got == [V, OLD, '6.95'], got
o = 'preview/mockup-%s.html' % V
open(o, 'w', encoding='utf-8').write(out)
print('written', o, n, 'version strings', round(len(out.encode()) / 1e6, 2), 'MB')
