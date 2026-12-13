#!/usr/bin/env python3
"""
make_audio.py — builds the complete audio bed for Chicken Rescue.

Everything is synthesised locally with numpy. No downloads, no licensing
questions, no paid libraries.

Layers
  score      : slow piano-like tones, drone pads, resolving to major at the end
  ambience   : cold wind (filtered noise), underwater rumble (low-passed noise)
  sfx        : ice crack, splash, bubbles, wingbeats, chick peeps, water drips
  mix        : loudness-normalised to -16 LUFS-ish, true peak under -1.5 dB

Usage:  python3 editing/make_audio.py
Output: audio/bed.wav  (48 kHz stereo, 24-bit)
"""

import os
import wave
import numpy as np

SR = 48000
OUT = "audio/bed.wav"

# scene boundaries in seconds, matching the edit
# 01 walk/break  0.0 - 10.0
# 02 dive       10.0 - 20.0
# 03 tangle     20.0 - 30.0
# 04 push       30.0 - 40.0
# 05 wake       40.0 - 50.0
TOTAL = 50.0
N = int(TOTAL * SR)

rng = np.random.default_rng(7)


# ---------------------------------------------------------------- utilities
def env_ad(n, attack, decay, sr=SR):
    """Attack-decay envelope in samples."""
    a = max(1, int(attack * sr))
    d = max(1, n - a)
    e = np.concatenate([np.linspace(0, 1, a), np.exp(-np.linspace(0, 6, d))])
    return e[:n]


def place(buf, sig, at, gain=1.0):
    i = int(at * SR)
    j = min(len(buf), i + len(sig))
    if i >= len(buf):
        return
    buf[i:j] += sig[: j - i] * gain


def lowpass(x, cutoff, sr=SR, order=2):
    """Cheap one-pole cascaded low-pass."""
    a = np.exp(-2 * np.pi * cutoff / sr)
    y = x.copy()
    for _ in range(order):
        out = np.empty_like(y)
        prev = 0.0
        for i, v in enumerate(y):          # slow but this runs once
            prev = (1 - a) * v + a * prev
            out[i] = prev
        y = out
    return y


def bandpass(x, lo, hi, sr=SR):
    return lowpass(x, hi, sr) - lowpass(x, lo, sr)


def piano(freq, dur, sr=SR):
    """Simple struck-string tone: fundamental + harmonics with fast decay."""
    n = int(dur * sr)
    t = np.arange(n) / sr
    sig = np.zeros(n)
    for k, amp in enumerate([1.0, 0.5, 0.28, 0.16, 0.09, 0.05], start=1):
        sig += amp * np.sin(2 * np.pi * freq * k * t) * np.exp(-t * (2.2 + k * 0.7))
    sig *= np.clip(np.linspace(0, 1, n) * 200, 0, 1)      # tiny click-free attack
    return sig * 0.25


def noise(n):
    return rng.normal(0, 1, n)


# ---------------------------------------------------------------- layers
score = np.zeros(N)
amb = np.zeros(N)
sfx = np.zeros(N)

# --- ambience: cold wind across the whole film, fading under water
t_all = np.arange(N) / SR
wind = lowpass(noise(N), 420) * 0.6 + lowpass(noise(N), 90) * 1.2
wind_mod = 0.55 + 0.45 * np.sin(2 * np.pi * 0.07 * t_all) ** 2
wind *= wind_mod
# duck the wind while underwater (clips 2-4 => 10-40s)
duck = np.ones(N)
duck[int(10 * SR):int(40 * SR)] = 0.18
amb += wind * duck * 0.10

# underwater rumble 10-40s
rum = lowpass(noise(N), 70) * duck
amb += rum * 0.16

# --- music: sparse notes. Key of D minor, resolving to D major at the end.
D3, F3, A3, C4, D4, E4, F4, A4, Bb3 = 146.83, 174.61, 220.0, 261.63, 293.66, 329.63, 349.23, 440.0, 233.08
Fsh4 = 369.99          # the major third, for the resolution
A4maj = 440.0

