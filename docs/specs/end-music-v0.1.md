# Episode end: trailer, credits and the theme, v0.1

How the theme is placed under the end of the Prelude episode, from the Prelude's last line to the end of the file. The model is Amphetamine's Episode 1, which was locked 2026-12-11 (`amphetamine/specs/theme_music_spec.md`, Placement 3). In it the credits were spoken over the theme, which sat 8 dB down, and the theme then rose and played to its composed end.

Status: draft. The ending is decided: option A, back-timed to the composed end (director, 2026-12-13). The Prelude is now its own episode; this is its end.

## The sequence (director's script, 2026-12-13)

| # | What | Notes |
|---|---|---|
| 7 | Box, "There were many paths…" | Story position. No music. |
| — | One full beat of silence | |
| 8 | Box, "Splendour." | Its own take. |
| — | One full beat of silence | |
| 9 | Box, the Prelude's last line ("…how much it would cost her to go there.") | Flat. A music no-go zone (bible 7.3): nothing under it. |
| — | Wind swells and holds. The theme comes up full. | The handover from the tale to the frame. |
| 10 | Box, the trailer, `docs/scripts/trailer-v1.md` | "Plainer. Over the music. Out of the tale." |
| 11 | Box, the credits (below) | Over the music. |
| — | The theme, to its end | See "The ending". |

Credits text, take 11 (director, 2026-12-13):

> Escape From Samsara. A Thousand Worlds novel, by Groucho Jones. Original music by Liminal Distance. Mixed by Vic20. Synthetic voices by Fish Audio. Voice orchestration by Claude Code. Built in Python.

Send "Vic20" as "Vic Twenty". Amphetamine learned that one.

## Decided

- **Box reads the trailer and the credits** (director, 2026-12-13). The trailer file was written for Groucho's voice; the casting changed and the text did not.
- **She talks over the music, as in Amphetamine**: the theme dips while she speaks and comes back up after.
- **The music is a stand-in** until Adrian picks a track: Amphetamine's theme, `music/Gas Stop, Prom Night [2316851213].wav`. Every time below in source time belongs to that file. When Adrian's track arrives, redo the timing with the same method.

## The moves

Taken from Amphetamine, then adapted. The times are measured from the end of take 9.

1. **Wind.** It swells over about 2 s after the last word of take 9 and holds for a real beat, not a breath. **[DECIDED, Groucho 2026-12-13]** The hold is a minimum; the theme comes up only after it, and nothing goes under take 9. Its length: **[PROPOSED]** at least 3 s of held wind before the theme begins. The bible's rule (9) is "no wind in the frame": the wind is in the story. So the theme comes in under the held wind, and the wind fades out as the theme reaches full. It must be gone before Box's first trailer word.
2. **Theme, up full.** It enters on a phrase start, with an S-curve rise (Amphetamine: 4.5 s esin for the curtain, 1.5 s quarter-sine for the bed statement). It plays alone at full level for one musical phrase, about 6 to 10 s, ending on a natural breath. Pick the phrase by onset measurement, then the director checks it by ear.
3. **Dip.** The theme falls 8 dB over 1 s, finishing as Box starts. Amphetamine used 8 dB under its credits.
4. **Trailer.** Box over the dipped theme. The dip is a static gain: no riding to the words (bible 7.4: no swells to underline a line). Report the voice-over-music margin sentence by sentence. The stand-in's level moves by about 6 dB across its length (-17 to -11 LUFS short-term), so the margin will move too. Change it only on a note.
5. **Between trailer and credits.** A beat, about 2 s. The theme stays dipped. **[PROPOSED]** An alternative to try only if asked: a short lift of a few dB in the gap, back down for the credits.
6. **Credits.** Lines 1 s apart, cut from one take, as in Amphetamine (`amphetamine/takes/2026-12-11-ep1-credits-mix`).
7. **After "Built in Python."** The theme rises 2 s back to full, starting 0.3 s after the last word (Amphetamine: 2 s). Then it ends; see "The ending".

Gain and fades only. No limiting or compression on the voice. Box stays close and dry. Masters at -16 LUFS integrated, at or under -1 dBTP, 44.1 kHz 16-bit.

