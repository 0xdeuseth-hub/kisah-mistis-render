#!/usr/bin/env python3
"""Render 'Lentera Terakhir di Ujung Desa' — 30 shot, 91,5 dtk, vertikal 9:16.

DUA MODE (desain Actions 30-mesin, yuri 2026-12-05):
  (a) --shot N [--res 720|1080] : render SATU klip shot saja (visual saja,
      tanpa judul/karaoke — itu urusan job assemble). Dipakai tiap job matrix.
  (b) --assemble [--res 720|1080] : gabung 30 klip (concat) + judul Eater 0-2 dtk
      + karaoke (timing faster-whisper, file vo/segNN-words.json) + mux audio
      final vo-efek-backsound-final.mp3. Dipakai job assemble.
  (c) --all [--res 1080] : jalan lokal — render semua klip (3 worker paralel)
      lalu assemble. res 1080 -> master 1080p + downscale format-awal 720p.
      res 720  -> langsung format-awal 720p.

Aturan (SCRIPT.md + pipeline tim Render):
- Slow zoom Ken Burns per shot (WIDE zoom-out, PORTRAIT/ECU zoom-in),
  hard cut saja, tanpa dissolve/fade/wipe/glitch. Ganti shot tepat di awal
  segmen VO (grid: shot 1-25 @3 dtk, shot 26 @4,5 dtk, shot 27-29 @3 dtk,
  shot 30 @3,5 dtk; total 92,0 dtk video, audio final 92,0 dtk).
- Pintu (shot 4: img04a->img04b, shot 19: img19a->img19b): background identik,
  hard cut di tengah shot (1,5 + 1,5 dtk).
- Shot 7 lentera berkedip: brightness on/off 0,3 dtk (eq expression).
- Shot 13 lentera memudar: brightness 0/-0,25/-0,6/-0,9 per 0,75 dtk.
- Shot 29 lentera menyala lagi: kebalikan shot 13.
- Mata merah: sudah di-composite ke img06-eyes/img24-eyes/img25-eyes.webp
  (shot 16 samar, shot 24-25 jelas).
- Shot 12 kabut bergerak: overlay fog.png digeser horizontal pelan.
- Judul: Eater, 2 baris, 0-2 dtk, y = 20% tinggi frame, putih + outline hitam.
- Karaoke: 1 baris, kata dinyanyikan kuning, berikut putih, timing
  faster-whisper (JANGAN even-split). Ukuran: 70px @720 / 105px @1080,
  MarginV 210 @720.
- Encode format-awal: 720x1280, crf 28, maxrate 700k, bufsize 1400k,
  yuv420p, aac 128k, faststart.

Repo self-contained: font Eater + DejaVu di fonts/, fog.png di root proyek.
Di GitHub Actions, aset biner di-push sebagai file .b64 (push_files konektor
hanya terima teks UTF-8) lalu di-decode di runner (lihat render.yml).
"""
import argparse, json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

BASE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(BASE, "images")
VO = os.path.join(BASE, "vo")
CLIPS = os.path.join(BASE, "clips")
OUT = os.path.join(BASE, "out")
AUDIO = os.path.join(BASE, "vo-efek-backsound-final.mp3")
FOG = os.path.join(BASE, "fog.png")
if not os.path.exists(FOG):
    FOG = "/home/hatch/workspace/lawang-sewu-style/fog.png"
EATER = os.path.join(BASE, "fonts", "Eater-Regular.ttf")
if not os.path.exists(EATER):
    EATER = "/home/hatch/workspace/folk-nusantara/fonts/Eater-Regular.ttf"
DEJAVU = os.path.join(BASE, "fonts", "DejaVuSans-Bold.ttf")
if not os.path.exists(DEJAVU):
    DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

