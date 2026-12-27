# Claude Code prompt: a full ElevenLabs Prelude, and a blind A/B against Ashleigh

Version 2, 27 December 2026. Replaces `cc-prelude-recut-elevenlabs-v1.md`.

I have a new Box, designed in ElevenLabs. Her timbre is excellent. So far Ashleigh is by far the better actor. I want to settle it on the full piece: record the whole Prelude in the new voice, then give me both versions as a blind A/B.

Only Box's performance is new. The text, order, edit points, music, wind and sea are those of the approved Ashleigh cut. The Ashleigh cut itself does not change.

If you have already done part of this from version 1, keep it. Tell me where we are and go on from there. If I have already picked a model and direction, don't ask again.

There are three stops. Wait for me at each one.

## Read first

- `casting/box-locked.json`: `prelude_opening` (the recipe and rests) and `prelude_episode` (the approved cut).
- `takes/2026-12-15-prelude-episode-end-ts-b/`: `manifest.json` and `build/`. This is the master for text, order and timing. Follow its sources back to the 14 December episode.
- `docs/decisions.md` and `casting/box-direction.md`, from 13 December on.
- The narrator spec v0.7: sections 3, 4, 7, 9 and 14. Ignore its casting plan, which predates this voice.
- The current ElevenLabs docs: models, Eleven v4, text-to-speech best practices, create speech, request stitching. The facts below were read on 26 December 2026. Trust the live docs over them.

**Text.** Take it from the approved cut, not from the producer's Prelude script v1, which is out of date. The approved cut has "She could be a soldier", the commas around "the valley of flowers", "She grinned and set out to catch them…" before "Nothing moved", and credits that open "Words by Groucho Jones". If your sources disagree, show me the lines and ask.

## What the docs say

| | `eleven_v4` | `eleven_multilingual_v2` |
|---|---|---|
| Position | Current flagship. ElevenLabs recommends it over v3 | Older. Described as the most stable on long passages |
| Direction | Audio tags in square brackets. Not perfectly reliable | None. Don't send tags: it may read them aloud |
| Speed setting | None, by the v4 page. Another page is ambiguous | 0.7 to 1.2 |
| Names | IPA between slashes in the text, or respelling | Respelling |
| SSML | Not supported | Send none |

- `eleven_v3` is left out: v4 replaces it, and v3 has no speed control or request stitching. Try it only if neither model holds the timbre.
- Output at 44.1 kHz WAV or PCM needs the Pro plan. MP3 at 192 kbps needs Creator.
- Speech is not reproducible, even with a seed. A take made as MP3 can't be made again as WAV.
- API price: about $0.08 per 1,000 characters.

## Step 1: add the ElevenLabs backend

Amphetamine has no ElevenLabs code to port. Write it new.

- Add `pipeline/generate_eleven.py`. Leave the Fish path in `generate.py` unchanged. Import `respell()` and reuse the units file format. Write a manifest that `transcribe.py`, `measure.py` and `level_match.py` can use as it is.
- Endpoint: `POST https://api.elevenlabs.io/v1/text-to-speech/{voice_id}`, header `xi-api-key`.
- Key: `ELEVENLABS_API_KEY` in `.env`. Add its name, with no value, to the setup notes. I will put the key in myself.
- Voice: add `"box-eleven": "<elevenlabs-voice:box-eleven>"` to `casting/voices.local.json`. Never replace `box`. The id goes in no other file.
- `voices.py` assumes every id is a Fish id. Give ElevenLabs voices their own token, `<eleven-voice:NAME>`. Make `resolve`, `token` and `redact` handle both. A Fish call must refuse an ElevenLabs voice, and the reverse. The voice id is in the request URL, so redact it from errors and logs too.
- The manifest records the exact text sent, model, settings, seed, output format, `request-id`, characters, estimated cost and SHA-256.
- Refuse to send Fish markup (`<soft>`, `<|phoneme_start|>`) or project markup (`[TAKE`, `[SFX`, `[MUSIC`).
- Ask for `wav_44100`. If the plan refuses it, use `mp3_44100_192`, then `mp3_44100_128`. Decode to 44.1 kHz WAV for the tools, keep the original file, and tell me which format we got.

**Names.** Make `direction/respell-eleven.json`. Don't change `respell.json`: its phoneme entries are Fish's own syntax. Apply it to the request, never to the script. Don't use an ElevenLabs pronunciation dictionary yet. Respelling in the request keeps what was sent visible in our manifest.

