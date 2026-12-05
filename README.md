# kisah-mistis-render — Mesin Render Paralel 30 Mesin

Render machine untuk channel YouTube **Kisah Mistis** (horror Shorts Indonesia).
Satu video = 30 shot. Setiap shot dirender SATU job GitHub Actions sendiri
(matrix 30 job paralel), lalu satu job assemble menggabungkan semuanya.

## Cara jalanin

1. Buka tab **Actions** repo ini → workflow **"Render Lentera 30 mesin"**
2. Klik **Run workflow**
3. Tunggu job `assemble` selesai → download artifact **`lentera-terakhir-final`**
   (video final 720x1280 format-awal, ~92 detik)
4. Klip per-shot tersimpan sebagai artifact `clip-01` … `clip-30` (7 hari, buat debug)

VM lokal HANYA download artifact video final — VM tidak render.
