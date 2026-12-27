# Claude Code prompt: design Psych and Kat for Chapter 1

Design two new voices in Fish, Psych and Kat, the way you made the Man and the Woman for *Amphetamine*: written briefs, designed candidates, my choice, then an audition in dialogue. Voices only. Don't record the chapter.

There are two stops. Wait for me at each one.

Save this file in `script/`. It quotes the novel.

## Read first

- `ch1-plan-v0.4.md`, sections 2 to 4. I will put it in `docs/specs/`. It replaces the Ch 1 casting spec v0.1, including that spec's "library first" rule.
- In `C:\Dev\amphetamine`: `casting/man-briefs-b.json`, `casting/woman-briefs.json`, `direction/casting.md` and the dialogue row of `direction/tag-map.md`.
- `docs/decisions.md`, 25 and 26 December: the two failed Box design rounds.
- Fish's current docs for voice design, text to speech and pricing.

Look for voices you already made for Kat, Ke2 or Waldo around 14 and 15 December. I haven't heard them. List what you find. Put any made for Kat in Kat's reel. Leave Ke2's and Waldo's alone.

## Step 1: design

Use `pipeline/design.py`. Two briefs files: `casting/psych-briefs.json` and `casting/kat-briefs.json`. For each voice: four briefs, two settings, `n` 2. That is 16 clips a voice and 16 requests in all.

