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

## What works (research, 2026-12-14). Every new episode follows this.

Our own YouTube Analytics (Windsor, Parts 1-29, data to Dec 14) is the evidence; vendor blogs mostly disagree with each other and cite nothing.
- Views are tiny (0-259 per Short, avg ~70) and falling. 1,680 of ~1,820 views came from the Shorts feed, but only 449 (27%) were "engaged views": about 3 in 4 feed viewers swipe away in the first seconds. The first frame is the whole battle.
- Retention on our best three (Parts 3, 6, 7): ~100% until 8% of the video, then a cliff to ~50% by 13% (about seconds 5-8 of a 60 s Short). That is exactly where old episodes left the hook for a setup scene. Average view duration was 12-24 s no matter how long the video was.
- Best titles were concrete and self-contained: "His boss is a cat. His OWN cat." (259), "He rented out his own bathtub for $500" (160), "He put his rent into a coin named after his cat" (145). Part 7 (raised $20M for an AI that was just him) kept the most viewers (41%).

Rules from that:
1. Frame 1 = a face + motion + one 3-6 word line. Never a title card, logo or "PART N". Start mid-action (something flying, slamming, falling). Turn off the white flash in scene 0 (`fx=dict(flash=False)`) and the headline pop (`pop=False`) so the first frame is fully drawn. `make.py` supports moving sprites: an item with `to=(x, y)`, `mt` (seconds) and `until` (seconds); mark picture-only items `sprite=True` so `check_safe` skips them.
2. No setup scene. The premise is in the first line; the first joke lands before 4 s and another inside 5-8 s; a new beat every ~2 s.
3. Length 18-30 s (median of 46 animated Shorts over 60M views: 16 s for character comedy, 40 s for story/jokes, per cleancapture.co.uk/animated-shorts-hook-study). Our viewers give us ~15-20 s.
4. Stand-alone for strangers: most viewers are not subscribers. Callbacks are a bonus, never needed to get the joke. No "Part N" in the title or hook; keep "Follow for Part N+1" in the description.
5. Loop: the last shot matches the first (same set, same framing) and the music doesn't fade to silence, so a replay feels continuous.
6. End on a comment prompt (a choice, a question). The "You decide" format does this naturally.
7. Less text: one short caption per beat, big. Speech bubbles over paragraphs.
8. Titles: a concrete, visual situation with a twist in under 50 characters, no "Part", one emoji max.
9. YouTube's July 2026 inauthentic-content update names "characters put in the same situation over and over again with the same outcome" as non-monetizable (tubefilter.com, 2026-07-13). Keep rotating formats AND outcomes; never reuse a script shape with words swapped.
10. When the Windsor YouTube data for newer parts arrives (it lags ~3 days), compare engaged_views/views and the retention curve of Part 36 against Parts 30-35 and note what changed here.

"You decide" episodes: before making the next part, read the comments on the vote video (Windsor connector "youtube", fields comment_video_id, comment_text, date range since it was posted) and follow the option with more votes; with no votes, pick the funnier one and say "you didn't vote, so Mochi picked" in the hook.

## Music (from Dec 14): use kit/music.py

`music.py` renders real General MIDI instruments (glockenspiel, celesta, music box, pizzicato strings, tuba, brass, strings, timpani, drums) with reverb, plus synthesized sound effects. It installs its own renderer (`tinysoundfont`) on first use and needs a General MIDI .sf2 file (`/usr/share/sounds/sf2/TimGM6mb.sf2`). Use it for every new episode instead of hand-made numpy synths: build a `music.Mix(end)`, add `cue(tune, t0, t1, style=..., bpm=..., minor=...)` sections at the scene starts, `sting()` accents on the jokes (ding, sad, fanfare, chime, question), `sfx()` hits and `bed()` ambience, then `save(path)`. Styles: jolly, musicbox, tension, triumph, sneaky. Change tune, style and tempo per section to follow the story, and vary them episode to episode. See ep36.py for an example. Run `python3 music.py` for a demo of every tune.

Only public-domain melodies (published before 1929) go in `CAROLS`: Jingle Bells, Deck the Halls, We Wish You a Merry Christmas, Carol of the Bells (Shchedryk), Silent Night, God Rest Ye Merry Gentlemen, Joy to the World. Original melodies are welcome too. Never add a modern song (Rudolph, Frosty, Jingle Bell Rock, All I Want for Christmas, Last Christmas, Let It Snow, Feliz Navidad, etc.): YouTube's Content ID would claim or mute the video.

## Holiday season (Dec 14 to Dec 26)