FPS = 30
# (shot, image(s), durasi, zoom, special) — zoom: in/out/none
# angle per SCRIPT.md: WIDE zoom-out, PORTRAIT/ECU zoom-in; reuse = arah lawan.
SHOTS = [
    (1,  ["img01.webp"],        3.0, "out",  None),
    (2,  ["img02.webp"],        3.0, "in",   None),
    (3,  ["img03.webp"],        3.0, "in",   None),
    (4,  ["img04a.webp", "img04b.webp"], 3.0, "none", "door"),
    (5,  ["img05.webp"],        3.0, "in",   None),
    (6,  ["img06.webp"],        3.0, "out",  None),
    (7,  ["img07.webp"],        3.0, "none", "flicker"),
    (8,  ["img08.webp"],        3.0, "in",   None),
    (9,  ["img09.webp"],        3.0, "in",   None),
    (10, ["img10.webp"],        3.0, "in",   None),
    (11, ["img11.webp"],        3.0, "in",   None),
    (12, ["img01.webp"],        3.0, "none", "fog"),
    (13, ["img13.webp"],        3.0, "none", "fade"),
    (14, ["img02.webp"],        3.0, "out",  None),   # reuse shot 2, arah lawan
    (15, ["img05.webp"],        3.0, "in",   "offset"),# reuse shot 5, crop beda
    (16, ["img06-eyes.webp"],   3.0, "in",   None),   # reuse shot 6 + mata samar
    (17, ["img17.webp"],        3.0, "in",   None),
    (18, ["img08.webp"],        3.0, "out",  None),   # reuse shot 8, arah lawan
    (19, ["img19a.webp", "img19b.webp"], 3.0, "none", "door"),
    (20, ["img04b.webp"],       3.0, "out",  None),   # reuse shot 4 (state akhir)
    (21, ["img21.webp"],        3.0, "in",   None),
    (22, ["img22.webp"],        3.0, "in",   None),
    (23, ["img23.webp"],        3.0, "in",   None),
    (24, ["img24-eyes.webp"],   3.0, "out",  None),   # mata merah jelas
    (25, ["img25-eyes.webp"],   3.0, "in",   None),   # mata merah jelas
    (26, ["img26.webp"],        4.5, "in",   None),
    (27, ["img27.webp"],        3.0, "out",  None),
    (28, ["img28.webp"],        3.0, "in",   None),
    (29, ["img29.webp"],        3.0, "none", "relight"),
    (30, ["img01.webp"],        3.5, "in",   None),   # reuse shot 1, bookend
]
STARTS = [0, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 42, 45, 48, 51,
          54, 57, 60, 63, 66, 69, 72, 75, 79.5, 82.5, 85.5, 88.5]

def res_params(res):
    s = res / 1080.0
    return dict(
        res=res, ow=res, oh=int(res * 16 / 9),          # 720x1280 / 1080x1920
        sw=int(round(res * 10 / 9)), sh=int(round(res * 16 / 9 * 10 / 9)),
        kara_fs=int(round(105 * s)), kara_maxw=int(round(984 * s)),
        kara_bottom=int(round(1605 * s)), kara_lh=int(round(131 * s)),
        title_fs=int(round(100 * s)), title_y1=int(round(384 * s)),
        title_y2=int(round(514 * s)), title_bw=max(2, int(round(3 * s))),
        fog_w=int(round(2160 * s)), fog_h=int(round(1920 * s)),
        fog_dx=int(round(40 * s)), off=int(round(120 * s)),
    )

def run(cmd, what):
    print(f"[{what}] {' '.join(cmd)}", flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr[-3000:], file=sys.stderr)
        raise SystemExit(f"GAGAL {what} (exit {r.returncode})")
    return r

