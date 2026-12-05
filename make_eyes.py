#!/usr/bin/env python3
"""Composite mata merah ke gambar sosok (overlay di render, via PIL+numpy).
Mata digambar DI DALAM gambar sumber (koordinat sumber 1152x2048) supaya
ikut bergerak bersama zoom saat render — bukan overlay ffmpeg terpisah.
- img06 (shot 16): dua titik merah kecil SAMAR (alpha 0.45, r~8px)
- img24 (shot 24): mata merah JELAS (alpha 1.0, r~11px) di atas kerah mantel
- img25 (shot 25): mata merah JELAS (alpha 1.0, r~13px) di wajah bayangan
Output: images/img06-eyes.webp, img24-eyes.webp, img25-eyes.webp
"""
import numpy as np
from PIL import Image

BASE = "/home/hatch/workspace/folk-nusantara/lentera-terakhir/images"

def add_eyes(src, dst, eyes, radius, alpha_max, color=(255, 30, 30)):
    im = Image.open(f"{BASE}/{src}").convert("RGBA")
    w, h = im.size
    arr = np.array(im).astype(np.float32)
    yy, xx = np.mgrid[0:h, 0:w]
    overlay = np.zeros((h, w, 4), dtype=np.float32)
    sigma = radius * 0.55
    for (cx, cy) in eyes:
        d2 = (xx - cx) ** 2 + (yy - cy) ** 2
        glow = np.exp(-d2 / (2 * sigma ** 2))          # soft glow
        core = (d2 <= radius ** 2).astype(np.float32)  # bright core
        a = np.clip(glow * 0.55 + core * 0.45, 0, 1) * alpha_max
        overlay[:, :, 0] = np.maximum(overlay[:, :, 0], color[0] * a)
        overlay[:, :, 1] = np.maximum(overlay[:, :, 1], color[1] * a)
        overlay[:, :, 2] = np.maximum(overlay[:, :, 2], color[2] * a)
        overlay[:, :, 3] = np.maximum(overlay[:, :, 3], a)
    # alpha composite
    oa = overlay[:, :, 3:4]
    arr[:, :, :3] = arr[:, :, :3] * (1 - oa) + overlay[:, :, :3] * oa
    out = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA").convert("RGB")
    out.save(f"{BASE}/{dst}", "WEBP", quality=92)
    print("wrote", dst, out.size)

# img06: kepala sosok di tengah atas; mata di y=200, x=565/605 (sumber 1152x2048)
add_eyes("img06.webp", "img06-eyes.webp", [(565, 200), (605, 200)], radius=8, alpha_max=0.45)
# img24: siluet mantel tanpa kepala; mata di atas kerah, y=130, x=545/625
add_eyes("img24.webp", "img24-eyes.webp", [(545, 130), (625, 130)], radius=11, alpha_max=1.0)
# img25: kepala oval besar; mata di y=400, x=740/840
add_eyes("img25.webp", "img25-eyes.webp", [(740, 400), (840, 400)], radius=13, alpha_max=1.0)
print("EYES DONE")
