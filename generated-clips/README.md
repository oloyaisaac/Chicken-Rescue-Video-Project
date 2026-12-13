# generated-clips/

Place the externally generated image-to-video clips here, named **`1.mp4`** through **`5.mp4`**.

This folder is **currently empty** — no clips have been generated yet.

**The shipping plan is 5 clips × 10 seconds**, not 10 short scenes. The generator is Google Flow at 10 credits per 10-second clip, with 50 credits — 5 clips and no retries. Use the shooting script in [`prompts/FLOW-5-CLIP-EDIT.md`](../prompts/FLOW-5-CLIP-EDIT.md); each clip's image and prompt are together in [`flow/`](../flow/).

Files here should be named `1.mp4` … `5.mp4`, matching the folders in [`flow/`](../flow/).

| Folder | Beats |
| --- | --- |
| `flow/clip-1/` | Calm walk → ice cracks on screen → chick falls through |
| `flow/clip-2/` | Chick sinks → mother dives after it |
| `flow/clip-3/` | Almost there → weeds coil around the legs on screen |
| `flow/clip-4/` | Freed → final push, she is spent |
| `flow/clip-5/` | Stillness → she wakes |

## Rules

- One continuous shot per scene, vertical 9:16, 1080 × 1920 preferred, 24 or 30 fps, ~6–8 seconds each.
- Clean clips only: no captions, logos, music, or transitions. Those are added during the final edit.
- Use `flow/clip-N/N-start-frame.png` as the start frame and `flow/clip-N/PROMPT.txt` as the prompt. Reuse the same seed across all clips.
- Each clip's image and prompt sit together in [`flow/clip-N/`](../flow/).
- **You do not need to supply audio.** Flow clips can be silent; the agent builds the full score, ambience, and SFX (see [`audio/README.md`](../audio/README.md)).

## Before committing

MP4/MOV files here are **git-ignored** on purpose (see [`.gitignore`](../.gitignore)). Large media stays in Google Drive:

- Google Drive `generated-clips/` folder — <https://drive.google.com/drive/folders/1_07gjISjpug2wDEOSIbFvlr1pqR7mXx1>

## Acceptance check

Inspect every clip before the edit and regenerate any that:

- changes the number of chicks (must stay **exactly three**),
- moves or duplicates the hero chick's eye patch (**left eye only**, one patch),
- changes the character designs from the reference,
- adds text, logos, or watermarks.