def zoom_chain(rp, dur, zoom, special):
    """Filterchain visual untuk satu gambar (tanpa teks).
    Ken Burns = scale BERANIMASI (ekspresi 'n') + crop TETAP OW:OH.
    (Crop beranimasi saja SALAH: ukuran output jadi ikut berubah.)"""
    ow, oh, sw, sh = rp["ow"], rp["oh"], rp["sw"], rp["sh"]
    n = max(1, int(round(dur * FPS)) - 1)
    parts = []
    if zoom == "none":
        parts.append(f"scale={ow}:{oh}")
    else:
        if zoom == "in":   # gambar membesar -> crop tetap = zoom-in
            w, h = f"{ow}+({sw}-{ow})*n/{n}", f"{oh}+({sh}-{oh})*n/{n}"
        else:              # gambar mengecil -> zoom-out
            w, h = f"{sw}-({sw}-{ow})*n/{n}", f"{sh}-({sh}-{oh})*n/{n}"
        parts.append(f"scale=w='{w}':h='{h}':eval=frame")
        x = "(iw-ow)/2" + (f"+{rp['off']}" if special == "offset" else "")
        parts.append(f"crop={ow}:{oh}:x='{x}':y='(ih-oh)/2'")
    parts.append("format=yuv420p")
    return ",".join(parts)

def brightness_segments(rp, dur, kind):
    """Kedip/memudar/nyala-lagi via segmen eq KONSTAN + concat.
    (Ekspresi eq per-frame ternyata beku di ffmpeg 8.1 — dievaluasi sekali
    di awal, jadi state tidak berubah. Segmen eksplisit = deterministik.)
    kind: 'flicker' 10x0,3 dtk [0,-0.7] selang-seling;
          'fade' 4x0,75 dtk [0,-0.25,-0.6,-0.9];
          'relight' 4x0,75 dtk [-0.9,-0.6,-0.25,0]."""
    if kind == "flicker":
        vals = [0, -0.7] * 5
        seg = dur / len(vals)
    elif kind == "fade":
        vals = [0, -0.25, -0.6, -0.9]
        seg = dur / len(vals)
    else:  # relight
        vals = [-0.9, -0.6, -0.25, 0]
        seg = dur / len(vals)
    chains, labels = [], []
    for i, b in enumerate(vals):
        s, e = i * seg, (i + 1) * seg
        chains.append(
            f"[0:v]trim=start={s:.3f}:end={e:.3f},setpts=PTS-STARTPTS,"
            f"scale={rp['ow']}:{rp['oh']},eq=brightness={b}[v{i}]")
        labels.append(f"[v{i}]")
    return (";".join(chains) + ";" +
            "".join(labels) + f"concat=n={len(vals)}:v=1:a=0,"
            f"fps={FPS},format=yuv420p[v]")

def render_shot(n, res=1080, clips_dir=None):
    shot = SHOTS[n - 1]
    _, imgs, dur, zoom, special = shot
    rp = res_params(res)
    clips_dir = clips_dir or CLIPS
    os.makedirs(clips_dir, exist_ok=True)
    outp = os.path.join(clips_dir, f"c{n:02d}.mp4")
    if special == "door":
        cmd = ["ffmpeg", "-y", "-v", "error",
               "-loop", "1", "-framerate", str(FPS), "-t", "1.5", "-i", os.path.join(IMG, imgs[0]),
               "-loop", "1", "-framerate", str(FPS), "-t", "1.5", "-i", os.path.join(IMG, imgs[1]),
               "-filter_complex",
               f"[0:v]scale={rp['ow']}:{rp['oh']},setpts=PTS-STARTPTS[v0];"
               f"[1:v]scale={rp['ow']}:{rp['oh']},setpts=PTS-STARTPTS[v1];"
               f"[v0][v1]concat=n=2:v=1:a=0,fps={FPS},format=yuv420p[v]",
               "-map", "[v]", "-t", str(dur),
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
               "-r", str(FPS), outp]
    elif special == "fog":
        cmd = ["ffmpeg", "-y", "-v", "error",
               "-loop", "1", "-framerate", str(FPS), "-t", str(dur), "-i", os.path.join(IMG, imgs[0]),
               "-loop", "1", "-framerate", str(FPS), "-t", str(dur), "-i", FOG,
               "-filter_complex",
               f"[0:v]scale={rp['ow']}:{rp['oh']},setpts=PTS-STARTPTS[base];"
               f"[1:v]scale={rp['fog_w']}:{rp['fog_h']},format=rgba,colorchannelmixer=aa=2,colorchannelmixer=aa=2[fog];"
               f"[base][fog]overlay=x='-{rp['fog_dx']}*t':y=0:shortest=1,format=yuv420p[v]",
               "-map", "[v]", "-t", str(dur),
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
               "-r", str(FPS), outp]
    elif special in ("flicker", "fade", "relight"):
        fc = brightness_segments(rp, dur, special)
        cmd = ["ffmpeg", "-y", "-v", "error",
               "-loop", "1", "-framerate", str(FPS), "-t", str(dur), "-i", os.path.join(IMG, imgs[0]),
               "-filter_complex", fc,
               "-map", "[v]", "-t", str(dur),
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
               "-r", str(FPS), outp]
    else:
        fc = zoom_chain(rp, dur, zoom, special)
        cmd = ["ffmpeg", "-y", "-v", "error",
               "-loop", "1", "-framerate", str(FPS), "-t", str(dur), "-i", os.path.join(IMG, imgs[0]),
               "-vf", fc, "-t", str(dur),
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
               "-r", str(FPS), outp]
    run(cmd, f"shot {n:02d} {imgs} {dur}s {zoom}/{special or '-'} @{res}p")
    return outp

