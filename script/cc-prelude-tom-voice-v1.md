# Claude Code prompt: the full Prelude in Tom's Box voice

Tom has made a Box voice from scratch and put it in Fish as "Box Vic20". It is an authentically soft, Highland, fairy-tale voice, much softer than the other two. Audition it the way we did the ElevenLabs voice: test the opening, record the whole Prelude, then set it blind beside the others.

Only Box's performance is new. The text, order, edit points, music, wind, sea and loudness are those of the approved Ashleigh cut. Don't change the Ashleigh cut or the ElevenLabs cut.

There are three stops. Wait for me at each one.

## Read first

- `casting/box-locked.json`: `prelude_opening` (recipe and rests) and `prelude_episode` (the approved cut).
- `takes/2026-12-15-prelude-episode-end-ts-b/`: `manifest.json` and `build/`. The master for text, order and timing. Don't take the text from the producer's Prelude script v1, which is out of date.
- The ElevenLabs Prelude you built last: its manifest, build script and my notes. Reuse the build. If it did anything differently from the rules below, tell me before you go on.
- `docs/decisions.md` and `casting/box-direction.md`, from 13 December on.
- The narrator spec v0.7: sections 3, 4, 7, 9 and 14. Ignore its casting plan.
- Fish's current docs for text to speech, `drama-3` and pricing.

## Step 1: connect the voice

- Add `"box-vic20": "<fish-voice:box-vic20>"` to `casting/voices.local.json`. Never replace `box` or `box-eleven`. The id goes in no other file.
- Check access before anything else. A lookup without a key (`GET https://api.fish.audio/model/<id>`) answered "Permission denied" on 27 December, so the voice is private. Look it up with my key. If Fish refuses, stop and tell me: Tom will have to share it or put it in my account. Don't try another voice in its place.
- Use the Fish path as it is: `generate.py`, model header `drama-3`, `direction/respell.json`. A wrong model name silently falls back to another model, so confirm the header in the manifest.
- Make one short test call. Report words correct, sample rate and cost.

## Step 2: test the opening

Use the approved opening, from "In the shadows of Jura" to "they were wild machines", with "She grinned…" in its approved place. Send it as one request, not sentence by sentence.

| Set | Direction | Takes |
|---|---|---|
| A | None, speed 1.0 | 2 |
| B | Light: a short opening direction, plus the approved mood cues where they don't ask for softness | 3 |

**She is already soft.** The Ashleigh recipe was written to pull a harder voice softer. Used whole, it would probably push this one into a whisper.

- Leave out the `<soft>` wrap and the words "softer still", "hushed", "quiet", "airy" and "dreamy". In the mood cues, drop "soft" and "hush" and keep the thought: "a secret in it", "sharing a private joke", "relishing it".
- Keep "clear diction, every s clean", "the pace always changing" and "alive to every image".
- Add the rest back one word at a time, and only if I ask.

**Pace.** A very soft voice can seem slower than it is, and can drag.

- Measure words per second on each take the same way as on the approved opening (`takes/2026-12-13-box-opening-softer-beats/2-softer.wav`), with rests and without. That opening was logged at 1.85 words a second.
- Set B's speed from set A's measurement, to bring her to the approved pace. Don't copy Ashleigh's 1.18.
- Edit the rests to the approved lengths: 0.66 to 1.39 s between sentences, 0.84 s at the semicolon, 1.75 s between paragraphs. Cut back longer ones. Never time-stretch her.

**Level.** Matching a soft voice's loudness means turning her up, and her breath and noise come up too.

- Gain only. No compression, noise reduction or EQ.
- For each clip report the gain applied, the noise level in the rests after gain, and the true peak, beside the same figures for Ashleigh.
- If she can't reach the loudness without passing -1 dBTP, turn the whole set down to match her.

Record the name paragraph ("Her name was Ke2…") twice. The approved respellings were tuned on Ashleigh, so I will judge the names again.

Check the words on every take. Then give me listening copies at one loudness, 1 s of silence first, dry:

1. The approved Ashleigh opening.
2. The ElevenLabs opening from the full cut.
3. to 4. One take each from A and B: words correct and closest to the approved pace.
5. The name paragraph, both takes, with start times.

What I will listen for:

