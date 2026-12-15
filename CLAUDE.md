# CLAUDE.md – GM Early Years App iPhone guide

Read this first, every session. It tells you how David works and how to check changes on a real iPhone screen.

## What this is

A screen-by-screen website that helps parents and carers who cannot sign in to their GM Early Years App account on an iPhone. Many of them are frustrated and rarely use the internet, so the guide must feel calm, clear and steady.

| | Address |
|---|---|
| Live guide | https://david-somers-jupiter-6.github.io/gm-early-years-app-iphone-guide/ |
| Trial guide | https://david-somers-jupiter-6.github.io/gm-early-years-app-iphone-guide/preview/ |
| Simple guide (live / trial) | `.../simple/` and `.../simple/preview/` |
| Version 4 design archive (4.16) | https://david-somers-jupiter-6.github.io/gm-early-years-app-iphone-guide/v4/ (folder `v4/`, git tag `design-v4`; never change it) |
| Repository | https://github.com/David-Somers-Jupiter-6/gm-early-years-app-iphone-guide |

David tests on an **iPhone 11** in Safari. The guide must also work on the smallest iPhones (iPhone SE) and the largest.

## Where things are

| Path | What it is |
|---|---|
| `index.html` | The live guide. Only change it when David says to make a version live. |
| `preview/index.html` | The trial guide. New versions go here first. |
| `releases/GM_Early_Years_App_iPhone_vX.XX.html` | A saved copy of every version |
| `scripts/makeNNN.py` | Each version is built by a script that edits the previous release (see `make414.py` for the pattern: `rep()` asserts exact counts, `sec()` slices one page by its id) |
| `scripts/validate_site.py`, `scripts/check_javascript.py` | Checks that run before every deployment |
| `scripts/check_iphone_sizes.py` | Measures every page at 16 iPhone sizes in Chromium (quick, but not Safari) |
| `scripts/present544/` | From 5.44: the "Before you sign in" presentation (template + words). `make544.py` puts it inside the guide as JSON (`#bys-doc`) and opens it full screen in a sealed frame from the page `bys`. Test it inside the guide (the frame's address is `about:srcdoc`). |
| `scripts/present546/` | From mock-up 5.46: "How to sign in" as a presentation (the step videos with the tasks typed in time with them, a question after each step, it remembers where you got to in `localStorage` key `gmey-how-to-sign-in`). `make546.py` builds the mock-up; from 5.47 `make547.py` puts it inside the guide as JSON (`#hsi-doc`), opened by How to sign in's Begin and "Then, go step by step" (messages carry `hsi:1`; Before you sign in's carry `bys:1`). Test videos over http with Range support, not `file://`. |
| `scripts/present548/` | From mock-up 5.48: "Your Health Visiting team" as a presentation (area, then team, then the team's card; remembers the team in `localStorage` key `gmey-hv-team`). Team details in `teams.json` (from page hv). `make548.py` builds `preview/mockup-5.48.html`. From 5.49 `make549.py` puts it inside the guide as JSON (`#hvt-doc`), opened from the dark card on pages `hv` and `s5-hv` (messages carry `hvt:1`; the guide sends `{act:'open', view:'start'|'change'|'card', ctx:'start'|'support'}`). The card shows the remembered team; `window.__hvtPaint()` repaints it (used by `check_iphone_sizes.py`). |
| `scripts/make550.py`, `scripts/make551.py`, `scripts/present551/` | Mock-ups 5.50 and 5.51 (both from 5.49): Your Health Visiting team starting as soon as the page is reached. 5.50 (frosted glass) puts the steps on the page itself (`.hvl-s[data-s=how|area|team-X|card]`, the page's Back goes back one question, Clear and Change on the card). 5.51 (dark cinema) opens `present551` full screen whenever `hv` or `s5-hv` becomes the current page (the guide sends `{act:'open', view:'auto', ctx, n}`; the presentation sends `done` → the page's visible Next, `leave` → Back, or Done after a side trip). Both keep `gmey-hv-team` and `window.__hvtPaint()`. |
| `scripts/make552.py`, `scripts/present552/` | Mock-up 5.52 (from 5.51): How it works moves on by itself (a ring round Start's arrow, `.go.cdn`; the guide sends `{act:'hide'}` when the page is left, which stops it); Contents has a Find your team row (to `#s5-hv`) and Accessibility / About this guide share one row (`.list.ab2`). |
| `scripts/make553.py`, `scripts/present553/` | Mock-up 5.53 (from 5.52): the Health Visiting team presentation rebuilt in Before you sign in's cinematic style (opening = How it works, `#ag`; a title card per part via `titleCard(p, then)` with the cut to black `#blk`, sweep `#sw`, ring and rising letters; typed words `.ty` with `[highlights]`). The pages `hv` and `s5-hv` are hidden (`html.hvt-pres`); the team is kept in `localStorage` key `gmey-hv-team-2` (`window.__hvtKey`). Test hooks: `PRES.show(n,a,t)`, `PRES.at()`, `PRES.ctx(c)`, `PRES.auto()`, `PRES.busy()`. |
| `scripts/make554.py`, `scripts/present554/` | Mock-up 5.54 (from 5.53): starts at once with Part 1 "Who can help" (title card, then four points typed as in Before you sign in, `playPts()`, then Carry on with a 4-second ring), Part 2 "Your area", Part 3 "Your team", then "Ready to call". Always starts from the beginning; nothing is remembered. Screens: `pts`, `area`, `team-X`, `card`; `PRES.at()` gives 'title' during a title card; `PRES.part()`. |
| `scripts/make555.py`, `scripts/present555/` | Mock-up 5.55 (from 5.54): Before you sign in's transport (`#ctl`: previous part, previous step, play/pause, next step, next part) driven by one pausable clock (`loop()`, `PLAY`); Part 1 waits about 0.4 s a word per point; the card has a call line (`.tap`) and a centred handset. Test hooks add `PRES.playing()`, `PRES.point()`, `PRES.ctl()`. |
| `scripts/make556.py` | 5.56 (trial): mock-up 5.55 as the trial (version 5.56; the mock-up rows in the revision history become one row). Live is 5.49. |
| `scripts/make557.py`, `scripts/present557/` | Mock-up 5.57 (from 5.56): the welcome presentation (`#wel-doc`, overlay `#wel-ov`) covers Introduction and How this guide works (Part 1 Welcome, Part 2 How it works, Part 3 A handy tip; the `how` page starts at Part 2; back from Who can help opens at the tip, waiting); Let’s begin → `#hv`; Before you sign in starts its presentation on arrival (`html.bys-pres`) and resumes after a help page opened from inside it. Built from present555’s CSS and transport. |
| `scripts/make558.py`, `scripts/present558/` | Mock-up 5.58 (from 5.57): cover lists three things; welcome Part 1 point 4 teaches the controls (`{pause}` `{back}` `{next}` in the words become the buttons’ symbols, `.ty i.chip`; typing one lights its button, `.demo`, with a label `#tip`); Who can help card = “Your team” with `.tile.call` and `.tile.maps`, Change team `.bt.amb`, Done `.bt.grn`, levels `tightc`/`nogo`/`shortn`/`mapsr`/`notap`; Next on an unanswered question or the card = Done (`finish()`); the cross `#bx` is Home (house + word) in all four presentations: `{act:'home'}` → `#cover` (How to sign in sends `{act:'go',id:'cover'}`). |
| `scripts/make559.py` | Mock-up 5.59 (from 5.58): Before you sign in’s last screen (`#bys-doc`, `.ag-e.e1`): Watch again (`.go.ri`, with words) on the left, Carry on (`.go.sign`, was “Start signing in”) on the right; the guide answers its `{bys:1,act:'go',id:'s3'}` by also pressing `#hsi-begin`, so the How to sign in presentation opens. |
| `scripts/make560.py` | 5.60 (trial): mock-up 5.59 as the trial (version 5.60, also in the welcome and Who can help page titles; the 5.57–5.59 mock-up rows in the revision history become one row). Live is 5.49. |
| `scripts/make561.py`, `scripts/present561/` | Mock-up 5.61 (from 5.60): the welcome is Part 1 Welcome, Part 2 A handy tip, Part 3 How can we help? (a question part, `ask:true`, three `.hc` cards with `data-go` = `bys`/`s4`/`s5`, the first `.rec` “Start here”); choosing sends `{wel:1,act:'go',id}` and the guide sets the hash; Next / Next part on the question = the first card; coming back from `bys`/`s4`/`s5`/`hv`/`s5-hv` opens the question (`view:'end'`); the `how` page opens at the question. Test hooks add `PRES.asking()`, `PRES.choose(id)`. |
| `scripts/make562.py`, `scripts/present562/` | Mock-up 5.62 (from 5.61): one presentation design `choose.html` with words from `words-welcome.json`, `words-troubleshooting.json`, `words-support.json` (`/*WORDS*/`, `{{TITLE}}`; a part can set `acc`, `bg` (4 = amber glow) and `ri` (ring icon)). Docs `#wel-doc`, `#tsh-doc` (page `s4`, overlay `#tsh-ov`, `html.tsh-pres`) and `#sup-doc` (page `s5`, `#sup-ov`, `html.sup-pres`); one `chooser()` script opens them; cards send `{wel:1,act:'go',id}`; coming back from a chosen page opens the question. Small screens: `.ask.tight`, then `.ask.tight2` (no arrow circles). |
| `scripts/make563.py` | 5.63 (trial, then live): mock-up 5.62 as the trial (version 5.63, also in the four presentations’ page titles; the 5.61–5.62 mock-up rows become one row). `index.html` is a copy of the release; `sw.js` CACHE `ey-guide-v5.63`. |
| `scripts/make564.py`, `scripts/present564/` | Mock-up 5.64 (from 5.63): Help with NHS login (page `s4-nhs`, doc `#nhs-doc`, overlay `#nhs-ov`, `html.nhs-pres`) from `present564/choose.html` (present562’s design extended: a part with `qs` has card sets, cards carry `data-q` (another set), `data-a` (an answer) or `data-go` (a page); a part with `ans` shows `W_.answers[id]`: `ok`, `steps`, `tiles` with `href` (opens in Safari) or `go`) and `words-nhs.json`. The `chooser()` call has a `back` list (pages that reopen it where you were). Test hooks add `PRES.set(k)`, `PRES.answer(id)`, `PRES.q()`, `PRES.a()`, `PRES.answering()`. |
| `scripts/make565.py`, `scripts/present565/` | Mock-up 5.65 (from 5.64): Check your NHS login (page `step-a`, doc `#chk-doc`, overlay `#chk-ov`, `html.chk-pres`) from `present565/choose.html` (5.64’s design plus: a points part with `shot` (picture, copied at build from the step page’s `img.shot`; `.scr.shot`, sized by `fitShot()`; tap → `#zoom`), `link` (a tile above Carry on) and `skip` ({to, t}); `['tip', …]` points get a yellow bar) and `words-check.json`. `chooser()` gains `done` (where Done goes) and the go target `hsi` (opens the How to sign in presentation). Test hook `PRES.zoomed()`. |
| `scripts/make566.py`, `scripts/present566/` | Mock-up 5.66 (from 5.65): GM Early Years App Support (page `s5-gmdp`, renamed from GMDP Support Team; doc `#gmd-doc`, overlay `#gmd-ov`, `html.gmd-pres`; Done → `s5`) from `present566/choose.html` (5.65’s design plus `lead` above a card set, `warn` on an answer, `mailto:` tiles, `.ask.tight3`) and `words-gmdp.json`. |
| `scripts/make567.py`, `scripts/present567/` | Mock-up 5.67 (from 5.66): Back · Contents · Next (`#nv`: `#nb`, `#nc`, `#nn`; `#tp.nav` hides `#ctl`) on ask/ans parts of `choose.html` and the area/team/card screens of `team.html`; answer duo and card duo removed. Frame → guide messages `back` (chooser: the page you came from, `origin`, else nav-back), `next` (`o.next` else nav-next), `contents` and `mail` (a global listener: `#contents`; `location.href=mailto:`). Titles too long for one line at 19 px break over two lines (`BRK`, at most 21 px); static asks get `.tight3`. Support title “Support and contacts”; gmdp `details` → Health Visiting team tile (`s5-hv`). |
| `scripts/make568.py`, `scripts/present568/pro.css` | Mock-up 5.68 (from 5.67): Settings page `settings` (outside the numbered pages, like `search`; gear `.eyt-set` in Contents’ title box) with Look: Dark cinema / Professional (`.set-o[data-look]`, `role=radio`). The look is `<html data-skin="pro">` and `localStorage` key `gmey-skin` (none = Dark cinema). `window.gmSkin(html)` marks a presentation as it is loaded (all five `fr.srcdoc=` lines); `window.gmSetSkin(v)` saves it and posts `{act:'skin',skin}` to every frame. `pro.css` (colours and shadows only, every rule under `html[data-skin="pro"]`) and a small listener are added before `</head>` of all nine docs, so **any build that rebuilds a doc from its template must add them again** (see make568’s step 2). |
| `scripts/make569.py`, `scripts/present569/` | Mock-up 5.69 (from 5.68): one bar on every screen of `choose.html` (six docs) and `team.html` (`#hvt-doc`): `#tp` always `.nav` (`#ctl` hidden); `#tp.watch` on watching screens shows `#np` (Pause/Play, `npIcon()`) in place of `#nc` (Contents). `#nn` carries the countdown fill `.nf` (`nfSet()`, was the Carry on ring; Carry on buttons removed). Back on a first screen sends `back` (choose) or `leave` (team); Next on a watching screen = `carry()` (team: `toArea()`). `#bx` = Contents (64 px, `{act:'contents'}`). `.scr.ask`/`.scr.ansr` (team: area, team-X, card) are top-aligned with a short fade (`fIn`); the screens' top line assumes a one-line 27 px heading (`ref` in `fit()`; team only on `innerHeight>=600`). Words from `present567`; `pro.css` re-added from `present569/pro.css`. |
| `scripts/make570.py`, `scripts/present570/` | Mock-up 5.70 (from 5.69): headings `.hh` 20 px, sentence case, `letter-spacing:0` in all nine presentations (`choose.html`/`team.html`: `--hs` 20, `BRK` only when a title does not fit; `Z.hd.style.minHeight` = the tallest heading, so `.sep` never moves; `ref` uses 20 px; `.embed .hd` right = pad + 64 px). Before you sign in / How to sign in changed in place: `Z.hsz` / `common` = 20, short heading `P.h` (letters and `.vh`), full `P.title` kept for lists and labels. “Enter credentials” = How to sign in step 3 and Check step 2 everywhere they are named. Title check script: every heading at 16 sizes (20 px, one line, clear of `.sep` and `#bx`, `.sep` fixed). |
| `scripts/make571.py`, `scripts/present571/` | Mock-up 5.71 (from 5.70): icons in `choose.html` `ICONS` (paths only; `draw()` adds `pathLength`): `ctl` pause in a circle, `app` four tiles, `tool` spanner, `contact` phone handset, `formats` text size (A A); `pro.css`: the pause chip `stroke:none`. Rebuilt the six choose docs and `#hvt-doc` from `present571`. |
| `scripts/make572.py`, `scripts/present572/` | Mock-up 5.72 (from 5.71): headings in capitals again (`.hh` `text-transform:uppercase`), one size on every screen of all nine presentations on a given iPhone: `capSize(room)` measures every heading in `HEADS` (built by the make script from the words and the Before you sign in / How to sign in parts) at 20 px and takes the largest size, at most 24 px, that keeps them all on one line (about 17.4 px at 375 wide, 19.8 at 414, 21.9 at 440). Before you sign in / How to sign in get `HEADS` and `capSize` in a script before `</head>` and size from their room less 10 px (their Home button is narrower). Heading check: `scripts/check_headings.py URL out.json` (served over http; capitals, the same size in every presentation on a phone, one line). |
| `scripts/make573.py`, `scripts/present573/` | Mock-up 5.73 (from 5.72): “Support and contacts” is called **Support Contacts** everywhere it is named (cover list, Contents, page `s5` title box and stage line, the Support presentation, GM Early Years App Support's title card and bar label, the `chooser()` label); old revision-history rows keep the old name. Support Contacts joins `HEADS` (one line on every iPhone, no size change). **From 5.73 the words files live in `present573/`** (copied from present567). |
| `scripts/make574.py` | Mock-up 5.74 (from 5.73): Before you sign in, Part 3 Matching details: the example (`DRAWG.compare` in `#bys-doc`) shows the different mobile number first (crosses, ≠, “One thing different? You can't sign in.”), then it changes to match (ticks, green =, “Same in both: you can sign in.”), and ends there. Same timings; the screen-reader description follows the new order. |
| `scripts/make575.py`, `scripts/present575/` | Mock-up 5.75 (from 5.74): Before you sign in Part 1 heading `h:'Account holder'`; `capFill()` makes `capSize()` measure letter by letter (headings draw each letter as its own box). |
| `scripts/make576.py`, `scripts/present576/` | Mock-up 5.76 (from 5.75): `#bx` = Contents, hamburger sign only, 44 px (all nine; Before you sign in / How to sign in in place of Home, `{act:'contents'}`); `.hd` right = pad + 44 px everywhere, so all nine have the same heading room (no more -10). The seven docs' title and `VERSION` follow the guide's version. |
| `scripts/make577.py`, `scripts/present577/` | Mock-up 5.77 (from 5.76): Next/Back by important points in `choose.html`/`team.html`: `stops(me)` = each row's `he`, then `rA`; `ptsNext()` seeks the next stop, then `carry()`/`toArea()`; `ptsPrev()` the stop before the one being read, else `startPart(p-1)` (team: `startOf`). `JUMP`: Next on a title card lands on the first point. Test: `scripts/check_next_back.py URL`. |
| `scripts/make578.py` | Mock-up 5.78 (from 5.77): Before you sign in / How to sign in get the one bar (`#nv` added by script at the end, `#tp.nav`, `#tp.watch`), `stopsOf(b)` per block kind (pt: `he` and `sum+.55`; gx: finished; vd: each task `n0+.3` and the video end; q: `w`), `untilOf()`, `NEXT()`/`BACK()`; `PRES.next`/`PRES.back`. Test: `scripts/check_bar_bys_hsi.py URL`. |
| `scripts/make579.py`, `scripts/make580.py`, `scripts/make581.py` | 5.79: results screens always show `.ag-e.e1` (Watch again left, way forward right); How to sign in `AG.sign` → `#cover`, `AG.help` (Get help → `#s4`) when a step did not work. 5.80: How to sign in's return heading `AG.back.h` = Account sign in. 5.81: page `hv` out of the flow (intro/how → bys; Contents row removed; links → `#s5-hv`; `#hv` redirects); page counter 1–51. |
| `scripts/make582.py`, `scripts/make583.py` | 5.82: How to sign in's Contents (`#bx`, `#nc`) send `{act:'go',id:'contents'}` (closes it first). 5.83 (guide only): every presentation layer `#X-ov` has `opacity:0` until `.gm-shown` (added two frames after its frame's `ready`, or 90 ms after reopening); `#gm-curtain` (look's presentation colour, z-index just under the layers) covers moves into, out of and between presentations (`PRESPAGE` list); How to sign in closes on any `hashchange` away from `s3`. Slowed recordings: CDP `Emulation.setCPUThrottlingRate` 6 with `record_video_dir`. |
| `scripts/make584.py`, `scripts/present584/` | Mock-up 5.84: the push between parts. `choose.html`/`team.html`: `pushTo(p,dir,then)` (phase `ph` 0 out 0.2 s, 1 in 0.3 s; `stageFx()` moves `#st`; `LASTP` gives the direction), `titleCard()` calls it, `endOf()` pushes from the left; `fit()` always `drawTC(99)`. Before you sign in / How to sign in: `ti` blocks 0.5 s, no `out` blocks, heading always in place, `S.pv`/`S.dir` set in `go()`, `render()` draws the moment before fading out then the new part sliding in; no `#blk`/`#sw`. |
| `scripts/make585.py` | 5.85 (trial): mock-up 5.84 as the trial; the 5.64–5.84 mock-up rows become one row. Live is 5.63. |
| make586.py | 5.86 mock-up: old order back (Welcome, Handy tip → Your HV team → new Help me sign in page #signin → Before you sign in); Welcome loses How can we help?; counters 53 |
| make587.py | 5.87 mock-up: one How to sign in page: #s3 opens the hsi presentation at once (PRESPAGE s3), hsi close on #s3 goes to #bys |
| make588.py | 5.88 mock-up: #s3 opens hsi when shown by any route (MutationObserver), old page hidden; hsi first screen: You're ready to sign in, caps heading; hsi skin is html[data-skin=pro] |
| make589.py | 5.89 trial = mock-up 5.88; mock-up rows 5.86-5.88 become one 5.89 row; writes preview/index.html |
| make590.py, `scripts/present590/` | 5.90 mock-up: Help me sign in (#signin) is a presentation: doc `#sig-doc` (from `#tsh-doc` + `words-signin.json` + `road.css`; a part with `road` = lead, two numbered stage cards `.hc.rd` with a line `.rd-ln` and small bars `.rd-p`, help panel `.rd-help`; levels `roomy` / `tight` / `tight2` / `tight3`), overlay `#sig-ov`, `html.sig-pres`, `chooser({sec:'signin',go:['bys','s3'],next:'bys'})`; PRESPAGE gains `hv` and `signin` |
| make591.py, `scripts/present591/` | 5.91 mock-up (from 5.90): only `#sig-doc`: new words and `road.css` (no small bars or joining line, plain help line, keyboard ring only under `html.kb`) |
| make592.py, `scripts/present592/` | 5.92 mock-up (from 5.91): the Done tick. `#sig-doc` `roadState(p)` reads localStorage `gmey-stages` ({v:1, bys: done\|issue\|todo, hsi: done, new}) on every show: cards `.st-done`/`.st-issue`/`.st-todo`, `.rd-tag`, `.just` (the moment, once; `new` cleared 1.8 s later), `rec` moves to the next stage (`RD.nx`, Next follows it), words from `states`, bottom line `--rdp`. The guide writes `gmey-stages` from the end `state` messages of `#bys-ov`/`#hsi-ov`. `#bys-doc` `AG.sign` → `#signin`; How to sign in close on `#s3` → `#signin` |
| make593.py, `scripts/present593/` | 5.93 mock-up (from 5.92): `#bys-doc` Part 4 example (`gx` kind `message`): `intro` typed first in `.gxi` (outside `.gxs`, so it never shrinks; `.gxr.k-message` top-aligned), the Messages-app layout (`.ph-h` centred, `.ph-t`, `.bb`), one label `.pin` pointing at the link (`pin`); timings `msgTimes(G)` → `G.tm` (`GXD.message` = `G.tm.end`); `gxFit(Z)` sizes the example to `st.clientHeight` when it starts (bys `H` is measured on the opening screen, about 17 px taller on the SE) |
| make594.py, `scripts/present594/` | 5.94 mock-up (from 5.93): NHS login Support (`s5-2`) as a presentation: doc `#nls-doc` (from `#gmd-doc`; `W_.start` = the answer shown at once, Back on it sends `back`, fit levels `tighta`/`nost`/`nook`/`nosm`, keyboard ring only under `html.kb`), overlay `#nls-ov`, `html.nls-pres`, `chooser({sec:'s5-2',go:[],done:'back'})` (chooser learns `done:'back'` = where you came from); IDS/PRESPAGE gain it. File 4.91 MB (validate_site stops at 5 MB; each doc added about 0.2 MB of fonts until 6.05) |
| make595.py | 5.95 trial = mock-up 5.94; mock-up rows 5.90–5.94 become one 5.95 row; writes preview/index.html. Live is 5.63 |
| make596.py | 5.96 mock-up (from the 5.95 trial): the bar's centre control (#np Pause, #nc Contents) is a round button in all 11 docs (CSS before </body>); paused = filled + Paused label + breathing ring, #pg label hidden via :has; Welcome-style demo(): Pause lit 3.6 s with its own .tipx label (CSS #tip renamed .tipx); lighter Next countdown tint |
| `scripts/make597.py`, `scripts/present597/` | 5.97 mock-up (from 5.96): the Welcome (`#wel-doc`) has Part 2 Using this guide (`tour:{ids:[np,nb,nn,bx],tags}` in `words-welcome.json`): `tourSpot()` in `drawP` rings the button of the line being read (`.spot`, others .3), its name `.tourtag` (fixed, above; below for `#bx`), all four at the end (`html.tour-all`); `#pg` hidden while `html.touring`; names hidden while paused; the last line holds for its `hold` (`end=last.he+hold` in tour parts); page `how` opens at this part (`HOWP`). Part 1 has two points. Check: `scripts/check_welcome_tour.py URL` |
| make598.py | 5.98 trial = mock-up 5.97; mock-up rows 5.96–5.97 become one 5.98 row; writes preview/index.html. Live is 5.63 |
| make599.py | 5.99 mock-up (from the 5.98 trial): `#hvt-doc` Part 1 Find your team (2 points); card from the start (CTX start): sub `keep` Here if you need them, `.tap` = tick (`.i-ok`) + what the team can do with `[highlights]` (`W_.tap.start`; Support Contacts keeps the arrow `.i-dn`), Next not Done (`dn` only in support), `#pg .t.up` = Up next · Let’s sign in (`W_.upnext`); Help me sign in renamed **Let’s sign in** (`#sig-doc` title/words/HEADS, `#signin` page, chooser label), lead You’re ready to sign in; every doc’s HEADS: Who can help → Find your team. check_headings finds `Let’s sign in` |
| make600.py | 6.00 mock-up (from 5.99; 6.00 follows 5.99 as 4.00 followed 3.99): `#hvt-doc` card from the start: `#pg .t.up` = “When you’re ready, tap [Next] to sign in.” (`W_.upnext`, 16 px, bars hidden, 25 px room kept); `cueSet()` (in `ctl()`) adds `html.cue` 1.2 s after the card shows: `#nn` yellow ring as in the Welcome lesson; live text ends with the sentence. Check: `scripts/check_team_card_next.py URL` |
| make601.py | 6.01 mock-up (from 6.00): `#hvt-doc` card: `.tile .k` kickers (`W_.kcall` Tap to call, `W_.kmaps` Tap to open in Maps); Maps tile = `.mp` drawn map (`MAPART`, pin `.pn` drops, `.pl` pulse) + `.mr` row (map sign `MAPSIGN` in `.ci`, `.th` square map `THUMB` under `nomap`, address, `.go`); `.can` They can + 3 ticks (`W_.can`, `[x]` = bold) after `.cd`; `.tap` hidden; LV = tightc, mapm, shortn (index 3), nogo, cdS, nomap, adS, canc, sayS (`W_.sayS`); hint fades in at 1.5 s, ring at 2.2 s |
| make602.py | 6.02 mock-up (from 6.01): `MAPART`/`THUMB` redrawn in stronger colours (yellow main road, parks, river, larger red pin `#D7263D`; pulse `.pl` a red ring, `vector-effect`); `MAPSIGN` filled white map (inline styles) on `#1F78D1` |
| make603.py | 6.03 trial = mock-up 6.02; mock-up rows 5.99–6.02 become one 6.03 row; writes preview/index.html. Live is 5.63 |
| make604.py | 6.04 mock-up (from the 6.03 trial): `gmey-stages` in **sessionStorage** (this visit only; the guide's writer and `#sig-doc` `stages()`; localStorage copy removed on load). Check: `scripts/check_stages_visit.py URL`. `#a2hs` under `html.ah-home`: `.ah-done` (“already on your Home Screen … how it was done”) plus `.ah-steps` |
| make605.py | 6.05 mock-up (from 6.04): fonts kept once. Every doc has `/*GMFONTS*/` in place of its two `@font-face` rules; `window.gmSkin()` (all `fr.srcdoc=` lines) puts in Source Sans 3 and Montserrat from the guide's own `<style>` (`gmFonts()`). **A new doc must have `/*GMFONTS*/`, not its own fonts.** 3.84 MB. Check: `scripts/check_fonts_once.py` |
| make606.py, `scripts/present606/` | 6.06 mock-up (from 6.05): App problems (`s4-gm`) = presentation **Help with the App**: doc `#app-doc` (from `#nhs-doc` + `words-app.json` + `setup.css`), overlay `#app-ov`, `html.app-pres`, `chooser({sec:'s4-gm',go:['s5-hv','inst','a2hs'],back:[…inst pages, a2hs, s5-hv]})`; a set's `setup` = the Getting set up row (`.su`, `.tile.su-t`, icons `install`, `homeadd`); Back from an answer sets `A=null`; focus ring only under `html.kb`. IDS/PRESPAGE gain it; HEADS gain The App. Check: `scripts/check_app_help.py URL` |
| make607.py | 6.07 mock-up (from 6.06): `#hvt-doc` the same card both ways in: `W_.help` = Here if you need them, `.say` hidden always, `#pg .t.up` and `cueSet()` on the card in both contexts (support: `W_.upback` “When you’re ready, tap [Done] to go back.”); the guide's hvt `done` from `s5-hv` goes back (`.trip-done` or `.nav-back`), not on to `s5-2` |
| make608.py, `scripts/present608/` | 6.08 mock-up (from 6.07): `#app-doc` answers as The issue / Who can help / What to do (`W_.answers[id]`: `ok` → `.an-ld` above the card, `issue`, `who` (+ optional `whoD`), `todo` with `[bold]`; `.ansr.rows`, `.an-rs` rows `.an-r.ri/.rw/.rd`); old `steps` still drawn when there is no `issue`; fitAns levels tighta, tightr, nook, nosm, tightr2 |
| `scripts/iphone_sim/shoot.py` + `.github/workflows/iphone-screenshots.yml` | Screenshots every page in **real Safari** on Apple's iPhone/iPad Simulator |
| `CHANGELOG.md` | One entry per version |
| `notes/` | Working notes, e.g. `overflow-to-fix.md` |
| `README.md`, `DEPLOYMENT.md` | How publishing works |

## David's rules

1. **Start every session with `git pull`.** Other Claude sessions also push to this repository.
2. **Bump the version number with every delivered change**, even small ones. Never reuse a version number.
3. **Trial first.** New versions go to `preview/index.html` (and `releases/`). Change `index.html` only when David says "make it live" / "publish".
4. **Do not move things between pages.** Title boxes, titles, question boxes and buttons stay in exactly the same place on every page.
5. **Every page fits one screen** on every iPhone, without scrolling, in every answer state.
6. Text sizes follow Apple's recommendations (main reading text 17 px); tap targets at least 44 px.
7. When David says "page N", say the page's title back to confirm before changing it.
8. Edit pages by slicing each `<section class="screen" id="...">` by its id. Never use a regular expression that can run across pages.
9. Make one change at a time. If you need to change something David did not ask for, ask first.
10. Write to David simply and clearly. No jargon.

## Safari is not Chromium

Things that only show up in real iPhone Safari (and have caused problems before):
- Safari's toolbars and the faded "haze" under the status bar.
- `100vh` is taller than the visible screen in Safari. Use `100dvh` / `svh` for anything that must fit.
- Line breaks and text widths differ slightly.

So `check_iphone_sizes.py` is a quick first check only. **The real-Safari screenshots decide whether a change worked.**

## How to check a change (do this before telling David a version is ready)

1. Run the quick checks:
   ```
   py scripts/validate_site.py
   py scripts/check_javascript.py
   py scripts/check_iphone_sizes.py preview/index.html shots/check.json
   ```
   (On Windows use `py`; in the cloud use `python3`.)
2. Commit and push. The deploy workflow publishes the site in about 2 minutes.
3. The **iPhone screenshots** workflow then runs by itself on the trial guide. It photographs the five devices one after another on one Mac and takes about an hour (all 68 pages on 5 devices). For a quick check of a few pages, run it by hand with `pages=`. To run it by hand (e.g. for chosen pages, Dark Mode, or the live guide):
   ```
   gh workflow run iphone-screenshots.yml -f site=trial -f pages=all -f version=X.XX
   ```
   `site` = trial, live, simple-trial or simple-live. `pages` = all, or ids like `cover,ts1,tsum`. `version` makes it wait until the site shows that version.
4. Wait for it, then download the screenshots:
   ```
   gh run list --workflow iphone-screenshots.yml --limit 3
   gh run watch RUN_ID
   gh run download RUN_ID --dir shots/X.XX
   ```
   Each device has a folder with `NN-pageid.png` files and a `summary.md`. **Check the summary shows the right version.**

   Smaller copies of the newest screenshots are also on the **`iphone-shots` branch** (one folder per guide and device, `_all-pages.jpg` shows every page together). Use this when the zip download is blocked, e.g. in a cloud session:
   ```
   git clone --depth 1 --branch iphone-shots https://github.com/David-Somers-Jupiter-6/gm-early-years-app-iphone-guide shots/branch
   ```
   David can see them at https://github.com/David-Somers-Jupiter-6/gm-early-years-app-iphone-guide/tree/iphone-shots
5. Look at the changed pages on **every** device, at least the iPhone SE and the iPhone 11. Look for: anything cut off at the bottom, anything hidden under Safari's bars, text that wraps differently, and anything that moved compared with the page before.
6. If something is wrong, fix it as the next version and check again. Do not hand over a version that fails.

Now and then the Simulator shows its own iPhone notices (for example "Ready for Apple Intelligence") at the top of a screenshot. They are not part of the guide; ignore them, or run those pages again.

The screenshots show each page as it first opens. Answer states (Yes/No replies) are not shown yet; check those with `check_iphone_sizes.py`.

If the screenshots workflow itself fails, read the log with `gh run view RUN_ID --log-failed` and fix the workflow.

## When you hand over a version

Tell David, in plain words:
- the version number and what changed;
- what you checked (which devices, which pages) and anything you are unsure of;
- the **trial link** and the **live link**, every time.

## How David reports a problem

He will give you a screenshot, the page title, the phone, and whether it was Safari, the Home Screen app or the Claude app. Reproduce it in the simulator screenshots before fixing it.
