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
