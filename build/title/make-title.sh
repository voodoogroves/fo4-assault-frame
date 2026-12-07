#!/usr/bin/env bash
# The page's title image: a plate drawn from code (title-plate.html: vector shapes, a grain filter and text; no image-generation model) laid on an in-game screenshot.
# Usage: bash build/title/make-title.sh SCREENSHOT.png OUT.png [CROP_Y]    (run from the VS Code sandbox; needs Chrome (flatpak) and ffmpeg)
# With CROP_Y the screenshot is first cropped to 1280x723 (Bethesda.net's Creations image size) starting CROP_Y pixels from the top.
# The screenshot and the output are game images: keep them in the git-ignored work/ folder, never commit them.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
SHOT="$(realpath "$1")"; OUT="$(realpath -m "$2")"; CROP="${3:-}"
PLATE="$(dirname "$OUT")/title-plate.png"
# Chrome (a flatpak) can only read under work/, so the plate source is copied beside the output first
cp "$HERE/title-plate.html" "$(dirname "$OUT")/title-plate.html"
flatpak-spawn --host flatpak run --filesystem="$HOME/Repos/fo4-assault-frame/work" com.google.Chrome --headless --disable-gpu --no-sandbox --hide-scrollbars \
  --default-background-color=00000000 --window-size=1200,300 --screenshot="$PLATE" "file://$(dirname "$OUT")/title-plate.html" >/dev/null 2>&1
# the plate, 560 px wide, 24 px in from the top-left corner
if [ -n "$CROP" ]; then BASE="crop=1280:723:0:$CROP,"; else BASE=""; fi
ffmpeg -v error -y -i "$SHOT" -i "$PLATE" -filter_complex "[0:v]${BASE}null[b];[1:v]scale=560:-1:flags=lanczos[t];[b][t]overlay=24:24" "$OUT"
echo "$OUT"
