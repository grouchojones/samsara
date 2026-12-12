# Prelude wind cue sheet v2: the Skåligo bight

Replaces v1. Groucho's verdict on v1: "far too strong and obvious. Not haunting. A soft keening. A beach."

Timing reference: Box's locked take, `takes/2026-12-12-box-sentence-beats/opening.wav`. N = time in Box's file. M = mix time = N + 14.0 s.

Sketch: `prelude-wind-sketch-v2.mp3` (mix), `prelude-wind-only-v2.mp3` (bed alone). Generator: `prelude_wind_v2.py`.

## What changed from v1

- Cut: the wave sweep along the bight, the ice knocks and their echoes, the sail snaps, the Walkers' knocks and their run, the tube song, the sand, the Freezer moan and the vowel band.
- Kept: the wind alone first, a soft lift after "The wind caught their sails", the stillness at "Nothing moved", the wind's return at the end.
- The bed now sits about 16 dB under Box (v1 was about 9 dB under). In the pre-roll it is about 12 dB below Box's level.

## Layers

| Layer | What it is |
|---|---|
| Air | Soft, wide, low-mid wind. One slow breath curve across the whole cue. No gust events. |
| Surf | Far off and low. A slow wash on a 12.5 s swell, with no break, because the pack ice damps the sea. |
| Keening | One faint, high, airy band (narrow-band noise, not a pure tone) near 1.32 kHz, with a slightly detuned twin for slow beating. It rises only when the air rises. Felt more than heard. Its pitch is provisional and should be retuned to the theme's tonic once Adrian's track is chosen. |

## Cue sheet

```
[SFX: BEACH-OPEN | M 0.0–14.0 | wind alone]
  surf fades in over 4 s. The air breathes in to M 7 and out to M 10, then a smaller breath to M 12.5.
  The keening surfaces only at the top of the first breath.

[TAKE: BOX L01–L08 | N 1.16–46.38]
[SFX: BEACH | under the voice | air ducked 6 dB under Box, surf 3 dB. No events.]

[TAKE: BOX L09 | N 47.59–49.37 | "The wind caught their sails."]
[SFX: AIR-LIFT | M 63.4–69.5 | N 49.4–55.5 | a slow, soft rise in the gap after the line, held through "One by one... ran". The keening comes up a little with it.]

[TAKE: BOX L11 | N 55.72–61.40 | "Nothing moved ..."]
[SFX: STILL | M 70.7–71.3 | N 56.7–57.3 | in Box's pause after "Nothing moved", the air and the keening fall away]
[SFX: STILL | M 71.3–82.1 | only the far surf]

[TAKE: BOX L12–L13 | N 62.88–67.99 | "This was a wild place; they were wild machines."]
[SFX: AIR-RETURN | from M 83.5 | N 69.5 | the air returns, slowly]
```

## Sketch master

−16.0 LUFS integrated, true peak −1.6 dBFS.

## Listen for

1. Is the keening there at all on your speakers? It should be barely there. If you can't find it even on headphones, it's too low.
2. Does the air sound like a beach, or like hiss? If it's hiss, the body layer needs your field recording (v3).
3. Does "Nothing moved" fall into stillness?
