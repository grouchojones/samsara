# Claude Code prompt: recut the Prelude with the ElevenLabs Box

I have designed a new Box in ElevenLabs. Her timbre is excellent: like Ashleigh, but purer and more Highland. The pacing of my demo was off. Test her on the Prelude opening, then recut the whole Prelude episode in her voice.

Only Box's performance is new. The text, order, edit, music, wind and sea are the approved ones.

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

## Step 3: settle the plan before the real takes

Tell me which ElevenLabs plan the key is on, if the API shows it, and which output format it gives us.

**Stop 2. I confirm two things.**

1. The account is on a paid plan. ElevenLabs gives no commercial licence on the free plan, so takes for release must be made on a paid one.
2. The format for the real takes. My producer recommends Pro for the month of the recut, for 44.1 kHz WAV. If I say no, use the best MP3 and note it in the manifest.

## Step 4: recut the episode

Record the remaining parts with the chosen model and recipe, three takes each. Keep each part as one performance.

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

**Credits.** "Synthetic voices by Fish Audio" is no longer true of this episode, because Box is its only voice. Record "Synthetic voices by ElevenLabs". Nothing else in the credits changes.

**Build.** Copy the approved build script and change only the voice files and the times that depend on them. Use the approved cut's rules, not its clock times, because her lines will have different lengths:

- Voice: gain only. No processing, no time-stretching. Close and dry.
- Rests: as in the approved cut, including 3.0 s before "She had no idea" and the longer break after "Zz".
- Wind and sea: the approved bed (`prelude_wind_sea.py`), its cues moved to her lines, 3 dB down under her.
- Title music: enters 3 s before the title, sits 8 dB under her, swells after, and runs on to its breath before section 2. Use the version with the beep repaired.
- End: wind swells and holds alone, then the music from the approved source point, 8 dB under her. She starts 3 s in. It rises after the last credit and fades over 10 s into the breath before 1:59 in the source.
- If the trailer and credits run too long for that ending, stop and give me the numbers. Don't squeeze her.
- Master: match the approved episode's loudness and true peak. 44.1 kHz WAV, plus a 192 kbps MP3.

Before you show me: check every word, check every name against the approved list, and confirm that the music and wind levels match the approved cut.

Give me one complete mix, one dry voice-only copy, and a short report: length against the approved cut, pace, format, cost, and anything you added.

**Stop 3. My notes.** Then we work as usual.

## Rules

- Never upload Ashleigh's audio to ElevenLabs, as a clone source, a reference or voice-changer input. Her rights are unresolved.
- Don't change or overwrite `box`, `casting/box.json`, `casting/box-locked.json` or any existing take. The new voice gets its own record, `casting/box-eleven.json`, with my words and no id. She replaces Ashleigh only when I say so.
- Each run goes in its own `takes/<date>-<label>/` folder with a manifest.
- This repo is public. Keep the key, the voice id, the audio and the Prelude text out of it. This prompt carries the voice id, so keep it in `script/` and never commit it with the id in. Units files with the text go in `script/` or `takes/`, which are ignored by git.
- Don't publish anything. Don't commit or push until I ask.