notes = [
    # (time, freq, gain)  — sparse, let silence work
    (0.6,  D4, 0.9), (2.4, A3, 0.7), (4.6, F4, 0.8), (6.8, E4, 0.6),
    (9.2,  D4, 0.5),
    (11.0, D3, 0.9), (12.6, F3, 0.7), (14.4, A3, 0.8), (16.2, C4, 0.7),
    (18.2, Bb3, 0.6),
    (20.6, A3, 0.9), (22.4, F3, 0.7), (24.6, E4, 0.8), (27.0, D4, 0.6),
    (33.4, F3, 0.8), (35.6, A3, 0.7), (37.8, D4, 0.6),
    (41.2, D4, 0.55), (43.0, A3, 0.5),                    # quiet before the turn
    (45.4, Fsh4, 0.95), (46.6, A4maj, 0.8), (47.6, D4, 0.9), (48.6, D4, 0.7),
]
for at, f, g in notes:
    place(score, piano(f, 4.0), at, g * 0.55)

# drone pad under the underwater section
pad = np.zeros(N)
seg = slice(int(10 * SR), int(40 * SR))
seg_n = seg.stop - seg.start
tt = np.arange(seg_n) / SR
pad_seg = (np.sin(2 * np.pi * D3 * tt) * 0.5 +
           np.sin(2 * np.pi * A3 * tt) * 0.35 +
           np.sin(2 * np.pi * F3 * tt) * 0.22)
pad_seg *= np.hanning(seg_n)
pad[seg] = pad_seg
score += lowpass(pad, 500) * 0.10

# --- SFX
def crack(dur=0.45, bright=2600):
    n = int(dur * SR)
    s = bandpass(noise(n), 700, bright) * env_ad(n, 0.001, dur)
    return s * 0.5

def splash(dur=0.7):
    n = int(dur * SR)
    s = bandpass(noise(n), 250, 5200) * env_ad(n, 0.004, dur)
    return s * 0.45

def peep(f0=1500, dur=0.11):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = f0 * (1 + 0.35 * np.sin(2 * np.pi * 9 * t))
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * env_ad(n, 0.006, dur)
    return s * 0.22

def wingbeat(dur=0.22):
    n = int(dur * SR)
    return lowpass(noise(n), 380) * env_ad(n, 0.012, dur) * 0.5

def bubble_pop(dur=0.05, f=900):
    n = int(dur * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * f * t * (1 - 0.4 * t / dur)) * env_ad(n, 0.001, dur) * 0.12

# CLIP 1 — crack then break then splash (beat B starts ~4.6s)
place(sfx, crack(0.18, 1900), 4.55, 0.35)          # first hairline
place(sfx, crack(0.30, 2200), 5.05, 0.55)          # spreading
place(sfx, crack(0.55, 3000), 5.75, 0.95)          # the collapse
place(sfx, splash(0.85), 5.95, 0.85)
for i in range(7):
    place(sfx, bubble_pop(0.05, 700 + 90 * i), 6.15 + i * 0.09, 0.5)
# chicks alarmed after the fall
for at, f in [(7.0, 1450), (7.35, 1520), (8.4, 1350), (8.75, 1600)]:
    place(sfx, peep(f), at, 0.7)

# CLIP 2 — dive entry, water rush, wingbeats, bubbles
place(sfx, splash(0.9), 10.05, 0.75)
for i in range(9):
    place(sfx, wingbeat(), 11.2 + i * 0.55, 0.55)
for i in range(26):                                   # bubble column
    place(sfx, bubble_pop(0.05, 500 + (i % 9) * 120), 10.4 + i * 0.28, 0.35)

# CLIP 3 — struggle: fast wingbeats, thrashing water, strained calls
for i in range(16):
    place(sfx, wingbeat(), 20.3 + i * 0.42, 0.62)
place(sfx, splash(1.1), 24.9, 0.5)
for at, f in [(22.0, 1250), (23.1, 1300), (26.2, 1180), (28.4, 1380)]:
    place(sfx, peep(f, 0.14), at, 0.7)

