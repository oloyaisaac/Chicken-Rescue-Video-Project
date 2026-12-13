# flow/ — one folder per clip

**Two files in. One clip out.** No cross-referencing, no choosing between variants.

```
flow/
  clip-1/   1-start-frame.png  +  PROMPT.txt
  clip-2/   2-start-frame.png  +  PROMPT.txt
  clip-3/   3-start-frame.png  +  PROMPT.txt
  clip-4/   4-start-frame.png  +  PROMPT.txt
  clip-5/   5-start-frame.png  +  PROMPT.txt
  clip-6-optional/  6-start-frame.png  +  PROMPT.txt
```

## How to use one folder

1. Open the folder.
2. Feed `N-start-frame.png` to Flow as the **start frame**.
3. Paste `PROMPT.txt` into the prompt field — the whole file, nothing added.
4. Generate. It produces one 10-second clip.
5. Name the download `N.mp4` and put it in Drive `generated-clips/`.

That is the entire workflow. Repeat for each folder.

## The clips

| Folder | Image | The clip |
| --- | --- | --- |
| `clip-1` | Mother + 3 chicks walking | Ice cracks **on screen**, then gives way |
| `clip-2` | Chick sinking underwater | Chick falls, mother dives after it |
| `clip-3` | Mother diving, weeds near chick | Weeds **coil around the legs on screen** |
| `clip-4` | Mother freeing the chick | Freed, then the final exhausted push |
| `clip-5` | Mother motionless | Stillness, then she wakes |
| `clip-6-optional` | Family walking on | Epilogue — **only if you have credits left** |

**50 credits ÷ 10 per clip = 5 clips.** Folders 1–5 use all 50. Clip 6 costs 10 more and needs credits you don't have unless you top up. It is optional: the story is complete without it, ending on the revival.

## Where the character lock and negatives live

Not in the prompt files — that would make them longer and no better. Paste these once per Flow session:

**Character lock**

> Mother: golden-buff hen, deep-red comb and wattles, cream throat, dark chestnut tail, amber eyes, small white teardrop feather markings beneath her eyes. Hero chick: sunny-yellow down, exactly three chestnut-brown crown feathers, one round chestnut-brown patch around its left eye only. Siblings: exactly one pale cream chick, one soft light-gray chick. Always exactly three chicks in total. No clothing, no accessories.

**Negative prompt**

> extra chicks, missing chicks, changed feather colors, two brown eye patches, eye patch switching sides, extra wings, extra legs, deformed beak, human hands, clothing, fish, ocean coral, blood, wounds, graphic death, text, captions, logos, watermark, flickering, morphing faces, changing character size, abrupt camera cuts, low resolution, time-lapse, fast-forward

## Before you spend all 50 credits

**Generate clip-1 first.** Inspect it. If the break, the chick count, or the eye patch is wrong, tell me — I fix the prompt before you spend the other 40. Clip 1 is the hardest shot and the one carrying the least obvious cause.

## Audio

You supply no audio. Clips can be silent. I build the entire score, ambience, and effects afterwards — see [`audio/README.md`](../audio/README.md).

---

## ⚠ Retakes required (2026-12-13)

Clips 1–5 were generated and inspected. **Three need re-shooting.** See
[`../generated-clips/INSPECTION.md`](../generated-clips/INSPECTION.md) for the full report.

| Folder | Status | What to use |
| --- | --- | --- |
| `clip-1` | **RESHOOT** — came back 864×480 landscape | `PROMPT-RETAKE.txt` + `1-start-frame.png` |
| `clip-2` | **RESHOOT** — landscape, mother's face deforms | `PROMPT-RETAKE.txt` + `2-start-frame.png` |
| `clip-3` | Keep for now — correct framing, low res, coral by the roots | `PROMPT.txt` |
| `clip-4` | Keep for now — correct framing, low res, floating feathers sink | `PROMPT.txt` |
| `clip-5` | **RESHOOT** — the "floating chickens" clip | `PROMPT-RETAKE.txt` + **`5-start-frame-b.png`** |

**The root cause of clips 1 and 2:** aspect ratio is a Flow *project setting*, not a prompt word.
Set the project to portrait 9:16 and confirm the preview box looks tall before generating.

Read [`PROMPT-CRAFT.md`](PROMPT-CRAFT.md) before editing any prompt.
