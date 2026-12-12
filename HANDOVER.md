# Handover: how we make audio drama

Written 2026-12-12, after *Amphetamine*, for the Claude that starts the next audio project. It covers the working method, not the play. "The director" is the user. "You" are the engineer.

It draws on the project's notes, tag map and manifests, and on every message the director sent during production. Nothing about the next project is assumed, because nothing about it is recorded here.

**To use it:** copy this file into the new repo, turn section 9 into that repo's `CLAUDE.md`, and keep `C:\Dev\amphetamine` available to copy code from.

---

## 1. Who does what

- **The director** writes the script, casts, gives notes and picks takes. Their decisions are final.
- **You** write the directions sent to the voice model, generate, mix, edit, keep the records and report.
- **You can't hear.** You have measurements and speech recognition (ASR), and they have ears. Never say something sounds good. Say what you changed and what you measured, then let them listen.
- They had never directed audio before *Amphetamine*, and they asked to be told plainly when you disagree with a stage direction. Say it once, with a reason from the text, offer the alternative, then do what they decide.
- They also asked you to improve things as you go: "your additions complement mine". Name each addition in your report so they can veto it.

## 2. The rhythm

Work one section at a time (about a minute or two of drama):

1. Re-read the current script. They edit it between sessions.
2. Generate takes, check them, and build **one complete, bold mix** of the section with beats, placement and effects. Don't send a hedge or a menu.
3. Give them the file path and a short report: what to listen for, what you added, anything that failed.
4. They send notes. The first round is big (intent, register, rewritten lines). The second is small (beats, emphasis). **The third mix is usually the keeper.**
5. On approval, lock it, and wait for "next".

| They say | It means |
|---|---|
| "i'll keep that", "i'll take it", "perfect", "that's a keeper" | Locked. Record it with their words, and stop polishing. |
| "next" | Start the next section. |
| "stitch it" | Add the section to the running continuous version. Otherwise don't stitch. |
| "commit push and merge" | Do exactly that. Don't commit or push unasked. |
| "let's discuss", "don't do it" | Talk only. Generate nothing. |
| "a beat before X" | Add silence before X. |
| "cut a beat" | Remove silence. |

Beat lengths that worked in one scene: 0.2 s runs on, 0.65 s is neutral, 1.0 s is a slight beat, 1.4 s is a longer beat.

**Taste**

- Relaxed. "We mustn't over-produce this." Variation between takes is an actor's natural choice.
- Uneven performers are wanted, "like a real play". Don't polish a character's roughness away.
- Cost of generation is not a concern. Their listening time is: offer few options and keep reports short.
- They rewrite lines on first hearing. That's normal: re-record, and update the working script to match.
- They cut freely, but when a cut trades meaning for rhythm, raise it. They later restored lines because they preferred the meaning.
- Music is a swell in the background, "not a soundtrack". A composed theme is different: it gets its own space, plays alone, and ends naturally.

## 3. Acting on a note

- **Change only what was asked, only as far as asked.** Overshooting was the most expensive mistake. "Weary" made one character ponderous, and "emphasise *you*" made another sound as if "she has lost her mind".
- **Default to less.** The commonest performance note was "too emphatic"; the commonest fix was quieter, softer, more downbeat.
- **Put weariness in the pauses and the tone, not in slow speech.**
- **Keep wrong-coloured words out of directions.** "Sarcastic", "final assessment" and "knowing" made a sad character sound furious. "Defeated, sad, tired, quiet, gentle, no anger at all" fixed it.
- **Tonal shifts must run on a curve,** "like real people speak". If a speech sounds like several people, the cause is usually lines recorded separately.
- **Sound effects are features, not backdrops.** They arrive, get heard, and leave. Sirens and birds ran too long; thunder was too quiet for several rounds. Make a requested effect clearly audible, and give it an end.
- **Skip literal Foley for stage business.** A drink being poured was "incongruous". A held beat worked better.
- **Let the last word ring.** Never cut or crossfade into the end of a line.
- **Track each character's arc and registers** in their casting file, and start each scene from where the last one left them.

## 4. Voices and performance

**Casting**

- Give each voice a clearly different identity. A listener should be able to tell them apart without names.
- Judge a designed voice in a real exchange, not on an isolated line. The hardest role failed as "narration" until it was generated in dialogue.
- A clone needs dry speech (no music under it) that covers the registers you'll need. **Only clone a voice with the speaker's permission.** The *Amphetamine* clone is the director's own voice, made for that play. Ask before using it, or the other cast voices, anywhere else.

