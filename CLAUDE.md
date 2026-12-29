# Escape From Samsara: audio production

An audio serial of Groucho Jones's novel *Escape From Samsara* (Book One of The Spiral Tribe), in enhanced narration: Ophelia Box narrates the prose close and dry, a cast voices the dialogue, and a full sound design sits under both. Voices are Fish Audio. Season One is about ten episodes.
Read HANDOVER.md before starting. It is how we work.

## Roles
- The user is the director: text, casting, notes, take selection. Their decisions are final.
- You are the engineer: directions, generation, mixing, records. You can't hear; report measurements, not opinions of the sound.
- Disagree once, with a reason, then do what they decide. Name your own additions so they can be vetoed.
- Creative work (editorial, scripts, specs) happens in a separate thread with the producer. This repo receives its outputs. Don't rewrite a spec here; raise it with the director. The episode scripts are kept here: after each lock, bring `script/episodes/` into line with what was performed. They will be published at the end of the season. Don't invent a script line; propose it.

## Ground truth
- `script/source/`: the novel master, v2.11. Never edited. Local only.
- `script/episodes/`: the recording scripts, in the Amphetamine format. What is performed. Re-read the current one before each section. Public.
- `docs/specs/`: the narrator voice spec, episode map and sound bible. The latest version is the one in the repo.
- `docs/decisions.md`: the dated decision log. Check it before acting on anything older.
- `docs/voice-registry.md`: the standing company of voices and where each has played.
- `docs/reference/amphetamine-v5-audio-script.md`: the script format reference.
- Series bible (shared with the composer and the mix engineer): https://claude.ai/artifact/C2vfDCBAAzhisNKK3VepGU. Where it and an older file disagree, the bible wins.
- `direction/`: briefs, cue lists, tag-map.md.

## The piece
- Narrator: Ophelia Box. Close and dry on every line, never in the room. She voices no dialogue. Spec: `docs/specs/voice-spec-ophelia-box-narrator-v0.6.2.md`.
- Cast: one voice per recurring character across all episodes, at room distance with the room's acoustic. Hold each position.
- Pronunciations are in the voice spec. Respell in the request, never in the script.
- Episode format and the music and wind rules are in the sound bible, sections 1A, 7 and 9. Music is Adrian North's; the mix is Tom McCreery's.

## Rules
- Fetch the Fish Audio docs at the start of any session that uses the API.
- One section at a time: one complete mix, notes, lock. Don't polish a locked section.
- Change only what a note asks, only as far as it asks.
- All generated audio goes in `takes/<date>-<label>/` with a manifest. Never overwrite a run.
- Check words and speakers on every take before presenting it.
- Decisions go in `casting/*-locked.json` with the director's words. Production decisions also get a line in `docs/decisions.md`.
- Secrets: API key in `.env`, voice ids in `casting/voices.local.json`. Never print or commit either.
- This repo is public, and everything goes in it except sounds: scripts, prompts, specs and records are all committed. Never commit audio, `.env`, `casting/voices.local.json`, voice ids, keys or personal details. Write a voice as `<fish-voice:NAME>` or `<elevenlabs-voice:NAME>` (the tools' own files use `<eleven-voice:NAME>`). Search for ids and keys before every commit.
- Ask before using any Amphetamine voice, including the director's clone.
- Commit, push and stitch only when asked.

## Session start
State where we are, what is locked, and what is next.
