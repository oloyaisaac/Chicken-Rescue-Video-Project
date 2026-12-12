# generated-clips/

Place the externally generated image-to-video clips here, named **`1.mp4`** through **`5.mp4`**.

This folder is **currently empty** — no clips have been generated yet.

**The shipping plan is 5 clips × 10 seconds**, not 10 short scenes. The generator is Google Flow at 10 credits per 10-second clip, with 50 credits — 5 clips and no retries. Use the shooting script in [`prompts/FLOW-5-CLIP-EDIT.md`](../prompts/FLOW-5-CLIP-EDIT.md); per-clip files are in [`prompts/flow/`](../prompts/flow/).

| Clip | Beats | First frame |
| --- | --- | --- |
| 1 | Calm walk → ice cracks on screen → chick falls through | `images/01-walking-on-ice.png` |
| 2 | Chick sinks → mother dives after it | `images/03-chick-sinks.png` |
| 3 | Almost there → weeds coil around the legs on screen | `images/clip3-firstframe-dive-to-tangle.png` |
| 4 | Freed → final push, she is spent | `images/06-mother-frees-chick.png` |
| 5 | Stillness → she wakes | `images/08-mother-motionless.png` |

## Rules

- One continuous shot per scene, vertical 9:16, 1080 × 1920 preferred, 24 or 30 fps, ~6–8 seconds each.
- Clean clips only: no captions, logos, music, or transitions. Those are added during the final edit.
- Use `images/NN-*.png` as the first frame and, where supported, `images/00-character-reference.png` as the character reference. Reuse the same seed/consistency setting across scenes.
- Match each clip to its prompt in [`prompts/flow/`](../prompts/flow/).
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