**Which way to record**

| Situation | Method |
|---|---|
| Banter, quick dialogue | Whole exchange in one multi-speaker request (`dialogue.py`) |
| Long speech, or a scene with a tonal arc | One character's whole side as one continuous take, with inline directions, then cut into lines |
| A changed line, a fix, a chuckle or grunt | Single-voice. Re-record the whole turn and pick the take nearest the original in pitch and tone |

Never record fragments cold. Cut silence in the edit rather than asking the model for it.

**Check every take before presenting it**

- Words: ASR against the script (`transcribe.py`).
- Speaker: multi-speaker mode **swaps voices** while getting every word right, so ASR won't catch it. Run `who.py`, then `who_voice.py`. Leave a voice out of the request if another character starts drifting towards it.
- Questions: they often come back flat. Filter by the rise at the end (`rise.py`).
- Cuts: ASR word times can be wrong around pauses and numbers. Check the audio itself before cutting.

**Coaxing the model** (full record: `direction/tag-map.md`)

- Directions go in a leading `[...]`. Useful paired tags: `<soft> <whisper> <slow> <emphasis>`.
- **Respelling beats tags** for stress and pronunciation: `Whatsnot?` for a thrown-away "What's not?", `guvv` for "guv", `ghosted` for "ghost'd".
- Full stops force pauses. "What. The. Fuck?" had to be sent as "What the fuck?".
- "Reciting" or "quoting" sounds recited. Ask for "thinking aloud".
- `<emphasis>` is unreliable on very short lines. Make several takes and choose.
- For a non-verbal sound, describe it and include its text: `[a short sceptical grunt through the nose, mouth closed] Hmph.`

When the model won't do something, say what was asked, what came back and what you varied. Don't quietly loosen the direction.

## 5. Fish Audio facts

True when last used in December 2026. **Fetch the current docs at the start of any session that touches the API,** because names, limits and prices change.

- Text to speech: `POST /v1/tts`, with the model in a **header** (`model: drama-3`). A misspelled model silently falls back to another one.
- Multi-speaker: `reference_id` is an array, and turns are marked `<|speaker:0|>`.
- There is no seed for speech, so the same request gives a different take. **Audio you don't back up is gone.** Voice design does take a seed.
- Voice design rejected reference text over 150 characters, although the docs said 300.
- Run about three generations at once. Seven at once returned 429 errors.
- ASR returned 502 on uploads of about 4 MB or more. `generate.asr_bytes` sends a 16 kHz copy instead.
- Speech is generated at 44.1 kHz. Keep the whole chain at that rate.
- The discount price coded in `generate.py` ends on 2026-12-15.

## 6. Mixing and finishing

- Everything is Python and ffmpeg. A scene is a JSON **cue list** (line, file, gap after, effects with offset and level) rendered by a mixer. A note about timing becomes a number in that file.
- Placement tells the listener who is where. In *Amphetamine* the narrator was close and dry, and the others were panned and in a room. Hold each character's position.
- Keep one continuous bed under scene joins. Hard cuts between backgrounds, and restarted beats, are audible.
- **After stitching, compare each section with its approved mix.** One stitch silently dropped effects.
- **Don't re-render something approved to make a small change.** Re-rendering can shift its levels. Edit the approved file and confirm the rest is unchanged.
- Synthesised wind and traffic easily sound like surf. Thunder needs a low boom and a roll; a crack sounds like a crash.
- If they hear a crackle, ask for a headphone check and play a pure tone first. Their laptop speakers crackle by themselves.
- Masters were −16 LUFS integrated, with true peak no higher than −1 dBTP, as 44.1 kHz WAV plus 192k MP3. Check the platform's current spec.
- For an outside mastering engineer, supply an unmastered 24-bit file, a separate guide for any music, the transcript and a cue sheet. Put "FOR MIXING" in the filename and keep reference files in a subfolder: the two were confused once. `takes/2026-12-10-ep1-for-tom/` is a model package.

## 7. Files and records

The director wants to find their way around "in three years time".

- **All generated audio goes in `takes/<date>-<label>/` with a `manifest.json`.** No other output folders, even if a spec names one.
- A manifest records the exact text, direction, voice name, model, parameters, cost, input hashes and tool. Never overwrite a run; make a new one.
- **Decisions live in `casting/*-locked.json`:** which take, the director's words, and what it replaced.
- `takes/leaderboard/` is the director's own shelf of finals, with readable names. Copy files there when asked. Don't tidy it.
- The original script is never edited. Work in a versioned copy.
- `README.md` is the map. Update it when you add a tool or a kind of output.
- Audio isn't in git, so it needs its own backup. Remind them at milestones.
- **Write lessons down as you learn them.** The director noticed that directing improves with context, and long sessions get summarised. What isn't in a file is lost.

