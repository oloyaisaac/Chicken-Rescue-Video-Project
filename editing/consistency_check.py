#!/usr/bin/env python3
"""
consistency_check.py -- measure whether the mother hen is the SAME bird and
whether the world is the SAME world across all start frames.

Eyeballing five images side by side is how six different hens shipped last time.
This puts numbers on it.

Identity is measured on CHROMATICITY (r,g,b normalised by their sum) and
saturation, NOT on raw brightness: a real hen is brighter standing on the ice
at dawn than she is underwater, and that is correct. What must not change is
the hue of her plumage.

    python editing/consistency_check.py archive/images/00-character-reference.png flow/clip-1/1-start-frame.png ...

Include the character reference sheet as the first argument: every frame is
compared against it, and against every other frame.

Calibration: the old black-hen frame (git show f85f3e9:flow/clip-2/2-start-frame.png)
must FAIL against the new set. If it does not, this check is toothless.
"""
import sys, itertools
import numpy as np
from PIL import Image


def hen_pixels(path):
    """Isolate the mother hen: the largest warm/gold blob in the frame."""
    im = np.asarray(Image.open(path).convert('RGB')).astype(np.float32) / 255.0
    mx = im.max(axis=2); mn = im.min(axis=2)
    v = mx
    s = np.where(mx > 1e-6, (mx - mn) / np.maximum(mx, 1e-6), 0.0)
    r, g, b = im[:, :, 0], im[:, :, 1], im[:, :, 2]
    d = np.maximum(mx - mn, 1e-6)
    h = np.zeros_like(mx)
    m = (mx == r); h[m] = (60 * ((g - b) / d) % 360)[m]
    m = (mx == g) & (mx != r); h[m] = (60 * ((b - r) / d) + 120)[m]
    m = (mx == b) & (mx != r) & (mx != g); h[m] = (60 * ((r - g) / d) + 240)[m]

    gold = (h >= 15) & (h <= 55) & (s > 0.28) & (v > 0.25) & (v < 0.95)
    if gold.sum() < 500:
        return None, None, im

    small = gold[::8, ::8]
    from collections import deque
    best = None; seen = np.zeros_like(small, dtype=bool)
    H, W = small.shape
    for y in range(H):
        for x in range(W):
            if small[y, x] and not seen[y, x]:
                q = deque([(y, x)]); seen[y, x] = True; comp = []
                while q:
                    cy, cx = q.popleft(); comp.append((cy, cx))
                    for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
                        ny, nx = cy+dy, cx+dx
                        if 0 <= ny < H and 0 <= nx < W and small[ny, nx] and not seen[ny, nx]:
                            seen[ny, nx] = True; q.append((ny, nx))
                if best is None or len(comp) > len(best):
                    best = comp
    if best is None or len(best) < 20:
        return None, None, im

    ys = np.array([p[0] for p in best]) * 8
    xs = np.array([p[1] for p in best]) * 8
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    crop = im[y0:y1+1, x0:x1+1]
    mask = gold[y0:y1+1, x0:x1+1]
    px = crop[mask]
    return px, (x0, y0, x1, y1), im


def hen_signature(px):
    """Brightness-invariant identity signature of the isolated bird."""
    r, g, b = px[:, 0], px[:, 1], px[:, 2]
    mx = px.max(axis=1); mn = px.min(axis=1)
    s = np.where(mx > 1e-6, (mx - mn) / np.maximum(mx, 1e-6), 0.0)
    tot = np.maximum(r + g + b, 1e-6)
    chroma = np.array([float((r / tot).mean()), float((g / tot).mean()),
                       float((b / tot).mean())])
    return {'chroma': chroma, 'mean_sat': float(s.mean()),
            'mean_val': float(mx.mean())}


def world_signature(im):
    """Palette of the world: brightest + darkest bands of the scene."""
    lum = im.mean(axis=2)
    hi = im[lum > np.percentile(lum, 88)].mean(axis=0)
    lo = im[lum < np.percentile(lum, 12)].mean(axis=0)
    return np.concatenate([hi, lo])


def red_comb_frac(im):
    """Fraction of the frame that is saturated red -- the mother's comb and
    wattles. A silhouette hen has none; a yellow chick has none. This is the
    discriminator that stops the check from mistaking the chick for the hen."""
    mx = im.max(axis=2); mn = im.min(axis=2)
    s = np.where(mx > 1e-6, (mx - mn) / np.maximum(mx, 1e-6), 0.0)
    r, g, b = im[:, :, 0], im[:, :, 1], im[:, :, 2]
    d = np.maximum(mx - mn, 1e-6)
    h = np.zeros_like(mx)
    m = (mx == r); h[m] = (60 * ((g - b) / d) % 360)[m]
    m = (mx == g) & (mx != r); h[m] = (60 * ((b - r) / d) + 120)[m]
    m = (mx == b) & (mx != r) & (mx != g); h[m] = (60 * ((r - g) / d) + 240)[m]
    red = ((h < 18) | (h > 342)) & (s > 0.30) & (mx > 0.12)
    return float(red.mean() * 100)


def chroma_drift(a, b):
    return float(np.abs(a - b).mean() * 100)


def main(paths):
    print(f"checking {len(paths)} frames\n")
    sigs, worlds, reds = {}, {}, {}
    for p in paths:
        px, box, im = hen_pixels(p)
        name = p.split('/')[-1]
        if px is None:
            print(f"{p}\n  !! no golden hen found -- cannot judge\n"); continue
        sigs[p] = hen_signature(px)
        worlds[p] = world_signature(im)
        reds[p] = red_comb_frac(im)
        s = sigs[p]
        ar = (box[2]-box[0]) / max(1, (box[3]-box[1]))
        print(f"{name:28s} chroma=({s['chroma'][0]:.3f},{s['chroma'][1]:.3f},"
              f"{s['chroma'][2]:.3f}) sat={s['mean_sat']:.2f} val={s['mean_val']:.2f} "
              f"aspect={ar:.2f} red={reds[p]:.3f}%")

    if len(sigs) < 2:
        print("\nnot enough frames compared"); return 2

    print("\n--- pairwise chromaticity drift (lower = same bird) ---")
    worst = 0.0; worst_world = 0.0
    for a, b in itertools.combinations(sigs, 2):
        dc = chroma_drift(sigs[a]['chroma'], sigs[b]['chroma'])
        dw = float(np.abs(worlds[a] - worlds[b]).mean() * 100)
        worst = max(worst, dc); worst_world = max(worst_world, dw)
        print(f"  {a.split('/')[-1][:16]:17s} vs {b.split('/')[-1][:16]:17s} "
              f"hen drift {dc:5.2f}   world drift {dw:5.2f}")

    print(f"\nMAX hen chromaticity drift : {worst:.2f}   (lower = same bird)")
    print(f"MAX world palette drift    : {worst_world:.2f}   (lower = same place)")


    bad = 0
    print("\n--- red comb gate (the mother must show her comb in every frame) ---")
    for p in sigs:
        ok = reds[p] >= 0.25
        print(f"  {p.split('/')[-1][:28]:29s} red {reds[p]:6.3f}%  "
              f"{'ok' if ok else 'FAIL -- no red comb: silhouette or wrong bird'}")
        if not ok:
            bad = 1
    if worst > 3.0:
        print("FAIL  the mother is not the same bird across these frames")
        bad = 1
    else:
        print("ok    mother reads as the same bird")
    if worst_world > 18.0:
        print("warn  the world palette shifts between frames "
              "(expected a little: ice surface vs under water)")
    return bad


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
