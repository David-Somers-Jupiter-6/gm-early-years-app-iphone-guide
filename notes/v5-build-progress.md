# New design (version 5) – build progress

Source: `handover/early-years-v17/` (unzipped from `Updates/Handover 17/early-years-v17-handover.zip`; not yet committed).
`Updates/Handover 16/` is the full design archive. Its PRIVATE zip must never go into the repository.

## David's decisions (8 Dec 2026)
- Version numbers **5.00 onwards** (the handover's plan says 4.17–4.23: map 4.17 → 5.00, 4.18 → 5.01 … 4.23 → 5.06).
- Build **one step at a time**: 5.00 = Foundation only, then check in real Safari, report, and **wait for David's go-ahead**.
- Decision 13: the player's labels below 17 px are allowed **as drawn**.
- All other open decisions: **defaults** (HANDOVER.md section 9).

## 5.00 Foundation – status
- `scripts/make500.py` written (first draft, not yet run). It does the following:
  - New title box `header.eyt` before `.scroll` on 67 pages (not the cover). Its content comes from `reference/pages/NN-id.html`. The video pages keep 4.16's 8 steps for now (titles, "Step N of 8", bars 2·3·3).
  - Removes the old `.pbox` / `.tp-card` and `.strip` inside `.scroll`.
  - Heading is `h1.eyt-h tabindex=-1`, keeping 4.16's ids (`ts-q*`) and hidden `.vh` words.
  - Question bars keep the class `chk-steps`, with the spans as direct children (the paintDots script colours them).
  - Button panel restyled on the same `nav.bnav` markup.
  - The CSS layer is prefixed `#app#app#app` so it wins over 4.16's rules. Font tokens are renamed `--ey-head` / `--ey-body`, because 4.16 already uses `--font-head` / `--font-body`.
  - Montserrat embedded; tiers T1–T3; Dark Mode tokens; `html.home-ind` panel spacing.
- Next steps:
  1. Run `py scripts/make500.py releases/GM_Early_Years_App_iPhone_v4.16.html releases/GM_Early_Years_App_iPhone_v5.00.html`, then copy the result to `preview/index.html`.
  2. Check the frame positions against FRAME.md 3 at all 16 sizes.
  3. Run validate_site, check_javascript and check_iphone_sizes.
  4. Add the `CHANGELOG.md` entry, commit, push, then run the Safari screenshots and report to David.
- Not in 5.00 (later steps): page bodies, hint lines, the `.tight` / `.tighter` values for the new bodies, the cover's top, "Start the guide" wording, the new player, and retiring step-8 / step-12.
