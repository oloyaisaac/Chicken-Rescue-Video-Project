# How to write these prompts

Your note was correct and it cost us two clips. Here is what changed.

## 1. Settings are not prompts

I was writing `vertical 9:16`, `10-second`, `single continuous shot`, and `use the supplied image as the first frame` into the prompt text. That was wasted words — and worse, it **hid a real problem**:

> **Aspect ratio and duration are set by the Flow interface, not by the words.**
> Clips 1 and 2 came back 864 × 480 landscape even though the prompt said `vertical 9:16`
> eight times. Flow ignored the text and used the project setting.
>
> **Before generating, set the project/output aspect ratio to 9:16 portrait in Flow's UI.**
> Check the first frame's thumbnail in the UI is tall, not wide. If the preview box is
> landscape, every clip you make will be landscape.

The prompt now describes **only what happens in the shot**. No metadata, no format instructions.

## 2. Write performance, not description

`Create a cinematic 3D animated shot` tells Flow nothing it doesn't know. What it needs is
**who moves, how, in what order, and what the camera does**. Compare:

| Weak | Strong |
| --- | --- |
| "The mother dives toward her chick" | "She folds her wings and drops head-first, three sharp downstrokes, then glides. Her comb and neck feather tufts peel backwards in the water. The chick tilts its head up and slightly opens its beak." |
| "The ice breaks" | "A white fracture line runs ahead of her foot in one fast stroke. The sheet drops two centimetres, pauses, then folds inward and the chick goes through." |

Detail is not decoration. It is **the instruction about what to animate**.

## 3. Vary the angles

Every clip was locked at one eye-level tracking shot. That is why the set feels flat. Each
clip now names a distinct camera plan, and shots are cut into **two or three angles inside
the clip** — Flow holds a continuous camera far too long, which is what makes it look synthetic.

The camera vocabulary used:

- **Low tracking** — lens at chick height, skating with them
- **Overhead** — straight down on the ice, birds as shapes
- **POV under the surface** — looking up through the hole
- **Dutch-in from below** — tilted, looking up at the mother breaking the surface
- **Slow crane up** — reveals the lake at the end

## 4. Fight the two "AI slop" giveaways

These are the things that make people say "that's AI":

**a) Floaty birds.** Objects in water must **intersect the surface line**. Feathers and bubbles
rise. Wings move with resistance. A hen sits *in* water, not on top of it.

**b) Wrong physics in the wrong world.** A freshwater frozen lake has no coral. Loose feathers
sink in air and rise in water. Bubbles always go up.

Every prompt now carries explicit water physics and an explicit "no coral" instruction, because
the negative-prompt field was not stopping it.

## 5. The negative prompt is not optional

Keep using it. It was already in `flow/README.md` and it still needs `ocean coral` in it.
Added now: `duck-like floating, birds sitting on water surface, folded still wings, flat ice
sheet, mirrored reflection only, beaks passing through water`.

## 6. What still must be watched by eye

No prompt prevents character drift reliably. After every generation, check:

1. **Exactly three chicks** — not two, not four.
2. **One brown patch, on the chick's LEFT eye** (viewer's right when it faces us). It drifted
   onto the wrong eye in clips 3–5.
3. **The three crown feathers** — present and separate.
4. **The mother's beak and eyes do not deform** while she is in motion.
5. **Something is in contact with the water surface** in every underwater or floating shot.

If any of those fail, do not use the clip. It is the difference between a film and slop.
