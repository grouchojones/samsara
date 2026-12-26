# Claude Code prompt: recast Box, design round 3

We are recasting Box. Design a new synthetic Highland voice in Fish to replace Ashleigh. Ashleigh stays as the development voice until I choose a new one. Do not change or overwrite the `box` voice, `casting/box.json` or `casting/box-locked.json`.

Read first:
- `docs/specs/voice-spec-ophelia-box-narrator-v0.7.md`, sections 4, 6, 10, 15 and 17. It replaces v0.6.2.
- Fish's current docs for voice design and text to speech. Confirm the settings, limits and prices below before you spend anything.

## Step 1: make the candidates

`pipeline/design.py` sends one candidate per request at default settings. Extend it so a briefs file can set `n`, `guidance_scale`, `instruct_guidance_scale` and `language`. Save every candidate from a request under its own name. Record all settings and signatures in the manifest, and count the cost per request, not per candidate. Check that `save_design.py` still works with the new manifest.

Write `casting/box-briefs-c.json` with the four briefs (HA, HB, HC, HD) and the preview line, word for word from section 15 of the spec. Run each brief at two settings, with `n` = 4 and a fixed seed:

| Setting | guidance_scale | instruct_guidance_scale |
|---|---|---|
| Default | 2 | 0 |
| Stronger | 4 | 1 |

The stronger numbers are a starting guess. If they distort the audio, step them down and tell me.

That is 8 requests and 32 clips. The last logged price was 1 cent a request.

Check the words on every clip. If the response says how Fish read the brief (`instruct`, `features`), log it. Set aside any clip Fish itself labels as non-Scottish, or as a thick or strong accent. Tell me which ones and keep the files. You can't hear accents, so make no claims about them.

Give me one level-matched reel for each brief: 1 second of silence first, clips in shuffled order, a clear gap between clips, and a numbered list with start times. Keep the settings out of the list so I judge blind. Put the key in the manifest.

**Stop. I will pick up to three clips by ear.**

## Step 2: the test passage

Save my picks as private voices with new names (`box-ha3`, for example), each with its own casting record. Then record the test passage from section 15 with drama-3 and `direction/respell.json`:

- Two takes with no direction, speed 1.0.
- Two takes with the `prelude_opening` recipe from `casting/box-locked.json`, unchanged.

Tell me the expected cost before you run it. Check words on every take. Then give me level-matched listening copies, with Ashleigh's approved opening (`takes/2026-12-13-box-opening-softer-beats/2-softer.wav`) in the same set.

**Stop for my notes.**

## Rules

- Never upload Ashleigh's audio to Fish as a source or reference for a new voice.
- Never name a real person in a brief or a direction.
- Voice ids go only in `casting/voices.local.json`. Audio stays in `takes/`.
- If no clip passes, tell me what failed and wait. The spec's section 17 says what to change.
- Don't commit or push until I ask.
