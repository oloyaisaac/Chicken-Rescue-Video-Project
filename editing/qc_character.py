#!/usr/bin/env python3
"""
qc_character.py -- automated gate for the two defects that actually shipped.

WHY THIS EXISTS
  v3 shipped a black mother and plants on a freshwater lake bed. Both were
  visible in the source start frames BEFORE any credits were spent. This script
  catches them so the next 250 credits are not wasted.

  An earlier version of this file used "mean hue of the darkest 12% of pixels"
  and PASSED the very frame that caused the black hen. It was measuring
  underwater water and seaweed, not the bird. That version was deleted, not
  patched. This one finds the bird before it judges her.

      python editing/qc_character.py flow/clip-2/2-start-frame.png
      python editing/qc_character.py clip.mp4

Exit 1 on a blocking defect.
"""
import sys, colorsys
import numpy as np

GOLD_HUE, GOLD_HUE_TOL = 30.0, 50.0     # amber .. orange family
GOLD_SAT_MIN = 0.25
BLOCK_HUE = (95.0, 235.0)               # cyan .. blue = chroma-less bird
BLOCK_SAT_MAX = 0.34
VEGETATION_MAX = 0.030                  # fraction of frame; brief says bare bed

WARM = ((0, 70), (300, 360))            # red/orange/gold
COOL = ((70, 200),)                     # green/cyan/blue


def in_ranges(h, ranges):
    m = np.zeros_like(h, dtype=bool)
    for lo, hi in ranges:
        m |= (h >= lo) & (h < hi)
    return m


def hsv_arrays(rgb):
    mx = rgb.max(axis=2); mn = rgb.min(axis=2)
    v = mx
    s = np.where(mx > 1e-6, (mx - mn) / np.maximum(mx, 1e-6), 0.0)
    r, g, b = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]
    d = np.maximum(mx - mn, 1e-6)
    h = np.zeros_like(mx)
    m = (mx == r)
    h[m] = (60 * ((g - b) / d) % 360)[m]
    m = (mx == g) & (mx != r)
    h[m] = (60 * ((b - r) / d) + 120)[m]
    m = (mx == b) & (mx != r) & (mx != g)
    h[m] = (60 * ((r - g) / d) + 240)[m]
    return h, s, v


def find_bird(h, s, v):
    """
    Warm-ish, saturated, mid-bright pixels = candidate plumage.
    Return (hue, sat, mass) or None if too little to be a bird.
    """
    cand = in_ranges(h, WARM) & (s > GOLD_SAT_MIN) & (v > 0.16) & (v < 0.97)
    mass = float(cand.mean())
    if mass < 0.004:
        return None
    hue, sat = float(np.median(h[cand])), float(np.median(s[cand]))
    return hue, sat, mass


def analyse(rgb):
    h, s, v = hsv_arrays(rgb)
    bird = find_bird(h, s, v)

    warm_golden = (in_ranges(h, [((0), 70)]) & (s > 0.30) & (v > 0.20)).mean()

    # vegetation: green, but NOT the pale cyan leaf-like fronds that read as
    # kelp. Those sit high in value and low in saturation; real kelp/foliage is
    # more saturated and mid-valued.
    greenery = ((h >= 72) & (h <= 168) & (s > 0.34) & (v > 0.10) & (v < 0.88)).mean()

    return bird, float(warm_golden), float(greenery)


def frames_of(path):
    ext = path.lower().rsplit('.', 1)[-1]
    if ext in ('png', 'jpg', 'jpeg', 'webp', 'bmp'):
        from PIL import Image
        yield 0.0, np.asarray(Image.open(path).convert('RGB')).astype(np.float32) / 255.0
        return
    import av
    c = av.open(path, metadata_errors='ignore')
    vb = float(c.streams.video[0].time_base)
    for i, f in enumerate(c.decode(video=0)):
        t = float(f.pts * vb) if f.pts is not None else i / 24.0
        yield t, f.to_ndarray(format='rgb24').astype(np.float32) / 255.0
    c.close()


def main(path):
    print(f"== {path} ==")
    rows = []
    for t, rgb in frames_of(path):
        rows.append((t,) + analyse(rgb))
    if not rows:
        print("  no frames decoded"); return 2

    ts = np.array([r[0] for r in rows])
    birds = [r[1] for r in rows]
    gold = np.array([r[2] for r in rows])
    green = np.array([r[3] for r in rows])

    found = [(t, b) for t, b in zip(ts, birds) if b is not None]
    bad = 0

    print(f"  frames {len(rows)}  ({ts[-1]:.1f}s)   bird found in {len(found)}/{len(rows)}")

    if found:
        hues = np.array([b[0] for _, b in found])
        sats = np.array([b[1] for _, b in found])
        mass = np.array([b[2] for _, b in found])
        print(f"  bird hue      : median {np.median(hues):6.1f}deg"
              f"   want {GOLD_HUE:.0f} +-{GOLD_HUE_TOL:.0f}")
        print(f"  bird sat      : median {np.median(sats):6.2f}      want >= {GOLD_SAT_MIN}")
        print(f"  bird size     : median {np.median(mass)*100:5.2f}% of frame")

        off_hue = np.abs(((hues - GOLD_HUE + 180) % 360) - 180)
        wrong = off_hue > GOLD_HUE_TOL
        colourless = (sats <= BLOCK_SAT_MAX) & (hues >= BLOCK_HUE[0]) & (hues <= BLOCK_HUE[1])

        if wrong.mean() > 0.5:
            print(f"  FAIL  bird is the wrong colour on {wrong.mean()*100:.0f}% of frames"
                  f" (hue {np.median(hues):.0f}deg vs target {GOLD_HUE:.0f}deg)")
            bad = 1
        elif colourless.mean() > 0.5:
            print("  FAIL  bird has almost no chroma -- silhouette/black signature")
            bad = 1
        else:
            print("  ok    bird is golden")
    else:
        print(f"  golden mass   : max {gold.max()*100:.2f}% of frame")
        if gold.max() < 0.006:
            print("  FAIL  no golden bird found anywhere in this shot")
            bad = 1
        else:
            print("  ok    golden subject present (no clear plumage block)")

    print(f"  vegetation    : max {green.max()*100:5.2f}% of frame"
          f"   limit {VEGETATION_MAX*100:.1f}%")
    if green.max() > VEGETATION_MAX:
        print(f"  FAIL  plants in shot (worst at {ts[int(np.argmax(green))]:.1f}s)."
              " Brief says bare lake bed, no kelp, no coral.")
        bad = 1
    else:
        print("  ok    no plants")

    print("  RESULT:", "REJECT" if bad else "PASS")
    return bad


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    sys.exit(main(sys.argv[1]))
