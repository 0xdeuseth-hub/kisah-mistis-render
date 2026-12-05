#!/usr/bin/env python3
"""Karaoke word timing untuk Lentera (30 segmen) — adaptasi words_v2c.py (Babi Ngepet).
Model faster-whisper 'small' (sudah ter-cache), CPU int8, patch PyAV metadata_errors.
Align: label dari segNN.txt, timing dari hasil ukur. Output: vo/segNN-words.json
(dan segNN-words-RAW.json bila alignment gagal).
"""
import json, re, os, sys
import av as _av
_orig_open = _av.open
def _patched_open(*a, **k):
    k.pop("metadata_errors", None)
    return _orig_open(*a, **k)
_av.open = _patched_open
from faster_whisper import WhisperModel

BASE = "/home/hatch/workspace/folk-nusantara/lentera-terakhir/vo"
os.chdir(BASE)
model = WhisperModel("small", device="cpu", compute_type="int8")

def norm(w):
    return re.sub(r"[^a-zA-Z0-9\-]", "", w).lower()

def expected_words(text):
    t = text.replace("...", " ")
    return [w.strip(".,?") for w in t.split() if w.strip(".,?")]

def align(detected, expected):
    out = []
    j = 0
    for exp in expected:
        en = norm(exp)
        buf, start = [], None
        while j < len(detected):
            tok = detected[j]
            j += 1
            if start is None:
                start = tok["start"]
            buf.append(tok)
            if norm("".join(t["word"] for t in buf)) == en:
                out.append({"word": exp, "start": start, "end": buf[-1]["end"]})
                break
        else:
            return None, f"tidak bisa sejajarkan kata '{exp}' (sisa deteksi: {[t['word'] for t in detected[j:]]})"
    return out, "OK"

fails = []
for i in range(1, 31):
    seg = f"seg{i:02d}"
    txt = open(f"{seg}.txt", encoding="utf-8").read().strip()
    exp = expected_words(txt)
    segments, _ = model.transcribe(f"{seg}.mp3", language="id", word_timestamps=True)
    det = []
    for s in segments:
        for w in s.words:
            det.append({"word": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3)})
    words, status = align(det, exp)
    if words is None:
        print(f"{seg}: GAGAL {status} | deteksi={[t['word'] for t in det]}", flush=True)
        json.dump(det, open(f"{seg}-words-RAW.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        fails.append(seg)
        continue
    print(f"{seg}: {len(words)} kata, {status}", flush=True)
    json.dump(words, open(f"{seg}-words.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("WORDS DONE, gagal:", fails, flush=True)
