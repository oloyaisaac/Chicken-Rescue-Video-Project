# The Hen and the Frozen Lake

> ## ⚠️ Superseded — read `prompts/FLOW-5-CLIP-EDIT.md` instead
>
> This 10-scene pack assumed 10 short clips. The actual generator budget is **50 credits at 10 credits per 10-second clip = 5 clips, no retries**, so the 10-scene cut cannot be produced.
>
> It also contained **two missing causes** the audience would notice:
>
> - The ice breaks with no visible cause — scene 1 ended "the ice must not crack yet", scene 2 opened on a hole already there.
> - The legs tangle with no visible cause — scene 3 had weeds "far below", scene 5 opened with weeds already wrapped around the legs.
>
> **Use [`prompts/FLOW-5-CLIP-EDIT.md`](prompts/FLOW-5-CLIP-EDIT.md)** — 5 × 10-second clips, two beats each, with the crack and the tangle both shown on screen. The per-clip files are in `prompts/flow/`.
>
> This file is kept for reference only. The image paths below are historical — those files now live in `archive/images/`, and the prompts are in `prompts/reference/`. The character lock and much of the descriptive language still carry over.

## How to use this prompt pack

- Generate one clip per scene, using the matching PNG as the first-frame or image reference.
- If the generator supports a separate character reference, also upload `images/00-character-reference.png`.
- Use **vertical 9:16**, **6–8 seconds per scene**, and **24 or 30 fps**. Choose 1080 × 1920 if available.
- Generate clean clips without captions, logos, music, or transitions. Those can be added during the final edit.
- Use the same seed or character-consistency setting for every scene if the generator offers one.
- Name the resulting clips `01.mp4` through `10.mp4` so they can be assembled in the correct order.

## Character lock

Repeat these details whenever the generator does not reliably retain the reference image:

- **Mother:** a golden-buff hen with a deep-red comb and wattles, cream throat, dark chestnut tail, amber eyes, and small white teardrop-shaped feather markings beneath her eyes.
- **Hero chick:** sunny-yellow down, exactly three tiny chestnut-brown crown feathers, and one round chestnut-brown patch around its left eye only. When the chick faces the camera, this patch appears on the viewer's right.
- **Siblings:** exactly two other chicks of the same age and size—one pale cream and one soft light gray.
- There are always **exactly three chicks in total**. No clothing or accessories. Preserve natural bird anatomy, body proportions, feather colors, and facial markings.

## Global negative prompt

Use this if the generator has a negative-prompt field:

> extra chicks, missing chicks, changed feather colors, two brown eye patches, eye patch switching sides, extra wings, extra legs, deformed beak, human hands, clothing, accessories, fish, ocean coral, blood, wounds, graphic death, text, captions, logos, watermark, flickering, morphing faces, changing character size, abrupt camera cuts, low resolution

---

## Scene 01 — Walking on the ice

**Image:** `images/01-walking-on-ice.png`

**Video prompt:**

> Use the supplied image as the first frame. Create a 6-second single continuous cinematic 3D animated shot, vertical 9:16. Preserve the exact golden-buff mother hen and exactly three chicks from the image: the yellow hero chick with three chestnut crown feathers and one patch around its left eye, the pale cream chick, and the light-gray chick. The mother leads them calmly across the frozen lake. The yellow chick gives a small playful hop and stays close to her while the cream and gray chicks follow. Their tiny feet move naturally over the snow-dusted ice, feathers stir in the light breeze, and their reflections shift beneath them. The camera tracks smoothly sideways at chick eye level. Peaceful pale sunrise, distant snowy pines, gentle mist. End with the family still walking; the ice must not crack yet. No new characters, no text, no morphing.

## Scene 02 — The ice breaks

**Image:** `images/02-ice-breaks.png`

**Video prompt:**

> Use the supplied image as the first frame. Create a 6-second single continuous cinematic 3D animated shot, vertical 9:16. Preserve the same mother and exactly three chicks. The sunny-yellow hero chick slips feet-first through the jagged hole and disappears beneath the surface with a small splash. The golden-buff mother lunges forward, stops at the edge, and looks down urgently. The pale cream and light-gray siblings shuffle backward to safety and huddle together. Small ice chips bounce and only a few cracks spread farther across the lake. The camera pushes toward the broken hole and tilts downward, ending with the mother peering into the dark water. Keep the action dramatic but family-friendly. No blood, no injury, no extra animals, no text, and no change to the chick's single eye patch.

## Scene 03 — The chick sinks

**Image:** `images/03-chick-sinks.png`

**Video prompt:**

> Use the supplied image as the first frame. Create a 6-second single continuous underwater cinematic 3D animated shot, vertical 9:16. Preserve the same sunny-yellow chick with exactly three chestnut crown feathers and one chestnut patch around its left eye. The chick sinks slowly into the clear turquoise water, tiny wings paddling weakly and a delicate trail of bubbles rising toward the ice opening. Its frightened eyes look upward toward the mother's silhouette. Long freshwater weeds far below sway gently in the current. The camera descends smoothly with the chick while shafts of morning light shimmer through the ice. End as the chick drifts closer to the weeds. The mother has not entered the water yet. Only the yellow chick is underwater. No fish, no coral, no injury, no text, no morphing.

## Scene 04 — The mother dives

**Image:** `images/04-mother-dives.png`

**Video prompt:**

