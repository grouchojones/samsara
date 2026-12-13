# Intro slug, v0.2

The title, spoken by Box. In the Prelude episode it sits inside the Prelude, on the wind and the sea. There is no music.

```
Escape From Samsara. Book One of The Spiral Tribe. By Groucho Jones.
```

v0.2 replaces v0.1 (2026-12-13), which put the title over the theme as a stand-alone piece, after Amphetamine's Episode 1 credits. The director moved it into the Prelude and kept the music for the end.

## Decided (Groucho, 2026-12-13)

- **Box speaks it.** This replaces the sound bible's proposal (9, "Who says the title": Groucho, in the Frame position). No Amphetamine voice is used.
- **Where it sits in the Prelude episode:** inside the Prelude, "after the opening take. before the next vocal take".
- **The bed is the Prelude's own:** "the wind and sea is a continuation". The approved wind and sea run on under the title, unchanged (`sound/prelude-wind/prelude_wind_sea.py`).
- **The pause before the title is 7 s**, with wind rising in it: "i want the ear to linger on the wind and the sea" / "can we have some wind in the gap?". The wind comes back from the stillness of "Nothing moved" within 2 s of "They were wild machines" and holds until the title, where it dips under Box as everywhere in the Prelude.
- **The pace matches the Prelude.** Speed 1.0 left "a jump in tempo from the text to the title"; 1.18 was close; the chosen take is at 1.24 ("just a touch faster - subtly faster").
- **No music under the title.** The Prelude episode has no music from the cold open until the end: "no music now to the end, then we will record an amphetamine-style voiceover the blurb." The end has its own spec, `docs/specs/end-music-v0.1.md`.

## The locked take

| | |
|---|---|
| Take | `takes/2026-12-13-slug-box-d/S1-t02.wav`, no edit ("i'll keep opening-then-d-S1-t02") |
| In place | `takes/2026-12-13-slug-in-prelude-d/opening-then-d-S1-t02.wav` (listening mix, 1 s lead, not the master) |
| Recipe | `direction/slug-beats.json` S1: Box's locked "softer" direction turned into a title read; drama-3; speed 1.24 |
| Record | `casting/box-locked.json`, intro_slug |

Making it again:

```
python pipeline/generate.py S1 --units direction/slug-beats.json --respell direction/respell.json --voice box --label <label> --takes 4 --speed 1.24
python pipeline/transcribe.py takes/<run>
```

Check every take for the words and the s sounds. "Samsara" and "Spiral" carry the s. Judge the dullest s, not the average. No time-stretching: it makes her sound robotic.

## The mix in the Prelude episode

| Move | Value |
|---|---|
| Pause after "They were wild machines." | 7 s |
| Wind in the pause | gust keys at 2.0 s (0.5) and at the pause's end minus 1.0 s (0.6), after the stillness. `prelude_wind_moan.build(after=...)`; the default leaves the approved Prelude unchanged |
| Sea | as in the Prelude: swell +8 dB, wash 4 dB under it, both dip 3 dB under Box |
| Wind under Box | dips 5 dB, as in the Prelude |
| Voice | gain only, no processing |

## Not used in the Prelude: the theme version

v0.1's design stays available for a later episode or the end of this one: the theme comes in on a 4.5 s S-curve, Box starts 3.5 s later with the music dipped 8 dB, and the music rises back over 2 s after her last word. That is `pipeline/slug.py`, with two regions of the stand-in theme (Amphetamine's "Gas Stop, Prom Night"): CURTAIN, 4:40.0 to the end, and BED, 0:02.0 to 0:31.3. The region times belong to the stand-in and must be chosen again for Adrian's track.

## Open

- Where the title sits in later episodes, and whether the bible's "no wind in the frame" still holds there. In the Prelude episode the title is inside the Prelude, not in the frame. (The Prelude is its own unnumbered episode since 2026-12-13.)
- The end of the Prelude episode, with the theme: `docs/specs/end-music-v0.1.md`.
