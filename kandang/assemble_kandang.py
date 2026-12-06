#!/usr/bin/env python3
"""Render 'Kandang Bubrah' — 13 shot x 3 dtk = 39 dtk, vertikal 9:16.

Diadaptasi dari assemble_bunian.py (Orang Bunian di Rimba) yang sudah
terbukti jalan di Actions 13-mesin. Perbedaan Kandang:
 - Judul: Eater DUA baris "KANDANG" / "BUBRAH", 0-2 dtk,
  y1 = 20% tinggi frame (256 @720 / 384 @1080), y2 = 514 @1080,
  putih + outline hitam. Diukur PIL dulu: Eater fs 120 @1080,
  "KANDANG" lebar terukur 559,5 px < batas 1032 px -> muat;
  "BUBRAH" 492,1 px. Dipakai fs 120 @1080 (80 @720).
- Gambar sumber 1152x2048 semua — assemble scale ke target seperti
  Bunian, jangan asumsi satu ukuran.
- Karaoke: 70px @720 / 105px @1080, 1 baris, MarginV 210 @720,
  kata dinyanyikan kuning 0xFFD400, berikut putih, timing faster-whisper
  vo/segNN-words.json (relatif awal segmen; offset shot = (N-1)*3 dtk).
  Kata per shot dipecah jadi chunk 1 baris (lebar <= kara_maxw) seperti Lentera.
- Gerakan: slow zoom-in pelan di SEMUA shot; kabut melayang pelan di shot 1
  (overlay fog.png digeser horizontal, background DIAM). Hard cut antar shot.
- Audio: vo-efek-backsound-final.mp3 (39,000 dtk) di-mux apa adanya
  (input 1 = audio, input 0 = video bisu — awas off-by-one).

DUA MODE (desain Actions 13-mesin):
  (a) --shot N [--res 720|1080] : render SATU klip shot saja (visual saja,
      tanpa judul/karaoke — itu urusan job assemble). Dipakai tiap job matrix.
  (b) --assemble [--res 720|1080] : gabung 13 klip (concat) + judul Eater
      0-2 dtk + karaoke + mux audio final. Dipakai job assemble.
  (c) --all [--res 720|1080] : jalan lokal — render semua klip (3 worker
      paralel) lalu assemble. res 1080 -> master 1080p + downscale
      format-awal 720p. res 720 -> langsung format-awal 720p.

Encode format-awal: 720x1280, crf 28, maxrate 700k, bufsize 1400k,
yuv420p, aac 128k, faststart. Klip kerja: libx264 preset veryfast, crf 20.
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
    FOG = "/home/hatch/workspace/folk-nusantara/lentera-terakhir/fog.png"
EATER = os.path.join(BASE, "fonts", "Eater-Regular.ttf")
if not os.path.exists(EATER):
    EATER = "/home/hatch/workspace/folk-nusantara/fonts/Eater-Regular.ttf"
DEJAVU = os.path.join(BASE, "fonts", "DejaVuSans-Bold.ttf")
if not os.path.exists(DEJAVU):
    DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

FPS = 30
TITLE = ("KANDANG", "BUBRAH")
TOTAL = 39.0
# (shot, image(s), durasi, zoom, special) — semua zoom-in pelan (spec Leak)
SHOTS = [
    (1,  ["img01.webp"], 3.0, "in",   "fog"),
    (2,  ["img02.webp"], 3.0, "in",   None),
    (3,  ["img03.webp"], 3.0, "in",   None),
    (4,  ["img04.webp"], 3.0, "in",   None),
    (5,  ["img05.webp"], 3.0, "in",   None),
    (6,  ["img06.webp"], 3.0, "in",   None),
    (7,  ["img07.webp"], 3.0, "in",   None),
    (8,  ["img08.webp"], 3.0, "in",   None),
    (9,  ["img09.webp"], 3.0, "in",   None),
    (10, ["img10.webp"], 3.0, "in",   None),
    (11, ["img11.webp"], 3.0, "in",   None),
    (12, ["img12.webp"], 3.0, "in",   None),
    (13, ["img13.webp"], 3.0, "in",   None),
]
STARTS = [3 * i for i in range(13)]  # 0, 3, 6, ..., 36

def res_params(res):
    s = res / 1080.0
    return dict(
        res=res, ow=res, oh=int(res * 16 / 9),          # 720x1280 / 1080x1920
        sw=int(round(res * 10 / 9)), sh=int(round(res * 16 / 9 * 10 / 9)),
        kara_fs=int(round(105 * s)), kara_maxw=int(round(984 * s)),
        kara_bottom=int(round(1605 * s)), kara_lh=int(round(131 * s)),
        # Judul: 2 baris Eater, fs 120 @1080 ("KANDANG" terukur 559,5 px < 1032),
        # y1 = 20% tinggi frame (256 @720 / 384 @1080), y2 = 514 @1080.
        title_fs=int(round(120 * s)), title_y1=int(round(384 * s)),
        title_y2=int(round(514 * s)),
        title_bw=max(2, int(round(3 * s))),
        fog_w=int(round(2160 * s)), fog_h=int(round(1920 * s)),
        fog_dx=int(round(40 * s)),
    )

def run(cmd, what):
    print(f"[{what}] {' '.join(cmd)}", flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr[-3000:], file=sys.stderr)
        raise SystemExit(f"GAGAL {what} (exit {r.returncode})")
    return r

def zoom_chain(rp, dur, zoom):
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
        parts.append(f"crop={ow}:{oh}:x='(iw-ow)/2':y='(ih-oh)/2'")
    parts.append("format=yuv420p")
    return ",".join(parts)

def render_shot(n, res=1080, clips_dir=None):
    shot = SHOTS[n - 1]
    _, imgs, dur, zoom, special = shot
    rp = res_params(res)
    clips_dir = clips_dir or CLIPS
    os.makedirs(clips_dir, exist_ok=True)
    outp = os.path.join(clips_dir, f"c{n:02d}.mp4")
    # Grade meredup (catatan tim Script: lampu desa shot 10 & 12 masih
    # terlalu terang): eq brightness negatif sebelum overlay kabut.
    dim = {"dim": "eq=brightness=-0.12:saturation=0.9",
           "fogdim": "eq=brightness=-0.18:saturation=0.85"}.get(special, "")
    if special in ("fog", "fogdim"):
        # Kabut melayang pelan ke kiri (overlay digeser horizontal),
        # background DIAM — pola Lentera shot 12 (disalin apa adanya,
        # termasuk colorchannelmixer ganda yang terbukti jalan di sana).
        base_chain = zoom_chain(rp, dur, zoom)
        if dim:
            base_chain = base_chain.replace(",format=yuv420p", f",{dim},format=yuv420p")
        cmd = ["ffmpeg", "-y", "-v", "error",
               "-loop", "1", "-framerate", str(FPS), "-t", str(dur), "-i", os.path.join(IMG, imgs[0]),
               "-loop", "1", "-framerate", str(FPS), "-t", str(dur), "-i", FOG,
               "-filter_complex",
               f"[0:v]{base_chain}[base];"
               f"[1:v]scale={rp['fog_w']}:{rp['fog_h']},format=rgba,colorchannelmixer=aa=2,colorchannelmixer=aa=2[fog];"
               f"[base][fog]overlay=x='-{rp['fog_dx']}*t':y=0:shortest=1,format=yuv420p[v]",
               "-map", "[v]", "-t", str(dur),
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
               "-r", str(FPS), outp]
    else:
        fc = zoom_chain(rp, dur, zoom)
        if dim:
            fc = fc.replace(",format=yuv420p", f",{dim},format=yuv420p")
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
    # judul Eater, 2 baris, putih + outline hitam, y1 = 20% tinggi frame
    for txt, y in ((TITLE[0], rp["title_y1"]), (TITLE[1], rp["title_y2"])):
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
        for n in range(1, 14):
            p = os.path.join(clips_dir, f"c{n:02d}.mp4")
            if not os.path.exists(p):
                raise SystemExit(f"klip hilang: {p} — render dulu (--shot {n} / --all)")
            f.write(f"file '{os.path.abspath(p)}'\n")
    filt = f"[0:v]{text_filters(rp)}[v]"
    if out_name:
        final = out_name
    elif res == 1080:
        final = os.path.join(OUT, "kandang-bubrah-1080p.mp4")
    else:
        final = os.path.join(OUT, "kandang-bubrah-final.mp4")
    if res == 1080:
        venc = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20"]
    else:
        venc = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "28",
                "-maxrate", "700k", "-bufsize", "1400k"]
    # AWAS off-by-one (bug lama Lentera): input 0 = video bisu (concat),
    # input 1 = audio final — mux apa adanya, -t 39, -shortest.
    cmd = ["ffmpeg", "-y", "-v", "error",
           "-f", "concat", "-safe", "0", "-i", lst,
           "-i", AUDIO,
           "-filter_complex", filt,
           "-map", "[v]", "-map", "1:a", "-t", str(TOTAL),
           *venc, "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart",
           "-shortest", final]
    run(cmd, f"assemble @{res}p -> {final}")
    if res == 1080:
        # downscale format-awal 720x1280
        fa = os.path.join(OUT, "kandang-bubrah-final.mp4")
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
        if not 1 <= a.shot <= 13:
            raise SystemExit("--shot harus 1..13")
        render_shot(a.shot, a.res, a.clips_dir)
    elif a.assemble:
        assemble(a.res, a.clips_dir, a.out)
    elif a.all:
        with ThreadPoolExecutor(max_workers=3) as ex:
            list(ex.map(lambda n: render_shot(n, a.res, a.clips_dir), range(1, 14)))
        assemble(a.res, a.clips_dir, a.out)
    else:
        ap.print_help()
        raise SystemExit(2)

if __name__ == "__main__":
    main()
