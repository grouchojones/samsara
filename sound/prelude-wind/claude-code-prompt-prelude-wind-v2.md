# Prompt for Claude Code: Prelude wind v2

The director's verdict on the v2 sketch: "fantastic. such atmosphere." One note: the wind-only track has stutters and jumps. Paste the text below into Claude Code at the repo root.

---

Build the Prelude wind for Escape From Samsara from the v2 sketch, and smooth it.

Inputs:
- `sound/prelude-wind/prelude-wind-cue-sheet-v2.md`: the spec. N = time in Box's take. M = mix time = N + 14.0 s.
- `sound/prelude-wind/prelude_wind_v2.py`: the generator that made the sketch (numpy and scipy). Run it as `python3 prelude_wind_v2.py <narration.wav> <outdir>`.
- `takes/2026-12-12-box-sentence-beats/opening.wav`: Box's locked take. Do not edit, retime or process it.

**Task 1, first: smooth the wind.** The director hears stutters and jumps in the wind-only track. Find every loop seam, gain step and envelope kink in the wind stem, and fix each with long crossfades and slow envelopes. Measure before and after: short-term loudness at 100 ms resolution, and list every step larger than 1.5 dB within 200 ms. Likely causes, in the generator:
1. The duck follows Box's syllables. It runs off a 0.5 s one-pole on the rectified voice, so the wind pumps with her speech. Replace it with a voice-activity gate (hold about 1 s, attack 0.3 s, release 1.5 s), so the wind ducks once per line, not once per word.
2. The breath curve `A` and the keening gate are linear interpolations between keyframes, so every keyframe is a corner. Use smooth curves (cosine or monotone cubic) between keyframes, and slow the "Nothing moved" fall to about 1.5 s.
3. The surf swell is a sawtooth-like envelope with a corner at each 12.5 s cycle. Replace it with a smooth, slightly irregular swell.
4. The keening's on/off threshold `(A - 0.3) / 0.3` switches abruptly near the threshold. Soften it.
Change nothing else about the sound: same layers, same levels, same timings. Report what you found and what you changed.

**Task 2: put it in the pipeline.**
1. Read CLAUDE.md and the [TAKE]/[SFX] conventions in `docs/reference/amphetamine-v5-audio-script.md`. Convert the v2 cue sheet's [SFX] lines into that exact syntax for the Prelude section of the recording script. Keep Fish Audio's own bracket tags separate from ours.
2. Port the generator into `pipeline/` as a reusable `wind` module. Its parts are the air breath curve, the far surf, and the keening with its pitch as a parameter (provisional 1318.5 Hz, to be retuned to Adrian's theme). Read every cue time from the [SFX] markup. Keep the random seed fixed, so a rebuild is identical.
3. Check every line time against the take with silence detection (noise −40 dB, minimum 0.9 s). Report any line more than 0.1 s from the cue sheet, and use the measured value.

**Task 3: render** into a new `takes/<date>-prelude-wind-v2-smooth/` folder with a manifest, as the repo's rules require:
- `mix.wav`: stereo, 44.1 kHz, 24-bit, −16 LUFS ±0.5 integrated, true peak no higher than −1.0 dBFS. Linear gain and a true-peak limiter only. No dynamic loudnorm.
- `wind-stem.wav` and `voice-stem.wav` at the mix gain, so they sum to the mix.
- `mix.mp3` at 192 kbps.

Hold the v2 rules: no events (no sails, knocks, ice or breaking waves); the wind rises only in the gaps after lines, never on them; stillness after "Nothing moved"; no birds, insects or people.

Report a cue table (intended and measured mix times), the loudness and true peak, and the before-and-after step list. Commit nothing and push nothing until the director has listened and said so.