# ---------- judul + karaoke (dipakai di --assemble, di video gabungan) ----------

def esc(s):
    return (s.replace("\\", "\\\\").replace("'", "\\'").replace(":", "\\:")
             .replace("%", "\\%"))

def text_w(font, size, text):
    from PIL import ImageFont
    return ImageFont.truetype(font, size).getlength(text)

def karaoke_chunks(rp):
    """Pecah kata per segmen jadi chunk 1 baris (lebar <= kara_maxw).
    Mengembalikan list (abs_start, abs_end, [(kata, start, end), ...])."""
    chunks = []
    for i, (n, _, dur, _, _) in enumerate(SHOTS):
        words = json.load(open(os.path.join(VO, f"seg{n:02d}-words.json"), encoding="utf-8"))
        cur, cur_w = [], 0.0
        for w in words:
            t = w["word"] + " "
            nw = cur_w + text_w(DEJAVU, rp["kara_fs"], t)
            if cur and nw > rp["kara_maxw"]:
                chunks.append((STARTS[i] + cur[0]["start"], STARTS[i] + cur[-1]["end"], cur))
                cur, cur_w = [], 0.0
            cur.append(w)
            cur_w += text_w(DEJAVU, rp["kara_fs"], t)
        if cur:
            chunks.append((STARTS[i] + cur[0]["start"], STARTS[i] + cur[-1]["end"], cur))
    return chunks

def text_filters(rp):
    """Drawtext judul (0-2 dtk) + karaoke (timing faster-whisper absolut)."""
    flt = []
    # judul Eater, 2 baris, putih + outline hitam
    for txt, y in (("LENTERA TERAKHIR", rp["title_y1"]), ("DI UJUNG DESA", rp["title_y2"])):
        w = text_w(EATER, rp["title_fs"], txt)
        flt.append(
            f"drawtext=fontfile='{EATER}':text='{esc(txt)}':fontsize={rp['title_fs']}"
            f":fontcolor=white:borderw={rp['title_bw']}:bordercolor=black"
            f":x={(rp['ow'] - w) / 2:.0f}:y={y}:enable='between(t,0,2)'")
    # karaoke
    y = rp["kara_bottom"] - rp["kara_lh"]
    for cs, ce, words in karaoke_chunks(rp):
        full = " ".join(w["word"] for w in words)
        fw = text_w(DEJAVU, rp["kara_fs"], full)
        x0 = (rp["ow"] - fw) / 2
        flt.append(
            f"drawtext=fontfile='{DEJAVU}':text='{esc(full)}':fontsize={rp['kara_fs']}"
            f":fontcolor=white:borderw=2:bordercolor=black"
            f":x={x0:.0f}:y={y}:enable='between(t,{cs:.2f},{ce:.2f})'")
        x = x0
        shot_start = cs - words[0]["start"]  # w['start'] itu lokal-segmen,
        for w in words:                      # BUKAN offset dalam chunk
            ww = text_w(DEJAVU, rp["kara_fs"], w["word"])
            flt.append(
                f"drawtext=fontfile='{DEJAVU}':text='{esc(w['word'])}':fontsize={rp['kara_fs']}"
                f":fontcolor=0xFFD400:borderw=2:bordercolor=black"
                f":x={x:.0f}:y={y}:enable='between(t,{shot_start + w['start']:.2f},{shot_start + w['end']:.2f})'")
            x += text_w(DEJAVU, rp["kara_fs"], w["word"] + " ")
    return ",".join(flt)

