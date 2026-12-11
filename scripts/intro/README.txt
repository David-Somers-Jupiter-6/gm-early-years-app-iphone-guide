5.30: the 7-second "Before you start - You'll need" card at the start of the whole sign-in film.

1. card.html draws the card (the guide's own fonts and icons); setT(t) sets the moment, setT(10,true) is the still picture.
2. render_frames.py takes 210 frames (30 a second, 418 x 904 at 2x = 836 x 1808, the film's size) and the still.
3. Join it to the film:
   ffmpeg -framerate 30 -i f/%04d.jpg -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -r 30 intro.mp4
   ffmpeg -i intro.mp4 -i clips/g-sign2-all.mp4 -filter_complex "[0:v]setsar=1,fps=30[a];[1:v]setsar=1,fps=30[b];[a][b]concat=n=2:v=1:a=0[v]" \
          -map "[v]" -c:v libx264 -preset veryfast -crf 25 -profile:v high -pix_fmt yuv420p -movflags +faststart clips/g-sign2-all-intro.mp4
   The still is clips/g-sign2-all-intro.jpg.
The words in the amber line in full screen change at 0, 1.2, 2.8 and 4.4 seconds (see INTRO in make530.py).
The fan pictures on How to sign in (assets/fan-l.jpg, fan-c.jpg, fan-r.jpg) are frames at 6 s, 14 s and 103 s of clips/g-sign2-all.mp4.

5.32: the whole film is rebuilt as clips/g-sign2-all-v2.mp4 (3 min 11 s):
  card-who (21 s), card-nhs (13 s), card-details (12.5 s), card-link (9.5 s), card-need (7 s)   = Before you start, 63 s
  then for each step: card-step1..6 (4 s) + clips/g-sign2-1..6.mp4
  make_cards.py writes card-nhs/details/link/step1-6.html; card-who.html and card-need.html are hand-written.
  Frames: as render_frames.py, 30 a second, each card for its length (setT(t)); each card -> mp4 with crf 18, then
  ffmpeg concat of the 17 parts (setsar=1,fps=30,format=yuv420p) with crf 25, +faststart.
  The still is card-who at 0.9 s: clips/g-sign2-all-v2.jpg. The amber lines and their times are in make532.py (PRE, LINES).
