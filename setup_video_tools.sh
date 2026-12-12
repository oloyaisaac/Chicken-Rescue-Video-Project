#!/usr/bin/env bash
set -euo pipefail

if ! command -v python3 >/dev/null 2>&1; then
  printf '%s\n' 'Python 3 is required.' >&2
  exit 1
fi

if ! command -v ffmpeg >/dev/null 2>&1; then
  printf '%s\n' 'FFmpeg is required. Install it with your operating system package manager and ensure ffmpeg and ffprobe are on PATH.' >&2
  exit 1
fi

python3 -m venv video-editing-venv
./video-editing-venv/bin/python -m pip install --upgrade pip
./video-editing-venv/bin/python -m pip install -r requirements.txt

printf '%s\n' 'Free video-editing environment created in video-editing-venv.'
./video-editing-venv/bin/python -I -c "import moviepy, faster_whisper; print('MoviePy and faster-whisper imports verified.')"
ffmpeg -version
