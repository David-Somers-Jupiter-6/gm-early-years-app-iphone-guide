# Request to Claude Design: the complete design handover for Claude Code

Paste everything below the line into Claude Design.

---

You have designed a new look for the **GM Early Years App iPhone guide**. Claude Code will build it into the real guide. Claude Code can only build what is written down. Anything left out, it has to guess, and on this guide guesses lead to pages that do not fit the screen or that move between pages.

Please make **one new, complete handover package** that matches the designs **as they are now**, including every change you have made since the Version 9 handover (6 December 2026). Give it the next handover version number.

Version 9 was a good start, so keep its structure (section 3). It also had gaps that would force Claude Code to guess (section 4). This request lists everything the new package must contain.

## 1. The guide you are designing for

- **Repository (public):** https://github.com/David-Somers-Jupiter-6/gm-early-years-app-iphone-guide. Read its `CLAUDE.md` first. Its rules apply to the design as well as the build.
- **Who uses it:** parents and carers who cannot sign in to the GM Early Years App on an iPhone. Many are frustrated and rarely use the internet. The guide must feel calm, clear and steady.
- **Build target:** the trial guide, `preview/index.html`, which is one self-contained file. Each page is a `<section class="screen" id="…">`. Each new version is made by a `scripts/makeNNN.py` script. Check `CHANGELOG.md` for the current trial version, because other sessions also change the repository.
- **David's rules that shape the design:**
  1. Title boxes, titles, question boxes and buttons stay in **exactly the same place on every page**.
  2. **Every page fits one screen** on every iPhone, without scrolling, in every answer state.
  3. Main reading text is **17 px**; tap targets are **at least 44 px**; text sizes follow Apple's recommendations.
  4. The guide loads **nothing from other websites** (fonts and images are embedded).
- **How the build is checked:** every page is photographed in **real Safari** on Apple's iPhone Simulator (5 devices; the files are named `NN-pageid.png`), and measured in Chromium at the 16 sizes in section 4.2.

## 2. Rules for the package

1. **Self-contained.** Put everything Claude Code needs in this package. Never write "see Version 8" or "as before". Earlier handovers are history only.
2. **Current.** It shows the designs as they are now. Include a changelog that lists every design change since Version 9 and the pages each one affects.
3. **One answer to every question.** If two files disagree, this order wins:
   1. the tokens file, for values;
   2. the content files, for words;
   3. the reference pages, for layout and behaviour;
   4. the screenshots, for the look.

   Check the files against each other before you send the package, so that they do not disagree.
4. **No blanks.** Every colour, size, timing and word has an exact value. Do not leave cells empty, and do not write "copy the values from the mock-up".
5. **Mark anything not final.** Mark it **TEMPORARY** (e.g. logo crops) or **OPEN** (a decision David has not made), and give a default for each.
6. **Plain UK English.** "GM Early Years App" is the product name.

## 3. Keep from Version 9

- `HANDOVER.md` as the entry point, with the facts about the repository and a reading order.
- `PAGES.md`: one row per page (id, current title, template, stage label, pill, new title, reference file, target screenshots).
- `content/WORDING.md`: the new text beside the current text, for every page.
- `content/*.json`: the step data for Stage 2 and Installing the App.
- `reference/pages/` and `reference/pages/states/`: pages you can open in a browser.
- `reference/prototype*/`: the working video player.
- Embedded fonts with their licences; new clips with posters; the Home Screen icon set.
- The decisions table, with a suggested answer for each.
- `CLAUDE-CODE-PROMPT.md`: the steps for David and the prompt to paste into Claude Code.

## 4. What the package must contain

### 4.1 Index, changelog and file list

- [ ] `HANDOVER.md`: what the job is, what does not change, the reading order, and the templates with the pages that use each one.
- [ ] `CHANGELOG.md`: changes since Version 9, and the differences from the current trial guide.
- [ ] `MANIFEST.md`: every file in the package, what it is for, and where it goes in the repository (or "reference only").

### 4.2 Screen sizes and fitting (the most important part)

Version 9's reference pages were 414 × 750. That is **35 px taller** than an iPhone 11 really shows in Safari (414 × 715), and **202 px taller** than an iPhone SE (375 × 548). Design and check every page at the sizes the guide is really checked at:

