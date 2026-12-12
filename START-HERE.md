# Chicken Rescue Video Project — START HERE

Last updated: 2026-12-12

## Canonical project location

Google Drive folder (media handoff and canonical archive): **Chicken Rescue Video Project**

https://drive.google.com/drive/folders/1hIA8lvgrEz4TrWAUu84awVu1Hlb1CnUe

GitHub repository (source files, prompts, documentation, editing scripts):

https://github.com/oloyaisaac/Chicken-Rescue-Video-Project

The repository was connected on 2026-12-12 and follows the structure in `GITHUB-HANDOFF.md`.

## Generator reality — read this first

The user generates clips in **Google Flow**: 10-second clips at **10 credits each**, and the user has **50 credits**. That is **exactly 5 clips, with no retries**. The original 10-scene plan could not be produced and has been replaced.

**Use `FLOW-5-CLIP-EDIT.md`** (`prompts/FLOW-5-CLIP-EDIT.md`, also at the root of the Drive folder). It holds 5 clips carrying two story beats each.

## Why the prompts changed

The original 10-scene prompts had two **missing causes** — things the audience never sees happen:

- **The ice broke with no cause.** Scene 1 ended "the ice must not crack yet"; scene 2 opened on a hole already there.
- **The legs tangled with no cause.** Scene 3 put the weeds "far below"; scene 5 opened with weeds already around the legs.

Both now happen on screen inside a clip. Rule for all future prompts: **every consequence gets its cause on screen**, in the same shot.

## Project purpose

Create an emotional, family-friendly video about a mother hen rescuing her chick from beneath a frozen lake, using:

1. Consistent AI-generated scene images and motion prompts.
2. Google Flow as the image-to-video generator.
3. Google Drive for media handoff.
4. Free, open-source local tools for editing and final MP4 assembly.
5. This GitHub repository for project files, prompts, documentation, and editing code.

The user does not want to pay for video-editing software.

## Current status

### Completed

- Selected cinematic 3D animation and vertical 9:16 delivery.
- Planned a 10-scene story, then consolidated it to 5 clips for the Flow budget.
- Created and visually inspected the master character reference and all 10 scene images.
- Standardized the PNGs to **1080 × 1920**.
- Wrote a motion prompt for every scene, then rewrote them as 5 two-beat clips with the logic gaps closed.
- Created `storyboard.html`, `scene-prompts.md`, and this Drive archive.
- Connected the GitHub repository on 2026-12-12.
- Generated two new frames specifically to fix continuity: `clip1-lastframe-break-instant.png` and `clip3-firstframe-dive-to-tangle.png` (in `archive/images/`).
- Reorganised delivery into one folder per clip under `flow/`: each holds one start-frame image and one prompt. Old scene prompts moved to `prompts/reference/`.

### Not completed yet

- No clips have been generated in Flow yet.
- No final video has been assembled.
- No audio bed has been built (it depends on the final clip timings).
- No credentials or secrets are stored in this project.

## Division of labour — important

| Who | Does |
| --- | --- |
| **User** | Generates the 5 Flow clips and uploads them to `generated-clips/`. Supplies no audio. |
| **Agent** | Inspects clips, edits, **builds the entire audio bed** (score, ambience, SFX, optional narration), and exports the final MP4. |

Do not ask the user for music, voiceover, or sound effects.

## The 5 clips

| Clip | Beats | First frame |
| --- | --- | --- |
| 1 | Calm walk → ice cracks on screen → chick falls through | `01-walking-on-ice.png` |
| 2 | Chick sinks → mother dives after it | `03-chick-sinks.png` |
| 3 | Mother almost reaches it → weeds coil around the legs on screen | `clip3-firstframe-dive-to-tangle.png` |
| 4 | Mother frees the chick → final push, she is spent | `06-mother-frees-chick.png` |
| 5 | Stillness at the surface → she wakes | `08-mother-motionless.png` |
| 6 | *Optional epilogue, only if credits free up* | `10-family-walks-on.png` |

## Drive folder map

- Folders `1`, `2`, `3`, `4`, `5` — **one folder per clip. Each holds exactly two files: the start-frame PNG and `PROMPT.txt`.** This is the whole workflow.
- Folder `6-OPTIONAL` — the epilogue. Costs 10 more credits; the story is complete without it.
- `HOW-TO-USE-THESE-FOLDERS.md` — one page, the only instructions needed.
- `storyboard.html` — same five folders as a web page, with copy buttons.
- `archive/` (in the repository) — superseded images and prompts, kept but not used.
- `generated-clips/` — the user places the 5 Flow clips here, as `1.mp4` … `5.mp4`.
  - https://drive.google.com/drive/folders/1_07gjISjpug2wDEOSIbFvlr1pqR7mXx1
