# Escape From Samsara: the audio serial

An audio serial of Groucho Jones's novel *Escape From Samsara*, Book One of The Spiral Tribe. Enhanced narration: Ophelia Box narrates, a cast voices the dialogue, Fish Audio voices, original music by Adrian North, mix by Tom McCreery. Production method from *Amphetamine — A Ghost Story* (2026).

Series bible (shared, always current): https://claude.ai/artifact/C2vfDCBAAzhisNKK3VepGU

## Map

| Path | What it holds | In git |
|---|---|---|
| `CLAUDE.md` | Rules for the engineer (Claude Code) | Yes |
| `HANDOVER.md` | How we make audio drama, from the Amphetamine production. Unchanged. | Yes |
| `docs/decisions.md` | Dated decision log | Yes |
| `docs/voice-registry.md` | The standing company of voices | Yes |
| `docs/specs/` | Narrator voice spec v0.6, episode map v0.2, sound bible v0.3; Ch 1 casting spec v0.1 and sound spec v0.1 | Yes |
| `docs/scripts/` | Short texts cleared for publication: trailer v1 | Yes |
| `docs/founding-kit.md` | The project's founding kit and standing editorial rules | Yes |
| `docs/reference/` | Amphetamine v5 audio script, the format reference | Yes |
| `script/` | The recording scripts, audition lines and prompts. The novel master (`source/`) is local only. | Yes, except `source/` |
| `direction/` | Briefs, cue lists, `tag-map.md` | Yes |
| `casting/` | Character files and locked takes. Voice ids in `voices.local.json`, local only. | Partly |
| `pipeline/` | Python and ffmpeg tools | Yes |
| `takes/<date>-<label>/` | All generated audio, each run with a `manifest.json` | No. Back it up separately. |

Secrets: the API keys go in `.env` as `FISH_API_KEY` and `ELEVENLABS_API_KEY`. Neither the keys nor voice ids are ever committed.

## Setup

Python 3.13 and ffmpeg. In a virtual environment (`python -m venv .venv`, then `.venv\Scripts\activate`): `pip install -r requirements.txt`.

## Porting the pipeline

The tools are in `grouchojones/amphetamine`, `pipeline/`. Port them in the order the work needs them, and test each one here before relying on it (HANDOVER section 8).

1. **Box's voice design.** `design.py`, `save_design.py`, `voices.py`, `transcribe.py`, `measure.py`. **Ported 2026-12-12**, with `rise.py`; changes are listed in `pipeline/README.md`.
2. **Recording narration.** `generate.py`. **Ported 2026-12-12** for auditions. It reads a units file, not a script.
3. **Recording the cast.** `dialogue.py` (always pass `--script`), `who.py`. `who_voice.py` must be retrained on solo audio of the new cast.
4. **The trailer clone.** `clone.py`. Change the hard-coded speaker credit before use.
5. **Mixing.** Write one general scene mixer with cast, positions and room in a config file. Use `scene2a.py` for ideas only. Then `join_cut.py`, `splice_exchange.py`, `append.py`, and the synthesised sounds (`sfx.py`, `wind.py` and the rest) as a library.
6. **Episodes.** `episode.py` (title, artist, filename and source are hard-coded) and `ep_transcript.py`. Reset the project folder name in `archive_sessions.py` and reinstall its pre-push hook.

Read but don't copy: `stitch.py`, `stitch_doof.py`, `bed.py`, `intro_bed.py`, `build_s2b.py`, `promo.py`, `acks.py`. They are built around *Amphetamine*.

## Rights

The author has chosen to publish the project documents, including the short passages of the novel quoted in the specs as test beats. The novel itself and the recording scripts stay local until they are ready. They will be published here later. Settle rights for music, voices and source recordings before release (HANDOVER section 7).