| Phone | In Safari (W × H) | From the Home Screen (W × H) |
|---|---|---|
| iPhone SE | 375 × 548 | 375 × 647 |
| iPhone mini / Display Zoom | 375 × 635 | 375 × 768 |
| iPhone 12–14 | 390 × 664 | 390 × 797 |
| iPhone 15 / 16 | 393 × 659 | 393 × 793 |
| iPhone 16 Pro | 402 × 681 | 402 × 814 |
| iPhone 11 / XR (David's phone) | 414 × 715 | 414 × 848 |
| iPhone Pro Max | 430 × 740 | 430 × 873 |
| iPhone 16 Pro Max | 440 × 763 | 440 × 896 |

- [ ] **Reference pages and screenshots for every page at a minimum of four sizes:**
  - SE in Safari (375 × 548);
  - iPhone 11 in Safari (414 × 715);
  - 16 Pro Max in Safari (440 × 763);
  - SE from the Home Screen (375 × 647).

  From the Home Screen the status bar sits over the top of the page, so show how the safe area is handled.
- [ ] **The fixed frame, in exact pixels at each width.** Give the top, height and side margins of the title box, the position of the title tile, and the top, height and side margins of the button panel, measured from the top of the visible area. Say whether any of these change on the smallest screens. They must be identical on every page at a given size.
- [ ] **A squeeze order for every template.** List what gives way first, second and third when the space is short (for example: the hint line hides → gaps shrink from 14 to 10 px → card padding shrinks → the picture shrinks to its smallest height). The guide's fitting script adds the classes `.tight` and then `.tighter`, so give the exact values for each.
- [ ] **The limits that are never crossed:** main text 17 px, tap targets 44 px, and the title box unchanged. If a page still does not fit at 375 × 548, give **shorter wording** for it. Do not make the text smaller.
- [ ] **Longest content first.** Design each template using its longest real page and its longest answer reply.
- [ ] **Landscape and iPad:** say what the page does (for example, a centred column with a maximum width). The screenshot run includes an iPad.

### 4.3 Every state, not just the first view

Each state needs a reference page and screenshots at SE in Safari and iPhone 11 in Safari:

- [ ] **All six questions** (`ts1`, `ts1b`, `ts2`, `ts3`, `ts4`, `ts5`): not answered; Yes with its reply; No with its reply and link; and Next tapped with nothing chosen. Every question is needed, because the replies have different lengths.
- [ ] **Results** (`tsum`): each of the three status messages, and each kind of row (Yes, No with "Get help", not answered).
- [ ] **Team finder** (`hv`, `s5-hv`):
  - nothing chosen;
  - area chosen;
  - team shown on the Contact details tab;
  - team shown on the Map tab;
  - opened as a side trip, with Done.
- [ ] **Side trips:** Done in place of Next on `hv`, `s5-hv`, `s5-2` and `s5-gmdp`.
- [ ] **Search:**
  - empty;
  - typing;
  - results;
  - no results;
  - listening for voice;
  - the message shown when scripts are off.
- [ ] **Add to Home Screen** (`a2hs`): the normal page, the "already on your Home Screen" state, and the other-Safari variant.
- [ ] **Overlays:** the enlarged picture (`step-c` to `step-h`) and "See an example" on question 5.
- [ ] **Video player:** every state, for Stage 2 and for Installing the App. Include:
  - `inst-3` with its 5 tasks at SE size;
  - a clip that is slow or fails to load;
  - the player with Reduce Motion on.
- [ ] **Every control** (buttons, list rows, answers, tabs, chips, links, drop-downs, the search field): normal, pressed, selected and keyboard focus.
- [ ] **Without scripts:** how pages look when JavaScript is off. The guide still works then, using `:target` links.

### 4.4 Dark Mode

The guide has Dark Mode today, and its accessibility statement promises it. Version 9 had no Dark Mode. Supply **one** of these:

- [ ] a full dark design: dark tokens, every template and state, and screenshots at SE and iPhone 11, with contrast checked; **or**
- [ ] David's written decision that the new design is light only for now, with the new accessibility statement wording.

### 4.5 Design tokens: one final CSS file

- [ ] **Colours:** every colour and gradient, light and dark, with what each one is for. This includes the values Version 9's colour table left blank (crimson, slate, green, amber), the player's green and amber, and the note backgrounds.
- [ ] **Glass:** the background opacity, blur, border and shadow, plus a solid fallback for when blur is not available.
- [ ] **Text styles:** font, weight, size, line height and letter spacing for each style, where it is used, and which styles are main reading text (17 px).
- [ ] **Sizes:** spacing, corner radii, shadows, tile sizes, button heights, row heights and layering order.
- [ ] **Motion:** durations and easing for every movement, and what changes with Reduce Motion.
- [ ] **Contrast:** the ratio for every text and background pair. This includes text on glass over the busiest part of the background, and the magenta stage label. Use WCAG AA: 4.5 : 1 for text, and 3 : 1 for large text and controls.

### 4.6 Components

For each component, give:
- its parts;
- its sizes at SE and at 16 Pro Max;
- the tokens it uses;
- every state and variant;
- its tap target size;
- what VoiceOver says (role and name).

Name the parts plainly. Claude Code will choose class names that fit the guide's existing code, so do not present mock-up class names as final.

- [ ] **Title box:** with and without the pill; the progress bar for each sequence (questions, NHS login steps 1–7, Stage 2 steps 1–6, Installing steps 1–4, accessibility statement 1–4); one-line and two-line titles; the longest title at SE size; each tile kind; the cover version.
- [ ] **Button panel:** Back | Contents | Next; with the hint line; Done; Finish; Start the guide (cover); Back | Contents only (Search); Done on Revision history.
- [ ] **The other components:**
  - cards;
  - list rows (each height);
  - info rows;
  - answer options;
  - Yes and No replies;
  - error message;
  - notes (amber, success);
  - tiles and logo tiles;
  - chips;
  - tabs;
  - drop-downs;
  - email button;
  - search field with microphone;
  - overlays;
  - every part of the video player.

### 4.7 The video player (Stage 2 and Installing the App), in full

- [ ] **States:** every state of the player, what starts and ends each one, and what is on screen in each.
- [ ] **Timings:** in milliseconds, with the formulas (lead-in, lift, reading time per message).
- [ ] **Data for each step:** tasks, short labels, full messages, notes, start and end times, clip and poster. Check that every time falls inside its clip.
- [ ] **VoiceOver:** the exact words it hears, and when (polite or assertive). Where focus goes when switching between the Tasks and Video views.
- [ ] **Keyboard:** Escape and the other keys, and the focus order.
- [ ] **Behaviour:** leaving the page while a clip plays; coming back; the first visit compared with later visits; turning the phone.
- [ ] **iPhone Safari:** the clip plays in the page, not full screen. Say whether the clips have sound, and how autoplay is handled.
- [ ] **The prototype code:** mark which behaviour is final, and which parts are for the prototype only (for example its own page router and the options that were not chosen).

### 4.8 Words

- [ ] Every page's final text, beside the current text. Include every state:
  - answer replies;
  - results;
  - error messages;
  - search messages;
  - player messages.
- [ ] Alt text for every picture, and a VoiceOver name for every button that shows only an icon.
- [ ] Every link target the current guide has is kept. List any link that changes, and why.
- [ ] Longest allowed length for titles (two lines at SE size), task labels and button labels.

### 4.9 Pictures, icons, fonts and clips

- [ ] **One table of assets:** file name, what it is for, size in pixels (@2x / @3x), file size, format, whether it is embedded or a separate file, licence or permission, and TEMPORARY or FINAL.
- [ ] **Icons:** SVGs that use `currentColor`, one named list.
- [ ] **Logos:** the official NHS mark and App icon, and the state of NHS identity permission.
- [ ] **Fonts:** weights, subset, and a check that every character in the words is included (for example ’ “ ” – — · £), with licences.
- [ ] **Clips:** codec, resolution, frame rate, length, file size, poster and sound, plus the privacy check result: made-up details only, checked by reading the text in the clip three times a second.
- [ ] **Size budget:** the trial file is about 1.56 MB today. Say how much the new design adds.

### 4.10 Targets for checking

- [ ] Screenshots named like the guide's own (`NN-pageid.png`), for each page at each size in 4.2, so they can be compared side by side with the Simulator screenshots on the repository's `iphone-shots` branch.
- [ ] A list of positions that must be identical on every page (title box, tile, title, button panel, Next button), in pixels, at each size.
- [ ] What may differ slightly (Safari's line breaks), and by how much.

### 4.11 Decisions

- [ ] One table of every decision. Show David's answer where he has given one. For each decision still open, give a default and the build step that needs it.

## 5. What not to do

- Do not change page ids, page order, navigation behaviour, the Sign-in check logic or the Health Visiting team data. Do not touch the Simple guide (`simple/`).
- Do not edit the repository. Claude Code builds it.
- Do not use outside links for fonts or images. Do not include real personal details or the source screen recordings.

## 6. Before you make the package

Reply first with:
1. the design changes since Version 9;
2. anything in section 4 you cannot supply, and why;
3. your questions for David.

## 7. Package format

- One zip, `early-years-vNN-handover.zip`, that unzips to `handover/early-years-vNN/` in the repository.
- `HANDOVER.md` is the entry point.
- Include an updated `CLAUDE-CODE-PROMPT.md` with the steps for David and the prompt to paste into Claude Code.
