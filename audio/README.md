# audio/

The audio bed for this project. **Owned by the agent, not the user.** The user generates clips only; everything audible is built here.

## Division of labour

| Who | Does |
| --- | --- |
| **User** | Generates the 5 Flow clips and uploads them to Drive `generated-clips/` |
| **Agent** | Inspects clips, assembles the cut, **builds the full audio bed**, adds optional narration, exports the final MP4 |

Flow clips will be **silent or near-silent**. Do not wait for audio from the user. Build it.

## What gets built

| Layer | Content | Source |
| --- | --- | --- |
| Score | Warm, restrained piano + soft strings; resolves to major on the revival | Royalty-free / CC0, or synthesised locally |
| Ambience | Cold wind across ice, faint water lapping, underwater low-pass rumble | Royalty-free / CC0 |
| SFX — ice | Thin-ice creak, sharp crack, ice shatter, small splash | Royalty-free / CC0 |
| SFX — water | Bubbles (rising pitch as the chick sinks), muffled underwater impacts, surfacing gasp | Royalty-free / CC0 |
| SFX — birds | Chick peeps, distressed chirps, relieved chirps, hen cluck | Royalty-free / CC0 |
| Foley | Feather rustle, tiny feet on snow, weed stretch | Royalty-free / CC0 |
| Narration | Optional. Calm, unhurried storyteller voice | Generated with `generate_speech` |

## Emotional map

Audio does the feeling; the images do the story.

| Clip | Emotional beat | Score | Sound design |
| --- | --- | --- | --- |
| 1 | Peace, then shock | Bare piano, single sustained note | Wind, soft footsteps → creak, **crack**, splash, wind drops out |
| 2 | Fear, determination | Low strings enter, pulse quickens | Bubbles rising, muffled underwater, wingbeats through water |
| 3 | Despair, struggle | Strings tighten, then pull back | Weed coils creaking, frantic splashing, strained hen calls |
| 4 | Relief, then dread | Brief warm swell → thins to almost nothing | Freed splash, joyful chirps, then a fading heartbeat |
| 5 | Grief, then hope | Near-silence → solo piano returns → full warm resolve | Ripples, faint mist ambience, a single chick peep, then a gasp and bright chirps |

## Mix rules

- **Loudness:** −16 LUFS integrated for web delivery, true peak −1.5 dBTP.
- **Underwater:** everything below the surface gets a low-pass around 600 Hz plus a gentle reverb, crossfaded as the camera crosses the waterline so the transition is audible.
- **Silence is a tool.** Clip 5 beat A should be the quietest moment in the film — that is what makes the revival land.
- **No music over dialogue or narration.** Duck the score 6 dB under any voice.
- **Never let music resolve before the story does.** Hold the major resolution until the mother opens her eyes.

## Licensing — non-negotiable

Every audio file must be **public domain, CC0, or CC-BY with attribution recorded**, because this project is explicitly no-paid-software and may be published. For each file, log in `audio/SOURCES.md`:

```text
filename | source URL | licence | author | attribution text if CC-BY
```

Do not drop in a track of unknown origin. If a licence cannot be verified, do not use it.

## Fallback if downloads are unavailable

FFmpeg can synthesise a usable bed without any external assets:

- **Tone bed:** `sine`, `anoisesrc` (wind/hiss), filtered and slowly modulated
- **Water:** filtered pink noise with a low-pass sweep
- **SFX:** short shaped noise bursts for cracks, splashes, and pebbles
- **Music:** a small set of synthesised piano-like notes via `aevalsrc` with a decaying envelope

It is not a real score, but it is honest, licence-free, and better than silence. Where the sandbox has network access to a permitted host, prefer real CC0 assets and log them.

## Deliverables

| File | Purpose |
| --- | --- |
| `audio/SOURCES.md` | Provenance and licence log for every asset |
| `audio/bed.wav` | Final mixed audio bed, full duration |
| `audio/stems/` | Optional per-layer stems: `score`, `ambience`, `sfx`, `voice` |

The finished MP4 muxes `audio/bed.wav` with the video at export time.
