# final-video/

The finished film and its exports.

| File | What it is |
| --- | --- |
| `chicken-rescue-final.mp4` | **The film (v3).** 1080×1920 vertical, 50.00s, H.264 + AAC, 51 MB |
| `poster.jpg` | Poster frame at 46.7s, from live motion |
| `audio-bed.wav` | The isolated audio bed, 48 kHz stereo |

Google Drive: <https://drive.google.com/drive/folders/1JRyXHv5MjOox4_EVIN-Wynam6WdFv_t6>

In Drive **use `chicken-rescue-final-v3.mp4`** (`1xFnLo48zypkOkExgCY7d3jRQvZIdwL2u`).
The v1 and v2 files are renamed `-SUPERSEDED` and kept for comparison. Nothing has
been deleted.

## How it was built

```bash
python3 editing/make_audio.py     # synthesises audio/bed.wav (no downloads, no licensing)
bash editing/build.sh             # QC gate -> normalise -> hard-cut concat -> mux
```

`build.sh` refuses to export if `editing/qc.py` reports a blocking failure.

## Spec

| Property | Value |
| --- | --- |
| Resolution | 1080 × 1920, DAR 9:16 |
| Duration | 50.00 s exactly, video and audio |
| Frame rate | 24 fps |
| Video | H.264 High, yuv420p, faststart |
| Audio | AAC 192 kb/s, 48 kHz stereo |
| Loudness | −16.07 dBFS RMS, −0.89 dBFS true peak, zero clipped samples |

`build.sh` asserts that both streams equal the 50 s target and exits non-zero if
they do not, because a silent 0.96 s A/V mismatch is exactly what v1 shipped.

`make_audio.py` limits *then* renormalises in a loop and finishes with a plain
gain scale-down, never a clip. v1 and v2 hard-clipped 464 samples, and AAC added
a further +2 dB of true-peak overshoot on playback (+2.15 dBFS, audible
distortion) even though the source WAV measured a legal −0.45 dBFS.

## Structure

Hard cuts at 10, 20, 30 and 40 s. Deliberately no dissolves: the source clips
each cut angles internally, so a cross-fade stacked two different framings on top
of each other and produced ghosted double-exposures (two mothers at 28.5 s).

| Time | Clip | Beat |
| --- | --- | --- |
| 0.0 – 10.0 | 01 | Walk, the ice cracks, the chick falls through |
| 10.0 – 20.0 | 02 | The chick sinks, the mother dives |
| 20.0 – 30.0 | 03 | She nearly reaches it, the weeds take hold |
| 30.0 – 40.0 | 04 | Freed, the final push, she is spent |
| 40.0 – 50.0 | 05 | Stillness, she wakes, the family huddles |

Video fades to black 48.6 → 49.8 s; the closing chord fades out over the same
window and lands on black.

## Known limitations — stated honestly

1. **Clip 5 has the wrong cast at the end.** The brief's three chicks are yellow,
   cream and grey. The closing shot shows two yellow chicks; the cream and grey
   siblings are gone. Fixing this needs a new Flow clip, not an edit.
2. **Clip 2: the mother hen changes colour.** She is golden-buff in clips 1, 3, 4
   and 5, but renders **near-black** while diving in clip 2. This is a character
   continuity break that the edit cannot fix.
3. **Resolution.** Source clips are 360 × 640; the film upscales and sharpens to
   1080 × 1920. It will look soft on a large screen.
4. **The rescue itself never lands on screen.** The mother's dive and the weeds
   taking hold are both staged, but the moment she grips the chick is not shown;
   the film cuts from reach to recovery.
5. **Clip 1 background.** The mother's reflection is present, the chicks' are not,
   in the wide shot.
6. **Synthesised score.** The music is generated procedurally with numpy. It is
   honest and licence-free, but it is a bed, not an orchestral score.
