# Astral Age Sprint — build notes

Competition: `u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c`
("Astral Age Sprint: One Minute of Star Magic"), $2, FREE.
Built 2026-12-09 on this machine by the production coordinator.
Everything original: images generated with Muse's image-generation tool,
audio synthesised from scratch with numpy — no borrowed clips, art, music,
logos, real people or existing characters.

## Deliverables (work-dir root)

- `video.mp4` — 41,742,786 bytes (39.8 MiB), 80.000 s, 1080x1920, H.264 yuv420p,
  24 fps, 1920 frames, AAC stereo 48 kHz 192 kb/s. Well under the 100 MiB cap.
- `keyframes.jpg` — 496,411 bytes, exactly 1004x886, built with the competition's
  exact sheet commands (see below). Under the 1,048,576-byte gate cap.
- `build/` — this program: `build_video.sh` (assembly), `make_audio.py`
  (audio synthesis), `audio.wav`, `shots/shot-N.webp` (source images), `NOTES.md`.

## Shot list (8 shots x 10 s; sheet samples at 5, 15, 25, 35, 45, 55, 65, 75 s)

| # | Time | Shot |
|---|------|------|
| 1 | 00:00–00:10 | Traveller on a chrome ridge under a huge pastel nebula, turning to camera |
| 2 | 00:10–00:20 | Traveller walking a glowing sigil path above pink/violet clouds |
| 3 | 00:20–00:30 | Giant chrome pyramid rising, sigils igniting; traveller gazing up |
| 4 | 00:30–00:40 | Traveller raising a blazing golden orb, light bursting |
| 5 | 00:40–00:50 | Traveller reaching toward glowing constellation star-whales, chrome spheres |
| 6 | 00:50–01:00 | Traveller crossing a crystal bridge over a nebula sea |
| 7 | 01:00–01:10 | Colossal sigil gate opening, white-gold light pouring through |
| 8 | 01:10–01:20 | Traveller silhouetted against a dawn nebula, looking back at camera — bookend of shot 1 |

The hooded traveller is the same character in every shot (same violet-teal
iridescent cloak, hood up, face in soft shadow, small glowing golden sigil on
the chest). Shot 1 and shot 8 are deliberate bookends (same chrome ridge,
same pastel nebula sky, dawn light in shot 8).

## Image prompts (verbatim character description reused in every prompt)

Character block used in all 8 prompts:
> "a lone hooded traveller in a flowing iridescent violet-teal cloak, hood up,
> face in soft shadow, a small glowing golden sigil on the chest"

Style block used in all 8 prompts:
> "Vertical 9:16 portrait composition, bright saturated 1980s New Age airbrush
> fantasy poster art ... vivid saturated colours, airbrushed 80s fantasy
> paperback cover style, sharp, clean, no text, no watermark."

Per-shot scenes (full prompts are the text above plus the scene clause):
1. "...stands on a gleaming chrome ridge and turns toward the camera, cloak
   billowing. Behind them a huge pastel nebula sky in pink, violet and
   turquoise with sparkling stars and a glowing crescent moon. Chrome geometric
   rocks, glowing runes on the ground, radiant light..."
2. "...walks along a glowing golden sigil path floating above a sea of pink and
   violet clouds. The path is made of luminous magical runes and geometric
   patterns. Chrome pyramids float in a bright turquoise nebula sky..."
3. "...stands small in the foreground gazing up as a giant chrome pyramid rises
   from a glowing nebula sea, its surface igniting with bright golden sigils
   and runes. Brilliant pink, violet and turquoise nebula sky full of stars,
   beams of light, floating crystals..."
4. "...raises both arms holding a blazing glowing orb of golden light that
   bursts into radiant beams and sparks. The traveller stands on a chrome
   platform above a swirling pink and turquoise nebula, constellations and
   glowing sigils swirling around..."
5. "...reaches out toward giant glowing star whales made of constellations
   swimming through a bright pink and turquoise nebula sky. Floating chrome
   spheres orbit around, sparkling stars, golden sigils glowing in the air..."
6. "...crosses a glowing crystal bridge arching over a vast sea of pink, violet
   and turquoise nebula clouds. The bridge sparkles with light, chrome pillars
   and floating crystals around, a huge radiant sun and stars above..."
7. "...stands before a colossal glowing sigil gate of chrome and gold that
   swings open, brilliant white-gold light pouring through and bathing the
   scene. Pink and violet nebula sky, floating chrome rings, sparkling stars,
   glowing runes..."
8. "...silhouetted against a glorious dawn nebula of rose pink, gold and
   turquoise, looking back over their shoulder at the camera, the golden chest
   sigil glowing brightly. The traveller stands on the same gleaming chrome
   ridge under the huge pastel nebula sky as the opening scene..."