| Setting | guidance_scale | instruct_guidance_scale |
|---|---|---|
| p (Fish's default) | 2 | 0 |
| q (follows the brief more) | 4 | 1 |

### Psych

Preview line, which is every word ze speaks in the book:

> Are you frightened of spiders? I need you to take care of some spiders. I'll show you.

| Brief | Seed | Instruction |
|---|---|---|
| PA | 4101 | A French Canadian from Quebec speaking fluent English. An androgynous adult voice that could belong to a man or a woman. Light French Canadian accent. Middle pitch, smooth. Unhurried, courteous, exact. Talking quietly to one person in a small room. Real conversation, not reading, not narrating. |
| PB | 4102 | A French Canadian man from Quebec, around forty, speaking fluent English. Light French Canadian accent. A light, high, gentle voice, easily taken for a woman. Smooth and clear. Calm, polite, slightly formal, in no hurry. Talking quietly to one person. |
| PC | 4103 | A French Canadian woman from Quebec, around forty, speaking fluent English. Light French Canadian accent. A low, even, clear voice, easily taken for a man. No huskiness. Calm, polite, slightly formal, in no hurry. Talking quietly to one person. |
| PD | 4104 | An English-speaking Canadian. An androgynous adult voice that could belong to a man or a woman. Neutral Canadian accent. Middle pitch, smooth. Calm, polite, slightly formal, in no hurry. Talking quietly to one person. |

PA to PC try a light French Canadian accent by three routes to the middle of the range. PD is the plain North American version, for comparison.

### Kat

Preview line, from Chapters 1 and 5:

> What do you mean? They're alive. Why kill them? Get another executioner. Why do you need all those corridors anyway?

| Brief | Seed | Instruction |
|---|---|---|
| KA | 4201 | A Norwegian woman of twenty-three speaking fluent English. Light Norwegian accent. Low to middle pitch, level, plain and reserved, with a dry edge. Says what she means and stops. Quiet. Talking to someone she does not know well. Real conversation, not reading, not narrating. |
| KB | 4202 | A Swedish woman of twenty-three speaking fluent English. Light Swedish accent. Low to middle pitch, level, plain and reserved, with a dry edge. Says what she means and stops. Quiet. Talking to someone she does not know well. Real conversation, not reading, not narrating. |
| KC | 4203 | An Icelandic woman in her early twenties speaking fluent English. Light Icelandic accent. A slightly rough, low voice, just woken up. Level, sparing, watchful. Talking to one person in a quiet room. Not reading, not narrating. |
| KD | 4204 | Scandinavian woman, twenty-three. Light Scandinavian accent. Low, level, quiet. |

**Words to keep out of every brief and direction:** fierce, wild, fiery, tough, angry, broken, vulnerable, rebel, warrior, steel, strong, feisty, alien, ethereal, mystical, robotic, breathy, airy. Never name or imitate a real person.

**Checks**

- Words on every clip. Drop and count the ones that are wrong.
- Median pitch and range for every clip. For Psych, mark which clips fall between 145 and 185 Hz, where male and female voices overlap. This is information for me. Don't reject on it.
- Don't trust Fish's accent labels. They called all 32 rejected Box clips Scottish.

**Give me** two shuffled reels, Psych first, made with `reel.py`: one loudness, numbered, with start times. `reel.py` makes a reel for each brief, so change it to pool all the clips of one voice. Keep the key in the manifest. No opinions on the sound.

What I will listen for:

- Psych: is the accent light, or does it turn into a stage Frenchman? Do I stop asking whether it's a man or a woman? Would I know the voice again after one hearing?
- Kat: is she 23, reserved and plain? Is there low, level authority in it? Is the accent light?

**Stop 1. I choose up to two of each.** If none passes, tell me what the clips had in common on your measurements, and I'll take it back to the producer. Don't start a second round without me.

## Step 2: audition in dialogue

Save my choices with `save_design.py` as private voices: `psych-a`, `psych-b`, `kat-a`, `kat-b`. Port `dialogue.py` from *Amphetamine* and check it against Fish's current docs.

| Test | What | How |
|---|---|---|
| 1. The exchange | The five Ch 1 lines, Psych and Kat, for each pairing | One multi-speaker request, three takes. Cut nothing. This is also how the lines will be recorded for the chapter |
| 2. Kat against Box | Box: "Kat blinked. It was an odd question." Kat: "Spiders?" Box: "she said." | Box reads all of it in one take, Kat's word included, in the approved Box Vic20 recipe. Cut her "Spiders?" out and put Kat's in its place, from test 1, at room distance. Box stays close and dry. This tests whether the two can be told apart |
| 3. Kat's range | The Kat lines below | Kat alone, each group as one take, three takes |

The five Ch 1 lines:

- Psych: "Are you frightened of spiders?"
- Kat: "Spiders?"
- Psych: "I need you to take care of some spiders."
- Kat: "What do you mean?"
- Psych: "I'll show you."

Kat's range:

- **Lapse (Ch 3):** "Like me." Two words that slip out. Quiet, no sadness played.
- **Level (Ch 3):** "I have to. It's my job. Let's wargame this."
- **Stubborn (Ch 5):** "No. Get another executioner." … "Please."
- **Anger (Ch 7), shorter and more exact, not louder:** "By you? You fucking narcissist. And what's this about combat wetware?"
- **Shock (Ch 13):** "Psych. Dead." … "Perimeter."

Directions:

- Psych: `[quiet, courteous, unhurried, an ordinary question]`
- Kat, "Spiders?": `[very quiet, half asleep, slow to start, as if she has not spoken for days]`.
- Kat, "What do you mean?": `[quiet, a little more awake, curious, a trace of warmth]`.
- She is at a low point here, but keep it small. Not sad, not tearful, not whispered.
- Her "Spiders?" may come back nearly flat. Don't reject it for that.
- Kat elsewhere: one or two plain words for each group. Start with less.

**Checks:** words, and speakers. Multi-speaker mode can swap voices while getting every word right. `who_voice.py` was trained on the old cast, so point it at solo audio of these voices first.

**Give me** one file per test, at one loudness, and a short report: what failed, pitch for each voice beside Box's, and cost.

**Stop 2. I choose Psych and Kat.** Then record the choices in `casting/psych.json` and `casting/kat.json` with my words, and add both to `docs/voice-registry.md`.

## Rules

- Each run goes in its own `takes/<date>-<label>/` folder with a manifest. Overwrite nothing.
- Voice ids go only in `casting/voices.local.json`.
- Keep recordings of real people out of this. Both voices are built from written briefs only.
- Don't commit or push until I ask.
