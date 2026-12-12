# Prelude wind cue sheet v1: the Skåligo bight

**Superseded by v2.** Kept for the record. Groucho: v1 was "far too strong and obvious".

Timing reference: Box's locked opening take, `takes/2026-12-12-box-sentence-beats/opening.wav` (68.4 s, paragraphs 1 to 3 of the Prelude). Line times come from silence detection, matched to sentence lengths. Check them by ear once.

Sketch built from this sheet: `prelude-wind-sketch-v1.mp3` (mix) and `prelude-wind-only-v1.mp3` (wind stem). Generator: `prelude_wind_v1.py`.

## Intent

The wind opens the series alone, played like an instrument: slow, sensual, in phrases. The listener can almost echolocate the beach before a word is spoken. It is a wild place on an alien world. No birds, no people, no insects. The sea is milky and full of pack ice, so the surf is muffled and there is no crash. The wind comes from the Freezer, which is to the left, and the gusts travel left to right. The Walkers run downwind, to the right.

Rules from the sound bible: the wind never swells on a line, only after one. Similes stay words: no sewing-machine sound on "spindles and bobbins". Each event happens after the line that names it, so the words lead and the world answers.

## Sourcing route

**Decided for v1: synthesis.** The wind is generated in code from filtered noise, shaped by a hand-written gust curve keyed to the lines.
- It can be timed to a tenth of a second against Box's take.
- It is reproducible. The same wind character can return in Zz and in the Ch 13 keening, built from the same generator.
- It carries no library licence and no Earth signature. Library wind brings gulls, traffic and English beaches with it.
- Generative SFX (ElevenLabs or similar) was rejected for the wind itself: each generation differs, it cannot be phrased to the lines, and the season's wind must stay one character. It remains an option for single props, such as a sail snap, if the synthetic one sounds fake.

**v2: add a real body.** Groucho records wind and muffled surf on his own coast, with no gulls or people in the take. That recording replaces the synthetic broadband layer. The synthetic layers that make it alien stay: the vowel band, the Freezer moan, the tube song and the ice.

## Layers

| Layer | What it is | Where it sits |
|---|---|---|
| Wind body | Noise in four bands. More highs as the gust rises. | Wide. The right channel lags 0.35 s, so gusts travel left to right. |
| The instrument | A breathy, vowel-like band (about 260 to 780 Hz) whose centre rises and falls with each gust. Not a whistle and not a moan. | Wide, under the body. |
| Freezer moan | 45 to 180 Hz. Faint from the start, full from "down from the Freezer". | Left-weighted. |
| The bight | Each muffled wave breaks along a curved shore. The break travels across the stereo field. The ends of the curve are farther away: darker, quieter, later. Foam draws back over the sand close in front. | Six points across the field, plus a near centre wash. |
| Pack ice | Glassy knocks, far off, with a late echo off the ice edge. | Far. Echo on the opposite side. |
| Sand | Grains whose density follows the gust. | Near, at the feet. Full from "patterns in the sand". |
| Walkers | Hollow tube knocks at the joints. Sail snaps and flutter. The tubes sing faintly in the wind (D and A, odd partials) while the Walkers stand in it. | Left of centre. They sweep right and away when they run. |

## Cue sheet

Times: **N** = time in Box's file. **M** = mix time = N + 14.0 s (pre-roll).