- `final-video/` — finished MP4 and exports.
  - https://drive.google.com/drive/folders/1JRyXHv5MjOox4_EVIN-Wynam6WdFv_t6
- `FLOW-5-CLIP-EDIT.md` — **the shooting script to use.**
- `scene-prompts.md` — superseded 10-scene pack, kept for reference.
- `storyboard.html` — visual storyboard.
- `GITHUB-HANDOFF.md` — repository structure and import log.
- `requirements.txt` and `setup_video_tools.sh` — free Python editing environment.

## Story and scene order

1. **Walking on the ice:** the mother leads exactly three chicks across a frozen lake.
2. **The ice breaks:** cracks form visibly, then the yellow hero chick falls through.
3. **The chick sinks:** it tumbles underwater as its mother dives after it.
4. **The mother dives:** she closes in, and the chick's legs become caught in weeds on camera.
5. **Tangled in weeds:** the mother pulls at the strands that hold it.
6. **The rescue:** she pulls the final weed away and frees her chick.
7. **One final push:** she pushes it upward and is left exhausted.
8. **A frightening stillness:** she floats motionless, apparently unconscious, without graphic injury.
9. **She wakes:** she revives and the chicks rejoice.
10. **Together again:** the recovered family walks toward the snowy shore.

The mother's apparent death is intentionally non-graphic: temporary unconsciousness followed by recovery.

## Character lock

- **Mother:** golden-buff hen, deep-red comb and wattles, cream throat, dark chestnut tail, amber eyes, and small white teardrop-shaped feather markings beneath her eyes.
- **Hero chick:** sunny-yellow down, exactly three tiny chestnut-brown crown feathers, and one round chestnut-brown patch around its left eye only. When facing the camera, the patch appears on the viewer's right.
- **Siblings:** exactly one pale cream chick and one soft light-gray chick.
- Always exactly **three chicks in total**. No clothing or accessories.

Use `00-character-reference.png` as an additional reference in Flow. Keep the same seed across all five clips. Regenerate any clip that changes the chick count, moves or duplicates the eye patch, or changes the designs.

## Asset and generation settings

- Images: 1080 × 1920 PNG, exact vertical 9:16.
- Video target: vertical 9:16, 10 seconds per clip.
- Frame rate: 24 or 30 fps.
- One continuous shot per clip, two beats each.
- Clean clips: no captions, logos, music, or transitions. Audio is added during editing by the agent.
- Name clips `1.mp4` … `5.mp4` and upload to `generated-clips/`.

## Free editing stack

- FFmpeg: https://github.com/FFmpeg/FFmpeg — trimming, concatenation, scaling, normalization, audio mixing, H.264 export.
- MoviePy: https://github.com/Zulko/moviepy — timeline assembly, compositing, titles.
- faster-whisper: https://github.com/SYSTRAN/faster-whisper — optional transcription and subtitles.

Run `setup_video_tools.sh` in a compatible Linux environment. FFmpeg must be on PATH.

## Instructions for the next editing agent

1. Read this file and `FLOW-5-CLIP-EDIT.md` before starting.
2. Inspect `generated-clips/` for `1.mp4` through `5.mp4`. Both media folders were empty as of 2026-12-12.
3. If clips are absent, tell the user they still need to generate them in Flow; do not claim generation already happened.
4. If clips are present, download them and inspect with `ffprobe` plus visual sampling.
5. Check order, duration, dimensions, frame rate, audio streams, character consistency, and generation artifacts.
6. Report problematic clips and ask for replacements only when necessary — remember the user has very few credits.
7. Edit with FFmpeg/MoviePy, **build the complete audio bed** (score, ambience, SFX, optional narration), and export a vertical H.264 MP4.
8. Use faster-whisper only if transcription or subtitles are needed.
9. Upload the finished video to `final-video/` and report the result honestly, including any skipped checks.
10. Do not publish, share, commit, or push project content externally without the user's authorization.

## GitHub repository

The repository is connected: https://github.com/oloyaisaac/Chicken-Rescue-Video-Project

The 5-clip rework is on branch `arena/7a6011f9-chicken-rescue-video-project`, tracked by pull request #1 into `main`. Repository copies of the documents are authoritative; this Drive folder remains the media handoff.