# CLIP 4 — release, then ascent, then fade
place(sfx, splash(0.5), 30.2, 0.4)
for i in range(10):                                   # rising bubble burst
    place(sfx, bubble_pop(0.05, 600 + i * 70), 33.6 + i * 0.33, 0.45)
for i in range(6):
    place(sfx, wingbeat(), 34.4 + i * 0.62, 0.4)
# the heartbeat that fades out
for i, at in enumerate([36.8, 37.9, 38.9, 39.7]):
    n = int(0.16 * SR); t = np.arange(n) / SR
    thump = np.sin(2 * np.pi * 48 * t) * np.exp(-t * 22)
    place(sfx, thump, at, 0.55 * (1 - i * 0.2))

# CLIP 5 — near silence in beat A, single peep, then wake
for at, f, g in [(41.2, 1450, 0.5), (43.6, 1520, 0.42)]:
    place(sfx, peep(f), at, g)
n = int(0.5 * SR); t = np.arange(n) / SR
gasp = lowpass(noise(n), 1400) * np.exp(-t * 5) * 0.35
place(sfx, gasp, 45.2, 0.8)                          # the breath when she wakes
place(sfx, splash(0.45), 46.6, 0.45)                 # hauling out
# joyful chicks
for at, f in [(47.2, 1700), (47.5, 1780), (47.9, 1650), (48.4, 1820)]:
    place(sfx, peep(f, 0.1), at, 0.75)


# ---------------------------------------------------------------- mix
stem_score = score
stem_amb = amb
stem_sfx = sfx

# gentle sidechain: duck the score under loud sfx moments
env = lowpass(np.abs(stem_sfx), 3)                    # slow envelope
env = env / (env.max() + 1e-9)
gain = 1.0 - 0.45 * np.clip(env * 3, 0, 1)

mix = stem_score * gain + stem_amb + stem_sfx

# DC remove
mix -= mix.mean()

# loudness FIRST: aim ~-16 LUFS integrated, approximated with RMS targeting
rms = np.sqrt(np.mean(mix ** 2))
target_rms = 10 ** (-16 / 20)          # 0.158
mix *= target_rms / (rms + 1e-12)

# THEN limit. The old chain normalised loudness, limited, then restored
# loudness -- which pushed the peaks straight back past the ceiling, and the
# final np.clip(-0.95) hard-clipped 464 samples. Hard clipping distorts, and a
# lossy codec adds a further +1 to +2 dB of true-peak overshoot on top, so the
# film was clipping at +2.15 dBFS on playback.
#
# Now: iterate soft-limit -> renormalise until the peak converges, and finish
# with a plain gain scale-down (never a clip) so the ceiling is guaranteed.
CEILING = 10 ** (-3.0 / 20)             # -3 dBFS, leaves room for AAC overshoot
for _ in range(8):
    if np.abs(mix).max() <= CEILING:
        break
    mix = CEILING * np.tanh(mix / CEILING)      # soft knee, no hard edges
    mix *= target_rms / (np.sqrt(np.mean(mix ** 2)) + 1e-12)

if np.abs(mix).max() > CEILING:                 # guarantee, by gain only
    mix *= CEILING / np.abs(mix).max()

# short fades to avoid clicks
f = int(0.35 * SR)
mix[:f] *= np.linspace(0, 1, f)
mix[-f:] *= np.linspace(1, 0, f)

stereo = np.stack([mix, np.roll(mix, 37)], axis=1)    # tiny width, no phase issues
stereo = np.clip(stereo, -1, 1)

os.makedirs("audio", exist_ok=True)
pcm = (stereo * 32767).astype(np.int16)
with wave.open(OUT, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())

print(f"wrote {OUT}  {TOTAL:.1f}s  {SR} Hz stereo")
print(f"peak {np.abs(mix).max():.3f}   rms {np.sqrt(np.mean(mix**2)):.4f}")
