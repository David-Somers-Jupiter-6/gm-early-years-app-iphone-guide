#!/usr/bin/env bash
# Photographs the guide on every device, one after another, on this Mac.
# Used by .github/workflows/iphone-screenshots.yml. Needs SITE, PAGES, APPEARANCE, VERSION
# and GITHUB_STEP_SUMMARY in the environment. Writes shots/shots-SITE-DEVICE/ folders.
# ONLY (optional): the devices to photograph, by their number below, e.g. "1" or "1 2" or "3,4,5". Empty = all five.
# From 20 Dec 2026 the workflow gives each device its own Mac (one after another): one long job for all five
# kept losing its Mac after about an hour, and then nothing was saved.
set -uo pipefail
base="https://david-somers-jupiter-6.github.io/gm-early-years-app-iphone-guide/"
case "$SITE" in
  trial)        url="${base}preview/" ;;
  live)         url="${base}" ;;
  simple-trial) url="${base}simple/preview/" ;;
  simple-live)  url="${base}simple/" ;;
esac
echo "Photographing $url"
# folder name | devices in order of preference (the first one the Simulator can make is used)
devices='1-iPhone-SE-smallest|iPhone SE (3rd generation)|iPhone SE (2nd generation)
2-iPhone-11-Davids-phone|iPhone 11|iPhone XR|iPhone 11 Pro Max
3-iPhone-standard-size|iPhone 17|iPhone 16|iPhone 15
4-iPhone-Pro-Max-largest|iPhone 17 Pro Max|iPhone 16 Pro Max|iPhone 15 Pro Max
5-iPad|iPad (A16)|iPad (10th generation)|iPad Air 11-inch (M3)|iPad Air 11-inch (M2)'
failed=""
while IFS= read -r line; do
  line="${line#"${line%%[![:space:]]*}"}"   # trim leading spaces
  slug="${line%%|*}"; list="${line#*|}"
  if [ -n "${ONLY:-}" ] && ! echo " ${ONLY//,/ } " | grep -q " ${slug%%-*} "; then continue; fi
  out="shots/shots-$SITE-$slug"
  echo "::group::$slug"
  if python3 scripts/iphone_sim/shoot.py "$url" "$out" "$list" \
       --pages "$PAGES" --appearance "$APPEARANCE" --expect-version "$VERSION" --budget "${BUDGET:-30}"; then
    cat "$out/summary.md" >> "$GITHUB_STEP_SUMMARY"
  else
    failed="$failed $slug"
    echo "### $slug: screenshots failed – see the log" >> "$GITHUB_STEP_SUMMARY"
  fi
  echo "::endgroup::"
  VERSION=""   # only the first device needs to wait for the new version
done <<< "$devices"
if [ -n "$failed" ]; then echo "::error::Screenshots failed for:$failed"; exit 1; fi
