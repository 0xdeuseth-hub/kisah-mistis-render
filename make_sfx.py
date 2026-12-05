#!/usr/bin/env python3
"""SFX tipis untuk Lentera — disintesis numpy, sengaja pelan (tekstur, bukan efek keras).
- sfx-ketukan.wav: 3 ketukan pintu (thump 70 Hz + klik), 1.3 detik
- sfx-ketukan-keras.wav: sama, lebih keras (shot 11)
- sfx-lentera-kedip.wav: buzz 120 Hz on/off cepat (lentera berkedip), 1 detik
- sfx-pintu-berderit.wav: derit pintu, sweep 320->170 Hz + tremolo, 1.5 detik
"""
import numpy as np, wave, os
BASE = "/home/hatch/workspace/folk-nusantara/lentera-terakhir"
SR = 44100

def save(name, audio):
    audio = np.clip(audio, -1, 1)
    pcm = (audio * 32767).astype(np.int16)
    with wave.open(os.path.join(BASE, name), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print("wrote", name, round(len(pcm) / SR, 2), "s")

def knocks(amp):
    total = 1.3
    out = np.zeros(int(SR * total))
    for t0 in [0.0, 0.45, 0.9]:
        s = int(t0 * SR)
        n = int(0.18 * SR); t = np.arange(n) / SR
        th = amp * np.sin(2 * np.pi * 70 * t) * np.exp(-t * 28)
        out[s:s + len(th)] += th
        cn = int(0.02 * SR)
        out[s:s + cn] += amp * 0.5 * np.random.randn(cn) * np.exp(-np.arange(cn) / (SR * 0.005))
    return out

save("sfx-ketukan.wav", knocks(0.8))
save("sfx-ketukan-keras.wav", knocks(1.0))

def flicker():
    total = 1.0; n = int(SR * total); t = np.arange(n) / SR
    gate = (np.random.rand(n // 2205 + 1).repeat(2205)[:n] > 0.4).astype(float)
    sig = 0.5 * np.sin(2 * np.pi * 120 * t) + 0.2 * np.sin(2 * np.pi * 240 * t)
    return 0.6 * sig * gate * np.exp(-t * 1.2)

save("sfx-lentera-kedip.wav", flicker())

def creak():
    total = 1.5; n = int(SR * total); t = np.arange(n) / SR
    f = 320 - 150 * (t / total)
    ph = 2 * np.pi * np.cumsum(f) / SR
    trem = 0.6 + 0.4 * np.sin(2 * np.pi * 7 * t)
    return 0.5 * np.sin(ph) * trem * np.sin(np.pi * t / total)

save("sfx-pintu-berderit.wav", creak())
print("DONE")
