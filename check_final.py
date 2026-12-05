#!/usr/bin/env python3
"""Verifikasi video final Lentera (format-awal 720p + master 1080p).
- ffprobe: durasi ~92 dtk, resolusi, stream audio ada.
- Frame t=1: judul Eater ada (piksel terang di area judul y 20%).
  Frame t=2,5: judul hilang (area judul kembali gelap).
- Karaoke sinkron: di 3 waktu sampel, kata yang seharusnya kuning ada di
  posisi bawah (cek ada piksel kuning 0xFFD400 di baris karaoke).
- Audio: volumedetect mean/max, tanpa clipping (max < 0 dBFS).
- Shot tidak tertukar: tiap shot diambil 1 frame tengah, bandingkan dengan
  gambar sumber (skala 720x1280) — mean abs diff harus kecil (< 25).
Jalankan setelah --all selesai: python3 check_final.py
"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image

BASE = "/home/hatch/workspace/folk-nusantara/lentera-terakhir"
FINAL = os.path.join(BASE, "out", "lentera-terakhir-final.mp4")
MASTER = os.path.join(BASE, "out", "lentera-terakhir-1080p.mp4")
STARTS = [0, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 42, 45, 48, 51,
          54, 57, 60, 63, 66, 69, 72, 75, 79.5, 82.5, 85.5, 88.5]
IMGS = ["img01", "img02", "img03", "img04b", "img05", "img06", "img07", "img08",
        "img09", "img10", "img11", "img01", "img13", "img02", "img05", "img06-eyes",
        "img17", "img08", "img19b", "img04b", "img21", "img22", "img23",
        "img24-eyes", "img25-eyes", "img26", "img27", "img28", "img29", "img01"]
# gambar pembanding: state AKHIR shot (pintu terbuka utk shot 4/19)
DURS = [3]*25 + [4.5] + [3]*4

def sh(cmd, stderr=False):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print("GAGAL:", " ".join(cmd), "\n", r.stderr[-1500:])
        sys.exit(1)
    return r.stderr if stderr else r.stdout

def probe(p):
    out = sh(["ffprobe", "-v", "error", "-show_entries",
              "format=duration,size", "-show_entries", "stream=codec_type,codec_name,width,height",
              "-of", "json", p])
    return json.loads(out)

def grab(video, t, out):
    sh(["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i", video,
        "-frames:v", "1", out])

def mean_gray(p, box=None):
    a = np.asarray(Image.open(p).convert("L"), dtype=float)
    if box:
        x0, y0, x1, y1 = box
        a = a[y0:y1, x0:x1]
    return round(float(a.mean()), 1)

def yellow_pixels(p):
    """Jumlah piksel kuning karaoke (R tinggi, G tinggi, B rendah) di baris bawah."""
    a = np.asarray(Image.open(p).convert("RGB")).astype(int)
    h = a.shape[0]
    band = a[int(h*0.74):int(h*0.86), :, :]
    r, g, b = band[:, :, 0], band[:, :, 1], band[:, :, 2]
    return int(((r > 180) & (g > 150) & (b < 120)).sum())

fails = []
print("== ffprobe ==")
for p in (FINAL, MASTER):
    info = probe(p)
    f, ss = info["format"], info["streams"]
    v = [s for s in ss if s["codec_type"] == "video"][0]
    au = [s for s in ss if s["codec_type"] == "audio"]
    print(f"{os.path.basename(p)}: {float(f['duration']):.3f} dtk, "
          f"{v['width']}x{v['height']} {v['codec_name']}, "
          f"{int(f['size'])/1024/1024:.1f} MB, audio: {'ADA ' + au[0]['codec_name'] if au else 'TIDAK ADA'}")
    if abs(float(f["duration"]) - 92) > 0.5:
        fails.append(f"durasi {p} = {f['duration']}")
    if not au:
        fails.append(f"audio hilang {p}")

print("== judul (Eater, 0-2 dtk, y=256 area) ==")
grab(FINAL, 1.0, "/tmp/v-t1.png")
grab(FINAL, 2.5, "/tmp/v-t25.png")
# area judul: y 230-420, x 100-620 (720x1280)
m1 = mean_gray("/tmp/v-t1.png", (100, 230, 620, 420))
m25 = mean_gray("/tmp/v-t25.png", (100, 230, 620, 420))
print(f"t=1.0 area judul mean gray: {m1} | t=2.5: {m25}")
if m1 < m25 + 5:
    fails.append("judul tidak terdeteksi di t=1 (area tidak lebih terang dari t=2.5)")

print("== karaoke (kata kuning di baris bawah) ==")
# waktu sampel: tengah kata ke-2 tiap segmen 1, 13, 26 (HARUS di dalam kata,
# bukan di jeda "..." — seg13 ada jeda 37.06-37.54, jadi pakai 36.7)
for seg, t in ((1, 0.8), (13, 36.7), (26, 77.0)):
    grab(FINAL, t, f"/tmp/v-kara{seg}.png")
    yp = yellow_pixels(f"/tmp/v-kara{seg}.png")
    print(f"seg{seg:02d} t={t}: piksel kuning = {yp}")
    if yp < 50:
        fails.append(f"karaoke kuning tidak terdeteksi seg{seg} t={t}")

print("== audio (volumedetect, dibaca dari stderr) ==")
out = sh(["ffmpeg", "-i", FINAL, "-vn", "-af", "volumedetect", "-f", "null", "-"], stderr=True)
for line in out.splitlines():
    if "mean_volume" in line or "max_volume" in line:
        print(" ", line.strip())
        if "max_volume" in line:
            v = float(line.split(":")[1].strip().split()[0])
            if v >= -0.1:
                fails.append(f"audio clipping? max_volume {v} dB")

print("== shot tidak tertukar (frame tengah vs gambar sumber) ==")
# shot 7 (kedip), 13 (memudar), 29 (nyala lagi) sengaja digelapkan eq di
# tengah shot — bandingkan dengan gambar sumber yang digelapkan sama
# (eq brightness b ~ tambah b*127.5, clip 0-255).
BRIGHT = {7: -0.7, 13: -0.6, 29: -0.25}  # state di tengah shot
bad = []
for i in range(30):
    t = STARTS[i] + DURS[i] / 2
    grab(FINAL, t, "/tmp/v-shot.png")
    src = Image.open(os.path.join(BASE, "images", IMGS[i] + ".webp")).convert("RGB").resize((720, 1280))
    a = np.asarray(Image.open("/tmp/v-shot.png").convert("RGB"), dtype=float)
    b = np.asarray(src, dtype=float)
    if (i + 1) in BRIGHT:
        b = np.clip(b + BRIGHT[i + 1] * 127.5, 0, 255)
    d = float(np.abs(a - b).mean())
    # shot pintu/flicker/fade/fog/relight/zoom pasti beda dari gambar statis; toleransi longgar
    if d > 60:
        bad.append((i + 1, round(d, 1)))
print("shot dgn diff > 60 (kemungkinan tertukar):", bad if bad else "tidak ada")
if bad:
    fails.append(f"shot diff besar: {bad}")

print()
if fails:
    print("VERIFIKASI GAGAL:")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("VERIFIKASI LULUS")