```
[SFX: WIND-OPEN | M 0.0–14.0 | cold open, no voice]
  M 0.0   silence. The bight fades in first: one muffled wave breaks along the curve, left to right.
  M 2.5   first phrase: a slow inhale. The gust rises to its peak at M 6.5; the vowel band rises with it.
  M 7.6   slow exhale to M 9.8.
  M 8.6   pack ice knock, far right; its echo returns from the left 0.38 s later.
  M 10.6  second, smaller phrase. Peak M 11.8.
  M 13.0  settles to a low, steady breath. Box enters at M 15.2.

[TAKE: BOX L01 | N 1.16–9.06 | "In the shadows of Jura on Fluxor ... the girl unpacked her machines."]
[SFX: WIND | under L01 | low, steady, ducked 5 dB under the voice]
[SFX: WALKERS-UNPACK | M 23.3 | N 9.3 | five quick tube knocks, close, left of centre: the machines coming out]
  small lift in the gap, M 23.8

[TAKE: BOX L02 | N 10.56–11.70 | "It was a brisk day."]
[SFX: WIND-GUST | M 26.2 | N 12.2 | a brisk gust in the gap, gone by M 26.8]

[TAKE: BOX L03 | N 12.74–15.74 | "Clouds chased each other over a milky horizon."]
  no event. Clouds make no sound.
[SFX: ICE | M 30.2 | N 16.2 | far left knock, echo right]

[TAKE: BOX L04 | N 17.09–20.09 | "A stiff wind was blowing down from the Freezer."]
[SFX: FREEZER | from M 33.4 | N 19.4 | the low moan comes up under the last words and stays for the rest of the cue]
[SFX: WIND-GUST | M 34.8 | N 20.8 | a colder gust from the left, in the gap. Not on the line.]

[TAKE: BOX L05 | N 21.60–28.17 | "Her machines were called strandbeests ... her Walkers."]
[SFX: TUBE-SONG | in from M 42.0 | N 28.0 | the Walkers' tubes begin to sing faintly in the gusts]

[TAKE: BOX L06 | N 29.33–34.36 | "Their legs rose and fell like spindles and bobbins in sewing machines."]
[SFX: WALKER-LEGS | from M 43.5 | N 29.5 | slow, uneven joint knocks, two or three legs at a time, every 0.6–1.1 s. No sewing machine.]
  paragraph breath in the gap, gust M 49.3

[TAKE: BOX L07 | N 36.23–41.18 | "Below the tumbling sky ..."]
[TAKE: BOX L08 | N 42.50–46.38 | "Their jointed limbs traced geometric patterns in the sand."]
[SFX: SAND | up from M 57.5 | N 43.5 | grains blown across the sand, close]

[TAKE: BOX L09 | N 47.59–49.37 | "The wind caught their sails."]
[SFX: WIND-GUST + SAIL-1 | M 63.55 | N 49.55 | the season's first big gust, peak M 63.6. First sail snaps, left.]

[TAKE: BOX L10 | N 50.30–53.80 | "One by one, they picked up their skirts and ran."]
[SFX: SAIL-2 | M 64.65 | N 50.65 | centre]
[SFX: SAIL-3 | M 65.35 | N 51.35 | right]
[SFX: WALKER-RUN | M 65.4–71.0 | N 51.4–57.0 | the legs quicken to 3–4 Hz. The Walkers sweep right and recede: darker, quieter. The tubes sing at their highest.]

[TAKE: BOX L11 | N 55.72–61.40 | "Nothing moved but the girl and her inventions, the clouds and the sea."]
[SFX: LULL | M 70.7–71.2 | N 56.7–57.2 | in Box's pause after "Nothing moved", the gust collapses. The tube song stops. The Walkers are gone.]
[SFX: STILL | M 71.2–82.0 | only the bight and the faintest air. The sea is the loudest thing on the beach.]

[TAKE: BOX L12 | N 62.88–64.93 | "This was a wild place;"]
[SFX: ICE | M 79.25 | N 65.25 | one far knock in the gap, echo]
[TAKE: BOX L13 | N 65.90–67.99 | "they were wild machines."]

[SFX: WIND-RETURN | M 82.5 onward | N 68.5 | the wind comes back, slowly, and takes up its breath again. Hands over to the rest of the Prelude.]
```

## Mix guide (sketch values; Tom sets the real ones)

- Box centre, dry, as recorded.
- Wind ducked 5 dB while Box speaks, 0.4 s release. Wind and voice never compete.
- The wind is about 3 dB stronger in the pre-roll than under the voice. It is the soloist until Box enters.
- The lull is about 16 dB below the run's peak.
- Sketch master: −16.0 LUFS integrated, true peak −0.9 dBFS. Tom should take the true peak to −1 dBFS or lower.

## Listening checklist for Groucho

1. Does the pre-roll feel like an instrument, slow and sensual, or like weather noise?
2. Can you place the shore and the curve of the bight?
3. Does the vowel band read as wind, or does it sound like a voice moaning? If it moans, lower it. That is the failure the bible names.
4. Do the sails land just after "The wind caught their sails" and on "One by one"?
5. Does "Nothing moved" fall into a real stillness?
6. Is anything Earthly about it? Gulls should never be there.
