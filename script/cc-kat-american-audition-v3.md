# Claude Code prompt: audition an American Kat

This is an experiment. I want to hear Kat with a soft American accent, Midwestern or close to no accent at all, against the Kat we have. The Danish accent may become wearing over a season, most of all for listeners whose first language isn't English.

Kat and Ke2 are both Pursang, from different cultures. Ke2 is one of the first people of Fluxor, about two in a hundred, and she keeps the Nordic accent. Kat is of the new people, who came later on colony ships and are nearly everyone. Hers is the ordinary accent of her world. She doesn't know she has one.

Nothing changes until I choose. `kat-a`, the locked Chapter 1 and the published episode all stay as they are.

There are two stops. Wait for me at each one. Save this file in `script/`.

## Read first

- `casting/kat.json`: her recipe, her depth, and my words.
- `casting/ch1-locked.json` and `script/episodes/ch1-script-v4.md`.
- Fish's current docs for voice design, text to speech and pricing.

## What I want

Her accent should blend in. Her voice should not. She must never sound anodyne.

So she has a flaw in the voice itself: a little grain, or a catch. I said yes to this on 29 December. It is small. You notice it the second or third time she speaks. Waldo will have the same flaw, so that the two sound like family without sharing an obvious accent.

Her questions are blunt. She wants the answer and isn't trying to be liked.

## What we already know

- I am averse to nasal voices. Midwestern American drifts nasal, so this is the main risk.
- Fish's default American is bright, forceful and sounds like a call centre. The first Box voices failed that way.
- Kat was cast because "it has personality". An American voice with no personality loses, however easy it is on the ear.
- Fish's accent labels are no guide.
- "Level" and "plain" made Kat wooden.

## Step 1: two ways to get there

### Route 1: new voices

Use `pipeline/design.py` with a new file, `casting/kat-briefs-c.json`. Five briefs, settings p and q as before, `n` 2: 20 clips, 10 requests, about $0.10 at the price in `design.py`. Check the price first.

Preview line, the same one that found `kat-a`:

> What do you mean? They're alive. Why kill them? Get another executioner. Why do you need all those corridors anyway?

| Brief | Seed | Instruction |
|---|---|---|
| KI | 4221 | An American woman of twenty-three. Soft General American accent, hard to place. A low voice from the chest, open and rounded, not nasal, not bright, with a little grain at the edge. Quiet and private, dry. Talking to one person in a quiet room. Real conversation, not reading, not narrating. |
| KJ | 4222 | A young woman from the American Midwest, twenty-three. Light, soft Midwestern accent. Open vowels, a deep chest tone, not nasal. Her voice catches very slightly at the start of a phrase. Quick mind, few words. Talking to someone she does not know well. Not reading, not narrating. |
| KK | 4223 | American woman, early twenties. Neutral American accent. Contralto. Soft, dark, close, slightly grainy. Not nasal. |
| KL (left field) | 4224 | A young American woman who grew up on a remote farm and is not used to company. Soft rural Midwestern accent, very light. A low voice, a little rough from lack of use, not nasal. Amused, and trying not to show it. Talking to one person at night. Not reading, not narrating. |
| KM (left field) | 4225 | A young American woman from the northern plains. Soft, light accent. Low, from the chest, not nasal. A fine grain in the voice. Unhurried until something interests her, then quick. Dry, curious. Talking to one person. Not reading, not narrating. |

Never name or imitate a real person. Keep these words out of every brief and direction: tough, angry, broken, wild, fierce, sassy, perky, warm, friendly, confident, level, plain. For the flaw, keep out: husky, raspy, gravelly, smoky, hoarse. Fish would overdo them.

### Route 2: the Kat we have, with less accent

I like `kat-a`. Try keeping her and moving only the accent. Use the same preview line, three takes each:

1. `kat-a`, with her direction of 29 December. This is the control.
2. The same, with "soft General American accent" added in whatever way Fish's docs recommend.
3. The same, with "very light Danish accent, almost American" added.

Lower all three by her usual 2.5 semitones.

### Checks

- Words on every clip. Drop and count the ones that are wrong.
- Median pitch and range of every clip, beside Box, Psych and `kat-a`. Information only. Don't reject on it.
- Leave Route 1 at its natural pitch. If I like a voice and want it lower, I'll ask.

**Give me** one shuffled reel for Route 1 and one for Route 2, at one loudness, numbered, with start times. No opinions on the sound. Don't clean, de-click or repair any clip: the flaw is wanted.

**Stop 1. I choose up to two.** If none passes, don't start another round without me.

## Step 2: the audition

Save my choices as private voices, `kat-us-a` and `kat-us-b`. If I choose from Route 2, there is nothing to save: record the recipe. Then make the same three tests for each choice and for `kat-a` as she is now.

One voice in each request. Three takes of each. Use the same directions for every Kat, so that only the voice differs.

### Test 1. Chapter 1

The locked Section B, whole, with only Kat's lines changed:

- "Spiders? What do you mean, spiders?" with the small, nervous laugh first
- "Spiders." almost a whisper

Her direction of 29 December, and her position, levels and gaps as locked. Her usual depth is for `kat-a` only. Work on copies.

### Test 2. Two minutes of Kat

Chapter 1 gives her seven words, which is too few to tell whether a voice is wearing. These are her lines from the workshop in Chapter 3, talking to the ship. No Box, no ship, about 1.5 s between lines.

| Lines | The thought behind them |
|---|---|
| "Yes. What's it for?" / "Please." / "Why do I know that name?" / "Both?" / "He?" | Curious, and careful with someone powerful |
| "Like me." | It gets out before she can stop it |
| "Duty to who?" / "Forgive my stupidity. I don't know the difference." / "Is it so obvious?" | Caught out, a little stung |
| "Alright, what's the difference?" / "Without asking?" / "No?" | Changing the subject |
| "Because the higher the fewer?" | A Pursang puzzle she has known since she was small. She smiles in spite of herself |
| "Who's in charge of you then?" / "Please, explain?" / "How can you not be?" / "I don't know what that means." / "Mine can't?" | Trying to follow, and refusing to pretend |
| "Is it really a choice if you've already made it?" / "I'm not liking this game." | She has seen the trap |
| "What if he doesn't want to wake up?" / "Why?" | She means herself |

### Test 3. Range

| Lines | Direction |
|---|---|
| "I have to. It's my job. Let's wargame this." (Ch 3) | closing the subject |
| "By you? You fucking narcissist. And what's this about combat wetware?" (Ch 7) | quiet at first, exact, furious |
| "Psych. Dead." … "Perimeter." (Ch 13) | the shock, then the training takes over |

**Checks:** words and speakers on every take.

**Give me** one file for each test and each Kat, all at one loudness, named by number, with the key in the manifest. A short report: what failed, pitch beside Box, and cost.

**Stop 2. I choose:** the new Kat, or the Kat we have. If the new one wins, record her in `casting/` with my words. Don't rebuild or republish Chapter 1. That is a separate decision.

## What I will listen for

- Is she someone, or is she anyone?
- Is the flaw there, and is it small enough to live with for a season?
- Do her questions sound polite? They shouldn't.
- Is she nasal, bright or selling something?
- Next to Box, do I know at once who is speaking?
- After two minutes, do I want more of her?

## Rules

- Each run goes in its own `takes/<date>-<label>/` folder with a manifest. Overwrite nothing.
- Voice ids go only in `casting/voices.local.json`.
- Don't commit or push until I ask.
