# script/

Public, except `source/`. Everything in the repo is public now except sounds (Groucho, 2026-12-27).

- `episodes/`: the scripts, one per episode. Current: `prelude-script-v1.md`, `ch1-script-v5.md`. In progress: `ch3-script-v1.md` (the opening is locked). Both are the text as performed, and both are to be published as a finished script when the season is done (Groucho, 2026-12-29). Claude Code keeps them up to date: after each lock the script is brought into line with the audio and checked with `pipeline/check_script.py`. `ch1-script-v3.md` (the earlier recording script) and `ch1-script-v4.md` (as published on 29 December) are kept for the record. They are in the Amphetamine format: `[TAKE]` blocks, `[SFX: ...]` cues, character name headers, italic delivery notes. These are what is performed. Re-read the current one before each section.
- `work/`: markups from the producer thread, for the director to approve change by change. Also `ch3-running.srt`: the chapter so far, as performed and timed, for the producer. Claude Code refreshes it after each lock with `pipeline/running_srt.py`.
- `auditions/`: the lines and directions sent to the voice services.
- `cc-*.md`: the prompts Claude Code worked from.
- `source/`: the novel master (Escape From Samsara v2.11). Never edited. Local only until Groucho says otherwise.

Never put a voice id or a key in this folder. Write a voice as `<fish-voice:NAME>` or `<elevenlabs-voice:NAME>` (the tools' own files use `<eleven-voice:NAME>`); the real ids live in `casting/voices.local.json`, which is gitignored. The format reference is `docs/reference/amphetamine-v5-audio-script.md`.