> Use the supplied image as the first frame. Create a 5–6-second single continuous underwater cinematic 3D animated shot, vertical 9:16. Preserve the exact golden-buff mother hen and yellow hero chick from the image. The mother dives strongly downward through the glowing ice opening, wings stroking through the water and golden feathers streaming behind her. Bubbles rush upward. The yellow chick below looks up with frightened hope as its mother approaches. The camera follows the mother in a smooth underwater pursuit, keeping both birds visible. Freshwater weeds sway near the lake bed. End just as the mother reaches the chick, before removing any weeds. No fish, no coral, no extra animals, no injuries, no text, and no change to either character's markings.

## Scene 05 — Tangled in the weeds

**Image:** `images/05-tangled-in-weeds.png`

**Video prompt:**

> Use the supplied image as the first frame. Create a 7-second single continuous underwater cinematic 3D animated shot, vertical 9:16. Preserve the same mother and yellow hero chick. The chick is suspended with long green freshwater weeds wrapped gently around its legs. It makes a small frightened struggle while bubbles rise. The mother grips one weed strand in her beak and pulls with several firm, determined tugs. The strand stretches and begins to loosen, and the chick's expression changes from fear toward trust. The camera makes a slow, subtle push-in; suspended particles and feathers drift naturally. End with the chick still held by the final strand. No blood, no wounds, no graphic distress, no fish, no coral, no extra animals, no text.

## Scene 06 — The mother frees her chick

**Image:** `images/06-mother-frees-chick.png`

**Video prompt:**

> Use the supplied image as the first frame. Create a 6-second single continuous underwater cinematic 3D animated shot, vertical 9:16. Preserve the same golden-buff mother and sunny-yellow chick. The chick must have plain yellow down around its right eye and one brown patch around its left eye only. The mother pulls the final green weed strand away with her beak, and the loose strand curls harmlessly into the current. The chick kicks its now-free legs and rises slightly with relief. The mother moves beneath her chick, supporting it with her head and wings. The camera tilts gently toward the bright ice opening above as she prepares to lift it. End with the mother beginning her upward push. No weeds wrapped around the mother, no extra animals, no text, no morphing.

## Scene 07 — One final push

**Image:** `images/07-final-push.png`

**Video prompt:**

> Use the supplied image as the first frame. Create a 7-second single continuous underwater cinematic 3D animated shot, vertical 9:16. Preserve the same mother and yellow hero chick, including the chick's single brown patch around its left eye. The mother gives one final strong push with her wings and head. The chick ascends toward the bright ice opening through a stream of bubbles, looking down with gratitude and concern. The mother's wings lose strength and her eyelids lower with exhaustion. After the push, her body rises only slowly with natural buoyancy as she drifts toward the surface opening. The camera follows the chick briefly, then holds on the exhausted mother. End with her nearly at the surface, still and with eyes closed, setting up the next scene. Non-graphic, no injuries, no fish, no coral, no text.

## Scene 08 — A frightening stillness

**Image:** `images/08-mother-motionless.png`

**Video prompt:**

> Use the supplied image as the first frame. Create a 6-second single continuous cinematic 3D animated shot, vertical 9:16. Preserve the same mother and exactly three chicks. The golden-buff mother floats motionless on her side at the surface inside the small ice opening, eyes closed and feathers wet, with no visible injury. The yellow hero chick, pale cream chick, and light-gray chick gather fearfully at the edge. The yellow chick steps closer, peeps, and gently nudges its mother's beak; the siblings huddle together. Small ripples move around the mother and cold mist drifts over the ice. The camera slowly pushes toward her face. At the very end, show only a faint eyelid twitch to foreshadow her recovery. No graphic death, no blood, no extra animals, no text.

## Scene 09 — She wakes

**Image:** `images/09-mother-revives.png`

**Video prompt:**

> Use the supplied image as the first frame. Create a 7–8-second single continuous cinematic 3D animated shot, vertical 9:16. Preserve the same mother and exactly three chicks. The mother weakly opens her amber eyes and lifts her head while floating beside the ice opening. The yellow hero chick touches its beak to hers with relief; the cream and gray chicks react joyfully. The mother blinks, regains strength, and paddles slowly to the edge. She climbs onto the ice with effort and lowers herself safely as all three chicks huddle beneath her wings. Warm sunlight breaks through the clouds and spreads across the cold blue scene. The camera follows her gentle movement in one smooth shot. End with all four birds together, alive and safe. No extra chicks, no text, no morphing.

## Scene 10 — Together again

**Image:** `images/10-family-walks-on.png`

**Video prompt:**

> Use the supplied image as the first frame. Create a 7-second single continuous cinematic 3D animated shot, vertical 9:16. Preserve the exact golden-buff mother hen and exactly three chicks: yellow with three chestnut crown feathers and one left-eye patch, pale cream, and light gray. Now recovered, the mother leads her chicks away from the broken ice and toward the snowy shoreline. The yellow hero chick walks proudly beside her, while the cream and gray chicks follow close behind. Their feathers are slightly damp but clean and their movement becomes stronger with every step. Gentle golden sunrise light breaks through the trees, snow sparkles, and soft footprints mark the ice behind them. The camera tracks smoothly from behind and slightly to one side, then rises a little for a hopeful final view. End with the family continuing safely together. No new animals, no text, no morphing.

---

## Google Drive handoff for the final edit

1. Generate the clips in order and name them `01.mp4` through `10.mp4`.
2. Put them in one Google Drive folder and share that folder link.
3. Include any music, narration, or sound effects you want added, or request a simple emotional edit.
4. The free local editing stack can then trim and order the clips, normalize their dimensions and frame rates, add transitions and audio, generate subtitles if narration is present, and export a final vertical MP4.
