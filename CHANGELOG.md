# Changelog

Changes to the published website. The guide's own revision history is on its last page.

## 7.07 (mock-up, from the 7.06 trial: Back and Next in every other section; Install the App in How to sign in's design) – 30 Dec 2026

David, 30 Dec: "yes please fix" (How to sign in and Check your NHS login), then "In the pending trial 706 and plan back next and text sizes, address and fix all the identified issues", and, of the button at the end of How to sign in: "can you change it so that it goes directly to the sign in troubleshooter?".

The rules are the ones Before you sign in got in 7.05 (`claude/PLAN_back_next_and_text_sizes.md` in the Project): Back goes to the last thing you saw; after Back the guide waits; a demonstration you go back to plays once more, then waits; Back from a list of choices goes to its question; Next reads Skip on a question with no answer.

- **How to sign in** (both ways of running) **and Check your NHS login**: Back from a step's first instruction (or its title) goes to the END of the step before, shown and waiting (it went to that step's start and played it again). After Back onto the box at the end of a step the guide waits (it moved on about 7 seconds later); the box reads "Tap Next to start step n". Back to an earlier instruction plays that instruction's part of the video once more, then waits before the next instruction (it played on). Back from the last screen goes to the end of the last step. A Back tapped while the video was still starting no longer leaves the video in the wrong place.
- **At the end of How to sign in**, "Still can't sign in? Get help" opens the Sign-in troubleshooter (it opened the Troubleshooting list). In the troubleshooter's own results it is not changed.
- **The Welcome, A handy tip and Find your team**: Back to an earlier line shows it finished and the guide waits (the next line typed again about 4 seconds later). Back on a finished screen shows the line before (it was a press that showed nothing, and 5 seconds later the guide moved on). Back from a part's first line, during a title, or on a question goes to the part before, whole and waiting (it played that part again). Back from A handy tip shows the Welcome whole, waiting (it moved on to Using this guide). A part you go back to is no longer "paused": it waits, with no Pause or Play button.
- **GM Early Years App Support**: its menu has Back only (Next opened Accessibility). The place of Next is kept, empty.
- **Install the App** is made again from How to sign in, as Check your NHS login was at 6.81: one page per step, the box at the end of each step asks if it worked, No shows what to try and a way to GM Early Years App Support, and it follows the same Back and Next rules. Its four videos, instructions and tips are not changed. Its last screen's large button is still Sign in, and still opens How to sign in. On the smaller iPhones its videos stay exactly the size they were (the steps are measured with the bar as it is on a step). **The words of its first screen and of its box are drafts.**
- Walked and right as they were: the Sign-in troubleshooter's first screen, NHS login Support, the later screens of Find your team (area, team, card), and Next then Back on every fixed page.
- Going forward by waiting is not changed in How to sign in or Check your NHS login: every block lasts what it did, and every step video is the size and in the place it was.

Text sizes are not changed in this build. Pictures of ten screens as they are and at Apple's sizes were made for David to judge first (`/home/claude/work` only; not in the repository).

Built by `scripts/make707.py` from `preview/index.html` (the 7.06 trial). Writes `preview/mockup-7.07.html` only. **On the website as a mock-up page from 30 Dec 2026, after David's yes to the pre-publish report ("Yes please"), so the step videos can be tried. The trial stays 7.06, live 6.22.** Checks: `scripts/check_back_next_steps.py` and `scripts/check_back_next_parts.py` (both fail on 7.06). `check_install_app.py` (the old question pages) fails on it by design.

## 7.06 (trial = mock-up 7.05 as it is: Back and Next in Before you sign in, and A handy tip with Back only; not a milestone) – 30 Dec 2026

David, 30 Dec: "Add the updates to the trial."

- **Before you sign in** follows the rules for Back and Next inside a section (7.05 below): after Back the guide waits; Back goes to the last thing you saw; an example always plays from its start; Back from a reply goes to its question; Next reads Skip on a question with no answer.
- **A handy tip**, opened from See examples, has Back only (7.04 below).
- Nothing else changes. Against the 7.03 trial, only Before you sign in and the Welcome differ; the other eight presentations and the guide's own pages are the same but for the version number and the history row (checked).
- The two mock-up rows of the revision history (7.04, 7.05) are one 7.06 row. Search words made again (the same words).

Built by `scripts/make706.py` from `preview/mockup-7.05.html`. Writes `preview/index.html` and `releases/GM_Early_Years_App_iPhone_v7.06.html`. Live stays 6.22.

Checks on the 7.06 trial file (Chrome's engine): `check_back_next_rules.py` 32 of 32; `check_routes_690.py` in full 23 of 23; `check_back_next.py` 20 of 20; `check_choose_again_703.py` 20 of 20; `check_tip_back_only_704.py` 33 of 33; `check_700.py` 40 of 40; `check_calm_693.py` 51 of 51; `check_welcome_smooth.py` 43 of 43; `check_welcome_tour.py` 136 of 136; `check_help_menu_685.py` 31 of 31; `check_702.py quick` 29 of 29; `check_troubleshooter_678.py` 144 of 144; `check_iphone_sizes.py` 1,632 screens, 0 problems, every value the same as mock-up 7.05; `check_javascript.py` 38 pass; `validate_site.py` 25 of 25; `webkit_shots.py --browser chromium` (the rehearsal of the WebKit pictures) 57 pages at five iPhone sizes, no problems. The checks of How to sign in, Check your NHS login and Install the App were not run again: those presentations are the 7.03 trial's, byte for byte but for the version number.

Published 30 Dec 2026 (commit `b106cdb`): the trial shows Version 7.06 and live shows 6.22 (both looked at after the deployment). GitHub's WebKit pictures (Safari's engine) of the published trial: success, 57 pages at five iPhone sizes, no script errors, no page that does not fit. Real-Safari photographs not taken (not a milestone). Mock-ups 7.04 and 7.05 went up with it as mock-up pages.

**Back and Next still to fix (measured 29 and 30 Dec, see `claude/PLAN_back_next_and_text_sizes.md` in the Project):** How to sign in and Check your NHS login (Back from a step's first instruction goes to the start of the step before; after Back the end-of-step box moves on again); Install the App (older design, to be rebuilt from How to sign in); the Welcome, A handy tip and Find your team (after Back the next line types again, or the screen moves on); **GM Early Years App Support's menu: Next goes to Accessibility** (found 30 Dec, by both ways in; a menu should have Back only). Text sizes: measured, a scale proposed, nothing changed yet.

## 7.05 (mock-up, from mock-up 7.04: Back and Next in Before you sign in, to the new rules; not on the trial) – 30 Dec 2026

David, 29 Dec: "Back and next buttons need to be fixed ... this is not an individual issue ... create a plan first." The plan (`claude/PLAN_back_next_and_text_sizes.md` in the Project) measured every section by tapping the real buttons and set out five rules. 30 Dec: "Create a mock-up, show me." This is stage 2 of the plan: Before you sign in, the pattern for the other sections.

- **After Back the guide waits.** What you went back to is shown finished and stays until you tap Next: no countdown on Next, no Pause, no typing cursor. (Before: in 26 of 30 places the guide moved on again by itself after 2 to 6 seconds.)
- **Back goes to the last thing you saw.** From the first screen of a part it goes to the last question of the part before, as you left it (your answer and its reply). (Before: the start of the part before, which played again.)
- **An example always plays from its start.** Next from the points starts it from the beginning, so the half where the details differ is no longer jumped over. Back from the question after it plays it once more, both halves, then it waits where it finishes.
- **Back from a reply goes to its question,** ready to answer again. (Before: it went past the question.)
- **Next reads Skip on a question with no answer** (How to sign in's style). It reads Next again once you answer.
- Going forward by waiting is as it was: every block lasts what it did; a right answer still moves on after 3.5 seconds.

Only `#bys-doc` changes. The other nine presentations and the guide's own pages are 7.04's but for the version number (checked).

New: `scripts/check_back_next_rules.py URL [BEFORE_URL]` (the rules by real taps; 32 of 32 on 7.05; 8 of 30 on 7.04, where it must fail). `scripts/audit/` (the programs that measured every section for the plan) and `scripts/map/` (the map of the trial, parked).

Checks on 7.05 (Chrome's engine): `check_back_next_rules.py` 32 of 32; `check_routes_690.py` in full 23 of 23; `check_back_next.py` 20 of 20; `check_choose_again_703.py` 20 of 20; `check_tip_back_only_704.py` 33 of 33; `check_702.py quick` 29 of 29; `check_iphone_sizes.py` 1,632 screens, 0 problems, every value the same as 7.04; `check_javascript.py` 38 pass; the scripts inside the presentations pass `node --check`; `validate_site.py` 25 of 25. Every question, reply and points screen of Before you sign in compared with 7.04 at four iPhone sizes (375 by 676, 375 by 548, 414 by 715, 440 by 763): 2,156 positions and sizes, none moved; every button at least 44. Not seen in Safari's engine.

Not published. Built and shown to David in the chat on 30 Dec 2026 with the pre-publish report, two pictures and a film of Back before and after; waiting for his answer. Mock-up 7.04 is also still waiting.

## 7.04 (mock-up, from the 7.03 trial: A handy tip has Back only; not on the trial) – 29 Dec 2026
- David (29 Dec): "if I go from the welcome page to see examples, that should only be allowed to go back. It shouldn't go forward, because it's going back to the previous page. It isn't consecutive." Built by `scripts/make704.py` from the 7.03 trial; only the Welcome (`#wel-doc`) changes, in the Professional look.
- **A handy tip is a side step from the Welcome, so the only way out is back**: there is no Next on it (its place is kept, empty; not greyed out), from the tip's title onwards; Back always returns to the Welcome (it used to step back through the tip's lines first); when the tip has been typed it waits (it used to carry on to Using this guide), and Pause goes, as on every waiting screen. A tap on the page still shows the whole tip at once.
- Calm is not changed (its tip is shown whole and has Next).
- **Asked, and left as it is**: on Using this guide, should the small pictures of the buttons in the lines be ringed as well as the real buttons? Advice given and accepted: no. One ring, on the real button: a second ring gives the eye two places to go, and a ringed picture looks as if it can be tapped.
- Checks, in Chromium: `scripts/check_tip_back_only_704.py URL` 33 of 33 on 7.04, at four iPhone sizes and in Calm (21 of 33 on the 7.03 trial, where it must fail). Also on 7.04: `check_700.py` 40 of 40 and `check_702.py quick` (against 7.00) 29 of 29, both changed for the tip with no Next (they test that there is none, and leave the tip to write itself to its end); `check_calm_693.py` 51 of 51; `check_welcome_smooth.py` 43 of 43; `check_welcome_tour.py` 136 of 136; `check_help_menu_685.py` 31 of 31; `check_choose_again_703.py` 20 of 20; `check_back_next.py` 20 of 20; `check_routes_690.py quick` 23 of 23; `check_iphone_sizes.py` 1,632 screens, 0 problems, every value the same as 7.03; `check_javascript.py` 38 pass; the 64 scripts inside the presentations pass `node --check`; `validate_site.py` 25 of 25. Not seen in Safari's engine (it cannot be installed in a cloud session).
- **Not published. Built and shown to David in the chat on 29 Dec 2026 with the pre-publish report; waiting for his answer.**

## 7.03 (trial = mock-up 7.02 with one fix: a choice you have come back from can be chosen again; not a milestone) – 29 Dec 2026
- David (29 Dec): "Make 702 the trial. I've also found a problem ... if you get to how can we help, if you select your Health Visiting team, and then before anything happens you go back ... If you then decide to select your Health Visiting team, then it freezes, you don't get the option. But you can select how to sign in. If you go back on that, and it does the same with how to sign in. So troubleshooting ... all three of them ... you can fix that when you add it to the trial. That'll be 7.03." Built by `scripts/make703.py` from mock-up 7.02. Live stays 6.22.
- **The fault, reproduced**: on How can we help?, choose a box, go Back, choose the same box again: nothing happens, and the box stays lit. Another box still works; come back from that and it is dead too. It happens when the guide is opened as a file (as David opened mock-up 7.02 from the chat), not on the website in Safari.
- **The cause**: a choice made inside a presentation is passed to the guide, and the guide went to the page by changing the page address; the page is shown when the address changes. Each time a page is shown the guide rewrites the address to name it. A viewer that shows a file does not allow that rewrite, and it failed silently: after Back the address still named the page you had left, so choosing that page again changed nothing, and nothing was shown. On the website the rewrite works, which is why it had never shown. The fault is as old as How can we help? (5.61): the trial 6.92 and live 6.22 behave the same way when opened as a file.
- **The fix** (the guide's navigation script only; no presentation is changed): (1) the address always names the page that is showing: where the rewrite fails, the address is set the plain way; (2) one function, `gmGo(id)`, for every move a presentation asks for: by the address where that changes it, as before, and straight to the page where the address already names it or cannot change; (3) the thirteen places that set the address use it: the choices on How can we help? and the other menus, Contents from inside a presentation, the links in How to sign in, Find your team, Check your NHS login and Install the App, the end of Before you sign in and of the troubleshooter. On the website nothing behaves differently.
- **As a trial**: the mock-up rows 6.93 to 7.02 of the revision history are one row; Search's words were made again (the same as 7.02's). Everything in mock-ups 6.93 to 7.02 is now on the trial: the Calm look; How to sign in with each instruction first, then its video; Check your NHS login starting with the Open NHS login button; the green call button; the Welcome in three parts with See examples and Skip the introduction; no highlight box, the fact first, and the "Have these ready" list.
- Checks, in Chromium: `scripts/check_choose_again_703.py URL` 20 of 20 on 7.03 (real taps, three ways of opening the guide: as on the website; as a file, where the address cannot be rewritten; and with the address made to name a page that is not showing), 11 of 20 on 7.02 (each choice opens the first time and does nothing the second, as David found); all on the trial file: `check_routes_690.py` in full 23 of 23; `check_back_next.py` 20 of 20; `check_702.py` against 7.00 29 of 29 (17 sizes: every step video the same size, every kept line breaking where it did); `check_700.py` 41 of 41; `check_calm_693.py` 51 of 51; `check_welcome_smooth.py` 43 of 43; `check_welcome_tour.py` 136 of 136; `check_help_menu_685.py` 31 of 31; `check_complete_688.py quick` 35 of 35; `check_text_first_699.py --steps 1,2 --clips clips` 42 of 42; `check_demo_676.py` 46 of 46; `check_reopen_675.py` 10 of 10; `check_visit_677.py` 10 of 10; `check_troubleshooter_678.py` 144 of 144; `check_check_nhs_681.py quick` 49 of 49; `check_do_first_696.py quick` 27 of 27; `check_iphone_sizes.py` 1,632 screens at 16 sizes, 0 problems, every value the same as 7.02; `check_javascript.py preview/index.html` 38 pass, and the 64 scripts inside the ten presentations pass `node --check`; `validate_site.py` 25 of 25; `webkit_shots.py --browser chromium` (a rehearsal of the pictures GitHub takes after the push): 57 pages at five sizes, no problems. The ten presentations are, byte for byte, 7.02's with the version number changed (asserted by the build script).
- **Not checked**: the Claude app's own file viewer cannot be run here: the fault was reproduced by refusing the address rewrite, which gives exactly the behaviour David described. Real Safari itself (no photographs: not a milestone).
- **Published 29 Dec 2026** (commit `f2bddd2`). Checked afterwards: the trial shows Version 7.03, live still shows 6.22, the mock-up 7.02 page shows 7.02. **WebKit pictures (Safari's engine, on GitHub's Linux machine) of the published trial: 57 pages at five iPhone sizes, success, no page that does not fit, no script errors**; the fact-first Welcome and How to sign in break their lines in WebKit as they do in Chromium at 375 wide. They are on the `iphone-shots` branch under `webkit-trial/`.

## 7.02 (mock-up, from mock-up 7.00: no highlight box; the thing to know comes first, in bold; a short list of what to have ready; not on the trial) – 29 Dec 2026
- David (29 Dec): "Does the highlight look professional? ... we really need to know certain text, certain bits of information that the user really does need to know ... the whole point of why the text is typed, is that if it's just text, people don't read it. They'll just scan it ... Do you think the bold is enough? And the highlight will never look professional ... Can you come up with something that looks professional?" He was sent four ideas as pictures (7.01, below) and chose **D**. Built by `scripts/make702.py` from mock-up 7.00. The trial is 6.92 and live is 6.22. **Built and shown to David on 29 Dec 2026 (pictures, a film and the page itself in the chat). He answered "Make 702 the trial": it went on the website the same day as a mock-up page, with the 7.03 trial that is built from it.**
- **The idea**: carers scan, so write for the scanning. The thing to know comes first, as a short bold line of its own; the detail sits under it, quieter. A carer who reads only the bold lines has still read the facts. Nothing is added to the page: no box, no fill, no colour.
- **No highlight box anywhere in the Professional look.** In the Welcome, Find your team, Before you sign in, How to sign in, Check your NHS login and Install the App, a key word or the name of something to tap is plain bold, in its line's own ink (it was an amber-lined box). So is "tap Next" / "tap Done" in the line above the buttons.
- **How to sign in's first screen** (3 things to know): "**7 short steps** / Watch each one, then do the same on your phone.", "**Each step moves on by itself** / Tap Pause if you need more time." (the troubleshooter: "**We ask if each step worked** / Tap Yes or No."), and then a white box, "**Have these ready**", with two ticked rows: "Your Activation Link text" and "Your NHS login email and password". Still typed: the fact first, then its detail; each tick arrives with its row; "When you're ready, tap Next to start." comes last, as before. It was three sentences with one boxed phrase in the middle of each. These words are in every look (this screen has one set of words); Dark cinema shows the facts in its light letters.
- **The Welcome** (Professional only): "**Help to sign in** / This guide helps you sign in to the GM Early Years App on your iPhone.", "**One step at a time** / We'll guide you, with help whenever you need it.", "**Use another screen if you can** / Read this guide there, and sign in on your iPhone." with See examples under it, and Skip the introduction, as in 7.00. **A handy tip**: "Use another screen", "Any screen will do", "Sign in on your own iPhone", "Only have your iPhone?", each with its line under it. Calm and Dark cinema keep the words they had.
- The fact is the point's own size (20 px on David's iPhone, 17 px on the SE in Safari); the detail is 17 px everywhere, in a quieter ink (#44545F on the light page, about 7.5 to 1). Read aloud, a point is "The fact. The detail."
- **Steps and the other screens are not reworded**: on How to sign in's steps, Check your NHS login, Install the App, Find your team, Before you sign in and Using this guide, the same words are bold where they were boxed. Whether those screens should also lead with their facts needs David's words first.
- **Nothing else changes size or place, by construction.** Bold letters are wider than the letters they replace, each by its own amount, and a wider word can break a line in a new place; then a line of words, or a step's video, changes size. (Tried first: bold alone changed Check your NHS login's video at 375 x 647 and made the words 1 px smaller on four screens.) So each word of each bold key word is set to exactly the width it had: a small script in each presentation measures it in the browser that is showing it and sets its letters closer by the difference (between a hundredth and a twenty-fifth of a letter's height; not seen). Measured against 7.00 at 17 iPhone sizes: 272 step videos the same size; 1,411 lines of words that were kept all break where they did; 1,573 bold key words sit where the boxed ones sat and none is wider.
- **One size change, for the better**: the Welcome's fuller first screen no longer decides the size of the Welcome's words (it tightens its own spacing first), so Using this guide's lines are 21 px again at 375 x 635 and 375 x 647 (they were 20 px in 7.00 and 21 px before it). On the SE in Safari they stay 18 px.
- In the Calm look the other five presentations lose the box too (Calm is Professional with a flat background there); the Welcome in Calm is as it was. Dark cinema keeps its yellow highlighter everywhere.
- Search has the Welcome's new words ("One step at a time.", "Any screen will do." ...).
- Checks, in Chromium (Safari's engine cannot be installed in a cloud session): `scripts/check_702.py URL BEFORE_URL` 29 of 29 on 7.02 (17 sizes, about 12 minutes), and it fails on 7.00 (1 of 6, then it stops, as it should); `check_700.py` 41 of 41 and `check_calm_693.py` 51 of 51 (both now take the Professional Welcome's new words and bold key words when `PRES.lead()` is true; `check_700.py` still passes on 7.00); `check_demo_676.py` 46 of 46 (its test of the opening now asks for three points that start with their facts; 46 of 46 on 7.00 too); `check_troubleshooter_678.py` 144 of 144 (it takes either wording of the opening's second point); `check_welcome_smooth.py` 43 of 43; `check_welcome_tour.py` 136 of 136; `check_help_menu_685.py` 31 of 31; `check_back_next.py` 20 of 20; `check_routes_690.py quick` 23 of 23; `check_complete_688.py quick` 35 of 35; `check_text_first_699.py --steps 1,2 --clips clips` 42 of 42; `check_reopen_675.py` 10 of 10; `check_visit_677.py` 10 of 10; `check_check_nhs_681.py quick` 49 of 49; `check_do_first_696.py quick` 27 of 27; `check_iphone_sizes.py` 1,632 screens at 16 sizes, 0 problems, every value the same as 7.00; `check_javascript.py preview/mockup-7.02.html` 38 pass, and the 64 scripts inside the ten presentations pass `node --check`; `validate_site.py` 25 of 25. `check_team_card_next.py` is out of date (it asks for the card's old line "tap Next to sign in"; it fails the same four tests on 7.00); the line itself, "When you're ready, tap **Done** to go back.", is on one line at its four sizes. `check_highlight_694.py` now differs by design (it compares each letter's place inside a boxed word).
- **Seen on the smallest iPhone** (SE in Safari, 375 x 548): the Welcome's first screen is the fullest screen now, so there it uses all three of its tighter spacings and the Skip box shows its title only, without "Go straight to How can we help?" (46 px tall; it was 64 px with both lines in 7.00). At 375 x 635 it uses the first tighter spacing. Every other size is untouched. Nothing is under 17 px anywhere.
- The white "Have these ready" box arrives about a third of a second before its heading starts to type, as each point's sign does.
- **For David to judge**: the words themselves (they are drafts); whether "Have these ready" should name more than the two things; whether the first screens of Check your NHS login and Install the App, Find your team and Before you sign in should lead with their facts in the same way.

## 7.01 (pictures only: four ways to show what matters without a highlight; not built) – 29 Dec 2026
- Sent to David as pictures of How to sign in's first screen at his iPhone's size, each beside 7.00: **A** bold only (the same sentences, key words bold, no box); **B** bold on quieter words (the rest of the sentence in a lighter ink, so the bold stands out more); **C** the fact first (each point starts with its fact as a bold line, the detail under it); **D** the fact first with a short list (C, with what to have ready as a ticked list in a box of its own). Also a step screen with the names of things to tap in bold, the Welcome in idea C, the smallest iPhone, and a film of the first screen being typed, 7.00 beside idea D.
- What apps do (ten iOS welcome screens that list key points, looked up on Mobbin): eight use a short bold line with a quieter line under it; none uses a highlighter or boxes.
- Recommended C with D's list. **David chose D.**

## 7.00 (mock-up, from mock-up 6.99: everything that was waiting, in one: the iPhone-green call button, and Calm's words on the Welcome in the Professional look; not on the trial) – 28 Dec 2026
- David (28 Dec): "I think things are getting out of step. So can you do the next mock-up, which is 7.0, and in that mock-up we'll have the change to the tap to call icon, the iPhone call icon, also the professional skin that needs to have the calm text, which is the welcome ... you should still be able to see the text being written and highlighted, but it's using the calm words ... the handy tip is something that the user would need to select. In other words, it removes another screen ... just put those two changes through so that they're in one thing." Built by `scripts/make700.py` from mock-up 6.99, so it also holds 6.99's How to sign in (every step: the instruction first, then the video). **7.00 is the number David gave this mock-up; it is not the rebuild that "version 7" used to mean.** The trial is 6.92 and live is 6.22. **Published as a mock-up page on 28 Dec 2026, after David's yes ("Yes, please") to the report his skill asks for.**
- **The call button** (shown to David as 6.97, never published). On your Health Visiting team's card the sign is the iPhone's own green, R52 G199 B89 (#34C759), the value Apple publishes for its system green, with a rounded white handset drawn for the guide (two round ends, a curved grip), 28 px in the 46 px sign. It was the guide's own blue-green with the angular handset from Google's Material icons. Apple's rules (read 28 Dec): a colour and a white handset on green are free to use; Apple's own artwork (the Phone app's icon, the handset from SF Symbols) is not, so the handset is our own drawing. Nothing moves: the sign, the tile, the Maps tile, the title and Done are where they were at 375 x 676, 375 x 548, 414 x 715 and 440 x 896. "Tap to call" keeps its darker green (the sign's green is too light for words). The ticks under "They can" and Done keep the guide's own green, so the card shows two greens.
- **The Welcome in the Professional look now uses the Calm look's words** (pictures 6.98). Three parts instead of four: Welcome, Using this guide, How can we help?. The Welcome has a third line, "If you can, read this guide on another screen and sign in on your iPhone.", with **See examples** under it, and **Skip the introduction** (Go straight to How can we help?). A handy tip is no longer a part: it opens only from See examples.
- **It is still Professional**: every line is typed and its key words boxed, the signs, the background and the roll of the title are as they were. Skip the introduction is there from the first moment. See examples comes when its line has been typed and boxed. A handy tip, opened from See examples, is typed too, with Pause, and then goes on to Using this guide by itself; Next is the next line, Back the line before, and Back at its first line is the Welcome again, whole. (In Calm the tip still shows whole and waits.)
- The words are one size on all the Welcome's screens, the largest that fits the fullest one, and the third line makes the Welcome the fullest. So on three small sizes they are a little smaller than before: 18 px on the SE in Safari (was 20), 20 px at 375 x 635 and 375 x 647 (was 21). 21 px everywhere else, including David's iPhone (375 x 676). Never below 17 px.
- A line's last two words, and the App's name, are now kept together in Professional as in Calm, so one line breaks better: "Tap Pause to stop and read. Tap it again to / carry on." (was "... to carry / on.").
- **Calm is not changed. Dark cinema is not changed** (four parts, the tip as Part 3). Changing the look between Dark cinema and Professional in Settings now loads the Welcome again, because the two have different parts.
- **Not changed, seen while doing it**: on How can we help? the last small bar is empty in every look; in Professional the small bars' colours follow their place (pink, blue, violet), not their part's own colour as in Calm.
- Checks, in Chromium (Safari's engine cannot be installed in a cloud session): `scripts/check_700.py URL BEFORE_URL` 41 of 41 on 7.00 (it plays the Welcome for real), and it fails on 6.99 (8 of 18 in its quick run); `check_calm_693.py` 51 of 51 on 7.00 (its three tests of "Professional as it was" now ask for the new Professional Welcome); `check_welcome_smooth.py` 43 of 43, `check_help_menu_685.py` 31 of 31, `check_welcome_tour.py` 136 of 136, `check_back_next.py` 20 of 20, `check_routes_690.py quick` 23 of 23, `check_complete_688.py quick` 35 of 35 (`check_welcome_smooth`, `check_help_menu_685`, `check_back_next`, `check_routes_690` and `check_complete_688` named the Welcome's parts by number; they now find them by name, `PRES.titles()`, and take the old numbers when a version has no such hook); `check_text_first_699.py --steps 1,2 --clips clips` 42 of 42; `check_highlight_694.py` against 6.99: 15 of 16, and its one difference is the Welcome's new third line (it now names the presentations that differ: only `wel`); the other five presentations are letter for letter and video for video where they were at 17 sizes; `check_iphone_sizes.py` 1,632 screens, 0 problems, value for value the same as 6.99; `check_javascript.py preview/mockup-7.00.html` 38 pass, and the 58 scripts inside the ten presentations pass `node --check`; `validate_site.py` all 25 checks (live 6.22).
- **How can we help? and Contents** (David: "the how we can help screen is now different to the contents page ... have a think"): thought through, nothing built. They are two menus for the same places, drawn two ways. Put to David: one menu (the Contents button opens How can we help?, which gains Support Contacts, and the rarely used pages go behind one More row).

## 6.99 (mock-up, from mock-up 6.96: How to sign in, every step, instruction first then the video, with shorter pauses; not on the trial) – 28 Dec 2026
- David (28 Dec): "the text should go first ... for the how to sign in video, the text is being shown at the same time that the video is being displayed. So people can't focus on two things at the same time ... for the first page, I think that's not bad. It does seem to wait. I don't know whether the timing could be checked to see if you could make it any better. I don't want a huge pause ... for the second one, where NHS login starts, basically the text is at the same time as the video. So that would be wrong." Built from mock-up 6.96 by `scripts/make699.py`; `#hsi-doc` only (How to sign in, and the troubleshooter, which plays the same steps). The trial is 6.92 and live is 6.22. **Published as a mock-up page on 28 Dec 2026 together with 7.00, which holds it, after David's yes.**
- **Every step is instruction first, then the video** (6.95 did step 1 only). Each instruction is typed and its key words boxed while the video waits on a still picture; then the video plays that instruction's part while the words hold still; then the instruction is ticked and the next one is typed. Measured by playing each step and reading the screen every 45 ms: on 6.96 the words and the picture changed together for 2.9 s of step 2 (1.4 to 4.5 s in each of steps 2 to 7); on 6.99, never.
- **The pauses are cut to what the eye needs.** Each part of a video now starts 0.1 s before its first change (the gold box), not on the 0.3 to 0.6 s of still picture it used to open with, and stops 0.2 to 0.6 s after its last change. The beat between the boxed words and the video is 0.5 s (was 0.8 s), but the video never starts before the line can have been read at 0.3 s a word, nor before a tip under the line can have been read. From the words being done to the video moving is 0.6 s on every instruction (on step 1 it was 0.9 to 1.4 s).
- **Step 1**: 17.4 s (was 21.3 s). Every still moment is under a second (they were 1.2 to 2.6 s). Its last part stops 0.9 s after the sign-in page has opened; the recording runs on for 1.7 s more of the same picture, which is no longer played.
- **Steps 2 to 7 take longer than they did**, because the reading and the watching no longer overlap: 13.7, 27.1, 26.2, 14.1, 33.1 and 20.9 s (were 8.5, 17.6, 16.5, 8.4, 23.6 and 14.2 s). The seven steps together: 152 s (were 110 s), before the 9 s box after each.
- While an instruction is typed the video goes to the picture its part starts from (the same picture as the one it stopped on), so it starts at once when the words are done. The step's first picture stays over the video until the video is really moving.
- The pictures at every join were compared frame against frame (the first picture and where the video starts; where a part stops, a tenth of a second on, and where the next starts; step 1's short end and its real end): the same, so no join is seen.
- **Not changed**: the recordings, the words, the sizes and places of everything (73,039 letters and every video at 17 iPhone sizes are where they were in 6.96), the box at a step's end, Next, Back, Pause, Watch again, Watch slowly, the troubleshooter's questions. Check your NHS login and Install the App still type while their videos play.
- **For David to judge**: step 5 (Trust this device) waits 6.2 s before its video, 3 s of it with nothing changing, so that the tip "Not asked to trust this device? That's fine. Tap Next." can be read first; in step 6 the gold box rests on the phone number for 2.8 s (that is in the recording); step 6's third instruction is "Tap the code box ...", but its video first shows the text with the code arriving (as before; it shows more now that the words come first).
- Checks, in Chromium (Safari's engine cannot be installed in a cloud session): `scripts/check_text_first_699.py URL BEFORE_URL --clips clips` 88 of 88 (on 6.96 it fails at once, 1 of 6, and stops, as it should); `check_highlight_694.py` 16 of 16; `check_reopen_675.py` 10 of 10; `check_visit_677.py` 10 of 10; `check_troubleshooter_678.py` 144 of 144; `check_back_next.py` 20 of 20; `check_routes_690.py quick` 23 of 23; `check_demo_676.py` 46 of 46, and 46 of 46 on 6.96 (seven of its tests asked for the video to be playing two seconds into a step: they now accept a step that is typing its first instruction with the video resting on its starting picture). `check_text_first_695.py` no longer applies (it asks for steps 2 to 7 to play as they did). `check_iphone_sizes.py`: 1,632 screens at 16 sizes, 0 problems, every value the same as 6.96.
- **Numbers**: 6.97 was the call button on the Health Visiting team's card (built and shown to David, not published, not in this build); 6.98 was pictures only: the Professional look carrying the Calm look's words on the Welcome (the only place the two looks' words differ): a third line with See examples under it, Skip the introduction, three parts not four, A handy tip opened from See examples. It fits one screen at all 17 sizes; the Welcome's words are 18 px on the SE in Safari (20 px today) and 20 px at 375 × 635 and 375 × 647 (21 px today), unchanged elsewhere. Not built into the guide; David has not decided.

## 6.96 (mock-up, from mock-up 6.95: Check your NHS login, step 1, the line and the button first; not on the trial) – 28 Dec 2026
- David (28 Dec): "the first step is opening the NHS login page ... how do we show that in the video? ... do we even try, or do we just launch the NHS login page? ... click the link below to open the NHS login sign-in page. Below that line, we show the NHS login link button ... then display the NHS login page in the video display on the right ... and on the left ask did it show this screen, yes, no, watch again, watch slowly ... Create a mock-up that does that. Have we done this yet?" Built from mock-up 6.95 by `scripts/make696.py`; `#cnl-doc` only. The trial is 6.92 and live is 6.22.
- **What was already there** (since mock-up 6.81, and on the trial): the second half. At the end of step 1 the NHS login page is on the phone and the box asks Does it show this screen? with Yes, No, Watch again and Watch slowly.
- **What was wrong with the first half**: step 1 began by playing its video (a blank white phone for 1.4 s, then the NHS login page) while "Tap Open NHS login" was typed beside it, with no button on the screen. The button only came afterwards, inside the box.
- **Now, first screen**: no video and no phone. The line is typed across the page, "Tap Open NHS login. It opens the NHS login sign-in page.", its tip about the box about cookies under it, then the real button, Open NHS login, ringed. Nothing moves on by itself, and there is no Pause.
- **Then**: tapping the button opens NHS login in a new tab and puts the guide on the question in the same moment, so it is waiting when the carer comes back: the NHS login page on the phone, and the box "Your turn / Look at the page that opened. / Does it show this screen? / Yes No / Watch again / Watch slowly". Next on the first screen goes to the question as well. Back from the question is the button again.
- The box no longer has a second Open NHS login button, so on every iPhone it is now the same size and in the same place as every other step's box (it was 11 px taller at most sizes, and on the iPhone SE it had dropped Watch slowly to make room).
- Watch again and Watch slowly play the clip beside the line, as on the other steps. The clip is the old one without its blank start (`clips/g-nhs-1f`, 5.0 s), so the phone never shows a blank page.
- No film of the tap: the real button is on the page, and a picture of a button beside it would give two things to tap.
- Checked in Chromium (Safari's engine cannot be installed in a cloud session): `check_do_first_696.py` 95 of 95 (the walk at 375x676, 375x548 and 414x715; the first screen fits and every video is the size it was at 16 iPhone sizes; on 6.95 its first seven points fail and it stops, as it should). Title, ring, line, Back, Next and Contents measured in the same place on the first screen, step 1, step 2 and step 2's question at 414x715, 375x676, 375x548 and 430x740, and unchanged from 6.95; no sideways scroll. `check_check_nhs_683.py` 20 of 20, `check_check_nhs_681.py` 49 of 49, `check_nhs_rework_684.py` 27 of 27 (375x676; the first two now know step 1's new start), `check_back_next.py` 20 of 20, `check_routes_690.py` quick 23 of 23, `check_javascript.py` no failures. Looked at in Professional, Calm and Dark cinema, and at an iPad's size. Not checked: real Safari; the NHS login website itself (blocked here: the check sees the button ask for the right address); what Safari does with the guide's tab while NHS login is open.

## 6.95 (mock-up, from mock-up 6.94: How to sign in, step 1, instruction first then video; not on the trial) – 26 Dec 2026
- David: "it's writing the text and then playing the video. People have only got one focus, so it needs to write the text then play the video, not both. So they read the text and go, oh, I can understand that bit, and then look at the video and go, oh, I see what's going on." He agreed to a mock-up on one step. Built by `scripts/make695.py`; writes `preview/mockup-6.95.html` only. The trial (6.92) and live (6.22) are not changed.
- **How to sign in, step 1 only (Open your Activation Link).** Each instruction is typed, and its highlight drawn, while the video waits on its picture. After a short beat (0.8 s) the video plays that instruction's part and the words hold still. Then a breath (0.3 s), the instruction is ticked, and the next one is typed. Never both at once. Steps 2 to 7 play as they did, so the two ways can be compared one after the other.
- The video is the same 16.0 s recording. Step 1 now takes 21.3 s: the three waits add 8.5 s, and 3.2 s of still picture at the end of the first two parts is left out (the picture where each part stops and where the next begins are the same, compared frame against frame).
- The last instruction is ticked when the video has ended (it was 0.45 s before the end).
- Back, Next, Pause, Watch again, Watch slowly and the troubleshooter's question work as before: Next goes to the next instruction, typed and waiting, and then its part of the video plays.
- Nothing changes size or place: the letters and the videos of all six presentations are where they were in 6.94.
- Check: `scripts/check_text_first_695.py URL BEFORE_URL` plays step 1 for real and reads the two clocks every 45 ms: 28 of 28 (it fails on 6.94). Checked in Chrome's engine only.

## 6.94 (mock-up, from mock-up 6.93: the highlight in the Professional look, not on the trial) – 26 Dec 2026
- David: "when configured in settings professional mode, the highlight, instead of just a bland yellow highlight, can you make it a box, an amber lined box, and then the center of the box ... the opacity dial down so it looks really modern ... make it look really cool ... Just the highlight first, and then we'll discuss how we're going to do the rest." Built by `scripts/make694.py`; writes `preview/mockup-6.94.html` only. The trial (6.92) and live (6.22) are not changed.
- **In the Professional look every highlighted word or phrase is an amber-lined box with a see-through amber centre and rounded corners**, in the six presentations that have typed words: the Welcome, Find your team, Before you sign in, How to sign in, Check your NHS login and Install the App. In How to sign in the box round a button's name now echoes the gold box round that button in the video.
- How it arrives: as before, the line is typed first; then the see-through amber sweeps across the words with a brighter leading edge; when it reaches the end the amber line comes in round it and a soft ring spreads out once. With Reduce Motion the box is simply there.
- **Nothing changes size or place.** The box takes its side room from the word space, and it is as tall as the letters, not the whole line, so boxes on two lines never touch. A full stop or comma straight after a box is drawn 1.2 px to the right so the line never touches it. `scripts/check_highlight_694.py URL BEFORE_URL` compares every letter of every typed line, and every video, with 6.93: 72,750 letters at 17 iPhone sizes, all where they were.
- Two things were tried and dropped because they moved a line break: real room after the box (0.06 em) broke "Read each step, then do it." differently at 375 wide; a 1.2 px margin before the full stop (with its opposite after) made the opening of Install the App drop from 18 px words to 17 on the iPhone SE.
- Find your team's card: "tap **Next**" in the line above the buttons is the same kind of box (it was a yellow chip; same size).
- Not changed: Dark cinema keeps its yellow highlighter; the Calm Welcome keeps its bold (the other presentations in Calm get the box, as they follow Professional); the typing caret, the yellow ring on Next and the yellow tour names are as they were.
- Check: 16 of 16 (it fails on 6.93). Contrast of the words in a box with the page: 13.2:1 or better. Checked in Chrome's engine only; the box's corner fix for full stops needs Safari 15.4 or later (older iPhones: the box still shows, the full stop sits closer).

## 6.93 (mock-up, from the 6.92 trial: a fourth look, Calm, not on the trial) – 25 Dec 2026
- David, after the three pictures of Welcome ideas (6.91): "Add a new setting which is calm with the changes that you've suggested, using A with C ... so that it doesn't automatically display the handy tip page ... add a button that's something along the lines of examples ... And I like that skip the introduction as well." Built by `scripts/make693.py` from the trial; writes `preview/mockup-6.93.html` only. The trial (6.92) and live (6.22) are not changed.
- **Settings > Look has a fourth choice, Calm** ("Plain, with less movement"), between Professional and Classic pages. It is kept on the iPhone like the others (`gmey-skin` = `calm`). Calm is Professional plus a marker (`<html data-skin="pro" data-calm>` on the guide and on every presentation), so every Professional rule still applies and nothing changes size. The Settings page is a little tighter so four looks fit one screen on every iPhone.
- **In Calm, everywhere:** one flat background, no coloured glow, behind the fixed pages and all ten presentations (colours only; in Dark Mode the fixed pages are one flat dark colour).
- **In Calm, the Welcome** (idea A with idea C):
  - three parts, not four: Welcome, Using this guide, How can we help? (the bar reads Part n of 3, three bars in the parts' own colours);
  - the first screen has a third line, "If you can, read this guide on another screen and sign in on your iPhone.", with a **See examples** button under it. The button opens A handy tip as a page: all four lines at once, no Pause, it waits. Back goes to the Welcome with all its lines; Next goes on to Using this guide. The tip is never shown by itself;
  - **Skip the introduction** (a box under the lines, there from the start) goes straight to How can we help?;
  - each line appears whole in its place: no typing, no caret, no rise, and earlier lines are not dimmed. Bold in place of the yellow highlighter. Plain signs in one tint. A name is never split over two lines and no word is left alone on a last line (the App's name, "step by step", and the last two words of a line are kept together);
  - between parts nothing slides, rolls or is drawn again: the title's words, its number and the body change with a fade; the ring, the line under the title and the bar stay.
- **Not changed:** the other three looks (same words, parts and timings as the trial). In Calm, the other presentations (Find your team, Before you sign in, How to sign in and the rest) have the flat background only: their words are still typed with the highlighter. To be agreed with David, one presentation at a time.
- Changing the look to or from Calm in Settings loads the Welcome again there and then, so it is ready before it is next opened.
- Check: `scripts/check_calm_693.py URL [quick]`: 51 of 51 on 6.93 at 17 iPhone sizes (it fails on 6.92). Contrast of the words on the Calm Welcome: 8.2:1 to 14.8:1.

## 6.92 (trial, not a milestone) – 25 Dec 2026
- David: "update the latest version to the trial. This is not a milestone." The trial is mock-up 6.90 as it is; the trial before was 6.79. Built by `scripts/make692.py`. Live stays 6.22.
- 6.91 is the number on the picture of three ideas for the Welcome (A calm flat page, B one white panel, C shorter with Skip). Pictures only; nothing built; David has not chosen yet.
- New on the trial since 6.79 (each has its own entry below): Back, Done, Finish and Contents lead to the right place from every way in, and the Contents page follows How can we help? (6.90); one menu design for How can we help?, Support Contacts, the troubleshooter, App Support, Troubleshooting and Getting set up, the 6.85 boxes design David chose (6.85, 6.88); the NHS login pages follow NHS login's own help, and Check your NHS login has five steps in How to sign in's design (6.81, 6.83, 6.84); the Welcome is one smooth page (6.82); Back and Next follow the trail of pages (6.80).
- Revision history: the mock-up rows 6.80 to 6.90 are one row. Search words made again (no change).
- Not a milestone, so no real-Safari photographs. The WebKit pictures (Safari's engine) run by themselves on a trial push.

## 6.90 (mock-up, from 6.88: the Contents page and where every button leads, not on the trial) – 25 Dec 2026
- David chose the 6.85 design ("let's go with 685") and asked for the whole site to be reviewed: every link, where Back and the ends of How to sign in and the troubleshooter lead, the Contents page ("seems to be wrong now ... how you get there, links and returning to it isn't always quite clear"), and "starting things and going back". He suggested mapping the structure first. The map is `notes/structure-map.md`. Built by `scripts/make690.py` from mock-up 6.88 (the whole guide in the 6.85 boxes design). The trial is 6.79 and live is 6.22.
- **How it was checked:** every route walked with real taps (Start the guide, the cards, Back, Next, Done, Contents), from the cover, How can we help?, Contents, Troubleshooting and pages opened by their address. Ten things landed wrong. All ten are put right, against four rules: Back goes one step back along the way you came; Done, Finish and Next at the end go back to the menu you chose it from; Contents opens from anywhere and Back on it puts you exactly where you were; the same name leads to the same place.
- **Put right:** (1) How can we help? > Contents > Back started the Welcome again from part 1; (2) GM Early Years App Support's Done always went to Support Contacts, even from Getting set up, and Back then bounced between the two; (3) Contents > Your Health Visiting team opened a different version from the one on How can we help? (its card led on to How to sign in); (4) on the list of teams, Next with no team chosen left Find your team: now the choices ask to be tapped; (5) after Contents > Back, Back on App Support's first screen went to Contents; (6) How to sign in's Finish went to the cover unless opened from Contents, Search or How can we help?: now the nearest menu you came through; (7) the troubleshooter's Finish went to the cover: now Troubleshooting, where you chose it; (8) Before you sign in: Back on its first screen showed an opening screen you never came through: now it leaves; (9) a page opened by its address went Back along the old page order (Troubleshooting > How to sign in): now its place in the map; (10) Search listed Your Health Visiting team twice.
- **The Contents page** (every look but Classic pages, which keep their own list): the same order, names, signs and lines as How can we help?. Start here: Your Health Visiting team. The guide in 3 stages: 1 How to sign in, 2 Troubleshooting, 3 Support Contacts. More: Welcome, Cover page, Accessibility, About this guide, two by two. The rows are larger and show their lines (they were 44 px rows with the lines hidden and a third of the page empty).
- All 322 links inside the guide lead to a page that exists. Links to other websites (NHS login, email, phone, maps) were not opened again; the NHS login ones were checked on 23 and 24 Dec.
- **Not changed, for David to decide:** the cover still lists How to sign in, Troubleshooting, Support Contacts; Start the guide always plays the Welcome from part 1; on How can we help? and Support Contacts, Next takes the first choice; Accessibility > Next runs on through About this guide and its pages.
- Checked in Chromium: `check_routes_690.py` 23 of 23 at 17 iPhone sizes (5 of 21 on 6.88, as it should fail there); `check_back_next.py` 20 of 20 (its Finish test now expects Troubleshooting); `check_iphone_sizes.py` 1632 checks, 0 problems; `check_complete_688.py` 35 of 35; `check_help_menu_685.py` 31 of 31; `check_troubleshooter_678.py` quick 57 of 57; `check_classic_pages.py` 29 of 29; `check_welcome_smooth.py` 43 of 43; `check_headings.py` at 375x548 and 414x715, 0 problems; `check_javascript.py`. Every route was then walked a second time in 6.90 and read line by line. Not checked: real Safari or Safari's engine.

## 6.88, 6.89 (mock-ups, the whole guide in one menu design, not on the trial) – 24 Dec 2026
- David, after the three ideas: "Using those styles, create complete mock-ups using 6.85 design and a mock-up with the 6.87 design." Read as: every choosing screen in the guide follows the one design, not only How can we help?. **6.88** is mock-up 6.85 with the other choosing screens as boxes; **6.89** is mock-up 6.87 with them as one list (rows in white blocks, a fine line between). Both built by `scripts/make688.py`. The trial is 6.79 and live is 6.22.
- **Support Contacts** was still in the old look (a green Start here box with a yellow sticker, purple and amber signs, names in the heading font), and on a 375-wide iPhone its lines were hidden: the two-line names made the boxes too tall, so the fitter dropped the lines. It is now drawn by the same code as How can we help?: Start here + Your Health Visiting team, More support + NHS login Support, GM Early Years App Support, Other formats. The lines show again (the same words, on two fixed lines).
- **The Troubleshooter's two parts** and **App Support's three choices**: names in Source Sans 3, signs on the App's magenta, a plain chevron, Start here in magenta. App Support's title ring is magenta (was purple). The Troubleshooter's Done and To do marks keep their green and amber, which say something.
- **Troubleshooting**: 6.88 keeps its five boxes (they were the model for 6.85); 6.89 makes them five rows in one white block. **Getting set up**: 6.88 makes its three choices boxes under their labels; 6.89 keeps rows but at the larger size of the other short lists.
- **NHS login problems, GM Early Years App and Contents are rows in white blocks in both.** Ten, seven and eight choices cannot be boxes and still fit one screen, so the boxes design keeps rows for a long list. That is the one place the two mock-ups look the same.
- **One sign per place, wherever it is listed:** Your Health Visiting team has the NHS mark and How to sign in the App icon on Contents; Your Health Visiting team has the NHS mark on GM Early Years App's Support Contacts row and on Support Contacts.
- Answer tiles (App Support's answers, NHS login Support): the names in Source Sans 3; the purple email sign is magenta.
- **For David to look at:** on Support Contacts, Your Health Visiting team and NHS login Support now sit one above the other with the same NHS mark. Words new to the guide: the label "More support". Not changed: the cover, Search, Settings, Find your team (its choices are plain rows already), the problem pages, the videos, where anything leads, Classic pages.
- Checked in Chromium: `check_complete_688.py` on both (order, names and signs of every choice; no green, amber, purple or yellow left on a choice; each Support Contacts choice opens its page and comes back; Next takes Start here; the boxes or rows each page should have; at 16 iPhone sizes and 375x676 Support Contacts, the Troubleshooter, App Support, Troubleshooting, Getting set up, Contents and the two problem lists all fit one screen; Classic pages unchanged); it fails on 6.85 and 6.87, as it should. Also on both: `check_javascript.py`; `check_iphone_sizes.py` (every fixed page at 16 sizes, 1632 checks, 0 problems); `check_help_menu_685.py` 31 of 31; `check_troubleshooter_678.py` quick 57 of 57; `check_back_next.py` 20 of 20 at 375x676; `check_classic_pages.py` 29 of 29; `check_headings.py` at 375x548 and 414x715, 0 problems. Looked at in pictures at 375x676, on the smallest iPhone (375x548) and in Dark cinema, and the Troubleshooter with its Done and To sort out marks. In Dark cinema Support Contacts has the new design; the Troubleshooter and App Support keep their dark look (the new rules are for the Professional look). `check_stages_visit.py` no longer runs on any version since 6.78 (it looks for the old title of Let's sign in); not mended here. Not checked: real Safari or Safari's engine, so line breaks on a real iPhone are still to be seen.

## 6.85, 6.86, 6.87 (mock-ups, three ideas for one screen, not on the trial) – 24 Dec 2026
- David, on How can we help? (the Welcome's last screen): "I'm still not happy with the how we can help menu." He asked for the Health Visiting team first with the NHS icon; "How to sign in" (the old name did not fit on one line) with the GM Early Years App icon; "Troubleshooting" in place of Something went wrong, keeping "Find your problem and who can fix it"; Search this guide last; and colours in keeping with the rest of the website. He was shown a review and a picture of one idea, then said: "Please build a mock-up of ideas. See what you can come up with." All three are built from mock-up 6.84 by `scripts/make685.py` (argument 6.85, 6.86 or 6.87). The trial is 6.79 and live is 6.22.
- **Why the old screen looked out of keeping** (measured on 6.84): its icons used the Welcome's part colours (green, amber, blue, purple) with a yellow Start here sticker and a green box, where every other menu uses the App's magenta, NHS blue and the buttons' teal; and its card names were in the heading font (Montserrat 800, 18 px), where every other menu uses Source Sans 3 700, 19 px. The heavier, wider font is why "Show me how to sign in" ran onto two lines.
- **The same in all three:** the order and names he asked for; the NHS mark on NHS blue and the App icon are the guide's own pictures (the ones on Troubleshooting and in the title boxes); the spanner on the App's magenta; the title's ring in the App's magenta, as on Contents and Troubleshooting (it was the part's green). Start here marks the first choice and Next takes it: now Your Health Visiting team.
- **6.85 Boxes:** three boxes the same size, as the Troubleshooting page's, with small labels above (Start here, Signing in, Search this guide) and Search as a search box with the microphone.
- **6.86 Featured:** the first choice larger, tinted NHS blue, with a Start here tag; How to sign in and Troubleshooting side by side under it; then the search box.
- **6.87 One list:** labelled white blocks with rows and a fine line between, as Contents and the iPhone's own Settings; Search is a row.
- **A name changed without being asked, for David to confirm:** "Find my Health Visiting team" is **Your Health Visiting team**, the name Contents already uses. The old name needs 240 px at 19 px and the room is 223 to 249 px at 375 wide, so it cannot stay on one line (the same fault as "Show me how to sign in"). The lines under the names are shown without a full stop, as on the other menus.
- Not changed: the headset in the title's ring (it is also Support Contacts' sign), "Part 4 of 4", Back and Next, where each choice leads, Contents, and every other screen.
- Checked in Chromium: `check_help_menu_685.py` 31 of 31 on each of the three (it stops at its second point on 6.84, as it should): order, names, lines, icons loaded, no old colours, each choice opens its page and comes back, Next takes Start here, and at 16 iPhone sizes and 375x676 everything fits above the bar, every name is on one line, with at least 4% to spare on every line of words; Dark cinema shows and fits, Classic pages unchanged. `check_welcome_smooth.py` 43 of 43 and `check_welcome_tour.py` no failures on each; `check_back_next.py` 20 of 20 (it now also finds the new menu's choices); `check_headings.py` no problems at 375x548 and 414x715; `check_javascript.py` no failures. `check_how_can_we_help.py` (the 6.65 screen) fails on these by design. Not checked: real Safari or Safari's engine (it cannot be installed in a cloud session), so line breaks on a real iPhone are still to be seen; Dark cinema was only looked at, not designed.

## 6.84 (mock-up, not on the trial) – 23 Dec 2026
- David: "create a mock-up with the rework of the NHS login pages implemented". His rule for it: where we are not responsible, point at NHS login's own support. Built from mock-up 6.83 by `scripts/make684.py`, after reading every NHS login page in the guide and NHS login's own help as it was on 23 Dec 2026. Words and links only: no page is added, removed or moved. The trial is 6.79 and live is 6.22.
- **Check your NHS login has five steps.** The sixth step opened Contact details. NHS login's own page says those are the details the GP and other NHS services use, and that they "may be different from your login details" (the words are in the step's own video). NHS England says the same: an NHS login's email and mobile are not linked to the contact details on the NHS record. A carer could have read a mobile number there that is not the one the App is matched with. The email typed at step 2 and the mobile the code comes to at step 3 are the login details, so nothing is lost. (A step that shows the login details on screen needs a new recording of Login and security settings.)
- **Name has changed** now says Your GP surgery (it said NHS login Support). The NHS: a name, date of birth or NHS number that is wrong or out of date is put right by the GP surgery; NHS login shows what the NHS record holds. Step 5's choice My name has changed says so too.
- **Security code step**: a tip, "Get your code another way? Type that code." NHS login also offers a phone call and authenticator apps. The lead of its list says NHS login *usually* sends the code by text.
- **No security code** no longer says to contact NHS login Support if the code still does not come (NHS login's guide says to ask the mobile network); its button opens that guide at the part about a text that has not come.
- **Cannot sign in**: the button is NHS login error messages and opens NHS login's page of them (it opened the Help Centre's front page).
- **Cannot open email**: the button opens the guide at the part about an email you cannot open.
- NHS login Support, Classic look only: Change email or mobile (was Change contact details, the name of the wrong page).
- Before you sign in, the answer I'm not sure to Do your details match?: "Note your name, NHS number, and the email and mobile you use." (it said to look at mobile and email on the NHS login website, where the ones shown are the GP's). Two lines, as before: a third pushed its buttons under the bar on the iPhone SE.
- Not changed: No NHS login yet, Forgot password and New mobile number (each already matches NHS login's guide, and every link was opened); How to sign in; the Classic look's seven fixed step pages (they never had a Contact details step).
- Checked in Chromium: `check_nhs_rework_684.py` 27 of 27 at 375x676, 375x548 and 414x715 (19 of its points fail on 6.83, as they should); the video 183x400, 146x319 and 199x435, the same as in 6.83 and as How to sign in's; `check_iphone_sizes.py` every page at 16 sizes, 1632 checks, no problems; `check_check_nhs_683.py` 20 of 20 and `check_check_nhs_681.py` 50 of 50 at 375x676 and 375x548 (both now read the number of steps from the page); `check_back_next.py` 20 of 20; `check_javascript.py` no failures; looked at in Professional and Dark cinema. The two deep links were opened in a real browser and land on the right part. Not checked: real Safari; NHS login past its sign-in page; what the GM Early Years App itself compares (taken from the guide's own page Details don't match and from what NHS login gives an app).

## 6.83 (mock-up, not on the trial) – 23 Dec 2026
- David agreed the table for Check your NHS login (each step, its video, instruction, question, every choice after No and the page it opens; read from mock-up 6.81 and from the NHS login website on 23 Dec) and asked for a mock-up with its three additions. Built from mock-up 6.82 by `scripts/make683.py`. The trial is 6.79 and live is 6.22.
- **Step 1** has a tip under its instruction: "See a box about cookies? Accept all cookies closes it." NHS login shows that box on a first visit; the video does not.
- **Steps 1 and 2** have a new first choice after No: **It shows Your NHS account**, with a tick and a soft green band. It is for a carer who is still signed in, or whose iPhone NHS login already trusts (no security code is then asked for). Tapping it marks the steps it passes as done and goes on to step 5, Your details. It opens no page.
- The list of choices is now fitted to the room down to the bar, not to the height of the video, so on the iPhone SE step 2's four choices keep their second lines. (How to sign in's lists are not changed.)
- Not changed: the six steps, their videos, the other instructions, tips, questions and choices.
- What the review found and left alone, for David's rework of the NHS login pages: step 6 shows the contact details on the NHS record, which NHS login says can differ from the email and mobile used to log in; the page Name has changed says to ask NHS login Support, the NHS website says to ask the GP surgery; step 3 covers a code by text only.
- Checked in Chromium at 375x676, 375x548 and 414x715: `check_check_nhs_683.py` 20 of 20 at each size (it fails on 6.82, as it should), including Open NHS login (a new tab for settings.login.nhs.uk, the guide still on step 1's question behind it, and after a reload of the guide step 1 again); the video measured 183x400, 146x319 and 199x435, the same as in 6.82 and as How to sign in's; `check_check_nhs_681.py` 57 of 57 at 375x676 and 375x548 (it now leaves the new choice out of its count); `check_back_next.py` 20 of 20; `check_javascript.py` no failures; looked at in Professional and Dark cinema. Not checked: real Safari; the NHS login website past its sign-in page; whether an iPhone trusted during How to sign in is also trusted here.

## 6.82 (mock-up, not on the trial) – 23 Dec 2026
- David: "Update the following pages as a smooth presentation: Welcome, How to use this guide, Handy tip." Built from mock-up 6.81 by `scripts/make682.py`. The trial is 6.79 and live is 6.22.
- **The Welcome is one smooth page** (Part 1 Welcome, Part 2 Using this guide, Part 3 A handy tip, and Part 4 How can we help?, which is the same presentation). Before, each change of part pushed the whole page sideways and faded it. Now nothing slides: the points that are leaving lift and fade, the title's letters roll out and the new ones roll in (the other way when going back), and the ring is drawn again round the new number in the new part's colour.
- Not changed: the words, the order, how the points are typed, the lesson on the four buttons, the bar. With Reduce Motion nothing is animated, as before. The other presentations of the same design (Troubleshooter, the support pages, Find your team) still push.
- Checked in Chromium: `check_welcome_smooth.py` 43 of 43 at 375x676, 414x715 and 375x548 (it cannot run on 6.81); `check_welcome_tour.py` 136 of 136; `check_how_can_we_help.py` 18 of 18; `check_back_next.py` 20 of 20; `check_javascript.py` no failures; the change looked at frame by frame. Not checked in real Safari.

## 6.81 (mock-up, not on the trial) – 23 Dec 2026
- David: "Review check your NHS login and update ... Use the new format and design where it's not separate pages." Built from mock-up 6.80 by `scripts/make681.py`. The trial is 6.79 and live is 6.22.
- **Check your NHS login is made again from today's How to sign in**, so the two are one design: one page (the phone stays, the words change, the title rolls); at the end of each step the box says Your turn, asks, and waits; No opens one plain list, each row a help page that comes back to the step; Watch again and Watch slowly are in the box; the end goes back to the page you came from.
- Step 1's box carries the button **Open NHS login** (it opens the NHS login website in Safari). Before, it sat under the instruction and the video waited for Next.
- The questions were shortened to fit the box: "Does it show this screen?" (steps 1, 2, 4), "Did your security code work?" (step 3), "Are your details right?" (steps 5 and 6). The choices after No were written from the help pages they open; no menus as answers.
- Not changed: the six videos, their instructions and tips. Classic pages keep their fixed pages.
- Its place is now kept for this visit only, as in How to sign in.
- Video size, measured: the same as before at 375x676, 414x715 and 414x848; on the iPhone SE in Safari 146 wide (was 157), the size How to sign in has there.
- On the iPhone SE in Safari, step 1's box has no room for Watch slowly beside the button, so only Watch again is shown on that one step.
- Checked in Chromium at 375x676, 414x715, 414x848 and 375x548: `check_check_nhs_681.py` 57 of 57 at each size (fails on 6.80, as it should); `check_back_next.py` 20 of 20; `check_troubleshooter_678.py` 57 of 57 (quick); `check_javascript.py` no failures; looked at in Professional and Dark cinema. Not checked in real Safari. The older `check_check_nhs.py` walks the old question pages and fails on it by design.

## 6.80 (mock-up, not on the trial) – 23 Dec 2026
- David asked for a review of Back and Next, above all at the end of a How to sign in run and a troubleshooter run. Every route in trial 6.79 was walked (`scripts/check_back_next.py`). Built from the trial by `scripts/make680.py`. The trial is 6.79 and live is 6.22.
- Found and put right: (1) Back out of How to sign in, Check your NHS login or Install the App was counted as a step forward, so the next Back took you into it again (Find your team and How to sign in swapped for ever; from a troubleshooter step, NHS login problems > Check your NHS login left no way back to the step). (2) Contents > How to sign in > Back went to Find your team. (3) The end of How to sign in always went to the cover: now a troubleshooter run ends on the Troubleshooter page (its Done tick shows); a run-through opened from Contents, Search or How can we help? goes back there; from Find your team it is still the cover. (4) A troubleshooter run with a step answered No: the large Get help and Next open that step's What happened? list (they went to the Troubleshooting menu). (5) The Troubleshooter page with everything done: Next reads Finish and goes to the cover (it started Before you sign in again).
- Found working as it should: Back and Done on every help page opened from a troubleshooter choice come back to that step's question (all 18 choices tried), also after a second page, Get help, or Find your team.
- Checked in Chromium at 375x676: `check_back_next.py` 20 of 20 (13 of them fail on 6.79, as they should); `check_troubleshooter_678.py` 57 of 57 (quick); `check_demo_676.py` 46 of 46; `check_reopen_675.py` 10 of 10 (brought up to date: Finish may now land on Contents); `check_visit_677.py` 10 of 10; `check_javascript.py` no failures. Not checked in real Safari.

## 6.79 (trial, a milestone) – 23 Dec 2026
- David: "take the trial with Mock-up 6.78. This is a milestone." Built from mock-up 6.78 by `scripts/make679.py`. **Live stays 6.22** (David: "Do not update live yet").
- The trial now has everything agreed in mock-ups 6.63 to 6.78: How can we help? at the end of the Welcome; How to sign in as one smooth run-through with the box at the end of each step (Watch again, Watch slowly); the place kept for this visit only; the Sign-in troubleshooter with a question after each step.
- Done for the milestone: Search reads the presentations' words again (`scripts/search_words.py` now reads the troubleshooter's questions and leaves out How to sign in's old ones); the mock-up rows 6.63 to 6.78 in the revision history are one row.
- Checked in Chromium: `validate_site.py` 25 of 25; `check_javascript.py` no failures; `check_iphone_sizes.py` 1632 checks, none with problems (fixed pages, 16 sizes); `check_troubleshooter_678.py` 144 of 144 at four sizes; `check_demo_676.py` 46 of 46; `check_reopen_675.py` 10 of 10; `check_visit_677.py` 10 of 10; Search tried by hand.
- Real-Safari photographs start by themselves with this push.
- Still to do: the five older checks that walk How to sign in's old questions (`check_643`, `check_signin_route`, `check_bar_bys_hsi`, `check_change_answer`, `check_next_back`) are not yet brought up to date. Still to check with David: the choices at steps 2 and 5 of the troubleshooter.

## 6.78 (mock-up, not on the trial) – 23 Dec 2026
- Built from mock-up 6.77 by `scripts/make678.py`. **The Sign-in troubleshooter**, as agreed with David from three idea pictures. The trial is 6.71 and live is 6.22.
- **Its first screen** (Troubleshooting › Sign-in troubleshooter) was titled "Let's sign in · You're ready to sign in", written for the main route. It is now **Troubleshooter · Sign-in, step by step**, with the spanner in Troubleshooting's colour: "Let's find what's stopping you. It takes two short parts." The full name is too long for the one title size every presentation shares (293 px in 236 at 375 wide), so the bar at the bottom carries it. The two boxes share one style.
- **How to sign in now runs in two ways.** The main route (Find your team, Contents, the Welcome) is the clean run-through, not changed. Opened from the troubleshooter, the box at the end of each step **asks and waits**, with no timer: "Your turn. Do step n on your iPhone. Does it show this screen?" Yes / No, with Watch again and Watch slowly under them. The step's last picture is on the phone beside it, ringed.
- **Yes**: that step is done, on to the next. **No**: "What happened?" as one plain list in place of the step; each row opens its own help page, and Done there comes back to the step's question. Back closes the list. Next reads Skip while a question waits, and there is no Pause.
- **The questions were reviewed** against the guide's own help pages (table sent to David). One question on six steps ("Does it show this screen?"; step 4 keeps "Did your security code work?", because Trust this device is not always shown). Added: "I don't have an NHS login yet" at step 3 (the first step that needs one), and "None of these" where a step had no way out. "Something else", "It won't move on" and "App problems" are reworded. Step 7 has one row, Still need help?
- **To check with David** (only he knows what carers see): step 2's second choice still opens the NHS login problems menu; step 5's "The App can't find my account" opens Details don't match.
- The guide decides the way from the page you came from: the troubleshooter page = it asks; Find your team, Contents, the cover, the Welcome, Search, Settings = the run-through; a help page = as it was. A change of way starts at its first screen. Kept for the visit, so a reload carries on the same way.
- Also changed, because the troubleshooter page would otherwise be wrong: How to sign in is ticked Done there only when the troubleshooter's every step was answered Yes. Since 6.67 watching the run-through to its end had ticked it, and the page then said "You're signed in. Well done."
- The troubleshooter's results: every step Yes = "Well done. You're signed in to the App."; a step answered No shows Get help (that step's list); a skipped step shows Answer (that step's question).
- A video made Bigger goes back to its place when the question comes; made Bigger while the question waits, it shows the picture alone, and Smaller brings the question back.
- The fixed page under it (Classic pages) and its Search entry carry the new name.
- Not changed: the video's size (measured both ways at four sizes against 6.77), the main route, Before you sign in, the help pages, the results screen's design.
- Found, not changed: on the smallest iPhone the room above the bar is 38 px taller on a step than on the first screen, so anything that measures the page again part-way (turning the phone) gives the video another size. In 6.77 and on the trial too.
- Checked in Chromium only: `scripts/check_troubleshooter_678.py` 144 of 144 at 375x676, 414x715, 414x848 and 375x548 (on 6.77 it fails, as it should); `check_demo_676.py` 46 of 46, `check_reopen_675.py` 10 of 10, `check_visit_677.py` 10 of 10 (three older checks updated: the opening keeps a fourth point for the troubleshooter, hidden on the main route; no Done tick from the run-through); `check_headings.py` at three sizes, no problems. Not checked: real Safari; the older checks that walk How to sign in's questions.

## 6.77 (mock-up, not on the trial) – 22 Dec 2026
- Built from mock-up 6.76 by `scripts/make677.py`. One change. The trial is 6.71 and live is 6.22.
- David asked whether How to sign in should remember where you were. Agreed: **for this visit only**, as the Done ticks on Let's sign in have been since 6.04.
- **Same visit** (not changed): leave part-way and come back, and it carries on where you were.
- **A new visit** (the guide closed and opened again): it opens at "How to sign in · 3 things to know". Before, a place left part-way was kept on the iPhone for good, and days later the carer met "Account sign in · Start again / Carry on".
- A place kept on the iPhone by an earlier version is removed and not used.
- Settings › Clear my answers also clears this visit's place.
- Not changed: finished = the first screen again (6.75); the Done tick on Let's sign in; Check your NHS login and How to install the App, which still keep their answers between visits. The guide's line "The guide remembers the look you chose and which steps you have done, on this iPhone only" is still true of those two.
- If the page is loaded again inside the same visit (a reload), "Account sign in · Start again / Carry on" still shows: that is still the same visit.
- Checked in Chromium: `scripts/check_visit_677.py` 10 of 10 (on 6.76 it fails 5, as it should); `scripts/check_reopen_675.py` 10 of 10; `scripts/check_demo_676.py` on 6.77, 46 of 46. Only How to sign in and three lines of the guide differ from 6.76.

## 6.76 (mock-up, not on the trial) – 22 Dec 2026
- Built from mock-up 6.75 by `scripts/make676.py`. Only How to sign in changes. The trial is 6.71 and live is 6.22.
- David chose **Idea 6.76 A** from the pictures: the box at the end of a step as one box, in the left column.
- **One box** (it was two boxes that looked alike):
  - a head: **Step n done**, with a green tick;
  - Up next, the next step's name, the bar, "Starts in a moment";
  - two real buttons: **Watch again** · one more time, and **Watch slowly** · on repeat (they were plain words: "Repeat step n", "Repeat it slowly · again and again").
- **It stays 8 seconds** (was 6): there are about 18 words to read and a choice to make.
- **Added while building:** the box is the same height on every step, so its two buttons are in the same place on every step, playing or paused. Before, they sat up to 48 px higher or lower from step to step, because step names take one, two or three lines.
- The buttons carry no signs: in the 142 px column of a 375 px iPhone "Watch slowly" with a sign needs 95 px and has 81. Every line of words in the box has at least 4% of room to spare (real Safari sets words a little wider).
- With the video made Bigger the same one box sits on the large video.
- Not changed: the banner while a step repeats ("Repeating slowly · Tap Next to move on"), the slow speed, the last step's "Up next: Finish".
- Checked in Chromium at the iPhone 11's two sizes and at David's own size (375 x 676): `scripts/check_demo_676.py`, 46 of 46; `scripts/check_reopen_675.py`, 10 of 10; both looks looked at. The video is the same size as in 6.75. Not yet seen in real Safari, nor on the smallest iPhone.

## 6.75 (mock-up, not on the trial) – 22 Dec 2026
- Built from mock-up 6.74 by `scripts/make675.py`. One fix. The trial is 6.71 and live is 6.22.
- David: "If you've already read the How to sign in section, if you try to navigate to that section again, it doesn't go to the How to sign in, 3 things to know."
- **Found:** once the last screen had been reached, coming to How to sign in again showed the last screen again ("That's how to sign in"), both in the same visit and after the guide had been closed and opened. The guide sent the presentation a message it does not know (`show`), and a saved place of "finished" opened the last screen at start-up.
- **Fixed:** a finished How to sign in opens at its first screen, "How to sign in · 3 things to know", and its three points play again. The old place is forgotten. The Done tick on Let's sign in is kept.
- **Not changed:** left part-way through, it still carries on where you were (same visit), or shows "Account sign in" with Start again and Carry on (after the guide was closed).
- The trial (6.71) has the same fault; it is not changed.
- Checked in Chromium: `scripts/check_reopen_675.py` 10 of 10 (on 6.74 it fails 4, as it should); `scripts/check_demo_674.py` on 6.75, 45 of 45; no script errors. Only How to sign in and the one line of the guide that opens it differ from 6.74.
- Pictures of an improved box were sent to David as ideas (Idea 6.76 A: one box in the left column; Idea 6.76 B: one box across the page). Nothing is built from them yet.

## 6.74 (mock-up, not on the trial) – 22 Dec 2026
- Built from mock-up 6.73 by `scripts/make674.py`. Only How to sign in changes. The trial is 6.71 and live is 6.22.
- David on 6.73: the idea works; the box belongs at the end of the step it follows. "At the end of the current step, it then puts up the box on the current step", so that "Repeat step" is about the step whose title is on the page.
- **A step page starts with the step itself.** No card first: the video starts about a second after the page arrives.
- **When the step's video ends**, its ticked instructions stay for a moment, then make way, on the same page, for the card: Up next, the next step's name (in that step's colour), the bar, "Starts in a moment". Under it the one list: **Repeat step n** and **Repeat it slowly · again and again**, both for the step just shown. The title and the step line still name that step. Then the page changes to the next step.
- **A repeat does not leave the page**: the card goes, the video dissolves back to its first picture and the step plays again. Before, it went back a page.
- **Every step has the card, the last one too** (Up next: Finish · "Finishes in a moment"), so step 7 can be repeated; step 1 can be repeated as well. Before, step 1's card had no choices and step 7 had no card.
- **The video made Bigger**: the card sits on the large video, which dims, because the page under it is covered. (In 6.71 to 6.73 the card could not be seen at all with the video made Bigger.)
- A step's small bar is full when its video ends. Next fills while the card's bar fills. Back on the card goes to the step's last instruction.
- Kept from 6.73: the slow speed (0.6), the 4 second rest between rounds, the banner "Repeating slowly · Tap Next to move on" for as long as a step repeats, Next while repeating.
- Timings: 1 s, the video, 1.2 s, then 6 s of the card. From the end of one video to the start of the next is about 8.7 s (6.73: about 9 s).
- Checked in Chromium at the iPhone 11's two sizes and at David's own size (375 x 676): `scripts/check_demo_674.py`, 45 of 45; both looks looked at. The video is the same size as in 6.73. Not yet seen in real Safari.

## 6.73 (mock-up, not on the trial) – 22 Dec 2026
- Built from mock-up 6.72 by `scripts/make673.py`. Only How to sign in changes. The trial is 6.71 and live is 6.22.
- David on 6.72: the Repeat button above Next sat in leftover space and did not say what it does; he likes "play the previous step" as a thing of its own; a step that cycles must go slowly. He was shown four ideas as pictures (Idea 6.73 A to D) and chose **A**.
- **Two choices under each "Up next" card** (steps 2 to 7), as one list:
  - **Repeat step n**: the step just watched plays once more, at its usual speed, without its card, and then the guide carries on.
  - **Repeat it slowly · again and again**: the step plays slowly (at 0.6 of its speed), again and again, with a 4 second rest between rounds, until you tap Next. The instructions slow down with the video.
- **While a step repeats**, the step line above the small bars becomes a banner: "Repeating slowly · Tap Next to move on". Next does not fill, and goes on to the next step.
- The Repeat button above Next has gone. Nothing sits on the video but the Bigger tab.
- The "Up next" card stays about 5.5 s (was 5), as there are two more lines to read.
- On a 375-wide iPhone the two choices are set at 16 px (16.5 px on wider ones) so "Repeat it slowly" has room to spare on one line in real Safari.
- Limits, as told to David: the choices are offered when a step ends, not in the middle of a step; step 7 has no card after it, so it cannot be repeated on its own (Watch again on the last screen starts from step 1).
- Checked in Chromium at the iPhone 11's two sizes and at David's own size (375 x 676): `scripts/check_demo_673.py`, 43 of 43; both looks looked at. The video is the same size as in 6.72. Not yet seen in real Safari.

## 6.72 (mock-up, not on the trial) – 22 Dec 2026
- Built from 6.71 (the trial) by `scripts/make672.py`. Only How to sign in changes. The trial is 6.71 and live is 6.22.
- David: the "Watch again" label on the video is not noticed, watching again matters, and a step should be able to cycle. Agreed with him: one idea, **Repeat**.
- **Repeat, always there**: a Repeat button at the right end of the step line, just above Next. It is in the same place on every step and is still there when the video is made Bigger. Tap it and the step plays again and again until you tap Next (or Repeat again). While it is on, the button is filled and the step line reads "Repeating · Tap Next to move on". Tapped after a step's video has ended, the step starts again at once.
- **Repeat, when it is needed**: under each "Up next" card (steps 2 to 7) a button "Repeat step n", for the step just watched. It goes back to that step without its card, and the step then repeats until Next. On a card, the Repeat button above Next does the same.
- The "Watch again" label on the video has gone.
- A step that starts again dissolves from its last picture to its first; it does not jump.
- Why not beside Pause, as first described: on a 375-wide iPhone there are 115 px between Back and Next. Two round buttons would leave 3 px each side, and Pause would have to move off the middle, where it is in every other presentation. Above Next there is room for the word "Repeat".
- Timings: the "Up next" card stays about 5 s (was 3.5), so there is time to read it and tap; the wait after a video is 2.5 s (was 3.5). The time between two videos is about the same as before.
- Checked in Chromium at the iPhone 11's two sizes and at David's own size (375 x 676): `scripts/check_demo_672.py`, 45 of 45. The video is the same size as in 6.71. Not yet seen in real Safari.

## 6.71 (mock-up; on the trial from 22 Dec 2026) – 22 Dec 2026
- **22 Dec 2026: 6.71 is the trial**, as it is (David: "add 671 to the trial. It's not a milestone. Yet"). `preview/index.html` is the 6.71 release, byte for byte: the same version, so no new number. Not done yet, for when it becomes a milestone: the mock-up rows in the revision history are not made into one row; Search still lists How to sign in's old questions; the older checks that walk those questions are not updated; no real-Safari pictures. `check_iphone_sizes.py` on the trial: 1632 checks, 0 with problems.
- Built from mock-up 6.70 by `scripts/make671.py`. Only How to sign in changes. The trial is still 6.62 and live is still 6.22.
- **How to sign in is one page.** David asked whether the page could stay as it is from step to step, with the video display still and only the words changing, smooth like a video. It can: each step's video starts on exactly the picture the step before ended on.
- **The phone never moves, fades or reloads** from step 1 to step 7. At a change of step the next video fades in inside the same phone, so it looks like one video carrying on.
- **Only the words change.** The old instructions lift away one after another; the old title rolls up and the new one rolls in; the ring draws round the new step number; then the "Up next" card, as before. Nothing slides sideways any more.
- The phone arrives once, at step 1 (the opening fades away under it).
- The Bigger tab stays on the phone all the time, and a video made Bigger stays Bigger from step to step (it used to go back to small at every step).
- The step line above the small bars changes with a short fade.
- Timings are as 6.70: the card 3.5 s, the video, then 3.5 s.
- Checked in Chromium at the iPhone 11's two sizes and at David's own size (375 x 676): `scripts/check_demo_671.py`, 34 of 34 (the one-page tests fail on 6.70, as they should). The video is the same size as in 6.70. Also looked at in the Dark cinema look and with Reduce Motion on (the change is then instant). Not yet seen in real Safari.

## 6.70 (mock-up, not on the trial) – 22 Dec 2026
- Built from mock-up 6.69 by `scripts/make670.py`. Only How to sign in changes. The trial is still 6.62 and live is still 6.22.
- David's screenshots of 6.69 from his own iPhone showed the "Watch step again" box in different places on different steps, and on step 4 it covered the last line of the instructions. His iPhone 11 shows the guide 375 wide (Display Zoom), not 414, and Safari breaks the instructions onto more lines than Chromium, so on his phone there is no room under the instructions.
- **"Watch again" now sits on the video**, near the bottom of the phone picture, just above the Bigger tab. It is in the same place on every step and on every iPhone, and it cannot cover the instructions or the step line. It still appears only when the step's video has finished.
- Checked in Chromium at the iPhone 11's two sizes and at David's own size (375 x 676): `scripts/check_demo_670.py`, 24 of 24. The video is the same size as in 6.69. Not yet seen in real Safari.

## 6.69 (mock-up, not on the trial) – 21 Dec 2026
- Built from mock-up 6.68 by `scripts/make669.py`. Only How to sign in changes. The trial is still 6.62 and live is still 6.22.
- The step line above the small bars ("Step 1 of 7 · Open your Activation Link") now shows all the time. In 6.68 it went missing from the end of one step until the next video started.
- "Watch step 1 again" sits just above that line, in the gap under the phone, not over it.
- Checked on the iPhone 11's two sizes only, in Chromium: `scripts/check_demo_669.py`, 23 of 23. On smaller iPhones, where there is no room above the line, the button goes back over it (not yet looked at).

## 6.68 (mock-up, not on the trial) – 21 Dec 2026
- Built from mock-up 6.65 by `scripts/make668.py` (6.66 and 6.67 are not used). Only How to sign in changes. The trial is still 6.62 and live is still 6.22.
- **One calm page design**, agreed with David from pictures. The separate "Step done" screen of 6.67 is gone.
- **The opening:** three points (were four) with one highlight each, and one card: "When you're ready, tap Next to start."
- **Each step, on its own page:** first a card in the left column, level with the phone ("Up next", the step's name, a bar, "Starts in a moment"), with the phone still; then the step plays as before; then the ticks stay and one button, "Watch step 1 again", takes the place of the line above the small bars while Next fills; then the next step's page slides in.
- The last screen is as in 6.67.
- Checked on the iPhone 11's two sizes only (Safari 414x715, Home Screen 414x848), in Chromium: `scripts/check_demo_668.py`, 23 of 23. The step video is the same size and place as 6.65. Other iPhone sizes are not checked yet; the older checks that walk How to sign in's questions fail on it by design.

## 6.67 (mock-up, not on the trial) – 21 Dec 2026
- Built from mock-up 6.65 by `scripts/make667.py` (6.66 is not used: David found it a step backwards). Only How to sign in changes. The trial is still 6.62 and live is still 6.22.
- **How to sign in plays through as a demonstration.** It asks nothing. The seven steps follow on by themselves; Back, Pause and Next are always there.
- **After each of steps 1 to 6, a hand-over screen** (where the question was, same layout): a green tick and "Step 1 done", the heading "Now for step 2", a card "Up next · 2 · Sign in with NHS login · Starts in a moment" with a bar that fills, "Watch step 1 again", and the picture of the screen the step ended on ("After step 1"). Next fills over the same 5 seconds, then step 2 slides in. Pause holds it (the card then reads "Tap Next to start step 2").
- **The last screen:** "That's how to sign in", "Now do the same on your phone.", the seven steps ticked, Watch again, Finish, and a full-width "Still can't sign in? Get help" (Troubleshooting).
- The opening's third point: "Each step moves on by itself. Tap Pause if you need more time."
- Every tap lets all seven videos start by themselves (an iPhone rule). The fault found in 6.66 is fixed here too (step 1 never moved on by itself when its video ended; it is on the trial and live).
- Checked on the iPhone 11's two sizes only, as David asked (Safari 414x715, Home Screen 414x848), in Chromium: `scripts/check_demo_667.py`, 21 of 21. The step video is the same size and place as 6.65. Other iPhone sizes are not checked yet.
- Not done yet: the older checks that walk through How to sign in's questions fail on this mock-up by design (`check_643`, `check_signin_route`, `check_bar_bys_hsi`, `check_change_answer`, `check_next_back`); update them when a demonstration is agreed for the trial. Search still lists the old questions of How to sign in.

## 6.66 (mock-up, not on the trial) – 21 Dec 2026
- Built from mock-up 6.65 by `scripts/make666.py`. Only How to sign in changes. The trial is still 6.62 and live is still 6.22.
- **David's idea: How to sign in is a demonstration.** It asks nothing. Each step plays its video, then waits on the video's last picture: the title line reads **Do it on your phone**, the line above the bar reads **Then tap Next.**, Next has the yellow ring, and the middle button becomes **Watch again**. Next goes: the opening, steps 1 to 7, the last screen (9 stops; it was 16).
- **Something went wrong** (a small link above Back, shown while a step waits) opens the help for that step: the agreed "What happened?" words and choices from 6.63, already showing, with **Back to the step**. The choices open the same problem pages as before, and Done on those pages comes back.
- The last screen asks **How did it go?**: **I'm signed in** (shows You're signed in, the seven steps ticked, Finish) or **Something went wrong** (opens Troubleshooting). It has no Next.
- Leaving the guide to do a step no longer pauses a step that is waiting. Closing and reopening comes back to the step you were on, waiting.
- **Fault found and fixed here (it is on the trial and on live):** when step 1's video ended, the guide never moved on by itself (steps 2 to 7 did). Its video is exactly 16.0 seconds long and the clock stopped a hair short of the end.
- New check: `scripts/check_demonstration.py` (fails on 6.65, 35 of 35 pass on 6.66, including all 16 iPhone sizes). The video is the same size and in the same place as on 6.65 at all 16 sizes. Check your NHS login, How to install the App and Before you sign in are unchanged (1,648 screen states identical).
- Older checks changed to fit a guide that asks nothing: `check_change_answer.py` (How to sign in has no answer to change), `check_bar_bys_hsi.py`, `check_643.py` (the last screen's link).
- Not changed yet: Check your NHS login and How to install the App still ask after each step. Search still lists the old "Yes" replies of How to sign in.

## 6.65 (mock-up, not on the trial) – 21 Dec 2026
- Built from mock-up 6.63 (the design David chose over 6.64) by `scripts/make665.py`. The trial is still 6.62 and live is still 6.22.
- **David's idea, step one: a "How can we help?" screen.** After the Welcome, Using this guide and A handy tip, the carer chooses where to go: **Show me how to sign in** (marked Start here), **Something went wrong** (Troubleshooting), **Find my Health Visiting team**, and a smaller **Search this guide** row. Before, the Welcome always led on to Find your team and then How to sign in.
- Next on the screen takes the choice marked Start here. Back from each chosen page returns to this screen.
- Not changed yet (step two, once the words are agreed): Contents, and where Done leads.
- New check: `scripts/check_how_can_we_help.py` (fails on 6.63, 18 of 18 pass on 6.65, all 16 iPhone sizes).
- Corrected in mock-ups 6.63 and 6.64: on their Revision history page the trial's own row read 6.63 or 6.64 instead of 6.62 (one label; nothing else in them changed).

## 6.63 and 6.64 (mock-ups, not on the trial) – 21 Dec 2026
- Two mock-ups for David to compare, both built from trial 6.62 by `scripts/make663.py`. The trial is still 6.62 and live is still 6.22.
- **Fault fixed (it is on the trial and on live 6.22): an answer could not be chosen again.** Tap "No, I can't", then Change answer, and "No, I can't" came back crossed out and locked, so a carer could not get back to the help it led to. Fixed in all four guides with questions (How to sign in, Check your NHS login, How to install the App, Before you sign in; 27 replies).
  - **6.63:** after Change answer the question is as it first was. Nothing is crossed out.
  - **6.64:** the answer chosen before keeps its line, but can be tapped again.
  - In both, the practice question in Before you sign in ("Can a partner sign in on their own phone?") still crosses out its wrong answer after Try again.
- **The 11 replies that said only "What happened?" now lead the carer** (How to sign in steps 1 to 7, Check your NHS login steps 1 to 4): one line saying what it could be, and under each choice's name one line saying when to pick it. Words agreed by David, written from the page each choice opens. Names and where they go are unchanged.
  - On the smallest iPhone in Safari (iPhone SE, 375 x 548) there is no room for the lead line, so it is left out there; the lines under the choices stay.
- Search reads the new lines (`scripts/search_words.py`).
- New check: `scripts/check_change_answer.py` (54 of 58 lines fail on 6.62; all pass on 6.63, and on 6.64 with `--line`).

## 6.62 (trial) – 21 Dec 2026
- **The trial is now 6.62** (it was 6.43). Live is still 6.22. Built by `scripts/make662.py` from mock-up 6.61.
- **Everything agreed in mock-ups 6.46 to 6.61 is on the trial**: every instruction stays beside the step videos; each question shows a picture of the screen it asks about; a Bigger button on the videos; "Tap your answer" and Skip on questions; every video ends clear; How to sign in has seven steps (Trust this device is its own step, as it is not always shown); How to install the App shows Get; Check your NHS login has the Open NHS login button on step 1, which waits for Next.
- **Search (review point A1).** It could not find anything said inside the step-by-step guides ("trust" found nothing) and it offered old pages the Professional look never shows. Now it reads the words of every presentation (How to sign in, Check your NHS login, How to install the App, Before you sign in, Welcome, Let's sign in, Your Health Visiting team and its teams, Support Contacts and the two support screens), leaves out the Classic-only pages, and no longer shows button words such as "Close Tap anywhere to close". A result opens the guide it belongs to, at its start. The list is made by `scripts/search_words.py`; Classic keeps its own list.
- **Accessibility (review point C5).** New check `scripts/check_accessibility.py` (axe-core) on all 73 pages and presentation screens of the Professional look, in light and Dark Mode, plus a contrast scan and a "words cut off" scan at zoom levels and sideways.
  - **Found and fixed: Dark Mode.** With the iPhone in Dark Mode the pages are dark, but the page title, its small line, the Contents / Settings / Search labels and Back kept the light look's colours. The title could hardly be seen (contrast 1.2 to 1) and Back was pale blue on white (2 to 1). They now use the design's own Dark Mode colours. Nothing changes with the iPhone in light mode. This had been on the trial since 6.35.
  - Fixed: Revision history's list can be reached from a keyboard; the call and Maps buttons on the team card have spoken names that start with the words shown.
  - Fixed: buttons with a title and a line under it (Support Contacts, App Support, Let's sign in, the team card) had their words run together for a tool or reader ("accountYou"). A space now separates them; nothing moves on screen (measured at two sizes).
  - **After these fixes the tool finds nothing on any of the 73 screens, in light or Dark Mode.** An automatic tool finds some problems, not all.
  - **Measured, not fixed (now said in the statement):** with Safari's aA zoom everything fits up to 115%; at 125% four "results" buttons are slightly cut; at 150% and above, and with the iPhone turned sideways, parts of many screens are cut off. The fixed pages scroll; some presentation screens do not. This needs the version 7 rebuild.
  - **Accessibility statement** brought up to date (pages 1, 2 and 4, dated 21 December 2026): pinch to zoom in place of the old "zoom to 200%" and "landscape" lines, which no longer hold; the videos have no sound and every action is written beside them; Pause stops the words and videos; the Bigger button; which look was checked. The Accessibility page's "Text too small?" line gives the same advice.
- **Real details out of older scripts (review point K6).** Six old working scripts held a real email address and the end of a real mobile number (in comments, and to size replacement text). They now read those from a private file outside the repository (`GMEY_PRIVATE`); the comments are neutral. The current files are clean. **The values are still in the repository's history**: removing them means rewriting history, which David must decide.
- **Real-Safari photographs: still not working.** On 6.43 no device finished: two stopped at "Timeout waiting for screen surfaces" just after a presentation with videos opened, three hung until GitHub stopped them. `scripts/iphone_sim/shoot.py` now gives every Simulator command a time limit that also stops anything the command started, closes and reopens Safari every 5 pages, tries a failed picture again (reopen Safari, then restart the iPhone once), and carries on past a page it cannot photograph. **First run on 6.62 (run 50790917799): the iPhone SE and the iPhone 11 jobs both stopped answering and GitHub ended them at 50 minutes, with no log and no pictures.** The Mac itself is lost, so the script's own limits never get to act. The script now also leaves about ten progress notes that GitHub keeps even then ("made", "started", "Safari has the guide open", every 10th page): read them with `gh api repos/OWNER/REPO/check-runs/JOB_ID/annotations` to see where a lost job got to. Best guess, not proved: the Simulator on GitHub's Macs has no graphics chip, and a presentation with videos is too much for it.
- Check scripts brought up to date with the agreed mock-ups (seven steps, new video names, the Open NHS login button's place): `check_643.py`, `check_check_nhs.py`, `check_install_app.py`, `check_bar_bys_hsi.py`.
- Checked in Chromium: validate_site 25/25; check_javascript 0 FAIL; every page at 16 iPhone sizes, 0 problems; check_643 35/35; check_check_nhs 22/22; check_install_app 23/23; check_signin_route 28/28; check_bar_bys_hsi 17/17; check_troubleshooting_pages 24/24; check_stages_visit 8/8; check_team_card_next 21/21; check_welcome_tour 136/136; check_classic_pages 29/29; check_next_back 20/20 (it is sensitive to timing: one run in three failed two lines while other checks were running). Classic pages and Dark cinema were not part of this build.

## 6.61 (mock-up, `preview/mockup-6.61.html`) – 21 Dec 2026
- From mock-up 6.60. Trial and live not changed. Check your NHS login, step 1 only.
- David: a new reader was moved to the next screen before they understood what to do. Measured: step 1 moved on by itself 9 seconds after it opened.
- Step 1 now **waits**. After the video the line above the buttons reads "No rush · Tap Next when you're ready" and Next has a yellow ring. Nothing moves until the carer taps Next.
- Other steps are unchanged: they still move to their question after the video.
- Checked in Chromium at iPhone 11 size: step 1 still waiting after 26 s; Next goes to the question; step 2 behaves as before.

## 6.60 (mock-up, `preview/mockup-6.60.html`) – 21 Dec 2026
- From mock-up 6.59. Trial and live not changed. Check your NHS login, step 1 only.
- David: in 6.58 and 6.59 the video showed a screen the carer had not reached, and the instruction spoke of a button they could not see. Fixed his way: **the Open NHS login button is on the step 1 video screen, directly under the instruction** ("Tap Open NHS login. It opens in Safari.").
- The video is the earlier one again (6.5 s): it shows what they will see, the NHS login page.
- The button is no longer on the question screen: one button, in one place.
- Video size unchanged (iPhone 11 199, 375×676 183, SE 157, 16 Pro Max 213). Checked in Chromium at those four sizes. Not checked in real Safari.

## 6.59 (mock-up, `preview/mockup-6.59.html`) – 21 Dec 2026
- From mock-up 6.58. Trial and live not changed. Check your NHS login, step 1 only.
- The opening of the step 1 video is now David's real recording of the guide's question screen in Safari, with the gold box and hand on **Open NHS login** (it was a built picture in 6.58). Same length, 8.8 s.
- The instruction is plainer: "Next, you'll tap Open NHS login. It opens in Safari."
- The Open NHS login button stays on the question screen.
- Only 2.35 s of the recording are used (the guide's own screen). The recording itself is not in the repository.
- Video size identical to 6.58 at 17 sizes. Step 1 checked at iPhone 11 and SE sizes in Chromium.

## 6.58 (mock-up, `preview/mockup-6.58.html`) – 21 Dec 2026
- From mock-up 6.57. Trial and live not changed. Check your NHS login, step 1 only.
- David: yes, show how to get to NHS login. The video now opens on the guide's own question screen: the gold box and the hand show **Open NHS login** being tapped, then the login page loads as before. 8.8 s (was 6.5 s).
- The instruction reads "On the next screen, tap Open NHS login. It opens in Safari."
- The first two seconds are built from a picture of the guide, not recorded on an iPhone (`scripts/assets/nhscheck/build_nhs1d.py`). If the question screen's design changes, that picture must be taken again.
- Video size identical to 6.57 at 17 sizes. Step 1 checked at iPhone 11 and SE sizes in Chromium. Not checked in real Safari.

## 6.57 (mock-up, `preview/mockup-6.57.html`) – 21 Dec 2026
- From mock-up 6.56. Trial and live not changed. Check your NHS login and How to install the App.
- David: yes, every step video should end clear. Six videos ended dimmed with a gold box (Check your NHS login steps 1, 5, 6; How to install the App steps 2, 3, 4). Each now fades to the clear screen over its last second. Same length, so no timing changes. The pictures on their questions are clear too.
- Made by `scripts/assets/end_clear.py` from the finished clips (new files `…c.mp4`; old ones kept).
- Checked in Chromium at iPhone 11 size: all six play in the guide at their old lengths, video 199 wide as before, question pictures load. Not checked in real Safari.

## 6.56 (mock-up, `preview/mockup-6.56.html`) – 21 Dec 2026
- From mock-up 6.55. Trial and live not changed. Check your NHS login only; words only.
- David: yes. Step 3 asks "Did your security code work?" (was "Can you see the Trust this device page?"), its picture is titled "You may see this", and its reply says NHS login may ask. Step 4 has the tip "Not asked to trust this device? That's fine. Tap Next."
- Video size identical to 6.55 at 17 sizes. Steps 3 and 4 checked at iPhone 11, SE and 375×676 in Chromium. Not checked in real Safari.

## 6.55 (mock-up, `preview/mockup-6.55.html`) – 21 Dec 2026
- From mock-up 6.54. Trial and live not changed. How to sign in only.
- David: split step 4, and remember that Trust this device is not always shown. **How to sign in has seven steps**: 4 Enter the security code (three instructions, 16.5 s), 5 Trust this device (one instruction, 8.4 s), 6 App code, 7 You are signed in. Two shorter videos cut from the existing one; no new recording.
- Because NHS login does not always ask: step 4 asks "Did your security code work?" (picture titled "You may see this"); step 5 has the tip "Not asked to trust this device? That's fine. Tap Next." and asks "Can you see the Send Code button?", which is right either way.
- "6 short steps" is 7 in How to sign in and in Let's sign in. Contents and the How-it-works card no longer give a number (the Classic look still has six fixed step pages).
- Results screen with seven rows: one more fitting level (`tightest3`) for the iPhone SE in Safari; rows there are 35 px with the Answer button's tap area kept at 44 px.
- **Video size (measured at 17 sizes against 6.54): the same at 15; larger at two** (SE Safari 144 → 163, 375×635 168 → 183), because the longest list now has three instructions. The words are also a size or two larger on most iPhones.
- Not checked in real Safari. Not changed: step 5 (App code), the whole-sign-in video, the Classic pages, Check your NHS login (its step 3 still asks "Can you see the Trust this device page?").

## 6.54 (mock-up, `preview/mockup-6.54.html`) – 21 Dec 2026
- From mock-up 6.53. Trial and live not changed. How to sign in, Check your NHS login, How to install the App.
- David: yes to Skip. On a question that is waiting for an answer, the Next button reads **Skip** (a quiet outlined button in the Professional look). Once answered it is Next again.
- What a skip does is not changed: the guide already left a skipped step unanswered and says so on the results ("Tap Answer next to any step you skipped"). Only the label is new.
- Checked in Chromium on iPhone 11 Safari and SE Safari sizes, Professional and Dark cinema: the button is the same size and in the same place as Next. Not checked in real Safari.

## 6.53 (mock-up, `preview/mockup-6.53.html`) – 21 Dec 2026
- From mock-up 6.51 (a second design for Bigger; 6.52 kept for comparing). Trial and live not changed. How to sign in, Check your NHS login, How to install the App.
- David on 6.52: the Bigger button at the top of the video got in the way, and the large view lost Back, Pause and Next.
- **Bigger is a tab on the bottom edge of the video; Smaller is in the same place on the large video.** The bar (Back, Pause, Next) stays and works while the video is large. Only the Contents button is hidden then.
- Large sizes (Chromium): iPhone 11 Safari 265 wide (usual 199), 375×676 247 (183), 393×659 240 (192), SE Safari 194 (144). Smaller than 6.52's large view because the bar keeps its room.
- The video in its usual place is unchanged at 17 sizes (identical to 6.51) and returns to exactly the same place after Smaller. “Tap your answer” kept (David: yes).
- Not checked in real Safari.

## 6.52 (mock-up, `preview/mockup-6.52.html`) – 21 Dec 2026
- From mock-up 6.51. Trial and live not changed. How to sign in, Check your NHS login, How to install the App.
- **Bigger**: a Bigger button on each step video shows the same video as large as the screen allows, with Pause/Play, the instruction being shown, and a Smaller button. Large sizes (Chromium): iPhone 11 Safari 286 wide (usual 199), 375×676 268 (183), SE Safari 209 (144). The video in its usual place is unchanged at all 16 sizes and returns to exactly the same place after Smaller.
- **Tap your answer**: the line above Back and Next on a question that is waiting for an answer.
- Not checked in real Safari (position:fixed and the video carrying on while it is lifted over the page need checking there).

## 6.51 (mock-up, `preview/mockup-6.51.html`) – 21 Dec 2026
- From mock-up 6.50. Trial and live not changed. How to install the App only.
- Step 4 opens with the gold box round the whole Open button (video `clips/g-inst2-4g`, by `get_button.py`). The still part is held 0.2 s longer, which also removes five frames where the CBeebies picture changed as the App opened.
- Step 3's tip "See a cloud instead? Tap the cloud, as here." is now "See a cloud instead? Tap the cloud." (the video shows Get since 6.50). The tip "You may need Face ID or your Apple ID password." was already there and is unchanged.
- Video width in How to install the App (Chromium, 16 sizes + 375×676): unchanged, except larger where the shorter tip gave room: SE from the Home Screen 168 → 176, 375×676 176 → 183. iPhone 11 199 as before.

## 6.50 (mock-up, `preview/mockup-6.50.html`) – 21 Dec 2026
- From mock-up 6.49 (agreed by David on 21 Dec). Trial and live not changed.
- How to install the App, steps 2 and 3: the results show a **Get** button next to GM Early Years (the recording showed a cloud-with-arrow, because the App had been downloaded on that iPhone before; the instruction says "tap Get"). The gold box now fits the whole button, for Get and for Open. New videos `clips/g-inst2-2g` and `g-inst2-3g`, made from the old ones by `scripts/assets/install2/get_button.py` (the Get button is the real one from the row above on the same screen). Same length and timings; the old videos stay for the trial.
- Checked in Chromium: the new videos play in the guide, the video size is unchanged (iPhone 11 Safari 199 wide, SE Safari 150), step 2's question picture shows Get. Not checked in real Safari.
- Not changed: step 4 opens with the old, slightly narrower gold box round Open.

## 6.49 (mock-up, `preview/mockup-6.49.html`) – 21 Dec 2026
- From mock-up 6.47 (the agreed step screens: full list beside the video, video the same size as live). Trial and live not changed.
- The question after each step shows a picture of the screen it asks about (the last frame of that step's video, `clips/<video>-end.jpg`, 16 new files), with the screen's name as the picture's title. Answers on the left, picture on the right where the video was. The picture goes once an answer is chosen.
- The picture is the same size on every step of a guide (How to sign in: 125 wide at 375×676, 89 on SE Safari). Check your NHS login step 5 asks about the carer's own details and has no picture; its step 1 has none on SE Safari (no room).
- Checked in Chromium: every question asked and answered at 17 sizes in the three guides fits. Not checked in real Safari.

## 6.48 (mock-up, `preview/mockup-6.48.html`) – 21 Dec 2026
- From the 6.43 trial, for comparing with 6.47; trial and live not changed. The step screens with the video on top and the instruction being shown underneath at full width (as Google's and IKEA's how-to screens on Mobbin). One instruction at a time, with a row of ticks.
- **The video is smaller**: How to sign in at 375×676 160 wide (live 183), iPhone 11 Safari 177 (live 199), SE Safari 115 (live 144; too small). Chromium only.

## 6.47 (mock-up, `preview/mockup-6.47.html`) – 21 Dec 2026
- From the 6.43 trial; the trial and the live guide are not changed. As mock-up 6.46 but with no label under the video (David: a title at the bottom does not look professional). The question after each step already asks about that screen.
- How to sign in, Check your NHS login, How to install the App: every instruction stays beside the video on every iPhone; finished instructions have darker words; key words semi-bold. The fitting code is unchanged.
- Video widths at the 16 sizes (Chromium): How to sign in is the same as live 6.22 on 15 of 16 (SE Home 183, live 168). Not checked in real Safari.
- `iphone-screenshots.yml`: a push whose commit message contains `[no shots]` does not start the photographs or stop a set being taken (for mock-up pages).

## 6.46 (mock-up, `preview/mockup-6.46.html`) – 20 Dec 2026
- From the 6.43 trial; the trial and the live guide are not changed. 6.44 and 6.45 were pictures only (not in the repository).
- How to sign in, Check your NHS login, How to install the App: every instruction stays beside the video on every iPhone (the row of ticks with one instruction at a time is gone). The fitting code is unchanged; the list fits because the line naming the screen reached is no longer in the list.
- That line is a label under the video ("You should see", the service's sign, the screen's name). The video is never made smaller for it: on shorter screens the label loses the words "You should see", and where it still does not fit it sits over the bottom edge of the phone picture (0–19 px; 34 px in Check your NHS login on SE Safari, which is too much).
- Finished instructions: green tick, darker words. Key words semi-bold.
- Video widths measured at the 16 sizes (Chromium): How to sign in is the same as live 6.22 on 15 of 16 (SE Home 183, live 168). Not checked in real Safari.

## 6.43 (trial) – 20 Dec 2026
- The first build of the fix plan agreed after the review of mock-up 6.37 (`claude/HANDOVER_build_6.43.md` in the Claude Project). Built from mock-up 6.37, so the trial now also has mock-ups 6.36 and 6.37 (How to install the App step by step, with the new videos). Words, labels, the default look and one new page; no layout changes apart from Contents and the new page.
  - **A2** Your privacy: "The guide remembers the look you chose and which steps you have done, on this iPhone only. Nothing is sent to us." Settings has **Clear my answers** (forgets the answers in How to sign in, Check your NHS login and How to install the App, and this visit's Done ticks; the look is kept; the button then reads "Answers cleared").
  - **A3** Professional is the look when none has been chosen. Dark cinema is now stored as `dark` (it was "nothing stored"), so anyone who had not chosen a look moves to Professional. Settings offers the same three looks.
  - **A5** Three stages everywhere: 1 How to sign in, 2 Troubleshooting, 3 Support Contacts. Contents as mock-up 6.40 (Start here: Cover page, Welcome, Your Health Visiting team). Let's sign in says "two short parts" (Part 1, Part 2). No Activation Link, While you wait: "Go to How to sign in and follow the steps." Classic's How this guide works lists three stages.
  - **B4** A help page opened from a step says "Tap Done to go back to signing in" (from Check your NHS login: "your NHS login check"; from How to install the App: "installing the App"). Opened from a list it still says "back to the list".
  - **B5** "Tap Yes, trust this device, then tap Continue." in How to sign in step 4 and Check your NHS login step 4; the two shared-phone tips are gone (also from Classic's step data). **Found while checking the words against the videos:** Check your NHS login's step 4 video showed Not now being tapped. New video `clips/g-nhs-4b` (9.4 s) shows Yes: made by `scripts/assets/nhscheck/build_nhs4b.py` from How to sign in's step 4 video (the Trust this device page) and the end of the old video (Your NHS account). The reply after step 3 reads "Next, you’ll trust this device."
  - **B6** Contents, Troubleshooting, NHS login problems, GM Early Years App and Getting set up have Back only; the hint reads "Tap where you want to go".
  - **B7** New page **No App code** (`s4-appcode`, page 41 of 55; Troubleshooting → GM Early Years App → Problems) with the agreed words, Email GM Early Years App Support and Your Health Visiting team. How to sign in step 5's link is "No App code arrived" and opens it; Done goes back to step 5.
  - **B8** Add to Home Screen: "The videos still need a signal."
  - **C1** "Email and password" (was Enter credentials; the heading at the top of the step is "Email & password", as mock-up 6.39, so that no heading gets smaller); "then tap the code shown above the keyboard" (How to sign in steps 4 and 5, Check step 3); "Tap Accept all cookies, or choose your own."; "NHS login won’t let me in"; Troubleshooting: "Something not working? Find it here."
  - **C2** Links that stay in the guide (answer screens, Get help on the results) have a plain arrow; box-and-arrow only for other websites.
  - **C3** One name on the list, the title and in Search: Forgot password, Cannot open email, New mobile number, Account holder, Someone else, Partner’s details, Details don’t match. (The longer list names do not fit the title on one line.)
  - **C4** Search results are labelled with the Contents names; the no-results button reads Troubleshooting.
  - **C6** NHS login problems: Check your NHS login in its own block, "Check first". **C7** Using this guide: the yellow Contents label takes the place of the word under the button while that line is read.
- Fit: GM Early Years App now has six problems; it keeps the descriptions under the names for longer (short line and closer gaps first). NHS login problems has two more fit steps for the smallest iPhone. On the iPhone SE in Safari, No App code's email button shows its name without the address.
- One side effect: How to sign in's step 4 is two lines shorter, so on the iPhone 16 Pro in Safari (402 × 681) the steps now show the whole task list, as on the iPhone 11 (6.37 showed one task at a time there).
- Built by `scripts/make643.py`. New check `scripts/check_643.py`: one test per review point, 35/35 on 6.43 and 2/35 on 6.37 (the two that were already right). Older checks brought up to date (`check_troubleshooting_pages`, `check_classic_pages`, `check_check_nhs`).
- Checked in Chromium: 1,632 iPhone-size screens with 0 problems; every fixed page photographed at 16 sizes in 6.37 and 6.43, in Professional and Classic: only the pages on the list differ (in Classic also the stage number in the title box); headings the same size at 8 widths; How to sign in 17/17, Next/Back 20/20, Welcome lesson 136/136, Check your NHS login 22/22, Classic 29/29, Troubleshooting pages 24/24. Live stays at 6.22.

## 6.37 (mock-up) – 20 Dec 2026
- Built from the 6.36 mock-up. **How to install the App** has four new videos made from David's new recording (20 Dec), in the same style as How to sign in (status bar 9:41, no personal details on screen, a gold box round what to tap, a white hand that taps it).
  - 1 Open App Store: the Home Screen, tap the App Store, the App Store opens.
  - 2 Find the App: tap Search, straight to the Search page (Runway suggestion, as David set it), tap the search box, type "gm early years app" (shown twice as fast), tap search, the results. The CBeebies advert's video is a still picture.
  - 3 Get the App: tap the cloud, it downloads, the button says Open.
  - 4 Open the App: tap Open, Allow both notification questions, the sign-in page, then back to the Home Screen, which ends showing just App Store, Messages and Early Years (the messy middle of the recording is left out; Mail's red number and the recording's red time are removed).
  - Each video is timed to its words: every tap comes just after the line asking for it has been typed. New words: "There may be an advert above it, as here.", "See a cloud instead? Tap the cloud, as here.", "Go back to your Home Screen. Swipe up from the bottom, or press the Home button.", "The App is on your Home Screen, called Early Years." Step 4's question is now "Can you see Early Years on your Home Screen?"
- Clips built by `scripts/assets/install2/build_install_clips.py` (the recording itself is not in the repository) and checked with `scripts/assets/nhscheck/ocr_check.py` (now takes a file pattern): 910 frames, no personal details. The old `g-inst-1…4` stay for Classic and the /v5/ archive.
- Built by `scripts/make637.py`. Checked in Chromium: `scripts/check_install_app.py` 23/23 (least room 12 px on the SE in Safari), Check your NHS login 22/22, How to sign in 17/17, 1,616 iPhone-size screens with 0 problems, JavaScript and site checks.

## 6.36 (mock-up) – 20 Dec 2026
- Built from the 6.35 trial. **How to install the App** (Troubleshooting → Getting set up → How to install the App) now works like How to sign in (David: an overall explanation, then each step explained while its video plays, then a question to confirm the step worked). It opens full screen in Dark cinema and Professional; Classic keeps the old pages.
  - Opening "Install the App": what it's for, 4 short steps, a question after each step, what you need (Apple ID signed in, internet).
  - 1 Open App Store, 2 Find the App, 3 Get the App, 4 Open the App: the guide's own install videos with the tasks typed in time with them, clearer wording, short tips (how to find the App Store, not Early Years Training, a cloud instead of Get, Face ID, notifications asked twice), and a line naming the screen reached ("This is the App Store." … "This is the GM Early Years App sign-in page.").
  - After each step one simple question (Is the App Store open? / Can you see GM Early Years in the results? / Does the button say Open? / Can you see the sign-in page?) with help if not.
  - Results: The App is installed → **Sign in** opens How to sign in; Get help → GM Early Years App Support.
- Built by `scripts/make636.py`. Checked in Chromium: `scripts/check_install_app.py` 23/23 (room at 9 iPhone sizes from the SE in Safari), Check your NHS login 22/22, How to sign in 17/17, 1,616 iPhone-size screens with 0 problems, JavaScript and site checks.

## 6.35 (trial) – 20 Dec 2026
- Mock-up 6.34 is now the trial (David: "Please fix and add to trial"). The trial now has everything from mock-ups 6.23 to 6.34: page titles and buttons like the presentations; NHS login problems and GM Early Years App set out like Contents, with the new Getting set up page; How to sign in names the screen each step ends on; Check your NHS login step by step with short videos. Mock-ups 6.30/6.31 (bigger lists) are not included.
- The fix: the push was stopped because two of 6.34's new scripts named some of David's real details (in a privacy check list and a comment). They no longer do; the privacy check now reads what to look for from a file kept outside the repository.
- The nine mock-up rows in the revision history become one 6.35 row. Built by `scripts/make635.py`. Live stays at 6.22.
- Checked: check_check_nhs 22/22, JavaScript and site checks pass, 1,616 iPhone-size screens with 0 problems.

## 6.34 (mock-up) – 19 Dec 2026
- Built from mock-up 6.32 (6.33 was the first build of this, shown to David as pictures and not published). **Check your NHS login** (Troubleshooting → NHS login problems → Check your NHS login) is now step by step with short videos, in the same design as How to sign in. It opens full screen in Dark cinema and Professional; Classic keeps the old pages.
  - The opening says what it is for: sign in to NHS login on its own website, in Safari, to see that it works and check the details it holds.
  - Six steps, each with a short video from David's recording of 19 Dec (NHS login + contact details), with the gold highlight box and the tapping hand, like How to sign in:
    1. Open NHS login: the website opens. The question screen has an **Open NHS login** button (settings.login.nhs.uk, opens in Safari).
    2. Enter credentials: email, password, Continue.
    3. Security code: the guide's own security-code video (this recording has no keyboard on that page).
    4. Trust this device: Not now, then the check.
    5. Your details: name, date of birth, NHS number. If they differ: your Health Visiting team.
    6. Contact details: email address and mobile number.
  - Each step ends with "This is the NHS login page, …" and asks about that screen, then the results; Done goes back to NHS login problems.
  - Every video uses Charlotte Somers' made-up details only, the same contact details as in How to sign in's videos (c.somers@example.com, mobile ending 0123), NHS number 123 456 7890, date of birth 14 March 1990, a 9:41 status bar, no password manager. Every second frame was read by OCR: none of David's details.
- The old Check your details picture (page step-h, Classic look) showed a real date of birth; it now shows Charlotte's made-up one, 14 March 1990. (The live guide 6.22 keeps the old picture until a version is made live.)
- New files: `clips/g-nhs-1…6.mp4` and `.jpg` (6.9 MB, they only download when a step is opened). How they were made: `scripts/assets/nhscheck/` (the recording itself is not in the repository).
- Built by `scripts/make634.py`. Checked in Chromium: `scripts/check_check_nhs.py` 22/22 (opening, Next through all six steps, the button, Done, an answer's link and back, Back, Classic, room at 9 iPhone sizes from the SE in Safari), 1,616 iPhone-size screens (0 problems), JavaScript checks pass.

## 6.32 (mock-up) – 19 Dec 2026
- Built from mock-up 6.29 (not 6.30/6.31, so it can be judged on its own). How to sign in: each step now names the screen its video ends on, with the GM Early Years App icon or the NHS logo, and the question then asks about that same screen.
  - Step 1: "This is the GM Early Years App sign-in page." → Can you see the GM Early Years App sign-in page?
  - Step 2: "This is the NHS login page, Log in to GM Identity." → Can you see the Log in to GM Identity page?
  - Step 3: "This is the NHS login page, Enter the security code." → Can you see the Enter the security code page?
  - Step 4: after task 3, "This is the NHS login page, Trust this device."; at the end, "This is the GM Early Years App, with Send Code." → Can you see the Send Code button?
  - Step 5: "The GM Early Years App opens, with a message on top." → Has the GM Early Years App opened?
  - Step 6: "This is your My details page. You're signed in." → Can you see the My details page?
  - The answers that went with the old questions changed to match (for example "Yes, I can see it" / "No, I can't").
  - Each line appears at the moment the screen appears in the video (timed from the clips).
- Built by `scripts/make632.py`. Checked in Chromium: room for every step's instructions and question at 6 sizes (SE in Safari to Pro Max), 1,616 iPhone-size screens (0 problems), JavaScript checks pass, How to sign in's Next/Back check 17/17.

## 6.30 and 6.31 (mock-ups for comparing) – 19 Dec 2026
- Both built from mock-up 6.29. David prefers the Contents page's layout but finds it a little small.
  - Contents keeps its layout, bigger. The About row stays as it is.
  - Troubleshooting is laid out like Contents: its line, then START HERE (Sign-in troubleshooter), TOPICS (NHS login problems, GM Early Years App, Getting set up) and SUPPORT CONTACTS (Still need help?).
  - Support Contacts is a page again in every look (its presentation is switched off for the mock-ups), laid out like Contents: its line, WHO TO CONTACT (Your Health Visiting team; NHS login Support team with the NHS logo; GM Early Years App Support with the App icon) and OTHER FORMATS. Its title box now matches the other pages (blue ring with a headset, "Choose who to contact").
  - The three pages share one size and get smaller step by step only on screens too short for it.
  - Page subtitles keep clear of the Contents button (they could reach under its label on the iPhone SE).
- **6.30, a little bigger:** icons 36 px, titles 18 px, rows 56 px (Contents was 30 px, 17 px, 44 to 47 px).
- **6.31, bigger:** icons 42 px, titles 19 px, rows 64 px. On the iPhone 11 in Safari, Contents steps down slightly (rows 60 px).
- Built by `scripts/make630.py` (one script, `6.30` or `6.31`). Checked in Chromium: 1,616 iPhone-size screens each (0 problems), JavaScript checks pass, every Support Contacts row opens its page and Back returns (Professional and Classic).

## 6.29 (mock-up) – 19 Dec 2026
- Built from mock-up 6.28.
  - How to sign in, step 1 (Activation Link): when the video reaches the App's sign-in page, a line appears under the third task: "This is the **GM Early Years App sign-in page**.", with the GM Early Years App icon in the number column.
  - Support Contacts: NHS login Support shows the NHS logo (white NHS mark on NHS blue), as the NHS login problems box does on Troubleshooting.
  - Fix: the Troubleshooting menus' fitter (6.27/6.28) kept setting itself off and refitted on every other frame while one of those pages was open. It now runs once when the page is shown (and on rotation or resize).
- Built by `scripts/make629.py`. Checked in Chromium: 1,616 iPhone-size screens (0 problems), JavaScript checks pass; step 1 photographed at the end of its video on 3 sizes and both looks.

## 6.28 (mock-up) – 19 Dec 2026
- Built from mock-up 6.27, with David's corrections to Troubleshooting.
  - GM Early Years App: the line now reads "The GM Early Years App is managed by Health Visiting teams. Your Health Visiting team can help with the following problems." (short version on small screens: the second sentence). The HOW TO block has gone. SUPPORT CONTACTS now has Your Health Visiting team ("Find your team and call them") in place of GM Early Years App Support.
  - New page **Getting set up** (page 29): a line, HOW TO with How to install the App and Add to Home Screen, and SUPPORT CONTACTS with GM Early Years App Support. How to install the App and Add to Home Screen now go back to it (Back, Done, and the stage line in Classic).
  - Troubleshooting has a fifth box, Getting set up ("Installing the App, Home Screen"), before Still need help?. The GM Early Years App box now says "Account details, Activation Link". On shorter screens the five boxes get smaller step by step and stay the same size (on the iPhone SE in Safari the first one is taller).
- The pages after Getting set up move up one: 54 pages.
- Built by `scripts/make628.py`. Checked in Chromium: 1,616 iPhone-size screens (0 problems), JavaScript checks pass, and the journeys: Getting set up → install steps → Done → Getting set up; Add to Home Screen → Done/Back → Getting set up; GM Early Years App → Your Health Visiting team → Back; Getting set up → GM Early Years App Support → Back.

## 6.27 (mock-up) – 19 Dec 2026
- Built from mock-up 6.26. NHS login problems and GM Early Years App are set out like Contents: a short line about who runs the service, then white blocks with a small label above each one.
  - NHS login problems: the line now reads "NHS login is run by the NHS. Only the NHS login Support team can see or change your account." PROBLEMS above the 8 problems, and a new SUPPORT CONTACTS block with one row, NHS login Support team.
  - GM Early Years App: a new line, "The GM Early Years App is run by the GMCA. Its Support team is the Greater Manchester Digital Platform Support team (GMDP Support)." The single block is split into PROBLEMS (5) and HOW TO (2), plus a SUPPORT CONTACTS block with GM Early Years App Support.
  - The contacts rows use the same logo, name and page as on Support Contacts. Back (and NHS login Support's Done) brings you back to the page you came from.
- The two pages have their own fitter. Everything shows when there is room; on shorter screens, step by step: the row descriptions go, the spacing closes up, the labels get smaller, the line becomes a short version (also when the long one would take 4 lines), the rows go from 44 to 42 px, NHS loses its PROBLEMS label, and only on the iPhone SE in Safari the line goes.
- Built by `scripts/make627.py`. Checked in Chromium: 1,600 iPhone-size screens (0 problems), JavaScript checks pass, both contacts rows open the right page and come back. Subtitles and hints unchanged.

## 6.26 (mock-up) – 19 Dec 2026
- Built from mock-up 6.25. After 6.25 the only box-shaped buttons left were the buttons inside the fixed pages. They now have round ends too, so every button in the guide is round-ended or round:
  - the blue buttons inside pages (Reset your password, settings.login.nhs.uk, Find your Health Visiting team, NHS login Help Centre and others; 17 on 14 pages);
  - the white Still stuck? buttons (Contact NHS login, Get help; 12);
  - Open the guide in Safari on Add to Home Screen.
- Only the corners change. Cards and rows that open something (with an arrow) and the Settings choices stay rectangles, as in iPhone Settings. Classic pages unchanged.
- Built by `scripts/make626.py`. Checked in Chromium: 1,600 iPhone-size screens (0 problems); JavaScript checks pass.

## 6.25 (mock-up) – 19 Dec 2026
- Built from mock-up 6.24. David: "there is still a combination of pill and box navigation buttons. Does this look professional?" Claude: no.
- The fixed pages' bottom bar is now the presentations' bar, measured from them, in every look but Classic:
  - Back, Next, Done and Begin have round ends, are 112 × 50 px (46 px high on the iPhone SE in Safari) and use Montserrat extra bold 17 px. Back is white with a soft ring; Next, Done and Begin are blue.
  - They sit in the same places: 16 px from the bottom (9 px on the iPhone SE in Safari), 18 px from the sides (22 px from 414 px wide), at most 380 px across.
  - The frosted panel is gone. The hint ("Tap Done to go back to the list") sits where the presentations have their part line, left-aligned, without its "i" sign. It is still left out on short screens.
  - 12 px is kept clear between the page and the bar.
- The cover's Contents and Start the guide get round ends. Their lettering stays, because Start the guide is too wide in Montserrat.
- Built by `scripts/make625.py`. Checked in Chromium:
  - All 44 fixed pages at 12 iPhone sizes: Back and Next exactly where the presentations' are (same size and place), the hint on the presentations' part line, no hint cut short, no page that scrolls.
  - No button's word wraps (55 pages, 3 sizes).
  - 1,600 iPhone-size screens (0 problems).
  - JavaScript checks pass.

## 6.24 (mock-up) – 19 Dec 2026
- Built from mock-up 6.23. David: "Perhaps the old title bars should be updated to look like the new title bars … can we shorten what's there to fit on one line … a title at the top and then a subtitle below … as close as possible and slick as the other pages … give before and after shots."
- **Every fixed page's title (44 pages) now looks like the presentations' title**, in Professional and Dark cinema (the fixed pages are light in both). Classic pages keeps the old title box.
  - No box. A round ring in the page's colour (NHS blue, the App's pink, or slate for About this guide, Settings and Search) holds the page's sign, the official NHS sign, or the step number on step pages.
  - The title is in capitals on one line, with a short subtitle under it, then a fine line. Sizes and places match the presentations at every iPhone size, measured from them (the line sits at 71 px on the iPhone SE in Safari and at 75–79 px on the others).
  - On step pages the line under the title is the step progress, and the subtitle says STEP n OF N.
  - The "Stage 3 · …" line and the Step label are gone; the subtitle says where the page belongs (for example NHS LOGIN PROBLEMS).
  - Contents sits at the top right, as on the presentations. On the Contents page, Settings and Search sit there instead, as round buttons with their words.
- **13 titles are shortened** to fit one line on the iPhone SE: Check NHS login, Security code, Find the code, Enter the code, Details differ, Forgot password, Can't open email, Mobile changed, Install the App, Account holder, Details don't match, Partner's details, Someone else, plus Accessibility and Feedback on the statement pages. The others keep their words. A title that is only a little too long is up to 9% smaller (never below 18.5 px) so it stays on one line.
- Presentations: the word under Contents is 11 px and 2 px under the button, so it stays clear of the line on the iPhone SE. The Welcome lesson's list draws Contents round.
- The rows in the Troubleshooting lists and Contents still use the old names; they would change to match if David agrees the titles.
- Built by `scripts/make624.py`. Checked in Chromium:
  - All 44 titles at 12 iPhone sizes: every title on one line, nothing under the Contents button or its word, and the line in the same place as the presentations' line.
  - 1,600 iPhone-size screens: 0 problems (6.22 also 0).
  - JavaScript checks pass.
  - Classic pages still shows the old title box with the full titles.

## 6.23 (mock-up) – 19 Dec 2026
- Built from the 6.22 trial, after the bottom-navigation review. David: keep the media-player transport (Back · Pause · Next) and put Contents beside the title; a greyed-out button would only make people ask why. "If the contents button causes a problem for some of the pages … let's create mock-ups so we understand what would be the problem, what would be the impact."
- **Fixed pages:** a round Contents button with the word Contents under it, at the top right of the title box (not on the Contents page itself). The bottom bar's middle Contents is hidden but keeps its place, so Back and Next do not move. The cover keeps its own Contents button.
- **Presentations:** the top-right Contents is round, with the word Contents under it. The middle of the bottom bar is Pause while something plays and empty otherwise (no Contents there any more).
- Nothing else changes. Not on the trial; trial and live stay 6.22.
- Built by `scripts/make623.py`. Measured in Chromium, Professional, 12 iPhone sizes, every title box against 6.22:
  - The new button overlaps nothing, and Back and Next stay where they were.
  - Titles that now break onto two lines: Mobile number changed and Someone else signing in (every size), Cannot open your email (most sizes, iPhone 11 included), Accessibility statement (smaller sizes). Check your NHS login steps 3 and 5 go from two lines to three on the smaller iPhones. In Classic pages also Your Health Visiting team, NHS login Support team and GM Early Years App Support.
  - The stage line is cut short ("Stage 3 · NHS login pr…", "Installing th…") on all seven Check your NHS login steps and the install pages, where the Step label, the stage line and Contents share the top line.
  - The other fixed pages fit as before.
  - Presentations: no overlaps, but on the iPhone SE the word Contents sits on the line under the title and almost touches "CHOOSE WHO TO CONTACT"; the Welcome's "Using this guide" yellow tag covers the new word, and its list still draws Contents as a square.
- JavaScript checks pass.

## 6.22 (live) – 18 Dec 2026
- David: "Update live with the trial." The live guide (`index.html`) is now a copy of `releases/GM_Early_Years_App_iPhone_v6.22.html`, the same as the trial. The offline cache (`sw.js`) is `ey-guide-v6.22`, and README says 6.22. Version 5.63 stays at /v5/.
- What 6.22 brings to the live guide since 5.63 is in the entries below: 5.64–6.11, 6.12–6.20 and 6.22. Mock-up 6.21 (round-ended page buttons) is not live.
- Checked: the site checks pass on the live and trial files (55 pages), the JavaScript check passes, and 1,600 iPhone-size screens show 0 problems. Real Safari: the trial 6.20 run checked the same pages on all 5 devices.

## 6.22 (trial) – 18 Dec 2026
- The 6.20 trial plus one fix. David: in How to sign in, all of a step's tasks were done but the last one had no green tick.
- Cause: each tick appears over 0.25 s starting at its task's end, and the last task's end was the end of the video. Next stops at the end of the video and waits there, so after tapping Next the last circle stayed empty.
- Fix: the last task of each step now ends 0.45 s before its video ends, so the tick is complete when the video finishes. All six steps were checked: every video already shows the finished result by then.
- Mock-up 6.21 (round buttons on the pages) is not included.
- Built by `scripts/make622.py`. Checked in Chromium:
  - Every step's last tick shows at the end of the video.
  - The bar 17/17, the way into How to sign in 28/28, Done ticks 8/8.
  - 1,600 iPhone-size screens (0 problems).
  - JavaScript and site checks pass.

## 6.21 (mock-up) – 18 Dec 2026
- Built from the 6.20 trial. David asked whether Back and Next should be square too. Claude's view was to keep them with round ends, as iPhone's own large buttons are. On the fixed pages they were only slightly rounded (14 px corners), so this mock-up makes them match the presentations.
- On every fixed page's bottom bar, Back, Next, Done and Start the guide now have fully round ends. So does the Contents button on the cover. Sizes, colours, places and words do not change, and the presentations are not changed.
- Built by `scripts/make621.py`. Checked in Chromium: 1,600 iPhone-size screens with 0 problems; JavaScript and site checks pass. Not yet checked in real Safari, because only the trial is photographed.

## 6.20 (trial) – 18 Dec 2026
- Mock-up 6.18 (square icons) is now on the trial. David: "square boxes are more professional please update the trial".
- The trial now has everything from mock-ups 6.12, 6.13, 6.17 and 6.18:
  - Troubleshooting is made of clear fixed pages again, with the Sign-in troubleshooter at the top.
  - Find your team goes straight to How to sign in, which opens with a short introduction.
  - Every screen starts just under the title.
  - Icons are raised rounded squares in each part's colour, with a white symbol. The title ring stays round.
  - Using this guide shows the real buttons.
  - Support Contacts' boxes are all the same size.
  - Troubleshooting is bigger.
- Mock-ups 6.14–6.16 and 6.19 were pictures for comparing and are not included.
- In the revision history, the rows for mock-ups 6.12, 6.13, 6.17 and 6.18 become one 6.20 row.
- Built by `scripts/make620.py`. Live stays at 5.63.
- Checked in Chromium:
  - Welcome tour 136/136, Next and Back 20/20, headings (0 problems), the bar 17/17, the way into How to sign in 28/28, the team card 21/21, Classic pages 29/29, Troubleshooting 28/28, Done ticks 8/8.
  - 224 presentation screens at 16 sizes, with nothing running into the buttons.
  - 1,600 iPhone-size screens (0 problems).
  - JavaScript and site checks pass.
- Checked in real Safari (run 50313795789; the first Mac failed, and the backup Intel Mac took all 5 devices at 6.20):
  - Welcome, Let's sign in, How to sign in, Troubleshooting, Support Contacts, App Support and NHS login Support fit on the iPhone SE and iPhone 11.
  - Some presentations were caught still loading or part-way through.
  - On the iPhone 11 and Pro Max, Before you sign in showed the first quick check's two answers over the points. This could not be made to happen in Chromium, so it needs a check on a real iPhone.

## 6.18 and 6.19 (mock-ups, for comparing) – 18 Dec 2026
- Both are made from 6.17. Neither is on the trial.
- Both have two changes:
  - **Support Contacts:** the four boxes are now all the same size, the size of the biggest.
  - **Troubleshooting:** the page is bigger, like Support Contacts. It has four separate boxes, all the same size, with 48 px icons, 19 px titles and 17 px descriptions. They get smaller on short screens.
- **6.18, squares (recommended):** every icon in the body is a rounded square, as on the guide's own pages and in iPhone's Settings. In the presentations the icons keep their part colours, white symbol and raised look, without the fine ring. The title ring, the round buttons and the numbered step markers stay round.
- **6.19, circles:** every icon in the body is round. The presentations are as in 6.17, and the icons on the guide's own pages become round too. The pages' title boxes keep their square icon.
- Built by `scripts/make618.py`. Checked in Chromium:
  - 1,600 iPhone-size screens for each mock-up, with 0 problems.
  - Support Contacts, the Welcome's Using this guide and the team card at all 16 sizes, with nothing running into the buttons.
  - Troubleshooting 28/28 for each.
  - JavaScript and site checks pass.

## 6.17 (mock-up) – 18 Dec 2026
- Built from 6.13 (6.14–6.16 were icon pictures for comparing). Three changes, in all eight presentations. The title rings are not changed.
- **The same start line.** Every screen now starts just under the line below the title. Before, the Welcome, Find your team and Before you sign in points sat in the middle of the screen. How to sign in's steps (the list and the phone) also sat in the middle. Now they start in the same place as the question and answer screens. Any spare room is at the bottom.
- **Icons in keeping with the title.** Every icon in the body is round, in the part's own colour (the title ring's colour), with a white sign. It is raised a little, with a light top edge and a soft shadow, and has a fine ring round it like the title's ring. Cards keep their own colours. The call, Maps and team tiles get the same raised look, without the ring, because they are buttons.
- **The buttons as they really look.** The Welcome's "Using this guide" shows Pause, Back and Next as they look at the bottom of the screen, and Contents as it looks at the top. This works in both looks. Before, they were purple round icons.
- Also fixed:
  - Each presentation sizes itself again once its fonts have loaded. The first sizing could use a stand-in font, which made Before you sign in's points about 14 px too tall on the iPhone SE in Safari. That was hidden while they sat in the middle.
  - A part that is still too tall at 17 px gets smaller gaps between its points. The words stay at 17 px.
- Built by `scripts/make617.py`. Checks are listed in the hand-over.

## 6.14, 6.15 and 6.16 (icon mock-ups, for comparing only) – 18 Dec 2026
- Three versions of the body icons, all made from 6.13 and the same as 6.13 in every other way. Not for the trial. The title rings do not change.
- Every body icon (the points, the choice cards, the call / Maps / team tiles, How to sign in's introduction) gets a white sign, raised a little: a soft shadow under it and a faint light edge on top.
- 6.14 Original guide: rounded tiles, all in the GM Early Years App colour (#D4306C to #A3124F), as on the old pages. The call and Maps tiles keep green and blue.
- 6.15 Part colours, tiles: rounded tiles in each part's own colour, made deeper so the white sign stands out.
- 6.16 Part colours, circles: as 6.15, but round, the same shape as the title ring.
- Built by `scripts/make614.py` (one style block before `</head>` of the eight presentations). Icon sizes and places are unchanged, so nothing moves. JavaScript and site checks pass. Pictures: `shots/Body icons - 6.13 now and mock-ups 6.14 6.15 6.16 - Professional.jpg` and `- Dark cinema.jpg`.

## 6.13 (mock-up) – 18 Dec 2026
David: "after the find your health visitor, I want it to go directly to … how to sign in … you will need to have a preamble that explains how the sign-in page works … Currently, it says how to sign in, but it doesn't use the title that the other pages do … I actually quite like that how to sign in design, but it just doesn't match … make it look professional and polished. If you've got to change some of the text for the preamble, please do … clear for somebody who doesn't know what they're doing." (from 6.12)
- The way through: **Find your team → How to sign in.** Find your team's Next (on its card: "When you're ready, tap Next to sign in.") now goes straight to How to sign in. Before you sign in and Let's sign in stay in Troubleshooting, under the Sign-in troubleshooter.
- How to sign in opens with an **introduction in the same style as every other presentation**: the title in its place (a ring with a sign-in sign, HOW TO SIGN IN, "4 things to know", the line under it), then four points typed one after another, the words to notice highlighted:
  - There are 6 short steps. Each one has a short video.
  - Watch the video, then do the same on your phone.
  - After each step, we'll ask if it worked. If not, we'll show you what to do.
  - Have your Activation Link text and your NHS login email and password ready.
- At the bottom: "When you're ready, tap Next to start." and, once the points are typed, the yellow ring round Next (as on Find your team's card). Opening How to sign in no longer starts Step 1 by itself. Next starts Step 1; Back on Step 1 comes back to the introduction; Back on the introduction goes back to where you came from (Find your team, or Let's sign in from the Sign-in troubleshooter, or Contents).
- The two other How to sign in screens that had no title now have it in the same place: **Welcome back** (coming back part-way: Account sign in, Start again, Carry on) and **Your results** (at the end), with their words underneath. On the iPhone SE they close up a little more (`tightest2`) to fit.
- The six steps are unchanged. Replaced: the old opening ("You're ready to sign in / How to sign in", the six steps listed and a Start button, lower down and without the title).
- Built by `scripts/make613.py`. Checked in Chromium: `scripts/check_signin_route.py` 28/28 (Dark cinema and Professional: Find your team's card → How to sign in; the introduction with its title exactly where every step has it; it waits; the ring once typed; Next → Step 1; Back → the introduction → Find your team; from Let's sign in and Contents, Back goes back there); the introduction, Welcome back and Your results fit at all 16 iPhone sizes (least room 10 px, iPhone SE); 1,600 iPhone-size screens (0 problems); headings (0 problems); the bar in Before you sign in and How to sign in 17/17; Troubleshooting 28/28; Classic pages 29/29; Next and Back 20/20; the team card 21/21; Done ticks 8/8; the Welcome 136/136; Let's sign in 13/13; NHS login Support 11/11; the Done tick flow 13/13.

## 6.12 (mock-up) – 18 Dec 2026
David: "the old format for the help pages was a lot clearer. The new format … is so busy, I don't think you can see the wood for the trees … I want to keep them the way they were previously … static … the issue, who can help, what to do next … both the NHS login page, the GM Early Years app page, and it should be GM Early Years app, not just app … the selection at the top … before you check, and the sign in page." His answers: the top row is the **Sign-in troubleshooter**; Check your NHS login also goes back to its step pages; the App page is called **GM Early Years App**. (from the 6.11 trial)
- Troubleshooting is clear fixed pages again, whatever the look in Settings: Troubleshooting, NHS login problems, GM Early Years App and Check your NHS login (its seven step pages). No presentation opens on them. Every problem page is set out as The issue / Who can help / What to do, as before.
- Troubleshooting's list: **Sign-in troubleshooter** ("5 quick checks, then sign in step by step"; opens Let's sign in with its two stages, and Back comes back) at the top, then NHS login problems, **GM Early Years App** ("Account, Activation Link, installing"), Still need help? ("Contact GM Early Years App Support").
- App problems is called **GM Early Years App**: its title box, the stage line on its eight help pages ("Stage 3 · GM Early Years App") and Contents ("NHS login and GM Early Years App").
- Still need help? names **GM Early Years App Support**, as Support Contacts does ("Email GM Early Years App Support").
- The four presentations these pages used are taken out (the guide is 3.19 MB, was 3.96 MB). Support Contacts, Find your team, Let's sign in, Before you sign in and How to sign in are unchanged, and so is Classic pages in Settings.
- Built by `scripts/make612.py`. Checked in Chromium: `scripts/check_troubleshooting_pages.py` 28/28 (Dark cinema and Professional: each page is its own page with nothing opening; the four rows; Sign-in troubleshooter → Let's sign in and back; NHS login problems → Forgotten password → Done back; Check your NHS login's steps to the end → Done back to NHS login problems; GM Early Years App → Partner's details used → Find your Health Visiting team; Still need help?); 1,600 iPhone-size screens (0 problems); headings (0 problems); Classic pages 31/31; Next and Back 20/20; the bar 17/17; the team card 21/21; Done ticks 8/8; the Welcome 136/136; Let's sign in 13/13; NHS login Support 11/11 (now reached from Check your NHS login's step 6); the Done tick flow 13/13; JavaScript and site checks pass.

## Version 5 archive – 18 Dec 2026
David: "I do not want to update older versions. I just want to save them as they are static. So yes, please create version 5, which is 5.63."
- The live guide 5.63 is saved at https://david-somers-jupiter-6.github.io/gm-early-years-app-iphone-guide/v5/ (folder `v5/`), as version 4 is at `/v4/`. It is never changed again.
- It has its own copy of the 21 videos and pictures it uses (so later recordings never change it), its own icons and Home Screen details ("EY Guide 5.63"), and a small note at the top: "Earlier version of this guide (5.63). Open the current guide", closed with its cross. The note floats over the page, so nothing moves. No offline copy: it needs a signal.
- Made by `scripts/make_v5_archive.py`; published by `deploy-pages.yml`. The guide's own version numbers are not changed by this.
- Checked in Chromium on the iPhone SE and iPhone 11 sizes: it shows Version 5.63, the note closes and stays closed for the visit, the install videos come from `v5/clips/`, no script errors.

## 6.11 (trial) – 18 Dec 2026
David: "Add the mock-up to trial." Mock-up 6.10 on the trial (`preview/index.html`), as version 6.11. Live stays at 5.63.
- In the trial since 6.03: the Done ticks on Let's sign in are for this visit only (6.04); Add to Home Screen always shows its steps (6.04); the presentations' fonts are kept once (6.05); App problems is the presentation Help with the App, with Getting set up apart from the problems (6.06); Find your team from Support Contacts is the same as from the start, and Done goes back (6.07); Help with the App's and Help with NHS login's answers are set out as The issue, Who can help, What to do (6.08, 6.10); Settings has a third look, Classic pages (6.09).
- The seven "Mock-up" rows (6.04 to 6.10) in the revision history are one 6.11 row.
- Built by `scripts/make611.py`.

## 6.10 (mock-up) – 18 Dec 2026
David, "Yes, please" to giving Help with NHS login's answers the same layout as Help with the App (6.08). (from 6.09)
- Help with NHS login's answers (Part 3 What to do) are set out as on the old NHS login problem pages, in both looks: the reassuring line above the card (with the old "i" sign), then **The issue**, **Who can help** (the NHS sign on NHS blue: **NHS login Support team**, "Only they can see or change your NHS login account.") and **What to do** (green tick), then the way forward as before.
- Where there are two things to do (Can't open your email, Mobile number changed, Name has changed) they are numbered 1 and 2, as on the old pages.
- Each issue is one short line, e.g. "You can't open your NHS login email.", "Your mobile number has changed.", "Your name has changed.", so the answers with two ways forward fit the iPhone SE.
- On the smallest screens the rows close up, then the line above the card, the small lines on the tiles and the "Only they can…" line go, and the tiles become 46 px high (`tightr`, `nook`, `nosm`, `tightr2`, `nowd`, `tl44`).
- Built by `scripts/make610.py` (words `scripts/present610/words-nhs.json`). Checked in Chromium: every answer fits at all 16 iPhone sizes in both looks (least room 18 px; on the iPhone SE in Safari 25 px); `scripts/check_nhs_answers.py` 20/20 (all seven answers in both looks, NHS login Support → NHS login Support team, Your Health Visiting team → Find your team); 1,600 iPhone-size screens (0 problems); headings (0 problems); Help with the App 34/34; Classic pages 31/31; Next and Back 20/20; the bar 17/17; the team card 21/21; Done ticks 8/8; Let's sign in 13/13; NHS login Support 11/11.

## 6.09 (mock-up) – 15 Dec 2026
David: "is there any way we could … have another option in settings for the previous format, as in the early years app title boxes and the rest of it, the icons and everything else? … See if it's feasible. See how we would do it." (from 6.08)
- Settings > Look has a third choice, **Classic pages** ("Pages with title boxes"), kept on the iPhone like the other two (`gmey-skin` = `classic`, `<html data-skin="classic">`). The page now says "Choose how the guide looks."
- In Classic pages, reaching a page shows the guide's own page (title box, icons, list) instead of opening its presentation: Introduction, How this guide works, Your Health Visiting team (both), Let's sign in, Troubleshooting, NHS login problems, Check your NHS login, App problems (the old list and its problem pages), Support Contacts, NHS login Support team, GM Early Years App Support.
- Before you sign in, How to sign in and Find your team have no old pages with their content (their pages always opened them), so in Classic pages they show their page with its Start/Begin card, and open when it is tapped, in the light look.
- Switching look takes effect at once, without reloading. Dark cinema and Professional are unchanged.
- On the iPhone SE the three looks are a little closer together so Settings still fits.
- Built by `scripts/make609.py`. Checked in Chromium: Classic pages journeys (`scripts/check_classic_pages.py`, 31/31: every presentation page shows its own page with nothing opening, no curtain left, the team card opens Find your team in the light look, App problems → Partner's details used, Start the checks opens Before you sign in, back to Dark cinema opens the presentations again, Start the guide → Introduction → Your Health Visiting team → Let's sign in → Before you sign in → How to sign in); the 15 pages in Classic pages fit at all 16 iPhone sizes; 1,600 iPhone-size screens (0 problems); Help with the App 34/34; Next and Back 20/20; the bar 17/17; the team card 21/21; Done ticks 8/8; Let's sign in 13/13; NHS login Support 11/11.

## 6.08 (mock-up) – 15 Dec 2026
David, with Help with the App's "Partner's details used" beside the old page: "I prefer the older format … split up into the issue, who can help, what to do. That works far better … And for problems, that I think works a lot better. So can you change it to that kind of format?" (from 6.07)
- Help with the App's answers (Part 3 What to do) are set out as on the old problem pages, in both looks: the reassuring line above the card ("Your team can put this right.", with the old "i" sign), then one card with three labelled rows, each with its own sign: **The issue** (slate), **Who can help** (magenta, the name in bold), **What to do** (green tick), with thin lines between; then the way forward, Your Health Visiting team (Find their number). No Activation Link keeps "Don't set up another App account while you wait."
- Words from the old pages, with two issues made into real issues: "Your App account was set up for the wrong person." and "Your Activation Link hasn't arrived." (What to do starts "Check your texts").
- On small screens the rows close up, then the line above the card goes, then the small line on the tile (`tightr`, `nook`, `nosm`, `tightr2`).
- Only Help with the App changes; Help with NHS login keeps its numbered steps for now.
- Built by `scripts/make608.py` (words `scripts/present608/words-app.json`). Checked in Chromium: every answer fits at all 16 iPhone sizes in both looks (least room 21 px; No Activation Link on the iPhone SE in Safari 27 px); Help with the App's ways in and out 34/34; 1,600 iPhone-size screens (0 problems); headings (0 problems); Next and Back 20/20; the bar 17/17; the team card 21/21; Done ticks this visit only 8/8; JavaScript passes.

## 6.07 (mock-up) – 15 Dec 2026
David: “Update Find your team in contacts to be the same as find your team in the before you start section.” (from 6.06)
- Your Health Visiting team opened from Support Contacts (page `s5-hv`) now shows the same card as from the start of the guide (page `hv`): the line under the heading says “Here if you need them” (was “Call them for help”); the extra line “Say you need help signing in to the GM Early Years App.” has gone, so long team names are no longer shortened to make room; and above the buttons, the same kind of line says what to do next, **“When you’re ready, tap Done to go back.”**, with the same yellow ring, here on the green Done (the start keeps “When you’re ready, tap Next to sign in.” on Next).
- **Done from Support Contacts now goes back** to where you came from (Support Contacts, or the page you were on for a side trip). It went on to the next page, NHS login Support.
- Part 1 Find your team and the area and team questions were already the same both ways in.
- Built by `scripts/make607.py`. Checked in Chromium: every team’s card fits on the iPhone SE, the iPhone 11 Pro size and the iPhone 11, both ways in (the same layout each way); the line and ring at 4 widths both ways in, and Done going back to Support Contacts (`scripts/check_team_card_next.py`, 21/21); 1,600 iPhone-size screens (0 problems); headings (0 problems); Next and Back 20/20; Help with the App 34/34; Done ticks this visit only 8/8; JavaScript (35 pass).

## 6.06 (mock-up) – 15 Dec 2026
David, on Stage 3 Troubleshooting, App problems: “How can we do that in the current format? … there’s an awful lot of options … Maybe it needs separating out … two there which are like additions rather than problems: How to install the App and Add to Home Screen … easy to use and polished and professional.” (from 6.05)
- App problems (page `s4-gm`) was an old-style list of seven links. It is now **Help with the App**, a presentation in the same design as Help with NHS login, in both looks:
  - **Part 1 The App** (3 things to know): your Health Visiting team sets up your account; it is for the account holder, the child’s mother or primary carer; most App problems are quick to put right.
  - **Part 2 What’s happening?** Three choices, not seven: *It’s about the account holder* (then: it’s for the wrong person / a partner’s details were used / someone else wants to sign in), *My details don’t match*, *No Activation Link*. Under them, set apart under its own heading **Getting set up**, two smaller tiles: *Install the App* and *Add to Home Screen* (the existing step pages; coming back opens the question again).
  - **Part 3 What to do**: the answer, in the words of the old problem page, with your Health Visiting team as the way forward. No Activation Link also says “Don’t set up another App account while you wait.” (from While you wait).
- Back from an answer goes back to its question and forgets the answer, so coming back from a page chosen on the question opens the question, not an old answer.
- The old problem pages stay for Contents, Search and other links. Every presentation’s heading list gains “The App” (no size change).
- Built by `scripts/make606.py` (words `scripts/present606/words-app.json`, style `setup.css`); new doc `#app-doc` from `#nhs-doc`, with its fonts from the guide (6.05). The guide is 3.95 MB.
- Checked in Chromium: the ways in and out (`scripts/check_app_help.py`: Troubleshooting → Help with the App, the choices and answers, the team tile and back, Getting set up → Add to Home Screen and Install the App and back, Done → Troubleshooting), both looks 34/34; every screen fits at all 16 iPhone sizes (least room 19 px, iPhone SE); 1,600 iPhone-size screens (0 problems); headings on 73 screens (0 problems); Next and Back 20/20; the bar 17/17; the team card 20/20; Done ticks this visit only 8/8; the buttons lesson 68/68; Let’s sign in, Done ticks and NHS login Support journeys 13/13, 13/13, 11/11; JavaScript (35 pass).

## 6.05 (mock-up) – 15 Dec 2026
Housekeeping needed for David’s next request (App problems as a presentation); nothing on screen changes.
- Each of the eleven presentations carried its own copy of the guide’s two fonts (Source Sans 3 and Montserrat, about 100 KB). The guide was 4.96 MB, and `validate_site.py` stops at 5 MB, so one more presentation would have been too big.
- Now each presentation has a marker where its fonts were, and the guide puts the same two fonts in as the presentation opens, taken once from the guide’s own styles. The guide is **3.84 MB** (was 4.96 MB).
- Built by `scripts/make605.py`. Checked in Chromium: in every presentation (11 pages, both looks) both fonts load and the screens match 6.04 (`scripts/check_fonts_once.py`, 22/22); heading sizes are exactly the same as in 6.03 on 4 sizes; 1,600 iPhone-size screens (0 problems); Next and Back 20/20; the bar 17/17; the team card 20/20; Done ticks this visit only 8/8; JavaScript (34 pass).

## 6.04 (mock-up) – 15 Dec 2026
David, with a screenshot of Let’s sign in showing All done on a new visit: “it’s saving what you’ve done from previous instances rather than the current instance … I really like the fact that it updates … But … when you first go in there, you don’t want it to do that … because it’s not accurate.” And: “add to home screen … once you’ve added it, it doesn’t show the information. I want it to show the information anyway, because you don’t know what you don’t know.” (from the 6.03 trial)
- **Done ticks are for this visit only.** They were kept on the iPhone for good (since 5.92). Now they are kept only while the guide is open: a new Safari tab, or the Home Screen app opened afresh, starts with no ticks. Within a visit the ticks stay as you move around and come back to Let’s sign in. The old lasting ticks are removed when the guide opens.
- **Add to Home Screen shows its steps from the Home Screen too.** A green line at the top says the guide is already on the Home Screen, “Here is how it was done, if you ever need it again.”, then the same steps as in Safari. It fits on every iPhone size.
- Built by `scripts/make604.py`. New check `scripts/check_stages_visit.py` (an older version’s lasting ticks are ignored and removed; a tick shows within the visit; a new tab starts clean), both looks 8/8; it fails on 6.03, as it should. Done ticks journey 13/13. JavaScript (34 pass).

## 6.03 (trial) – 15 Dec 2026
David, asked whether to put 6.02 on the trial: “Yes please”.
- The trial is now mock-ups 5.99 to 6.02: Your Health Visiting team finds your team first; its card reads top to bottom (the team, Tap to call, Tap to open in Maps with a small map in clear colours, what they can do), then “When you’re ready, tap Next to sign in.” with Next ringed; Help me sign in is called Let’s sign in and starts “You’re ready to sign in.” The four mock-up rows in the revision history are one 6.03 row.
- Built by `scripts/make603.py` (writes `preview/index.html`). Live stays 5.63.
- Checked in Chromium: 1,600 iPhone-size screens (0 problems), every team’s card on the iPhone SE and iPhone 11 from the start and from Support Contacts, the ring and the line 20/20, the buttons lesson 68/68, Next and Back 20/20, the bar 17/17, headings (0 problems), JavaScript (34 pass), site checks 25/25, Let’s sign in / Done ticks / NHS login Support journeys in both looks (13/13, 13/13, 11/11).

## 6.02 (mock-up) – 15 Dec 2026
David, with a screenshot of the team’s card on his iPhone: “Can you make the map icon / image any clearer, or use less washed out colours”.
- The drawn map (across the top of the Maps tile, and the small square map on smaller iPhones) is redrawn in clearer, stronger colours, like a real map: a yellow main road with an orange edge, white side roads with grey edges, green parks, a blue river and grey buildings. They sit in the middle of the picture, so they still show when the map is low (52 px).
- The pin is larger and a deeper red, with a darker shadow. Its pulse is a red ring (it was a pale pink disc).
- The map sign beside “TAP TO OPEN IN MAPS” is a filled white folded map on a stronger blue circle (it was a thin outline on light blue).
- Nothing else changes. Every team’s card still fits on the iPhone SE, the iPhone 11 Pro size and the iPhone 11, from the start and from Support Contacts.
- Built by `scripts/make602.py`. Checked in Chromium: 1,600 iPhone-size screens (0 problems), the ring and the line 20/20, JavaScript (34 pass).

## 6.01 (mock-up) – 15 Dec 2026
David, on the team’s card: the important information about the team first (name, number, address); make it clear that you tap the number to call and the address to see it in Maps, “maybe a little map icon”; give Maps more impact (“a really cool feature, not just something tagged along the bottom”); then what they can do as bullet points; then “when you’re ready, tap Next”. “Some kind of flow … clear, professional and calm”, for people who are frustrated because they could not sign in.
- The card now reads, and appears, top to bottom: the team’s name; the phone tile with **TAP TO CALL** above the number and hours; the Maps tile with a small drawn **map** across the top (the pin drops in, then a soft pulse), a map sign and **TAP TO OPEN IN MAPS** above the address; then, under the card, **They can:** with three ticks: Send you a new **Activation Link** / Change the **email address** in your account / Change the **mobile number** in your account.
- Then, from the start of the guide, “When you’re ready, tap Next to sign in.” fades in above the buttons (1.5 s), and Next’s yellow ring follows (2.2 s, was 1.2 s), once the rest has appeared.
- The line above the number (5.99–6.00) has gone: the tiles now say what tapping them does. From Support Contacts the card is the same, with “Say you need help signing in to the GM Early Years App.” under the phone tile, and Done.
- Smaller iPhones, only as far as needed: tighter spacing, a lower map (52 px), the team’s short name, no arrows, no box round the card, then a **small square map** beside the address in place of the wide one, then 16 px address and ticks, then (Support Contacts only) “Say you need help signing in.” Nothing is left out. Every team fits on the iPhone SE (from the start and from Support Contacts), the standard iPhone and the iPhone 11.
- VoiceOver reads the card in the same order, ending with what to do next.
- Built by `scripts/make601.py`. Checked in Chromium: every team’s card on the iPhone SE, standard iPhone and iPhone 11, both looks and both ways in; the card arriving step by step; 1,600 iPhone-size screens (0 problems); the ring and the line at 4 widths 20/20; headings (0 problems); Next and Back 20/20; the bar 17/17; JavaScript (34 pass); Let’s sign in and Done ticks journeys 13/13.

## 6.00 (mock-up) – 15 Dec 2026
David, on the team’s card: “If there’s a pause … when your team information is displayed, then the user needs to know to click next … If they don’t know they’ve got to select next, they won’t do it. They’ll get frustrated.” And: walk through every update to check it is logical and easy to use.
- Walk-through of the journey from the Handy tip: Find your team moves on by itself (Next counts down); the area and team screens ask a question; Let’s sign in has a big Before you sign in card marked Start here. The team’s card was the one screen that simply waited, with nothing on it saying what to do. In 5.99 the only clue was a small “Up next  Let’s sign in” label.
- On that card (from the start of the guide), the line above the buttons now says **“When you’re ready, tap Next to sign in.”**, with Next highlighted. It is larger and darker than the part labels and sits in the room of the label and the three progress lines (25 px either way, so nothing moves).
- 1.2 seconds after the card appears (time to read the team’s name), **Next gets the yellow ring** the Welcome uses to teach the buttons, gently breathing (still with Reduce Motion). VoiceOver reads the same sentence at the end of the card.
- From Support Contacts the card is as before (Done, no ring).
- Version 6.00 follows 5.99, as 4.00 followed 3.99.
- Built by `scripts/make600.py`. New check `scripts/check_team_card_next.py`: ring and line at 320, 375, 414 and 440 wide (20/20). Checked in Chromium: the journey Find your team → card → Next → Let’s sign in (both looks, SE and iPhone 11), 1,600 iPhone-size screens (0 problems), headings (0 problems), Next and Back 20/20, the bar 17/17, JavaScript (34 pass), Let’s sign in / Done ticks journeys 13/13 in both looks.

## 5.99 (mock-up) – 15 Dec 2026
David, on what comes after Your Health Visiting team: “I'm trying to get away from it just being a problem rather than just being this is how you do it … Are you ready to sign into your account? … really professional, really clear and easy to use.” Then: “mock-up the new changes.” (from the 5.98 trial)
- Your Health Visiting team finds the team first. Part 1 is now **Find your team**, with two lines: “First, let’s find your Health Visiting team. They set up your account.” and “Choose your area, then your team. We’ll show you how to contact them.” (It had four lines about what the team can do, before you had chosen a team.)
- The team’s card, from the start of the guide: the line under the heading is “Here if you need them” (was “How to contact them”). Above the number, a tick and “They can send you a new Activation Link, or change your email or mobile number.” (was “If you need to call them, tap the number below.”). From Support Contacts the card is as it was.
- The next step is said plainly: on the card the right button is **Next** (was a green Done), and the line above the buttons says **Up next  Let’s sign in** (it repeated the team’s name).
- **Help me sign in is called Let’s sign in.** It starts “You’re ready to sign in. It takes two short stages.” (was “Most sign-in problems come from a few simple things. So we check those first.”) and ends “If anything doesn’t work, we’ll show you what to do, and who can help.” (was “Stuck at any point?…”). The two stages are unchanged.
- Every presentation’s heading list has Find your team and Let’s sign in, so headings stay one size.
- Built by `scripts/make599.py`. Checked in Chromium: every team’s card on the iPhone SE and iPhone 11 in both looks (all fit; from Support Contacts too), the journey Find your team → area → team → card → Next → Let’s sign in (both looks, SE and iPhone 11), 1,600 iPhone-size screens (0 problems), headings on 71 screens at 4 sizes (0 problems), Next and Back 20/20, the bar 17/17, the buttons lesson 68/68, JavaScript (34 pass), Let’s sign in / Done ticks / NHS login Support journeys 13/13, 13/13, 11/11 in both looks.

## 5.98 (trial) – 15 Dec 2026
David: “Add 5.97 to the trial.”
- The trial is now mock-ups 5.96 and 5.97: Pause is a round button and Paused is plain to see; the Welcome has a part of its own for the buttons, Using this guide. The two mock-up rows in the revision history are one 5.98 row.
- Built by `scripts/make598.py` (writes `preview/index.html`). Live stays 5.63.
- Checked in Chromium: 1,600 iPhone-size screens (0 problems), the buttons lesson 68/68 (SE and iPhone 11, both looks), Next and Back 24/24, the bar in Before you sign in and How to sign in 17/17, headings (0 problems), JavaScript (34 pass), site checks 25/25, Help me sign in / Done ticks / NHS login Support journeys.

## 5.97 (mock-up) – 15 Dec 2026
David, on the Welcome: “Make it a lot more professional … it goes through the controls, but it doesn't do it very well. Since it's really important to get that information over and it's clear, easy to understand … see if you can make it a lot better.” (from mock-up 5.96)
- Review: the buttons were one crowded sentence at the end of Part 1 (“Tap ⏸ to pause, ← to go back or → to go on”) with small symbols inside the words. Each button lit up for a moment as its symbol was typed, so the lesson was over before it could be read. The labels sat on top of the part's name, and Contents (top right) was never explained.
- The Welcome now has three parts: 1 Welcome (its first two lines), 2 **Using this guide** (new), 3 A handy tip.
- Using this guide (“4 buttons to know”) takes one button at a time, each with its own line, typed as every line is: “Tap Pause to stop and read. Tap it again to carry on.” / “Tap Back to go back a step.” / “Tap Next when you're ready to go on.” / “Tap Contents to see every part of the guide.” Each line starts with that button's own sign.
- While a line is read, the real button is ringed in yellow with its name above it (Contents: below it) and the other buttons step back. Each button keeps its ring for the whole of its reading time (Contents too). At the end all four names show together while Next counts down.
- Next and Back still go a line at a time, and the ring follows. Paused, the names make room for “Paused”. The part's name above the bar is hidden during this part only, so nothing overlaps.
- How this guide works (from Contents) now opens at Using this guide.
- Built by `scripts/make597.py` (words and look in `scripts/present597/`). New check `scripts/check_welcome_tour.py` (the ring and names, line by line, both looks, 4 sizes). Checked in Chromium: buttons lesson 136/136, Next and Back 24/24, the bar in Before you sign in and How to sign in 17/17, headings on 71 screens at 4 sizes (0 problems), 1,600 iPhone-size screens (0 problems), JavaScript (34 pass), site checks 25/25, Help me sign in / Done ticks / NHS login Support journeys in both looks.

## 5.96 (mock-up) – 14 Dec 2026
David, on the Welcome: “Being able to stop and start the progress is really important. Right now, right at the bottom, it doesn’t look quite professional … highlight the pause button for a little longer when you highlight both.” (from the 5.95 trial)
- Review: Pause was a bare icon over a 12 px word between two large buttons, so the most important control looked like the least important. Paused looked almost the same as playing. When the Welcome types “Tap ⏸ to pause, ← to go back or → to go on”, each button lit up and the next one switched the last one off, so Pause was lit for about half a second and Next for two. The countdown on Next washed it pale (Professional) or mint green (Dark cinema), which looked like a fault.
- In all eleven presentations (they share the one bar), the centre control is now a round button the height of Back and Next, in their look: white in Professional, glass in Dark cinema. Its sign is larger, and its word is kept for VoiceOver. Contents, in the same place when a screen has finished, matches.
- Paused, it fills like the main button, shows the play sign, says “Paused” just above it and breathes gently (a still ring with Reduce Motion). The part’s name above makes room for it.
- In the Welcome, Pause now stays lit for 3.6 s with its own label, so it is still lit while Back and then Next light up. Tapping it ends its highlight at once.
- The countdown on Next is a light tint of the button’s own colour.
- Built by `scripts/make596.py`. Checked in Chromium: Next and Back 27/27, the bar in Before you sign in and How to sign in 17/17, 1,600 iPhone-size screens (0 problems), JavaScript (no fails), site checks 25/25, and the Welcome filmed in both looks (highlight, pause, play, countdown).

## 5.95 (trial) – 14 Dec 2026
- David: “Add updates to the trial.” The trial is now mock-ups 5.90 to 5.94: Help me sign in in the new design, with the Done tick (Before you sign in comes back to it at the end, and How to sign in's Back too); the Activation Link example says what it is first; NHS login Support in the new design. The five mock-up rows in the revision history become one row. The live guide stays at 5.63.
- Built by `scripts/make595.py` from 5.94. Checked on the trial page: `validate_site` (25/25), `check_javascript`, `check_iphone_sizes` (1,600 checks, 0 problems), `check_headings` (0 problems), `check_next_back` (27/27), `check_bar_bys_hsi` (17/17), the Help me sign in journeys (13/13 in each look) and NHS login Support's ways in and out (11/11 in each look). The real-Safari screenshots run after this push.

## 5.94 (mock-up) – 14 Dec 2026
David: “Update the NHS login Support team page.” (page `s5-2`, from 5.93; nothing else changes)
- The page was still in the old style (title box, a line of text, a list of four links). Its partner, GM Early Years App Support, has been a presentation since 5.66. Now NHS login Support is one too, in the same design and both looks: heading NHS LOGIN SUPPORT with its ring, small line “Help with NHS login”, Contents at the top right, and the one bar (Back · Contents · Done).
- One card, as on GM Early Years App Support's answers: “NHS login has its own Help Centre and support team.” / “Each link below opens the NHS login website.” / “The GMDP Support Team can’t see or change NHS login accounts.” Then four tiles: NHS login Help Centre (Answers to common problems), Contact NHS login (If the Help Centre can’t help), Change email or mobile (In your NHS login settings), Set up an NHS login (If you don’t have one yet). The same four NHS login web addresses as before, in the order NHS login advises: Help Centre first, then contact.
- Done and Back go back to where you came from (Support Contacts, Help with NHS login or GM Early Years App Support, at the same answer). Smaller iPhones: closer together, then without the website line, then without the first line. The four links always stay, with their descriptions. A link only shows a focus ring when a keyboard is used.
- Built by `scripts/make594.py` (`scripts/present594/`: `words-nls.json`, `nls.css`); `check_headings.py` now includes it. Checked in Chromium: 16 sizes in both looks (all fit, least room 18 px), headings the same size as every presentation, every way in and out (11/11 in each look), the Help me sign in journey (13/13), `check_next_back` (27/27), `check_bar_bys_hsi` (17/17), `check_iphone_sizes` (1,600 checks, 0 problems), `check_javascript`, `validate_site`. The file is 4.91 MB; the publishing check stops at 5 MB. Trial (5.89) and live (5.63) unchanged.

## 5.93 (mock-up) – 14 Dec 2026
David: “The Activation link page shows an example, before explaining what was being shown. Do you think that looks professional? If not, could you review and implement a professional design?” Before you sign in, Part 4 Activation Link (from 5.92; nothing else changes):
- Review: after the two points, the text message appeared on its own (with typing dots), and only afterwards did two labels below it say what it was, both with arrows pointing at the whole card rather than at the link. It showed first and explained after.
- Now it says what it is first, then shows it, then points at the link. A line is typed first, as the points are: “Look in **Messages** for a text from **GMCA**. It looks like this:”. Then the text appears as the iPhone's Messages app shows it (GMCA in the middle at the top, “Text Message · Today 09:41”, the grey bubble), with no typing dots, because a text message never shows them. Then the link is highlighted and a yellow label pointing up at it says “This is your Activation Link”.
- The line keeps its full size on every iPhone. Only the message shrinks, if it has to, to fit on the iPhone SE. It is sized to the screen as it is when it starts, because the first fit was measured on the opening screen, whose bar is shorter, and on the iPhone SE the message ran 6 px under the bar.
- Built by `scripts/make593.py` (`scripts/present593/example.css`). Checked in Chromium: the example at the iPhone SE, iPhone 11 and 16 Pro Max in both looks (it fits; the line is 21–24 px); every question and example in Before you sign in fits on the SE and the iPhone 11; `check_bar_bys_hsi` (17/17), `check_next_back` (27/27), `check_headings`, `check_iphone_sizes` (1,600 checks, 0 problems), the Help me sign in journey (13/13), `check_javascript`, `validate_site`. Trial (5.89) and live (5.63) unchanged.

## 5.92 (mock-up) – 14 Dec 2026
David: “Show me a mock-up of the done tick.” (From the 5.91 review: GOV.UK services show a list of tasks, each marked Done once finished.) From 5.91:
- When Before you sign in is finished, Help me sign in shows Stage 1 as Done: a green tick in place of the 1, a green Done label and “All 5 checks done. Tap to go through them again.” Stage 2 is marked Up next. The words above become “The checks are done. Now sign in, one step at a time.”, the line under the heading says “Next: how to sign in”, and the line at the bottom fills half way in green. Next then opens How to sign in.
- If the checks ended with things to sort out (or some were skipped), Stage 1 shows an amber ! with “To sort out” (or “Not finished”) and Stage 2 is still up next.
- When How to sign in ends with all six steps working, Stage 2 shows Done too: “You’re signed in. Well done.” and the bottom line is full.
- The first time a stage shows as finished, its circle fills, the tick draws itself and the label appears (about a second; no movement with Reduce Motion).
- So that the tick is seen: Carry on at the end of Before you sign in now comes back to Help me sign in (it went straight to How to sign in), and Back from How to sign in’s first screen comes back here too (it went to Before you sign in).
- Kept on this iPhone (localStorage `gmey-stages`). Built by `scripts/make592.py` (`scripts/present592/`). Checked in Chromium: every state at 16 sizes in both looks (least room 29 px on the iPhone SE, text 17 px), the whole journey in both looks (13/13 each), `check_iphone_sizes` (1,600 checks, 0 problems), `check_headings`, `check_next_back` (27/27), `check_bar_bys_hsi` (17/17, its Carry on check now expects Help me sign in), `check_javascript`, `validate_site`. Trial (5.89) and live (5.63) unchanged.

## 5.91 (mock-up) – 14 Dec 2026
David: “Does this look professional when compared with professional web apps?” A cleaner finish for Help me sign in (from 5.90; only this page changes):
- Stage 1 had four kinds of emphasis at once (green fill, green edge, the yellow Start here label and a yellow ring round it). It is now the same Start here card as on Troubleshooting and Support Contacts. The ring only shows when a keyboard is used.
- The small coloured bars are gone: five full bars looked like “5 of 5 done”. The counts are in the words instead: “5 quick checks, so signing in works first time” and “6 short steps. Watch each one, then do the same.”
- The short line joining the cards is gone (it looked like a stray mark); the numbers 1 and 2 show the order.
- The help line is plain words, not a box that looked like a button.
- Everything now fits the iPhone SE without leaving anything out. Built by `scripts/make591.py` (`scripts/present591/`). Checked in Chromium: 16 sizes in both looks, `check_headings` (same size as every presentation), `check_iphone_sizes` (1,600 checks, 0 problems), `check_next_back` (27/27), every way in and out (13/13 in each look), `check_javascript`, `validate_site`. Trial (5.89) and live (5.63) unchanged.

## 5.90 (mock-up) – 14 Dec 2026
David: “The Help Me Sign In page doesn’t follow the new design … it’s dark, so it doesn’t follow one design or the other … come up with something that looks professional and maybe is a little more helpful and intuitive.”
- Help me sign in is now a presentation screen like the pages either side of it (Your Health Visiting team before it, Before you sign in after it): the same heading in capitals with its ring, the Contents button at the top right, the same background and the one bar (Back · Contents · Next). It follows the look chosen in Settings, Dark cinema or Professional; it was a dark card on a light page in both.
- What it says: why we check first (“Most sign-in problems come from a few simple things. So we check those first.”), then the two stages in order as numbered cards joined by a line: 1 Before you sign in, marked Start here (5 quick checks, with five small bars), and 2 How to sign in (a short video for each step, with six small bars), then “Stuck at any point? We’ll show you what to do, and who can help.”
- Next, or tapping Stage 1, opens Before you sign in; tapping Stage 2 opens How to sign in (for someone who has already done the checks); Back goes to Your Health Visiting team. The cards come in one after the other. Taller iPhones get more room between them; on the iPhone SE the small bars are left out so everything fits.
- The curtain between presentations now also covers moves to and from Your Health Visiting team and Help me sign in, so the guide page underneath is never seen.
- Built by `scripts/make590.py` (`scripts/present590/`: words and styles). Checked in Chromium: the page at 16 iPhone sizes in both looks, every heading the same size as the other presentations (`check_headings.py`, now including Help me sign in), `check_iphone_sizes` (1,600 checks, 0 problems), `check_next_back` (27/27), `check_bar_bys_hsi` (17/17), `validate_site`, `check_javascript`, and every way in and out of the page (13/13). Trial (5.89) and live (5.63) unchanged.

## 5.89 (trial) – 14 Dec 2026
- Trial of mock-ups 5.86 to 5.88: the old page order back with the new Help me sign in page; one How to sign in page, which opens from every route; its first screen marks the big step. The live guide stays at 5.63.

## 5.88 (mock-up) – 14 Dec 2026
- How to sign in now opens from Contents too. Contents changes page without changing the address, so 5.87 missed it and showed the old page. The old page's content is never shown now.
- The first screen marks the big step. It says "You're ready to sign in" in green with a tick (darker green in Professional, for contrast), puts the heading in capitals like the other presentations, and says "This is the big step. Watch each short video, then do the same on your phone."

## 5.87 (mock-up) – 14 Dec 2026
- There is now one How to sign in page, the presentation's own. Reaching How to sign in (from Next, Contents, Search or a link) opens the step-by-step presentation straight away, behind the curtain like the other presentation pages.
- Back from its first screen goes to Before you sign in. The old page (parts, Watch the whole sign-in, You will need, Begin) is no longer shown.

## 5.86 (mock-up) – 14 Dec 2026
- The old page order is back: Welcome and A handy tip, then Your Health Visiting team, then a new page, Help me sign in, then Before you sign in.
- How can we help? is no longer in the Welcome. The Welcome is now two parts.
- Help me sign in says why we check first and names the two parts, in the same look as Before you sign in.
- Page counters now go to 53, and the Contents button's spoken page number matches the counter.

## 5.85 (trial) – 13 December 2026: mock-ups 5.64 to 5.84 in the trial
David: “Come up with something that’s better. Show me. Create a trial of that.” The trial guide (`preview/`) is now mock-up 5.84 as version 5.85; the 21 mock-up rows in the revision history become one row. The live guide stays at 5.63.
- Built by `scripts/make585.py` from 5.84. Checked: `check_next_back` (27/27) and `check_bar_bys_hsi` (17/17) on the trial page, `check_javascript`, `validate_site` (25/25); everything else on 5.84 (below), which has the same content.
- A side-by-side film (5.81 against the trial) of three moves was sent to David. The real-Safari screenshots run on the trial after this push.

## Mock-up 5.84 – 13 December 2026: a short push between parts, in place of the title cards (mock-up only; trial and live are 5.63)
From mock-up 5.83. David: “from the point of view of a UX professional? Do the transitions between sections work successfully? Are they clear? Are they professional? If not, change them.”
- The review (recorded frame by frame): each part began with a cut to black (near-white in the Professional look), a light sweep and a large centred title card, about 2.6 seconds every time; Before you sign in and How to sign in added a 4.6-second “Part done” screen, so a change of part took about 8 seconds. Clear, but slow and theatrical, and the cut read as a flash.
- **Now, in all nine presentations, a change of part is a short push**, as in an iPhone app: what is on screen slides 26 px and fades out (0.2 s), then the next part slides in from the other side and fades up (0.3 s). Forward slides left, Back slides right. The bar stays still. The heading is already in its place; no cut, no sweep, no title card.
- Before you sign in and How to sign in: no “Part done” screen; each part’s content starts sooner (first point after 0.15 s, was 0.75 s; each step’s video after 0.4 s, was 1.2 s).
- Back from an answer to its question (Help with NHS login and the others) pushes too.
- Reduce Motion: parts change at once.
- Built by `scripts/make584.py` from 5.83; designs `scripts/present584/`. Fixed during the build: on its first frame the animation clock can step a moment backwards, which made the first push clear the part it had just shown; the push now keeps its own phase.
- Checked: the heading check at 16 iPhone sizes (1,104 screens, no problems); every screen of the six choosing presentations (544) and of Who can help (896), no problems; `check_next_back` (27/27, updated for the shorter move), `check_bar_bys_hsi` (17/17); Settings (26/26); the 5.69 bar test (25/30, the five that fail expect Next and Back to skip whole parts, as before 5.77); `check_iphone_sizes` (1584 checks), `check_javascript`, `validate_site` (25/25); recordings of the new moves in both looks. Not yet seen in real Safari.

## Mock-up 5.83 – 13 December 2026: smooth moves, no flashes (mock-up only; trial and live are 5.63)
From mock-up 5.82. David: “when you go between a page and another page, especially where there’s a video, you can sometimes see a flash of a screen … Check each one of the transitions.”
- Recorded with Chromium slowed to a sixth of its speed (like an older iPhone opening a large presentation): each presentation opened with a white frame, then the old five media controls, then its heading that faded away; opening How to sign in showed about a quarter of a second of white; between two presentations the guide’s light background showed through; and How to sign in stayed on top of other pages when its page was left any other way (for example Safari’s Back swipe).
- **Each presentation stays invisible until it has drawn itself, then fades in (0.2 s).**
- **A curtain in the look’s own presentation colour** (dark in Dark cinema, light in Professional) covers every move into, out of and between presentations; it lifts after 2.5 s if a presentation ever fails to draw.
- **How to sign in closes whenever its page is left**, however it is left.
- Built by `scripts/make583.py` from 5.82 (guide only). Checked by recording the same slowed journeys before and after in both looks: no white frames, no old controls, nothing from underneath.

## Mock-up 5.82 – 13 December 2026: fix: Contents from How to sign in (mock-up only; trial and live are 5.63)
Found while recording the transitions: in How to sign in, Contents (top right, and in the bar) changed the page underneath but left the presentation on top, so the screen went dark. It now closes How to sign in first, then opens Contents. Built by `scripts/make582.py` from 5.81.

## Mock-up 5.81 – 13 December 2026: Find your team only inside Support Contacts (mock-up only; trial and live are 5.63)
From mock-up 5.80. David: “find your team. That should be part of support contacts, not a separate find your team thing, or at least not for now.”
- The start of the guide no longer stops at Your Health Visiting team: the welcome and How this guide works go straight on to Before you sign in, whose Back goes to How this guide works.
- Contents: the separate Find your team row has gone; Before you start now says “Introduction and how this guide works”. Your Health Visiting team stays in Support Contacts.
- Every other way in goes to Support Contacts’ Your Health Visiting team: Before you sign in’s two “Find your Health Visiting team” links, the “If your details differ” button, Search’s shortcut, and the old page’s address (`#hv`).
- The page counter now runs 1 to 51 (was 52). The old page stays in the file, out of the way, so it can come back.
- Built by `scripts/make581.py` from 5.80.

## Mock-up 5.80 – 13 December 2026: “Account sign in” instead of “Welcome back” (mock-up only; trial and live are 5.63)
From mock-up 5.79. David: “I don’t know whether it should say welcome back … maybe it should be … account sign in … Let’s put something professional.”
- How to sign in, when you come back to it part-way: the heading is **Account sign in** under “GM Early Years App”; the line under it (“You got to Step 3: Enter credentials.”) and Carry on / Start again are unchanged. The label above the bar says “6 steps · How to sign in”, as on a first visit.
- On the same screen, **Start again** is now on the left and **Carry on** on the right (the way forward on the right, as on the results screens; it was the other way round).
- Built by `scripts/make580.py` from 5.79.

## Mock-up 5.79 – 13 December 2026: results screens always have a way forward, on the right (mock-up only; trial and live are 5.63)
From mock-up 5.78. David: “finish is on the left hand side, which is wrong … finish should be on the right … if I select finish, it then goes to the how to sign in page … that doesn’t make any sense … you’re blocked from going forward.”
- Before you sign in and How to sign in: the results screen always shows **Watch again** (left) and the **way forward** (right, green), whatever the results. Before, a skipped quick check or a problem left only Watch again.
- How to sign in: **Finish** goes to the front of the guide (it went back to the How to sign in page). When a step did not work it says **Get help** and goes to Troubleshooting. Watch again has its word (it was a replay sign only).
- Built by `scripts/make579.py` from 5.78.

## Mock-up 5.78 – 13 December 2026: Before you sign in and How to sign in on the one bar (mock-up only; trial and live are 5.63)
From mock-up 5.77. The navigation review’s one bar (agreed by David), with 5.77’s Next and Back.
- **Back · Pause (or Contents) · Next**; the five media controls have gone. Pause while something plays; Contents on the opening, the quick checks and the results.
- **Next goes to the next important moment:** Before you sign in: each point typed and highlighted, then all the points highlighted together, then the example finished, then each quick check. How to sign in: each task of the step’s video typed and highlighted (the video moves to that moment), the end of the video, then each quick check. After the part’s last one, the start of the next part.
- **A quick check left unanswered never stops Next.** Next on the results goes forward.
- **Back** goes to the moment before the one being read; before the part’s first, the start of the part before; then the opening; then the page you came from.
- Next fills from the left while it counts down to moving on by itself, as in the other seven.
- Built by `scripts/make578.py` from 5.77 (both changed in place).

## Mock-up 5.77 – 13 December 2026: Next and Back go from one important point to the next (mock-up only; trial and live are 5.63)
From mock-up 5.76. David: “back and next take you to the next section rather than the next important point … I want next to actually go to that bit where it’s just highlighted … if you start a section, it should go to the start of a section.”
- In the seven shared-design presentations (welcome, Troubleshooting, Support Contacts, Help with NHS login, Check your NHS login, GM Early Years App Support, Who can help): **Next** goes to the next point fully typed with its key words highlighted (the one before dims), then to all the points highlighted together (where the countdown on Next starts), then to the next part. Next during a title card goes straight to the first point.
- **Back** goes to the point before the one being read (while the next point is appearing, to the one just finished); before the first point, to the **start** of the part before (its title card), never where it was left.
- Pause still works at any moment. Questions and answers are unchanged.
- Built by `scripts/make577.py` from 5.76; designs `scripts/present577/`.

## Mock-up 5.76 – 13 December 2026: the Contents button is the hamburger sign only; larger headings (mock-up only; trial and live are 5.63)
From mock-up 5.75. David: “the contents shortcut that’s in the title bar … making that just a hamburger … only large enough so that you can actually get the large titles. How large could we get?”
- The top-right Contents button in all nine presentations is the **hamburger sign only**, 44 px square (the smallest comfortable size to tap) with a 24 px sign (was 64 px wide with the word). Before you sign in and How to sign in get it in place of Home.
- Headings get 20 px more room, so every heading is larger and still one size on a given iPhone: **about 20 px at 375 wide** (was 18.4), 21.3 at 390, 22.6 at 414, and 24 px (the most) at 430 and 440.
- The seven shared-design presentations carry the guide’s version in their own title again (they said 5.73).
- Built by `scripts/make576.py` from 5.75; designs `scripts/present576/`.

## Mock-up 5.75 – 13 December 2026: Account holder (mock-up only; trial and live are 5.63)
From mock-up 5.74. David: “Set as account holder.”
- Before you sign in, Part 1: the heading is ACCOUNT HOLDER (it was THE ACCOUNT HOLDER); the progress line and the list of five checks keep the full name, as with the headings shortened in 5.70.
- THE ACCOUNT HOLDER set every heading’s size; the widest is now WHAT’S HAPPENING?, so every heading is about 7% larger (18.4 px at 375 wide, was 17.2).
- Fix: the size is now worked out letter by letter, as headings are drawn, so the widest heading stays on one line.
- Built by `scripts/make575.py` from 5.74; designs `scripts/present575/`.

## Mock-up 5.74 – 13 December 2026: the Matching details example shows different details first (mock-up only; trial and live are 5.63)
From mock-up 5.73. David, with a screenshot of Before you sign in, Part 3 Matching details: “For match details, the first example should be when the details do not match, then when they do.”
- **The example now starts with details that do not match.** The rows are checked one by one: name, NHS number and email get a tick; the mobile number in the GM Early Years App is different (in orange), so that row gets a cross on both sides and stays outlined. The sign between the two sets becomes “≠” and “One thing different? You can’t sign in.” appears.
- **Then the App’s mobile number changes to match NHS login:** the crosses turn to ticks, the outline turns green, the sign becomes a green “=”, and the note becomes “Same in both: you can sign in.” The example ends there.
- Same timings, words and layout; only the order is reversed. What a screen reader hears follows the new order.
- Built by `scripts/make574.py` from 5.73 (Before you sign in changed in place).
- Checked: pictures of the example at six moments, in the Professional look; the heading check at 16 iPhone sizes (944 screens: capitals, the same size in every presentation on a phone, every heading on one line now that Support Contacts fits, no problems); every screen of the six choosing presentations (544) and of Who can help (896) at 16 sizes, no problems; the bar tap-through (30/30) and Settings (26/26); `check_iphone_sizes` (1584 checks), `check_javascript`, `validate_site` (25/25). Not yet seen in real Safari.

## Mock-up 5.73 – 13 December 2026: Support Contacts (mock-up only; trial and live are 5.63)
From mock-up 5.72. David: “Support and contacts should be Support Contacts.”
- **“Support Contacts” everywhere it is named:** the cover’s list, Contents (4 · Support Contacts), the page’s title box and stage line, the Support presentation’s heading and page title, GM Early Years App Support’s title card and bar label, and the name a screen reader hears when the presentation opens. Earlier rows in the revision history keep the old name, as they describe what happened then.
- In capitals, SUPPORT CONTACTS is narrower than THE ACCOUNT HOLDER, so it is now on one line on every iPhone (the old name took two lines on the smaller ones), and no heading changes size.
- Built by `scripts/make573.py` from 5.72; designs `scripts/present573/` (the words files now live here, copied from present567).
- Checked: the build stops if the old name is left anywhere a carer can see it; the checks listed under 5.74, which includes this change.

## Mock-up 5.72 – 13 December 2026: presentation headings in capitals again (mock-up only; trial and live are 5.63)
From mock-up 5.71. David: “It doesn’t look as good now that the titles are not capitals.”
- **Every heading in all nine presentations is in capitals again**, on one line.
- **One size for every heading on a given iPhone**: the largest that keeps every heading in the guide on one line. About 17.2 px on iPhones 375 px wide (including an iPhone 11 with Display Zoom), 18.4–18.8 px at 390–402, 19.6 px at 414 and 21.7 px at 440. The widest heading is THE ACCOUNT HOLDER, so it sets the size.
- Everything else from 5.70 stays: the heading’s room is the same on every screen (the line under it never moves), the shorter headings, and “Enter credentials”.
- Built by `scripts/make572.py` from 5.71; designs `scripts/present572/`; Before you sign in and How to sign in changed in place (they size from their room less 10 px, as their Home button is narrower, so the size is the same as in the other seven).
- Checked: the heading check (`scripts/check_headings.py`, every heading on every screen of all nine presentations at 16 iPhone sizes, 944 screens: capitals, the same size in every presentation on a phone, one line except Support and contacts, clear of the line under it and the top-right button, that line fixed; no problems); every screen of the six choosing presentations (544) and of Who can help (896) at 16 sizes, no problems; the bar tap-through (30/30) and Settings (26/26); `check_javascript`. Not yet seen in real Safari.

## Mock-up 5.71 – 13 December 2026: clearer icons (mock-up only; trial and live are 5.63)
From mock-up 5.70. David: “Review all icons so that they are clear.” All 50 icons in the nine presentations were drawn beside the words they go with (the shared design’s 32, Who can help’s 4, Before you sign in’s 14). 44 are standard signs that match their words (padlock, envelope, globe, warning triangle, headset, map pin, key, signal bars…) and are unchanged. Six were not clear:
- **The pause symbol inside the welcome’s words** (“Tap ⏸ to pause”) was invisible in the Professional look (a dark outline over its white bars): now white on the teal-blue circle, like the Pause button.
- **Go at your own pace** (welcome): a pause sign in a rounded box, which read as a battery or a switch → a pause sign in a circle.
- **App** (Help with the App, GM Early Years App Support): a phone, the same as “My mobile number has changed” → four app tiles, the usual sign for an app.
- **Let’s sort it out** (Troubleshooting’s heading ring): crossed tools that read as tweezers → one spanner.
- **Contact someone** (welcome): a person with sound waves, which read as “speaking” → a phone handset.
- **Other formats** (large print, easy read, other languages): a page with a magnifying glass, which read as “search” → the text-size sign (a large and a small A).
- Built by `scripts/make571.py` from 5.70; designs `scripts/present571/` (icons in `choose.html`; the pause symbol’s style in `pro.css`).
- Checked: the new icons in both looks at iPhone 11 size, and close up; the welcome, Troubleshooting and Support screens at 16 iPhone sizes (128 screens, no problems); the bar tap-through (30/30) and Settings (26/26); `check_iphone_sizes` (1584 checks), `check_javascript`, `validate_site` (25/25). Not yet seen in real Safari.

## Mock-up 5.70 – 13 December 2026: every presentation heading 20 px, in sentence case, on one line; Enter credentials (mock-up only; trial and live are 5.63)
From mock-up 5.69. David, with screenshots from his iPhone 11 (How can we help? on two lines, the line under it running through CHOOSE ONE): “Reviewing all titles”, then “Should all titles be a single line or two?” (he chose one line, in sentence case, with shorter headings for the long ones), then “Instead of enter email and password, change that to enter credentials. Check whether it’s referred to anywhere else and update there also.”
- **Every heading in all nine presentations is 20 px, in sentence case, on one line** (it was capitals, sized per presentation from 19 to 27 px). The one exception is “Support and contacts”, which takes two lines on iPhones 375 and 390 px wide.
- **The heading’s room is the same on every screen of a presentation** (as tall as its tallest heading), so the line under it never moves and never runs through the heading again. The choosing screens now start 90 px down on the iPhone 11 (was 96).
- **Shorter headings**, the full names staying in the step lists and progress labels: How to sign in: Activation Link, NHS login, Security code, App code; Before you sign in: Activation Link, Your NHS login.
- **“Enter credentials”** is now the name of How to sign in’s step 3 and Check your NHS login’s step 2 everywhere they are named: the How to sign in presentation, the How to sign in page’s step data and list, the whole-sign-in video, the step page’s title and its picture label. Sentences that say what to type (“your NHS login email address and password”) are unchanged, so “credentials” is explained.
- The heading’s tiny extra letter spacing has gone, and its gap to the Contents button is 8 px (was 14), so “What’s happening?” fits on one line on every iPhone.
- Built by `scripts/make570.py` from 5.69; designs `scripts/present570/choose.html` and `team.html`; Before you sign in and How to sign in changed in place.
- Checked: a new heading check (every heading on every screen of all nine presentations at 16 iPhone sizes, 944 screens: 20 px, sentence case, one line, clear of the line under it and the Contents button, the line in the same place on every screen; no problems); every screen of the six choosing presentations (544) and of Who can help (896) at 16 sizes, no problems; the bar tap-through (30/30) and Settings (26/26); `check_iphone_sizes` (1584 checks), `check_javascript`, `validate_site` (25/25). Not yet seen in real Safari.

## Mock-up 5.69 – 13 December 2026: one bar on every screen of seven presentations (mock-up only; trial and live are 5.63)
From mock-up 5.68. The navigation review (“Moving round the guide: a navigation review”, 13 December 2026) recommended one bar on every screen; David: “Yes, please.”
- **One bar: Back · Pause or Contents · Next** on every screen of the welcome, Troubleshooting, Support and contacts, Help with NHS login, Check your NHS login, GM Early Years App Support and Who can help. The five media symbols have gone. The middle button is **Pause** (then Play) while something plays, and **Contents** on choosing screens.
- **Back always goes back one screen**, and on a presentation’s first screen it goes to the page you came from (the guide’s own Back when there is none). **Next always goes on one screen at once**, even while the points are typing; after the last screen it goes to the guide’s next page. Neither is ever switched off.
- **Moving on by itself stays:** Next fills from the left as a screen counts down (it was the ring on Carry on), and Pause stops it. The Carry on buttons inside the screens have gone; Check your NHS login keeps its Skip button.
- **Contents is at the top right** of each of the seven, in place of Home (64 px wide, so the word fits).
- **Choice cards and answers start on one fixed line**, 96 px down on the iPhone 11 in every presentation, and fade in at once (they were centred and rose in one by one). In Who can help, on iPhones under 600 px tall, the longest team list keeps its own line, at most 2 px lower.
- The welcome’s lesson (“Tap pause to pause, back to go back or next to go on”) now lights the new buttons, and its symbols are the new arrows.
- Before you sign in and How to sign in are unchanged here (mock-up 5.70).
- Built by `scripts/make569.py` from 5.68; designs `scripts/present569/choose.html` and `team.html`; the Professional look is added again from `scripts/present569/pro.css`.
- Checked: a tap-through of the new bar (30 checks: Back, Pause, Next and Contents in all seven, the countdown, Next mid-typing, the first-screen Backs, the fixed line); Settings and the looks (26 checks); the 5.67 tap-through (35 of 41; the six that fail expect the old media controls); every screen of the six choosing presentations at 16 iPhone sizes (544 screens) and of Who can help (896 screens), no problems; `check_iphone_sizes` (1584 checks), `check_javascript` and `validate_site` (25/25). Not yet seen in real Safari.

## Mock-up 5.68 – 13 December 2026: a Settings page with two looks, Dark cinema and Professional (mock-up only; trial and live are 5.63)
From mock-up 5.67. David: “how difficult would it be to have a settings page where we could display different types of skins … load one skin rather than all of them? … This dark cinema skin, I do like it … we also need to use a professional skin and a branded skin … it’d be great to have a settings page anyway. And we’d get there from the contents page.” Then, to a Settings page with Dark cinema and Professional: “Yes please”.
- **Settings page** (outside the numbered pages, like Search), reached from a **gear button** in Contents’ title box, beside Search (Contents has no room for another row on the smaller iPhones). **Look**: “Choose how the step-by-step screens look.” Dark cinema (Dark, with soft coloured light) or Professional (Light, with white cards), each with a small picture of the look and a tick on the chosen one. “Your choice is kept on this iPhone.” Back goes back to where you came from; Done goes to Contents.
- **Professional**: all nine presentations are light, like the guide’s own pages: the guide’s ice background with soft colour, navy text, white cards, the guide’s teal-blue buttons and controls (green Done and amber stay), the guide’s deep pink for the small line under each heading, a white Home button. Pictures, the phone frames and the yellow highlights are unchanged.
- **Dark cinema** is exactly as before, and is what a new visitor sees. The guide’s own pages are the same in both looks.
- **Only the chosen look is used**: the guide marks each presentation as it loads it, and tells any presentation already open when the look is changed, so it changes at once. The background behind the presentations is light in Professional, so nothing flashes dark.
- The Professional styles change colours and shadows only, so every screen fits exactly as in Dark cinema.
- Built by `scripts/make568.py` from 5.67; the Professional styles are `scripts/present568/pro.css`, added to every presentation.
- Checked: a tap-through of Settings and the looks (26 checks: the gear, Back, Done, choosing each look, kept after reloading, all nine presentations loading in Professional, and one already open changing both ways); every element on five presentation screens measured in both looks at two sizes (nothing moves; 34 icons on Before you sign in’s last screen move by themselves, the same in both); the 5.67 tap-through on 5.68 (41 checks); `check_iphone_sizes` (1584 checks including Settings, no problems), `check_javascript` and `validate_site` (25/25); Settings in iPhone Dark Mode. Not yet seen in real Safari.

## Mock-up 5.67 – 13 December 2026: Back · Contents · Next on every choosing screen; Support and contacts heading; App Support email and contact details (mock-up only; trial and live are 5.63)
From mock-up 5.66. David: “Support and contacts … changes to get in touch, choose your way to contact. It should say support and contacts … it needs the back, contents and next buttons … that the previous display had … if you’ve got the back, contents and next buttons, you don’t need the choose again and done … the email GMDP support … link doesn’t [open your email app] … contact details … a note … to update your contact details you’ll need to contact your health visiting team, and then give a button … contact your health visiting team … have a look through the pages and see which ones need transport and which ones don’t.”
- **Choosing screens have Back · Contents · Next** at the bottom (the guide’s own page buttons), in place of the media controls: the cards and answers in How can we help?, Troubleshooting, Support and contacts, Help with NHS login, Check your NHS login (How did it go?), GM Early Years App Support, and Who can help (area, team and the team’s card). On an answer, and on the team’s card, Next says **Done** (green). Choose again / Done and Change team / Done are gone.
- **Watching screens keep the media controls**: title cards of watching parts, the typed points, the picture steps of Check your NHS login, Before you sign in and How to sign in.
- **What the buttons do.** Back: from an answer, its cards; from follow-up cards, the cards before; otherwise the part before; on the first screen, the page you came from (otherwise the page’s own Back). Contents: Contents. Next: the card marked Start here if there is one, otherwise the page’s own Next (Check your NHS login: Help with NHS login). Done: as before.
- **Support and contacts**: the heading is Support and contacts (was Get in touch), with “Choose who to contact” under it. On iPhones up to 414 points wide the heading goes onto two lines (at 21 px) rather than shrinking below 19 px; on the iPhone SE the cards then show their titles only, as App Support’s do.
- **GM Early Years App Support**: “Email GMDP Support” now opens the email app (the guide opens it; inside the presentation the link did nothing). **Contact details incorrect or changed**: “Your details can be updated. To update your contact details, you’ll need to contact your Health Visiting team.” and a **Contact your Health Visiting team** tile (Find their number and address) that opens the Health Visiting team page, in place of the email.
- On short screens the new bar is 52 px tall, as the media controls are, so nothing above it moves.
- All seven presentations are rebuilt from `scripts/present567` (`choose.html`, `team.html`, words files).
- Checked: every screen of the six choosing presentations at 16 iPhone sizes (544 screens, no problems; the check now also looks for anything under the progress row), Who can help at 16 sizes (896 screens, no problems), a tap-through of the new buttons in all seven presentations and the email tile (41 checks), `check_iphone_sizes` (1568 checks, no problems), `check_javascript` and `validate_site` (25/25). The earlier tap-throughs press Choose again / Done, which are gone, so they no longer apply. Not yet seen in real Safari.

## Mock-up 5.66 – 13 December 2026: GMDP Support Team renamed GM Early Years App Support, as a presentation (mock-up only; trial and live are 5.63)
From mock-up 5.65. David: “From the get in touch page, update and rename GMDP support team to GM Early Years App Support. On navigation to the page update with the new design. Update the page with something professional like… Title: GM Early Years App Support. Body: For problems with the GM Early Years App please contact the Greater Manchester Digital Platform (GMDP) Support Team, by select an option below. Selections including: Unable to sign in to an account / Contact details incorrect or changed / Something else?” `preview/mockup-5.66.html`.
- **Renamed GM Early Years App Support**: its card on Get in touch, the page’s own title and its row on the Support and contacts page. Places that name the team itself (“Email the GMDP Support Team”, the guide’s owner) are unchanged.
- **The page is a presentation**: a title card (Support and contacts · App Support · GM Early Years App; the full name is too long for the heading on small iPhones), then: “For problems with the GM Early Years App, contact the **Greater Manchester Digital Platform (GMDP) Support Team**. Choose an option below.” and three cards: **Unable to sign in to an account** · **Contact details incorrect or changed** · **Something else?**
- Each leads to **What to do**: “Email the GMDP Support Team.” and what to tell us (which step failed and any error message / which details are incorrect or have changed / what’s happening and any error message), the page’s own “Please don’t send passwords, security codes or NHS numbers.”, and an **Email GMDP Support** tile (the email app opens with the address and a subject line for that choice). Unable to sign in also has **Problem with NHS login?** (NHS login Support), as the page says GMDP cannot set up or troubleshoot NHS login accounts. Then Choose again and Done (back to Get in touch).
- On the iPhone SE the cards show their titles only, so that everything fits.
- The design is 5.65’s, extended (`scripts/present566/choose.html`): a paragraph above a set of cards (`lead`), a “keep your details safe” line on an answer (`warn`), an email tile (a `mailto:` link with its own icon and words), and a third tightening step for the smallest screens.
- Checked: the question and the three answers at 16 iPhone sizes (64 screens, no problems), Get in touch at 16 sizes (with the other presentations, 128 screens, no problems); a tap-through (17 checks) and the earlier ones (Help with NHS login 24, Check your NHS login 19, Troubleshooting and Support 22 of 23: the one difference is the new name); every page at 16 iPhone sizes (1,568 measurements, no problems); site and script checks. Not yet in real Safari. `scripts/make566.py`.

## Mock-up 5.65 – 13 December 2026: Check your NHS login is a step-by-step presentation with the pictures (mock-up only; trial and live are 5.63)
From mock-up 5.64. David: “Yes please” (to “What should be next: the Check my NHS login details walkthrough, or Help with the App?”; taken as the walkthrough first, which finishes NHS login). `preview/mockup-5.65.html`.
- **Check your NHS login** (the page step-a, opened by Help with NHS login’s “Check my NHS login details”) is now a presentation in the How to sign in style, in place of its eight step pages:
  - **Step 1 Open NHS login** (no picture): “Your App account must have the same **given name, surname and NHS number** as your NHS login.” · “Open **settings.login.nhs.uk** in Safari, on your iPhone or any computer.” · “Sign in with the **same email address and password** you use for the GM Early Years App.” A white tile opens settings.login.nhs.uk.
  - **Steps 2 to 7** (Sign in, Security code, Find the code, Enter the code, Wait a moment, Your details): each step’s **picture of the NHS login screen** on the right (tap it to see it bigger; the presentation pauses while it is open) and its instruction and tip typed on the left, in the same words as its page (the tip with a yellow bar). Step 3 has **Not asked? Step 6**, as its page had.
  - **How did it go?**: My details match → try again, with a tile that opens the How to sign in presentation · Something is different → your Health Visiting team · I couldn’t sign in → the NHS login Help Centre and NHS login Support. Then Choose again and Done (back to Help with NHS login).
- The design is 5.64’s, extended (`scripts/present565/choose.html`): a step can have a picture, a link tile and a skip button. The pictures are the step pages’ own, copied in when it is built. The old step pages are still in the file (so it is larger, 4.1 MB); they can be removed when this goes to the trial, as was done for How to sign in.
- Checked: all 11 screens (7 steps, How did it go?, three answers) and the bigger picture at 16 iPhone sizes (176 screens, no problems; the step picture at least 109 px wide, on the iPhone SE); a tap-through of the walkthrough (19 checks), Help with NHS login (24) and Troubleshooting and Support (23); every page at 16 iPhone sizes (1,568 measurements, no problems); site and script checks. Not yet in real Safari. `scripts/make565.py`.

## Mock-up 5.64 – 13 December 2026: Help with NHS login is a presentation (mock-up only; trial and live are 5.63)
From 5.63. David: “Can you have a look at the troubleshooting pages? Can we turn those into presentations as well? Can we start with NHS login?” `preview/mockup-5.64.html`.
- **Help with NHS login** (the page s4-nhs) is now a presentation in place of its list page and the seven problem pages:
  - **Part 1 NHS login / 3 things to know**: “You use your **NHS login** to sign in to the GM Early Years App.” · “NHS login is **run by the NHS**. Only NHS login Support can see or change it.” · “Most NHS login problems are **quick to fix**. Let’s find yours.”
  - **Part 2 What’s happening? / Choose one**: **I can’t sign in** (then: I’ve forgotten my password · My security code hasn’t come · Something else), **Something has changed** (then: I can’t open my email · My mobile number has changed · My name has changed), **I don’t have an NHS login**, **Check my NHS login details** (the existing check steps, for now).
  - **Part 3 What to do** (its own title card, e.g. “What to do · Forgotten password”): the problem’s own advice, in the same words as its page: a reassuring line (“This is common, and easy to fix.”), the steps, then white tiles to tap: the NHS login help page (opens in Safari), NHS login Support’s contact page, your Health Visiting team. Then **Choose again** (amber) and **Done** (green, back to Troubleshooting).
- Back goes to the cards before; Next on an answer is Done; Next on the cards (none is marked Start here) is Done. Coming back from a page opened here opens it where you were; reaching it any other way starts from the beginning. Home goes to the cover.
- The design is 5.62’s, extended (`scripts/present564/choose.html`): a question can have several sets of cards, and a card can open another set or an answer. When a presentation is closed it goes black, so opening it again never shows the old screen.
- Checked: all 11 screens (Part 1, the three sets of cards, the seven answers) at 16 iPhone sizes (176 screens, no problems; words 17 px or more); a tap-through of every route (24 checks) and of Troubleshooting and Support (23); every page at 16 iPhone sizes (1,568 measurements, no problems); site and script checks. Not yet in real Safari. `scripts/make564.py`.

## Guide 5.63 made live – 13 December 2026
Made live at David's request (“Add 5.62 to the trial and live”): `index.html` = `releases/…v5.63.html` (the trial); `sw.js` CACHE `ey-guide-v5.63`; README. Brings 5.56 to 5.63 live: Start the guide opens a welcome presentation (with how to use the controls) that ends with How can we help?; Troubleshooting and Support and contacts ask what you need; Your Health Visiting team as a presentation with the Your team card; Before you sign in starts at once and ends with Watch again and Carry on (which opens How to sign in); Home instead of the cross; three things on the cover. Checked as for 5.63 below. Not yet checked in real Safari (the screenshots run on the trial after this push).

## 5.63 (trial) – 13 December 2026: mock-up 5.62 put into the trial
David: “Add 5.62 to the trial and live.” `scripts/make563.py` copies mock-up 5.62 (built 5.60 → 5.61 → 5.62) and only sets the version to 5.63 (also inside the Welcome, Troubleshooting, Support and contacts and Your Health Visiting team presentations) and replaces the two mock-up rows in the revision history with one 5.63 row. What it brings (see 5.61 and 5.62): a more positive welcome that ends with How can we help? (Help me sign in, Something went wrong, Contact someone); Troubleshooting and Support and contacts as presentations that ask what you need.
- Checked: every page at 16 iPhone sizes (1,568 measurements, no problems); tap-throughs on the trial (23 + 20 + 25 checks, all pass); site and script checks on the trial and live files.

## Mock-up 5.62 – 13 December 2026: a more positive welcome; Troubleshooting and Support and contacts are presentations (mock-up only; trial is 5.60, live is 5.49)
From mock-up 5.61. David: “Perhaps the beginning needs to be a little more positive … ‘You don’t need to work out what’s wrong’ … assumes that you’ve got something wrong … Maybe it just needs to say the first bit, go at your own pace … And then put the handy tip … The troubleshooting page now needs a makeover like the other presentations … something short … a bit more positive. And also support contacts. We need to do that as a presentation now.” `preview/mockup-5.62.html`.
- **Welcome, Part 1** is three positive points: “This guide will help you **sign in to the GM Early Years App** on your iPhone.” · “We’ll guide you **step by step**, with help whenever you need it.” · “Go **at your own pace**. Tap ⏸ to pause, ‹ to go back or › to go on.” (“You don’t need to work out what’s wrong” and “If anything needs sorting out…” are gone.) Part 2 A handy tip and Part 3 How can we help? are as in 5.61.
- **Troubleshooting is a presentation**: a title card (Troubleshooting · Let’s sort it out · Choose one, in amber), then four cards: **Not sure what’s wrong?** (Start here) “Five quick checks will find it.” → Before you sign in · **Help with NHS login** “Signing in, passwords and security codes.” · **Help with the App** “Your account, Activation Link and installing.” · **Still need help?** “The GMDP Support Team will help you.”
- **Support and contacts is a presentation**: a title card (Support and contacts · Get in touch · Choose who to contact, in blue), then four cards: **Your Health Visiting team** (Start here) “Your App account and your Activation Link.” → Who can help · **NHS login Support** “Setting up or signing in to NHS login.” · **GMDP Support Team** “Help with the App, once NHS login works.” · **Other formats** “Large print, easy read and more.”
- Both wait for a choice; Next goes with the first card; coming back from a page chosen there opens the question again, waiting; Home goes to the cover. On the smallest iPhone the cards lose their small arrow circles so that all four fit.
- All three (welcome, Troubleshooting, Support) are one presentation design with their own words (`scripts/present562/choose.html`, `words-*.json`).
- Checked: every screen of the three presentations at 16 iPhone sizes (128 screens, no problems); tap-throughs of the new paths (23 checks), of How can we help? (20) and the earlier one (25, including the buttons lighting up); every page at 16 iPhone sizes (1,568 measurements, no problems); site and script checks. Not yet in real Safari. `scripts/make562.py`.

## Mock-up 5.61 – 13 December 2026: after the welcome, How can we help? (mock-up only; trial is 5.60, live is 5.49)
From trial 5.60. David: “After the introduction, what do you think about having a page which just says, how can we help? … options … contact details for your health visiting team, help with signing in, troubleshooting, contacts … not … the contents page. It’s more along the lines of, what help do you need?” He agreed to the proposal (“Perfect. Please do.”). `preview/mockup-5.61.html`.
- The welcome is now **Part 1 Welcome**, **Part 2 A handy tip** and **Part 3 How can we help?** “How it works” (the four stages) is gone; the choices do that job now.
- **How can we help? / Choose one**: three cards, each with an icon in a coloured circle, a name and one line:
  - **Help me sign in** (green, marked **Start here**): “We’ll check you’re ready, then show you each step.” → Before you sign in (its presentation starts), then How to sign in.
  - **Something went wrong** (amber): “Tell us what happened and we’ll find out why.” → Troubleshooting (which starts by offering the five checks).
  - **Contact someone** (blue): “Your Health Visiting team and other contacts.” → Support and contacts (your Health Visiting team first).
- The question waits for an answer (nothing moves on by itself; play is greyed). Next (and Next part, even during its title card) goes with Help me sign in; Back goes to the tip; Home goes to the cover.
- The welcome no longer goes on to Who can help by itself; Contact someone leads there.
- Coming back to the welcome from a page chosen here opens it at the question, waiting. The How this guide works page opens it at the question; Contents › Before you start opens it from Part 1.
- Checked: every welcome screen, including the question, at 16 iPhone sizes (96 screens, no problems; the cards’ words 17 px or more); a tap-through of every path from the question (20 checks) and the earlier tap-through (25 checks); Reduce Motion (the cards show at once and it waits); every page at 16 iPhone sizes (1,568 measurements, no problems); site and script checks. Not yet in real Safari. `scripts/make561.py`; presentation `scripts/present561/welcome.html`.

## 5.60 (trial) – 13 December 2026: mock-up 5.59 put into the trial (live stays 5.49)
David: “Add the mock up to the trial.” `scripts/make560.py` copies mock-up 5.59 (built 5.56 → 5.57 → 5.58 → 5.59) and only sets the version to 5.60 (also in the welcome and Who can help presentations’ page titles, which still said 5.58) and replaces the three mock-up rows in the revision history with one 5.60 row. What the trial now has (see 5.57–5.59 below):
- Start the guide leads the way: a welcome presentation (including how to use the controls), then Who can help, then Before you sign in, then How to sign in.
- The cover lists three things; the Your team card has call and address tiles, Change team in amber and Done in green; Next never stops; every presentation has Home instead of the cross.
- Before you sign in ends with Watch again on the left and Carry on on the right, which opens the How to sign in presentation.
- Checked: every page at 16 iPhone sizes (1,568 measurements, no problems); the 25-check tap-through on the trial; site and script checks. The real-Safari screenshots run starts by itself after this push.

## Mock-up 5.59 – 13 December 2026: Before you sign in ends with Watch again on the left and Carry on on the right, which opens the How to sign in presentation (mock-up only; trial stays 5.56, live is 5.49)
From mock-up 5.58. David: “The carry on button doesn’t take you to the sign in presentation. Instead it takes you to the sign in launch page. Can it take you to the sign in presentation instead? Also, the final stage there it says continue, but it’s on the left hand side. It needs to be on the right hand side, and … the restart option button needs to be on the left hand side. It’s just an icon at the moment. It needs to be text that you can understand.” `preview/mockup-5.59.html`.
- Before you sign in’s last screen (“You’re ready to sign in”): **Watch again** (its icon, now with words) is on the left; the green button is on the right and fills the rest of the row.
- The green button now says **Carry on** (it said “Start signing in”), so that both buttons fit side by side, in words, on every iPhone (with “Start signing in” they only fit on the largest). The heading above it says “You’re ready to sign in”.
- It now **opens the How to sign in presentation** (as the How to sign in page’s Begin does: from the start, or where you left off), not the How to sign in page. The presentation shows its six steps for a moment, then starts step 1 by itself. The How to sign in page is underneath, so closing the presentation shows it as before.
- Checked: the last screen at 16 iPhone sizes (Watch again on the left, both labels in full, at least 44 px tall, clear of the controls and of Home: no problems); Carry on opens the How to sign in presentation; every page at 16 iPhone sizes (1,568 measurements, no problems); the 5.58 tap-through (25 checks); site and script checks. Not yet in real Safari. `scripts/make559.py`.

## Mock-up 5.58 – 13 December 2026: three things on the cover; the welcome shows the controls; the Your team card; Next never stops; Home instead of the cross (mock-up only; trial stays 5.56, live is 5.49)
From mock-up 5.57. David: “Cover page should show only how to sign in, troubleshooting, support and contacts … no more than 3 … It shouldn’t be ready to call. It should be your team … if you need to contact your team … If you need to call them, tap the number below … the say you need help signing in … assumes they’ve got a problem … the call bit needs a graphic around it … the number, and then the office hours … another selectable object, which is their address in the same fashion … Open in Maps … clickable … Change team needs to be amber and Done needs to be green … I can’t go next, next, next … the first page needs to explain that the transport keys allow you to do things … the X, exit to where? … Have a look from a UX professional perspective.” `preview/mockup-5.58.html`.
- **Cover**: three things only – How to sign in, Troubleshooting, Support and contacts (Before you sign in is no longer listed).
- **Welcome, Part 1** now ends by teaching the controls: “Go **at your own pace**. Tap ⏸ to pause, ‹ to go back or › to go on.” The symbols are the buttons’ own. As each one is typed, its button at the bottom lights up in yellow with a label (Pause, Back, Next). It replaces “We’ll take you through it one step at a time, at your own pace” (Part 3 still says one step at a time). Carry on is kept.
- **Next never stops.** It used to stop at “Which area are you in?” (greyed until an area was chosen). Now Next on a question skips on to Before you sign in; on the team card it is Done; and Next part at the end of the welcome goes on to Who can help. (Before you sign in already let Next skip to its end.)
- **The team card** is “Your team – How to contact them”: the team’s name; “If you need to call them, tap the number below.”; a white tile with the phone (green circle), the number and the office hours; a matching white tile with the address (blue pin) and **Open in Maps** (the whole tile opens Maps); then **Change team in amber** and **Done in green**. “Say you need help signing in…” and the note under it are gone (on Support and contacts › Find your team, which is for people who need help, the “say” line stays).
  - On the smallest iPhone (SE in Safari) some cards are tightened: the call tile loses its small arrow, the name leaves off “Health Visiting Team”, and on 6 of 23 cards Open in Maps becomes a Maps button beside the address. No card on the Start the guide path loses the line above the number.
- **Home instead of the cross** in every presentation (welcome, Who can help, Before you sign in, How to sign in): a house with the word Home under it, in the cross’s place and nearly its size (so no title moves). It goes to the front of the guide (the cover).
- Checked: every page at 16 iPhone sizes (1,568 measurements, no problems); every Who can help screen at 16 sizes in both pages’ wording (896 screens, no problems); every welcome screen at 16 sizes (96 screens, no problems; words 17–21 px); a tap-through of everything above (25 checks) and the earlier Who can help tap-through (29 of 32; the 3 differences are the changes asked for); Reduce Motion; site and script checks. Not yet in real Safari. `scripts/make558.py`; presentations `scripts/present558/` (welcome.html, team.html, home.css).

## Mock-up 5.57 – 13 December 2026: Start the guide opens a welcome presentation, then Who can help, then Before you sign in (mock-up only; trial stays 5.56, live is 5.49)
From trial 5.56. David: “On selection of Start the guide, a presentation needs to be displayed automatically which encompasses the introduction … a lot more positive … we’re going to lead you step by step … then go to basically how this guide works, and it should end with probably the tip … then from that presentation, selecting next, takes you to who can help … It should end with going to the before you sign in page, which again is a presentation … from Start the guide we’re controlling the narrative.” `preview/mockup-5.57.html`.
- **Start the guide opens the welcome presentation at once** (Introduction and How this guide works are never seen), in the style of Before you sign in: title cards, points typed one by one with time to read, the same controls.
  - **Part 1 – Welcome – You’re in good hands**: This guide will help you **sign in to the GM Early Years App** on your iPhone. · You don’t need to work out what’s wrong. **We’ll do that with you**. · We’ll take you through it **one step at a time**, at your own pace. · If anything needs sorting out, we’ll show you **who can help**.
  - **Part 2 – How it works – 4 stages**: **Before you sign in**: five quick checks, so you’re ready. · **How to sign in**: six short steps, each with a video. · **Troubleshooting**: if something doesn’t work, we’ll find out why. · **Support and contacts**: the right people to contact, if you need them.
  - **Part 3 – A handy tip – Before you start**: If you can, **read this guide on another screen**. · For example, **a family member’s phone**, a computer or a printed copy. · Then sign in on **your own iPhone**, one step at a time. · Only have your iPhone? That’s fine. **Read each step, then do it**.
  - **Let’s begin** goes to **Who can help** (Your Health Visiting team, unchanged), not Contents. Its Done goes to **Before you sign in**, which now **starts its presentation at once** at Part 1’s title card; its page (the list of parts) is never seen. Coming back to it from a help page opened inside it carries on where it was.
  - Closing (✕): from the welcome, back to the cover; from Who can help, back to the welcome’s tip with Let’s begin waiting; from Before you sign in, back to Who can help. Contents still works from the cover, and Contents › Before you start opens the welcome from the beginning (its Next, How this guide works, opens it at Part 2).
  - The “Already tried? Go to Troubleshooting” shortcut from How this guide works is not in the welcome, so the guide leads the way from Start the guide.
  - With Reduce Motion, each part shows all its points at once and waits the same reading time before moving on.
- Checked: every page at 16 iPhone sizes (1,568 measurements, no problems); every welcome screen at 16 sizes from both pages (96 screens, no problems; words 18–21 px); a tap-through of the opening (24 checks) and of Who can help (32 checks); Reduce Motion; site and script checks. Not yet in real Safari. `scripts/make557.py`; presentation `scripts/present557/`.

## 5.56 (trial) – 12 December 2026: Your Health Visiting team as a presentation, from mock-up 5.55 (live is 5.49)
David: “add the mockup to the trial.” Mock-up 5.55 is already a whole copy of the guide, so 5.56 is the same as it, with the version set to 5.56 and the five mock-up rows (5.51–5.55) in the revision history replaced by one 5.56 row. What the trial now has, compared with 5.49:
- **Both Your Health Visiting team pages are a presentation**: reaching either page starts it at once, from the beginning, and the page itself is never seen. Part 1 “Who can help” (4 things to know, typed one by one with time to read each), Part 2 “Your area”, Part 3 “Your team”, then “Ready to call” with the team’s number (tap to call), what to say, the address and Open in Maps. It has Before you sign in’s title cards and controls (previous / next part and step, play / pause). Nothing is remembered between visits.
- **Contents lists Find your team** (after 4 · Support and contacts); Accessibility and About this guide share one row.
- Details of each step: mock-ups 5.51–5.55 below. `scripts/make556.py`.
- Checked: every page at 16 iPhone sizes (1,568 measurements, no problems); every presentation screen inside the guide at 16 sizes in both pages’ wording (896 screens, no problems); a tap-through on the trial (32 checks); site and script checks. Real-Safari pictures of the trial follow from the automatic run.

## Guide 5.49 made live – 12 December 2026
Made live at David's request (“Add the current trial to live”): `index.html` = `releases/…v5.49.html` (the trial until now); `sw.js` CACHE `ey-guide-v5.49`; README. Brings 5.47 and 5.49 live: How to sign in as a presentation (5.47; the six step pages and “Did you get in?” removed, 53 pages) and Your Health Visiting team's dark card that opens the team presentation (5.49). Checked in real Safari on 12 December (iPhone SE, iPhone 11, standard and Pro Max: every page fits).

## Mock-up 5.55 – 12 December 2026: Your Health Visiting team gets the presentation controls, time to read, and says how to call (mock-up only; trial stays 5.49, live is 5.45)
From mock-up 5.54. David: “the [Health Visiting] team should have the transport as well, so that you can do previous, next, back, forward. Also the telephone … graphic doesn’t look like it’s center of the graphic … it doesn’t tell you how to make a call, so maybe it needs to say tap below to make a call … people need time to read … not just the tick up at the bottom … Think about the timing. Think about making it professional.” `preview/mockup-5.55.html`.
- **The transport of Before you sign in** replaces the Back button: where you are (“Part 1 of 3 · Who can help”) with a bar for each part, then **previous part, previous step, play/pause, next step, next part**.
  - Play/pause stops everything that moves: the title cards, the typing, the time to read and Carry on’s ring.
  - In Part 1, previous / next step go point by point; after the last point, next step goes on to Part 2. On the questions, previous step goes back one screen, and next step / next part go forward once an answer has been chosen (they are greyed until then). While a question waits for an answer the play button shows a greyed play sign.
  - Going back to Part 1 shows every point and Carry on, paused; Play (or Carry on) moves on.
- **Time to read**: each point in Part 1 now stays on its own after it is typed, long enough to read (about 0.4 seconds a word, counted from when its typing starts), before the next point starts; the earlier points dim. Carry on then has its 4-second ring.
- **How to call**: point 4 now says “You will then see their number and address. **Tap the number to call**.” (with a phone handset icon). The team’s card says “If you need them, tap the number below” (Before you start) or “Tap the number below to call them” (Support and contacts) just above the number. The small area label above the team’s name makes way for it.
- **The phone in the green circle is now exactly in the middle** (a new, centred handset).
- On the smallest iPhone (SE in Safari), to make room for the transport: Stockport’s note is shortened to “Teams are linked to where you live.”, the team buttons sit 1 px closer, the transport is slightly smaller, and the team cards leave out the address and Open in Maps. On the iPhone 11 in Safari most cards on the Before you start page leave out the note “You do not need to call them now …” (the new “If you need them …” line says the same).
- Checked: every page at 16 iPhone sizes (1,568 measurements, no problems); every presentation screen at 16 sizes in both pages’ wording (896 screens, no problems); a tap-through (32 checks, including pause stopping the typing, play, previous / next step and part, greyed controls on questions, the call line and the phone’s position); Reduce Motion. Not yet in real Safari. `scripts/make555.py`; presentation `scripts/present555/`.

## Mock-up 5.54 – 12 December 2026: Your Health Visiting team begins at once, explains first, then one question at a time (mock-up only; trial stays 5.49, live is 5.45)
From mock-up 5.53. David: “when you navigate to the page … automatically start the presentation. So the presentation is the page … it starts by explaining. Just how the other presentations begin … [Before you sign in] comes up with the part 1 account holder, 4 things to know, then does the fancy animation, and then begins … producing the information … you need to select first the area, then your team, and then it will display your team’s information … one step at a time … it needs to start right at the beginning … I’d rather you went through the process of selecting rather than presetting.” `preview/mockup-5.54.html`.
- **It begins at once, like a part of Before you sign in** (the opening list from 5.53 has gone): **Part 1 – Who can help – 4 things to know**: the title card (cut to black, light sweep, the ring drawing round “1”, the title rising letter by letter, then lifting into the header), then four points typed one by one, each with its icon drawing itself and one highlight:
  1. Your **Health Visiting team** set up your GM Early Years App account.
  2. They can update your account and send you a new **Activation Link**.
  3. Each area has its own teams. First choose **your area, then your team**.
  4. You will then see their **phone number and address**.
  Then **Carry on**, whose ring fills (about 4 seconds, as in Before you sign in) before Part 2 begins by itself.
- **Part 2 – Your area – 3 areas** (blue): title card, then “Which area are you in?”. **Part 3 – Your team** (purple, e.g. “Stockport · 12 teams”): title card, then “Which is your team?” with the area’s note. Then **Ready to call** (green): the team’s card with Change team / Done.
- **It always starts from the beginning** when the page is reached (from Next, Back, Contents, Search or a Support page). **Nothing is remembered**: no preset team, so no Clear button.
- The bottom bar says “Part 1 of 3 · Who can help” and so on, as in Before you sign in. Back goes back one part (Part 1 shows all its points at once and waits); on Part 1 it goes to the page before. A tap while the words are typed, or during a title card, gets there sooner.
- On the smallest screens a card first leaves out the small area label, then the note, then tightens, then the address.
- Checked: every page at 16 iPhone sizes (1,568 measurements, no problems); every presentation screen inside the guide at 16 sizes in both pages’ wording, including Part 1’s points and all 23 team cards (896 screens: nothing cut off, the ✕ never covers anything, buttons at least 44, text at least 16); a tap-through (33 checks); Reduce Motion (no title cards or typing; the Carry on ring stays). Not yet in real Safari. `scripts/make554.py`; presentation `scripts/present554/`.

## Mock-up 5.53 – 12 December 2026: Your Health Visiting team in the same cinematic style as Before you sign in (mock-up only; trial stays 5.49, live is 5.45)
From mock-up 5.52, after David tried it on his iPhone 11: “Please change so the page starts from the first page until it has been set.” “On selection of the page the presentation begins … you will not see the original page.” “The presentation includes an explanation of how it works.” “It needs to include the same cinematic presentation style as the other presentations.” `preview/mockup-5.53.html`.
- **The opening explains how it works**, laid out like Before you sign in’s opening: “Your Health Visiting team”, the big title “Find your team”, the first line, the three rows (1 Your area, 2 Your team, then their number and address) and **Start**. A ring fills round Start (about 5 seconds) and it moves on by itself; Start goes sooner.
- **Each question has its own title card**, as each part of Before you sign in: a cut to black, the light sweep, the ring drawing round its number, the title rising letter by letter (YOUR AREA, YOUR TEAM, then READY TO CALL with a tick), the yellow line (“3 areas”, “Stockport · 12 teams”, “Keep this number handy”), then it lifts into the header. Each part has its own colour (pink, blue, green) and the background light changes with it.
- **The words are typed** with the yellow caret, and the key words in each area’s note are highlighted (“registered GP surgery”, “one phone number”, “where you live”). The answers come in once the question has been typed. A tap gets there sooner.
- The bar at the bottom says where you are, as in Before you sign in (“Question 1 of 2  Your area”), with a bar in each part’s colour.
- **The page underneath is never seen**: it is hidden, and the presentation covers the screen at once (no fade) when the page is reached; it goes once the next page is showing.
- **It starts from the first page until a team is picked in this version**: the team is now kept under its own name on the phone, so a team picked while trying the trial or an earlier mock-up is not used. (That is why 5.52 opened on Adswood.)
- Going back (Back, Change team) goes straight to the screen, without the title card. With Reduce Motion on, there are no title cards or typing, but the 5-second ring stays.
- Checked: every page at 16 iPhone sizes (1,568 measurements, no problems); every presentation screen inside the guide at 16 sizes in both pages’ wording, including the opening and all 23 team cards (896 screens: nothing cut off, the ✕ never covers anything, buttons at least 44, text at least 16); a tap-through (33 checks, including the page being hidden, the cover at once, moving on by itself, title cards, typing and highlights, Back, Clear, Change, side trips, Contents, Search and a reload); Reduce Motion. Not yet in real Safari. `scripts/make553.py`; presentation `scripts/present553/` (new, in the style of `present544`); `check_iphone_sizes.py` now uses the page’s own memory name (`window.__hvtKey`).

## Mock-up 5.52 – 12 December 2026: the Health Visiting team presentation begins by itself; Find your team in Contents (mock-up only; trial stays 5.49, live is 5.45)
From mock-up 5.51 (dark cinema), after David tried it on his iPhone 11: “When accessing the page the presentation should automatically begin” and “The option find your team should be listed in contents.” `preview/mockup-5.52.html`.
- **How it works moves on by itself.** After its rows come in, a green ring fills round Start’s arrow (about 5 seconds, like Carry on in Before you sign in), then “Which area are you in?” comes up. Tapping Start goes sooner. It does this whenever the page is reached without a remembered team, and after Clear; after Back it waits. If you leave the page during the ring, it stops.
- **Contents lists “Find your team”** (“Your Health Visiting team’s number”), in The guide in 4 stages, after 4 · Support and contacts. It opens the Support and contacts version of the page, so the presentation begins straight away. To keep Contents on one screen, **Accessibility and About this guide now share one row** (David’s choice); on one size (iPhone mini / Zoomed in Safari) the gaps between the groups are 3 px smaller.
- Checked: every page at 16 iPhone sizes, with both Health Visiting pages tried for all 23 teams (1,568 measurements, no problems; Contents fits at every size); every presentation screen inside the guide at 16 sizes in both pages’ wording (896 screens, no problems); a tap-through (35 checks, including moving on by itself, waiting after Back, stopping when you leave, Clear, Contents › Find your team and the shared row). Not yet in real Safari. `scripts/make552.py`; presentation `scripts/present552/` (from `present551`).

## Mock-ups 5.50 and 5.51 – 12 December 2026: two ways for Your Health Visiting team to start as soon as you reach it (mock-ups only; trial stays 5.49, live is 5.45)
David: “2 mock-ups, one with the clear frosted glass of the design for the whole site, and one with the dark cinema selection, both of which they actually start once you go to the page … the first screen … needs to be how you use it … I like the idea of having it preset to the team … but you need to be able to clear it.” Both are whole copies of the guide made from 5.49, so the page is reached the normal way (Next from “How it works”, Contents, Search or a Support page). Both pages (Before you start and Support and contacts) work the same way.
- **5.50 – Frosted glass, steps on the page** (`preview/mockup-5.50.html`). The page keeps its title box and bottom buttons; the steps happen in between, in the site’s own light design (and its Dark Mode), with the same movement as the presentations (each step slides in, the question’s words rise, the answers arrive one by one):
  1. **How it works:** 1 Your area, 2 Your team, then their number and address, and a **Find your team** button.
  2. **Which area are you in?**  3. **Which is your team?** with the area’s note (two columns when needed; their team is marked “Your team”).
  4. **The team’s card:** the name, a tap-to-call number with its hours, what to say, the address and Open in Maps, with **Change** and **Clear** at the top. Clear forgets the team and goes back to How it works.
  - While answering, the page’s **Back** button goes back one question; on How it works it goes to the page before as usual. The hint above the buttons follows the step (“Tap your area”, “Tap your team” …).
  - Once a team is chosen, both pages open on its card (also after Safari reloads). The first page keeps its note “You do not need to call them now …”; the Support page leaves it out.
  - On small screens each step tightens slightly, then leaves out its least important lines, so nothing ever scrolls.
- **5.51 – Dark cinema, straight into the presentation** (`preview/mockup-5.51.html`). Reaching either page opens the presentation full screen straight away (it fades in):
  - **The first time:** the title (“Find your team”), then **How it works** (the same three rows, joined by a line, and a **Start** button). Then the two questions and the team’s card.
  - **Once chosen:** it opens straight on the team’s card. The card shows the area’s name and a **Clear** button (forgets the team, back to How it works); the ↺ button in the bottom bar has gone. Change team / Done stay as before.
  - **Done** carries on with the guide (the page’s Next, or back to where you were after a side trip from a Support page). **✕**, Escape, and **Back** on the first screen go back to the page before (or back to where you were after a side trip).
  - On the Support page the card leaves out the note and its line under the title says “Call them for help”. On the smallest screens a card first drops the note, then tightens (Clear moves beside the name), then the address.
  - The page underneath is 5.49’s, for Search and in case the presentation cannot open.
- Checked (both): every page at 16 iPhone sizes, with both pages tried for all 23 teams (1,568 measurements each, no problems). 5.50: every step on both pages at 16 sizes plus Dark Mode, all 23 team cards (1,008 states: nothing scrolls, the title box and bottom buttons never move, buttons at least 44, no overlaps); a tap-through (18 checks). 5.51: every screen inside the guide at 16 sizes in both pages’ wording, all 23 team cards (896 screens: nothing cut off, the ✕ never covers anything); a tap-through (28 checks: opens by itself, Back/✕/Escape, Done, side trips, Clear, Change, a reload, Search, the other two presentations). Not yet in real Safari. `scripts/make550.py`, `scripts/make551.py`; 5.51’s presentation is `scripts/present551/` (from `present548`).

## 5.49 (trial) – 12 December 2026: Your Health Visiting team in the new style (live is 5.45)
David: “getting the health visiting team pages sorted … take the time you need to do a good job. Make it look professional and polished.” (5.48 is the mock-up, so the trial goes from 5.47 to 5.49.)
- **Both “Your Health Visiting team” pages** (in Before you start, and in Support and contacts) keep their title box and bottom buttons. The two drop-downs, the 23 contact cards and the small maps are replaced by **one dark card**, in the same style as Before you sign in:
  - **Before a team is chosen:** 1 Your area (Bury, Rochdale or Stockport), 2 Your team, then their number and address, and a **Find your team** button. It opens the presentation from mock-up 5.48 full screen (title, “Which area are you in?”, “Which is your team?”, then the team’s card; Done or ✕ closes it).
  - **After:** “Your team”, the team’s name, a **tap-to-call number** with its hours, “Say you need help signing in to the GM Early Years App.”, the address and **Open in Maps**, and **Change** (opens the presentation at the team list, with their team marked).
  - The team is remembered on the phone, so both pages show it, and it is still there after Safari reloads. Start again (in the presentation) forgets it.
- The first page keeps its note “You do not need to call them now …”. On the Support page the presentation leaves that note out and its line under the title says “Call them for help”. The hint above the buttons changes too (“Tap Find your team”, then “Tap Next when you are ready” / “Tap the number to call”).
- On small screens the card tidies itself so nothing scrolls: first the opening line goes, then the address (Open in Maps stays), then “Say you need help…”, then the note.
- Search still finds every team name on both pages (a hidden line lists them).
- Inside the guide the presentation fits beside the ✕: its line under the title is shorter (“Question 2 of 2”) and its letter spacing tightens when needed.
- Checked: every page at 16 iPhone sizes, with both pages tried for all 23 teams (1,568 measurements, no problems; the 128 old drop-down warnings are gone with the drop-downs); the presentation inside the guide at 16 sizes, every screen and all 23 team cards (432 screens, nothing cut off, the ✕ never covers anything); a tap-through inside the guide (18 checks, including Change, Start again, a reload, Search and the other two presentations); Dark Mode. `scripts/make549.py`; `check_iphone_sizes.py` now tries all 23 teams on both pages.

## Mock-up 5.48 – 12 December 2026: Your Health Visiting team as a presentation (mock-up only; trial stays 5.47, live is 5.45)
David: “replace the health visitor page so it looks the presentation like the videos … it comes up with the same kind of style and asks questions in the same kind of way.” `preview/mockup-5.48.html`.
- **A short title** (“Find your team”, about 2 seconds), then **“Which area are you in?”** (Bury, Rochdale, Stockport), then **“Which is your team?”** with the area’s own note (Bury: linked to your GP surgery; Rochdale: one shared number; Stockport: where you live).
- **The team’s card stays on screen**: the full team name, a big tap-to-call number with its hours, “Say you need help signing in to the GM Early Years App.”, the address with **Open in Maps**, and “You do not need to call them now. Keep their number handy in case the checks find a problem.” (dropped only where it does not fit, card by card). The line under the title says “Keep this number handy”.
- **Change team / Done** are the same back-or-forward pair as Change answer / Carry on. The bar at the bottom has Back, where you are (3 bars) and Start again.
- **It remembers the team on the phone**: next time it opens straight on their card; in the team list their team is marked “Your team”. Start again forgets it.
- Team lists go into two columns when one column does not fit (Stockport’s 12 teams always; Bury on the smallest screens). The embedded map from the page is not in the mock-up; Open in Maps opens Apple Maps.
- The 23 teams’ names, numbers, hours, addresses and map links are the guide’s own, copied from page hv of 5.47 (`scripts/present548/teams.json`).
- Checked: every screen at 16 iPhone sizes, including all 23 team cards (432 screens: nothing cut off or running into the heading, buttons at least 44, text at least 16); a real-time tap-through (15 checks). Not yet in real Safari. `scripts/make548.py`; presentation `scripts/present548/`.

## 5.47 (trial) – 12 December 2026: How to sign in becomes the presentation (live is 5.45)
David: “add the mock-up 5.46 to the trial”, after my suggestion that How to sign in would open the presentation and the six step pages and “Did you get in?” would be removed.
- **How to sign in (page 7) keeps exactly the same layout.** “Then, go step by step” and **Begin** now open the How to sign in presentation (mock-up 5.46) full screen, inside the guide, like Before you sign in. It has a close button (✕) at the top right.
- **Coming back**, the row says **“Carry on step by step – Step 4 of 6: Enter the security code”** (or “See your results – You’re signed in”). It remembers this on the phone, so it still knows after Safari reloads the page, for example after doing a step in Messages. Opening it again shows **Welcome back** with Carry on and Start again.
- The presentation’s help links (for example “I’ve forgotten my password”) close it and open the guide’s own page; the guide’s Back button returns to How to sign in. **Finish** closes it, back on How to sign in.
- **The whole sign-in film is unchanged**; its “Go step by step” button now opens the presentation.
- **Removed:** the six step pages (Steps 1 to 6) and “Did you get in?” (the presentation’s step 6 question asks it). Troubleshooting’s Back now goes to How to sign in. 60 pages → 53; page numbers redone.
- The videos come from the same `clips/` folder as before (worked out from the guide’s address, so it works on the trial and when live).
- Inside the guide on the smallest iPhone SE, the opening, Welcome back and results screens use slightly tighter row spacing so the buttons stay on screen.
- Checked: all pages at 16 iPhone sizes (only the 128 known team-name warnings on the two Health Visiting team pages); the presentation inside the guide at 16 sizes, every moment and reply (736 screens, nothing cut off or overlapping, the close button never covers anything); a tap-through inside the guide (23 checks: both buttons open it, the video plays, close pauses it, the row updates and survives a reload, Welcome back, help link and Back, Finish, Troubleshooting Back, the whole film’s Go step by step, Before you sign in still works, video address when live). `scripts/make547.py`; the presentation is `scripts/present546/`.

## Guide 5.45 made live – 12 December 2026
Made live at David's request (“push the trial to live”): `index.html` = `releases/…v5.45.html` (same file as the trial); `sw.js` CACHE `ey-guide-v5.45`; README. Brings 5.04–5.45 live: the guide in 4 stages, with **Before you sign in** (the five checks as a full-screen presentation, 5.44) before How to sign in, and the cover list starting with Before you sign in (5.45). Checked in real Safari on 12 December (iPhone SE, iPhone 11, standard and Pro Max: every changed page fits).

## Mock-up 5.46 – 12 December 2026: How to sign in as a presentation (mock-up only)
David: “update the sign in section using the same video design as the Before you sign in section.”
- **How to sign in, in the same cinematic design as Before you sign in**: `preview/mockup-5.46.html`. The six steps and their videos are the guide’s own (`clips/g-sign2-1` to `-6`), with the same words and timings.
- **Opening**: “How to sign in. Six short videos. After each one, do the same on your phone.” and the six steps; Start.
- **Each step**: its title (Step N of 6, with its part: Get started, NHS login or GM Early Years App), then the step’s **video in a phone frame on the right, with the tasks on the left**. Each task is typed in as the video reaches it, its number turns yellow, and the words to look for on the screen are highlighted (for example “Continue to NHS login”). When the video moves on, the task gets a green tick, fades a little and its highlight wipes away. Tips (“Or choose your own cookies.”, “Shared phone? Tap Not now.”) appear under their task.
  - The video is the clock: if it stops to load, the tasks wait for it. Pause stops both; a big play button appears on the video, and tapping it carries on.
  - On the smallest screen (iPhone SE in Safari) there is not room for four tasks and a video you can see, so there the tasks are shown one at a time under a row of numbered circles, and the video stays full height.
- **Your turn**: “Do it on your phone”, then one question per step (for example “Is it asking for a security code?”): **Yes** → Good, and it carries on by itself (green ring) / **No** → “What happened?” with the two most likely help pages (for example “I’ve forgotten my password”, “It won’t let me sign in”), Change answer and Carry on / **Watch it again** → the video plays again.
- **Between steps**, the list of steps with ticks and NEXT; **at the end**, the results: “You’re signed in” (Finish), or Get help next to any step that did not work.
- **It remembers where you got to** (on that phone, in that browser). Coming back after doing a step on your phone, it opens with “Welcome back. You got to Step 3: Enter email and password.”, with **Carry on** and **Start again**.
- Checked: all 16 iPhone sizes, every moment, reply and results screen (736 screens, nothing cut off or overlapping, text at least 17 points, buttons at least 44); tapped through in real time (the video plays and the tasks follow it; pause and play; Watch it again; No with its help links, Change answer, Yes and carrying on by itself; reload → Welcome back → Carry on; Start again). Not yet in real Safari. `scripts/make546.py`; presentation `scripts/present546/`.

## 5.45 (trial) – 12 December 2026: cover
David: “Yes please” to adding “Before you sign in” to the cover’s list.
- The cover now lists the four stages: **Before you sign in**, How to sign in, Troubleshooting, Support and contacts (same icon as the Before you sign in title box).
- To keep everything on the card, the gap above the list is 4 points (was 6) and above “For families in” 2 points (was 6). On the smallest screens (iPhone SE in Safari) the four lines are 26 points apart (were 30) with slightly smaller icons; text stays 17 points. The photo and the top of the cover are unchanged.
- Checked at all 16 iPhone sizes: the cover fits with nothing hidden and nothing that scrolls; every other page as 5.44 (only the 128 known team-finder warnings). `scripts/make545.py`.

## 5.44 (trial) – 12 December 2026: Before you sign in
David: “5.42 is great. Let’s go with your improvement” … then “Yes please” to: put 5.43 into the trial as its own “Before you sign in” section, placed before Signing in, and take the Sign-in check pages out of Troubleshooting.
- **New page “Before you sign in” (Stage 1)**, between “Find your Health Visiting team” and “How to sign in”. A dark card lists the five checks (The account holder, Your own NHS login, Matching details, Your Activation Link, What you’ll need); tapping it opens the presentation from mock-up 5.43 full screen, inside the guide.
  - The presentation has a **Close** button (×, top right). Its Get help links and **Start signing in** open the guide’s own pages; Back on those pages comes back to “Before you sign in”.
  - Coming back to the page, the card says **Carry on** (Part 3 of 5 · Matching details) or **See your results** (You’re ready to sign in), with **Start again**.
  - The presentation is kept inside the guide file (no extra download, works offline); it opens in a sealed frame so its styles cannot clash with the guide’s.
- **The 8 Sign-in check pages are removed** (Sign-in check, its 6 questions and the results). Troubleshooting’s first row now opens “Before you sign in” (“Not sure what is wrong? Do the 5 checks”). “No Activation Link (2)” now says “Go back to Before you sign in”.
- **Four stages**: 1 Before you sign in, 2 How to sign in, 3 Troubleshooting, 4 Support and contacts – in every title box, on “How this guide works” (the four stages now share one card, numbered like Contents, so the page still fits) and on Contents (rows slightly closer on screens up to 880 points high; on the iPhone SE the small group headings and descriptions are hidden so it fits). The cover is unchanged for now.
- Page numbers redone: 59 pages (was 66). “Find your Health Visiting team”: “in case the checks find a problem”.
- Checked: site checks pass (the checker now accepts “Before you sign in” instead of the Sign-in check pages, 55 or more pages); JavaScript; all 16 iPhone sizes for every guide page (only the 128 known Health Visiting team-finder warnings, as before); the presentation inside the guide at all 16 sizes, every scene and reply and all three results screens (896 screens; the Close button never covers anything); tapped through Start, Close, Carry on, a Get help link and Back, Start signing in and Back, See your results, Start again; light and Dark Mode. `scripts/make544.py`; presentation `scripts/present544/`. The old Sign-in check tests (`scripts/tests/*_flows.py`) apply to 5.43 and earlier only.

## Presentation mock-up 5.43 – 12 December 2026 (mock-up only; trial stays 5.29, live is 5.03)
David: “5.42 is great. Let’s go with your improvement … When a question is answered, other than suggesting a way to help, two answers are always provided: Change answer, Carry on. Both need arrow icons to enforce that the user has a clear choice? Perhaps the arrow icons could be more prominent, and maybe have more impact?”
- 5.42 with clearer choices after an answer. The words are the same as 5.42.
- **The reply card now holds the message and any way to get help** (for example “Someone else signing in”, “Open NHS login”). **The two choices sit under the card, side by side**, as a clear back-or-forward choice:
  - **Change answer**: a bold ← arrow in a white round badge on its left.
  - **Carry on**: a bold → arrow in a dark round badge on its right; the arrow nudges forward every couple of seconds.
  - They slide in from their own side (Change answer from the left, Carry on from the right) and the badges pop in.
- **Try again** (after a wrong answer to the partner question) has the same ← badge and uses the full width when it is the only choice; a lone **Carry on** (after a right answer) also uses the full width.
- **Countdown:** after a right answer, a green ring fills around the Carry on arrow while the presentation counts down to carrying on by itself. Fixed: in 5.42 the green bar under Carry on also filled on amber replies, which never carry on by themselves.
- Change answer takes the width it needs and Carry on fills the rest, so the two stay side by side on every iPhone (on the smallest they would otherwise not fit). Buttons are 56 points high (50 on screens under 600 points high).
- Checked in Chromium at all 16 sizes, every scene, every reply and all three results screens (896 screens): nothing cut off, text at least 17 points, buttons at least 44 points. Tapped through: Change answer goes back to the choices with the answer crossed out; Carry on moves on; answers still feed the results. `scripts/make543.py`; design `scripts/present543/template.html`, words `scripts/present543/words-5.43.js` (= 5.42).

## Presentation mock-ups 5.41 and 5.42 – 11 December 2026 (mock-ups only; trial stays 5.29, live is 5.03)
David: “please review the remaining sections of the sign-in check, and then can you create 2 mock-ups in the style that you did above … I think we're going to use that instead of the sign-in section completely … then let's try and discuss how we can merge that with the full thing of signing in.”
- **The whole Sign-in check as one presentation, in five parts:** 1 your app account, 2 your NHS login, 3 your details, 4 your Activation Link, 5 what you’ll need. The same design as 5.39/5.40, with two new moving examples:
  - **Your details:** the NHS login and App details appear one above the other; each matching row lights up and gets a green tick, then “Same details: you can sign in”. Then the App’s mobile number changes, the rows turn amber with a cross, the = becomes ≠, and “Different details …”.
  - **Your Activation Link:** the text arrives as in Messages (typing dots, then the message from GMCA); the link is marked in yellow, with “This is your Activation Link”.
- **Results at the end** (replaces the Sign-in check results page): the list of parts comes back with a green tick, an amber “!” with **Get help** (opens the guide’s own help page for that answer), or **Answer** for a part that was skipped (goes back to its question). The heading says “You are ready to sign in” (with **Start signing in**, which opens How to sign in), “Some things to sort out first” or “Not quite finished”. Wrong answers to the “understanding” question in part 1 are not counted as problems.
- Between parts, the list shows each part’s result as you go, with “Next” on the next part. The bar at the bottom has one piece per part and says “Part 3 of 5 · Your details”.
- **5.41 uses the guide’s own words** (parts 1 and 2: David’s words, as in 5.39); part 5 uses the film’s “You’ll need” card, with a new question “Have you got everything?”.
- **5.42 rewrites them** (parts 1 and 2 as in 5.40): “Matching details” (your details are in two places; name, NHS number, mobile and email must match exactly; “I’m not sure” gives three steps to check them); “Your Activation Link” (sent by text, to the mobile number on your App account; “Look for this text in Messages”; if missing: your team can send a new link, don’t set up a new App account); “What you’ll need” (3 things to have ready).
- On the smallest iPhones the lists and results are a little tighter; the examples shrink to fit.
- Checked in Chromium at all 16 sizes, every scene, every reply and all three results screens (848 screens in 5.41, 896 in 5.42): nothing cut off or off screen, text at least 17 points, buttons at least 44 points. Tapped through 5.42: answers feed the results, Get help links, Answer goes back to the question, Watch again clears the answers. `scripts/make541.py`; design `scripts/present541/template.html`, words `scripts/present541/words-5.41.js`, `words-5.42.js`.

## Presentation mock-ups 5.39 and 5.40 – 11 December 2026 (mock-ups only; trial stays 5.29, live is 5.03)
David: “I still haven't decided on which design … agree on the information we are trying to get across … This is almost a professional PowerPoint presentation. Let's work on the first 2 sections … display the main heading … a sub heading … show the important points by typing the text … If icons would help, display them … ask questions to confirm that the information is understood … clear the information Cinematically! … Think engaging, think professional graphic design, and think Cinematic!” Then: “Create a version that is not my exact words, make it better!”
- **A standalone, full-screen presentation** of the first two parts of “Before you start”, so the words and the way they are shown can be agreed before choosing where it goes in the guide. Both versions have the same design; only the words differ.
- **Running order:** an opening screen listing the parts with a Start button → for each part: the part number draws in a ring, the heading rises letter by letter, the sub heading fades in, then they move up into a title bar → each point gets a drawn icon and is typed in, with a caret, then its key words are marked in yellow; earlier points step back, and all four come back together at the end → **Quick check**: the points lift away and their icons fly into a row, the questions come in word by word, with big answer buttons → the part clears cinematically (the heading’s letters scatter, a light sweeps across) and the opening list comes back with the part ticked and “Next” on the next part → fade to black → part 2. At the end both parts are ticked, with Watch again.
- **Answers:** a right answer turns green with a tick, says why, and carries on by itself after a few seconds (or tap Carry on). Other answers get a calm amber reply with what to do and a link to the guide’s own help page (Someone else signing in, No NHS login yet, Cannot sign in, Find your Health Visiting team), plus Change answer and Carry on. “I’ll check …” opens three short steps with Open NHS login, then It worked / I can’t sign in.
- **Buttons:** previous part, previous point, play/pause, next point, next part; a bar shows how far through each part you are. Keyboard: space and the arrow keys.
- **5.39 uses David’s words exactly** (“NHs Login” written “NHS login”; the wrong answers and replies are new).
- **5.40 rewrites them:** headings “The account holder” and “Your own NHS login”, sub heading “4 things to know”; shorter sentences; says why (“The App shows private health information, so only the account holder can sign in”); “main carer” instead of “primary carer”; a real-life question (“A partner wants to sign in to the App on their own phone. Can they?”); “Are you the account holder?” instead of “Will you sign in to the App yourself?”; “Have you checked that it works?” with “I’ll check it now”.
- Text sizes fit each phone (points 19–24 points, answers 17–22), the same in both parts; buttons at least 44 points.
- The yellow marks sweep in behind the words; the words turn dark only once the mark is complete, so no letter disappears mid-sweep.
- Checked in Chromium at all 16 sizes: every scene and every reply (28 states in 5.39, 29 in 5.40, 912 checks): nothing cut off or off screen, heading on one line, text at least 17 points. Tapped through with the real clock: Start, pause, every button, wrong answer then Try again, auto carry on, Change answer, the check steps, Watch again. `scripts/make539.py`, `scripts/make540.py`; design in `scripts/present539/template.html`, words in `scripts/present539/words-5.39.js` and `words-5.40.js`.

## Mock-ups 5.36, 5.37 and 5.38 – 11 December 2026 (mock-ups only; trial stays 5.29, live is 5.03)
David: “quite like the last one, one at a time … all of those options, they need to be selectable … using the back buttons … add fast forward and rewind … backwards, fast backwards, play key, fast forward, play next … a full screen option … a window for number 1 on its own … the bit below it could even be smaller … it doesn't look like you select it … when you hit the play key … the actual window didn't change at all … title box … back and begin buttons … the video would then show over that … in the frosted glass colour … when it gets to … open your activation link … it then goes into the iPhone video … cinema screen … cinematically fade to black … You just need the transport bar … Add to the other two models.”
- **5.36** one at a time (from 5.35), **5.37** frosted glass (from 5.33), **5.38** cinema (from 5.34). The same changes in all three:
- **How to sign in:** window 1, “Watch the whole sign-in”, on its own: its number, title and length at the top, the picture below. Window 2, “Then, go step by step”, is smaller, with a round arrow button so it looks like something to tap. The sentence above them is gone.
- **Play stays on the page:** “Before you start” plays in the space between the title box and Back/Begin, which stay where they are. It is in the screens’ own style: frosted glass in 5.36 and 5.37, dark in 5.38. Its top row has Full screen and Close.
- **Into full screen:** at step 1 (Open your Activation Link) the whole page fades to black and full screen fades in. In full screen, every change between a step’s card and the iPhone video dips to black and back; the bar and buttons stay.
- **Buttons:** Previous, back 10 seconds, Play/Pause, forward 10 seconds, Next (5 seconds in a single step’s video). In “Before you start”, Previous and Next go point by point.
- On the smallest windows (mostly the iPhone SE), the page player leaves out the time, frosted glass and cinema show one line at a time, and “Your details” goes into two columns.
- Checked in Chromium at all 16 sizes: 864 screens on the page and in full screen, nothing cut off, over the bar or under the title, buttons at least 44 points and not overlapping; every page fits (the only notes are the Health Visiting finder’s long place names, as before). `scripts/make536.py`.

## Mock-ups 5.33, 5.34 and 5.35 – 11 December 2026 (mock-ups only, from 5.32; trial stays 5.29, live is 5.03)
David: “the bits that include the information about what they need to do, it doesn't need to do it in the iPhone window. It just needs to present the information really clearly as part of the video … Can you do 3 versions? One in the style of the frosted glass, one in the style of the cinema view, and another one … clear, professional, fresh, and easy to follow.”
- **In full screen, “Before you start” and each step’s card are no longer inside the iPhone frame.** While the film is on them, the frame is hidden and the information is drawn across the screen as real text, in time with the film. The film still keeps the time, so the bar, Previous/Next, Pause and the end screen work as before. The amber line is hidden then (screen readers still read it).
- “Before you start” is now six short screens (“Before you start · 2 of 6”): Who can sign in · Only you can sign in · Your NHS login · Your details · Your Activation Link · You’ll need. Each line appears in turn; the one being read is marked.
- **5.33 Frosted glass:** a light glass panel with white cards, like How to sign in; the line being read has the yellow box.
- **5.34 Cinema:** straight onto the dark cinema, like the “Now do it on your phone” end screen; earlier lines dim and the line being read has an amber bar. Step cards have a glowing number like the end screen’s tick.
- **5.35 One at a time:** a fresh light panel showing one big icon and one sentence in large type (23 points), with dots for how many there are; each screen opens with its title.
- Checked in Chromium: all 12 screens in all three versions at all 16 sizes (576 checks): nothing cut off, nothing over the bar or under the title. Text is 17 points or more, except “Your details” on the iPhone SE (16 points). `scripts/make533.py` (from 5.32).

## Mock-up 5.32 – 11 December 2026 (mock-up only, from 5.30; trial stays 5.29, live is 5.03)
David: “5.30 is fantastic. It's the direction we need to go in … Health visiting teams typically set up an account … for the child's mother or the primary carer. We call this person the account holder … users need to authenticate their identity using an NHS login … your partner or another family member will not be able to access your account” (in the video's opening card), and “we need to get over the information that's in the sign-in check section … then go through the steps … more text within the video that can be read, and then the actions performed.”
- **The whole sign-in film now starts with “Before you start” (1 min 3 s)**, the Sign-in check in four cards, each line appearing in turn with the film's yellow box and read out in the amber line in full screen:
  - *Who can sign in*: Health Visiting teams usually set up the App for the child’s mother or primary carer; we call this person the account holder; the App holds private information about your child’s health, so the account holder signs in with their own NHS login; your partner or another family member can’t sign in to your account.
  - *Your NHS login*: your own, not a partner’s or relative’s; it must work on its own first; you sign in with email, password and a security code.
  - *Your details*: the NHS login and App details side by side (name, NHS number, mobile, email), the same in both; if different, ask your Health Visiting team.
  - *Your Activation Link*: texted by your Health Visiting team to the mobile number on your App account (with a picture of the text).
  - *You’ll need*: as in 5.30, now “Your own NHS login email and password”.
- **Each step starts with a 4-second card to read**: the step number in its part colour, “Step 1 of 6 · Get started”, the step’s name and one line on what you’ll do. Then the actions, as before. The film is now 3 min 11 s (`clips/g-sign2-all-v2.mp4`).
- **Full screen:** the bar starts with a grey-blue “Before you start” part, then the 6 steps; the title above the video follows each card (Who can sign in, Your NHS login …); Next from “Before you start” goes to step 1. How to sign in shows “Play · 3 min 11 s”.
- Checked in Chromium: every page fits at all 16 sizes (the only notes are the long place names in the Health Visiting finder’s list, as before); all 67 amber lines and titles fit in two lines at every size; full screen stays on screen; the parts and titles change at the right times. `scripts/make532.py` (from 5.30), cards in `scripts/intro/`.

## Mock-ups 5.30 and 5.31 – 10 December 2026 (mock-ups only; trial stays 5.29, live is 5.03)
David: “The text needs to be on the left-hand side and the video on the right … the play button and the time below the video … the full screen beside the play transport key … the video as close to the text as it can be … the shared phone bit … none of our business … How to sign in needs to be as simple as possible … the 6 short steps, it's just too much information … watch the whole sign in … needs to be the big focus … maybe the you will need text needs to be part of the video … What do you think?”
- **Step pages (both):** every task on the left, numbered 1, 2, 3 going down; the video on the right, as big as the screen allows and 10 points from the words (iPhone 11 Safari: 197 × 426 points; 5.29: 179 × 388). Under the video, one row: Play, the time and a round Full screen button. On narrow iPhones (SE, and 375-point-wide screens) the row shows just the time so far.
- **“Shared phone? Tap Not now.” is gone**, from the page, full screen and the no-script list. The cookies tip on step 2 (“Or choose your own cookies.”) is still there.
- **How to sign in (both):** the “6 short steps, in 3 parts” box is gone. The page is two numbered cards: **1 Watch the whole sign-in**, a big card (about half the screen) with three screens from the film, a big Play button and the length; **2 Then, go step by step**, which says what happens next and goes to step 1.
- **5.30, “You’ll need” in the film:** a new 7-second card at the start of the whole sign-in film (now 1 min 51 s). It shows the three things one at a time, each in the yellow box the film uses, and the amber line in full screen reads each one. The step bar stays empty until step 1; Previous from the start of step 1 goes back to the card. The page starts with one sentence: “First, watch the whole sign-in. Then we’ll go through it with you, one step at a time.” New files: `clips/g-sign2-all-intro.mp4`, `clips/g-sign2-all-intro.jpg` (how they were made: `scripts/intro/README.txt`).
- **5.31, “You’ll need” on the page:** three small tiles at the top of How to sign in; the film is as before (1 min 44 s).
- Checked in Chromium: every page fits at all 16 sizes in both mock-ups (the only notes are the long place names in the Health Visiting finder’s list, as before). Step pages at all 16 sizes: every task, the end and full screen, no words cut off, buttons at least 44 points, the time never touches Full screen, the video never changes size. `scripts/make530.py` (from 5.29).

## 5.29 – 10 December 2026 (trial; live is 5.03)
David: “Implement 27 in the trial.”
- The trial now has the step pages from mock-up 5.27, exactly as they were: the video on the left with Play and the time just above it, and every task on the right, numbered 1, 2, 3 going down, with all its words and any tip. The Full screen button stays in the right-hand corner just below the title box, off the video.
- Everything else is as in 5.26, including the How to sign in changes (bigger icons, the “You will need” list in 17 points, the Full screen badge on the video picture).
- Revision history: rows added for 5.29 and for 5.26, the trial before it.
- Checked: the page is identical to mock-up 5.27 apart from the version number and those two rows. Every page fits at all 16 sizes (the only notes are the long place names in the Health Visiting finder’s list, as before). On the step pages, Dark Mode at all 16 sizes: every task, the end and full screen pass; light mode passed as mock-up 5.27. `scripts/make529.py` (from 5.27).

## 5.26 – 10 December 2026 (trial; live is 5.03)
David: “Please add the mock-up to the trial … the maximize [button] below the title box in the right hand corner instead … [so it is not] talking about the video … the numbers and the ticks … and the information box is just taking up too much room … those pages should have each of the steps and then a small video to the right … it doesn't display the information … a maximize button in the main page where it does all of them … a comprehensive review … make it even more professional … some of the icons are a little on the small side.”
- **Step pages (sign in steps 1–6, install steps 1–4): checklist and video.** Every task is listed on the left, numbered 1, 2, 3 going down, with all its words and any tip (for example “Shared phone? Tap Not now.”). A small video sits on the right with Play and the time under it. The task playing now is highlighted with a pink ring; finished tasks get a blue tick and the line between them fills as the video plays. Tap any task to watch it.
- **Full screen** is now a labelled button in the right-hand corner just below the title box, off the video, so it cannot be mistaken for part of the iPhone in the recording. It opens the dark cinema from 5.24 for that step, as in 5.25.
- **At the end** the video shows a green tick and “Now do it on your phone”, and the hint above Back and Next says “Now do it on your phone, then tap Next”.
- **How to sign in:** bigger icons (rows 34 points, list 29–32, smaller on small iPhones), the “You will need” list in 17 points (16 on mid-size, 15 on the iPhone SE), and a Full screen badge on the little picture of the video, whose line now reads “Play · 1 min 44 s · full screen”.
- The video on iPhone 11 Safari is 171 × 370 points (5.25: 153 × 330), even with all the words on screen.
- Review document: “Sign-in section review (version 5.26)”, from a graphic design, user interface and user experience point of view.
- Checked in Chromium at all 16 sizes, light and Dark Mode, on every task of every step page, at the end and in full screen: nothing cut off or under the buttons, every button at least 44 points, the video never changes size. `scripts/make526.py` (from 5.25), layout a.

## Mock-ups 5.27 and 5.28 – 10 December 2026 (mock-ups only; built from the same script as 5.26)
- **5.27 Video and checklist:** the same as 5.26 but the video is on the left (with Play and the time above it) and the checklist on the right. Layout b.
- **5.28 Bigger video:** the numbers 1, 2, 3 go down the right-hand side of the video without words, and one slim box at the bottom has Play and what to do now. Tips are not shown. Layout c.

## Mock-up 5.25 – 10 December 2026 (mock-up only; trial stays 5.14, live is 5.03)
David: “It needs to be the cinema for the whole thing, and for the step-by-step I want it to look like C … keep the box at the top, then instead of the progress bar those 1, 2, 3, 4, 5 … the smaller iPhone image … a box at the bottom with the information … and a maximize button that puts it into the dark cinema mode.”
- **The 10 step pages** (sign in steps 1–6, install steps 1–4) have a new calm, light layout. The page’s title box stays exactly as it is.
- **Task dots 1, 2, 3 …** under the title box: one numbered dot for each task in the video, joined by a line that fills as the video plays. A finished task shows a tick, the task playing now has a pink ring. Tap a dot to watch that task.
- **A smaller video** in a soft white frame, with a big Play button in the middle and a Full screen button in the top right corner.
- **The box at the bottom** has Play/Pause, “Task 2 of 4”, the time, and what to do, in the same words as the video. A tip for a task (“Shared phone? Tap Not now.”, “Or choose your own cookies.”) shows as a small yellow label just above the box. At the end the box says “All 4 tasks done. Now do the same on your phone, then tap Next.” and Play becomes Watch again.
- **Full screen** opens the dark cinema from 5.24 for that step: its tasks in the bar, the instruction in amber, Previous and Next task, and at the end “Now do it on your phone” with Next step and Watch again. Closing it keeps your place in the small video.
- The whole sign-in on the How to sign in page is the same cinema as 5.24.
- Checked in Chromium at all 16 sizes, in light and Dark Mode, on every task of every step page and in full screen: nothing is cut off or hidden under the buttons, no instruction runs past two lines, the video stays the same size the whole time, and every button is at least 44 points. `scripts/make525.py` (from 5.24).

## Mock-up 5.24 – 10 December 2026 (mock-up only; trial stays 5.14, live is 5.03)
David: “I prefer the full screen that’s in the trial, 5.14, but with the text amber and maybe a little closer to the bottom. The progress bar as it was. The box at the top removed, as in the trial.”
- The whole sign-in player exactly as on the trial (5.14): no title box, the step and title at the top, and the 6-step bar in the part colours. One change: the instruction under the video (for example “Tap the Password box, then type your password.”) is amber, the same amber as the boxes in the videos.
- The instruction sits a little lower, just above the step bar. A one-line instruction now sits on the lower line of its space instead of in the middle, and the space below it is smaller. The video gets 6 points more height on an iPhone 11.
- Checked in Chromium at all 16 sizes and through the whole film: nothing is cut off, no instruction runs past two lines and nothing changes size. `scripts/make524.py` (from 5.14).

## Mock-ups 5.22 and 5.23 – 10 December 2026 (mock-ups only; trial stays 5.14, live is 5.03)
David: “Below the X, the exit button, could you have the maximize button? … could you display [the text] in amber? One with amber, one without … Can you make it look even better?”
- **Full screen keeps both corner buttons in the same places.** Close (X) stays where the title box’s X was. Exit full screen sits exactly where the Full screen button was, just below it. Nothing jumps when you go in or out. Checked on iPhone 11, iPhone SE and 16 Pro Max: the same centres to the pixel.
- **Steps bar in full screen:** a slim bar of the steps (or tasks, on a step page) sits just above the controls. Done parts are white and the current part is amber and filling. Tap it to jump.
- **Smooth full screen:** where the iPhone supports it (iOS 18 and later), the video zooms smoothly in and out of full screen. On older versions it switches at once, and Reduce Motion turns the zoom off.
- **New actions:** each new action fades up gently instead of flashing.
- **Finishing touches:** the time so far is brighter than the total time, and the buttons press in slightly when tapped.
- **5.22:** the action text is amber, with the NOW · TASK label above it in soft white.
- **5.23:** the action text is white, with the label in amber, as in 5.21.
- Checked in Chromium: 768 moments across both mock-ups, all 16 sizes, normal and full screen, the whole film, a 4-task step with a tip and a 5-task install step. Nothing is cut off, the bar never touches the controls and nothing changes size. `scripts/make522.py` (from 5.21).

## Mock-up 5.21 – 10 December 2026 (mock-up only; trial stays 5.14, live is 5.03)
David: “I like the black version, but the highlighted box takes up too much screen space. Keep the text, but remove the box. The box again needs to be the clear glass version. In the top right corner below there, put a full screen icon; full screen shows the display with the transport bar.”
- **Action text:** the box around the current action has gone, which gives the video 22 points more height. The text stays as before: the yellow dot, NOW · TASK 2 OF 3 and the action in 19-point text. The hand and dot sit under the title box’s icon, and the words line up with its label. When the action changes, the words light up yellow for a moment.
- **Title box:** always the clear (light) glass box, also when the iPhone is in Dark Mode.
- **Full screen button:** at the right, under the title box’s Close button. It hides the title box and the text, so the video fills the screen (on an iPhone 11, 287 × 621 instead of 192 × 416). The controls and times stay at the bottom.
  - To leave full screen: the button in the top right corner, Escape, or the video reaching the end.
- **Tips:** the extra tips (“Shared phone? Tap Not now.”, “Or choose your own cookies.”) now show in a small yellow label at the top of the video while that task plays, in full screen too. The text never gets squeezed.
- Same player on How to sign in and on every step page, as in 5.20.
- Checked in Chromium at all 16 sizes, normal and full screen, at every task of the whole film, a 4-task step with a tip, a 2-task step with a tip and a 5-task install step. Nothing is cut off and nothing changes size during a film. `scripts/make521.py` (from 5.20).

## Mock-ups 5.19 and 5.20 – 10 December 2026 (mock-ups only; trial stays 5.14, live is 5.03)
David: “For view all, add the light glass box. Can you highlight the current action text, or show it with more impact? The display you’ve created looks better. How could we implement it in the step displays?”
- **5.19** (`preview/mockup-5.19.html`), the whole sign-in player from mock-up D, with two changes:
  - **Title box:** the pages’ light glass title box. Like every page, it turns to dark glass in Dark Mode.
  - **Now card:** the current action sits in a highlighted card under the title box, in the same yellow as the boxes in the videos. It has a pulsing dot and NOW · TASK 2 OF 3, the action in larger text (19 points), and any extra note on the right (for example “Shared phone? Tap Not now.”). The card glows briefly each time the action changes. It stays the same size, so nothing moves.
- **5.20** (`preview/mockup-5.20.html`), 5.19 plus the same player on every step page: the 6 sign-in steps and the 4 install steps. The step pages look the same as now.
  - **Opening it:** tapping Play or the picture opens the player for that step, and tapping a task opens it at that task.
  - **In the player:** the bar shows that step’s tasks, and Previous and Next move between tasks.
  - **At the end:** Now do it on your phone, then Up next (for example Step 5 of 6 · Enter your App code), Next step (opens the next page) and Watch again.
- Checked in Chromium at all 16 sizes in light and Dark Mode: the whole film, a 4-task step with a note and a 5-task install step. Nothing is cut off, every button is at least 44 points and the Now card never changes size. Every control was tested. `scripts/make519.py` (from 5.18).

## Mock-up 5.18 – 10 December 2026 (mock-up only; trial stays 5.14, live is 5.03)
David: “Create a mock-up using mock-up A, with the dark background of A, the current design of other pages’ title box and progress bar, text status details at the top, and the new transport (play, pause, back, forward) and times display at the bottom.”
- **5.18 · D** (`preview/mockup-5.18.html`): A’s dark background, with the pages’ own title box at the top. It shows as it does in Dark Mode: the step’s icon, STEP 3 OF 6 · NHS LOGIN, the step title, and the 6-dash progress bar (done dashes blue, the current one pink and filling; tap a dash to jump to that step). Close is in the title box.
- What to tap sits straight under the title box. Its hand icon lines up under the title box icon, and its text lines up with the label above.
- The video sits in the middle. A’s controls are at the bottom: the time so far, Previous step, Play/Pause, Next step and the total time.
- At the end, the title box stays and turns green (“ALL 6 STEPS WATCHED · Now go step by step”, all dashes filled). Underneath: That’s the whole sign-in, Up next (Step 1 · Open your Activation Link), Go step by step and Watch again.
- Checked in Chromium at all 16 sizes, light and Dark Mode, playing and at the end: nothing cut off, every button at least 44 points, and every control tested on iPhone 11 and iPhone SE. `scripts/make515.py … 5.18`.

## Mock-ups 5.15, 5.16 and 5.17 – 10 December 2026 (mock-ups only; trial stays 5.14, live is 5.03)
David: three versions of the “watch the whole sign-in” player to choose from: the 5.14 one improved (“more polished and professional … an awful lot of space … should the text be at the top near the title, so the information is all together … maybe the step 1 of 6 is actually a bar”), one in the skin of the step pages, and one that is “cool, airy … relaxing, modern, fresh”. Only the full-screen player differs; the How to sign in page is the same as 5.14 in all three.
- **5.15 · A · Cinema** (`preview/mockup-5.15.html`): dark. The 6-step bar runs across the top (it fills as the video plays; tap a step to jump to it) with Close beside it. Under it, one block says everything about the moment: STEP 3 OF 6 · NHS LOGIN, the step title, and what to tap. Then the biggest video of the three, then the controls. The end screen adds an Up next card (Step 1 · Open your Activation Link).
- **5.16 · B · Guide skin** (`preview/mockup-5.16.html`): looks like a step page. The glass title box has the step’s icon, STEP 3 OF 6 · NHS LOGIN, the step title and the 6-dash bar. The video card sits on the left with the step’s task cards beside it (the current task highlighted and filling; tap one to jump to it) and Up next under them. The bottom bar has Previous / Pause / Next step in the places of Back / Contents / Next. At the end: All 6 steps watched, a list of the 6 steps ticked, and Watch again / Begin.
- **5.17 · C · Calm** (`preview/mockup-5.17.html`): light and soft. A numbered 1–6 step line (ticks when done), a centred title, the video floating on a soft card, what to tap in a card under it, and soft round controls. The end screen is a calm card: You’ve seen the whole sign-in.
- All three: Dark Mode, at least 44-point buttons, VoiceOver and keyboard, Reduce Motion and Reduce Transparency, and every size from iPhone SE to 16 Pro Max (checked at all 16 sizes, playing and at the end).
`scripts/make515.py` (from 5.14).

## Guide 5.14 – 10 December 2026 (trial only; live is 5.03)
David, on How to sign in: “watch the video of the full process, and then below it, watch each short video to take you through the process step by step … when you finish watching, prompt watch it again, or let’s go through it step by step … really cool, easy to follow, professional and polished.” Also: “the information icon doesn’t line up with the 3 icons in the You will need section.”
- The tip card (“Watch each short video, then do the same on your phone”) is replaced by a two-row card in the same style as You will need. Every icon on the page is now the same size and in the same column, and the text lines up too.
  - **First, watch the whole sign-in** – Play · 1 min 44 s, with a picture of the sign-in screen.
  - **Then, go step by step** – Watch a short video, then do it on your phone. Tapping it opens step 1, like Begin.
- **Play** opens a full-screen player (dark, like the iPhone’s own video player) with the whole sign-in: all 6 steps in one video. It shows which step is playing and its title, says what to tap in large text under the video, and has a bar split into the 6 steps (coloured by part; tap a step to jump to it), Previous step, Play/Pause, Next step and Close.
- At the end: **That’s the whole sign-in** with **Go step by step** (opens step 1) and **Watch again**.
- Close part-way and the card says **Resume from 0:42**; once watched to the end it says **Watch again**.
- The hint above the buttons now says “Watch the video first, then tap Begin”.
- New file `clips/g-sign2-all.mp4`: the six step clips joined end to end (nothing re-recorded, 7 MB). It only downloads when Play is tapped.
- Built for everyone: every button is at least 44 points; the player can be used with VoiceOver (it is announced as a dialog, the step title is read when it opens, and the instruction under the video is read as it changes) and with a keyboard (Escape closes, arrows skip steps). Reduce Motion turns the fades off, and Reduce Transparency makes the end screen solid.
Checked in Chromium: the page fits one screen at all 16 sizes; the player fits at all 16 sizes; text contrast passes on every page in light and Dark Mode; play, pause, jump to a step, next, previous, the end screen, Watch again, Close, Resume and Go step by step all tested at iPhone 11 and iPhone SE size. `scripts/make514.py` (from 5.13).

## Guide 5.13 – 9 December 2026 (trial only; live is 5.03)
From the Apple guidelines review (doc: “GM Early Years App guide – Apple guidelines and UI/UX review, before and after”). Quick fixes only; the look of the pages does not change.
- **Search box types again.** Tapping anywhere in the search box started voice search, because the microphone button’s invisible tap area had come loose and covered the whole box. It now covers only the microphone. (This fault is also on the live site, 5.03.)
- **Dark Mode cover:** Bury, Rochdale and Stockport were dark text on the dark panel and could not be seen (since 5.07). They are now light text in Dark Mode.
- **Easier to tap (Apple: at least 44 points):** the Tasks / Video switch on the video pages (was 34 high), See an example on question 5 (was 36), and the Contents rows on iPhone SE (were 42). The switch and the link look the same; only their tap area is bigger.
- **Back, Contents and Next are 12 apart** (were 8), as Apple suggests for buttons with an edge. Contents is still exactly in the middle.
- **Version label on the cover** is a little darker so it is easier to read (contrast 5.8 to 1, was 4.34; Apple asks for 4.5).
- **One typeface for labels:** POPULAR TOPICS on Search now uses the same font as every other label.
- **Reduce Transparency:** the cover’s frosted panel now turns solid with this iPhone setting, like the title boxes and bottom bars already did.
Checked in Chromium: `check_iphone_sizes.py` at all 16 sizes – nothing cut off or scrolling (same results as 5.12); text contrast on every page in light and Dark Mode – no failures; tap areas re-measured on every page at iPhone 11 and iPhone SE size. `scripts/make513.py` (from 5.12).

## Guide 5.12 – 9 December 2026 (trial only; live is 5.03)
David: “The Contents page should say Support and contacts, like the page.”
- Stage 3 is called **Support and contacts** everywhere: the Contents row (3 · Support and contacts), the label above the title on its five pages, and How this guide works. The cover and the page title already said it.
- David: “Is the Contents button in the middle of the screen?” It was on most pages, but on the question pages (Sign-in check, Did you get in?) it sat 2 px right of the middle, because the Next button there sits inside a wrapper that came out 2 px narrower than Back. Back and Next now always have exactly the same width, so the Contents button is in the exact middle of the screen on every page, in every answer state, at every size (measured: 0 px off at 7 sizes).
Checked in Chromium: `check_iphone_sizes.py` at all 16 sizes – nothing cut off or scrolling; the longer label fits in full at every size, including 320 px. `scripts/make512.py` (from 5.11).

## Guide 5.11 – 9 December 2026 (trial only; live is 5.03)
David: “The titles still lack impact.”
- **Large titles:** the page icon moves up beside the place line as a small tile; the place line becomes a small spaced capital-letter label (STAGE 2 · TROUBLESHOOTING); the title starts on the 28 px line and is much larger and bolder (iPhone 11 about 24–25 px, was 20 px; Pro Max 26 px; iPhone SE 21 px, was 17.5 px), with slightly tighter letters. The size also follows the screen width, so the longest title (“Open your Activation Link”) stays on one line on every iPhone.
- The title box keeps its size and place, so nothing below it moves.
- On the narrowest screens (320 px wide, Display Zoom), pages with a step counter drop “Stage N ·” from the label so it never cuts off.
Checked in Chromium: `check_iphone_sizes.py` at all 16 sizes – nothing cut off or scrolling; every title on one line and every label in full at 11 sizes including 320 px; question frame identical on all six questions at 12 sizes. `scripts/make511.py` (from 5.10).

## Guide 5.10 – 9 December 2026 (trial only; live is 5.03)
David’s notes on 5.09:
- **“Both should say How to sign in”:** the Contents row, the stage line on How to sign in and Did you get in?, and How this guide works now all say How to sign in.
- **Wrong design after Back then Next:** the video player switched itself off when you left a step page and only switched on again for a *different* step page, so How to sign in › Begin › Back › Begin showed the old version 4 player. It now switches on whenever a step page opens (checked: first, second and third visits, and coming back from step 2).
- **Contents separators:** each group has its own card with its heading above it (Start here · The guide in 3 stages · About) and space between groups, like the iPhone’s Settings. On every list in the guide, the line between two rows now starts where the words start, not at the edge of the card.
Checked in Chromium: `check_iphone_sizes.py` at all 16 sizes – nothing cut off or scrolling. `scripts/make510.py` (from 5.09).

## Guide 5.09 – 9 December 2026 (trial only; live is 5.03)
Third design review (David: “make titles more polished and professional”).
- **Titles follow one system:** sentence case, short enough to fit on one line on every iPhone (checked at 5 sizes: no title wraps any more; 9 used to), and the same kind of words for the same kind of page – sections are names (How to sign in, Troubleshooting, NHS login problems, App problems), steps start with what you do (Enter email and password, Enter your App code, Check your NHS login, Find the security code, Wait for the check), help pages name the problem plainly (No NHS login yet, Forgotten password, No security code, Cannot open your email, Mobile number changed, Name has changed, Wrong account holder, Someone else signing in, No Activation Link, While you wait, App installed, If your details differ), and the Sign-in check pages are Your App account · Your NHS login · Your details · Your Activation Link · Your results.
- Menu rows, search titles, buttons and links use the same words as the page they open (e.g. “Start signing in”, “Back to the Sign-in check”).
- **Place lines follow one pattern:** Before you start · Stage 1 · Sign in · Stage 2 · Troubleshooting / Sign-in check / NHS login problems / App problems / Installing the App · Stage 3 · Support · About this guide.
- **One style for opening lines** (the Troubleshooting and Support menus had a larger, bolder line).
- The Sign-in check start page and results use the same short question names, so no row wraps on the results page.
- Every App problem page ends with the same “Still stuck? Get help” bar (three had none); their wording is shorter so it fits on the iPhone SE.
Checked in Chromium: titles at 5 sizes; `check_iphone_sizes.py` at all 16 sizes – nothing cut off or scrolling on any page; question frame identical on all six questions at 12 sizes. `scripts/make509.py` (from 5.08).

## Guide 5.08 – 9 December 2026 (trial only; live is 5.03)
Second design review (David: “review again to implement further polished and professional improvements”).
- **NHS logo tiles match the other icons:** every NHS tile (title boxes, menus, help pages, Matching details) is now a solid NHS blue tile with the white NHS logo. The white tile with a small blue logo looked smaller than the solid pink tiles beside it.
- **Title boxes say where you are in the new structure:** NHS login problems and GM Early Years App problems on their help pages (Stage 2 · Troubleshooting on the menus themselves and on Still need help?); NHS login Support team is Stage 3 · Support.
- **Words lined up on every page:** the help pages’ opening line, How this guide works, the results message, the GMDP row on Support and contacts, the NHS login links, the Health Visiting team card, Search, Add to Home Screen, the good-news boxes and the small print now start at 28 px or 80 px like everything else; icons centred on one line.
- iPhone SE: the results page fits again.
Checked in Chromium: question frame at 12 sizes × 6 pages × 4 states (identical positions); `check_iphone_sizes.py` at all 16 sizes – nothing cut off or scrolling on any page. `scripts/make508.py` (from 5.07).

## Guide 5.07 – 9 December 2026 (trial only; live is 5.03)
Design review fix 10 and the page-by-page list.
- **Cover:** the three lines (How to sign in, Troubleshooting, Support and contacts) are plain lines, no white box, so they no longer look tappable; Bury · Rochdale · Stockport are bold words, not grey buttons.
- **Introduction:** the “read this guide on another screen” tip reads as information (regular words, no dividers), not as a menu.
- **Your Health Visiting team:** one title and one layout on both pages (the extra line on the Support page is gone, which also stops it scrolling on the iPhone 11 with a Rochdale team). The drop-downs stay side by side: the chosen team’s full name shows in large type straight underneath.
- **Sign-in check start and results:** question numbers in one colour; the start page’s question rows are information (no question-mark buttons).
- **Signing in start page:** “How each step works” is now one line (Watch each short video, then do the same on your phone).
- **GM Early Years App problems:** PROBLEMS and HOW TO headings; “The account is in someone else’s name” and “Someone else is trying to sign in” (page titles match).
- **Add to Home Screen:** the steps now sit inside their card (the list had its own box sticking out of the card, and the note was squeezed against the bottom edge); no longer scrolls on the iPhone SE.
- **NHS login Support team:** “Opens the NHS login website” instead of long web addresses. **Accessibility:** “Text too small?” in its own card. **Document control:** issue date December 2026, next review December 2027.
- Help pages open with the blue information icon (a green tick now only means success). Install page hint says “Tap Begin to start step 1”. Contents: an open book for About this guide. Opening lines and leads start 28 px from the edge, like the question pages.
- iPhone SE: the Introduction and Activation Link pages fit again.
Checked in Chromium: `check_iphone_sizes.py` at all 16 sizes – nothing cut off or scrolling on any page; the only notes left are long team names shortened inside the team drop-down (the full name shows underneath). `scripts/make507.py` (from 5.06).

## Guide 5.06 – 9 December 2026 (trial only; live is 5.03)
Design review fixes 8–9: sign in first, then Troubleshooting, then Support.
- **Contents in one list style:** Start here (Cover page, Before you start) · The guide in 3 stages (1 Sign in, 2 Troubleshooting, 3 Support) · About (Accessibility, About this guide). The tiles and the dotted line of links are gone (the dots sat 10 px above the middle of the words), and so is the line about Bury, Rochdale and Stockport (it is on the cover).
- **Stages:** Find your Health Visiting team is now part of Before you start; Signing in is Stage 1; Troubleshooting (the Sign-in check and the help menus) is Stage 2; Support is Stage 3. Title boxes, the cover’s three lines and How this guide works all follow the new stages. How this guide works also has a short cut: “Already tried? Go to Troubleshooting”.
- **Troubleshooting menu** (was Support): Sign-in check first (“Not sure what is wrong? Start here”), then NHS login problems, GM Early Years App problems, Still need help? The help menus are renamed to match.
- **New page “Did you get in?”** after the last signing-in step, on the 5.05 question frame: Yes → Finish (back to the cover); No → Troubleshooting.
- The Sign-in check pages now come after the Troubleshooting menu; its results page sends people back to Signing in (“Tap Next to try signing in again”). Contacts is now “Support and contacts”. Page numbers recounted (66 pages).
Checked in Chromium: Next from the cover runs cover › Introduction › Contents › How this guide works › Health Visiting team › Signing in › 6 steps › Did you get in?; `check_iphone_sizes.py` at all 16 sizes – no new problems. `scripts/make506.py` (from 5.05).

## Guide 5.05 – 9 December 2026 (trial only; live is 5.03)
From the design review of 5.04 (David agreed every fix). This version does fixes 1–7.
- **Sign-in check questions rebuilt on a fixed frame.** Each page reads: topic (title box), **What you need to know** (two short statements), the question, the answers, then a reply space. Every part has a set place and size, so on any one iPhone the info box, question, answers and reply start at exactly the same height on all six pages and in every state (opening, Next tapped too early, Yes, No). Measured at 12 iPhone sizes: no difference at all between pages or states.
- **New wording:** 1 Are you the child’s mother or primary carer? · 2 Will you sign in to the App yourself? · 3 Do you have your own NHS login? · 4 Can you sign in to your NHS login? · 5 Are your details the same in both? · 6 Has your Activation Link arrived? Answers are full statements (“No, I am a partner, relative or friend”). Page 5 is now **Matching details** (NHS login and GM Early Years App named on their own lines, with their logos; See an example on the label line); page 6 is **Your Activation Link**. One icon per title box.
- **“Choose an answer” message** now appears in the reply space under the answers (red outline), not as a box at the top that pushed everything down.
- **Same bottom panel on every page:** every page now has a hint line (taller iPhones); answering a question changes its words (“Tap Next to continue”) instead of removing it, so the panel no longer drops 27 px. Smaller iPhones still hide the hint line on every page, as before.
- **Two places where words start:** 28 px and 80 px from the left; icons in cards, lists, answers and replies are centred on one line (48 px).
- Results page: when everything is answered and something needs sorting, the hint says “Tap Get help on each one” (it used to disappear).
Checked in Chromium: question frame at 12 sizes × 6 pages × 4 states; `check_iphone_sizes.py` at all 16 sizes – two new small overflows (Activation Link page on the iPhone SE, Your Health Visiting team with a Rochdale team on the iPhone 11), fixed in 5.07. `scripts/make505.py` (from 5.04).

## Guide 5.04 – 9 December 2026 (trial only; live is 5.03)
David (screenshots from his iPhone 11): the buttons on "Signing in to the GM Early Years App" were in the wrong style, and page titles "jiggle" between one-line and two-line titles.
- **Signing in start page (`s3`) buttons:** one `</div>` was missing on that page, so its button panel sat inside the page's scrolling area and missed the glass panel style (white bar, bright blue outline). Added; the panel is now the same as on every other page. The page's scrolling area now uses the video pages' frame (`.vph`: no extra 16 px above), so the three cards sit 16 px higher and the page no longer scrolls on the iPhone mini / Display Zoom (it scrolled 3 px in 5.03). A check in the make script now fails if any page's `<div>`s are unbalanced before its button panel.
- **Titles stay still:** a one-line title used to be centred in the title row while a two-line title filled it, so the first line jumped between pages. Every title now starts at the top of the title row, level with the icon tile; a second line simply appears below. Two-line titles are balanced (`text-wrap: balance`: "Open your / Activation Link", not "Open your Activation / Link"). The title box itself was already the same height on every page.
Checked in Chromium: `check_iphone_sizes.py` at all 16 sizes – identical to 5.03 except `s3` (now fits on every size). `scripts/make504.py` (from 5.03).

## Guide 5.03 – 9 December 2026 (LIVE and trial)
Fixes to 5.02's cover after David's check on his iPhone ("remove the gap at the top"; "For parents and carers" was clipped).
- **Gap above the header removed:** the cover's top is as in 5.01 again (no glass strip above the GMCA header). The theme colour stays the glass background.
- **Clipped text fixed:** the cover text was a fixed height above the buttons, but the button area is taller on taller screens (72 / 82 / 94 / 102 px), so on the iPhone 11 in Safari the text started 8 px above the top of the glass panel and "For parents and carers" sat on its edge. The panel now starts exactly where the text starts at every height (a small script measures the button area: `--cvx-nav`), with at least 7 px spare below the area labels. The cover can no longer be scrolled by accident (`overflow: clip`).
- Narrow iPhones (320 px wide, Display Zoom): smaller kicker, title and labels so nothing wraps.
Checked in Chromium at widths 320–440 and heights 540–930 (light and Dark Mode, plus a wider-text stress test): panel and text aligned at every size, nothing cut or wrapped. `scripts/make503.py` (from 5.01).

## Guide 5.02 – 9 December 2026 (LIVE and trial)
New cover, made live at David's request ("I meant the live version, not the trial"). This makes the whole version 5 design (5.00–5.02) live; version 4 stays at `/v4/`.
- **Cover = cover mock-up v5:** the Simple guide cover's layout in clear glass. Same GMCA header and photo (1412 px); the bottom panel is the Simple cover's area (336 px, 314 px under 600 px high) in clear glass and runs to the bottom of the screen behind the Contents / Start the guide buttons.
- In the panel: "For parents and carers" with the version, the title, "A guide to signing in on your iPhone", one card with three points (What you need, How to sign in, Support and contacts; no "three stages" heading or descriptions), and Bury / Rochdale / Stockport as soft labels. App icon at the Simple guide's size (76 px; 64 px on small iPhones). Dark Mode styled.
- **Top of the cover:** 12 px of the glass background above the header (the same gap as above every page's title box), so the top of the cover matches the other pages. `theme-color` is now the glass background (#e6f3fa light, #0b1a24 Dark Mode) instead of NHS blue.
- `index.html`, `preview/index.html` and `releases/…v5.02.html` are the same file; `sw.js` CACHE `ey-guide-v5.02`. Built by `scripts/make502.py` (from 5.01).
Checked in Chromium at iPhone SE (Safari and Home Screen), iPhone 11 and Pro Max, light and Dark Mode: the cover fits without scrolling. Needs the real-Safari screenshots.

## Guide 5.01 – 9 December 2026 (trial only; live is 4.14)
New design (Claude Design handover 17) on every page, in one version. David: "Create version 5.01 using the latest designs and use the latest videos for the how to sign in … use high definition images and icons … save this as the trial version." 5.00's title box and button panel are kept; every page body is rebuilt from the handover's reference pages.
- **Every page body** is the reference page's content (template A–R), in light and Dark Mode, with a hint line above the buttons where the design has one (the panel grows upwards; the buttons never move). Every 4.16 link keeps its target (matched by its words and checked by the make script); every input, name, id and class the scripts use is kept.
- **Old styles stop at the new bodies:** every 4.16/5.00 rule gets `:not(:is(.v5,.vpx) *)`, so nothing old (many rules are `!important`) reaches inside a rebuilt page; the new rules are the handover's `components.css`, scoped to `.v5`.
- **Questions:** 4.16's radio inputs in the new answer cards; Yes and No replies and the error state as drawn (the error state takes the `.tighter` squeeze so it fits). "See an example" is the overlay drawn in the handover. The 3.27 equal-height script is switched off (the new pages are drawn each on its own).
- **Results:** 4.16's CSS logic (rows r1–r7) in the new rows: number tiles, ticks, "!" with Get help, "–" with Answer; three status messages; the hint changes to "Tap Next to go to Signing in" when all six are Yes.
- **Signing in is now six video steps** with the new player (reference/prototype, PLAYER.md) and the new clips `clips/g-sign2-1…6` (made-up details only). `step-8` and `step-12` are retired: `#step-8` opens Step 4 (`step-7`) and `#step-12` opens Step 5 (`step-10`), also without scripts. Installing the App uses the same player with its four clips. One `<video>`, moved into the open page; its clip loads only when the page opens; leaving the page pauses it. The 4.04 player script is removed. 66 pages.
- **Stage 2 start page** (design 68), **team finder**, **Search** and **Add to Home Screen** restyled on their working markup; picture pages show 4.16's 520 px pictures whole with the new "see it bigger" view.
- **Pictures:** cover photo 1412 px wide (sharp on @3x iPhones); 4.16's 151 px App icon (the handover's is 123 px; still TEMPORARY, decision 12); NHS mark 256 px.
Checked in Chromium: all 66 pages light and Dark Mode at 414 × 715, the main states against the handover screenshots, no script errors, `validate_site.py` and `check_javascript.py` pass, `check_iphone_sizes.py` (see the report). Needs the real-Safari screenshots. `scripts/make501.py`; clips `?v=5.01`.

## Guide 5.00 – 8 December 2026 (trial only; live is 4.14)
New design (Claude Design handover 17), step 1 of 7: Foundation. David chose: numbering 5.00 onwards, one step at a time, player text as drawn, open decisions on their defaults. The 4.16 design stays at `/v4/`.
- Every page except the cover has the new title box (`header.eyt`: stage line, page pill, icon tile, Montserrat title, progress bars) in place of the old `.pbox` / `.tp-card` and strip. The words and icons come from the handover's reference pages; the video pages keep 4.16's 8 steps until their own version.
- The button panel is restyled as glass on the same markup (`.bnav`, `.nav-back`, `.menu-btn`, `.nav-next` …), so the navigation script is unchanged. Back and Next always share the width equally (also on the question pages, where Next sits in `.nx`).
- New colour tokens (light and Dark Mode), the ice background, Montserrat (embedded), size tiers T1–T3 and the Home Screen spacing (`html.home-ind`).
- Page bodies are unchanged (later steps). Where the taller title box left a page short of room, the design's own squeeze rules are used: Contents drops its three welcome tiles and its rows shrink (never grow) on the SE; the sign-in check overview hides "Who should answer" at tier 1 and below; the NHS login help list hides its lead line at tier 3; help topics pack their boxes closer at tier 3; video pages leave 16 px above the panel as the player expects.
Checked in Chromium: title box, tile and buttons within 1 px of FRAME.md section 3 on every page at all 16 sizes (0 mismatches); `check_iphone_sizes.py`: nothing cut off on any page in any answer state (4.16 had the same small leftovers: questions on the SE scroll 47 px inside their panel). Light and Dark Mode looked at on 7 page types at 375 × 548 and 414 × 715. `scripts/make500.py`.

## Guide 4.16 – 2 December 2026 (trial only; live is 4.14)
David: fix the progress bars on the NHS login steps on the iPhone SE. In the 4.15 Safari screenshots, NHS login steps 2–7 had their progress bars pushed up out of the blue title box, half hidden under the time. Cause: 4.15 gave each screen's panel a fixed height, and a flex panel squashes what it holds when it runs out of room. So on short screens the title box shrank from 87 to 75 px (its contents spilled out of the top). The squash also hid the overflow from the sizing code, so the screenshot was not made smaller as in 4.14. The same squash hit "Cannot get into your email" and "Mobile number problems" on the SE. Now `html.jsnav #app .stage>.screen.on>.scroll>*{flex-shrink:0}`: nothing in the panel is squashed and the panel scrolls instead. Checked in Chromium: every element on every page at 16 sizes is where it was in 4.14 (only 1 px rounding wobble, which also shows between runs); `check_iphone_sizes.py` gives the same cut-off amounts as 4.14 in all 1600 checks, and the whole page never scrolls (the 4.15 fix is kept). `scripts/make416.py`.

## Guide 4.15 – 2 December 2026 (trial only; live is 4.14)
David: fix the haze Safari puts under the time. Safari hides its bars (and adds the haze) only when the whole page scrolls. Found: 4.12's 100dvh change did nothing new (2.x already used 100dvh); the page still scrolled on long pages (Revision history), on small iPhones (questions, Contents, NHS login help pages) and when the 3.86 reply nudge ran. Now (with the navigation script on, as on every iPhone): `html`/`body` don't scroll, the app frame is fixed to the screen, and each screen's own panel scrolls instead. The reply nudge scrolls the panel. The sizing code that shrinks screenshots measured page overflow; it now uses `__docH()` (page plus the open panel's overflow), so screenshots and clips are exactly the sizes they were. Checked: all 68 screens – page never scrolls, bottom bar at the bottom; pages that scrolled in 4.14 now scroll inside their panel by the same amount; clip frames same size; 16 sizes: no content cut. Needs David's iPhone check in Safari. `scripts/make415.py`.

## Guide 4.14 – 2 December 2026 (live from 2 December 2026)
Made live at David's request: `index.html` = `releases/…v4.14.html`; `sw.js` CACHE `ey-guide-v4.14`; README. Brings 4.09–4.14 live (big Start button, cinematic clips, visible-height frame, cover top as 4.08).

David: the grey gap above the GMCA strip (4.13) is wrong – remove it. The cover top is back to 4.08 (slate strip right under the time; 3.12–4.12 look), checked pixel-for-pixel against 4.08. Kept: big Start button (4.09), visible-height frame (4.12), the 4.10 clips. 16 iPhone sizes the same as 4.12. Cover-top history for reference: blue App header up to 3.10; slate GMCA strip from 3.12. `scripts/make414.py`.

## Guide 4.13 – 1 December 2026 (trial only; live stays 4.08)
David chose option A from the mock-ups: on the cover a 32 px grey band (page colour) above the GMCA strip, so the haze Safari puts under the time when its bars are hidden falls on grey and the logos stay clear. The photo gives up the space (on screens under 600 px high it is 174 px instead of 206 px, so the "For families in" row still shows on the iPhone SE in Safari). 16 iPhone sizes the same as 4.12. Note: David's "before" screenshot (4.08, 08:21) was opened from the Claude app's built-in browser, which does not add the haze; the later ones are in Safari. `scripts/make413.py`.

## Guide 4.12 – 1 December 2026 (trial only; live stays 4.08)
David: the top of 4.11 is still faded (screenshot: Safari's bars collapsed). Cause: `.app{min-height:100vh}` – on iPhone 100vh is the height with Safari's bars hidden, so every page was a little taller than the screen; one swipe scrolled it and Safari collapsed its bars and faded the top edge (dark GMCA strip on the cover). Present since the early versions, not new. Now `min-height:100dvh` (visible height, 100vh kept as fallback): pages fit, Safari keeps its bars steady. Only Revision history scrolls the whole page (long by design). In Chromium (where vh = dvh) layouts are unchanged: 16 sizes the same as 4.11. Needs David's iPhone check. `scripts/make412.py`.
Spacing history checked for David (Q5 at 375 px): ≤3.85 "Question" label + "Tap an answer, then tap Next" line above the answers; 3.86 (24 Nov) label and line removed, answers straight under the question; 3.90/3.91 (25–26 Nov) "Please tap an answer…" strip under the answers, question text beside the ? icon; 3.92 (26 Nov) example strip 76 → 56 px (name no longer shows), question box 18 px higher. 3.92 → 4.12 identical.

## Guide 4.11 – 1 December 2026 (trial only; live stays 4.08)
David: "The top of the guide is now faded." The only change at the top since 4.08 was 4.09's slate page colour behind Safari's status bar on the cover; Safari draws that strip itself and appears to fade the top with it. Removed (CSS rule and the `on-cover` script); the cover top is as in 4.08. The big Start button and the 4.10 clips stay. 16 iPhone sizes the same as 4.10. `scripts/make411.py`.

## Guide 4.10 – 1 December 2026 (trial only; live stays 4.08)
David (1 Dec): make the clips "cinematic", "slick and annotated": say what the action is, give time to read it, fade it, then do it; zoom in; show taps; make a big deal of the code above the keyboard.
1. Every action in all 12 clips (Installing the App 4, Signing in 8) is now an "act": the screen dims, a big caption card says the action (read time 1.6–2.8 s by length), it fades, the camera moves in on the item (never cropping it – wide items are not zoomed), a green box pops out and breathes once, the item presses in with a blue ripple, then the camera pulls back and the real screen change plays. Results end on the steady label with one blue pulse. Builders: `scripts/assets/signin/build_signin_D.py` (+ `newrec.py`), `scripts/assets/install/build_install_D.py`; step 3 `sample_email.py` uses the same caption card.
2. Security code (Signing in step 4) rebuilt from David's 1 Dec recording: tap the box, the keyboard rises with the code above it ("From Messages 869496"), close-up on the code, tap, the code fills in, tap Continue. The iPhone leaves the keyboard out of screen recordings on this NHS login page, so it is the real keyboard from the msverify page of the same recording, with this page's code, moving with the bar above it.
3. Steps 6 and 7 (App code) also from the 1 Dec recording, so the code is the same in both (821590) and step 7 shows the keyboard rising. Status-bar time made the same as the other clips; phone number shows as 0123 / XXX-XXX-00123.
4. Privacy: OCR of every clip at 3 frames a second (steps 4, 6, 7 at 10): made-up details only; nothing from the new recording's real details (email, address, NHS number, mobile).
5. Tested: numbered parts on all 12 clips in order, random order and rapid taps; 16 iPhone sizes the same as 4.09. `scripts/make410.py`; clips `?v=4.10`.

## Guide 4.09 – 1 December 2026 (trial only; live stays 4.08)
1. Cover bottom bar like the Simple guide (David): Contents (icon and word) on the left, one big Start button filling the rest (54 px tall; 48 px on screens under 600 px high, so nothing on the iPhone SE cover is squeezed). The "1 / 67" counter is hidden on the cover.
2. Cover only: the page colour behind Safari's status bar is the GMCA slate (#2d5161), so the time, Wi-Fi and battery sit on the same colour as the header; every other page keeps the grey. Done by a class on the html element while the cover is showing. Needs checking on an iPhone (Safari picks this colour itself).
3. All 16 iPhone sizes: the same as 4.08. `scripts/make409.py`.

## Guide 4.08 – 29 November 2026 (live from 29 November 2026; was trial)
Made live at David's request: `index.html` = `releases/…v4.08.html`; `sw.js` CACHE `ey-guide-v4.08`; README. Brings everything from 3.93 to 4.08 to the live site (guided clips for Installing the App and Signing in; 68 pages).

Signing in steps 2 to 8 now match step 1 (David: "continuity … professional").
1. Each action: the screen shows, dims, a white label says what to do ("Tap Continue to NHS login", "Tap Accept all cookies", …), the button pops out with a green box, a blue ripple shows the tap, then the real screen change. Each step ends on a steady label with one slow blue pulse ("The NHS login page opens", "NHS login checks your details", "Wait while the App opens", "You are signed in").
2. Step 3 (email and password) redrawn in the same style. Step 4: the iPhone presses Continue itself once the code is filled in, so the clip shows the green Continue button as it was a moment before, then the tap.
3. Labels placed in clear space (step 7 labels moved off page text). OCR of every frame (3 a second) in steps 2 to 8: made-up details only (Charlotte Somers, number ending 0123, Rochdale address).
4. Tested: 88 numbered parts in order, random order and rapid taps – no problems. All 16 iPhone sizes: unchanged from 4.07. `scripts/make408.py`; clips `?v=4.08`.

## Guide 4.07 – 29 November 2026 (trial only; live stays 3.92)
1. Signing in step 1 clip = version C (David): zoom with "Tap Messages", blue tap, Messages opens out of the icon; the message shows, the screen dims, "Find the GM Early Years text" in the middle, then the message pops out boxed; same for "Tap the link"; the link greys as tapped and Safari slides in; "The sign-in page opens" stays still with one slow blue pulse of its shadow. Built by `scripts/assets/signin/build_signin_C.py` (label alpha clamped – values over 1 wrapped round and made labels flicker). OCR: made-up details only.
2. Numbered parts: tapping a number now stops, jumps to the start of that part, waits until that frame is showing, holds it 0.35 s, then plays just that part (no more parts that seem to have already happened). Interrupted play requests (fast taps) no longer put the Play button over the clip (looked like a lock-up).
3. Tested: every part on all 12 clip pages in order and in random order, plus rapid triple taps and Play afterwards – 88 parts, no problems (`scripts/tests/guided_parts.py`). All 16 iPhone sizes: unchanged. `scripts/make407.py`; clips `?v=4.07`.

## Guide 4.06 – 29 November 2026 (trial only; live stays 3.92)
Signing in step 1 "Open your Activation Link" (David: highlight the icon and its name; zoom in; "Tap Messages" beside it; the message box should take in the top of the message, the back arrow, GMCA and the date).
1. Part 1: the box surrounds the Messages icon and its label; the camera zooms in (1.7x, eased) on it, a "Tap Messages" callout (white pill with pointer) appears beside it, then it zooms back out and a soft ripple shows the tap. Clip 13.6 → 16.6 s.
2. Part 2: the box now runs from the back arrow, GMCA and the date down to the end of the message.
3. Parts 1–4 checked against their captions. `scripts/assets/signin/build_signin.py` gains `cine` (zoom + callout) and `tap` (ripple) segments; `scripts/make406.py`; clip address `?v=4.06`. OCR check: only made-up details.

## Guide 4.05 – 29 November 2026 (trial only; live stays 3.92)
David: "lose the information at the bottom"; the caption, numbers and play button should be one thing, at the bottom, so the clip is bigger.
1. Help line and "Tap a number…" hint removed from every guided page.
2. One control panel under the clip: the current action as a single line (with the same number badge as the active number), then play/pause with ring, numbered parts and bigger view. "Action N of M" removed (screen readers still hear "Part N of M").
3. Captions shortened to one line (e.g. "Tap Accept all cookies.", "Check the number is yours."); text shrinks 18→15 px only if needed.
4. Clip height: iPhone 11 Safari 258 → 369 px; iPhone SE Safari 134–182 → 222–248 px. All 16 sizes (1,600 states): nothing cut off or scrolling; no other page changed. `scripts/make405.py` (built from 4.03).
5. The safety tip "Not your number? Do not tap Send Code…" went with the help lines – still covered in Support.

## Guide 4.04 – 29 November 2026 (trial only; live stays 3.92)
David ("Please publish"): the guided clip prototypes built into the guide.
1. Installing the App: 4 guided steps (Open the App Store; Search for the App; Download the App; Open the App) on pages inst-1, inst-3, inst-4, inst-6; inst-5 and inst-7 removed.
2. Signing in: 8 guided steps (Open your Activation Link; Continue to NHS login, with the cookies message; Enter your email and password; Enter the security code; Trust this device; Get your App code; Enter your App code; You are signed in) on pages step-2, 3, 5, 7, 8, 10, 12, 15. Restart your iPhone (step-1) and steps 4, 6, 9, 11, 13, 14 removed. Signing in introduction: 8 steps; parts 1–2, 3–5, 6–8. Made-up details throughout (see scripts/assets/signin/README.md).
3. Each guided page keeps the guide's title box and navigation and adds: a caption card (fixed height, so nothing moves) synced to the clip; the clip in a phone frame sized to fill the screen; play/pause with a green progress ring per action; numbered parts (tap = play just that part); "Tap a number to watch just that part."; a bigger view; one help line carried over from the old step's tips (Not your number? in amber). Clips play once, then Watch again; gentle glow on Play; Reduce Motion respected; Dark Mode styles.
4. Clips in clips/g-inst-1…4 and g-sign-1…8 (.mp4 + .jpg poster), loaded only on those pages (`?v=4.04`). Validator checks they exist. Guide file 2.76 MB → 1.56 MB (old step screenshots gone).
5. Page counters renumbered (Contents 67 pages; Signing in 9; Support 32). Checked: all 16 iPhone sizes (1,600 page states) – no other page changed; no guided page cut off or scrolling, including while captions change. `scripts/make404.py`.

## Guide 4.03 – 28 November 2026 (trial only; live stays 3.92)
Open the App Store (step 1) text as numbered steps (David): "1. On your iPhone, find the App Store. 2. Tap the App Store." Same `abc-steps` list as Search for the App; the Tap App Store chip removed. `scripts/make403.py`. All 16 iPhone sizes: no page cut off or scrolling.

## Guide 4.02 – 28 November 2026 (trial only; live stays 3.92)
All six install clips and screenshots remade from David's 19:45 recording, which shows every screen: the App Store opens (on Apps), tap Search, tap the search box (keyboard appears), type, results, Get, download, Open, the two notification pop-ups, the sign-in screen.
1. The recording showed the cloud (App had been installed before); Get patched in from the recording's own Open frame plus the Get button of the app below (`scripts/assets/install/v402/patch_get.py`), as for the first recording.
2. Clips (`v402/build_clips.py`), box highlights with freeze-frame holds and the rest of the screen dimmed: step 1 App Store icon → opens → hold (8.6 s); step 2 Search button → search box → typing → "gm early years" → GM Early Years in the results (16.1 s); step 3 Get → download → Open (8.5 s); step 4 progress circle (5.5 s); step 5 Open → tap (4.5 s); step 6 pop-ups → Continue to NHS login (11.1 s). Each plays twice.
3. Screenshots from the same recording (`v402/make_shots.py`), same boxes and crop positions. `scripts/make402.py`; clip address `?v=4.02`. All 16 iPhone sizes: unchanged.
4. Not used yet: the 19:50 recording (the App closing to the Home Screen with the new Early Years icon) – asked David where he wants it.

## Guide 4.01 – 28 November 2026 (trial only; live stays 3.92)
Step 1 "Open the App Store" clip from David's new recording (18:40): the App Store icon highlighted and held 2.2 s, tapped, the App Store opens on its Search page (no keyboard), then holds 2.2 s. 7.5 s; plays twice. Step 1 screenshot from the same recording. `scripts/assets/install/v401/build_clip_open.py`, `scripts/make401.py`; clip address `?v=4.01`. All 16 iPhone sizes: unchanged.

## Guide 4.00 – 28 November 2026 (trial only; live stays 3.92)
David: "remove the arrows from the highlights – the highlighted boxes are better"; the Download clip should go on to Open.
1. Install highlights are boxes only, no arrows: screenshots for steps 2–5 redrawn (`scripts/assets/install/v400/shot*d.png`, `--eb` now the box bottom); clips for steps 3–5 rebuilt (step 1, 2 and 6 clips had no arrows).
2. Step 3 "Download the App" clip (8.1 s): Get highlighted and held 2.4 s, tapped, the download plays, then Open highlighted and held 2.4 s. Plays twice like every clip.
3. `scripts/make400.py`, `scripts/assets/install/v400/build_clips.py`; clip address `?v=4.00`. All 16 iPhone sizes: unchanged.

## Guide 3.99 – 28 November 2026 (trial only; live stays 3.92)
1. Step 2 "Search for the App" clip from David's recording only – the modern App Store (David: the old Today screenshot is no longer wanted). Search box highlighted with a 1.8 s pause; typing at 1.5x; 1.5 s pause on "gm early years"; results with a 2.3 s pause on GM Early Years highlighted. 11.6 s. `scripts/assets/install/v399/build_clip_search.py`.
2. Every install clip plays through twice before the screenshot shows; Play again also plays it twice.
3. `scripts/make399.py`; clip address `?v=3.99`. All 16 iPhone sizes: unchanged.

## Guide 3.98 – 28 November 2026 (trial only; live stays 3.92)
1. Fix (David): after closing the whole-screen view (clip or screenshot), the picture came back the wrong size. Cause: Safari's toolbars change size while the view is open, so `fit()` measured the enlarged picture and kept it (`--maxh` 560 px). Now `fit()` is skipped while a whole-screen view is open and runs again when it closes (tap or Escape). Applies to every screenshot in the guide. Reproduced and confirmed fixed in Chromium by resizing the window while the view was open.
2. Search for the App: the instructions are numbered steps (1 Tap Search at the bottom of the App Store; 2 Tap the search box and type gm early years; 3 Look for GM Early Years by Greater Manchester Early Years), using the Support pages' `abc-steps` list; the Tap Search chip removed.
3. `scripts/make398.py`; clip address `?v=3.98`. All 16 iPhone sizes: no page cut off or scrolling that was not before.

## Guide 3.97 – 28 November 2026 (trial only; live stays 3.92)
Installing the App: "Tap Search" and "Search for the App" combined into one step, "Search for the App" (David). 6 steps.
1. Page `inst-2` removed; `inst-3` is step 2: "Tap Search at the bottom of the App Store. Tap the search box and type gm early years. Look for GM Early Years by Greater Manchester Early Years." + Tap chip "Search"; its screenshot (search box highlighted) kept. Page ids kept, so links still work.
2. New clip for step 2 (14.1 s): opens on the App Store Today screen with Search highlighted (the old step 2 screenshot; the recording opened straight on the Search tab), held 2.2 s; cross-fade to the recording; search box highlighted, 1.5 s pause; typing at 1.5x; 1.5 s pause on "gm early years"; results, then 2.3 s pause with GM Early Years highlighted. The screen is dimmed only while paused. Built by `scripts/assets/install/v397/build_clip_search.py`.
3. Steps renumbered 1–6 (progress bar 6 segments; "Step N of 6"); introduction "in 6 steps"; Contents counters 77 → 76; Support "Page N of 35" → 34. `scripts/make397.py`; clip address `?v=3.97`.
4. Checked at all 16 iPhone sizes: nothing cut off or scrolling that was not before.

## Guide 3.96 – 28 November 2026 (trial only; live stays 3.92)
Step 1 clip pauses for 2 seconds on the opened App Store before it ends (David). 7.1 s long. Built by `scripts/assets/install/v396/build_clips.py` (`... OUTDIR inst-1` renders one clip) and `scripts/make396.py`; clip address `?v=3.96`.

## Guide 3.95 – 28 November 2026 (trial only; live stays 3.92)
Installing the App clips now show the green highlight inside the video (David: "if you highlight something, someone has to see that it's highlighted").
1. Before each tap the clip pauses on a freeze-frame; the box (and arrow) fades in and holds about 2 seconds, with the rest of the screen dimmed 30 %; then the tap plays. Same highlight style and positions as the screenshots.
2. Idle stretches cut (identical frames, so the cuts do not show); typing at 2x, the pause before the search at 3x. Lengths: 5.6, 9.8, 4.0, 5.4, 4.6, 12.3 s (step 6 no longer ends on 3 s of splash screen).
3. Step 7: the two notification pop-ups are not highlighted yet (the first shows Allow tapped; the second is unclear) – for the annotation discussion.
4. Clip address carries `?v=3.95` so phones fetch the new clips. Built by `scripts/assets/install/v395/build_clips.py` and `scripts/make395.py`. Page layouts unchanged (only the clips and revision history changed).

## Guide 3.94 – 28 November 2026 (trial only; live stays 3.92)
Installing the App: new screenshots taken from the clips, so the picture after each clip matches it (David: "Great idea. Yes please").
1. Steps 1, 3, 4, 5, 6, 7: frames from the screen recording with the same green highlight as before (box #B5E51D, arrow below; step 3's arrow shortened so it does not cover "GM Early Years"). Step 4 shows Get; step 5 shows the progress circle part-filled. Step 2 keeps its screenshot (no clip). Sources and drawing script in `scripts/assets/install/v394/`; built by `scripts/make394.py`.
2. Step 3: "Look for GM Early Years by Greater Manchester Early Years" (the App Store icon is now the GMCA logo, not the ABC blocks).
3. Step 4: "tap Get" (with the Face ID / Touch ID / Apple ID line); tip "Button shows a cloud? You have had the App before. Tap the cloud."; Tap chip "Get".
4. Checked at all 16 iPhone sizes: nothing cut off or scrolling that was not before (identical to 3.93).

## Guide 3.93 – 28 November 2026 (trial only; live stays 3.92)
Installing the App: tapping a step's picture now plays a short clip of that step in the whole-screen view, then the highlighted screenshot fades in with a Play again button.
1. Six clips (steps 1, 3, 4, 5, 6, 7) cut from David's App Store screen recording (12:44 and 12:47, 28 Nov), with the search result showing Get. Step 2 has no clip: the recording opened straight on the Search tab. Clips are separate files in `clips/` (840 KB in all), loaded only when a picture is tapped; built by `scripts/make393.py`.
2. Caption "Tap to watch" (play icon) on those six pictures; the introduction page says "Tap the picture on a step to watch a short clip of it."
3. Reduce Motion on: the screenshot shows first, with a Play clip button. No clip available (offline, saved copy): the screenshot shows as before.
4. `sw.js` lets clip requests go straight to the network (iPhone video needs this); cache name unchanged. The deploy workflow publishes `clips/`; the validator checks every clip a page uses is present.
5. Checked at all 16 iPhone sizes: no layout change on any page compared with 3.92.

## Simple guide 1.5 – 27 November 2026 (live and trial)
All fixes from the before/after review (David: "Implement all").
1. Contacts: "2 Choose your team" shows from the start (greyed out, "Choose your area first"), so the NHS login Support box no longer moves when an area is tapped.
2. Still not working?: rows slightly shorter on short screens (44 px tap targets kept); the 7 problems now fit on iPhone SE.
3. Accessibility and privacy: shorter wording ("Run by GMCA", statement link on the same line; "We do not collect any information about you"); fits on every iPhone.
4. Contacts: "Ramsbottom, Tottington & North Manor" in the team box; the box text shrinks (17 to 15 at most) only when a chosen name would not fit. The team card keeps the full name.
5. Screenshots: on short screens (iPhone SE in Safari) each screenshot shows the highlighted part full width; tap still shows the whole screenshot.
6. Home Screen name "EY Sign-in" (was "EY App help", the same as the full guide). Trial stays "EY Simple".
7. "Find your Health Visiting team" (and "Your Health Visiting team" on Still not working?) outlines the Health Visiting team card on Contacts for 2 seconds.
8. Swipe left for Next and right for Back (not on the area buttons or team box).
9. Lighter page: screenshots, cover photo and logo recompressed or resized (691 KB to 583 KB).
10. Automated accessibility check (axe-core, WCAG 2.2 AA and best practice) on every page and opened state, Light and Dark Mode: no issues after fixes. Fixed: Dark Mode white text on blue buttons (3.4:1, now 4.9:1), cover version number (4.3:1, now 5.5:1), "Well done!" (4.47:1, now 5.8:1). `scripts/simple/axe_check.py`.
- Before you start: "Tip: read this guide on another screen, like a computer. Then sign in on your iPhone." replaces the App Store tip (option B, fits on every iPhone; the App Store advice is in "The link does not open the App").
- Offline cache `ey-simple-v1.5`. Checked: 16 iPhone sizes plus Dark Mode (306 page states), no script errors, navigation and swipe tests pass. Only Contacts scrolls on smaller iPhones (and Still not working? with a problem open).

## Simple guide 1.4 – 26 November 2026 (live and trial)
Contacts and privacy (David).
- Contacts: "2 Choose your team" laid out the same way as "1 Choose your area", so it stays on one line in Safari (it was wrapped in a label element; the team box is now named by the heading instead).
- Contacts: the area note under the team box always keeps room for two lines, so the NHS login Support box no longer moves when switching between Bury, Rochdale (two lines) and Stockport (one line). Checked at 16 sizes: the box stays in exactly the same place. The Rochdale phone number no longer splits across lines.
- Accessibility and privacy: removed the line about GitHub keeping technical details (prototype). The page now fits without scrolling on iPhone 11 in Safari.
- Offline cache `ey-simple-v1.4`. Checked: 16 iPhone sizes plus Dark Mode (306 page states), no script errors, navigation tests pass.

## Simple guide 1.3 – 26 November 2026 (live and trial)
Every "Get help" opens the problem for that step (David).
- Steps 1, 3, 4, 5 and 6 already did. Step 2 and step 7 only opened the help page, as no problem covered them.
- New problems on Still not working?, in step order: "The link does not open the App" (step 2: check the App is installed, then tap the link again; GMDP Support) and "The App does not open after my code" (step 7: wait a few minutes, then email GMDP Support with the step and any error, never passwords or codes) – both from the full guide's own help.
- 7 problems; list rows slightly shorter on screens up to 700 px high. Only iPhone SE in Safari scrolls the closed list (56 px).
- Offline cache `ey-simple-v1.3`. Checked: 16 iPhone sizes plus Dark Mode (306 page states), each step's Get help opens its problem fully in view, no script errors, navigation tests pass.

## Simple guide 1.2 – 26 November 2026 (live and trial)
Cover: Bury, Rochdale and Stockport back on one line (David).
- Cause: in 1.0–1.1 the area labels were 14 px (full guide 13 px), with wider spacing and an Accessibility link on the same line, so Stockport wrapped on narrower iPhones (and on David's iPhone 11 in Safari, where only 16 px was spare in testing).
- Labels now match the full guide (13 px, 6 px gaps; "For families in" kept together); cover side padding 16 px on 375–389 px wide screens. Spare room on the line: 22 px (iPhone SE/mini, same as the full guide) to 79 px; 53 px on iPhone 11.
- The Accessibility link moved to the cover's bottom bar, beside Start (icon and label, like Help on the step pages).
- Offline cache `ey-simple-v1.2`. Checked: 16 iPhone sizes plus Dark Mode (288 page states), no script errors, navigation tests pass.

## Simple guide 1.1 – 26 November 2026 (live and trial)
The App's sign-in screen now has its own step (David).
- Step 1 "Open your Activation Link" ends at tapping the link ("The App sign-in screen opens").
- New step 2 "Tap Continue to NHS login": screenshot of the App sign-in screen; under Parents and carers sign in below, tap Continue to NHS login; the buttons further down are for staff.
- 8 steps (13 pages); later steps renumbered. Offline cache `ey-simple-v1.1`.
- Checked: 16 iPhone sizes plus Dark Mode (288 page states): every step page still fits without scrolling; nothing too wide; no script errors; navigation tests pass.

## Simple guide 1.0 – 26 November 2026 (new: live and trial)
A new, much simpler version of the guide at its own address (the full guide is unchanged).
- Live: /simple/ · Trial: /simple/preview/. Its own Home Screen app ("EY App help"; trial "EY Simple") and offline copy (cache `ey-simple-v1.0`).
- 12 pages: cover (one Start button, a calm "You are not on your own" message), Before you start (3 things you need, plus the App Store tip), 7 sign-in steps (the full guide's 15 steps paired; "Restart your iPhone" dropped), Still not working? (5 common problems: tap one to see who can help, what to do and one button), Contacts (Health Visiting team finder for Bury, Rochdale and Stockport; NHS login Support), Accessibility and privacy.
- Each step has up to 3 numbered actions, one screenshot (tap to see full size) and a "Stuck here?" card that opens the matching problem. A Help button sits between Back and Next on every step.
- No Contents, Search or Sign-in check.
- Checked: every page and state at 16 iPhone sizes plus Dark Mode (270 page states): nothing too wide, no script errors; every step page fits without scrolling at all sizes. Scrolling only on Contacts once a team is chosen, Still not working? with a problem open on smaller phones, and Accessibility and privacy in Safari on smaller phones. Navigation, Back from help, Done and Get help links tested.

## 3.92 – 26 November 2026 (live and trial)
Sign-in check: the question box stays in the same place from question 4 to question 5 (David saw it move down on his iPhone).
- Cause: question 5's info area (card + 76 px "See an example" preview) was exactly the tallest of the six, with no spare room, so a small difference in how Safari draws it put question 5's box lower than the others.
- The preview is 56 px: the two account headings above the blue "See an example · Tap here" bar (fade removed); the whole box still opens the full example. Question 5 now has at least 19 px spare at all 16 sizes, so the box position is set by the other questions.
- The alignment also re-runs once the guide's fonts have loaded.
- Effect: on some sizes all six question boxes sit 7–21 px higher than in 3.91 (iPhone 11 in Safari unchanged); still identical on every question at 16 sizes.
- Checked: scripts/check_iphone_sizes.py (1,760 checks: nothing cut off or too wide; only the known team-picker names shortened); questions aligned at 16 sizes; no script errors; navigation tests the same as 3.91.
- Build: scripts/make392.py + scripts/review392/fixes.py.

## 3.91 – 26 November 2026
Sign-in check polish (David).
- Start page: the 6 questions are in pairs (1–2 your App account, 3–4 your NHS login, 5–6 both accounts). The dividers were inside each pair (between 1 and 2, 3 and 4, 5 and 6); now there is one divider below question 2 and one below question 4, in the gap between the pairs, and none inside a pair. Same line colour (adapts to Dark Mode).
- Questions 1–6 (screens up to 760 px high, where the "?" icon sits beside the question): the question's first line sat 5.5 px (1.5 px on screens up to 640 px high) below the middle of the icon. Now centred on it, as "i" and its label are above; the answers and reply move up 5 px on all six questions, which still line up with each other at all 16 sizes. Taller screens keep the "? Question" label row (already aligned).
- Checked: scripts/check_iphone_sizes.py (1,760 checks at 16 sizes: nothing cut off, nothing too wide; only the known team-picker names shortened); questions aligned at 16 sizes; no script errors; navigation tests the same as 3.90.
- Build: scripts/make391.py + scripts/review391/fixes.py.

## 3.90 – 25 November 2026
Points 3, 9, 11, 13, 14, 15, 16, 17 and 19 from the problems-and-solutions doc, as chosen by David.
- Sign-in check questions 1 and 2 ask something real: "Is the account for you?" (Are you the child's mother or primary carer? Yes, I am / No, I am not) and "Will you sign in yourself?" (Will you be the one signing in? Yes, I will / No, someone else will). The "Please tap an answer, then tap Next." strip is kept exactly as it was. Start page, results and Search use the new names; on the results a No to either is now a ✗ with Get help (counted), not a soft "i" with Read more.
- Sign-in check questions on iPhone SE in Safari: question 1 now lines up with 2–6 (it sat 27 px higher, already so in 3.89). Question 5 asks "Are your details the same in both accounts?", so on larger iPhones all six questions sit 23 px higher than in 3.89 (still identical on every question).
- Help pages: the main action in "What to do" is a full-width solid button (at least 44 px); "Still stuck?" is an outlined button (contrast 5.2:1 light, 9.1:1 Dark Mode).
- One set of example details: the step 5 and NHS login step 2 screenshots show c.somers@example.com (were a real email domain); the phone number in 8 screenshots ends 0123 / XXX-XXX-00123 to match the Question 5 example (07700 900123); the example NHS number is 123 456 7890 as in the step 7 screenshot.
- "Find your Health Visiting team" (was "Contact"), in Contents and Search too. Under the pickers: "You do not need to call them now. Keep their number handy in case the sign-in check finds a problem." – it gives way to the team's card once a team is chosen, so nothing above moves.
- Step 1: "Open Safari to come back to this guide." added as a fourth line; the filler sentence removed.
- "Check your NHS login details" (was "Signing in to NHS login"): the tips of steps 2–6 and Install step 4 are on their step pages; 6 tip pages removed (83 → 77 pages); Back/Next and page counts renumbered. Step 7's Note page and "Installation complete" stay.
- NHS login help says once, positively, who can help: the menu opens "NHS login is run by the NHS. Only its Support team can see or change your account."; under "Who can help · NHS login Support team" on 7 help pages: "Only they can see or change your NHS login account." (David's full sentence took 3 lines and pushed pages off an iPhone SE.) The GMDP line on NHS login step 1 removed.
- Wording: step 3, step 5, Question 5; curly apostrophes (Partner's, child's).
- Safari tab title "GM Early Years App – help signing in"; Home Screen name "EY App help"; "REVIEW DRAFT" removed from Document control and the page description.
- Checked: scripts/check_iphone_sizes.py (1,760 checks at 16 sizes: nothing cut off, nothing too wide; only the known team-picker names shortened); all 6 questions aligned at 16 sizes; no script errors; results, help and side-trip navigation tests the same as 3.89; NHS login check and install steps walked with Next and Back.
- Build: scripts/make390.py runs scripts/review390/fixes.py, fixes2.py and example_details_images.py.

## 3.89 – 25 November 2026
- Sign-in check start page: each of the 6 questions has a round "?" button on the right that opens the help page for that question – the same pages the results page uses (1 Who the account is for, 2 Who can sign in, 3 Set up NHS login, 4 Cannot sign in, 5 Common sign-in problems, 6 Activation Link issues). Back or Done on the help page returns to the start page. Its tap area is the full height of its row, so neighbouring buttons never overlap. "?" contrast 5.8:1 (light) and 7.9:1 (Dark Mode).
- Sign-in check start page: the 6 questions sit on the page background instead of white cards, so only real menus have white rows (fix 12 from the problems-and-fixes doc).
- Sign-in check questions: the "i" beside "Please tap an answer, then tap Next." is centred in its circle (it sat about 4 px high; now within 1 px, like the ✓ and ! icons).
- Checked: scripts/check_iphone_sizes.py (1,856 checks at 16 sizes: nothing cut off, nothing too wide; only the known team-picker names shortened); no script errors; results, help and side-trip navigation tests the same as 3.88; every "?" button tested by tapping at SE, iPhone 12–16 and Pro Max sizes.
- Build: scripts/make389.py runs scripts/review389/fixes.py.

## 3.88 – 25 November 2026
Fixes 4, 5, 6, 7, 9, 10 and 11 from the problems-and-fixes doc, as chosen by David.
- You are signed in (step 15): the right-hand button is Finish and goes back to the cover. The green box now says "You can close this guide now", and one line covers notifications and where to find help later. The screenshot keeps its 3.87 size on every iPhone.
- One set of counting words in the title boxes: Stage, Step and Question. How this guide works: "Before you start" (was "Section 1"); Sign-in check: "Stage 1 of 3 · What you need" (was "Section 3"); Signing in: "Step 5 of 15 · NHS login" (was "Part 2 of 3 · NHS login"). Contents, Search and the navigation are unchanged.
- Cannot get into your email: on iPhone SE in Safari the "Lost access to your email" button keeps its side padding (the icon touched the edge and the last letter was clipped).
- Your results: the "Sign-in check" label lines up with the right edge of the progress bar.
- Sign-in check questions: "Please tap an answer, then tap Next." shows in the space kept for the reply until an answer is tapped; the reply then takes its place, so nothing moves. Tapping Next without an answer still highlights it in blue. iPhone SE in Safari keeps the 3.87 behaviour (the reply space is under the bottom bar there).
- "No" replies: a round amber "!" icon in place of the red STOP sign.
- Set up NHS login and Cannot sign in: the main link is the same solid blue button inside "What to do" as on the other NHS login help pages.
- Checked: scripts/check_iphone_sizes.py (1,856 checks at 16 sizes: nothing cut off, nothing too wide; only the known team-picker names shortened); no script errors; results, help and side-trip navigation tests give the same results as 3.87; Finish goes to the cover; hint contrast 11.7:1 (light) and 12.2:1 (Dark Mode).
- Build: scripts/make388.py runs scripts/review388/fixes.py.

## Publishing setup – 24 November 2026 (evening)
- The deploy step now waits 15 seconds after the files are uploaded, and tries again up to twice (after 45 and 90 seconds) if GitHub has not registered the upload yet ("Found 0 artifact(s)" / "No artifacts named github-pages"). The guide itself is unchanged (3.87).

## 3.87 – 24 November 2026
- Sign-in check results: the bottom button is always Next and always goes to Section 4 Signing in, whatever the answers. Before, with anything red it said Done and went to Support, and Back from Support then went to "You are signed in" (step 15) because the trail had been reset.
- Get help / Answer / Read more on the results page: Next (or Done) keeps bringing you back to the results; Back too (unchanged, now tested).
- Side trips: the Health Visiting team and Contacts pages (hv, s5-hv, s5-2, s5-gmdp), when opened from a link on a Sign-in check, Signing in or Support page, now have a Done button back to where you were (as the GMDP help page already had). Before, Next from there carried on through Contacts and About this guide. Reached from Contents, Search or in page order they work as before.
- Checked: every results route (all Yes, one No, mixed, all No; every Get help link; every link inside each help page; every question reply link), Contacts in page order and from Contents; 16 iPhone sizes all fit; no script errors; contrast 2,436 text items at WCAG AA.
- Build: scripts/make387.py runs scripts/review387/nav_fix.py.

## 3.86 – 24 November 2026 (live and trial)
- Every page now fits on 16 iPhone sizes, from iPhone SE in Safari (375×548) to iPhone 16 Pro Max on the Home Screen (440×896), including Sign-in check questions after an answer, the results page (all Yes, all No, mixed) and the Health Visiting team finder (contact details and map).
- Sign-in check questions: after Yes or No, the reply was partly or fully hidden behind the bottom bar in Safari on every iPhone except the largest (since 3.78 or earlier). On screens 760 px high and under, the "?" icon now sits on the question's line and "Tap an answer, then tap Next." gives way; on 650 px and under the answer boxes are 44 px. Safety net: if a reply still opens below the bottom bar (iPhone SE in Safari), the page scrolls just enough to show it.
- Sign-in check start page: the compact list also on 701–730 px high screens (iPhone 11/XR in Safari, where question 6 was hidden).
- iPhone SE in Safari (600 px high and under): the location label sits above the title (3.85 drew it over the title); Contents leaves out the Cover/Introduction/Contents tiles and row subtitles; slightly shorter cover photo; NHS login account help, Sign-in check start page and Document control slightly tighter.
- Revision history: the 3.85 line now reads "calmer title boxes" (was "plain page titles").
- Checked: scripts/check_iphone_sizes.py (1,856 checks at 16 sizes: nothing cut off, nothing too wide); every page laid out as in 3.85 on screens 760 px and taller; no script errors; contrast of all 2,436 text items in light and Dark Mode at WCAG AA.
- Known: Health Visiting team picker shows "Ramsbottom, Tottington and North M…" and "Cheadle Hulme and Bram…" shortened (the full name shows in the card under it).
- Build: scripts/make386.py runs scripts/review386/fit_all_iphones.py.

## 3.85 – 24 November 2026 (live and trial)
- Design review, points 1–4 (as chosen in the mock-ups), plus tinted step numbers on How this guide works.
- Title box: calmer – no underline, fainter ABC blocks in the background, a location label in the box ("Section 3", "Your App account · Question 1 of 6", "Installing the App · Step 2 of 7"); the thin coloured strip at the top of the page stays on the cover only.
- One list style everywhere (Contents, Sign-in check start page, Contacts, Support, Your results): a white grouped panel, 44–52 px rows, 30 px icon tiles and grey chevrons.
- List icons as soft tints: pale pink with deep magenta, pale blue with NHS blue, grey for Accessibility.
- Buttons: Begin, Yes and "Stuck?" in one calm blue, with no pulse or glow (cover unchanged).
- Fewer capitals and less bold: in-page labels in sentence case at 15 px semibold; 36 bold words made regular ("child's mother or primary carer" stays bold).
- How this guide works: step numbers as tinted squares.
- Help icons (Who is it for, The issue, Who can help, What to do) stay solid for now.
- Checked: all 23 site checks pass; no script errors; nothing newly cut off (fits the same as or better than 3.84); contrast of all text in light and Dark Mode at WCAG AA.
- Build: scripts/make385.py runs the six scripts in scripts/review385. Not yet chosen: scripts/drafts/shape_spacing_draft.py (point 5) and tinted_help_icons_parked.py.

## Publishing setup – 24 November 2026
- GitHub Actions workflow moved off the deprecated Node.js 20 actions: actions/checkout v4 → v6, actions/configure-pages v5 → v6, actions/upload-pages-artifact v4 → v5, actions/deploy-pages v4 → v5. The guide itself is unchanged (still 3.84).

## 3.84 – 24 November 2026 (live and trial)
- "Troubleshooter" renamed "Sign-in check" everywhere carers see it (Contents, title boxes, section labels, Support menu, search, "Return to the sign-in check").
- Sign-in check start page (option B): "Who should answer" box with a person icon; the six questions as light, one-line rows grouped under Your App account, Your NHS login and Both accounts; "Answer Yes or No. It takes about 2 minutes." On short screens the headings and the time line give way.
- Questions 1 and 2: the No reply reads "Who can help · contact" with the "Your Health Visiting team" link on the next line (two lines, was three).
- Your results: shorter row titles (Who can sign in? · Do you have NHS login? · Can you sign in to NHS login? · Do your details match? · Has your link arrived?) so no row goes over two lines; on short screens all six answered rows now fit (the last was hidden behind the bottom bar).
- Next: a second tap within 450 ms is ignored (a quick double tap turned two pages). From the Home Screen on iPhones with a home indicator, the bottom bar sits higher, above the swipe-up area, so taps near the bottom edge are not lost.
- Checked: no broken links or script errors; every page lays out as in 3.83; nothing newly cut off; contrast of all 2,750 text items in light and Dark Mode at WCAG AA.
- Build: scripts/make384.py runs scripts/review384/changes.py and start_page.py (option B).

## 3.83 – 24 November 2026 (live and trial)
- Dark Mode: the Troubleshooter information box (all six questions) stayed light while its text turned light, so it was almost unreadable; it is now dark navy with light text. Links and the "Who can help" label in the Troubleshooter replies are now light blue.
- Both modes: small labels on the coloured title boxes (Part / Question / Stage / Installing the App) are white instead of pale blue; a Next button waiting for an answer has dark grey text on light grey in Light Mode so it can be read.
- Menus on Apple text sizes: cover (title 28, subtitle 17, labels 12, Start/For families 15, area labels 13), Contents tiles 15, Signing in overview 15, Support menu titles 17, GM Early Years App help 16/15, NHS login help list 17, stage labels 12, section badges 22. Short screens (Safari): GM Early Years App help 15/13 and Your results 15 so no row hides behind the bottom bar; the How this guide works note gives way.
- Wording: "go to Section 5 · Signing in" (wrong since 3.77) → "Signing in"; "(see Section 6 · Contacts)" → "(see Contacts)"; Contacts' team finder says Area.
- Checked: contrast of all 2,750 text items on every page (plus search results, team chosen, Troubleshooter replies) in light and Dark Mode – none below WCAG AA; every page lays out as in 3.82; nothing newly cut off at any test size.

## 3.82 – 24 November 2026 (live and trial)
- Search: the results list can no longer be dragged sideways off the page (it was 8px wider than its box, so iPhone let it scroll sideways); a sideways swipe no longer leaves Search (swipe right counted as Back); GM Early Years App icon in the title box; result snippets no longer start with title-box text ("NHS login Step 5 of 15:") and labels end with a full stop; topic "Contact your Health Visiting team"; greyed-out Next hidden.
- Contents: search button styled like the cover's Search row (green magnifier, Search, red microphone that starts voice search) on a white pill with a shadow; Cover page, Introduction and Contents as a row of tiles; sections grouped under Stage 1 · What you need (2, 3), Stage 2 · How to sign in (4), Stage 3 · Who can help (5, 6).
- Fix: 3.81 cut off the bottom of Contents by 10px on 375×635 screens. Contents now fits at every test size.
- Checked: no broken links or script errors; every page lays out as in 3.81 apart from the Search title; swipe still turns pages elsewhere; Contents links.
- Build: scripts/make382.py runs scripts/review382/search_contents.py (option B).

## 3.81 – 24 November 2026 (live and trial)
- 3.81 published to the live site (from 3.80), bringing 3.80's fixes live too. A text and UX review of every main page, for clearer, calmer wording for frustrated carers.
- Cover: subtitle "A guide to signing in on your iPhone"; Start the guide "One step at a time"; Bury, Rochdale and Stockport as soft labels (no border, not tappable) with a map pin before "For families in"; no greyed-out Back. Version kept.
- Introduction: example of the "one small detail" (a mobile number that does not match); "Tip: read this guide on another screen"; a line for carers with only their iPhone. Contents: short lines under Troubleshooter, Support and Contacts; How this guide works in its own card. How this guide works: the three stages use the same names as the Stage markers, plus a note that the stage is shown at the top of each page.
- Contact your Health Visiting team: title matches Contents; "Choose your area, then your team"; "Locality" → "Area"; every team says what to say when calling.
- Signing in (18 → 16 pages): "You will need" lists the Activation Link text; restart steps say how; help if the text cannot be found; clearer titles (Enter your email and password; Wait for / Enter the security code; Get / Wait for / Enter your App code); "Two different codes" box; don't tap the code message; TAP chips on steps 7 and 12; "Not your number?" links to the team finder; the two Helpful tip pages folded into steps 12 and 13 ("Stuck on this screen?" → Support, no section number).
- Support: "What do you need help with?"; the NHS login and App cards no longer overlap (App codes on the App card); NHS logo on the NHS login card. Contacts: team icon for Your Health Visiting team; plainer "For:" lines; GMDP email address breaks after the @.
- Accessibility: "Other formats" box; "you can ask for it in…"; email as a button; "Text too small?" tip. About this guide: "You do not need these pages to sign in." Accessibility statement: "Accessibility statement · N of 4" marker; GOV.UK compliance wording; clearer screenshots issue. Privacy: NHS login and the App have their own privacy notices; "GMDP Support Team".
- Page counters recomputed: 83 pages (Signing in 16). Checked: no broken links or script errors; every page's title box, progress lights, strip and navigation bar in the same place as 3.80; Signing in Back/Next 1–16; Dark Mode.
- Build: scripts/make381.py runs the review patches in scripts/review381.

## 3.80 – 23 November 2026 (trial)
- Fix: after 3.77 renumbered the sections, the Signing in pages lost their slim progress lights (numbered circles ran over "Part N of 3"), their screenshot sizing, the "Tap to enlarge" position and their title box height, while the Support NHS login step pages picked those styles up. 20 style rules picked out Signing in by its label 'Section 5'; they now use a permanent marker on the 18 Signing in pages (data-signin), so renumbering or renaming sections cannot break them again. Checked: all 85 pages lay out exactly as in 3.76 (3.79 differed on 30).
- Support menu order: NHS login account help, GM Early Years App help, Still need help?, Troubleshooter.

## 3.79 – 23 November 2026 (live)
- 3.79 published to the live site (from 3.78): Section 5 renamed Support, Section 6 renamed Contacts, and the Signing in step 13 tip fixed.

## 3.79 – 23 November 2026 (trial)
- Section 5 "Troubleshooting" renamed "Support" and Section 6 "Contact & support" renamed "Contacts": Contents, page titles, section labels and strips (82 + 12), aria labels, Done buttons ("Done – back to Support"), the search "no results" shortcut, the NHS login band on the NHS login Support team page, and the in-text mentions ("see Section 6 · Contacts", "Contact details for every team are in Section 6, Contacts").
- Fix: the Signing in step 13 tip still said "go to Section 6 · Troubleshooting" after the 3.77 renumbering; it now says "Section 5 · Support".

## 3.78 – 23 November 2026 (live)
- 3.78 published to the live site (from 3.76). Brings live the new structure from 3.77 (Troubleshooter as Section 3; About your account and the Checklist removed; Signing in 4, Troubleshooting 5, Contact & support 6) and the Contents fix below.

## 3.78 – 23 November 2026 (trial)
- Contents lists itself: Cover page, Introduction, Contents, How this guide works … (the Contents row uses the list icon and is marked as the current page).

## 3.77 – 23 November 2026 (trial)
- New structure. Contents: Cover page, Introduction, 1 How this guide works | 2 Contact your Health Visiting team (own band) | 3 Troubleshooter (own band) | 4 Signing in to the GM Early Years App | 5 Troubleshooting, 6 Contact & support | Accessibility, About this guide.
- Removed Section 3 About your account (acct, nhs) and Section 4 Checklist (s2, c1–c4, sum) – the Troubleshooter replaces them – and their script references (Checklist reset, summary count, answer dots, question alignment).
- The Troubleshooter (ts, ts1, ts1b, ts2–ts5, tsum) moved straight after Contact your Health Visiting team as Section 3 (labels, strip, aria label). Signing in is now Section 4, Troubleshooting 5, Contact & support 6 (labels, badges, aria labels, "see Section 6" mentions).
- Back / Next: Contact your HV team → Troubleshooter; Troubleshooter Back → Contact your HV team; Signing in Back → Troubleshooter results. Results Next goes to Signing in (all clear) or Troubleshooting (something to sort out) as before.
- Activation Link "When you have your link": "Return to the Troubleshooter – answer question 6, then follow the sign-in instructions."
- How this guide works: step 1 now "your Health Visiting team, then the Troubleshooter's 6 quick Yes or No questions".
- Page counters recomputed: 85 pages (Welcome 3, 1, 1, Troubleshooter 8, Signing in 18, Troubleshooting 41, Contact & support 5, About this guide 8).
- Checked: every internal link has a target; nothing refers to the removed pages; clicking Next from the cover runs cover → intro → contents → how → hv → Troubleshooter → results → Signing in; every Contents row opens the right page; Back links at every join; no script errors. validate_site.py now expects the Troubleshooter instead of the Checklist.

## 3.76 – 23 November 2026 (live)
- 3.76 published to the live site (from 3.51). Brings live all changes in 3.52–3.76: the Troubleshooter reworked into information boxes and Question windows (clearer titles, Does that make sense? on questions 1–2, Who can help / STOP replies lined up with the answers, same-size reply boxes, nothing moves when an answer is tapped, every question in the same place), who should answer at the top of the start page, question 5 version B (name, NHS number, mobile number and email address), Apple text sizes, shorter wording for 375-wide iPhones, and results rows showing the question title only.

## 3.76 – 23 November 2026 (trial)
- Troubleshooter results: each row shows only the question title (the second line, e.g. "Read who can access the account", "You need an NHS login account", "Not answered yet", is hidden), so every row is at most three lines. The icon and button (Get help / Read more / Answer) still show the result. The page now fits without scrolling on a 375-wide iPhone from the Home Screen even with all six answers needing help.

## 3.75 – 23 November 2026 (trial)
- Fix for iPhones that show the guide 375 points wide (iPhone 11 with Display Zoom, X/XS/11 Pro, 12/13 mini), opened from the Home Screen: question 5 now reads "Did you give your Health Visiting team these same details?" (two lines; it was three, which made every question reserve three lines) and question 2's Yes reply "Only the account holder can access the account." (two lines; it was three, which made every reply box three lines tall). Fit tests now subtract the status bar (Home Screen) as well as Safari's bars. 375-wide Home Screen: 37 pt over → 5 pt over.

## 3.74 – 23 November 2026 (trial)
- Troubleshooter titles (also start page list, results page and data-title): 1 "Who is the account for?", 2 "Who can sign in to the account?", 3 "Do you have an NHS login account?", 4 "Can you sign in to your NHS login account?", 5 "Are your details the same in both accounts?", 6 "Has your Activation Link arrived?". The title box is the same size for one- and two-line titles, so nothing moves.
- Information boxes have two short sections under a thin line: 1 Who it is for / If it is for the wrong person; 2 Who can access it / How they sign in; 3 What you need ("You need to have set up your own NHS login account. You use it to sign in to the GM Early Years App.") / Who must set it up (the account holder); 4 Signing in / Whose NHS login (the account holder's); 6 How it arrives / What it does. Everything still lines up on all six questions (375, 390, 430 wide); at 430 wide question 3's box sets the shared height (+6 px on every question).

## 3.73 – 23 November 2026 (trial)
- Troubleshooter questions 1–6: the ? QUESTION label, the question, "Tap an answer, then tap Next.", the Yes and No answer boxes and the reply boxes are in exactly the same place on every question (tsAlign now shares .ts-info, .ts-qa, .radios and .ts-replies; hint spacing the same on all six). Checked after Yes and after No at 375, 390 and 430 wide. Questions with a one-line question have a line's space before the hint. (3.72 did not deploy – GitHub Pages artifact error – and is included here.)

## 3.72 – 23 November 2026 (trial)
- Questions 1–2 No reply: the NHS logo is placed exactly like the green tick (absolute, 8 px in, centred top to bottom), so its centre lines up with the answer circles, and WHO CAN HELP / Contact Your Health Visiting team starts where the answer text starts. Replaces the negative-margin layout, which could render differently on iPhone.

## 3.71 – 23 November 2026 (trial)
- Troubleshooter start page: "Please answer as the child's mother or primary carer (the account holder)." now comes first; "Answer Yes or No. It takes a minute or two." stays at the end.
- Questions 1–6: the Question window starts at the same height on every page, and every Yes / No reply box is the same size (tsAlign shares .ts-info and .ts-replies heights across the six); nothing moves when an answer is tapped (checked at 375, 390 and 430 wide).
- Question 1: "In this guide, we call this person the account holder." joins the first sentence. Questions 1–2: "Does that make sense?" / "Yes, that makes sense" / "No, I'm not sure".
- Question 3: "NHS login confirms who you are." joins the first sentence; Who can help window removed; No answer "No, I do not have NHS login" (one line, like Yes); Yes reply "You will use it to sign in to the GM Early Years App."
- Question 4: new layout; Who can help removed; Signing in: "You need to be able to sign in to your own NHS login account before you can use the GM Early Years App."; Yes "You can use NHS login to sign in to the GM Early Years App."; No (STOP) "The NHS login Support team can help. See Cannot sign in."
- Question 5: new layout, version B – What must match: name, NHS number, mobile number and email address; question "Did you give your Health Visiting team the same details you use for NHS login?"; answers "Yes, they are the same" / "No, or I'm not sure"; Yes "Your details should match, so you can sign in."; No (STOP) "Your details must match to sign in. See Details do not match."
- Question 6: new layout; How it arrives; Yes "You have your Activation Link."; No (STOP) "You need it to sign in. See Activation Link not received."
- Apple text sizes: start page list and end line 17 (Body), list numbers 15 (Subheadline), results heading 17 (Headline). All Troubleshooter text is now on Apple's scale.

## 3.70 – 23 November 2026 (trial)
- Question 3 titled "Do you have NHS login?" (one line; "Do you have an NHS login?" took two), also in the start page list and on the results page. What you need: "You can only sign in to the GM Early Years App with your own NHS login account." Laid out like questions 1–2 (question window straight under the information, no gap under the question, reply slot kept so nothing moves). Yes: "You need your own NHS login to use the GM Early Years App." No (STOP): "You need one to use the GM Early Years App. See Set up NHS login." Both two lines on every iPhone. Who can help window kept for now.
- Questions 1–3: reply icons sit in the middle of their box; a chosen answer turning bold no longer changes its height.

## 3.69 – 23 November 2026 (trial)
- Question 2 (Who will be able to access the account?) laid out exactly like question 1: Who can help window removed; question window straight under the information; no space under the question; reply slot kept so nothing moves; Yes "Only the account holder can access the GM Early Years App account." (two lines on every iPhone); No is the NHS logo, WHO CAN HELP and "Contact Your Health Visiting team" (link); icons and text in line with the answers.

## 3.68 – 23 November 2026 (trial)
- Question 1 No reply: only the NHS logo, WHO CAN HELP and "Contact Your Health Visiting team" (link to Contact your Health Visiting team; Back returns to question 1).

## 3.67 – 23 November 2026 (trial)
- Question 1 replies: Yes (green tick) is "The account is set up for the child's mother or primary carer." on two lines, no heading; No (blue i) is the information, then WHO CAN HELP / Your Health Visiting team with the NHS logo, no heading. Reply icons, the NHS logo and the "Please tap an answer" reminder icon sit in line with the answer circles; all reply text starts where the answer text starts.

## 3.66 – 23 November 2026 (trial)
- Question 1 (About your account): the question window sits straight under "Who it is for" (question 1 no longer shares heights with questions 2–6); no space between the question and "Tap an answer, then tap Next."; the reply slot is kept from the start (Yes reply, No reply and "Please tap an answer" share it), so nothing moves when an answer is tapped.

## 3.65 – 23 November 2026 (trial)
- Question 1 (About your account): Who can help window removed (the question window keeps its place). The No reply (blue) now ends with "Who can help: Your Health Visiting team" in place of its link; the results page still links to the help page. Yes reply (green) unchanged.
- Questions 1–4: question windows slightly tighter (answer buttons 48 px, above Apple's 44) so both replies fit on a 390 × 844 iPhone.

## 3.64 – 23 November 2026 (trial)
- Troubleshooter questions: "Here is how it works." removed.

## 3.63 – 23 November 2026 (trial)
- Question 1 titled "About your account" (was "Who will be set up with an account?"), also in the start page list and on the results page.
- Questions 1–4: the question, hint, answers and the Yes / No reply sit together in their own "Question" card (slate edge, ? icon), styled like the information cards above it.

## 3.62 – 23 November 2026 (trial)
- Troubleshooting: "Who will be set up with an account" and "Partner's details used" lose their Still stuck? bar; "Only the account holder can access" opens with "Here is how it works."
- Troubleshooter questions 1–4 laid out like the help pages: "Here is how it works.", then an information card (what to know, then who can help), then the question. Replies after Yes / No now say what the answer means, keeping the existing help links.
- Question 4 titled "Can you sign in to NHS login?" (was "Do you have NHS login?"), also in the start page list and on the results page; its subheading removed.

## 3.61 – 22 November 2026 (trial)
- Question 3 titled "Do you have an NHS login?" (was "NHS login account"), also in the start page list and on the results page; subheading removed; body "You need your own NHS login account to use the GM Early Years App. NHS login confirms who you are."; answers "Yes, I have an NHS login account" / "No, I have not set up an NHS login account".

## 3.60 – 22 November 2026 (trial)
- Question 5 (Do your details match?): subheading removed; body "Your GM Early Years App account must use the same contact details as your NHS login account."; question "Do both accounts use the same contact details?". Example card unchanged.

## 3.59 – 22 November 2026 (trial)
- Question 2 titled "Who will be able to access the account?" (was "Who has access?"), also in the start page list and on the results page; subheading removed; body "Only the account holder (the child's mother or primary carer) can access the GM Early Years App account that has been set up for them."; question "Is it clear that only the account holder can access the GM Early Years App account?".

## 3.58 – 22 November 2026 (trial)
- Question 1 titled "Who will be set up with an account?" (was "About your account"), also in the start page list and on the results page; its subheading is removed, leaving the explanation as the body.

## 3.57 – 22 November 2026 (trial)
- Question 1 (About your account): subheading "Who will be set up with an account?"; explanation is one paragraph ("Your Health Visiting team sets up a GM Early Years App account for the child's mother or primary carer. In this guide, we call this person the account holder."); question "Is it clear who will be set up with a GM Early Years App account?".

## 3.56 – 22 November 2026 (trial)
- Question 2 (Who has access?): the warning "A partner or family member cannot access the account." is removed.

## 3.55 – 22 November 2026 (trial)
- Question 4 titled "Do you have NHS login?" (was "NHS login access"; "Do you have an NHS login?" took two lines on a 375-wide iPhone), also in the start page list. The "Not sure? Try it on the NHS website / Try signing in" box is removed.

## 3.54 – 22 November 2026 (trial)
- Question 2: warning reads "A partner or family member cannot access the account." (one line shorter). The question still sits lower because question 4's explanation is the tallest; see notes/overflow-to-fix.md.

## 3.53 – 22 November 2026 (trial)
- Question 2: subheading "Who will be able to access the account?"; text "Only the account holder can access the GM Early Years App account that has been set up for them."

## 3.52 – 22 November 2026 (trial)
- Who will be set up with an account: What to do reads "If an account has been set up for the wrong person, please contact your Health Visiting team.", followed by the Find your Health Visiting team button.

## 3.51 – 22 November 2026 (live)
- 3.51 published to the live site (from 3.32). Brings live all changes in 3.33–3.51: NHS login account help and GM Early Years App help (Common sign-in problems merged), the reworked Troubleshooter (6 questions, help links on every No, account names spelled out), renamed help pages, and the fix for "That is clear" on the No answers to questions 1 and 2.

## 3.51 – 22 November 2026 (trial)
- Question 1 titled "About your account" (start page list and Your results too). Subheading "Who will be set up with an account"; text "Your Health Visiting team sets up a GM Early Years App account for the child's mother or primary carer." then "In this guide, we call this person the account holder."; question "Is it clear who will be set up with an account?". No: "Please see Who will be set up with an account for more information."
- Help page renamed "Who will be set up with an account" (title, GM Early Years App help card, Your results link text).

## 3.50 – 22 November 2026 (trial)
- Troubleshooter always names the account: "the GM Early Years App account" or "your NHS login account" (start page, questions 1-6, question 5's label, question 6's No message). Question 1's title stays "Who is set up with an account?" to keep it short; its question already names the GM Early Years App account.

## 3.49 – 22 November 2026 (trial)
- Troubleshooter review fixes. Questions 3 and 4 use "you" ("Do you have an NHS login account?", "Can you sign in to NHS login?"). Question 4 explains: "You sign in to the App with the same email address and password as your NHS login."
- Every No on questions 3-6 says what it means and links straight to its help page: Set up NHS login, Cannot sign in, Details do not match, Activation Link not received. Done on those pages returns to the question.
- Your results (hidden summary lines): "All six checks are done"; Yes lines match the questions; "you" wording.

## 3.48 – 22 November 2026 (trial)
- Question 2: "In this guide, we call this person the account holder." replaced by a warning, "A partner or family member cannot sign in to the account." No reads "See Only the account holder can access for help." (two lines). Compact messages; fits at every size except 360×640.

## 3.47 – 22 November 2026 (trial)
- Troubleshooter: question 3 "Is this you?" removed. Six questions: after "Who has access?" comes "NHS login account". Start page list ("6 quick questions"), steppers, question numbers, Your results (the Account holder row) and the page code updated. Section 6 has 49 pages.
- The help page "Only the account holder can access" is still reached from question 2.

## 3.46 – 22 November 2026 (trial)
- Help page renamed "Only the account holder can access" (title, GM Early Years App help card, question 2's No link: "Please see Only the account holder can access for more information.").
- On that page, What to do ends "ask your Health Visiting team", followed by the Find your Health Visiting team button. The "Still stuck? Get help" bar is removed.

## 3.45 – 22 November 2026 (trial)
- GM Early Years App help, new order: Who is set up with an account; Only the child's mother or primary carer can access; Partner's details used; Details do not match; Activation Link issues; How to install the App; Add to Home Screen.

## 3.44 – 22 November 2026 (trial)
- Question 2: subheading "Who will be able to access the account?"; Yes "Yes, the child's mother or primary carer"; No "Please see Only the child's mother or primary carer can access for more information." with a link to that page.
- Help page "A partner is signing in" renamed "Only the child's mother or primary carer can access"; its card line reads "Not a partner or family member".
- No layout fitting in this build; pages that scroll are listed in notes/overflow-to-fix.md.

## 3.43 – 22 November 2026 (trial)
- Question 1: No shows "Please see Who is set up with an account for more information." The page name links to that help page; its Back and Done return to question 1 with the answer kept.
- The help page "Who the account is for" is renamed "Who is set up with an account" (title, GM Early Years App help card, Your results row).

## 3.42 – 22 November 2026 (trial)
- Question 1: Yes shows "Yes, the child's mother or primary carer" (was "That is clear").

## 3.41 – 22 November 2026 (trial)
- Question 1 is titled "Who is set up with an account?" (was "Who is the account for?"), also in the start page list. Its second line reads "In this guide, we call this person the account holder." On the iPhone SE the title is set slightly smaller so it stays on one line.

## 3.40 – 22 November 2026 (trial)
- Troubleshooter start page: after the list, "This troubleshooter should be answered by the child's mother or primary carer, not a partner or family member." "Answer Yes or No. It takes a minute or two." stays at the end. List rows a little tighter. Scrolls slightly on the smallest iPhones (agreed for now; the page will be cut down).

## 3.39 – 22 November 2026 (trial)
- Who the account is for: new line "In this guide, we call this person the account holder." What to do now reads "The account holder signs in with their own NHS login. Not sure? Ask the team." On the smallest screens "Still stuck?" gives way so the page does not scroll.

## 3.38 – 22 November 2026 (trial)
- Who the account is for: "Your Health Visiting team creates the GM Early Years App account for the child's mother or primary carer." (was "the App account").

## 3.37 – 22 November 2026 (trial)
- GM Early Years App help: all seven topic cards use the GM Early Years App colours (four were blue).

## 3.36 – 22 November 2026 (trial)
- Question 7: subheading "Your Activation Link", so it no longer repeats the question.

## 3.35 – 22 November 2026 (trial)
- Question 2 (Who has access?): Yes says "You are the account holder".
- Question 3 (Is this you?): No ("No, I am a partner or relative") says "Only the account holder can sign in to the account".
- Question 4 (NHS login account): subheading "An NHS login account is needed"; explanation "The account holder signs in to the GM Early Years App with their own NHS login account." Yes says "The account holder has an NHS login account"; No says "The account holder needs an NHS login account".
- Question 7: subheading "Have you received your Activation Link?" (was "Sent to you by text message").
- Your results wording matches.

## 3.34 – 22 November 2026 (trial)
- Question 1 asks "Is it clear who has been set up with a GM Early Years App account?" The explanation adds "This troubleshooter should be answered by the child's mother or primary carer, not a partner or family member."
- New page in GM Early Years App help: "Who the account is for", in the same style as "A partner is signing in". Question 1's Read more on Your results now opens it.
- Fix: since 3.31, the No answers on questions 1 and 2 said "That is clear". They now say "That is OK. We will help."
- Section 6 has 50 pages.

## 3.33 – 22 November 2026 (trial)
- Troubleshooting: "NHS login account issues" is now "NHS login account help" (menu, page title and the NHS login band).
- "GM Early Years App issues" is now "GM Early Years App help".
- "Common sign-in problems" is merged into GM Early Years App help. All six topics use cards with a title and a short explanation underneath. Details do not match, Partner's details used and A partner is signing in now go Back and Done to GM Early Years App help.
- Section 6 has 49 pages.

## 22 November 2026 – guide version 3.32 is live (Troubleshooter; Contents after the Introduction)

- **Troubleshooter live** (trials 3.23–3.31): Troubleshooting menu → Troubleshooter → seven questions → Your results, with Get help / Read more links that come back to the results.
- **Contents (with Search) back in the route**, straight after the Introduction: Cover → Introduction → Contents → How this guide works.
- **Questions 4 and 5 ask about the child's mother or primary carer**, like questions 1–3: "NHS login account" – "Does the child's mother or primary carer have an NHS login account?"; "NHS login access" – "Can the child's mother or primary carer sign in to NHS login?". Results say "They have NHS login", "They can sign in".
- Also live from the trials: section badges level with the title, pressed state on taps, results traffic-light badge, example card on Do your details match?, Checklist questions that stay in place.
- Checked at all sizes; no script errors. Offline copy renamed `ey-guide-v3.32`. Built by `scripts/make332.py`.

## 22 November 2026 – guide version 3.31 on the trial page only (/preview/)

- Troubleshooter focuses on who can **access** the account. Q1 asks "Is it clear who the GM Early Years App account is for?". Q2 "Who has access?" / "Account access" / "Only the child's mother or primary carer can access the account that has been set up for them." / "Is it clear only the child's mother or primary carer can access it?". Q5 "NHS login access" / "Used to sign in to the App" / "NHS login is used to access the GM Early Years App account." / "Can the mother or primary carer sign in to NHS login?" (Try signing in kept).
- Titles and questions worded to fit on one / two lines ("Who can access the account?" and "Can you access NHS login?" wrapped to two lines on most iPhones). Checked at 7 sizes: positions identical, everything fits. Built by `scripts/make331.py`.

## 22 November 2026 – guide version 3.30 on the trial page only (/preview/)

- **Troubleshooter: seven questions.** New question 3 "Is this you?" ("Are you the child's mother or primary carer?") so a partner is still found after the two "is it clear" questions.
- **Kinder "not sure"** on questions 1 and 2: blue "That is OK. We will help." message, amber light instead of red, and on the results a blue "i" with **Read more** (About your account / A partner is signing in).
- **Question 5 Can you use NHS login?**: "Can you access NHS login?" with a Tip box "Not sure? Try it on the NHS website." and a **Try signing in** button (opens www.nhs.uk/nhs-app/account/ in a new tab; the validator now allows that page).
- **Answer messages in one style**, one line each.
- **Checklist questions (c1–c4) line up** too: the question and answers sit in the same place on all four pages on every size (they moved on the iPhone SE). The alignment code handles both sets of questions.
- Checked at all 13 sizes: positions identical, everything fits, results and links correct; no script errors. 94 pages. Comparison page lists the new questions and the Checklist. Built by `scripts/make330.py`.

## 22 November 2026 – guide version 3.29 on the trial page only (/preview/)

- Troubleshooter questions 1–4 say exactly who and what: Q1 "Is it clear that the account is for the child's mother or primary carer?"; Q2 "Only the child's mother or primary carer" (a partner or relative cannot sign in for them; we call this person the account holder) and "Is it clear that only the child's mother or primary carer can sign in?"; Q3 "The GM Early Years App uses an NHS login account to sign you in."; Q4 "Can you access your NHS login account?" with email address and password, a Tip box, and "Can you sign in to your NHS login account?". Results rows 1–2 follow (Get help: About your account / A partner is signing in).
- Checked at 8 sizes: positions identical on all six questions; everything fits. Built by `scripts/make329.py`.

## 21 November 2026 – guide version 3.28 on the trial page only (/preview/)

- **Introduction**: back to the original (the conversation mock-up is withdrawn), with "You are not alone, and it is not your fault." on its own line in bold.
- **Troubleshooter: six questions**, short titles that fit on one line: Who is the account for? · Who can sign in? · Do you have NHS login? · Can you use NHS login? · Do your details match? · Has your link arrived? Which system each is about shows in colour under the title box (GM Early Years App / NHS login / NHS login and the App).
- **Clearer wording** on each question: a subheading that gives the answer, one or two short plain sentences, then the question. Results have six rows (Get help: A partner is signing in, Partner's details used, Set up NHS login, Cannot sign in, Details do not match, Activation Link issues).
- Comparison page list updated. Checked: positions identical on all six questions, fits at all sizes checked, results and Get help links correct; no script errors. 93 pages. Live stays at 3.26. Built by `scripts/make328.py`.

## 21 November 2026 – comparison page (/compare/)

- New page `compare/index.html` shows the live guide and the trial side by side at a chosen iPhone size. Pick a page (or use ‹ ›), or tap through either guide: the other follows when the page exists in both; pages only in the trial (the Troubleshooter) show "Not in this version" on the live side. Not linked from the guide; `noindex`.

## 21 November 2026 – guide version 3.27 on the trial page only (/preview/): mock-ups

- **Introduction as a conversation**: the reader's words on the right ("I'm having trouble signing in…", "I have tried before, and it did not work."), the guide's replies on the left with the App icon ("You are not alone, and it is not your fault.", "It usually comes down to one small detail. We will find it together, one step at a time."), appearing one after another. On shorter screens the second-screen tip becomes one line.
- **Section badges** a little smaller and lower so the number sits level with the title's last line (option C of three compared).
- **Troubleshooter questions**: a subheading states the answer first (e.g. "The child's mother or primary carer"), then each point on its own line. "Tap an answer, then tap Next" always shown (not on the iPhone SE in Safari). The explanation and question areas are the same height on all five pages, so the question and the Yes / No answers stay in exactly the same place. A checklist rule that gave every paragraph three lines' height is switched off here. Answer messages are one line; some answers and messages are shorter so they fit on one line.
- **Do your details match?**: the example is a clear "See an example · Tap here" card with a gentle glow.
- **Your results**: a traffic-light badge in the title box (green tick, amber "!", grey while unanswered); the title box keeps the guide's colours.
- **Quicker-feeling taps**: buttons, answers, cards and links show a pressed state the moment they are touched; pages fade in faster.
- Checked at all 13 sizes; no script errors. Live stays at 3.26. Built by `scripts/make327.py`.

## 21 November 2026 – guide version 3.26 is live (section badges; Contents in page order)

- **Section badges** (from trial 3.25): each section's opening page has its Contents icon in a white badge on the right of the title box; Signing in shows the App's ABC block icon. Hidden on the shortest and narrowest screens.
- **Contents in page order** (from trial 3.24): Contact & support, Accessibility, then About this guide (book icon instead of 8).
- Built from live 3.22 by `scripts/make326.py`. The Troubleshooter (trial 3.23) is not in the live version; the trial page stays at 3.25. Offline copy renamed `ey-guide-v3.26`.

## 21 November 2026 – guide version 3.25 on the trial page only (/preview/): section badges (mock-up)

- The title box of each section's opening page has a badge on the right with its Contents icon, so people can see where they are: Introduction (i), How this guide works (1), How to contact your HV team (2), About your account (3), Run through the Checklist (4), **Signing in (the App's ABC block icon)**, Troubleshooting (6), Contact & support (7), Accessibility (its icon), About this guide (book).
- Same white circle as the Troubleshooter and NHS login Support badges. Hidden on the shortest screens (600 px tall or less) and the narrowest (under 370 px wide), where titles need the room; no title gains an extra line anywhere.
- Includes 3.23 (Troubleshooter) and 3.24 (Contents order). Live stays at 3.22. Built by `scripts/make325.py`.

## 21 November 2026 – guide version 3.24 on the trial page only (/preview/)

- **Contents in page order**: 7 Contact & support, then **Accessibility**, then **About this guide**, which now has an open-book icon instead of the number 8 (the pages run Contact & support → Accessibility → About this guide).
- About this guide is no longer numbered elsewhere: page strips say "About this guide" (was "Section 8 · About this guide").
- Includes the 3.23 Troubleshooter. Checked: Contents and About this guide fit at the small, narrow and large sizes. Live stays at 3.22. Built by `scripts/make324.py`.

## 21 November 2026 – guide version 3.23 on the trial page only (/preview/): Troubleshooter

- **Troubleshooting** has a new first card, **Troubleshooter** ("Find out what is stopping you"), in the App colours.
- The Troubleshooter brings together About your account, Your account details and the Checklist, in the checklist format: one question per page, Yes or No, the progress LEDs, and a results page.
  1. Who has the account? (Are you the child's mother or primary carer?)
  2. Who can sign in? (Only the account holder, with their own NHS login. Do you have your own NHS login account?)
  3. Can you use NHS login?
  4. Do your details match? (with the account details example: a small preview; tap to see the whole example)
  5. Has your link arrived?
- **Your results**: a tick for each Yes, and a Get help button for each No (A partner is signing in, Set up NHS login, Cannot sign in, Details do not match, Activation Link issues). All Yes: Next goes to Signing in. Any No: Done goes back to Troubleshooting. Get help pages come back to the results.
- Begin starts with a clean set of answers; the Checklist keeps its own answers.
- On smaller iPhones the "Help from" lines on the Troubleshooting cards give way so the menu fits; on the results page the explanation under each problem gives way. Checked at all 13 sizes, light and dark; no script errors. 92 pages. Live stays at 3.22. Built by `scripts/make323.py`.

## 21 November 2026 – guide version 3.22 is live

- The trial versions 3.17, 3.18, 3.19 and 3.22 are now live: cover without "Help with a problem"; Search by speaking (cover microphone, search-box microphone always shown); "Step-by-step help to sign in" under Start the guide; Start opens the calmer Introduction; How this guide works says what will happen; Your roadmap removed (85 pages); Section 2 title "How to contact your HV team". Trials 3.20 and 3.21 were not used.
- Offline copy renamed `ey-guide-v3.22`.

## 21 November 2026 – guide version 3.22 on the trial page only (/preview/); replaces trials 3.20 and 3.21

- Contact your HV team finder put back as it was in 3.19 ("Find your team's contact details:", Locality and Health Visiting team side by side).
- Section 2 page title mock-up: **"How to contact your HV team"** (was "Contact your HV team"). It fits the title box on every iPhone, but on 375-wide screens and smaller (SE, mini, 12/13 Home Screen, 320/360) it goes onto two lines; one line on 390-wide and larger. Built from 3.19 by `scripts/make322.py`. Live stays at 3.16 until approved.

## 21 November 2026 – guide version 3.21 on the trial page only (/preview/); replaces trial 3.20

- 3.20's two steps one under the other made Contact your HV team too long with the **Map** chosen (the map shrank to about 100 px on small iPhones and the page still scrolled). 3.21 keeps the new lead line, "If you need to contact your Health Visiting team, you can find their contact details below.", and puts **1 Locality** and **2 Health Visiting team** back side by side. Same on Section 7 · Contact your HV team.
- The page re-fits when a choice changes; "Tap the contact number to call" gives way if the screen is too short.
- Checked: both pages at all 13 sizes with Contact details and with Map chosen; nothing scrolls. The map is about 20 px shorter than on the live version because the lead line is now two lines. Built from 3.19 by `scripts/make321.py`. Live stays at 3.16 until approved.

## 21 November 2026 – guide version 3.20 on the trial page only (/preview/)

- **Contact your HV team** (Section 2, and the same finder in Section 7): lead line now "If you need to contact your Health Visiting team, you can find their contact details below." The two choices are steps, one under the other: **1 Choose your area**, **2 Choose your Health Visiting team** (was Locality / Health Visiting team side by side). The team list says "Choose your area first" until an area is chosen.
- When a team is chosen, the page re-fits: on shorter screens the lead line and "Tap the contact number to call" give way so the contact card fits without scrolling.
- Checked: both pages at all 13 sizes, before and after choosing a team; no script errors. Live stays at 3.16 until approved. Built by `scripts/make320.py`.

## 21 November 2026 – guide version 3.19 on the trial page only (/preview/)

- **Cover**: Start the guide now has a second line, "Step-by-step help to sign in", so it matches Search ("Type or say what you need"). Checked: cover fits at all 13 sizes, light and dark. Includes 3.17 and 3.18. Live stays at 3.16 until approved. Built by `scripts/make319.py`.

## 21 November 2026 – guide version 3.18 on the trial page only (/preview/): a calmer start

- **Start opens the Introduction** (cover Start button and "Start the guide"), not Contents. Contents stays in the bottom bar.
- **Introduction**: "You are not alone, and it is not your fault." plus "If you have tried before and it did not work, it usually comes down to one small detail. This guide will help you find it, one step at a time." The "Need help now? Go to Troubleshooting" link is removed, so people are led through the questions.
- **How this guide works** now says what will happen: "You do not need to work out what is wrong. This guide does that with you." Then 3 parts: check what you need, sign in one step at a time, get the right help.
- **Your roadmap page removed** (How this guide works now does its job). Path: Cover → Introduction → How this guide works → Contact your HV team → About your account → Checklist. 85 pages.
- Includes 3.17 (cover without Help with a problem; Search by speaking). Checked: start path forwards and back, fit at all 13 sizes in light and dark, no script errors. Live stays at 3.16 until approved. Built by `scripts/make318.py`.

## 21 November 2026 – guide version 3.17 on the trial page only (/preview/)

- **Cover**: "Help with a problem" removed, so Start leads people through the questions instead of asking them to guess what is wrong. The Search row now says "Type or say what you need" and has a round microphone button. Tapping it opens Search and starts listening.
- **Search page**: the microphone in the search box is always shown. Where Safari cannot listen (for example from the Home Screen), tapping it opens the keyboard and says "Now tap the microphone at the bottom of your keyboard". A web page cannot switch on the keyboard microphone itself.
- Checked: cover and Search fit at all 13 sizes, light and dark; voice search tested with and without Safari speech; no script errors. Live stays at 3.16 until approved. Built by `scripts/make317.py`.

## 21 November 2026 – guide version 3.16 is live (GM Early Years App issues: Activation Link issues first)

- **Troubleshooting > GM Early Years App issues** now lists Activation Link issues first, How to install the App second and Add to Home Screen third. The two Activation Link issues pages moved to just after the menu, so the page numbers follow the same order (Troubleshooting pages 24–25; How to install the App now starts on page 26).
- Checked every Troubleshooting topic again: all 14 topics end with Done back to their menu, the four Troubleshooting choices end with Done back to Troubleshooting, and Troubleshooting's Next goes on to Section 7. No script errors. Offline copy renamed `ey-guide-v3.16`. Built by `scripts/make316.py`.

## 20 November 2026 – guide version 3.15 is live (Troubleshooting choices go back to the Troubleshooting menu)

- **NHS login account issues, GM Early Years App issues, Common sign-in problems**: Next now says **Done** and goes back to the Troubleshooting menu (in 3.14 it went sideways to the next menu).
- **Still need help?**: Next now says **Done** and goes back to Troubleshooting, or to the page whose Get help link you tapped (was: straight on to Section 7).
- **Troubleshooting menu**: Next goes on to Section 7 · Contact & support (was: NHS login account issues), so reading straight through still reaches the end and nothing loops. Back from Troubleshooting goes to where you were before it (for example the cover).
- Checked: 13 click-through routes (each choice, the NHS login walk-through, the install steps, Get help from a topic, from the cover, the Checklist summary, Search, opened directly, end of Signing in); no script errors. Offline copy renamed `ey-guide-v3.15`. Built by `scripts/make315.py`.

## 20 November 2026 – guide version 3.14 (sent for review, published with 3.15): all Troubleshooting topics go back to where you chose them

- Review of the other Troubleshooting pages found the same run-on in two more menus. **NHS login account issues**: its 8 topics ran into each other, and the last one ran into GM Early Years App issues. **Common sign-in problems**: its 3 topics ran into each other, and the last one ran into Still need help?. The last page of every topic now has **Done**.
- **Done goes back to where you chose the topic**: the menu, or the Checklist summary or Search if you came from there. If the page was opened directly, Done opens the topic's menu. This also fixes 3.13, where Back on the menu after Done stepped back into the topic you had just finished.
- **Menus no longer run into their first topic** (that made a loop now that topics return to the menu). Next on a menu goes to the next menu: Troubleshooting → NHS login account issues → GM Early Years App issues → Common sign-in problems → Still need help? → Section 7.
- Checked: clicked through 10 routes (each menu, the NHS login walk-through, the install steps, from the Checklist summary, from Search, opened directly, arrow keys); no script errors. Offline copy renamed `ey-guide-v3.14`. Built by `scripts/make314.py`.

## 20 November 2026 – guide version 3.13 is live (GM Early Years App issues: back to the menu)

- **Troubleshooting > GM Early Years App issues**: each choice is a separate topic, so finishing one now goes back to the GM Early Years App issues menu instead of running on into the next topic. On the last page of How to install the App, Add to Home Screen and Activation Link issues the Next button now says **Done** and opens the menu. Back on the first page of each topic also opens the menu.
- The GM Early Years App issues menu and Common sign-in problems now go Back to the Troubleshooting menu. Swipe and the arrow keys follow the same links.
- Checked: clicked through every topic at 3 iPhone sizes; the Done button fits. Offline copy renamed `ey-guide-v3.13`. Built by `scripts/make313.py`.

## 20 November 2026 – guide version 3.12 is live (trial improvements made live + new cover)

- **Everything from the trial is now live**: 3.10 (calmer design: gentler issue icon, reassuring first lines, grey pages with white cards, Part done / You're signed in, Still stuck?, Tap wording, shorter text, new Contents, Introduction and Checklist start) and 3.11 (accessibility statement, Your privacy, contrast fixes).
- **New cover "C3·6 All GMCA"** (David, from the cover mock-ups): solid GMCA slate logo band with the GMCA and Greater Manchester – Doing Digital Differently logos (nothing behind them); photo; white panel with a faint hexagon pattern and the large App icon; "For parents and carers · Version", title and "Help signing in to your account on an iPhone"; three choices with square icons in GMCA colours – Start the guide, Help with a problem, Search; "For families in Bury · Rochdale · Stockport"; Start button in GMCA slate. Dark Mode version. The old blue header is no longer shown.
- Checked: every page at 13 iPhone sizes (nothing needs scrolling), the cover in light and Dark Mode, accessibility check on the cover (no issues), the three choices open the right pages. Offline copy renamed `ey-guide-v3.12`. Built by `scripts/make312.py` (App icon in `scripts/assets/app-icon-cover.png`).

## 20 November 2026 – guide version 3.11 on the TRIAL link only (/preview/); live stays 3.09

- **Accessibility statement** (David): four pages in Section 8 · About this guide (Accessibility statement; Known issues; Feedback and contact; How it was tested), following the GOV.UK sample statement: what carers should be able to do, compliance status (partially compliant until a full independent audit), known limitations, other formats and reporting problems (GMDP Support), EHRC / EASS, and how and when it was checked. The Accessibility page in Section 7 links to it.
- **Your privacy** (David): one page – the guide collects nothing; what you type and choose stays on the iPhone; voice search uses Apple's speech service only when used; the host (GitHub) may keep technical details such as IP addresses.
- **Contrast fixes** from an axe-core check of every page in light and Dark Mode: cover quick links, green Start/Begin/Yes buttons (now #00703c), Dark Mode card headings and "Help from" names, link captions on Contact & support pages; the greyed-out Next is marked `aria-disabled`. Re-check: no failures.
- Checked at 200% zoom and in landscape (pages scroll, nothing cut off) and at 13 iPhone sizes. Guide is 86 pages; About this guide 8. Built by `scripts/make311.py`. `validate_site.py` allows the EASS link.

## 20 November 2026 – guide version 3.10 on the TRIAL link only (/preview/); live stays 3.09

- **Calmer design for frustrated carers** (David, from mock-ups): gentler blue-grey "i" for The issue; a reassuring first line on every Troubleshooting help page; light grey pages with white cards and soft shadows (light mode); "Part 1 done", "Part 2 done – nearly there" and a "You're signed in" finish in Signing in; a **Still stuck?** bar at the bottom of every help page (NHS login pages: Contact NHS login, replacing the duplicate contact button; HV pages: Get help → Still need help?); "Tap" wording everywhere (no "Select"); shorter text (GMDP note, Introduction, Checklist start, Activation Link page).
- **Front of the guide**: cover ("Help signing in to your account on an iPhone", a calm line, quick links Help with a problem / Search); Contents as white cards grouped by stage; Introduction ("You are not alone", second-screen tip as three icon rows, Need help now? link); Run through the Checklist lists the four questions up front.
- When a page would otherwise need scrolling (small iPhones), the extras (reassuring line, Part done line, tips) give way automatically (`fit()` adds `.tight`). Checked: all 82 pages at 13 sizes, nothing needs scrolling; Dark Mode; walk-through cover → checklist summary. Built by `scripts/make310.py`.

## 20 November 2026 – guide version 3.09 is live

- **Better Search** (David): everyday words find the guide's words (log in → sign in, text → message, lost/forgot → forgotten/reset, phone → mobile, download → install, shortcut/desktop → Home Screen, wife/husband → partner …), word endings (signed, changed, codes) and everyday filler words are handled; misspellings are matched to the closest word in the guide ("pasword" → "Showing results for password"); sentences with no page containing every word show the pages with most of them. **Popular topics** buttons under the box (Forgotten password, No Activation Link, Security code, Install the App, Add to Home Screen, Contact your HV team). No results: **Troubleshooting** and **Still need help?** buttons. Revision history and Document control are left out of results.
- **Voice search**: a microphone button in the search box on the website in Safari (Apple's speech service, with the iPhone's own permission prompts; listening shows a red pulsing button). Where voice search cannot run (Home Screen app, Claude app, permission refused) the button is hidden and carers are told to use the microphone on the iPhone keyboard.
- Tested with everyday questions, a simulated speech engine (results, refusal) and at every iPhone size. Offline copy renamed `ey-guide-v3.09`. Built by `scripts/make309.py`. `/preview/` updated to 3.09 too.

## 20 November 2026 – guide version 3.08 is live

- **Add to Home Screen helper** (David): new item **Add to Home Screen** in Troubleshooting > GM Early Years App issues, and a page with numbered steps and pictures of the Safari buttons. The guide shows the right steps for the iPhone: iOS 26 or later (More ••• > Share > Add to Home Screen > Add, with Open as Web App on), or older iPhones (Share > Add to Home Screen > Add). Opened from the Home Screen already, it just says so (green tick). Opened as a downloaded copy or in the Claude app, it asks the carer to open the guide website in Safari, with a button.
- Guide is now 81 pages; Troubleshooting 41. Checked at every iPhone size and in Dark Mode. Offline copy renamed `ey-guide-v3.08`. Built by `scripts/make308.py`. `/preview/` updated to 3.08 too.

## 20 November 2026 – faster updates on iPhones (website only, guide still 3.07)

- `sw.js`: when there is a signal, the guide is now always checked with the website (`cache: 'no-cache'`) instead of possibly using the browser's saved copy, which GitHub Pages lets phones keep for up to 10 minutes. New versions should show the next time the guide is opened (after this change has been picked up once). The offline copy for no signal is unchanged.

## 19 November 2026 – guide version 3.07 is live

- **Checklist progress bar colours** (David): the current question's segment now turns **green for Yes** and **red for No** as soon as an answer is chosen (no need to tap Next), and changes straight away if the answer is changed. Earlier questions stay green (Yes) or red (No), including on the summary. Unanswered: white for the current question, faint for questions to come. Segment size (3.03) and right-hand position (3.04) unchanged. Dark Mode checked.
- Offline copy renamed `ey-guide-v3.07`. Built by `scripts/make307.py`. `/preview/` updated to 3.07 too.

## 19 November 2026 – guide version 3.06 is live

- **How to install the App** (David): the A4 guide "GM Early Years App – How to install the App on a mobile phone (iOS) – Carer Role v1.04" is now inside Troubleshooting > GM Early Years App issues (first item, "How to install the App"), in the Signing in design: an introduction (You will need: Apple ID signed in, internet connection; GMDP Support Team for help), 7 step pages (progress bar, "Installing the App" label, instruction, Tap chip, screenshot 248 wide cropped to the highlighted part, Tap to enlarge), a helpful tip after Step 4 (the button says **Get** the first time, with Face ID / Touch ID / Apple ID password) and an "Installation complete" page linking to Section 5 · Signing in.
- Screenshots from the A4 guide, stored in `scripts/assets/install/`. All Signing in screenshot and step rules now also apply to install pages (`[data-inst]`); Signing in pages are unchanged (checked).
- Guide is now 80 pages; Troubleshooting 40. Checked at every iPhone size: every page fits, the same 10 px above the buttons as Signing in. Offline copy renamed `ey-guide-v3.06`. Built by `scripts/make306.py`. `/preview/` updated to 3.06 too.

## 19 November 2026 – guide version 3.05 is live

- **Troubleshooting: GM Early Years App issues** (David): the "Activation Link issues" card on the Troubleshooting menu is now **GM Early Years App issues** (user icon; tile and left highlight in the GM Early Years App colours; "For issues with access to the app"). It opens a new page, **GM Early Years App issues** (Section 6, page 23 of 30): app title box with a round white user icon, "For issues with access to the GM Early Years App.", and a list in the NHS login account issues style but in the app colours. The first item is **Activation Link issues** (the existing Activation Link pages). More items to follow from David.
- Guide is now 70 pages; Troubleshooting 30. Back/Next, page numbers and Contents counters updated. Checked at every size: no page needs scrolling, nothing else moved. Offline copy renamed `ey-guide-v3.05`. Built by `scripts/make305.py`. `/preview/` updated to 3.05 too.

## 19 November 2026 – guide version 3.04 is live

- **Checklist progress on the right** (David, from mock-up): on the four question pages and the checklist summary, the progress bar and "Question N of 4" now sit on the right-hand side of the title box, so they read differently from "Stage N of 3" on the left of a section's first page. Signing in and the NHS login steps are unchanged (left).
- Checked at 390, 320, 440 and 375×548. Offline copy renamed `ey-guide-v3.04`. Built by `scripts/make304.py`. `/preview/` updated to 3.04 too.

## 19 November 2026 – guide version 3.03 is live

- **Checklist progress bar** (David): now the same size and colours as the Signing in bar. Each of the four segments is the width of one Signing in step segment (so the bar is short, not full width). Colours as Signing in: green for questions answered (Yes or No – no red), white for the current question (it stays white after answering), faint for questions to come. Dark Mode matches Signing in too.
- Checked at 390, 320 and 375×548 in light and Dark Mode. Offline copy renamed `ey-guide-v3.03`. Built by `scripts/make303.py`. `/preview/` updated to 3.03 too.

## 19 November 2026 – guide version 3.02 is live

- **How this guide works** (David): "This guide is designed to help." now sits on its own line, in bold. On shorter screens (iPhone SE and similar) the gaps between paragraphs and the three cards are slightly tighter so the page still fits without scrolling.
- Checked at every iPhone size. Offline copy renamed `ey-guide-v3.02`. Built by `scripts/make302.py`. `/preview/` updated to 3.02 too.

## 19 November 2026 – guide version 3.01 is live

- **Contact your HV team** (Section 2): the title box is now the GM Early Years App title box (app colours with the faint ABC blocks) instead of the NHS-blue Health Visiting team band, with the usual "Stage 1 of 3 · What you need" marker, matching About your account. The Contact & support copy of the team finder is unchanged.
- Checked at every iPhone size with every team in both views: no scrolling needed; title in the same place. Offline copy renamed `ey-guide-v3.01`. Built by `scripts/make301.py`. `/preview/` updated to 3.01 too.

## 19 November 2026 – guide version 3.00 is live

- **Your account details is now part of About your account** (David): Section 3 · About your account has two pages – About your account (page 1 of 2) and Your account details (page 2 of 2). The separate "NHS login" section is gone, so the sections after it move up one: 4 Checklist · 5 Signing in · 6 Troubleshooting · 7 Contact & support · 8 About this guide. Contents, roadmap, section labels, title-box numbers and cross-references all follow. Your account details no longer shows a stage marker (that is only on a section's first page).
- **Contents: "Cover page" is the first row** (David), with a small page icon; it goes back to the front cover.
- **Still need help?** (Troubleshooting): the round headset icon in the title box, as on Contact & support > GMDP Support Team.
- **Title-box labels stay in one place** (David): "Question 1 of 4", "Part 1 of 3 · Get started" and the tip labels now sit at the top under the progress bar on every page, in the same place as "Stage N of 3" on a section's first page. Before, the label sat lower when the title was one line and higher when it wrapped to two, so it jumped between pages (for example Restart your iPhone → Open your Activation Link). Titles and underlines are unchanged.
- All pages checked at every iPhone size (no page needs scrolling; no label cut off). Offline copy renamed `ey-guide-v3.00`. Built by `scripts/make300.py`. `/preview/` updated to 3.00 too (still with the new Home Screen icon).

## 19 November 2026 – trial icon updated at /preview/

- **Home Screen icon (trial)** – David chose "New 2" from the mockups: the ABC blocks only, larger, on the magenta gradient (the yellow GUIDE label is gone). `scripts/make_icons.py` updated. On `/preview/` only; the live guide still has the old icon.

## 19 November 2026 – guide version 2.99 is live

- **Troubleshooting menus with icons, in the Contact & support style** (David, from mockup):
  - Troubleshooting start page: four cards with icon tiles, a short line and "Help from:" (NHS login Support team / your HV team); "Still need help?" has the GMDP tile. Descriptions shortened; lead now "What is the problem?". On the smallest screens the short lines are hidden (except "Contact the GMDP Support Team").
  - NHS login account issues: the eight options as one list with a small blue icon each.
  - Common sign-in problems: three cards with icons.
- All pages checked at every iPhone size. `/preview/` updated to 2.99 too (still with the new Home Screen icon).

## 19 November 2026 – guide version 2.98 is live

- **Removed "Confirm your details"** (Section 2 · Your Health Visiting team, page 2 of 2) – David: that is being done somewhere else. Section 2 is now one page (Contact your HV team), which goes straight on to Section 3 · About your account. The guide has 69 pages.
- The trial at `/preview/` is updated to 2.98 too, still with the new Home Screen icon. The live guide keeps the old icon until David approves the new one.

## 19 November 2026 – trial: guide version 2.97 at /preview/

- **New Home Screen icon (trial)** – David chose "B+F 1" from the icon mockups: the ABC blocks from the guide's title boxes with a yellow GUIDE label, on the guide's magenta gradient. Icons (180, 192, 512 and maskable 512) made by `scripts/make_icons.py` with the guide's own Archivo font. On the trial at `/preview/` only; the live guide still has the old icon.

## 19 November 2026 – guide version 2.96 is live

- GMDP Support Team page: round white headset icon in the title box, matching the NHS login Support team page (in the GM Early Years colour).
- Contact & support > Your Health Visiting team: the instruction line now always stays, so the page no longer moves when a locality and team are chosen. On shorter screens (iPhone SE, mini, 12–16 in Safari) the lead line "Your team can check your account and link." is left out to make room — the Contact & support card already says what the team is for.
- All pages checked at every iPhone size; all 23 teams checked in both views.

## 19 November 2026 – guide version 2.95 is live

- **Troubleshooting help pages as three blocks** (David, from mockup) – all 12 help pages: **The issue** (amber card) · **Who can help** (blue card with the team's logo – NHS for NHS login Support and Health Visiting teams, ABC for GMDP Support) · **What to do** (green card, with the help buttons inside it as blue pills). Icons sit beside the small headings so the text uses the full card width. Spacing tightens on shorter screens so every page still fits.
- **Signing in overview** (David, from mockup): the three parts as a connected strip of tiles – Get started (Steps 1–3) → NHS login (Steps 4–9) → GM Early Years App (Steps 10–15) – and "You will need" as three icon rows (email address, password, iPhone for text messages).
- **Stage marker** (David, from mockup): on each section's first page, three bars and "Stage N of 3 · What you need / How to sign in / Who can help" sit inside the title box above the title (no extra height; titles stay in place). On the Health Visiting team page the NHS band says "Stage 1 of 3". Hidden on iPhone SE in Safari, where title boxes are compact. (Built inside the title box rather than below it, as two pages had no room below.)
- Checked on eight iPhone sizes in Safari and as a Home Screen app, plus 375×637, 360×640 and 320×664. Offline copy renamed `ey-guide-v2.95`. Built by `scripts/make295.py`.

## 19 November 2026 – guide version 2.94 is live

- **Contact & support – who to contact for what** (David, from mockup): "Who to contact depends on the problem:" then three cards with logos – **Your Health Visiting team** (For: your App account – your details and Activation Link) · **NHS login Support team** (For: your NHS login – setting up, signing in, security codes) · **GMDP Support Team** (For: problems with the App itself, once NHS login works). Accessibility is a quieter line underneath ("Large print, easy-read and other formats"). Logos are embedded once in the styles.
- **Checklist summary** (David, from mockup): a headline banner at the top – amber "**2 things to sort out first**" (the number follows the answers), grey "**Not quite finished**", or green "**You are ready to sign in**" with a **Go to Signing in** button. Problems are red cards with a solid **Get help** button; ticked items are one quiet line. On screens up to 700 px tall the banner's second line is hidden so even four problems fit. Still works without JavaScript (the banner then says "Some things").
- Checked on eight iPhone sizes in Safari and as a Home Screen app, plus 375×637, 360×640 and 320×664; five answer combinations on the summary; every card link. Offline copy renamed `ey-guide-v2.94`. Built by `scripts/make294.py`.

## 19 November 2026 – guide version 2.93 is live

- **Team finder** (David – the instruction changed after a team was chosen, which looked like the page jumping): one layout that never changes – "Find your team's contact details:" then numbered labels over the two menus, **① Locality** and **② Health Visiting team** (② "HV team" on 320 px wide screens). The labels now show on every screen; the Locality menu says "Choose". Section 2 and the Section 8 copy (Section 8 still hides its one-line instruction once a team is chosen, as before).
- **About your account – headings** (David): **Who will be set up with an account?** · **Who will be able to access the account?** · **Who will not be able to access the account?** (the last answered by the yellow note). New reusable in-page heading style for information pages.
- **Section 4 page retitled "Your account details"** with a GM Early Years App title box (was "Before you sign in" in an NHS login box).
- Checked on eight iPhone sizes in Safari and as a Home Screen app, plus 375×637, 360×640 and 320×664; every team on both finder pages. Offline copy renamed `ey-guide-v2.93`. Built by `scripts/make293.py`.

## 19 November 2026 – guide version 2.92 is live

- **New order** (David): 1 How this guide works · **2 Contact your Health Visiting team** · 3 About your account · 4 NHS login · 5 Checklist · 6 Signing in · 7 Troubleshooting · 8 Contact & support · 9 About this guide. Contents, roadmap, page order, section labels and cross-references all follow.
- **Signing in to NHS login moves to Troubleshooting** (David): NHS login Steps 1–7 and their tips now follow "NHS login account issues" and are option **1 Signing in to NHS login** on that list. Section 4 NHS login keeps "Before you sign in", whose Next now goes to the Checklist. Step 1 now says "Cannot sign in? See the other NHS login account issues"; the Step 7 note now ends "If any of these details are different from your GM Early Years App account, contact your Health Visiting team".
- **Roadmap options listed vertically** (David), one per row in each stage; the "Tap a section" line dropped for room.
- **Team finder wording** (David), Section 2 and the Section 8 copy: "If you need to contact your Health Visiting team, you can find their contact details by: • selecting your **Locality** • then selecting your **Health Visiting team**". On Section 2, once a team is chosen, the same instruction shows on one line ("Select your Locality, then your Health Visiting team.") so the team card fits.
- Checked on eight iPhone sizes in Safari and as a Home Screen app, plus 375×637, 360×640 and 320×664; every team on both finder pages; every roadmap and Contents link; Next route. Offline copy renamed `ey-guide-v2.92`. Built by `scripts/make292.py`.

## 19 November 2026 – guide version 2.91 is live

- **How this guide works** (David): now David's description – "Sometimes connecting to things online does not go the way we hope, and that can be frustrating. **This guide is designed to help.** Working through the steps in this guide will: 1 Show you **what you need** to access the app · 2 Show you **examples** of how to access the app · 3 Show you **who can help**, and what to do, when there are problems."
- **Your roadmap** (new, Section 1 page 2): what happens next, in the same three stages, each section one tap away – **1 What you need**: About your account, NHS login, Contact your HV team, Checklist · **2 How to sign in**: Signing in to the GM Early Years App · **3 Who can help**: Troubleshooting, Contact & support. (The section list moved here from page 1.) The guide is 70 pages.
- Checked on eight iPhone sizes in Safari and as a Home Screen app, plus 375×637, 360×640 and 320×664; every roadmap link tested. Offline copy renamed `ey-guide-v2.91`. Built by `scripts/make291.py`.

## 18 November 2026 – guide version 2.90 is live

- **Step 1 title** (David): **Signing in to NHS login** (was "Go to NHS login").
- **Section 3 pages 3 and 4 deleted** (David): Step 2 "Sign-in page opens" and its note ("If you already have an NHS login account … do not tap Create NHS account"). Step 1 now leads straight to Email and password.
- The NHS login steps are now **1 to 7**: band labels, progress bars, hidden step text, Search titles and the Step 3 note's "continue at Step 6" all renumbered. Section 3 is 14 pages; the guide is 69 pages.
- Checked on eight iPhone sizes in Safari and as a Home Screen app, plus 375×637, 360×640 and 320×664. Offline copy renamed `ey-guide-v2.90`. Built by `scripts/make290.py`.

## 18 November 2026 – guide version 2.89 is live

- **Before you sign in (Section 3 page 1) is now the worked example** (David – the diagram was confusing). The words come first: "Your details must be **exactly the same** in **NHS login** and the **GM Early Years App**." Then, with more space: "✓ **Same details:** you can sign in." / "✗ **Different details:** ask your HV team." Then "For example:" and two quiet example account cards – NHS login = GM Early Years App – with made-up details (Charlotte Somers, 485 777 3456, 07700 900123, c.somers@example.com). The cards have tinted headers and a thin coloured top edge so the text leads. Screen readers hear the example as one sentence.
- The "Sign in to check your details" button is removed; Next leads to Step 1. The 2.87 diagram styles are removed.
- Checked on eight iPhone sizes in Safari and as a Home Screen app, plus 375×637, 360×640 and 320×664. Offline copy renamed `ey-guide-v2.89`. Built by `scripts/make289.py`.

## 18 November 2026 – guide version 2.88 is live

- **NHS login pages 2 and 3 combined** (David): "Signing in to NHS login" and "Step 1 · Go to NHS login" are now one Step 1 page that flows top to bottom – why ("Sign in to your own NHS login account to check your details. You use the same email address and password for the GM Early Years App."), what to do ("Open this website in Safari on your iPhone, or on any computer:"), the full-width **settings.login.nhs.uk** button, then below a divider "**Cannot sign in?** See NHS login account issues in Section 7. (The GMDP Support team cannot assist …)".
- "Sign in to check your details" and Next on page 1 go straight to Step 1; Back on Step 1 returns to page 1. Section 3 is 16 pages; the guide is 71 pages.
- Checked on eight iPhone sizes in Safari and as a Home Screen app, plus 375×637, 360×640 and 320×664. Offline copy renamed `ey-guide-v2.88`. Built by `scripts/make288.py`.

## 18 November 2026 – guide version 2.87 is live

- **Section 3 · NHS login now opens with the key message** (David): the start page is **Before you sign in** (band "NHS login | Start here"). A diagram – NHS login | must match | GM Early Years App – puts a tick on both sides of each detail: Given name, Surname, NHS number, Mobile phone number ("Gets your security codes"), Email address ("Used to sign in to NHS login"). Then **Same? You can sign in** / **Different? Ask your HV team** (links to Section 4), and a button **Sign in to check your details →** that leads into the NHS login sign-in steps. Chosen from four mockups (checklist, side-by-side diagram, worked example, Yes/No diagram): the diagram with the Yes/No ending.
- The "This section has two parts" list and the separate Part a page are gone; the sign-in start page band is "NHS login | Signing in" again. Section 3 is 17 pages; the guide is 72 pages.
- **Fix:** 2.85 left a style block open, so the print styles and the Contact details / Map fade on screens taller than 700 px were not applying. Corrected, and every build now checks that the stylesheet is balanced.
- Checked on eight iPhone sizes in Safari and as a Home Screen app, plus 375×637, 360×640 and 320×664; Health Visiting team finder rechecked. Offline copy renamed `ey-guide-v2.87`. Built by `scripts/make287.py`.

## 18 November 2026 – guide version 2.86 is live

- **Section 4 page 1 title** (David): **Contact your HV team** (was "Contact your team"). One line on every iPhone, same position as every other title.
- **Team cards** (Section 4 and Section 8): "Tap the **contact number** to **call**." – the key words in bold.
- Every team checked in both views on both pages at the tightest sizes; nothing moved. Offline copy renamed `ey-guide-v2.86`. Built by `scripts/make286.py`.

## 18 November 2026 – guide version 2.85 is live

- **Health Visiting team finder** (David) – Section 4 Contact your team, and the same finder in Section 8:
  - The instruction "To see your team's contact details, select your Locality, then your Health Visiting team" now stays on screen after a team is chosen (Section 4), so a carer who picked the wrong team can see what to do.
  - More space between the instruction and the menus, and between the menus and the team card.
  - The **Contact details / Map** switch is always shown on the card. A newly chosen team always opens on Contact details. Switching fades smoothly (no motion if the iPhone's Reduce Motion is on).
  - **"Tap the contact number to call."** is now inside the card, under the opening hours, above a thin divider. The separate note under the card has gone (the switch now shows the map).
  - **One phone number per team**: Cheadle Hulme and Bramhall (0161 835 6552) and Heatons (0161 835 6490) keep their first number only.
  - Card polish: rounded corners with a soft shadow, a clock icon on the hours line to match the address pin, more room under the team name.
  - On shorter screens (iPhone in Safari) the small "Locality" and "Health Visiting team" labels above the menus are hidden from view, as the instruction just above names both; screen readers still hear them. The first menu now shows "Locality" rather than "Choose". The smallest map height is 100 px (was 130 px) so the map view fits on iPhone SE.
- Every team (23) checked in both views on both pages at every iPhone size, plus every page of the guide. Offline copy renamed `ey-guide-v2.85`. Built by `scripts/make285.py`.

## 18 November 2026 – guide version 2.84 is live

- **Section 4 · Your Health Visiting team title boxes** (David): same design as NHS login – a dark blue strip at the top with the NHS logo and **Health Visiting team**, then the title and underline on the NHS login blue. The NHS logo in the corner and the faint ABC blocks are gone. Both Section 4 pages.
- Titles shortened to one line, as the strip already says Health Visiting team: **Contact your team** and **Confirm your details** (Contents and Search keep the full names). The title and underline sit in the same place as on every other page.
- **About your account** (David): one highlight only. "In this guide, we call this person the account holder" is now plain text after the opening sentence; then the two points; then the yellow note "A partner or another family member **cannot** sign in to the account".
- Checked on eight iPhone sizes in Safari and as a Home Screen app, plus 375×637, 360×640 and 320×664. Offline copy renamed `ey-guide-v2.84`. Built by `scripts/make284.py`.

## 18 November 2026 – guide version 2.83 is live

- **Section 3 · NHS login titles on one line** (David): Step 1 Go to NHS login · 2 Sign-in page opens · 3 Email and password · 4 Security code page · 5 Get your security code · 6 Enter the security code · 7 Checking your details · 8 Your NHS account page (tips use their step's title). Part a is now titled **Information needed**; the band on the two part pages reads "NHS login | Part a" and "Part b". All fit on one line at 375 px wide and above; at 320 px (Display Zoom) a few wrap, as some Signing in titles do.
- **Title boxes match Section 6 Signing in**: the NHS login step boxes are now 110 px (were 128 px) with the title and underline in exactly the same place; the NHS login band stays on top with the progress bar under it. On iPhone SE in Safari they match the Signing in boxes too. Every title box in the guide is now the same size at 375 px and above.
- **Wording**: the Signing in to NHS login page no longer sends people back to the checklist (it now comes later); it says the same email address and password are used for the GM Early Years App, links to NHS login account issues, and adds the GMDP Support team note. Step 4 no longer repeats its tip. Step 6 and 7 tips both say "(see Section 8 · Contact & support)". Step 8's note now ends "Tap Next to go to Section 4 · Contact your Health Visiting team". "NHS login Support team" is spelled one way throughout.
- Checked on eight iPhone sizes in Safari and as a Home Screen app, plus 375×637, 360×640 and 320×664. Offline copy renamed `ey-guide-v2.83`. Built by `scripts/make283.py`.

## 17 November 2026 – guide version 2.82 is live

- **Skeleton of the new structure** (David), so each section can be worked on step by step: I Introduction · 1 How this guide works · 2 About your account · 3 NHS login (a Information needed from NHS login, b Signing in to NHS login) · 4 Contact your Health Visiting team · 5 Run through the Checklist · 6 Signing in to the GM Early Years App · 7 Troubleshooting · 8 Contact & support · 9 About this guide · Accessibility.
- **About your account** (new Section 2): checklist Information 1 and 2 combined into one page. The checklist now starts straight at question 1, its start page says it has 4 questions, and its progress bar has 4 segments.
- **NHS login** (Section 3): new start page listing parts a and b; new placeholder page **Information needed from NHS login** (content to follow); the existing NHS login sign-in pages are part b.
- **Contact your Health Visiting team** (Section 4): the team finder is retitled; new placeholder page **Confirm your NHS login contact details** (content to follow), in NHS blue.
- Section numbers 2 to 8 became 3 to 9 everywhere (labels, Contents, How this guide works, cross-references, styling). Back and Next follow the new order (73 pages).
- To fit the extra rows on shorter screens: Contents rows 40 px (34 px on iPhone SE in Safari) and How this guide works rows 41 px (37 px).
- Checked on eight iPhone sizes in Safari and as a Home Screen app, plus 375×637, 360×640 and 320×664; checklist answers and the Next route checked. Offline copy renamed `ey-guide-v2.82`. Built by `scripts/make282.py`.

## 17 November 2026 – guide version 2.81 is live

- **New section order** (David): 1 How this guide works · 2 Signing in to NHS login · 3 Your Health Visiting team · 4 Checklist · 5 Signing in to the GM Early Years App · 6 Troubleshooting · 7 Contact & support · 8 About this guide. Cover, Contents and Introduction stay first.
- How this guide works moved out of About this guide to become Section 1; its list now shows the new route (sections 2 to 8).
- The NHS login sign-in pages (start page plus Steps 1 to 8 and tips) moved out of Troubleshooting into their own Section 2, **Signing in to NHS login**; they are no longer on the NHS login account issues list (now 7 items).
- Section numbers updated everywhere: page labels, Contents, cross-references ("see Section 7", "go to Section 6 · Troubleshooting") and the styling for the Signing in screenshots. Back and Next follow the new order.
- To fit the extra rows: Contents no longer lists the Cover page (Back from Contents still goes there) or shows the "Select Next below" tip; How this guide works no longer shows the grey descriptions or the "Tap a section" line; on iPhone SE in Safari the Contents rows are 37 px.
- Checked on eight iPhone sizes in Safari and as a Home Screen app, including every checklist answer. Offline copy renamed `ey-guide-v2.81`. Built by `scripts/make281.py`.

## 17 November 2026 – guide version 2.80 is live

- **NHS login sign-in steps are numbered 1 to 8** instead of A to H (band "Step 3 of 8", page names, screen reader text, tip pages and the "continue at Step 7" link).
- **Progress bar** on Steps 1 to 8 and their tip pages, like Section 3 Signing in: eight slim segments under the NHS login band (done green, current white). These title boxes are 128 px so a two-line title fits; titles stay in the same position as on every other page.
- Step 8 renamed **Your NHS account page**, so it no longer shares the title "Check your NHS account details" with the list item.
- Checked on eight iPhone sizes in Safari and as a Home Screen app, light and Dark Mode. Offline copy renamed `ey-guide-v2.80`. Built by `scripts/make280.py`.

## 17 November 2026 – guide version 2.79 is live

- NHS login account issues list: "How to sign in to NHS login" is now item 2, renamed **Check your NHS account details** (list and page title). The page and its Steps A to H now follow Set up NHS login, so Next and Back follow the list order.
- Steps B to H screenshots now match Section 3 Signing in: 248 points wide and centred, cropped to the part of the screen that matters and the highlighted area, with "Tap to enlarge" underneath. The title boxes keep the NHS login blue band.
- Checked NHS login's help: signing in is still email address and password, then a security code sent to your phone (or a passkey).
- Checked on eight iPhone sizes in Safari and as a Home Screen app; every title box now the same size at every width. Offline copy renamed `ey-guide-v2.79`. Built by `scripts/make279.py`.

## 17 November 2026 – guide version 2.78 is live

- **Cannot get into your email** now follows NHS login's own advice. NHS login only lets you change your email in your settings after signing in; if you cannot get into your email, you need to create a new NHS login. What to do: "Set up a new NHS login with an email you can open." then "Ask your Health Visiting team to update your App account." The first button is renamed "Lost access to your email" and opens NHS login's page on it.
- On iPhone SE in Safari the bracketed note and the two buttons on this page are slightly smaller so it fits.
- Checked on eight iPhone sizes in Safari and as a Home Screen app. Offline copy renamed `ey-guide-v2.78`. Built by `scripts/make278.py`.

## 17 November 2026 – guide version 2.77 is live

- Troubleshooting page "When you can sign in to NHS login" removed (David).
- "Change your password" removed from the NHS login account issues list and the guide: NHS login's help says you change your password in your NHS login settings, after signing in, by entering your current password — so it is not a sign-in problem. Forgotten passwords are still covered by "Forgotten your password", and both pages linked to the same NHS login passwords page.
- "How to sign in to NHS login" is now item 8 on the NHS login account issues list, with the "NHS login | Account issues" band like the other pages on the list. The list stays at eight items and fits every iPhone.
- Page numbers updated: Troubleshooting is now 32 pages; the guide is 71 pages (plus Search).
- Checked on eight iPhone sizes in Safari and as a Home Screen app. Offline copy renamed `ey-guide-v2.77`. Built by `scripts/make277.py`.

## 17 November 2026 – guide version 2.76 is live

- **Titles and underlines sit in exactly the same place on every page**, so nothing shifts when you move between pages. The seven section start pages (Introduction, Your Health Visiting team, Checklist, Signing in, Troubleshooting, Contact & support, About this guide) use a different kind of title box, which had slightly different settings: title 2 px further right and 2 px lower, tighter line spacing, and the underline 2 px right and 2 px higher. They now match every other page.
- The Contact & support "Your Health Visiting team" title sat 16 px higher than the others to leave room for the NHS logo underneath; the logo now sits bottom right beside the title, as on the Section 1 team page.
- Measured on all 72 title boxes at 375 × 637, 375 × 548, 320 × 664 and 430 × 876: one position everywhere. Offline copy renamed `ey-guide-v2.76`. Built by `scripts/make276.py`.

## 17 November 2026 – guide version 2.75 is live

- **Back to clear title boxes** (David: lighter, less busy). The 2.73–2.74 design is now called "the banded version".
- Every title box is in the GM Early Years App colours (plum to crimson) with the white ABC blocks from the app logo faintly behind the right-hand side. No band or page icon; the small label above the title ("Question 1 of 4", "Part 2 of 3 · NHS login") is back.
- The Your Health Visiting team pages are NHS blue, with the ABC blocks and the NHS logo. The Section 1 title no longer runs under the NHS logo.
- NHS login pages keep the banded look: NHS blue with the "NHS login | …" band, NHS mark and page icon (the NHS login account issues pages, When you can sign in to NHS login, How to sign in to NHS login, Steps A to H and their tips, NHS login Support Team).
- Checked on eight iPhone sizes in Safari and as a Home Screen app, plus 360 × 640 and 320 × 664, light and Dark Mode, including every checklist answer. Offline copy renamed `ey-guide-v2.75`. Built by `scripts/make275.py`.

## 17 November 2026 – guide version 2.74 is live

- Same look as 2.73, smaller file: the app icon in the title box bands was stored 45 times, which grew the guide from 1.9 MB to 3.6 MB. It is now stored once, so the guide is back to 1.9 MB and opens faster on a weak signal. Offline copy renamed `ey-guide-v2.74`. Built by `scripts/make274.py`.

## 17 November 2026 – guide version 2.73 is live

- **New title boxes across the guide**, chosen from the "App band + icon" mockups. Every title box is in the GM Early Years App colours (plum to crimson, from the ABC app logo) with a dark band reading "GM Early Years App | section" and the ABC app icon.
- **NHS login pages are not in the app colours.** They are NHS blue with an "NHS login" band and the NHS mark, matching the NHS login account issues pages: When you can sign in to NHS login, How to sign in to NHS login, Steps A to H and their tips, and NHS login Support Team.
- Question, step and tip pages: the band shows the section and position (for example "Checklist | Question 1 of 4"), with the progress bar under it. Other pages have a page icon in a white circle. The large faded page numbers and the small NHS logo in title boxes are no longer shown. The NHS logo no longer overlaps the Section 1 title.
- Narrow and short screens: on iPhones narrower than 370 px the band shows the app icon without the app name; on iPhone SE in Safari the band is slimmer, page icons are hidden and pages with a progress bar keep their previous header, so every page still fits.
- Trials 2.71 (section colours with faded ABC blocks) and 2.72 (app colour with faded blocks) were reviewed at `/preview/` and are not used; the trial copy is removed.
- Checked on eight iPhone sizes in Safari and as a Home Screen app, plus 360 × 640 and 320 × 664, light and Dark Mode, including every checklist answer. Offline copy renamed `ey-guide-v2.73`. Built by `scripts/make273.py`.

## 17 November 2026 – guide version 2.70 is live

- **NHS login account issues pages** (the section page and its eight pages) have a new title box, option 6c: a dark NHS blue band reading "NHS login | Account issues", an NHS blue title box, and a white circle with an icon for the page (person, add person, padlock, key, phone with message, envelope, change arrows, mobile phone, ID card).
- On very short screens (iPhone SE in Safari) the band is slimmer and the icon is hidden so every page still fits.
- Checked on eight iPhone sizes in Safari and as a Home Screen app, light and Dark Mode. Offline copy renamed `ey-guide-v2.70`. Built by `scripts/make270.py` (uses `scripts/nhsmark_white.png`).

## 17 November 2026 – guide version 2.69 is live

- **Every page now fits on every iPhone.** After the cover fix, every page was checked on eight iPhone sizes (SE to 16 Pro Max), in Safari and as a Home Screen app.
- Activation Link not received was 4 px too long on a 12/13 mini in Safari: rows tightened slightly.
- iPhone SE in Safari (about 548 px tall): 20 pages and three checklist answers did not fit. On screens this short, title boxes now size to their content (at least 72 px) instead of a fixed 110 px, spacing is tighter, and two hint lines are hidden (Contents "Select Next…" and How this guide works "Tap a section…"). Text sizes are unchanged and nothing changes on taller screens.
- Offline copy renamed `ey-guide-v2.69`. Built by `scripts/make269.py`.

## 17 November 2026 – guide version 2.68 is live

- **Cover fills the screen on every iPhone.** Since 2.31 the cover photo was capped at 240 px, so taller screens showed a white gap above Back / Contents / Start, worst as a Home Screen app (132 px on a 12/13 mini, 264 px on a 16 Pro Max). The photo now takes the free space first, up to 85% of the screen width; the blue panel takes anything left, with its text centred; the photo framing moved left so the child's face stays in view.
- Checked with no gap on iPhone SE, 12/13 mini, 12/13/14, 14 Pro/15/16, 16 Pro, XR/11, Plus/Pro Max and 16 Pro Max, in Safari and as a Home Screen app. Offline copy renamed `ey-guide-v2.68`. Built by `scripts/make268.py`.

## 17 November 2026 – guide version 2.67 is live

- NHS login account issues pages 3 to 8 (Forgotten your password, Security code not arriving, Cannot get into your email, Change your password, Mobile number problems, My name has changed) now show **The issue**, **Who can help** (NHS login Support team, with the bracketed GMDP note) and **What to do**, with help links as buttons. The email, mobile number and name pages add a second step: ask your Health Visiting team to update your App account.
- "Common reasons for sign-in problems" is now a contents page, **Common sign-in problems**, leading to three pages: Details do not match, Partner's details used, A partner is signing in. These replace the "What stopped you signing in?" pages (Troubleshooting pages 31 to 33). The Troubleshooting contents row is renamed to match.
- **Still need help?** shows the GMDP Support team, what to include in the email, "Never send passwords or security codes.", and the email address on the button.
- Everything fits at 375 × 637, 360 × 640 and 320 × 664. Offline copy renamed `ey-guide-v2.67`. Built by `scripts/make267.py`.

## 17 November 2026 – guide version 2.66 is live

- Troubleshooting pages "Set up NHS login", "Cannot sign in" and "Activation Link not received" now show three parts: **The issue**, **Who can help** and **What to do**, with the help links as buttons under What to do.
- Who can help on the two NHS login pages is the NHS login Support team, with "(The GMDP Support team cannot assist with NHS login account issues, as they do not have access to NHS login accounts.)" underneath.
- "I have not received an Activation Link" is retitled "Activation Link not received" (both pages), with three short checks and a "What to ask" box.
- All three pages fit at 375 × 637, 360 × 640 and 320 × 664, light and Dark Mode. Offline copy renamed `ey-guide-v2.66`. Built by `scripts/make266.py`.

## 17 November 2026 – guide version 2.65 is live

- The live guide is now 2.65 (it was 2.57). This brings in all the changes in 2.58 to 2.65 below. The offline copy (`sw.js`) is renamed `ey-guide-v2.65`, so phones that saved an older version get 2.65 next time they have a signal. The trial copy at /preview/ is removed.

## 17 November 2026 – guide version 2.65 (trial copy at /preview/; the live guide stays 2.57)

- **Checklist questions line up:** on all four question pages the section line, the first line of the explanation, the first line of the question, and the tops of the Yes and No boxes are at the same height (the explanation always takes three lines of space, the question two).
- Q3 question: "Do both accounts use the same email address and mobile number?"
- Q4 message after No: "Select **Next** to see your checklist summary."
- Fits at all eight sizes, except Q4 with No chosen at 360 × 640 (19 px). At 320 wide the Yes answers on Q1 and Q2 take two lines, so their No boxes sit lower.

## 17 November 2026 – guide version 2.64 (trial copy at /preview/; the live guide stays 2.57)

- **Checklist questions:** each page gives the reason, then asks the question on its own line in bold, then "Select one option, then select Next." and the two answers.
  - Q1 "Do you have an NHS login account?" – "Yes, I have an NHS login account" / "No, I have not set up an NHS login account".
  - Q2 "You will sign in to the App with your NHS login email address and password." "Can you sign in to your NHS login account?" – "Yes, I can sign in to my NHS login" / "No, I cannot sign in to my NHS login".
  - Q3 "…the same email address and mobile number as your NHS login account." "Does your GM Early Years App account use the same email address and mobile number as your NHS login account?" – "Yes, my account details match" / "No, my account details do not match, or I'm not sure".
  - Q4 "Have you received an Activation Link?" – "Yes, I have my Activation Link" / "No, I have not received an Activation Link".
  - Stop message after No on Q1–Q3: "Select **Next** to complete the checklist."
- **Checklist summary:** "If any item below has a red cross, tap **Get help** next to it to find out what to do." under the section line; the amber box at the bottom is removed.
- Fits at all eight sizes, except Q3 with No chosen at 320 × 664 (12 px).

## 17 November 2026 – guide version 2.63 (trial copy at /preview/; the live guide stays 2.57)

- **Checklist summary:** Next always goes to Section 3, Signing in to the GM Early Years App. It is green when all four answers are Yes; when there are crosses it stays blue but still goes to Signing in (it used to go to Troubleshooting).
- NHS login account cross: **Get help** opens the new "Set up NHS login" page.
- Amber message with crosses: "Select **Get help** next to each cross." ("or Next for more help" removed). The summary now fits at all eight sizes in all 81 answer combinations.
- No pages deleted; the "What stopped you signing in?" pages stay for now.

## 16 November 2026 – guide version 2.62 (trial copy at /preview/; the live guide stays 2.57)

- **New Troubleshooting page, "Set up NHS login"** (page 3 of 34): what the NHS login set-up help covers (What is NHS login?, Where you can use NHS login, What you need to set up an NHS login, How to set up an NHS login), the link help.login.nhs.uk/setupnhslogin, and "GMDP Support cannot access NHS login accounts." at the bottom.
- **NHS login account issues:** "Set up NHS login" is item 1 (the others are now 2 to 8). "GMDP Support cannot assist with NHS login account issues." is now under the section line, above the list, in place of "Choose your problem to find NHS login help:"; the line at the bottom is removed. Fits at all eight sizes.
- Page numbers updated: Troubleshooting has 34 pages; the guide has 73 pages (plus Search).

## 16 November 2026 – guide version 2.61 (trial copy at /preview/; the live guide stays 2.57)

- **Section 3 Signing in, new titles:** page 6, Step 5 "Enter your credentials" (was "Enter your email and password"); page 7, Step 6 "Enter the security code" (was "Get your NHS login security code"); page 8, Step 7 "Enter security code" (was "Enter your NHS login security code"); pages 12, 13 and 14, Step 11, its Helpful tip and Step 12 "App verification code" (were "Get your App verification code" and "Enter your App verification code").
- Troubleshooting Step C and its Helpful tip keep "Enter your email and password".

## 16 November 2026 – guide version 2.60 (trial copy at /preview/; the live guide stays 2.57)

- **Section 1 › Your Health Visiting team:** removed the first line, "Your team can check your account and link." The Contact & support team page keeps it.

## 16 November 2026 – guide version 2.59 (trial copy at /preview/; the live guide stays 2.57)

- **Contact & support › Your Health Visiting team:** removed the two lines under the team card ("To view on a map, tap the address." / "To call, tap the contact number."). Every card now fits on a 375 × 637 screen (the Stockport "Cheadle Hulme and Bramhall" card was 9 px over in 2.58). Section 1's team page keeps the two lines.
- Still over on the smallest screen (320 × 664): the map view of three cards on this page (Bury 5th, Rochdale 4th and 5th, 5 px); Checklist summary with all four answers No (15 px); How this guide works (31 px) and Mobile number problems (15 px), left as they are; "I have not received an Activation Link" (also 10 px at 360 wide), to be reworked later.

## 16 November 2026 – guide version 2.58 (trial copy at /preview/; the live guide stays 2.57)

- **Every title box the same height (Option B, 110 px).** The title sits at the bottom of the box; the progress bar stays at the top. **Contents** is the one exception: it keeps its shorter title box and the "Select Next" tip.
- **Shorter titles so they fit:** Step H and its Note page "Check your NHS account details" (was "Check your name, date of birth and NHS number"); Step C and its Helpful tip page "Enter your email and password" (was "Enter your email address and password"); Step D Good to know page "Security code page" (was "The security code page opens"; Step D itself unchanged).
- **Left as they are (need a short scroll on the smallest screen, 320 × 664):** How this guide works (31 px), Mobile number problems (15 px). "I have not received an Activation Link" (10 px at 360 and 320 wide) is to be reworked later.
- **Still to decide:** Contact & support › Your Health Visiting team, one Stockport card is 9 px too long on a 375 × 637 screen (and three cards' map views 5 px at 320 wide); Checklist summary with all four answers No is 15 px too long at 320 wide.

## 16 November 2026 – guide version 2.57 is live

- The live guide is now 2.57 (it was 2.54). This brings in all the changes in 2.55, 2.56 and 2.57 below. The offline copy (`sw.js`) is renamed `ey-guide-v2.57`, so phones that saved 2.54 get the new version next time they have a signal. The trial copy at /preview/ is removed.

## 16 November 2026 – guide version 2.57 (trial copy at /preview/)

- **NHS login Support Team, NHS login help:** shorter link titles. "What is NHS login / Set up an NHS login account" is now "Set up an NHS login account"; "Contact the NHS login Support Team" is now "Contact NHS login support"; "Change your email, mobile number or password" is now "Change contact details". "NHS login Help Centre" and the web addresses are unchanged.
- **I have not received an Activation Link, What should I check?:** the third point is now "If you cannot find the link, contact your Health Visiting team." (removed "or it does not open").
- "Forgotten your password" and "Common reasons for sign-in problems" are unchanged (to be reworked later).
- **Fit:** every page now fits at all eight sizes, including "NHS login Support Team" and "I have not received an Activation Link" at 320 × 664.

## 16 November 2026 – guide version 2.56 (trial copy at /preview/; the live guide stays 2.54)

- **Checklist summary:** the title box shows one title, "Checklist summary" (the label "Checklist summary" and the title "Your checklist results" repeated each other). The stop messages on Questions 1 to 4 now say "checklist summary" to match.
- **Your Health Visiting team (both pages):** team cards show only the team name, address, phone number(s) and opening hours. Removed: "Referral only, through your Health Visitor or midwife." (Enhanced and SEND, Bury) and "For young first-time parents, referred by the midwife. Number: Health Visiting Advice Line." (Family Nurse Partnership, Stockport).
- **NHS logo** in the title box of both Health Visiting team pages (the NHS part of the guide's NHS login badge, same size and place).
- Numbered circles on three Troubleshooting pages are 15, the same as the other lists.
- **Fit:** the checklist summary (all 81 answer combinations) and every team card now fit at all eight sizes. Still over, only at 320 × 664: "NHS login Support Team" (3 px, text visible) and "I have not received an Activation Link" (4 px, to be reworked later).

## 16 November 2026 – guide version 2.55 (trial copy at /preview/; the live guide stays 2.54)

- **All text on Apple's recommended iPhone sizes:** reading text, links, messages, search results, buttons and controls are Body 17 everywhere (some had been reduced to 15 or 16 to make pages fit); page titles are Title 2 22 (were 21.5 or 23); the cover title is Large Title 34 (was 36); headings inside pages are Headline 17 (were 16 or 18). Labels (11 to 13), the cover's subtitle lines and the icons in circles are unchanged.
- **Pages that no longer fit** (only on the two narrowest test screens): Checklist results at 320 × 664 when three or four answers are No (4 px; 27 px with four Nos, where the last line goes under the Back/Next bar); "I have not received an Activation Link" and "NHS login Support Team" at 320 × 664 (4 px and 3 px); the Family Nurse Partnership card at 320 × 664 and 360 × 640 (2 to 5 px). Every other page and state fits at all eight sizes.

## 16 November 2026 – guide version 2.54

- **Checklist questions 1 to 4:** choosing "No, or I'm not sure" now shows the same short message on every question: "You will not be able to access a GM Early Years App account", then "Select Next to complete the checklist. Your checklist results will then explain what to do next." (Question 4: "Select Next to see your checklist results and what to do next."). The links and longer help that were in these messages are removed; the specific help is given once, on the checklist results page.
- **Checklist results:** Get help for "NHS login account" now opens "What stopped you signing in?" in Troubleshooting (which has the NHS login set-up guidance), in place of Question 1.
- The message text is 17 (the old messages had been reduced to 15 to fit).
- Tested: every question in both answer states, in Light and Dark Mode, fits at all eight iPhone sizes.

## 16 November 2026 – guide version 2.53

- **Home Screen app:** the website now has an app icon (an open book with a yellow question mark, different from the GM Early Years App's own icon) and the name "EY App Guide". In Safari, Share → Add to Home Screen puts it on the iPhone; it then opens full screen like an app. New files: `manifest.webmanifest`, `icons/`, `sw.js`; the deploy workflow now publishes them.
- **Works offline:** after one visit, the website keeps a copy of the guide on the phone (`sw.js`), so it opens with no signal. With a signal it always fetches the latest version. Maps still need a signal. A downloaded copy of the file is unchanged.
- **Search:** a Search button in the Contents title box opens a new Search page. It searches the titles and words of every page (including team names and addresses), highlights the matching words and opens a page when tapped. Results scroll inside the page; the page itself still fits one screen.
- **Dark Mode:** the guide follows the iPhone's Light/Dark setting. Printing stays light.
- `validate_site.py` checks the Home Screen files and that the offline copy is named for the current version.
- Tested: every page fits at all eight iPhone sizes in both Light and Dark Mode; all team cards fit; search tested with sample words; the guide opened offline after one visit (local test).

## 16 November 2026 – guide version 2.52

- New page in Section 6: **How this guide works**. It shows the six sections in order as a route; each one can be tapped to go straight to it. Under Checklist, two markers show the branch: all Yes goes to Signing in, any No goes to Troubleshooting.
- Section 6 is now 4 pages (About this guide, How this guide works, Document control, Revision history); the guide has 72 pages.
- Tested: every page fits at all eight iPhone test sizes; Next and Back walk correctly through Sections 5 and 6.

## 16 November 2026 – guide version 2.51

- New **Section 6 · About this guide**, with its own title page, Document control and Revision history (moved from Contact & support).
- **Section 5 · Contact & support** now holds only the help pages: Your Health Visiting team, NHS login Support Team, GMDP Support Team and Accessibility (5 pages). Its list shows "Accessibility – Large print, easy-read and other formats" in place of "About this guide".
- **Accessibility** wording: "If this guide is hard to read or use, it is available in large print, easy-read and other formats or languages. To ask for one, please contact the GMDP Support Team at …".
- **Contents** has two new rows: 6 About this guide, and Accessibility at the end (with an accessibility symbol). Spacing tightened so it still fits one screen.
- The guide now has 71 pages; page positions, section lines and Back/Next links updated.
- Tested: every page fits at 375×637, 390×664, 393×659, 430×739, 375×715, 360×640, 414×715 and 320×664; Next and Back walk correctly through Sections 5 and 6.

## 16 November 2026 – guide version 2.50

- Your Health Visiting team (Section 1 and the Contact & support copy): every team address (23 on each page) is now a tappable link. Tapping it opens a map of that address inside the team card, with a Contact details / Map switch to go back. The map fills the space left on the screen and loads only when it is first opened. "Open in Maps" under the map opens the address in the Maps app.
- Under the team card: "To view on a map, tap the address." and "To call, tap the contact number." (hidden while the map is showing).
- Choosing another team starts on contact details again. Printing shows contact details only.
- Checklist, Information 2 of 2 (Who can sign in?): new wording; "A partner or another family member cannot sign in to the account." is now in a yellow box.
- Tested: all 46 team cards, in both views, fit at 375×637, 390×664, 393×659, 430×739, 375×715, 360×640, 414×715 and 320×664; every page fits at all eight sizes.

## 16 November 2026 – guide version 2.49

- NHS login logo sits at the bottom right of the title box on "How to sign in to your NHS login account" and "NHS login Support Team", so the titles use the full width (the first now fits on two lines instead of three).

## 16 November 2026 – guide version 2.48

New page layout ("C"):
- The blue header (logo, GM Early Years App, GMCA) shows on the cover only.
- Every other page opens with a blue title box. Title pages keep their existing box. On checklist, Signing in and NHS login step pages the box holds the progress bar, the small label (for example "Question 1 of 4") and the title, with the step number or letter as a large faint number. Other pages have the title in the box; the NHS login logo sits inside the box on the two pages that have it.
- The section line ("SECTION 2 · CHECKLIST … PAGE 4 OF 8") sits under the box as plain text; the thin progress line under it is removed.
- The "8 / 70" counter under Contents is removed.
- The numbered circles beside step and question titles are removed (the number is in the box).
- Signing in screenshots get more room because the header no longer takes space.
- Printing: boxes print as plain headings.
- Tested: every page, all 81 summary answer combinations and all 23 team cards fit at 375×637, 390×664, 393×659, 430×739 and 375×715; at 360×640, 414×715 and 320×664 fewer pages scroll than in 2.47. Downloaded-copy mode (no scripts) hides the header after the cover too.

## 16 November 2026 – guide version 2.47

- Reading text is now 17 (Apple's default size) everywhere a carer reads: Health Visiting team pages, Checklist summary, Signing in page 1 and step 1, Troubleshooting topic lines, notes and web addresses, and Contact & support. Labels are unchanged. The GMDP email button stays 15 so the address fits.
- Long web addresses break after a slash, never at a hyphen.
- So that pages still fit one screen at 375 × 637 and the other iPhone test sizes:
  - Your Health Visiting team (both copies): opening line now "Your team can check your account and link."; the Contact & support copy also hides the "To see your team" line once a team is chosen.
  - NHS login Support Team: description now "For NHS login problems. GMDP Support cannot access NHS login accounts."
  - Troubleshooting NHS login pages: bottom note now "GMDP Support cannot access NHS login accounts."
  - Checklist summary: "Select Answer next to any item with a dash." and "Select Get help next to each cross, or Next for more help."; rows slightly tighter.
  - Signing in step 1: the screenshot is slightly smaller. No Activation Link: spacing tightened.
- Tested: every page, all 81 summary answer combinations and all 23 team cards at 375×637, 390×664, 393×659, 430×739 and 375×715.

## 16 November 2026 – guide version 2.46

- Checklist Information 1 (Section 2, page 2): "Your Health Visiting team sets up a GM Early Years App account for:" followed by a bullet, "the **child's mother** or **primary carer**." (bold as before).

## 16 November 2026 – guide version 2.45

- "Select Next to continue." is now "Tap Next to continue." on Checklist Information 1 and Information 2 (the only two places it appeared).

## 16 November 2026 – guide version 2.44

- Checklist (Section 2, page 1): the information box now reads "If you answer No, a summary at the end of the checklist will explain what to do next or where to get help." (replaces the two earlier sentences).

## 16 November 2026 – guide version 2.43

- Introduction: "Contact & support" in the last line is now a link that opens Section 5, Contact & support. Back returns to the Introduction.

## 15 November 2026 – guide version 2.42

- Checklist (Section 2, page 1): "If you answer No, the guide will explain what to do next" and "A summary at the end shows what to do next or where to get help" are now in an information box, in the same style as "In this guide, this person is called the account holder" on the next page.
- Spacing in the box is slightly tighter so that the page still fits one screen at 375 × 637.

## 15 November 2026 – guide version 2.41

- Section 1, Your Health Visiting team: the title is now in the blue title box with a large "1", like the Introduction and the Checklist. The title stays on one line.
- To make room, the "To see your team's contact details…" line hides once a team is chosen, and the team card sits a little closer to the choices. Every team still fits one screen at 375 × 637 and above.
- The copy in Contact & support is unchanged.

## 15 November 2026 – guide version 2.40

- Revision history: the 2.37 entry now correctly says "New Section 1, Your Health Visiting team".

## 15 November 2026 – guide version 2.39

- Checklist (Section 2, page 1) reworded: "Before you sign in, please run the checklist to ensure that everything is ready." The 2 information pages and 4 questions are now bullet points, with a space between paragraphs. The summary line now reads "A summary at the end shows what to do next or where to get help."

## 15 November 2026 – guide version 2.38

- Checklist (Section 2, page 1): title shortened to "Checklist", also in Contents and in the three "return to the checklist" links in Troubleshooting.
- The large "Begin the checklist" button is removed; the Begin button at the bottom is green and pulses, like Signing in.
- Wording: "Tap Begin to start the checklist."

## 15 November 2026 – guide version 2.37

- New Section 1, "Your Health Visiting team", is its own page between the Introduction and the Checklist (Introduction → Next → Section 1 → Next → Section 2 Checklist). It is a copy of the team finder page, with its own Locality and team choices.
- The original "Your Health Visiting team" page stays in Contact & support.
- Sections renumbered: Checklist 2, Signing in 3, Troubleshooting 4, Contact & support 5. Contents shows the new numbers and its "Your Health Visiting team" row opens Section 1.
- The guide now has 70 pages; page counts and progress bars updated.
- Printing: the Section 1 copy shows a pointer to Contact & support instead of repeating all 23 teams.

## 15 November 2026 – guide version 2.36

- Contents: "Cover page" added as the first entry and "Your Health Visiting team" after Introduction (it opens the existing page in Contact & support). The "Select Next" prompt now uses the standard information box, on Contents and Introduction. The Contents title box is shorter so that seven entries fit.
- Signing in, page 1: the large "Begin signing in" button is removed; the bottom Begin button is green.
- Step 1, Restart your iPhone: three short steps, with how to turn the iPhone off and on in an information box.
- Step 6: the "Not asked for a code?" box is removed.
- Step 9: title changed to "Checking your details".

## 15 November 2026 – guide version 2.35

- Text sizes now follow Apple's recommendations for iPhone: main text, answer options, boxes and buttons 17; supporting text 15; labels 12 to 13; nothing under 11 except the lettering in the GMCA logo.
- A few tight pages use 15 for detail text so that every page still fits one screen.
- Downloaded copies (no scripts) re-tuned for the larger text.
- The `/preview/` trial has been removed now that it is the live guide.

## 15 November 2026 – preview: Apple text sizes

- A trial version is published at `/preview/` with text sizes following Apple's iOS text styles (body 17, secondary 15, labels 12 to 13, nothing under 11). The live guide is unchanged at v2.34.

## 15 November 2026 – guide version 2.34

- Page height: pages are now sized to the visible part of the screen (100dvh) instead of the screen with the browser toolbars hidden (100vh). On an iPhone in Chrome this was 736 against a visible 637, so the bottom 99 px of some pages sat behind Back, Contents and Next.
- Small links: in-text links keep their look but respond to taps across a 44 px-high area (55 of 69 links; the 14 left are in Troubleshooting).

## 15 November 2026 – guide version 2.33

- Introduction: the "GM Early Years App Account Support" section is replaced by one line pointing to Contact & support, where the support details already are.
- Testing aid: adding `?debug` to the website address shows a small read-out of the screen sizes the browser reports on each page. It is not shown otherwise.

## 15 November 2026 – guide version 2.32

- Signing in pages: the guide now measures the visible screen more cautiously (smallest of the window, dynamic viewport and visual viewport) and re-measures after the browser toolbars settle, so the bottom of the page is not cut off.
- Downloaded copies (no scripts): more room is kept below each Signing in screenshot.

## 15 November 2026 – guide version 2.31

- Printing now gives the whole guide (about 42 A4 pages) instead of only the page on screen. Both answers to each checklist question and every Health Visiting team are printed.
- Cover: new full photo; the "Greater Manchester – Doing Digital Differently" wording is a separate layer and is no longer cropped.
- Cover start button now reads "Start".
- NHS login Support Team page: larger NHS login logo.
- "NHS Login" corrected to "NHS login" in 14 places.
- Menu titles for checklist questions 2 and 4 now match the short titles on the pages.

## 15 November 2026 – guide version 2.30

- Signing in (steps 1 to 15): every screenshot is now the same width and starts the same distance below the text. On a short screen the picture shows less of the phone screen instead of shrinking.
- "Tap to enlarge" now sits under each Signing in screenshot, so it no longer covers a highlighted button.
- Pages now fit without scrolling on a 375 × 637 screen (iPhone with the browser toolbars showing).

## 15 November 2026 – website created

- Guide version 2.29 (review draft, iPhone edition) published as `index.html`, unchanged from the delivered file.
- Added the 404 page, validation scripts and the GitHub Pages deployment workflow.
