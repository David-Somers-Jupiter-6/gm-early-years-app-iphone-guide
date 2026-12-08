# New design – source files from Claude Design

This folder is a direct copy of David's Claude Design project **"Early Years Version 5 – New Layout"** (project version `1796671182-6b3e`), taken on 8 December 2026. It is the design for the next version of the guide (version 5). Nothing here is published: the deploy workflow does not copy `design/`.

Read this file first, then `INDEX.md`.

## What is here

| Path | What it is |
|---|---|
| `claude-design-project/*.dc.html` | All 370 boards from the canvas, one file per screen, exactly as Claude Design saved them (HTML + inline CSS). |
| `claude-design-project/canvas.json` | The canvas itself: board titles, positions and the section headings (the notes that say what changed in each version). |
| `INDEX.md` | Every board listed under its canvas section, with its title, size and whether its pictures are in this folder. |
| `images/` | Pictures used by the boards, named by their Claude Design id. |
| `images-manifest.csv` | All 158 pictures: id, type, size, checksum, whether it is in `images/`, and which boards use it. |

The boards are reference code, not finished pages. They load `./support.js` (Claude Design's own viewer, not included) and point to pictures as `/_blob/<id>`; the matching file is `images/<id>.jpg` or `.png`.

## Which version to follow

- **Look and feel: version 17, clear glass.** `V17-Cover`, `V17-Contents`, `V17-Q4`, `V17-Q5`. Every later version keeps this style.
- **Information pages: version 29** (the newest version of each). Versions 18–29 bring the other pages into the version 17 style and refine them: Cover, Contents, Introduction, How this guide works, Find your Health Visiting team (+ map), Sign-in check, Question 4 (+ error state), Question 5, Check your NHS login details, Support, NHS login account help, Contacts, NHS login Support team, GM Early Years App help, Home Screen icon. The canvas notes say version 27 was "handed over as Early Years Version 6" and version 28 as "Early Years Version 7".
- **How to sign in section: versions 29–68.** David's instruction: versions after 17 only refine specific areas, mostly this section and how the videos work. The pictures of the working video prototype show how it must behave. The newest board for each part:
  - Section start page: **V68** (V65–V67 show how it got there).
  - Structure: **V63** – six steps, two per part: 1 Open your Activation Link · 2 Sign in with NHS login · 3 Enter your email and password · 4 Enter the security code (+ trust this device) · 5 Get and enter your App code · 6 You are signed in.
  - Task labels: **V64** (short labels in the list; the clip message keeps the full instruction).
  - Step pages and player: Step 1 V47 with the behaviour from V50–V55; Step 2 V48; Steps 3–4 V57 (Step 4 updated in V63); Steps 5–6 V58–V59 (now part of Steps 4–5 in V63); Steps 7–8 V60–V62 (now Steps 5–6 in V63); after a full run V61.
  - Version 56 changed behaviour only and has no boards: in the Tasks view, Play (or tapping the clip) always opens the video view; tapping a task still plays just that task on the small clip; Pause pauses in place.
  - Read the section headings in `INDEX.md` in order: each one says what changed and why.

## David's decisions (they apply to every page)

- Main reading text stays **17 px on every iPhone**, including small ones.
- A full **Dark Mode** for the new design.
- Small controls keep their look but get invisible **44 px tap areas**.
- Every page fits one screen on every iPhone (iPhone SE to the largest), as in `CLAUDE.md`.
- Reuse the videos that already exist; the prototype pictures show how they should play.
- Fewer pages than the current 68.
- All the rules in `CLAUDE.md` still apply (trial first, a new version number for every change, one change at a time, real-Safari screenshots).

## Not in this folder yet – check before building

1. **138 of the 158 pictures.** Only 20 are in `images/` so far (logos, the cover photos, the first prototype pictures). `images-manifest.csv` shows which are missing. The boards for versions 35–68 are *only* a picture of the working prototype, so most of the How to sign in section cannot be seen until these are added. The quickest way: in Claude Design use **Export → Save as folder / ZIP** (or **Handoff to Claude Code**), then copy the missing pictures into `images/` with the same names.
2. **The working video prototype and the new clips.** The canvas holds pictures of the prototype, not its code. Versions 57–60 mention "new clips from the sharp recording with dummy details only"; those video files are not in the project. The separate Claude Design project "GM Early Years App Video-1" is empty. The clips in `clips/` are the version 4.10 clips.
3. **Choices to confirm with David** (the canvas offers options but does not say which was chosen):
   - Player background (V49: Ice / Grey / Dark). V50 says "slightly deeper ice behind the video", which suggests Ice.
   - Play button colour (V52: A Blue / B White with green ▶ / C Green). V52-2 shows "B in the video view", which suggests B.
   - Cookies choice (V49: three ways to offer it).
