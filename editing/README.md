# editing/

Free, open-source assembly tooling for this project. No paid software is required.

## Status

No editing script exists yet. Per the project plan, an assembly script is added **only when the generated clips are available** or when explicitly requested as a template.

## Stack

| Tool | Role |
| --- | --- |
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | Trim, concatenate, scale, normalize frame rate, mix audio, transitions, H.264 MP4 export |
| [MoviePy](https://github.com/Zulko/moviepy) | Python timeline assembly, compositing, titles, custom effects |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | Optional local transcription / subtitles (model downloads on first use) |

## Environment

From the repository root:

```bash
./setup_video_tools.sh
```

That script requires Python 3 and FFmpeg (`ffmpeg` + `ffprobe` on `PATH`), creates `video-editing-venv/`, and installs the pinned packages in [`requirements.txt`](../requirements.txt):

```text
moviepy==2.2.1
faster-whisper==1.2.1
```

## Planned pipeline

1. Verify each clip with `ffprobe` — order, duration, dimensions, frame rate, audio streams.
2. Trim and order scenes 01 → 10.
3. Normalize all clips to 1080 × 1920 / one frame rate.
4. Add transitions and authorized audio (music, narration, SFX).
5. Optionally generate subtitles with faster-whisper.
6. Export vertical H.264 MP4 and upload to Drive `final-video/`.