- Is she Highland from start to finish? The t in "patterns" is the test.
- Does every word keep its edges, or does she drift into whisper?
- Is there a sharp mind under the softness? She is telling a story, not soothing a child to sleep.
- Does "One by one" lift a little? Is the semicolon in "a wild place; they were wild machines" a held breath?

**Stop 1. I choose the direction and speed, and the names that need work.** You can't hear. Report measurements only.

## Step 3: record and build the full Prelude

Record the remaining parts with the chosen recipe, five takes each, as we did for the ElevenLabs voice. Keep each part as one performance.

| Part | Notes |
|---|---|
| Title | Plainer, close, calm. Level-matched to the opening |
| Section 2, by paragraph | Geography is easy and factual. The second "a thousand kilometers" gets slightly more weight. No swell |
| "There were many paths…" | The pitch falls on "soldier" |
| "Splendour." | Its own take. A little light in it |
| "She had no idea how much…" | Quiet, level, falling. No omen. She must still be clearly audible |
| Trailer, line by line as approved | "It will not stay that way" is plain. No emphasis |
| Credits | Plain. Lines 1 s apart. The approved text, unchanged: "Synthetic voices by Fish Audio" is true of this version |

**Build**, by the approved cut's rules, not its clock times:

- Voice: gain only. Match her dry voice to Ashleigh's dry voice in LUFS, part by part.
- Rests as in the approved cut, including 3.0 s before "She had no idea" and the longer break after "Zz".
- Wind and sea: the approved bed, its cues moved to her lines, 3 dB down under her.
- Title music: enters 3 s before the title, 8 dB under her, swells after, and runs on to its breath before section 2.
- End: the wind swells and holds alone, then the music from the approved source point, 8 dB under her. She starts 3 s in. It rises after the last credit and fades over 10 s into the breath before 1:59 in the source. If she runs too long for that, stop and give me the numbers.
- Measure how far she sits above the wind and the music, sentence by sentence, beside the same figures for Ashleigh. Soft consonants can get lost even when the loudness matches. List any sentence that sits lower. Don't change the bed or the music to help her: that is my decision.
- Match the finished mix to the approved episode's integrated LUFS within 0.1 LU, by gain only. True peak at or under -1 dBTP.
- Output: 44.1 kHz WAV and a 192 kbps MP3.

Check every word and every name before you show me. Give me the complete mix, a dry voice-only copy, and a short report with pace, cost and anything you added.

**Stop 2. My notes.** One round, then the blind set.

## Step 4: the blind set

Make three test copies: Ashleigh, ElevenLabs and Tom's.

- Leave the credits out of all three, because they name the voice company. After "Even at the end of time." the music runs on and fades over 10 s, the same way in each. Reuse the copies from the last A/B if they were built this way.
- Match all three within 0.1 LU by gain only, at or under -1 dBTP. Same export, same format, no metadata, same file date.
- Name them `prelude-1`, `prelude-2` and `prelude-3`, assigned at random by code. Make a new assignment: don't carry over A and B.
- Put the key in `key/do-not-open.json`. Keep it out of the manifest, the logs and your report. Report only that the three match. Give no lengths or pace.
- Write `listeners.txt`, with no mention of voices, companies or who made them:
  1. Which one would you go on listening to?
  2. Did your attention drift in any of them? Where?
  3. Which line stayed with you, and from which one?
  4. Where is she from?
  5. Were there any words you had to strain for?
- Add a playing order for each of six listeners, so that each version is heard first, second and third equally often.

**Stop 3. We listen and choose.** After I give you the results, open the key and record them with our words.

## Rules

- Never upload any of the three voices' audio to Fish or ElevenLabs as a clone source or reference.
- Don't overwrite any existing take, `casting/box.json`, `casting/box-locked.json` or `casting/box-eleven.json`. This voice gets its own record, `casting/box-vic20.json`, with my words and no id. Credit Tom McCreery (Vic20) there as its maker.
- She becomes Box only when I say so.
- Each run goes in its own `takes/<date>-<label>/` folder with a manifest.
- This repo is public. Keep the voice id, the audio and the Prelude text out of it. This prompt carries the id, so keep it in `script/`.
- Don't publish anything. Don't commit or push until I ask.
