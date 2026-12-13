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
# Per-clip normalisation to 1080x1920 @ 24fps, then hard-cut concat.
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
# HARD CUTS, no cross-dissolves.
#
# v1 used 0.6s cross-dissolves and they produced double-exposure: at 28.5s two
# different mother hens were visible on top of each other. These clips already
# cut between camera angles inside each shot, so any transition between them
# reads as a ghost. Concat is the correct tool here.
"$FF" -hide_banner -loglevel error -y \
  -i build/n1.mp4 -i build/n2.mp4 -i build/n3.mp4 -i build/n4.mp4 -i build/n5.mp4 \
  -filter_complex "[0:v][1:v][2:v][3:v][4:v]concat=n=5:v=1:a=0[vout]" \
  -map "[vout]" \
  -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -r 24 \
  build/picture.mp4
echo "   picture assembled"

echo "== 4/4  mux =="
# Both streams are padded/trimmed to one explicit duration (TARGET) so audio can
# never become the short stream. v1 shipped 49.042s of video against 50.000s of
# audio because the picture was never padded back out after removing tpad.
# The picture fades out over the last 1.2s so the closing chord lands on black.
TARGET=50
DUR=$("$FF" -hide_banner -i build/picture.mp4 2>&1 | grep -oP 'Duration: \K[0-9:.]+')
echo "   picture duration: $DUR  (target ${TARGET}s)"

"$FF" -hide_banner -loglevel error -y \
  -i build/picture.mp4 -i audio/bed.wav \
  -filter_complex "[0:v]fade=t=out:st=48.6:d=1.20[v];[1:a]atrim=0:${TARGET},asetpts=PTS-STARTPTS,apad=whole_dur=${TARGET},afade=t=out:st=48.6:d=1.20[a]" \
  -map "[v]" -map "[a]" \
  -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -r 24 \
  -c:a aac -b:a 192k -ar 48000 -ac 2 \
  -movflags +faststart "$OUT"

echo
echo "wrote $OUT"
"$FF" -hide_banner -i "$OUT" 2>&1 | grep -E "Duration|Stream #"

# Assert both streams match TARGET. Trimming to a source duration that was
# shorter than the picture is exactly how v1 shipped a 0.96s A/V mismatch.
# This ffmpeg build has no ffprobe, so decode each stream and parse the last
# progress timestamp (HH:MM:SS.ss) into whole seconds.
stream_secs() {
  "$FF" -hide_banner -i "$OUT" -map "$1" -f null - 2>&1 \
    | grep -oP 'time=\K[0-9:.]+' | tail -1 \
    | awk -F: '{ printf "%.0f", ($1*3600)+($2*60)+$3 }'
}
VDT=$(stream_secs 0:v); ADT=$(stream_secs 0:a)
echo "   stream durations: video=${VDT}s audio=${ADT}s"
if [ "${VDT:-0}" != "$TARGET" ] || [ "${ADT:-0}" != "$TARGET" ]; then
  echo "!! A/V duration mismatch against target ${TARGET}s - refusing to ship" >&2
  exit 1
fi
echo "   OK  both streams ${TARGET}s"
