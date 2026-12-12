# Prompt for Claude Code: Prelude wind, first mix

**Superseded by v2.** Kept for the record. Groucho: v1 was "far too strong and obvious".

Download these four files from the project into one folder in the repo, for example `sfx/prelude-wind/`:
`prelude-wind-cue-sheet-v1.md`, `prelude_wind_v1.py`, `prelude-wind-sketch-v1.wav`, and Box's take `opening.wav`. Then paste the text below into Claude Code at the repo root.

---

Build the first mix of the wind for the Prelude opening of Escape From Samsara.

Inputs in `sfx/prelude-wind/`:
- `prelude-wind-cue-sheet-v1.md`: the cue sheet. It is the spec. Times are given as N (time in Box's take) and M (mix time = N + 14.0 s).
- `opening.wav`: Box's locked narration take, mono, 44.1 kHz, 68.4 s. Do not edit, retime or process it.
- `prelude_wind_v1.py`: a working procedural generator (numpy + scipy) that already builds the cue. Run it as `python3 prelude_wind_v1.py opening.wav OUTDIR`.
- `prelude-wind-sketch-v1.wav`: the sketch it produced, for comparison.

Do this:
1. Read CLAUDE.md and the repo's existing [TAKE]/[SFX] markup conventions. Convert the cue sheet's [SFX] lines to the repo's exact syntax, and add them to the Prelude recording script. Keep Fish Audio's own bracket tags separate from our markup.
2. Port the generator into the repo's assembly pipeline as a reusable module: `wind` with a gust curve, the vowel band, the Freezer layer, the bight surf, pack ice, sand, and the Walkers' knocks, sails and tube song. Every cue time must be read from the [SFX] markup, not hard-coded. Keep the random seed fixed, so a rebuild is identical.
3. Check every line time against `opening.wav` with silence detection (ffmpeg silencedetect, noise −40 dB, minimum 0.9 s). Report any line whose start differs from the cue sheet by more than 0.1 s, and use the measured value.
4. Render to `build/prelude-wind/`:
   - `mix.wav`: stereo, 44.1 kHz, 24-bit. Integrated loudness −16 LUFS ±0.5, true peak no higher than −1.0 dBFS. Use linear gain plus a true-peak limiter. Do not use dynamic loudnorm: it flattens the lull.
   - `wind-stem.wav` and `voice-stem.wav`, at the same gain as the mix, so they sum to the mix.
   - `mix.mp3` at 192 kbps for listening.
5. Hold these rules. They come from the sound bible.
   - The wind never rises on a line. It rises only in the gaps after lines. It is ducked about 5 dB under Box, with a 0.4 s release.
   - No birds, gulls, insects or people, anywhere.
   - No sewing-machine sound. "Spindles and bobbins" is a simile.
   - The lull after "Nothing moved" must reach real stillness: only surf and the faintest air.
   - If any layer loops audibly within three repeats, regenerate it longer. A looped wind is a prop, not a character.
6. When you are done, print a table of each cue with its intended and measured mix time, plus the loudness and true peak of `mix.wav`. Change nothing else in the repo. Do not commit or push until I have listened and said yes.

---

When Groucho has a field recording of his own coast's wind (no gulls, no people, at least 3 minutes), add this line to the prompt:
"Replace the synthetic wind body layer with `field/wind-coast.wav`, shaped by the same gust curve, and keep the vowel band, Freezer moan, tube song and ice as they are."
