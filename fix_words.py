#!/usr/bin/env python3
"""Perbaiki 6 segmen Lentera yang gagal alignment faster-whisper (label salah dengar).
Preseden Babi Ngepet: label dibetulkan manual, timing hasil ukur TIDAK diubah.
- seg01: 'menyalah' -> 'menyala' (rename)
- seg08: 'lentirannya.' -> 'lenteranya' (rename)
- seg13: 'lantai'+'ranya,' -> 'lenteranya' (gabung, start/end dari kedua token)
- seg15: 'Sejak' -> 'Jejak' (rename)
- seg21: 'dibatuh' -> 'di'+'batu' (belah di titik tengah token)
- seg27: 'ditangan' -> 'di'+'tangan' (belah di titik tengah token)
Output: vo/segNN-words.json. Lalu verifikasi daftar kata == expected dari segNN.txt.
"""
import json, os, re, sys

BASE = "/home/hatch/workspace/folk-nusantara/lentera-terakhir/vo"
os.chdir(BASE)

def expected_words(text):
    t = text.replace("...", " ")
    return [w.strip(".,?") for w in t.split() if w.strip(".,?")]

def load_raw(seg):
    return json.load(open(f"{seg}-words-RAW.json", encoding="utf-8"))

def rename(seg, old, new):
    det = load_raw(seg)
    for t in det:
        if t["word"].strip(".,?").lower() == old.lower():
            t["word"] = new
            return det
    raise SystemExit(f"{seg}: token '{old}' tidak ketemu di {det}")

def merge(seg, i, new):
    det = load_raw(seg)
    a, b = det[i], det[i + 1]
    det[i:i + 2] = [{"word": new, "start": a["start"], "end": b["end"]}]
    return det

def split(seg, i, w1, w2):
    det = load_raw(seg)
    t = det[i]
    mid = round((t["start"] + t["end"]) / 2, 3)
    det[i:i + 1] = [
        {"word": w1, "start": t["start"], "end": mid},
        {"word": w2, "start": mid, "end": t["end"]},
    ]
    return det

def save(seg, det):
    exp = expected_words(open(f"{seg}.txt", encoding="utf-8").read().strip())
    got = [d["word"].strip(".,?") for d in det]
    if [g.lower() for g in got] != [e.lower() for e in exp]:
        raise SystemExit(f"{seg}: VERIFIKASI GAGAL got={got} exp={exp}")
    out = [{"word": e, "start": d["start"], "end": d["end"]} for e, d in zip(exp, det)]
    json.dump(out, open(f"{seg}-words.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"{seg}: OK {len(out)} kata (label dibetulkan, timing ukur)")

save("seg01", rename("seg01", "menyalah", "menyala"))
save("seg08", rename("seg08", "lentirannya", "lenteranya"))
save("seg13", merge("seg13", 1, "lenteranya"))
save("seg15", rename("seg15", "Sejak", "Jejak"))
save("seg21", split("seg21", 3, "di", "batu"))
save("seg27", split("seg27", 3, "di", "tangan"))
print("FIX DONE")
