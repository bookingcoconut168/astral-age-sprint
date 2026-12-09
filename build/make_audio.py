#!/usr/bin/env python3
"""Synthesise an ORIGINAL 80-second synth-pad track for Astral Age Sprint.

No samples, no borrowed music: every sound is computed here with numpy.
Layered detuned pads over a slow 4-chord progression (Am9 - Fmaj7 - Cmaj7 - G6,
20 s per chord), a gentle pentatonic arpeggio, and a high shimmer layer.
Output: 16-bit stereo WAV, 48 kHz, 80.0 s, with fade in/out.
"""
import numpy as np

SR = 48000
DUR = 80.0
N = int(SR * DUR)
t = np.arange(N) / SR

# Chords: (name, [frequencies Hz]) — 20 s each
CHORDS = [
    ("Am9",   [110.00, 130.81, 164.81, 196.00, 246.94]),
    ("Fmaj7", [ 87.31, 110.00, 130.81, 164.81, 220.00]),
    ("Cmaj7", [130.81, 164.81, 196.00, 246.94, 329.63]),
    ("G6",    [ 98.00, 123.47, 146.83, 164.81, 293.66]),
]
CHORD_LEN = DUR / len(CHORDS)

rng = np.random.default_rng(20261209)

def pad_voice(freq, detune_cents, amp, phase):
    """One detuned oscillator with a slow breathing tremolo."""
    f = freq * 2 ** (detune_cents / 1200.0)
    lfo = 0.85 + 0.15 * np.sin(2 * np.pi * 0.07 * t + phase)
    # sine fundamental + soft 2nd harmonic for warmth
    return amp * lfo * (np.sin(2 * np.pi * f * t + phase)
                        + 0.25 * np.sin(2 * np.pi * 2 * f * t + phase * 2))

mix = np.zeros(N)

for ci, (name, freqs) in enumerate(CHORDS):
    start = int(ci * CHORD_LEN * SR)
    end = int((ci + 1) * CHORD_LEN * SR) if ci < len(CHORDS) - 1 else N
    seg = slice(start, end)
    seg_t = t[seg] - t[start]
    seg_len = end - start
    # 3 s crossfade envelope per chord (smooth in/out)
    env = np.ones(seg_len)
    fade = int(3.0 * SR)
    env[:fade] = 0.5 - 0.5 * np.cos(np.pi * np.arange(fade) / fade)
    env[-fade:] = 0.5 + 0.5 * np.cos(np.pi * np.arange(fade) / fade)
    chord = np.zeros(seg_len)
    for fi, f in enumerate(freqs):
        for det in (-4, 0, 4):
            chord += pad_voice(f, det, 0.11, phase=fi * 1.3 + det * 0.4)[seg]
    mix[seg] += chord * env

# Gentle pentatonic arpeggio (A minor pentatonic, deterministic pattern)
PENTA = [220.00, 261.63, 293.66, 329.63, 392.00, 440.00, 523.25, 587.33]
step = 0.5  # one note every 0.5 s
n_steps = int(DUR / step)
for s in range(n_steps):
    f = PENTA[rng.integers(0, len(PENTA))]
    st = int(s * step * SR)
    ln = int(1.8 * SR)
    en = min(st + ln, N)
    tt = np.arange(en - st) / SR
    note_env = np.exp(-tt * 2.2) * (1 - np.exp(-tt * 60))
    note = np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2 * f * tt)
    mix[st:en] += 0.10 * note * note_env

# High shimmer: slow beating sine cluster an octave+ above the pad
for f in (880.0, 1108.7, 1318.5):
    shimmer = 0.03 * np.sin(2 * np.pi * f * t) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.11 * t + f))
    mix += shimmer

# Master fades: 2 s in, 5 s out
fi = int(2.0 * SR)
mix[:fi] *= 0.5 - 0.5 * np.cos(np.pi * np.arange(fi) / fi)
fo = int(5.0 * SR)
mix[-fo:] *= 0.5 + 0.5 * np.cos(np.pi * np.arange(fo) / fo)

# Normalise to -3 dBFS peak, write stereo (right channel = 8 ms delayed copy for width)
peak = np.max(np.abs(mix))
mix = mix / peak * 0.707
delay = int(0.008 * SR)
right = np.roll(mix, delay)
right[:delay] = 0.0
stereo = np.stack([mix, right], axis=1)
pcm = (np.clip(stereo, -1, 1) * 32767).astype(np.int16)

import wave
with wave.open("audio.wav", "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print(f"wrote audio.wav: {DUR:.1f}s, 48kHz stereo, peak normalised to -3 dBFS")