| Name | Send first | If it fails, on v4 (IPA, my producer's reading) | Must sound like |
|---|---|---|---|
| Ke2 | Keetu | /ˈkiːtu/ | "Kee" slightly longer, "too" short. One word |
| Gorgonza | Gor-gon-dza | /ɡɔrˈɡɒndzə/ | As in Gorgonzola |
| d Atwusk'niges | Dat-whoosk-neesh | /dætˈwuskniʃ/ | One word. Never "Dee" |
| Atwusk'niges alone | v4: /ˈætwəskniʃ/. v2: Atwuskneesh | | Stress on "At". Little "whoosh" |
| Algoma'aa | v4: /ˈælɡoʊmɑ/. v2: Algomah | | "Algomar", never "Algorma" |
| Skåligo | Skaw-lee-go | /ˈskɔːliɡoʊ/ | Scandinavian "aw" |
| Fluxor | Flux-or | /ˈflʌksɔr/ | |
| Pursang | Purrsang | /ˈpɜrsæŋ/ | |
| Lhotse | Lhot-seh | /ˈlɒtsɛ/ | |
| Jura | Joora | /ˈdʒuːrə/ | The Scottish way |
| strandbeests | strand-baysts | /ˈstrændbeɪsts/ | |
| Zz | Zee | /ziː/ | "Zee". Never "sea" or "Zed" |
| Vic20 | Vic Twenty | | |

Hyphens can make a small pause. If one does, try the name as one word.

Finish with one short test call and show me the result: format, cost, words correct.

## Step 2: test her on the opening

Use the approved opening, from "In the shadows of Jura" to "they were wild machines", with "She grinned…" in its approved place.

Send the whole passage in one request. Don't generate sentences separately: cold fragments lose the thought that carries from one sentence to the next. The locked takes were made as one performance and paced in the edit.

| Set | Model | Direction | Takes |
|---|---|---|---|
| A | v4 | None | 2 |
| B | v4 | One opening tag, then a short tag at each turn of thought | 3 |
| C | multilingual v2 | None. Speed as below | 3 |

- Start all three at stability 0.5, similarity 0.75, style 0. On v4 send only the settings it supports.
- Tags for B: adapt the ten mood cues in the `prelude_opening` recipe to a few plain words each. Go lighter than the Ashleigh recipe. It was written to pull a harder voice softer, and this voice may already be there. Avoid "whisper", "breathy" and "sleepy".
- Pace: measure speaking rate the same way on the approved opening (`takes/2026-12-13-box-opening-softer-beats/2-softer.wav`) and on every take, both with rests and without. The approved opening was logged at 1.85 words a second. For C, start at speed 0.9, then set the speed that brings her to the approved pace. For A and B, pace comes from tags, punctuation in the request and the edit.
- Pace follows the thought. Drama is held in. No pause the text doesn't mark.
- Edit the rests to the approved lengths: 0.66 to 1.39 s between sentences, 0.84 s at the semicolon, 1.75 s between paragraphs. If her own rests are longer, cut them back. Never time-stretch her.
- Check the words on every take. Listen in the transcript for a tag spoken aloud.

Then record the name paragraph ("Her name was Ke2…") twice on each model, so I can judge the names.

Give me five listening copies at one loudness, 1 s of silence first, dry, with no wind:

1. The approved Ashleigh opening, for reference.
2. to 4. One take each from A, B and C: correct words and closest to the approved pace. Shuffle these three and keep the key in the manifest.
5. The name paragraph, both models, with start times.

What I will listen for:

- Is she still Highland all the way through? The t in "patterns" is the test.
- Is she soft, with every word keeping its edges?
- Does "One by one" lift a little, unperformed?
- Is the semicolon in "a wild place; they were wild machines" a held breath?

**Stop 1. I choose the model, the direction and the names that need work.** You can't hear. Report measurements only.

## Step 3: record and build the full Prelude

Use the best format the plan gives, and note it in the manifest. We don't need a bigger plan for this test. If she wins, I will decide then about WAV and the licence for release.

Record the remaining parts with the chosen model and recipe, five takes each. Ashleigh's cut was built from many takes and rounds of notes, so give this voice a fair choice too. Keep each part as one performance.

| Part | Notes |
|---|---|
| Title | Plainer, close, calm. Level-matched to the opening: the first Ashleigh title was rejected as "louder and closer" |
| Section 2, by paragraph | Geography is easy and factual. The second "a thousand kilometers" gets slightly more weight. No swell |
| "There were many paths…" | The pitch falls on "soldier" |
| "Splendour." | Its own take. A little light in it |
| "She had no idea how much…" | Quiet, level, falling. No omen |
| Trailer, line by line as approved | "It will not stay that way" was the best line in the approved cut. Plain. No emphasis |
| Credits | Plain. Lines 1 s apart |

If the model supports request stitching, use it to join parts. Record `request-id` order in the manifest.

**Credits.** "Synthetic voices by Fish Audio" is no longer true of this episode, because Box is its only voice. Record "Synthetic voices by ElevenLabs" for this version. Nothing else in the credits changes.

**Build.** Copy the approved build script and change only the voice files and the times that depend on them. Use the approved cut's rules, not its clock times, because her lines will have different lengths:

- Voice: gain only. No processing, no time-stretching. Close and dry.
- Rests: as in the approved cut, including 3.0 s before "She had no idea" and the longer break after "Zz".
- Wind and sea: the approved bed (`prelude_wind_sea.py`), its cues moved to her lines, 3 dB down under her.
- Title music: enters 3 s before the title, sits 8 dB under her, swells after, and runs on to its breath before section 2. Use the version with the beep repaired.
- End: wind swells and holds alone, then the music from the approved source point, 8 dB under her. She starts 3 s in. It rises after the last credit and fades over 10 s into the breath before 1:59 in the source.
- If the trailer and credits run too long for that ending, stop and give me the numbers. Don't squeeze her.
- Level: first match her dry voice to Ashleigh's dry voice in LUFS, part by part. Then use the approved gains for music and wind. Then match the finished mix to the approved episode's integrated LUFS, within 0.1 LU, by gain only. True peak at or under -1 dBTP.
- Output: 44.1 kHz WAV, plus a 192 kbps MP3.

Before you show me: check every word, check every name against the approved list, and confirm that the music and wind levels match the approved cut.

Give me one complete mix, one dry voice-only copy, and a short report: length against the approved cut, pace, format, cost, and anything you added.

**Stop 2. My notes on her performance.** One round of notes, then the A/B.

## Step 4: the blind A/B

Make two test copies: the approved Ashleigh episode (`takes/2026-12-15-prelude-episode-end-ts-b/prelude-episode-end-ts.wav`) and the new one.

- **Leave the credits out of both copies.** They name the voice company, which gives the answer away. After "Even at the end of time." let the music run on and fade over 10 s, the same way in both. Build this from the approved build's parts. Confirm that the Ashleigh copy is unchanged up to the last word of the trailer, apart from any gain.
- **Same loudness.** Measure both test copies again after the credits come out. Match them within 0.1 LU by gain only, both at or under -1 dBTP.
- **Same format.** 44.1 kHz, 16-bit WAV, through the same export. Also an MP3 of each at 192 kbps, from those WAVs. No tags or metadata, and the same file date.
- **Names.** `prelude-A` and `prelude-B`, assigned at random by code. Don't print the assignment.
- **The key** goes in `key/do-not-open.json` in the same run folder. Keep it out of the main manifest, file names, logs and your report. Report only that the two match in loudness, peak and format. Don't tell me lengths, pace or anything else that identifies one. If I ask which is which before I have chosen, remind me once that I asked you not to say.
- **Listener sheet.** Write `listeners.txt` beside the files, with no mention of voices, companies or which is new:
  1. Which one would you go on listening to?
  2. Did your attention drift in either? Where?
  3. Which line stayed with you, and from which one?
  4. Where is she from?

**Stop 3. I listen and choose.** After I give you my choice, and my listeners' if I have them, open the key and record the result with our words.

## Rules

- Ashleigh: I have written permission from the uploader for a non-commercial art project (27 December 2026). This replaces "licence unresolved" for non-commercial use only. Never upload her audio to ElevenLabs as a clone source, a reference or voice-changer input: I have not asked for that.
- Don't change or overwrite `box`, `casting/box.json`, `casting/box-locked.json` or any existing take. Copy from the Ashleigh episode into a new run folder. The new voice gets its own record, `casting/box-eleven.json`, with my words and no id. She replaces Ashleigh only when I say so.
- Each run goes in its own `takes/<date>-<label>/` folder with a manifest.
- This repo is public. Keep the key, the voice id, the audio and the Prelude text out of it. This prompt carries the voice id, so keep it in `script/` and never commit it with the id in. Units files with the text go in `script/` or `takes/`, which are ignored by git.
- Don't publish anything. Don't commit or push until I ask.
