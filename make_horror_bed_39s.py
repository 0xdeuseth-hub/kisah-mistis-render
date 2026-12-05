#!/usr/bin/env python3
"""Horror music bed, 123s, for Rumah di Ujung Gang V5.
Dark, tense, NOT soothing. Replaces the gentle Am-F-C-G pad.
- Low dissonant drone: 55 Hz + 58.27 Hz (dissonant beating), slow detune drift,
  plus 27.5 Hz sub.
- Slow swells (LFO ~0.05 Hz) and a slow overall tension swell.
- Thin high dissonant tone ~1100 Hz, pulsing slowly, in sparse bursts.
- Sparse low piano-like strikes (decaying harmonics) at irregular times.
Output: music-bed-39s-horor.wav, stereo 44.1kHz, peak ~0.5.
"""
import numpy as np, wave, os

BASE = "/home/hatch/workspace/folk-nusantara/lentera-terakhir"
SR = 44100
TOTAL = 39
t = np.arange(int(SR * TOTAL)) / SR
audio = np.zeros_like(t)

# ---- 1. low dissonant drone: 55 + 58.27 Hz with slow detune drift ----
drift = 0.3 * np.sin(2 * np.pi * 0.03 * t)  # +-0.3 Hz wander over ~33 s
phase1 = 2 * np.pi * np.cumsum(55.0 + drift) / SR
phase2 = 2 * np.pi * np.cumsum(58.27 - drift) / SR
drone = 0.55 * np.sin(phase1) + 0.55 * np.sin(phase2)
drone += 0.30 * np.sin(2 * np.pi * 27.5 * t)          # sub
drone += 0.12 * np.sin(2 * np.pi * 110.0 * t + 0.7)   # faint octave
# slow swell: 20 s breathing + slow overall rise toward the end
swell = 0.75 + 0.25 * np.sin(2 * np.pi * 0.05 * t - 1.2)
swell *= 0.85 + 0.15 * (t / TOTAL)
audio += drone * swell

# ---- 2. thin high dissonant tone ~1100 Hz, sparse slow-pulsing bursts ----
# bursts (start, duration): eerie shimmer, low level
bursts = [(18, 6), (44, 5), (71, 7), (97, 6), (114, 5)]
for start, dur in bursts:
    m = (t >= start) & (t < start + dur)
    tt = t[m] - start
    env = np.sin(np.pi * tt / dur) ** 2  # smooth in/out
    trem = 0.6 + 0.4 * np.sin(2 * np.pi * 0.8 * tt)  # slow pulse
    audio[m] += 0.10 * env * trem * np.sin(2 * np.pi * 1100 * tt)
    audio[m] += 0.05 * env * trem * np.sin(2 * np.pi * 1165.4 * tt)  # dissonant neighbour

# ---- 3. sparse low piano-like strikes (decaying harmonics) ----
def strike(tt, f0, amp=0.5):
    out = np.zeros_like(tt)
    for h, a in [(1, 1.0), (2, 0.5), (3, 0.28), (4, 0.15), (5, 0.08)]:
        out += a * np.sin(2 * np.pi * f0 * h * tt)
    out *= np.exp(-tt * 1.6)  # decay
    return amp * out

strikes = [(12, 55.0), (33, 51.9), (47, 58.27), (68, 49.0), (89, 55.0), (104, 51.9), (117, 58.27)]
for start, f0 in strikes:
    m = (t >= start) & (t < start + 6)
    audio[m] += strike(t[m] - start, f0, amp=0.45)

# ---- fades + normalize ----
fade = int(SR * 1.0)
audio[:fade] *= np.linspace(0, 1, fade)
audio[-fade:] *= np.linspace(1, 0, fade)
audio /= np.max(np.abs(audio))
audio *= 0.5
pcm = (audio * 32767).astype(np.int16)
stereo = np.column_stack([pcm, pcm])
out = os.path.join(BASE, "music-bed-123s-horor.wav")
with wave.open(out, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(stereo.tobytes())
print("horror bed written", out, os.path.getsize(out), "bytes")
