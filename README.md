# Chicken Rescue Video Project

An emotional, family-friendly animated short about a mother hen who rescues her chick from beneath a frozen lake.

- **Format:** vertical 9:16, cinematic 3D animation, 10 scenes, ~6–8 seconds each
- **Delivery:** `1080 × 1920` MP4, built with free and open-source tools only
- **Canonical archive:** [Google Drive — Chicken Rescue Video Project](https://drive.google.com/drive/folders/1hIA8lvgrEz4TrWAUu84awVu1Hlb1CnUe)

> **Start with [`START-HERE.md`](START-HERE.md)** for current status, character lock, and scene order.
> See [`GITHUB-HANDOFF.md`](GITHUB-HANDOFF.md) for the handoff instructions this repository follows.

---

## Current status

| Stage | State |
| --- | --- |
| Style, format, 10-scene story plan | ✅ Done |
| Master character reference | ✅ Done |
| 10 scene images, inspected and corrected | ✅ Done |
| Standardized to `1080 × 1920` PNG | ✅ Done |
| Motion prompt for every scene | ✅ Done |
| Storyboard, prompt pack, portable ZIP | ✅ Done |
| GitHub repository connected | ✅ Done — this repo |
| 5-clip Flow edit plan (with logic fixes) | ✅ Done — [`prompts/FLOW-5-CLIP-EDIT.md`](prompts/FLOW-5-CLIP-EDIT.md) |
| **Image-to-video clips generated** | ❌ **Not started** |
| **Final video assembled** | ❌ **Not started** |

**Next action:** work through [`flow/`](flow/) one folder at a time. Each folder has one image and one prompt. Upload the results to Drive `generated-clips/` as `1.mp4` … `5.mp4`. No clips or final video exist yet.

### Generation budget and clip plan

The generator is **Google Flow**: 10-second clips at **10 credits each**, with **50 credits**. That is **exactly 5 clips with zero retries**, so the original 10-scene plan was consolidated into 5 clips carrying two story beats each.

| Folder | Beats |
| --- | --- |
| [`flow/clip-1/`](flow/clip-1/) | Calm walk → ice cracks **on screen** → chick falls through |
| [`flow/clip-2/`](flow/clip-2/) | Chick sinks → mother dives after it |
| [`flow/clip-3/`](flow/clip-3/) | Mother almost reaches it → **weeds coil around the legs on screen** |
| [`flow/clip-4/`](flow/clip-4/) | Mother frees the chick → final push, she is spent |
| [`flow/clip-5/`](flow/clip-5/) | Stillness at the surface → she wakes |
| [`flow/clip-6-optional/`](flow/clip-6-optional/) | Epilogue — only if credits remain |

**Each folder holds exactly two files:** `N-start-frame.png` and `PROMPT.txt`. Feed the image to Flow as the start frame, paste the prompt, generate one clip.

Two logic gaps were fixed in the process: the old cut broke the ice and tangled the legs **between** scenes, so the audience never saw either cause. Both now happen inside a clip. Details in [`prompts/FLOW-5-CLIP-EDIT.md`](prompts/FLOW-5-CLIP-EDIT.md).

## Repository layout

```text
README.md               ← you are here
START-HERE.md           canonical project status and instructions
GITHUB-HANDOFF.md       handoff spec and repository structure
scene-prompts.md        complete prompt pack (all 10 scenes + negative prompt)
storyboard.html         visual storyboard with copyable prompts
requirements.txt        pinned MoviePy / faster-whisper versions
setup_video_tools.sh    recreates the free editing environment
flow/                   ONE FOLDER PER CLIP: N-start-frame.png + PROMPT.txt
  clip-1 … clip-5       the five clips that use the 50 credits
  clip-6-optional       epilogue, only if credits remain
prompts/                FLOW-5-CLIP-EDIT.md (master script) + reference/ (old 10-scene prompts)
archive/                superseded scene images and continuity frames
editing/                free editing stack notes; assembly script added later
generated-clips/        place 01.mp4 .. 10.mp4 here (git-ignored)
final-video/            finished MP4 and exports (git-ignored)
```

## Story and scene order

| # | Scene | # | Scene |
| --- | --- | --- | --- |
> These are the original 10 scenes. The shipping cut is 5 clips — see the clip plan above.

| 01 | Walking on the ice | 06 | The mother frees her chick |
| 02 | The ice breaks | 07 | One final push |
| 03 | The chick sinks | 08 | A frightening stillness |
| 04 | The mother dives | 09 | She wakes |
| 05 | Tangled in weeds | 10 | Together again |

The mother's apparent death is intentionally non-graphic: temporary unconsciousness followed by recovery.

## Character lock

Keep these consistent in every image and clip.

- **Mother:** golden-buff hen, deep-red comb and wattles, cream throat, dark chestnut tail, amber eyes, small white teardrop feather markings beneath her eyes.
- **Hero chick:** sunny-yellow down, exactly **three** chestnut crown feathers, **one** round chestnut patch around its **left eye only** (appears on the viewer's right when facing camera).
- **Siblings:** exactly one pale cream chick and one soft light-gray chick.
- **Always exactly three chicks in total.** No clothing, no accessories.

Use [`archive/images/00-character-reference.png`](archive/images/00-character-reference.png) as an extra reference in Flow, and regenerate any clip that breaks these rules.

## Generation settings

| Setting | Value |
| --- | --- |
| Image size | `1080 × 1920` PNG, exact vertical 9:16 |
| Video target | Vertical 9:16, preferably `1080 × 1920` |
| Scene duration | ~6–8 seconds |
| Frame rate | 24 or 30 fps |
| Shot type | One continuous shot per scene |
| Asset hygiene | Clean clips — no captions, logos, music, or transitions |
| Naming | Flow clips `1.mp4` … `5.mp4` → Drive `generated-clips/` |

## Free editing stack

[FFmpeg](https://github.com/FFmpeg/FFmpeg) · [MoviePy](https://github.com/Zulko/moviepy) · [faster-whisper](https://github.com/SYSTRAN/faster-whisper)

```bash
./setup_video_tools.sh
```

Requires Python 3 and FFmpeg on `PATH`. See [`editing/README.md`](editing/README.md).

## Working with media

Large generated clips and final MP4 exports stay in **Google Drive** by default — MP4/MOV files under `generated-clips/` and `final-video/` are git-ignored. Git holds source files, docs, prompts, images, and editing scripts.

## Guardrails

- Do not claim missing clips or a final video exist.
- Do not publish, share, or push project content externally without the user's authorization.
- No credentials or secrets are stored in this project.
