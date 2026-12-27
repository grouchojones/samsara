# pipeline/

Ported from `grouchojones/amphetamine` (`pipeline/`) as the work needs them. The porting order is in the root `README.md`; HANDOVER section 8 has the state of each original. Run everything from the repo root.

| Tool | What it does | Changed in the port |
|---|---|---|
| `design.py` | Candidate voices from a briefs file, one seeded request per brief and setting | Creates `takes/` if missing. Saves the manifest after every request, with the briefs file's hash. A briefs file can set `n`, the two guidance scales and `language`, and run each brief at several settings. Cost is counted per request. |
| `save_design.py` | Saves the chosen candidate as a private Fish voice | The id goes only to `casting/voices.local.json`. No id or wallet balance in the tracked record. `--role` is required. |
| `voices.py` | Voice names to ids, at send time | Added `remember()`, which refuses to replace a name. Handles ElevenLabs voices too; each service refuses the other's. |
| `generate_eleven.py` | Takes in an ElevenLabs voice (`eleven_v4` or `eleven_multilingual_v2`), from the same units files. Respellings in `direction/respell-eleven.json`. | New here, not a port |
| `fast_gauss.py` | The wide smoothing filter used by the Prelude wind, done by FFT: same numbers, about 45 times faster. Checks itself against scipy each time. | New here, not a port |
| `generate_ref.py` | Fish takes in a voice given as reference clips in the request; no voice model is made. Accepts clips from `box-eleven` and voice-design runs only. Needs `msgpack`. | New here, not a port |
| `pace.py` | Speaking rate with and without rests, pauses the text does not mark, and copies with the rests set to given lengths. Never time-stretches. | New here, not a port |
| `generate.py` | Takes of one or more units in one voice | Reads a units file only; the Ghost's script and its options are gone. Added `--respell`. Direction is optional. Token limit raised to 4096: the default cut slow takes off at about 47.5 s. |
| `transcribe.py` | Word check with Fish ASR | Nothing |
| `measure.py` | Level, timing, gaps and pitch | Pitch fixed: it locked on to sub-multiples of the true pitch. Range now 55 to 500 Hz. |
| `rise.py` | Does the line end up or down | Nothing |
| `join_cut.py` | Keeps spans of a take and crossfades the joins, for trimming a pause | Added `--lead`: silence at the start of listening copies |
| `level_match.py` | Copies of takes at one loudness, for comparing by ear. Gain only. | New here, not a port |
| `reel.py` | Blind listening reels from a design run: one a brief, shuffled, one loudness. The key is in the manifest only. | New here, not a port |
| `slug.py` | The intro slug: theme region, then Box over it, ducked 8 dB, then the theme back up. Gain and fades only. | New here, after Amphetamine's Ep 1 credits mix (done in ffmpeg there). Spec `docs/specs/intro-slug-v0.2.md` (in Ep 1 the title sits in the Prelude without music; slug.py is kept for the theme version) |

## A voice, from brief to audition

```
python pipeline/design.py casting/<name>-briefs.json --label <name>-design-a
python pipeline/save_design.py takes/<design run> <candidate> --title <name> --role "<Role>" --record casting/<name>.json
python pipeline/generate.py B1 B2 --units direction/<name>-beats.json --respell direction/respell.json --voice <name> --label <name>-audition-a --takes 3
python pipeline/transcribe.py takes/<audition run>
python pipeline/measure.py takes/<audition run>
python pipeline/rise.py "takes/<audition run>/*.wav"
```

The file formats are in the docstrings of `design.py` and `generate.py`. `design.py`, `generate.py` and `transcribe.py` are billed.
