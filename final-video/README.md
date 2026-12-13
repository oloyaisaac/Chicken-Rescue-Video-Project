# final-video/

The finished film and its exports.

| File | What it is |
| --- | --- |
| `chicken-rescue-final.mp4` | **The film.** 1080×1920 vertical, 50.00s, H.264 + AAC, 48 MB |
| `poster.jpg` | Poster frame from the closing image |
| `audio-bed.wav` | The isolated audio bed, 48 kHz stereo |

Google Drive: <https://drive.google.com/drive/folders/1JRyXHv5MjOox4_EVIN-Wynam6WdFv_t6>

## How it was built

```bash
python3 editing/make_audio.py     # synthesises audio/bed.wav (no downloads, no licensing)
bash editing/build.sh             # QC gate -> normalise -> dissolve -> mux
```

`build.sh` refuses to export if `editing/qc.py` reports a blocking failure.

## Spec

| Property | Value |
| --- | --- |
| Resolution | 1080 × 1920, DAR 9:16 |
| Duration | 50.00 s (5 clips, dissolves, 2.2s held tail) |
| Frame rate | 24 fps |
| Video | H.264 High, yuv420p, faststart |
| Audio | AAC 192 kb/s, 48 kHz stereo, mean −16.2 dB |
| Loudness | ≈ −16 LUFS target, peak ≤ −0.5 dBTP |

## Structure

| Time | Clip | Beat |
| --- | --- | --- |
| 0.0 – 10.0 | 01 | Walk, the ice cracks, the chick falls through |
| 9.4 – 10.0 | — | dissolve |
| 10.0 – 19.4 | 02 | The chick sinks, the mother dives |
| 18.8 – 19.4 | — | dissolve |
| 19.4 – 28.8 | 03 | She nearly reaches it, the weeds take hold |
| 28.2 – 28.8 | — | dissolve |
| 28.8 – 38.2 | 04 | Freed, the final push, she is spent |
| 36.8 – 38.2 | — | long dissolve into quiet |
| 38.2 – 50.0 | 05 | Stillness, she wakes, the family huddles |

## Known limitations — stated honestly

1. **Clip 2: the mother hen changes colour.** She is golden-buff in clips 1, 3, 4
   and 5, but renders **near-black** while diving in clip 2. This is a character
   continuity break that the edit cannot fix.
2. **Resolution.** Source clips are 360 × 640; the film upscales and sharpens to
   1080 × 1920. It will look soft on a large screen.
3. **Clip 5 has the wrong chick count.** It shows **two yellow chicks and no cream
   or grey sibling** — the grey chick is missing entirely. The brief requires
   exactly three: yellow, cream, grey.
4. **Clip 1 background.** The mother's reflection is present, the chicks' are not,
   in the wide shot.
5. **Synthesised score.** The music is generated procedurally with numpy. It is
   honest and licence-free, but it is a bed, not an orchestral score.
