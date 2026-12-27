# script/

Public, except `source/`. Everything in the repo is public now except sounds (Groucho, 2026-12-27).

- `episodes/`: the recording scripts, one per episode, in the Amphetamine format: `[TAKE]` blocks, `[SFX: ...]` cues, character name headers, italic delivery notes. These are what is performed. Re-read the current one before each section.
- `auditions/`: the lines and directions sent to the voice services.
- `cc-*.md`: the prompts Claude Code worked from.
- `source/`: the novel master (Escape From Samsara v2.11). Never edited. Local only until Groucho says otherwise.

Never put a voice id or a key in this folder. Write a voice as `<fish-voice:NAME>` or `<elevenlabs-voice:NAME>` (the tools' own files use `<eleven-voice:NAME>`); the real ids live in `casting/voices.local.json`, which is gitignored. The format reference is `docs/reference/amphetamine-v5-audio-script.md`.
