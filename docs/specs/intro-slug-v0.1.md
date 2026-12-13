# Intro slug, v0.1

The title, announced over the theme, as Amphetamine did its credits.

```
[Adrian's music]
Escape From Samsara. Book One of The Spiral Tribe. By Groucho Jones.
```

## Decided (Groucho, 2026-12-13)

- **Box speaks it.** This replaces the sound bible's proposal (9, "Who says the title": Groucho, in the Frame position). No Amphetamine voice is used.
- **The music is a stand-in.** It is Amphetamine's theme, "Gas Stop, Prom Night" (Liminal Distance), until Adrian North picks Samsara's track. Then swap the file in `music/` and re-render. The region times below belong to the old track and must be chosen again for the new one.
- **Try both regions** of the stand-in: CURTAIN and BED. The director picks one by ear.

## Where it comes from

Amphetamine, Episode 1, locked 2026-12-11 (`amphetamine/takes/2026-12-11-ep1-master-theme-d`, spec `amphetamine/specs/theme_music_spec.md`, Placement 3). There, the theme came in softly, and the credits were spoken over it, with the theme 8 dB down. After the last line the theme rose back up and played out. The director's words on it were: "love it - perfect".

| Move | Amphetamine | Samsara slug (defaults in `pipeline/slug.py`) |
|---|---|---|
| Music enters | CURTAIN, 4.5 s S-curve (esin) fade-in | The same, for both regions |
| Voice enters | 3.5 s after the music | 3.5 s |
| Music dips | 8 dB, over 3.0–4.0 s | The same |
| Voice | The Woman, relaxed, lines 1 s apart | Box, one take of the three phrases, her own rests |
| Music back up | 2 s rise, starting 0.3 s after the last word | The same |
| Out | CURTAIN plays to its composed end. Nothing follows it. | CURTAIN: the same. BED: a 10 s quarter-sine fade that ends at source 0:31.3, the bed's natural breath (Amphetamine's BED rule). |
| Processing | Gain only. No limiting or compression on the voice. | The same |

Theme regions, in source time: CURTAIN 4:40.0 to the end (5:26.64), and BED 0:02.0 to 0:31.3 (never heard past 0:31.3).

## Making it

1. Fetch the Fish Audio docs (the session rule).
2. Generate Box's takes. The direction is her locked "softer" recipe (`casting/box-locked.json`, prelude_opening), with the narration turned into a title read: unhurried, each phrase given its own space.

   ```
   python pipeline/generate.py S1 --units direction/slug-beats.json --respell direction/respell.json --voice box --label slug-box-a --takes 4 --speed 1.0
   python pipeline/transcribe.py takes/<run>
   ```

   Speed 1.0, not her 1.18: a title wants room. This is an engineer's choice, so the director can veto it.
3. Check every take for words and s sounds, as with every Box take. "Samsara" and "Spiral" carry the s.
4. Mix both regions from the chosen take:

   ```
   python pipeline/slug.py --voice takes/<run>/S1-t0N.wav --label slug-mix-a
   ```

   This writes `slug-curtain.wav` and `slug-bed.wav`, each with 1 s of lead silence, at -16 LUFS and at or under -1 dBTP, plus a manifest. The manifest records the voice-over-music margin while she speaks.

## For the director's ear

- **CURTAIN** is the crescendo. It runs about 47 s, because it plays to the track's end. Under the voice the margin is smaller (a stand-in test measured 5 LU), because this region is loud.
- **BED** is the track's opening plateau. It runs about 30 s and leaves more room for the voice (the same test measured 10 LU).
- Neither length is right for an intro until the director says where the episode comes in. The bible's format (9) puts the book title before the chapter from Ep 2 on, and after the Prelude in Ep 1.

## Open

- Where the slug sits in each episode, and whether the chapter starts under the music's tail or after it.
- The bible's rule (9): "No wind in the frame". The title sits on silence or the theme. The slug follows it.
- Adrian's track: new region times, and a new ear check.
