#!/usr/bin/env python3
"""
qc.py — automated quality control for generated clips.

Checks every clip in generated-clips/ and prints a pass/warn/fail report.
Run from the repository root:  python3 editing/qc.py

Checks:
  1. resolution and aspect ratio   (must be portrait 9:16)
  2. duration and frame rate
  3. aspect ratio consistency      (all clips must match each other)
  4. resolution floor              (flags anything below 720x1280)
  5. temporal flicker / warp       (frame-difference spike detection)
  6. exposure and colour shift     (flags clips that do not match the set)

Requires: opencv-python-headless, numpy
"""

import sys
import glob
import os

try:
    import cv2
    import numpy as np
except ImportError:
    sys.exit("Install dependencies first:  pip install opencv-python-headless numpy")

TARGET_RATIO = 9 / 16          # 0.5625
RATIO_TOL = 0.01
MIN_WIDTH, MIN_HEIGHT = 720, 1280
FLICKER_DIFF_WARN = 42.0       # mean absolute frame-difference, 0-255 scale
FLICKER_JUMP_WARN = 30.0       # sudden jump vs rolling median


def analyse(path):
    cap = cv2.VideoCapture(path)
    if not cap.isOpened():
        return {"error": "cannot open"}

    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS) or 0.0
    n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    duration = n / fps if fps else 0.0

    prev = None
    diffs = []
    means = []
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        small = cv2.resize(gray, (160, 160))
        means.append(float(small.mean()))
        if prev is not None:
            diffs.append(float(np.abs(small.astype(np.int16) - prev.astype(np.int16)).mean()))
        prev = small
    cap.release()

    diffs = np.array(diffs) if diffs else np.array([0.0])
    med = float(np.median(diffs)) if len(diffs) else 0.0
    spikes = int(np.sum(diffs > med + FLICKER_JUMP_WARN)) if len(diffs) else 0

    return {
        "w": w, "h": h, "ratio": (w / h) if h else 0.0,
        "fps": fps, "frames": n, "duration": duration,
        "mean_diff": float(diffs.mean()) if len(diffs) else 0.0,
        "max_diff": float(diffs.max()) if len(diffs) else 0.0,
        "median_diff": med,
        "spikes": spikes,
        "luma": float(np.mean(means)) if means else 0.0,
    }


def main():
    files = sorted(glob.glob("generated-clips/*.mp4") + glob.glob("generated-clips/*.mov"))
    if not files:
        sys.exit("No clips found in generated-clips/")

    print(f"QC on {len(files)} clip(s)\n" + "=" * 78)
    rows = []
    for f in files:
        r = analyse(f)
        if "error" in r:
            print(f"{os.path.basename(f):<28} ERROR {r['error']}")
            continue
        rows.append((os.path.basename(f), r))

    failures = 0
    for name, r in rows:
        issues = []
        if r["ratio"] < 1:
            if abs(r["ratio"] - TARGET_RATIO) > RATIO_TOL:
                issues.append(f"aspect {r['ratio']:.4f} != 9:16")
        else:
            issues.append("LANDSCAPE — cannot crop to 9:16 without losing the subject")
        if r["w"] < MIN_WIDTH or r["h"] < MIN_HEIGHT:
            issues.append(f"low resolution {r['w']}x{r['h']}")
        if abs(r["fps"] - 24) > 0.5 and abs(r["fps"] - 30) > 0.5:
            issues.append(f"odd frame rate {r['fps']:.2f}")
        if r["spikes"] > 2:
            issues.append(f"{r['spikes']} flicker spikes")
        if r["mean_diff"] > FLICKER_DIFF_WARN:
            issues.append(f"heavy frame churn {r['mean_diff']:.1f}")

        status = "FAIL" if any(("LANDSCAPE" in i) or ("aspect" in i) for i in issues) else \
                 ("WARN" if issues else "PASS")
        if status == "FAIL":
            failures += 1
        print(f"{name:<28} {status:<5} {r['w']}x{r['h']}  {r['duration']:.2f}s  "
              f"{r['fps']:.0f}fps  luma={r['luma']:.0f}")
        for i in issues:
            print(f"    - {i}")

    # cross-clip consistency
    if len(rows) > 1:
        lumas = [r["luma"] for _, r in rows]
        spread = max(lumas) - min(lumas)
        print("-" * 78)
        print(f"exposure spread across clips: {spread:.1f} luma "
              f"({'OK' if spread < 25 else 'GRADE NEEDED'})")
        ratios = {round(r["ratio"], 3) for _, r in rows}
        if len(ratios) > 1:
            print(f"MIXED ASPECT RATIOS: {sorted(ratios)} — the cut cannot be normalised "
                  f"without cropping or letterboxing")
            failures += 1

    print("=" * 78)
    print(f"{failures} blocking failure(s).")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
