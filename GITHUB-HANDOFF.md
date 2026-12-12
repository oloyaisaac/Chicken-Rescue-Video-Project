# GitHub handoff — Chicken Rescue Video Project

## Current state

- The canonical project archive is in Google Drive:
  https://drive.google.com/drive/folders/1hIA8lvgrEz4TrWAUu84awVu1Hlb1CnUe
- No GitHub repository URL has been supplied yet.
- No GitHub repository has been created or modified by the agent.
- GitHub connector status in the earlier Arena session: unsupported. A future session may use Git or the GitHub CLI if installed and authenticated.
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

1. Ask the user for the GitHub repository URL if it has not been provided.
2. Read `START-HERE.md` in the Drive folder and verify the current project status.
3. Check available Git/GitHub authentication before attempting any remote write.
4. Clone the user's repository into a fresh workspace directory. Do not initialize a second repository inside an existing clone.
5. Download the Drive archive or individual project files into a separate staging directory.
6. Copy the recommended files into the clone while preserving the structure above. Do not overwrite repository-specific files blindly; inspect them first and merge documentation where appropriate.
7. If the repository already contains code or a README, preserve that work and reconcile it with this project.
8. Add an editing script only when the generated clips are available or the user asks for a template.
9. Show the user the proposed changes and follow their instructions regarding commit and push. Do not push without authorization and working authentication.
10. Keep the Drive folder as the media handoff location and record the repository URL in project documentation after the user supplies it.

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
