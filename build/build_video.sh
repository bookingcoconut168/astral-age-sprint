#!/usr/bin/env bash
# Assemble video.mp4 for Astral Age Sprint from the 8 generated shot images
# and the synthesised synth-pad audio.
# Each shot: 10 s of slow zoompan drift (alternating push-in / pull-out),
# hard cuts between shots, 1080x1920 H.264 yuv420p 24 fps + AAC stereo audio.
# Run from the entry work-dir root:  bash build/build_video.sh
set -euo pipefail
cd "$(dirname "$0")/.."
WORK="$(pwd)"
SHOTS="$WORK/build/shots"
TMP="$WORK/build/tmp"
mkdir -p "$TMP"

# 1) Audio (original synthesis, numpy)
cd "$WORK/build"
python3 make_audio.py
cd "$WORK"

# 2) One 10 s segment per shot (zoompan drift, alternating direction)
i=0
for n in 1 2 3 4 5 6 7 8; do
  if [ $((n % 2)) -eq 1 ]; then
    # odd shots: slow push-in 1.00 -> 1.12
    Z="1+0.12*on/239"
  else
    # even shots: slow pull-out 1.12 -> 1.00
    Z="1.12-0.12*on/239"
  fi
  ffmpeg -v error -y -loop 1 -framerate 24 -i "$SHOTS/shot-$n.webp" \
    -vf "scale=2160:3840,zoompan=z='$Z':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=24,format=yuv420p" \
    -t 10 -c:v libx264 -preset medium -crf 18 "$TMP/seg-$n.mp4"
  i=$((i+1))
done

# 3) Concat the 8 segments (hard cuts, no re-encode of picture beyond concat)
: > "$TMP/concat.txt"
for n in 1 2 3 4 5 6 7 8; do echo "file '$TMP/seg-$n.mp4'" >> "$TMP/concat.txt"; done
ffmpeg -v error -y -f concat -safe 0 -i "$TMP/concat.txt" \
  -i "$WORK/build/audio.wav" \
  -map 0:v -map 1:a -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -ar 48000 -ac 2 -shortest \
  -movflags +faststart "$WORK/video.mp4"

echo "=== video.mp4 ==="
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,codec_type,width,height,r_frame_rate,sample_rate,channels -of default=noprint_wrappers=1 "$WORK/video.mp4"
ls -la "$WORK/video.mp4"