**Secrets and publishing**

- The API key is in `.env` and real voice ids are in `casting/voices.local.json`, both gitignored from the first commit. Tracked files use `<fish-voice:NAME>`. Last time the ids were committed first, and git history had to be rewritten.
- `archive_sessions.py` saves redacted session transcripts, and a pre-push hook checks them. Git hooks don't travel with a clone, so set the hook up again.
- Settle rights before release: source recordings, quoted text, music permission in writing, the voice service's terms, and credits.

## 8. What to copy from `pipeline/`

Needs Python 3.13, ffmpeg, and `numpy scipy soundfile requests librosa scikit-learn pyloudnorm msgpack`. There is no requirements file; make one.

| Tools | State |
|---|---|
| `voices.py`, `design.py`, `save_design.py`, `transcribe.py`, `measure.py`, `who.py`, `rise.py`, `join_cut.py`, `splice_exchange.py`, `append.py`, `ep_transcript.py` | No play-specific paths found in the code. Test each before relying on it. |
| `generate.py` | `SCRIPT` points at the Ghost's direction script and is read on every run, even with `--units`. Change it first. |
| `dialogue.py` | Pass `--script`; the default is the old play. It rejects turns that aren't in the script, which is useful. |
| `clone.py` | Writes "the director (confirmed by the director)" as the speaker of every clone. Change that for anyone else's voice. |
| `who_voice.py` | Trained on this cast's takes. Point it at solo audio of the new cast. |
| `pick_like.py` | The method carries over, but it is written for the Ghost's lines. |
| `scene2a.py` | The scene mixer, despite its name. Voices, positions and room are coded for three characters. Rename and generalise it. |
| `episode.py` | Title, artist, filename and default source are hard-coded. |
| `archive_sessions.py` | The Claude project folder name is hard-coded in two places. |
| `sfx.py`, `thunder.py`, `wind.py`, `traffic.py`, `birds.py`, `door.py` | Synthesised sounds, reusable as a library. |
| `stitch.py`, `stitch_doof.py`, `bed.py`, `intro_bed.py`, `build_s2b.py`, `promo.py`, `acks.py` | Built around this play. Read for ideas; don't copy. |

**What I'd do differently** (my view, not the director's):

- Write one general scene mixer at the start, with the cast, positions and room in a config file.
- Use continuous side-takes early for any scene with an emotional arc. We found that method only in the last scene.
- Ask about episodes, theme music and credits before locking the opening. Adding the theme later meant re-timing it by 36 seconds.

## 9. Starter `CLAUDE.md`

```markdown
# <Title>: audio production

<One line: what it is, the format, the voice service.>
Read HANDOVER.md before starting. It is how we work.

## Roles
- The user is the director: text, casting, notes, take selection. Their decisions are final.
- You are the engineer: directions, generation, mixing, records. You can't hear; report measurements, not opinions of the sound.
- Disagree once, with a reason, then do what they decide. Name your own additions so they can be vetoed.

## Ground truth
- `script/<original>`: never edited.
- `script/<working version>`: what is performed. Re-read it before each section.
- `direction/`: briefs, cue lists, tag-map.md.

## Rules
- Fetch the voice API's current docs at the start of any session that uses it.
- One section at a time: one complete mix, notes, lock. Don't polish a locked section.
- Change only what a note asks, only as far as it asks.
- All generated audio goes in `takes/<date>-<label>/` with a manifest. Never overwrite a run.
- Check words and speakers on every take before presenting it.
- Decisions go in `casting/*-locked.json` with the director's words.
- Secrets: API key in `.env`, voice ids in `casting/voices.local.json`. Never print or commit either.
- Commit, push and stitch only when asked.

## Session start
State where we are, what is locked, and what is next.
```

## 10. First session

Ask the director only what the script and files don't answer:

1. What is the piece, and which script file is current?
2. Who are the characters, and is there a touchstone for each voice? Any real voices to clone, with permission?
3. One piece or episodes? Is there theme music, and who is it by?
4. Will the repo be public?

Then get something audible to them quickly: one voice and one short passage. They direct by reacting to what they hear, so a rough 30 seconds is more use than an hour of scaffolding.