## The ending (decided: A)

Rough lengths at Box's locked pace (1.85 words/s in the opening take, 2026-12-13):

| Part | Words | Estimate with rests |
|---|---|---|
| Trailer | 129 | 75–85 s |
| Credits | 31 | about 22 s with 1 s gaps |
| Theme alone before the trailer | — | 6–10 s |
| **Music under the frame, up to the last credit** | | **about 105–120 s** |

The stand-in's ending: its crescendo peaks at about 5:07, and it dies away from 5:12 to its composed end at 5:26.64. In Amphetamine the rise after the credits started at source 5:05.5.

The options:

- **A. Back-time to the composed end.** **[DECIDED, Groucho 2026-12-13: "A"]** Fix the end first. The rise after "Built in Python." lands where Amphetamine's did (source ≈5:05.5), and the track plays to its last sample. Nothing follows it, and no fade is added. Then count back through the measured voice lengths to find where the music enters, then move to the nearest phrase start. With the estimates above that is about source 3:05–3:20. Absorb a mismatch in the solo phrase (step 2) and the gap (step 5), never by stretching the music. Why: it ends where the composer ended it, which is how Amphetamine worked and what the bible's closing fragment asks for (7.2: the theme's final phrase closes every episode). The last ~20 s after the credits are that fragment, bare.
Rejected alternatives, kept for the record:

- **B. Fade after the credits.** Start the music wherever it sounds best, then fade it 6–10 s after the last word. This is simpler and the entry point is free. But the ending isn't composed, and it breaks Amphetamine's "no added fade on the tail".
- **C. End on the last word.** Time it so "Built in Python." lands on the track's final chord, with no tail. This is the tightest ending. It is hard to hit with generated takes, and it leaves the closing fragment no room to play bare.
- **D. A short tail.** As A, but enter at a later section, so only the last ~10 s play after the credits. Less music after the credits, but the entry point moves later into the loud passage (4:15–4:50, -11 LUFS), which is harder to talk over.

## Tensions with the sound bible (raised once, the director decides)

- **7.2 said**, for Ep 1: "Hold the wind for a breath. Then the book title on silence." Resolved 2026-12-13: the script wins; bible 7.2 now has the held wind (a real beat, at least 3 s) and then the theme.
- **7.4 (proposed)** says not to pre-empt the full playing in Ep 13 (Ep 10 before the 2026-12-13 renumbering). Option A plays the stand-in's last ~2 minutes under the frame. That is fine for a stand-in. With Adrian's track, choose the frame's section so that only the final phrase is the one the episodes share.
- **9** says the title and trailer never sit on wind. Step 1 is written to keep to that.

## Making it (for the Samsara agent)

1. Fetch the Fish Audio docs.
2. Generate takes 10 and 11 in Box's voice, using her locked "softer" recipe (`casting/box-locked.json`) with the director's line, "plainer, out of the tale". It is a step out of the dream, not a new voice. The trailer is one unit per paragraph. The credits are one unit. Respell Zz as "Zee" and Vic20 as "Vic Twenty". Check the words and the s sounds on every take.
3. Measure the chosen takes, then compute the music entry by back-timing (option A): the rise after the last credit starts at source 5:05.5, then count back through the credits, the gap, the trailer and the solo phrase, then move to the nearest phrase start.
4. Build it as a scripted mix with a manifest in `takes/<date>-<label>/`, like `pipeline/slug.py`: the whole end at full length, plus a short preview of each join (take 9 into the wind and theme, the theme into the trailer, the last credit into the tail).
5. Add an A/B preview of the wind-to-theme join **[DECIDED, Groucho 2026-12-13]**: two 20-second clips, from the end of take 9 to Box's first trailer line. A: the wind is fully out before "Escape From Samsara". B: the wind thins out under her first line. The director chooses by ear. (B lets wind touch the frame for a moment; the director decides whether that keeps to bible 9.)
6. Verify loudness and true peak, check that no theme is under take 9, that the wind is gone before take 10, and that the final second is at or below -60 dBFS without gating the composer's tail.
7. Tom gets the stems and this cue sheet. The placement is his to refine (bible 7).
