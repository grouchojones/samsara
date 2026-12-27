# Claude Code prompt: notes on the Prelude, Box Vic20 cut

Tom's voice won. These are small changes to that cut after long listening. My words:

> the opening sentences can be slightly faster. the creaminess is lovely but could be better led into.
> and Gor-gon-za. the stresss is on the gon

Change only these two things. Work from the full Prelude you built in `box-vic20`: its manifest, build and chosen recipe. Everything else stays as approved. There is one stop.

## 1. The opening

"The opening sentences" are the first four: "In the shadows of Jura…" to "…blowing down from the Freezer." The creaminess is the rich, soft quality of her voice. I want her to begin a touch quicker and lighter, then ease into it, so that she has fully settled by "Below the tumbling sky". Don't reduce the creaminess anywhere.

Make two versions:

| Version | What changes |
|---|---|
| A, edit only | Keep the performance. Shorten the rests between the first four sentences by about a quarter. The rest before "Her machines were called" stays |
| B, new performance | Also a new read of the first four sentences, about 5% faster than now, measured in words per second without rests |

For B:

- Generate the whole opening passage in one request, three takes, and use only the first four sentences. Recorded alone, they would come out cold.
- Use the approved recipe with speed raised slightly. Change only the cues on the first four sentences: lighter and more matter-of-fact at the start, easing towards the approved cue by the fourth. Don't use "bright", "quick" or "energetic".
- Join in the rest before "Her machines were called". Choose the take closest to the kept performance in pitch and level at the join, so that she doesn't sound like two people.
- No time-stretching. Gain only.

## 2. Gorgonza

The stress is on the second syllable: gor-GON-za. This replaces "Gor-gon-dza". The last syllable is a plain "za", as I wrote it, with no "d".

It comes once in the Prelude, in "Her name was Ke2, Ke2 Gorgonza d Atwusk'niges…". Record that whole sentence with the approved recipe, two takes of each:

| Try | Sent to Fish |
|---|---|
| 1 | `<\|phoneme_start\|>G AO0 R G AA1 N Z AH0<\|phoneme_end\|>` (remove the backslashes: they are only for this table) |
| 2 | `Gorgonza` |

Check that Ke2, d Atwusk'niges, Fluxor and Lhotse still sound as approved. Replace the whole sentence if a take gets every name right. Otherwise replace only the one word, cut in the gaps on either side of it.

After I choose, update "Gorgonza" in `direction/respell.json`, and in `direction/respell-eleven.json` if it exists.

## Rebuild

- Move everything after the opening earlier by the time saved. Keep the lengths of the later rests, the music entry before the title, and all levels.
- Move the wind and sea cues with her lines.
- Confirm that her voice is unchanged outside the edited spans, and that loudness and true peak match the current cut.
- Check the words on every new take and on the finished mix. Listen by measurement for clicks and level steps at each join.

## Give me

1. The opening three ways, at one loudness, with wind: the current cut, A, and B. Run each to the end of "…traced geometric patterns in the sand", so I hear the lead-in.
2. The name sentence: one take of each try, with the current one for reference.

Say how much faster each opening is, in seconds and per cent. You can't hear, so give measurements only.

**Stop. I choose the opening and the name.** Then build one full Prelude with both: WAV, MP3 and a new publish copy.

## Rules

- New run folders in `takes/`, each with a manifest. Don't overwrite the current cut.
- After I approve, log both changes in `docs/decisions.md` and `casting/box-vic20.json` with my words.
- Keep the Prelude text, audio and voice id out of the repo. Keep this file in `script/`.
- Don't publish, commit or push until I ask.
