# The guide's map (mock-up 6.90, 25 Dec 2026)

How the guide is put together, and where every Back, Next, Done, Finish and Contents button leads.
Made by walking every route with real taps (`scripts/check_routes_690.py` keeps it true).
This is the map for the Professional and Dark cinema looks. Classic pages keep the old page-by-page order.

## The four rules

1. **Back** goes one step back along the way you came. Never forward, never into something you already left.
2. **Done, Finish, and Next at the end** go back to the menu you chose it from.
3. **Contents** (top right of every screen) opens Contents from anywhere. **Back on Contents** puts you back exactly where you were, on the same screen.
4. **The same name leads to the same place**, wherever it is listed.

## The map

```
COVER
│  Start the guide ─────────────► WELCOME (4 parts, one page)
│                                   1 Welcome
│                                   2 Using this guide
│                                   3 A handy tip
│                                   4 HOW CAN WE HELP?   ◄── the hub
│                                        │
│        ┌───────────────────────────────┼─────────────────────────────┬───────────────┐
│        ▼                               ▼                             ▼               ▼
│  YOUR HEALTH VISITING TEAM       HOW TO SIGN IN                TROUBLESHOOTING     SEARCH
│  (Start here)                    3 things to know              (5 choices)         THIS GUIDE
│  2 things to know                7 steps, each a video             │
│  Your area                       You're signed in                  │
│  Your team                       Finish ► back to the menu         │
│  Your team's card                                                  │
│  Done ► back to the menu                                           │
│                                                                    │
│   ┌──────────────────────┬──────────────────────┬─────────────────┼──────────────────┐
│   ▼                      ▼                      ▼                 ▼                  ▼
│  SIGN-IN               NHS LOGIN              GM EARLY YEARS     GETTING            STILL NEED
│  TROUBLESHOOTER        PROBLEMS               APP                SET UP             HELP?
│  1 Before you sign in  Check your NHS login   Account holder     How to install     Email GM Early
│    (5 checks)            (5 steps)            Someone else         the App (4       Years App
│  2 How to sign in      No NHS login yet       Partner's details    steps) ► Sign    Support
│    (asks after each    Cannot sign in         Details don't        in ► How to
│    step; No ► What     Forgot password          match              sign in
│    happened? ► a help  No security code       No Activation      Add to Home
│    page ► back to      Cannot open email        Link               Screen
│    that step)          New mobile number      No App code        GM Early Years
│  Finish ► back to      Name has changed       Your Health          App Support
│  Troubleshooting       NHS login Support        Visiting team
│
└─ CONTENTS (top right of every screen; Settings and Search at its top right)
     Start here               Your Health Visiting team
     The guide in 3 stages    1 How to sign in · 2 Troubleshooting · 3 SUPPORT CONTACTS
     More                     Welcome · Cover page · Accessibility · About this guide

   SUPPORT CONTACTS
     Your Health Visiting team
     NHS login Support            (links to the NHS login website)
     GM Early Years App Support   (3 problems ► what to do ► Email, or NHS login Support)
     Other formats                ► Accessibility

   ABOUT THIS GUIDE ► Document control · Accessibility statement (4 pages) · Your privacy · Revision history
   SETTINGS         ► the look (Professional, Dark cinema, Classic pages) · Clear my answers
```

## Where each button lands

| You are on | Back (first screen) | Done / Finish / Next at the end | Contents, then Back |
|---|---|---|---|
| Welcome, parts 1 to 3 | the part before; part 1: the cover | the next part | the same part |
| How can we help? | A handy tip | Next = the first choice (Your Health Visiting team) | How can we help? |
| Your Health Visiting team | where you chose it | Done: where you chose it. Next with nothing chosen: stays, the choices ask to be tapped | the screen you left (the card, say) |
| How to sign in (run-through) | where you chose it | Finish: the nearest menu you came through (How can we help?, Contents, Search, Getting set up ...); none: the cover. Still can't sign in? Get help: the Sign-in troubleshooter (from 7.07; it was Troubleshooting) | the step you left |
| Troubleshooting | where you chose it | (a menu: Back only) | Troubleshooting |
| Sign-in troubleshooter | Troubleshooting | Next = the part marked Start here / Up next; both done: Finish = Troubleshooting | the troubleshooter |
| Before you sign in | the troubleshooter | its end: the troubleshooter, with its tick | the part you left |
| How to sign in (troubleshooter) | the troubleshooter | its end: the troubleshooter; a step answered No: that step's What happened? list | the step you left |
| A help page opened from a step | that step | Done: that step | the help page |
| NHS login problems, GM Early Years App, Getting set up | Troubleshooting | (menus: Back only) | the same menu |
| A problem page | its list | Done: its list | the problem page |
| Check your NHS login, How to install the App | their list | end: their list (Install: Sign in ► How to sign in) | the step you left |
| Support Contacts | where you chose it | Next = the first choice | Support Contacts |
| NHS login Support | where you chose it | Done: where you chose it | NHS login Support |
| GM Early Years App Support | where you chose it | Its menus: Back only (from 7.07; Next used to open Accessibility). Done (on an answer): where you chose it | the answer you left |
| Contents | where you were | (Back only) | |
| Search | where you were | a result's Back: Search | Search |

## A page opened by its address (a shared link, a bookmark)

There is no "way you came", so Back goes to the page's parent in the map: Contents ► the cover; Troubleshooting, Support
Contacts, How to sign in, Accessibility, About, Search, Settings ► Contents; the troubleshooter and the four Troubleshooting
menus ► Troubleshooting; Before you sign in ► the troubleshooter; the Support Contacts pages ► Support Contacts.

## What was wrong in 6.88 (and is put right in 6.90)

1. How can we help? ► Contents ► Back started the Welcome again from part 1.
2. GM Early Years App Support: Done always went to Support Contacts, even from Getting set up; Back then bounced between the two.
3. Contents ► Your Health Visiting team opened a different version from the one on How can we help? (its card led on to How to sign in).
4. Find your team: Next with no team chosen left it.
5. After Contents ► Back, Back on App Support's first screen went to Contents, not to where you came from.
6. How to sign in's Finish went to the cover unless it was opened from Contents, Search or How can we help?.
7. The troubleshooter's Finish went to the cover.
8. Before you sign in: Back on its first screen showed an opening screen you never came through.
9. A page opened by its address went Back along the old page order (Troubleshooting ► How to sign in).
10. Search listed Your Health Visiting team twice.

## Not changed, for David to decide

- The cover still lists How to sign in, Troubleshooting, Support Contacts (not Your Health Visiting team).
- Start the guide always plays the Welcome from part 1, even the second time.
- On How can we help? and Support Contacts, Next takes the first choice.
- Accessibility ► Next runs on through About this guide, Document control and the statements (the old page order).
