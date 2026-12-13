# Regeneration — read this first

Everything in Drive's clip folders has been emptied. The old clips, start frames
and prompts are gone. These are the replacements.

## The bug that caused the black hen

This was not a generator failure. It was **my prompt.**

The clip-2 retake prompt said:

> "The mother's body comes through the hole ... **She is backlit and dark.**"

and the original said:

> "The mother's **silhouette** bursts through the opening."

The model did exactly what it was told. The 2-start-frame.png was also a pure
black silhouette seen from below through the hole, so the video model inherited
it and carried the black plumage through all 10 seconds.

Measured on the delivered film: the underwater mother came out at hue **151°,
saturation 0.12** — no chroma, a cyan-grey bird. The clip-1 golden reference sits
at hue **30°, saturation 0.65**. That gap is not a grading problem; it was two
different animals.

The new start frame measures hue **49°, saturation 0.36** — amber, in the right
family. The old prompts are archived in `flow/_old-prompts-archive/` so this
mistake is on the record rather than quietly deleted.

## What changed in the prompts

1. **A CHARACTER LOCK block** — `flow/CHARACTER-LOCK.txt`. Paste it at the top of
   every prompt. It defines the four birds precisely and lists hard rules.
2. **The mother is never described as backlit, dark, or a silhouette.** The lock
   says so explicitly and every prompt repeats it.
3. **The cast is spelled out in every prompt** with a count: "exactly four birds."
   Clip 5 failed by dropping the cream and grey siblings; it now states them.
4. **Underwater she swims, not flies** — legs kicking, body horizontal, feathers
   dragging. This was the "mother flying underwater" defect.
5. **No plants.** The old clip 3 and 4 had coral and kelp. Prompts now forbid
   plants and describe a bare pale stone lake bed. The branch the chick is caught
   on is described as **bleached dead wood**, not a plant.
6. **Camera angle changes are written into the prompt** at each paragraph break,
   so the model is told to cut angles rather than hold one framing.

## How the start frames were made consistent

Describing the hen in words produced **six different hens** across the five
frames — the model invents a new bird every time. The fix was to stop
describing her and instead **anchor every frame to the character sheet**:
`archive/images/00-character-reference.png` is passed as an image input and the
prompt opens with *"Use the supplied character reference sheet as the EXACT
identity guide... Ignore the reference's plain grey studio background."* The
scene is then described around her. All six frames (clips 1–6) were made this
way and are all **768×1376**.

Consistency is measured, not eyeballed — `editing/consistency_check.py`:

```
python editing/consistency_check.py archive/images/00-character-reference.png \
  flow/clip-1/1-start-frame.png flow/clip-2/2-start-frame.png \
  flow/clip-3/3-start-frame.png flow/clip-4/4-start-frame.png \
  flow/clip-5/5-start-frame.png flow/clip-6-optional/6-start-frame.png
```

It isolates the mother (largest gold blob) and compares **chromaticity**, not
brightness — she is legitimately brighter on the ice at dawn than underwater.
Current result: max drift **2.01** across all six, and every frame shows a red
comb (0.53%–1.94% of pixels). The old black-hen frame scores 0.017% red and
**fails** — the red-comb gate is what stops the check mistaking the yellow
chick for the hen. `editing/qc_character.py` separately rejects plants and
silhouettes. Run both before uploading.

## How to run it

For each clip 1–5:

1. Open the clip's folder in Drive.
2. Set the tool to **portrait 9:16** and **10 seconds**. Do not put these in the
   prompt — set them in the interface.
3. Load `<n>-start-frame.png` as the first frame.
4. Paste `CHARACTER-LOCK.txt`, then the folder's `PROMPT.txt`.
5. Generate. **One clip per folder, no variants.**

## Check each clip before you pay for the next one

Do not generate five and then look. Check each one as it lands:

- [ ] Is the mother **golden**, not black or silhouette?
- [ ] Exactly **four** birds — one hen, one yellow, one cream, one grey?
- [ ] Any fish, coral, kelp or plants? There must be none.
- [ ] Does she **swim** (legs kicking) or **fly** (wings gliding)?
- [ ] Camera angle actually changes during the clip?
- [ ] Portrait framing, full 10 seconds, no text or watermark?

If any box fails, shoot that clip again with `clip-6-optional/PROMPT.txt` set to
the matching function — that is what the spare is for.

## Cost

Five clips at 50 credits = **250 credits**, with no retries assumed. The spare
clip is there so a single failure does not force you to re-spend across the
whole set. Check as you go and stop at the first failure.
