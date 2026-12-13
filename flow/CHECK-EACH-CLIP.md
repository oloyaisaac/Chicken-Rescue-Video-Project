# Check each clip before paying for the next one

Five clips is 250 credits. If clip 2 is wrong you want to know at clip 2, not
after clip 5. This is the gate.

## Automatic

    python editing/qc_character.py flow/clip-2/2-start-frame.png
    python editing/qc_character.py downloaded/clip-2.mp4

It prints PASS or REJECT and exits 1 on a reject. Run it on the **start frame
before** you generate, and on the **clip after**.

It was validated both ways:

| Input | Result |
| --- | --- |
| The old 2-start-frame.png that caused the black hen | **REJECT** — plants 5.33% of frame |
| All seven new start frames | **PASS** |
| v1 delivered film, underwater section | REJECT — bird at hue 151deg, sat 0.12 |

### What it can and cannot see

It catches **plants/kelp/coral** reliably, and it catches a **chroma-less
silhouette** bird. It does **not** reliably tell the mother from the yellow
chick — both are warm and saturated, and on a frame with kelp it reported the
chick as "the bird" and called her golden. Treat a bird PASS as weak evidence.

The first version of this script used "average hue of the darkest 12% of
pixels" and **passed the exact frame that caused the black hen**. It was
throwing away, not patched. If you ever tune this, test it against the bad frame
in git history first:

    git show f85f3e9:flow/clip-2/2-start-frame.png > /tmp/bad.png
    python editing/qc_character.py /tmp/bad.png   # must print REJECT

## Manual — the checks a script cannot make

Look at each clip. Answer these before generating the next one.

- [ ] **Is the mother golden?** Not black, not a silhouette, not shadowed.
- [ ] **Exactly four birds** — hen, yellow, cream, grey. No extras, none missing.
- [ ] **Does she swim?** Legs kicking, body horizontal. Not gliding or flying.
- [ ] **Camera angle changes** during the clip, as the prompt asks.
- [ ] **Portrait 9:16**, full 10 seconds, no text or watermark.
- [ ] **No fish, no coral, no kelp, no weeds.**

## If one fails

Do not re-shoot all five. `clip-6-optional/PROMPT.txt` has a swap-in function
for clips 2, 3 and 5 — set it to the one you need. One failure costs 50 credits
to fix, not 250.
