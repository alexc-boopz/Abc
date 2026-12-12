# Kenji Shorts kit

Locked-in code and style for the Kenji anime YouTube Shorts series.

- `make.py`: Kenji character, palette, fonts, caption and badge styles, and the scene renderer (1080x1920, 30 fps). Set `OUT` to your scenes folder.
- `scenes.py`: Episode 1 (Part 1, day trading), the template for every new episode (`from make import *`).
- `audio.py`: generated music and sound effects. Edit `starts`, `END` and the hit times for each episode.
- `episodes.md`: log of every episode posted, so each new one continues the story.

Rules: a big hook in scene 1 (it doubles as the thumbnail), a new premise every episode, and an end card teasing the next part. Always include "not financial advice." in the description. Keep text out of the bottom 350 px and the right 150 px (`safe.py`, `--check`).

## Keep it fresh (from Part 30 on)

Parts 1 to 29 all used one shape: Kenji's scheme, DAY badges, a red-number fail, then Mochi accidentally wins and Kenji gets a humiliating job. Seen 29 times in a row, that pattern reads as templated (bad for viewers and for YouTube monetization). From Part 30, every episode picks one FORMAT from the list below and logs it in its episodes.md row as `[format: X]`.

Rotation rules:
- Never use the same format two posts in a row, and no format more than twice in any 7 posts.
- "Classic" at most 1 in every 4 posts.
- Mochi accidentally winning the ending: at most every other episode. Other endings: Kenji actually wins, the pigeon wins, mom wins, a cliffhanger, nobody wins, a callback to an old part.
- Vary the length (20 to 60 s; short formats should be short), the scene count, the hook style (question, number, quote, mid-action freeze, "POV:"), the palette and the music tempo. Don't reuse the same end-card wording twice in a row.
- New recurring bits are welcome (the pigeon, mom, Gerald the ex-mayor, Hana from Part 10), and callbacks to earlier parts reward regular viewers.

Formats:
1. Classic: scheme, DAY badges, fail, twist (the old shape).
2. Mochi's POV: told by Mochi in first-person captions ("day 3 of watching my human try to..."), from cat height; Kenji barely speaks.
3. Against the clock: "Kenji has 24 hours / 60 minutes to...", with a ticking timer badge instead of DAY badges and fast cuts. Best at 20 to 35 s.
4. Pigeon rivalry: Kenji vs the pigeon head to head; the pigeon wins, or both lose.
5. Kenji actually wins: everything goes right, then one small last-second twist (or none: he really wins, and Mochi is jealous).
6. Infomercial: a fake late-night ad for Kenji's product, "BUT WAIT, THERE'S MORE", fine print, a flashing price; ends with the product failing on air.
7. Tier list / ranking: Kenji ranks his past schemes (callbacks to old parts), Mochi re-ranks them with paw swipes.
8. You decide: ends on a two-choice cliffhanger ("A or B? comment"); the next part follows the more fun option.
9. Flashback: Kenji as a kid, or how he first met Mochi; softer and funnier, with no money angle.
10. Interview / documentary: talking-head shots of mom, the pigeon and Gerald describing Kenji's latest disaster, mockumentary style.
