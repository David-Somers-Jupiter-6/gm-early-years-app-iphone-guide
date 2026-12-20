#!/usr/bin/env bash
# Puts the screenshots in RAW_DIR on the "iphone-shots" branch (small copies, one commit only).
# Used by .github/workflows/iphone-screenshots.yml. Needs GH_TOKEN, REPO and GITHUB_STEP_SUMMARY in the environment.
# usage: push_branch.sh SITE RAW_DIR
set -euo pipefail
SITE=$1; RAW=$2
here=$(cd "$(dirname "$0")" && pwd)
command -v convert >/dev/null || { sudo apt-get update -qq && sudo apt-get install -y -qq imagemagick; }
url="https://x-access-token:${GH_TOKEN}@github.com/${REPO}.git"
rm -rf pub
git clone --quiet --depth 1 --branch iphone-shots "$url" pub || { mkdir pub && git -C pub init --quiet -b iphone-shots; }
bash "$here/publish.sh" "$SITE" "$RAW" pub
cd pub
git config user.name "github-actions[bot]"
git config user.email "41898088+github-actions[bot]@users.noreply.github.com"
# one commit only, so old pictures don't pile up in the repository
git checkout --quiet --orphan fresh
git add -A
git commit --quiet -m "iPhone screenshots: $SITE ($(date -u '+%Y-%m-%d %H:%M') UTC)"
git push --quiet --force "$url" fresh:iphone-shots
echo "Screenshots: https://github.com/${REPO}/tree/iphone-shots" >> "$GITHUB_STEP_SUMMARY"
