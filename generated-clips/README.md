# generated-clips/

Place the externally generated image-to-video clips here, named **`01.mp4`** through **`10.mp4`** (scene order from [`START-HERE.md`](../START-HERE.md)).

This folder is **currently empty** — no clips have been generated yet.

## Rules

- One continuous shot per scene, vertical 9:16, 1080 × 1920 preferred, 24 or 30 fps, ~6–8 seconds each.
- Clean clips only: no captions, logos, music, or transitions. Those are added during the final edit.
- Use `images/NN-*.png` as the first frame and, where supported, `images/00-character-reference.png` as the character reference. Reuse the same seed/consistency setting across scenes.
- Match each clip to its prompt in [`prompts/`](../prompts/).

## Before committing

MP4/MOV files here are **git-ignored** on purpose (see [`.gitignore`](../.gitignore)). Large media stays in Google Drive:

- Google Drive `generated-clips/` folder — <https://drive.google.com/drive/folders/1_07gjISjpug2wDEOSIbFvlr1pqR7mXx1>

## Acceptance check

Inspect every clip before the edit and regenerate any that:

- changes the number of chicks (must stay **exactly three**),
- moves or duplicates the hero chick's eye patch (**left eye only**, one patch),
- changes the character designs from the reference,
- adds text, logos, or watermarks.
