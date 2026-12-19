Check your NHS login (mock-up 6.34): the six step clips clips/g-nhs-1 … 6.

Source: David's recording ScreenRecording_12-19-2026_18-35-28_1.mp4 (19 Dec 2026, Safari, iOS 26, 750 x 1624, 104 s:
NHS login at settings.login.nhs.uk, then Contact details). NOT in the repository: it shows David's real name, email,
date of birth, NHS number, mobile number, his password manager and his phone. Everything published uses made-up details:
Charlotte Somers · c.somers@example.com · 14 March 1990 · NHS number 123 456 7890 · mobile ending 0123 · status bar 9:41.

  python3 build_nhs_clips.py RECORDING.mp4 OUTDIR [1 2 3 4 5 6]   -> OUTDIR/g-nhs-N.mp4, .jpg, timings.json
  python3 ocr_check.py OUTDIR PRIVATE_WORDS.txt                   -> reads every second frame; must say "clean"
               (PRIVATE_WORDS.txt: the real details to look for, one per line, kept OUTSIDE the repository)

fx.py        drawing: dim + gold box (measured from g-sign2-3: colour (2,17,23) at 54 %, ring (253,205,0)), the hand
             (hand.svg, fingertip at 71.5,14.3 px), the blue ring on a tap, the 9:41 status bar (statusbar.png, from
             g-sign2-3), the writer (836 x 1808, 30 fps, H.264, no sound)
Clip 1  34.33–35.63 s: the website opens; the heading is picked out.
Clip 2  built from three frames (35.95 page, 39.50 keyboard, 57.83–59.33 Continue) – the email is typed letter by
        letter, ten password dots; the password manager's bar is replaced by iOS's "Passwords"; Safari's floating
        address pill is taken away; then 59.36–61.80 the security code page ("ending in 0123").
Clip 3  the guide's own g-sign2-4 up to 16.45 s (the same NHS login page; this recording has no keyboard there),
        then the Trust this device page held.
Clip 4  69.40 trust page, Not now (74.40), Continue 77.20 → 80.60 Your NHS account (details replaced from 80.22).
Clip 5  Your NHS account (84.00): name, date of birth, NHS number picked out in turn.
Clip 6  Contact details tapped (88.77), loading (90.90–93.75), Contact details page (95.00): email, then mobile.
