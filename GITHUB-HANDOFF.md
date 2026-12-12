# GitHub handoff — Chicken Rescue Video Project

## Current state

- The canonical project archive is in Google Drive:
  https://drive.google.com/drive/folders/1hIA8lvgrEz4TrWAUu84awVu1Hlb1CnUe
- The GitHub repository is connected and populated (2026-12-12):
  https://github.com/oloyaisaac/Chicken-Rescue-Video-Project
- The recommended structure below is now in place on `main` via pull request #1.
- `images/` and `prompts/` are tracked in Git; MP4/MOV media under
  `generated-clips/` and `final-video/` remains git-ignored and lives in Drive.
- `generated-clips/` and `final-video/` were both still **empty** at import time,
  so no clips and no final video exist yet.
- No credentials, tokens, or secrets are included in this archive.

## Recommended repository contents

Use GitHub primarily for source files, documentation, prompts, images, and editing scripts:

```text
README.md
START-HERE.md
GITHUB-HANDOFF.md
scene-prompts.md
storyboard.html
requirements.txt
setup_video_tools.sh
.gitignore
images/
  00-character-reference.png
  01-walking-on-ice.png
  02-ice-breaks.png
  03-chick-sinks.png
  04-mother-dives.png
  05-tangled-in-weeds.png
  06-mother-frees-chick.png
  07-final-push.png
  08-mother-motionless.png
  09-mother-revives.png
  10-family-walks-on.png
prompts/
  01-walking-on-ice.txt
  02-ice-breaks.txt
  03-chick-sinks.txt
  04-mother-dives.txt
  05-tangled-in-weeds.txt
  06-mother-frees-chick.txt
  07-final-push.txt
  08-mother-motionless.txt
  09-mother-revives.txt
  10-family-walks-on.txt
```

Keep generated video clips and final MP4 exports in Google Drive by default. Large media files can quickly exceed practical Git repository limits. The `.gitignore` therefore excludes MP4 files under `generated-clips/` and `final-video/` while retaining placeholder documentation if added later.

## Instructions for the future agent

Steps 1–7 and 10 are already done for the initial import; keep them for any future
re-sync, and resume at step 8.

1. ~~Ask the user for the GitHub repository URL.~~ Done: repository is connected.
2. Read `START-HERE.md` in the repository and verify the current project status.
3. Check available Git/GitHub authentication before attempting any remote write.
4. Work in the existing clone. Do not initialize a second repository inside it.
5. Download any new Drive files into a separate staging directory.
6. Copy files into the clone while preserving the structure above. Do not overwrite repository files blindly; inspect them first and merge where appropriate.
7. If the repository already contains a README or code, preserve that work and reconcile it with this project.
8. Add an editing script only when the generated clips are available or the user asks for a template.
9. Show the user the proposed changes and follow their instructions regarding commit and push. Do not push without authorization and working authentication.
10. Keep the Drive folder as the media handoff location and keep the repository URL recorded in project documentation.

## Import log — 2026-12-12

- Imported `START-HERE.md`, `GITHUB-HANDOFF.md`, `scene-prompts.md`, `storyboard.html`,
  `requirements.txt`, `setup_video_tools.sh`, `.gitignore`, all 11 images, and all 10 prompts.
- Verified all 11 PNGs are exactly `1080 × 1920` and that the character lock holds
  (mother, three chicks, single left-eye patch on the hero chick).
- Stripped Cloudflare Rocket Loader artifacts from `storyboard.html` so the copy-prompt
  buttons work offline. A later download through the same proxy may re-add them.
- Replaced the single-line `README.md` stub with merged project documentation.
- Added README placeholders under `generated-clips/`, `final-video/`, and `editing/`
  so the structure survives in Git.
- Confirmed both `generated-clips/` and `final-video/` were empty in Drive.

## Ready-to-copy prompt for a future session

```text
Continue the Chicken Rescue Video Project.

First read START-HERE.md and GITHUB-HANDOFF.md in this Google Drive folder:
https://drive.google.com/drive/folders/1hIA8lvgrEz4TrWAUu84awVu1Hlb1CnUe

The Drive folder contains the master character reference, 10 vertical scene images, all motion prompts, the storyboard, the free editing setup, and the current project status. Treat that folder as the canonical archive.

I will provide my GitHub repository URL. Clone that repository, inspect its existing contents, and connect this project to it without overwriting unrelated work. Preserve the recommended structure from GITHUB-HANDOFF.md. Keep large generated clips and final MP4 files in Drive unless I explicitly request another approach.

Check generated-clips/ for 01.mp4 through 10.mp4. If they exist, inspect and edit them into one vertical video using the free FFmpeg/MoviePy stack. If they do not exist, tell me and help me continue the image-to-video generation step. Do not claim that missing clips or a final video already exist.

Before any commit, push, public sharing, or destructive overwrite, explain the intended action and follow my authorization.
```