def assemble(res=1080, clips_dir=None, out_name=None):
    rp = res_params(res)
    clips_dir = clips_dir or CLIPS
    os.makedirs(OUT, exist_ok=True)
    # concat list
    lst = os.path.join(clips_dir, "list.txt")
    with open(lst, "w") as f:
        for n in range(1, 31):
            p = os.path.join(clips_dir, f"c{n:02d}.mp4")
            if not os.path.exists(p):
                raise SystemExit(f"klip hilang: {p} — render dulu (--shot {n} / --all)")
            f.write(f"file '{os.path.abspath(p)}'\n")
    filt = f"[0:v]{text_filters(rp)}[v]"
    if out_name:
        final = out_name
    elif res == 1080:
        final = os.path.join(OUT, "lentera-terakhir-1080p.mp4")
    else:
        final = os.path.join(OUT, "lentera-terakhir-final.mp4")
    if res == 1080:
        venc = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20"]
    else:
        venc = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "28",
                "-maxrate", "700k", "-bufsize", "1400k"]
    cmd = ["ffmpeg", "-y", "-v", "error",
           "-f", "concat", "-safe", "0", "-i", lst,
           "-i", AUDIO,
           "-filter_complex", filt,
           "-map", "[v]", "-map", "1:a", "-t", "92",
           *venc, "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart",
           "-shortest", final]
    run(cmd, f"assemble @{res}p -> {final}")
    if res == 1080:
        # downscale format-awal 720x1280
        fa = os.path.join(OUT, "lentera-terakhir-final.mp4")
        cmd2 = ["ffmpeg", "-y", "-v", "error", "-i", final,
                "-vf", "scale=720:1280",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "28",
                "-maxrate", "700k", "-bufsize", "1400k", "-pix_fmt", "yuv420p",
                "-c:a", "copy", "-movflags", "+faststart", fa]
        run(cmd2, f"downscale format-awal -> {fa}")
    return final

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shot", type=int, default=None, help="render 1 klip shot N saja")
    ap.add_argument("--assemble", action="store_true", help="gabung klip + judul + karaoke + audio")
    ap.add_argument("--all", action="store_true", help="lokal: semua klip + assemble")
    ap.add_argument("--res", type=int, default=1080, choices=[720, 1080])
    ap.add_argument("--clips-dir", default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    if a.shot is not None:
        if not 1 <= a.shot <= 30:
            raise SystemExit("--shot harus 1..30")
        render_shot(a.shot, a.res, a.clips_dir)
    elif a.assemble:
        assemble(a.res, a.clips_dir, a.out)
    elif a.all:
        with ThreadPoolExecutor(max_workers=3) as ex:
            list(ex.map(lambda n: render_shot(n, a.res, a.clips_dir), range(1, 31)))
        assemble(a.res, a.clips_dir, a.out)
    else:
        ap.print_help()
        raise SystemExit(2)

if __name__ == "__main__":
    main()
