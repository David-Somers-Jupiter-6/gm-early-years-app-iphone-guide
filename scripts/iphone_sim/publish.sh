#!/usr/bin/env bash
# Puts small copies of the latest screenshots on the "iphone-shots" branch, so any Claude session
# (and David on GitHub) can look at them without downloading the zips.
# usage: publish.sh SITE RAW_DIR PUB_DIR
#   SITE    trial | live | simple-trial | simple-live
#   RAW_DIR folder holding one shots-SITE-DEVICE folder per device (from actions/download-artifact)
#   PUB_DIR a checkout of the iphone-shots branch (or an empty folder)
# The branch keeps only the newest set for each site: it is rewritten as one commit every time.
set -euo pipefail
shopt -s nullglob
SITE=$1; RAW=$2; PUB=$3
IM=convert; command -v magick >/dev/null && IM=magick
MONTAGE=montage; command -v magick >/dev/null && MONTAGE="magick montage"

rm -rf "${PUB:?}/$SITE"
mkdir -p "$PUB/$SITE"
version=unknown
for dev in "$RAW"/shots-"$SITE"-*/; do
  [ -d "$dev" ] || continue
  name=$(basename "$dev"); name=${name#shots-"$SITE"-}
  out="$PUB/$SITE/$name"; mkdir -p "$out"
  [ -f "$dev/summary.md" ] && cp "$dev/summary.md" "$out/summary.md"
  v=$(grep -oE 'site: \*\*[0-9.]+' "$dev/summary.md" 2>/dev/null | grep -oE '[0-9.]+$' || true)
  [ -n "$v" ] && version=$v
  pngs=("$dev"/*.png)
  for p in "${pngs[@]}"; do
    # half size, JPEG: easy to open on a phone and small enough to keep in git
    $IM "$p" -resize 50% -quality 82 "$out/$(basename "${p%.png}").jpg"
  done
  jpgs=("$out"/[0-9]*.jpg)
  if [ ${#jpgs[@]} -gt 0 ]; then
    # one overview picture with every page, labelled
    $MONTAGE "${jpgs[@]}" -tile 8x -geometry 180x+6+6 -pointsize 12 -label '%t' "$out/_all-pages.jpg"
  fi
done
rmdir "$PUB/$SITE" 2>/dev/null && echo "No screenshots found for $SITE" || true

{
  echo "# iPhone screenshots (real Safari)"
  echo
  echo "The newest screenshots for each guide, made by the **iPhone screenshots (real Safari)** workflow."
  echo "Each device folder has one picture per page and \`_all-pages.jpg\` with every page together."
  echo "Full-size pictures are in the workflow run's Artifacts."
  echo
  echo "| Guide | Version | Taken (UTC) | Devices |"
  echo "|---|---|---|---|"
} > "$PUB/README.md.new"
touch "$PUB/.index"
grep -v "^$SITE|" "$PUB/.index" > "$PUB/.index.tmp" || true
echo "$SITE|$version|$(date -u '+%Y-%m-%d %H:%M')" >> "$PUB/.index.tmp"
sort "$PUB/.index.tmp" > "$PUB/.index"; rm "$PUB/.index.tmp"
while IFS='|' read -r s v t; do
  devs=$(for d in "$PUB/$s"/*/; do n=$(basename "$d"); printf '[%s](%s/%s/_all-pages.jpg) ' "$n" "$s" "$n"; done)
  [ -n "$devs" ] && echo "| $s | $v | $t | $devs|" >> "$PUB/README.md.new"
done < "$PUB/.index"
mv "$PUB/README.md.new" "$PUB/README.md"
echo "Published $SITE version $version"