All 8 source images are 1152x2048 (9:16) WebP, generated 2026-12-09, in
`build/shots/shot-N.webp` (the `media-generation-*.webp` files are the same
images under their original tool-assigned names; the `*.json` sidecars are the
generator's metadata).

## Audio synthesis (`build/make_audio.py`)

- numpy only. 80.0 s, 48 kHz, 16-bit stereo WAV (`build/audio.wav`, 15,360,044 B).
- Chord progression, 20 s per chord: Am9 – Fmaj7 – Cmaj7 – G6. Each chord is
  5 notes x 3 detuned oscillators (-4 / 0 / +4 cents), sine + soft 2nd harmonic,
  slow 0.07 Hz breathing tremolo, 3 s raised-cosine crossfades between chords.
- Pentatonic arpeggio: A-minor pentatonic notes (220–587 Hz), one note every
  0.5 s, deterministic seed 20261209, exponential decay envelope.
- High shimmer: 880 / 1108.7 / 1318.5 Hz sines with a slow 0.11 Hz swell.
- Master: 2 s fade-in, 5 s fade-out, peak normalised to -3 dBFS; right channel
  is the left delayed 8 ms for stereo width.
- Verified in the final MP4: `volumedetect` mean_volume -17.2 dB, max_volume
  -3.0 dB (real audible audio, not silence).

## Video assembly (`build/build_video.sh`)

Per shot (10 s, 24 fps): slow zoompan drift over the 1152x2048 still,
scaled via 2160x3840 to 1080x1920 — odd shots push in (zoom 1.00 -> 1.12),
even shots pull out (1.12 -> 1.00) — so every shot genuinely moves for its
full 10 s (verified: frames at t=5 s and t=9.5 s differ, different md5).
Segments are concatenated with hard cuts (no crossfades, so each shot plays
its full 10 s), then the WAV is muxed as AAC 192 kb/s stereo.

```bash
# per shot (n = 1..8, Z = push-in or pull-out expression)
ffmpeg -v error -y -loop 1 -framerate 24 -i build/shots/shot-$n.webp \
  -vf "scale=2160:3840,zoompan=z='$Z':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=24,format=yuv420p" \
  -t 10 -c:v libx264 -preset medium -crf 18 seg-$n.mp4
# concat + audio
ffmpeg -v error -y -f concat -safe 0 -i concat.txt -i build/audio.wav \
  -map 0:v -map 1:a -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -ar 48000 -ac 2 -shortest -movflags +faststart video.mp4
```

## Sheet commands (competition-exact, run from work-dir root)

```bash
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 video.mp4)
for i in 0 1 2 3 4 5 6 7; do
  T=$(awk -v i=$i -v d="$D" 'BEGIN { printf "%.3f", (i + 0.5) * d / 8 }')
  ffmpeg -v error -y -ss "$T" -i video.mp4 -frames:v 1 \
    -vf "scale=248:441:force_original_aspect_ratio=decrease,pad=248:441:(ow-iw)/2:(oh-ih)/2:black" still-$i.png
done
ffmpeg -v error -y -i still-%d.png -vf "tile=4x2:padding=4:color=black" -frames:v 1 -q:v 3 keyframes.jpg
```
`still-*.png` files were deleted after the sheet was built (not in the repo).

## ffprobe verification (video.mp4)

```
index=0  codec_name=h264  codec_type=video  width=1080  height=1920
         r_frame_rate=24/1  avg_frame_rate=24/1  duration=80.000000
index=1  codec_name=aac   codec_type=audio  sample_rate=48000  channels=2
         duration=80.000000
duration=80.000000  size=41742786  bit_rate=4174278
nb_read_frames (video) = 1920
```
Duration 80 s (within 30–90 s), 1080x1920 vertical, H.264 + AAC audio present,
39.8 MiB (< 100 MiB).

## QC — visual inspection of keyframes.jpg (2026-12-09, read directly)

- All 8 stills bright and saturated; no black, dark, empty or duplicated frames.
- The traveller is visible in every still, in the violet-teal cloak with the
  glowing golden chest sigil (shot 3's traveller is smaller, in the lower
  foreground gazing up at the pyramid — still clearly recognisable).
- No text, no watermark, no glitches, no stretched/squashed frames.
- Shot 1 opens strong (traveller large, turning to camera, crescent moon);
  shot 8 bookends it (same ridge/nebula, dawn light, looking back).
- Note: shot 1 has small decorative rune-like glyphs on the chrome ridge in
  the lower left — abstract sigil ornament, not readable words.
