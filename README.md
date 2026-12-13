# GM Early Years App – iPhone sign-in guide (Carer role)

A screen-by-screen guide for parents and primary carers who are having trouble signing in to their GM Early Years App account on an iPhone. It helps them find out what is stopping them and shows what to do next.

**Website:** https://david-somers-jupiter-6.github.io/gm-early-years-app-iphone-guide/

| | |
|---|---|
| Current version | 5.63 (iPhone edition) |
| Pages | 53: Welcome (cover, contents; Start the guide opens a welcome presentation that ends with How can we help?), Your Health Visiting team, then the guide in 4 stages: 1 Before you sign in (five checks, as a presentation), 2 How to sign in (six steps, as a presentation), 3 Troubleshooting and 4 Support and contacts (each a presentation that asks what you need); then About this guide |
| Owner | GMDP Support Team, GMCA |
| Hosting | GitHub Pages, deployed by GitHub Actions |

## How the site works

The guide is one self-contained file, `index.html`, plus short video clips in `clips/` for Installing the App and Signing in. Fonts, images and scripts are embedded, so it loads nothing from other websites and collects no information about the reader. The only outside links go to NHS login's own help pages.

## What is in this repository

| File | Purpose |
|---|---|
| `index.html` | The published guide |
| `preview/` (when present) | A trial version for review, published at `/preview/`. Not the live guide. |
| `v4/` | Archive of the version 4 design (4.16, the last version before the new design), with its own copy of the clips and icons, published at `/v4/`. Do not change it. Git tag `design-v4`. |
| `clips/` | Short guided clips (Installing the App, Signing in); made-up details only |
| `404.html` | "Page not found" page that points back to the guide |
| `releases/` | A named copy of each published version |
| `scripts/validate_site.py` | Checks run before every deployment (structure, links, alt text, self-containment) |
| `scripts/check_javascript.py` | Checks the guide's embedded JavaScript for syntax errors |
| `.github/workflows/deploy-pages.yml` | Validates, then publishes to GitHub Pages |
| `DEPLOYMENT.md` | One-time GitHub set-up and how to publish a new version |
| `CHANGELOG.md` | What changed in each published version |
| `.nojekyll` | Tells GitHub Pages to serve the files as they are |

## Simple guide (trial version of the guide)

A much shorter guide, built around one idea: follow 8 steps, and if you get stuck, each step tells you who can help. 13 pages: cover, Before you start, 8 sign-in steps, Still not working?, Contacts (Health Visiting team finder and NHS login Support), Accessibility and privacy.

- Live: https://david-somers-jupiter-6.github.io/gm-early-years-app-iphone-guide/simple/
- Trial: https://david-somers-jupiter-6.github.io/gm-early-years-app-iphone-guide/simple/preview/

Built by `scripts/simple/gen.py VERSION OUT.html [trial]` from `scripts/simple/` (styles, script, screenshots cropped from the full guide, team data). To publish a new version: save it as `releases/GM_Early_Years_App_Simple_Guide_vX.X.html`, copy it over `simple/index.html`, build the trial copy into `simple/preview/index.html` (with `trial`), set `CACHE` in `simple/sw.js` to `ey-simple-vX.X`, then run `python3 scripts/validate_simple.py`. Check every page with `python3 scripts/simple/check.py FILE OUTDIR` (16 iPhone sizes and Dark Mode) and `python3 scripts/simple/axe_check.py FILE AXE_JS` (accessibility; `npm install axe-core@4`). Home Screen name: "EY Sign-in" (trial "EY Simple").

## Publishing a new version

1. Save the new guide as `releases/GM_Early_Years_App_iPhone_vX.XX.html`.
2. Copy the same file over `index.html`.
3. Add a line to `CHANGELOG.md`.
4. Commit and push to `main`. GitHub Actions validates the guide and publishes it, usually within two minutes.

Run the checks locally first with:

```
python3 scripts/validate_site.py
python3 scripts/check_javascript.py
```

## Support

For help with a GM Early Years App account, contact the GMDP Support Team. GMDP Support cannot set up or troubleshoot NHS login accounts; the guide points to NHS login's own support for those.