Every episode made between Dec 14 and Dec 26 is a Christmas episode: snow (`fall` layers, see `rain_items` in ep36.py), lights, a Santa hat on Mochi (`santa_hat` in ep36.py), a holiday premise (gifts, Secret Santa, the Christmas tree, ugly sweaters, cookies for Santa, New Year's resolutions after the 25th), and a carol-based score. Still follow the format rotation and every rule in "What works". Plan a special for the 11:30 slot on Dec 25 (Kenji tries to give Mochi the perfect gift; feel-good ending). From Dec 27 go back to normal themes.

## Animation (from Part 36): use kit/anim.py for every new episode

Parts 1-35 were still pictures that zoom and shake (`make.py`, `run_ep.py`). From Part 36 every episode is animated frame by frame with `anim.py` (skia; it installs `skia-python` itself on first import). Do not make new episodes with make.py/run_ep.py; keep them only to re-render old parts.

What it gives you (see ep36.py for a full episode):
- Rigged characters, redrawn every frame: `Human(KENJI | MOM | GERALD | HANA, x, y, s)`, `Cat(...)` (Mochi; `hat="santa"|"crown"`, `acc=("tie","glasses","scarf")`), `Pigeon(..., mask=True)`. They breathe, blink, sway, and have bendy rubber-hose arms and legs.
- Direct them with `.at(t, x=, y=, s=, move=secs, walk=secs, talk=secs, hide=secs, pose=, expr=, flip=)`. Human poses: idle, hips, cheer, wave, shrug, point, hold, facepalm, think, cold, panic, type, present, beg, phone. Human expressions: neutral, joy, smile, smug, shock, sad, worried, angry, shout, intense, sleep. Cat expressions: neutral, smug, stare, happy, sleep, shock. `look` tracks set eye direction. `prop` draws something in a human's hands (see `phone_in_hand`).
- `Prop(f, x, y, s)` for any object drawn by `f(cv, t)`. Animate it by giving `x.k`, `y.k`, `rot.k` keyframes (thrown objects, flying boxes, slamming doors).
- Backgrounds are layers `[(parallax, fn), ...]`: sky, stars, moon, clouds, skyline, house (lights, wreath, snow roof), lamp_post (light cone), room (interior with window), xmas_tree, string_lights, ground, snow_piles, plus `Snow(...)` and `Rain(...)` particles (put a `near=True` Snow in `fg` too, for depth).
- `Cam((x, y, zoom), (x, y, zoom), shake=(t0, t1, px))` moves the camera through each scene. Text overlays are the same XS/CS/BS/TS items as before (safe-zone checked).
- `python3 epN.py --check --more` writes a contact sheet (two frames per scene). `anim.still(scene, t, path)` saves one frame. A 20 s episode renders in about 1.5 minutes.

Rules: something must move in every shot (a walk, a gesture, a talk, a prop flying, the camera). Keep faces big, which means character scale 0.45-0.6 for full body and about 1.0 for close-ups. Use 2-3 sets per episode with real depth (sky, far, mid and ground layers). Check frame 1 with `anim.still(scenes[0], 0, ...)`: eyes open, headline full-size (`pop=False`), characters mid-action.

## Never miss a slot (user request, Dec 14)

Keep posting every slot. Since Dec 14 that means every 2 hours, day and night (00:30, 02:30, ... 22:30 New York time, 12 a day), one episode per run. The new animation, music and research rules must never delay or skip a post:
- If anim.py or music.py fails (install error, crash) and a quick fix doesn't work, make the episode with the old make.py/run_ep.py pipeline and its numpy audio instead, post it on time, and note "fallback renderer" in the episode log row.
- For a "You decide" follow-up, read the votes, but don't wait for them. With no votes, pick the funnier option and say so in the hook.
- Keep scripts within the 18-30 s target so rendering stays fast (about 1.5 minutes for 20 s).
- The only acceptable reason to miss a slot is that both free upload routes are out of quota. Leave the episode unposted for the next run, as before.

## Story experiment (user request, Dec 15): Parts 56 and 57

The user asked to try slower, deeper stories for the next couple of posts: keep the Christmas mood, very intriguing hooks, slower pacing, smoother animation, 4K. Parts 56 and 57 are that test, already rendered and in `videos/`; runs just post them like any unposted Part. **From Part 58 on, go back to the normal rules above** (18-30 s, 1080p, 30 fps) unless the user says to continue. Part 58 can still pay off Part 55's vote (who ate the cookies).

How they were made (reuse this when the user wants more story episodes):
- Format name: `[format: Story / mystery]`. One mystery question in frame 1, one reveal, one kind ending. About 55 s, 10-11 shots of 4.5-6 s, one short thought per caption, at least 1.5 s of reading time each, and the reveal line on screen longest.
- `smooth_mode()` at the top of epN.py: slow eased poses, real eyelid blinks, fluid keyframes. `SUB([...], t, y, until, size, color)` = vector captions that fade (sharp in 4K). `Cam(..., ease=False)` gives a steady drift.
- `run_hq("epN", scenes, score)` renders 2160x3840 at 60 fps with dissolves between scenes (`scene.xf` = seconds). It takes about 14 minutes on 2 cores, so it does NOT fit safely inside a normal 25-minute run: render story episodes ahead of time. Keep the file under 95 MB (GitHub's limit is 100 MB); `crf=22` gives about 1 MB per second.
- Calm music: musicbox style at 58-90 BPM with a soft wind bed, and few sound effects.
- If an upload route rejects a 4K file for its size, make a smaller copy (`ffmpeg -i in.mp4 -vf scale=1080:1920 -c:v libx264 -crf 18 -c:a copy out.mp4`), push it over the same videos/ path and post that rather than missing the slot.

How to judge it: when Windsor's retention data for Dec 16 arrives (about 3 days later), compare engaged_views / views, average_view_duration (seconds, not only percent, because these are twice as long), likes and comments of Parts 56-57 with Parts 50-55, and write the result here.

Also fixed on Dec 15: the sad/worried and angry/shout eyebrows in anim.py were swapped. All later episodes get the right ones.
