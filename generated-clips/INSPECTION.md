# CLIP INSPECTION — 2026-12-13

Every clip inspected with `ffprobe` plus frame-by-frame visual sampling (1 fps, plus targeted
native-resolution crops). FFmpeg n9.0.2. **Verdict: the cut cannot ship as-is.**

## Technical table

| Clip | Resolution | Ratio | Duration | FPS | Verdict |
| --- | --- | --- | --- | --- | --- |
| 1.mp4 | 864 × 480 | 1.80 **LANDSCAPE** | 8.00s | 24 | ✗ Reject |
| 2.mp4 | 864 × 480 | 1.80 **LANDSCAPE** | 8.00s | 24 | ✗ Reject |
| 3.mp4 | 360 × 640 | 0.5625 portrait | 10.03s | 24 | ⚠ Usable, low res |
| 4.mp4 | 360 × 640 | 0.5625 portrait | 10.03s | 24 | ⚠ Usable, low res |
| 5.mp4 | 360 × 640 | 0.5625 portrait | 10.03s | 24 | ⚠ Usable, low res |

None of the five is 1080 × 1920. Best available is 360 × 640.

## Defects

### 1. Clips 1 and 2 are landscape — blocking

16:9 in a 9:16 project. There is no honest fix:

- **Cropping to 9:16** removes 68% of the width. The mother hen is cut off at the left edge and
  loses her head. Only the chicks survive. Verified visually.
- **Blurred pillar-box fill** leaves a blurry strip above and below a letterboxed picture. This is
  the single most recognisable "AI slop" signature and was rejected.

Clips 1 and 2 must be regenerated in portrait.

### 2. Resolution is too low everywhere

864 × 480 is below 480p. 360 × 640 is below 360p-wide vertical. Upscaling to 1080 × 1920
invents detail that was never captured. For a video meant for a wide audience this will read as
soft and synthetic on any phone.

### 3. Mother hen's face distorts in clip 2

Frames 72–120: her face is stretched and rubbery while diving, beak deforming, eyes bulging.
This is textbook generation morphed anatomy and is a hard reject on its own.

### 4. The eye patch flips and disappears

- **Clip 1**: hero chick faces the camera with the patch on the **viewer's right** — i.e. the
  chick's *left* eye. Correct, and on-model.
- **Clip 3–5**: the brown patch drifts to the chick's **right** side (viewer's left) or vanishes
  entirely into a plain ring of darker down.

Four clips disagree with the master reference. This breaks a stated character rule.

### 5. Ocean coral in a freshwater lake

A red-orange coral growth appears in **clips 2, 3 and 4**. The scene is a freshwater frozen lake.
Creates an immediate "how did coral get here" question — exactly the logic problem we set out to fix.

### 6. Feathers and bubbles ignore physics

- **Clip 4**: loose feathers drift *downward* toward the lake bed. Feathers in water rise.
- **Clip 3–4**: bubbles are not consistently buoyant and at times drift sideways.
- The mother's wings beat like a bird in air, not a body moving through water.

### 7. Clip 5 — the "all the chickens float" problem

The user spotted this correctly. Root cause: **Flow does not respect water-medium semantics.**

- The mother is rendered half-submerged in a *very small* hole, with her body above the waterline
  like a duck in a puddle, not like an exhausted bird awash in broken ice.
- Her **feet and legs lift clear of the water and sit on top of it** (frames 72–168). Nothing
  intersects the surface correctly.
- The chicks stand on ice that is **flat, glassy and unbroken** while a hole supposedly sits
  beneath their feet. The ice sheet reads as a floor, not a body of water.
- Scale is wrong: the hole is barely wider than the hen, so there is no open water for her to
  float in. The whole shot reads as birds sitting on a mirror.

This is the subtlest defect and the most damaging, because it is the emotional climax.

### 8. Lighting and grade jump between clips

Clip 1–2 are warm sunrise with soft haze. Clip 3–5 are cool teal with hard shafts. Side by side
they look like two different films. Must be normalised in the grade.

## What is genuinely good

Clip 1's ice-break beat works: the cracks race out, the sheet gives way, the chicks react.
Clip 3's weed tangle is on camera and legible. Clip 4's freed-coil opening is visible.
Clip 5's final frame — the chicks huddled under her wings — is the strongest image in the set.

The storytelling logic holds. It is the photographic execution that fails.

## Required regeneration

Re-shoot **1, 2 and 5** in portrait. 3 and 4 can be kept as low-res placeholders to cut with,
but should be re-shot at the end if credits allow.
