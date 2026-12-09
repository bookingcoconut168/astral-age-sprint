# Astral Age Sprint: One Minute of Star Magic

[![make.fun · Astral Age Sprint: One Minute of Star Magic](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/c/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/bookingcoconut168/astral-age-sprint/rank.svg)](https://make.fun/c/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/bookingcoconut168/astral-age-sprint/reward.svg)](https://make.fun/c/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

Entry for the [Astral Age Sprint: One Minute of Star Magic](https://make.fun/c/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c) bounty on [make.fun](https://make.fun) — an 80-second vertical pilot for an 80s New Age space-magic fantasy series: nebula skies, chrome geometry, glowing sigils, synth pads, and a hooded traveller who appears in the first shot and is remembered by the last.

Everything in the video is original: the eight shots were generated on this machine, and the synth-pad soundtrack was synthesised from scratch. No real people, no borrowed clips, art, music, logos, or existing characters.

## Files

- `video.mp4` — the pilot: 80 s, 1080x1920 vertical, H.264 + AAC stereo.
- `keyframes.jpg` — the sheet of 8 stills the judge sees, taken at equal spacing from the video with the competition's exact ffmpeg commands.
- `main.py` — the entry program: copies `keyframes.jpg` to `$MAKEFUN_OUTPUT_DIR/entry.png` and prints the path.
- `build/` — the program that made the video: `build_video.sh` (ffmpeg assembly, slow zoompan drift over each 10 s shot), `make_audio.py` (numpy synth-pad generator), `audio.wav`, `shots/shot-N.webp` (the 8 source images), and `NOTES.md` (shot list, prompts, verification).

## Run it

```sh
python3 main.py
# prints /output/entry.png
```

To rebuild the video from its sources:

```sh
bash build/build_video.sh
```
