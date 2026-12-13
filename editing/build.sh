#!/usr/bin/env bash
# build.sh — assembles the final vertical film from the inspected clips.
#
# Picture : 5 clips -> 1080x1920, one grade, dissolves at the waterline
# Audio   : audio/bed.wav (built by editing/make_audio.py)
# QC      : refuses to export if editing/qc.py reports a blocking failure
#
# Usage:  bash editing/build.sh
set -euo pipefail
cd "$(dirname "$0")/.."

FF="${FFMPEG:-ffmpeg}"
# resolve to an absolute path so later subshells and PATH changes can't lose it
case "$FF" in
  /*) : ;;
  *)  if command -v "$FF" >/dev/null 2>&1; then FF="$(command -v "$FF")"; fi ;;
esac
# allow FFMPEG to point at a full path (e.g. a downloaded static build)
if [ -x "$FF" ]; then FF_DIR="$(dirname "$FF")"; export PATH="$FF_DIR:$PATH"; fi
OUT="final-video/chicken-rescue-final.mp4"
mkdir -p build final-video

echo "== 1/4  quality gate =="
if command -v python3 >/dev/null && python3 -c "import cv2" 2>/dev/null; then
  python3 editing/qc.py || { echo "QC FAILED — not exporting."; exit 1; }
else
  echo "   (skipped: opencv not installed in this interpreter)"
fi

echo "== 2/4  audio bed =="
[ -f audio/bed.wav ] || python3 editing/make_audio.py

echo "== 3/4  picture =="
# Per-clip normalisation to 1080x1920 @ 24fps, then concat with cross-dissolves.
# The grade lifts shadows and warms highlights so the underwater teal and the
# ice-top sunrise read as one film instead of two.
COMMON="scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=24,setsar=1"
GRADE="eq=contrast=1.06:brightness=0.015:saturation=1.05,unsharp=5:5:0.7:5:5:0.0"

i=0
for c in 01 02 03 04 05; do
  i=$((i+1))
  "$FF" -hide_banner -loglevel error -y -i "build/clips/$c.mp4" \
    -vf "$COMMON,$GRADE" -an -c:v libx264 -preset medium -crf 17 \
    -pix_fmt yuv420p "build/n$i.mp4"
  echo "   normalised $c"
done

# Cross-dissolve between clips: 0.5s, except into clip 5 (1.2s, a slower fall into quiet)
# Offsets are cumulative: each dissolve eats its own duration out of the timeline.
#   after xfade1: 10 + 10 - 0.6           = 19.40
#   after xfade2: 19.40 + 10 - 0.6        = 28.80
#   after xfade3: 28.80 + 10 - 0.6        = 38.20
#   a 1.4s dissolve into the last clip must therefore start at 38.20 - 1.4
FILTER="[0:v][1:v]xfade=transition=fade:duration=0.6:offset=9.40[v1];"
FILTER+="[v1][2:v]xfade=transition=fade:duration=0.6:offset=18.80[v2];"
FILTER+="[v2][3:v]xfade=transition=fade:duration=0.6:offset=28.20[v3];"
FILTER+="[v3][4:v]xfade=transition=fade:duration=1.4:offset=36.80[vout]"

"$FF" -hide_banner -loglevel error -y \
  -i build/n1.mp4 -i build/n2.mp4 -i build/n3.mp4 -i build/n4.mp4 -i build/n5.mp4 \
  -filter_complex "$FILTER" -map "[vout]" \
  -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -r 24 -movflags +faststart \
  build/picture.mp4
echo "   picture assembled"

echo "== 4/4  mux =="
# No -shortest: it would cut the score's resolving note. Instead, pad the last
# video frame by 2.2s so the final chord can ring out over a held image.
"$FF" -hide_banner -loglevel error -y \
  -i build/picture.mp4 -i audio/bed.wav \
  -filter_complex "[0:v]tpad=stop_mode=clone:stop_duration=2.2[v]" \
  -map "[v]" -map 1:a:0 \
  -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -r 24 \
  -c:a aac -b:a 192k -ar 48000 -ac 2 \
  -movflags +faststart "$OUT"

echo
echo "wrote $OUT"
"$FF" -hide_banner -i "$OUT" 2>&1 | grep -E "Duration|Stream #"
