#!/usr/bin/env bash
# The page's header image (Bethesda.net: 3640 x 900, at most 6 MB): a blurred copy of one clean screenshot as the backdrop, the sharp screenshot feathered into it, and the title plate beside the figure.
# The page crops the header to about the centre 16:9 slice (x 1020 to 2620 of 3640), so the plate and the figure both sit inside that slice (the 2026-12-07 header put the plate outside it and the page cut it off).
# Usage: bash build/title/make-header.sh SCREENSHOT.png OUT.jpg [FIG_X]    (run from the VS Code sandbox; needs Chrome (flatpak) and ffmpeg)
#   FIG_X = the figure's centre in the screenshot, in pixels from its left edge (default 770 for the 1280 x 800 shot of 2026-12-07). Screenshot and output are game images: keep them under work/.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
SHOT="$(realpath "$1")"; OUT="$(realpath -m "$2")"; FIGX="${3:-770}"
DIR="$(dirname "$OUT")"; PLATE="$DIR/title-plate.png"
cp "$HERE/title-plate.html" "$DIR/title-plate.html"
flatpak-spawn --host flatpak run --filesystem="$HOME/Repos/fo4-assault-frame/work" com.google.Chrome --headless --disable-gpu --no-sandbox --hide-scrollbars \
  --default-background-color=00000000 --window-size=1200,300 --screenshot="$PLATE" "file://$DIR/title-plate.html" >/dev/null 2>&1
SW=$(ffprobe -v error -select_streams v:0 -show_entries stream=width -of csv=p=0 "$SHOT"); SH=$(ffprobe -v error -select_streams v:0 -show_entries stream=height -of csv=p=0 "$SHOT")
FGW=$(( SW * 900 / SH ))                 # the sharp shot, scaled to the header's height
FIGC=2420                                # where the figure's centre lands: right third of the safe slice
X0=$(( FIGC - FIGX * 900 / SH ))
PLATE_W=720; PLATE_X=1070; PLATE_Y=$(( (900 - PLATE_W / 4) / 2 ))
ffmpeg -v error -y -i "$SHOT" -i "$PLATE" -filter_complex "\
[0:v]split[a][b];\
[a]scale=3640:-1,crop=3640:900,boxblur=40:4,eq=brightness=-0.04[bg];\
[b]scale=${FGW}:900,format=yuva444p,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='255*min(1,min(X,W-1-X)/220)'[fg];\
[1:v]scale=${PLATE_W}:-1:flags=lanczos[t];\
[bg][fg]overlay=${X0}:0[m];[m][t]overlay=${PLATE_X}:${PLATE_Y}" -frames:v 1 -q:v 2 "$OUT"
echo "$OUT"; ls -l "$OUT" | awk '{print $5" bytes"}'
