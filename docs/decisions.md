# Decisions

Dated log, newest first. The series bible holds the full running log for collaborators: https://claude.ai/artifact/C2vfDCBAAzhisNKK3VepGU. Add a line here for every decision that changes how the audio is made.

| Date | Decision | Source |
|---|---|---|
| 2026-12-13 | Episode 1 has no music from the cold open until the end. The theme first plays at the end of the episode, under an Amphetamine-style voiceover of the blurb (spec to come from Groucho). The title in the Prelude stays on wind and sea. "i agree. no music now to the end, then we will record an amphetamine-style voiceover the blurb." | Groucho |
| 2026-12-13 | Title slug take chosen: Box, `slug-box-d` take 2, recorded at speed 1.24 so the title keeps the Prelude's tempo. In Episode 1 it comes 7 s after the opening's last line, with wind rising in that pause ("i want the ear to linger on the wind and the sea"). "i'll keep opening-then-d-S1-t02". | Groucho |
| 2026-12-13 | In Episode 1 the title slug sits inside the Prelude: "this comes after the opening take. before the next vocal take". "the wind and sea is a continuation": the Prelude bed runs on under the title. Not yet settled: the pause before the title, the music, and whether this changes the bible's "no wind in the frame" for later episodes. | Groucho |
| 2026-12-13 | Intro slug: "Escape From Samsara. Book One of The Spiral Tribe. By Groucho Jones." over the theme, built like Amphetamine's Episode 1 credits. Box speaks it, which replaces the bible's proposal of Groucho in the Frame. The music for now is Amphetamine's theme, until Adrian picks a track. Both the CURTAIN and BED regions are to be tried. Spec: `docs/specs/intro-slug-v0.1.md`. "We have created an Ophelia Box voice in the new project. Allow the new project to add her voice." / "Let's try both". | Groucho |
| 2026-12-13 | Pronunciation: Skåligo = "SKAW-lee-go" (Scandinavian "aw"); Algoma'aa = "al-go-mah". Delivery: the doubled "a thousand kilometers" in the Prelude is deliberate (to go home she must go all the way round); Box gives the second slightly more weight, no swell. Spec v0.6.2 replaces v0.6.1. | Groucho |
| 2026-12-13 | Ep 1 title slug sits inside the Prelude, after "This was a wild place; they were wild machines." Adrian's music, then the director in the Frame voice: "Escape From Samsara. A Thousand Worlds novel, by Groucho Jones." Then back to Box. The treatment is copied from Amphetamine, from a spec the director is getting from that project. The Spiral Tribe (the trilogy) goes in the trailer and show notes. | Groucho |
| 2026-12-13 | Temp music: Adrian North's Amphetamine track "Gas Stop Prom Night" (https://soundcloud.com/adrian-north-749636347/gas-stop-prom-night), used with his permission, until he chooses this series' theme. | Groucho |
| 2026-12-13 | Pronunciation: Ke2 = "Kee-too", equal stress on both syllables, the same as Kitou (Japanese for "devil's head"). Reverses "Kay-two". The shared name is left as a mystery for new listeners, paid off in Ch 7 ("Sisters"). The Prelude line stays as written. Request respelling "Kee too" for both, so Fish never reads a digit. Any take that says "Kay-two" must be regenerated. Spec v0.6.1 replaces v0.6. | Groucho |
| 2026-12-13 | Prelude bed: the approved wind plus the sea (low swell raised 8 dB, a wash of breaking water after each crest, both dipping 3 dB under Box). No gull, in line with the sound bible. "1-sea-with-box.wav is stunning. we don't need the gull." (`takes/2026-12-13-prelude-sea-b`, `sound/prelude-wind/prelude_wind_sea.py`) | Groucho |
| 2026-12-13 | Box's voice found: the mythic opening made softer still, dreamy, a quieter presentation, after listeners' feedback; the accent unchanged. "i believe we have found her voice." Replaces the 12-12 opening as the reference take. | Groucho, listeners |
| 2026-12-12 | Prelude opening re-locked in a mythic register: Box as a mythic storyteller with a sparkling mind, soft Scottish burr. "beautiful. a cut." Replaces the first opening take. Her s sounds are fixed in the direction, never by processing. | Groucho |
| 2026-12-12 | Prelude wind: Amphetamine's moaning wind at its own low pitch, the sea kept far back. "1 is good wind." Replaces the v2 wind. | Groucho |
| 2026-12-12 | Box locked on Ashleigh for development, with two reference takes: the Prelude opening and the end scene. The takes win over the spec where they differ. Pace follows the thought; dreamy scenes sit low; drama is held in. Strandbeests = "strand-baysts". Spec v0.6 replaces v0.5. | Groucho |
| 2026-12-12 | Casting: Ashleigh, a Fish library voice ("middle-aged Scottish narrator, calm"), is Box's development voice, chosen from six Scottish library voices after round 2. Licence unresolved: nothing recorded in her voice is final until it is cleared (spec v0.5, section 17). | Groucho |
| 2026-12-12 | Box may be dreamy and airy: inward, as if remembering. Not vague, sleepy or mystical. Approach it in steps in the direction (spec v0.5, section 10). | Groucho |
| 2026-12-12 | Pronunciation: "d Atwusk'niges" is one word, "dat-whoosk-neesh". The d joins the name; it is not "Dee". Spec v0.5. | Groucho |
| 2026-12-12 | No steel in Box's voice. Soft, calm, highly intelligent. Touchstone: early Karen Gillan (ear only). Round 1 designed voices rejected. Spec v0.5 replaces v0.3.4. | Groucho |
| 2026-12-12 | The repo is public. The specs, the excerpts quoted in them and the project docs may be published. The novel text and the recording scripts stay local until ready, then go public. | Groucho |
| 2026-12-12 | Repo set up from the Amphetamine engineer's HANDOVER.md. Folder layout per its section 7. No pipeline code copied yet. | Groucho |
| 2026-12-12 | Order of play: 1) repo and docs, 2) Box voice design in Fish against spec v0.3.4, 3) the Prelude script in the Amphetamine format, then to production. | Groucho |
| 2026-12-12 | Episode format. Ep 1 opens cold on the Prelude, then title and trailer. Later episodes: title, chapter, trailer at the end. Full trailer in Eps 1 and 2. From Ep 3 a ten-second ident, then the theme's closing fragment. Ch 13 has no trailer: the full theme plays once, over a wind that cannot exist in space. | Groucho, producer |
| 2026-12-12 | Music: Adrian North picks one theme track from his catalogue. It runs as a bed and swells at the mixer's discretion. Groucho may mark pockets. A fixed fragment closes every episode. | Groucho |
| 2026-12-12 | The wind is a season-long motif, almost a character. Present in the Prelude and the desert sections; keens in space once, at the end of Ch 13. | Groucho |
| 2026-12-12 | Tom McCreery places the music bed and the wind moment to moment. The script fixes only the dramaturgical points. | Groucho |
| 2026-12-12 | Trailer v1 locked as text (`docs/scripts/trailer-v1.md`). Voiced by a fresh Fish clone of the author's own voice, made with permission. Not the Amphetamine clone. | Groucho |
| 2026-12-12 | Pronunciations: Zz = "Zee". Ke2 = "Kay-two" (reversed 2026-12-13). Jura = JOO-ra. Pronouns ze/hir = "zee"/"here". Full list in the narrator spec. | Groucho |
| 2026-12-12 | Box narrates from the future and knows everything, with no in-world mechanism. Her sources are Ke2, Slim and Hope. A few frame-breaking lines, written by the author, may name her sources; two or three in the season. | Groucho |
| 2026-12-12 | Box: age 41, soft Highland burr, timbre in her forties with younger energy. Steel by default, tenderness only in moments. Steel superseded the same day: see the soft, calm entry above. | Groucho |
| 2026-12-12 | Form: enhanced narration. Ophelia Box narrates close and dry; the cast voices the dialogue. | Groucho |
| 2026-12-12 | Novel: Escape From Samsara. The Water Bear deferred. | Groucho |

## Open

- One narrator for the whole book, or one per strand. Settle at the pilot.
- Episode length. Settle after the pilot.
