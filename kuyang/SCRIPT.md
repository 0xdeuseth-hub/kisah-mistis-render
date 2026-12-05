# NASKAH — Kuyang Terbang Malam
Style: Horor Storybook 2D — ilustrasi flat, outline tinta hitam, malam biru gelap + lampu amber hangat, kabut. Karakter MANUSIA BIASA (bukan stickman B4).
Format: 13 shot x 3 detik = 39 detik, vertikal 720x1280
Narator: Aoede via Speko, pelan tenang, jeda "..." HEMAT (hanya sebelum reveal/twist)
Karaoke: 70px, 1 baris, MarginV 210
Sumber cerita: Urban legend Kuyang — Kalimantan (pesugihan / ilmu hitam)

## Header naskah
- **Judul:** Kuyang Terbang Malam
- **Sumber cerita:** Urban legend Kuyang — Kalimantan
- **Durasi:** 39 detik — 13 shot x 3 detik
- **Tokoh:** Sari, bidan desa 30-an, kebaya gelap + selendang; Kuyang — kepala perempuan terbang, siluet gelap, mata menyala (tanpa gore eksplisit)
- **Lokasi utama:** Desa rumah panggung di Kalimantan, malam hari — satu jalan desa + satu rumah panggung
- **File kunci karakter:** `character-prompt.json` (di folder proyek ini)
- **Gambar referensi karakter:** belum ada — buat character sheet dulu sebelum generate shot (lihat CHARACTER_LOCK.md)
- **Gambar referensi lokasi:** belum ada — buat ref rumah panggung dulu sebelum generate shot

## Logline
Sari, bidan desa, pulang larut dan melihat kepala terbang berurat di atas rumahnya — kepala itu wajahnya sendiri.

## Twist
Kuyang itu Sari sendiri — ia berubah tiap malam Jumat tanpa sadar, dan warga sudah lama tahu.

## Character lock (copy-paste kalimat yang SAMA PERSIS ke setiap prompt gambar)
- **Sari:** "Sari, a woman in her thirties, Indonesian village midwife, dark indigo kebaya with long sleeves and small buttons, dark brown selendang shawl draped over one shoulder, long black hair in a low bun, calm face, slim build, carrying a small dark midwife bag"
- **Kuyang:** "a flying female head, long black hair trailing loose in the wind, dark silhouette with glowing amber eyes, dark shadowy tendrils hanging below the neck as a vague dark silhouette, no blood, no gore detail, no visible wound"
- **Rumah panggung (SATU rumah saja):** "one wooden stilt house in Kalimantan at night, steep thatched roof, weathered wooden plank walls, wooden stairs leading up to a front terrace, warm amber terrace lamp glowing, dirt village road in front, grey-blue fog, palm and banana tree silhouettes at the edges"
- **Style gambar:** "Horor Storybook 2D, 2D storybook illustration, flat cel shading, clean black ink outlines, not real footage, not 3D. Dark teal-blue night palette dominant with warm amber lamp and window light, grey-blue fog. Symmetrical compositions, one-point perspective. No text in the image, no watermark."
- **Pakaian menyesuaikan latar waktu & tempat (yuri, 2026-12-05):** kebaya gelap + selendang cocok untuk desa Kalimantan jaman dulu — sesuai setting cerita ini.

## Arahan narator (yuri, 2026-12-05)
- Tempo sedikit lambat — lebih merinding daripada cepat/teriak. Tanpa atempo.
- Jeda sebelum kalimat puncak supaya ketegangan kebangun.
- Shot 8 "Kepala itu berbalik..." dibisikkan (whisper) — reveal wajah.
- Shot 11 "Tiap Jumat..." nada misterius rendah — twist.
- Shot 12 "Sari mendekat..." jeda ekstra sebelum "kepala itu menunggu".
- "..." di Aoede dibaca ~1 detik per jeda — karena itu "..." HANYA dipakai di shot 8, 11, dan 12. Shot lain teks polos. (Pelajaran Lentera: "..." di tiap shot bikin segmen tumpah dari slot 3 detik.)
- Total VO: 64 kata, tiap shot 5-7 kata.

## Angle kamera (yuri, 2026-12-05)
Pakai tiga angle: WIDE, PORTRAIT, EXTREME CLOSE-UP.
- WIDE: shot 1 (desa + kepala terbang), shot 3 (rumah panggung), shot 7 (kepala di atas atap), shot 13 (subuh, aftermath).
- PORTRAIT: shot 2 (Sari pulang), shot 6 (Sari naik tangga), shot 9 (kepala turun mendekat), shot 11 (Sari + warga di jendela), shot 12 (Sari mendekat).
- EXTREME CLOSE-UP: shot 4 (bayangan di bulan), shot 5 (rambut di tangga), shot 8 (wajah Kuyang), shot 10 (mata Sari membesar).

## SFX tipis (usulan untuk tim render — 4 SFX)
- Shot 1 (0-3s): desir angin malam + suara malam desa (jangkrik) tipis, di bawah narasi.
- Shot 4 (9-12s): kepak/desir sayap samar saat bayangan melintas di atas bulan.
- Shot 6 (15-18s): langkah kaki Sari menaiki tangga kayu, pelan (3 langkah).
- Shot 10 (27-30s): sunyi total — semua ambience dipotong sesaat, lalu dengung rendah tipis masuk.
- Backsound: bed horor pendukung (drone gelap) — file `horror-04-lonceng-gelap.mp3` TIDAK ADA di workspace, yuri bilang "skip aja" (2026-12-04); pakai bed horor hasil generate seperti Lentera bila tersedia.

## Detail gerakan & transisi (yuri, 2026-12-05)
Aturan umum: KETIKA ADA AKTIVITAS MEMBUKA, MEMBAWA, ATAU MELEMPAR OBJEK, BACKGROUND TETAP — hanya gerakan/bagian yang perlu yang berubah. Background, posisi kamera, dan semua elemen lain DIAM dan IDENTIK antar state. Potongan antar state = hard cut.
- **Naik tangga (shot 6):** background (rumah panggung + jalan + kabut) TETAP — hanya posisi Sari di tangga yang bergeser: bawah tangga → tengah tangga → atas tangga. Tahap demi tahap, hard cut di pose kaki menapak.
- **Kepala terbang (shot 7, 9):** background TETAP — hanya posisi kepala yang berubah: jauh di atas atap (shot 7) → turun mendekat (shot 9). Rambut terurai ikut bergerak, rumah dan kabut DIAM.
- **Kepala berbalik (shot 8):** background TETAP — hanya arah kepala yang berubah: membelakangi → menoleh ke kamera. ECU, satu gerakan saja.
- **Mendekat (shot 12):** background TETAP — hanya posisi Sari yang bergeser maju selangkah demi selangkah menuju kepala yang mengambang diam.
- **Transisi mengikuti narator (yuri, 2026-12-05):** tiap ganti shot tepat di awal segmen VO; visual tiap shot menggambarkan PERSIS kalimat yang sedang diucapkan; TIDAK BOLEH potong di tengah kalimat — satu kalimat VO = satu shot utuh.
- **Konsistensi elemen (yuri, 2026-12-05):** SETIAP elemen tidak boleh berubah bentuk — Sari, Kuyang, rumah panggung, jalan, kabut, langit, pohon, palet warna konsisten di semua gambar. Verifikasi tiap gambar baru dibanding referensi (character sheet + img01); kalau melenceng, generate ulang.

## Tipografi judul (aturan yuri, 2026-12-04 & 2026-12-05)
- Judul video "KUYANG TERBANG MALAM" tampil HANYA di awal (detik 0-2), posisi tengah atas, turun 20% dari atas layar (y = 20% tinggi frame).
- Font judul: **Bebas Neue**, tebal besar (file ~/workspace/folk-nusantara/fonts/BebasNeue-Regular.ttf). Warna putih, outline hitam.
- TIDAK ada tipografi kiri atas (kategori/judul/subjudul per scene) di scene mana pun.
- Karaoke tetap 1 baris di bawah (70px, MarginV 210), kata yang dinyanyikan kuning, kata berikutnya putih.

## Aset gambar
13 shot, 13 gambar (img01..img13). Tanpa reuse — tiap shot satu gambar unik. Masih di bawah batas MAKS 25 gambar.

## Shot (teks final — tertulis = terucap = karaoke)

### Shot 1 — 0:00–0:03 — HOOK
- **Deskripsi visual:** WIDE: desa rumah panggung Kalimantan malam hari, bulan purnama redup di langit biru gelap. Di atas atap-atap, siluet kepala perempuan terbang dengan rambut panjang terurai, organ menggantung hanya siluet gelap. Kabut biru-abu di bawah. Title card "KUYANG TERBANG MALAM" (Bebas Neue, putih outline hitam) tampil di tengah-atas layar selama detik 0-2.
- **VO narator:** "Malam Jumat, kepala terbang."
- **Image prompt (JSON):** "Horor Storybook 2D, 2D storybook illustration, flat cel shading, clean black ink outlines, not real footage, not 3D. Dark teal-blue night palette dominant with warm amber lamp light, grey-blue fog. Wide shot of a stilt house village in Kalimantan at night, one wooden stilt house in Kalimantan at night, steep thatched roof, weathered wooden plank walls, wooden stairs leading up to a front terrace, warm amber terrace lamp glowing, dirt village road in front, grey-blue fog, palm and banana tree silhouettes at the edges, full moon dim in the dark blue sky, a flying female head, long black hair trailing loose in the wind, dark silhouette with glowing amber eyes, dark shadowy tendrils hanging below the neck as a vague dark silhouette, no blood, no gore detail, no visible wound, flying above the rooftops. No text, no watermark."
- **Catatan transisi:** Kamera diam, desa diam. Pose akhir: kepala terbang diam mengambang di atas atap, menghadap ke arah jalan desa. Posisi dan arah hadap SAMA dengan awal shot 7 (kepala di atas atap).
- **Gerak (opsional):** Kabut melayang pelan ke kiri. Kepala terbang dan rumah DIAM.

### Shot 2 — 0:03–0:06 — Tokoh masuk
- **Deskripsi visual:** PORTRAIT: Sari dari samping, berjalan pulang di jalan desa malam hari, membawa tas bidan kecil di tangan. Kebaya gelap, selendang cokelat, rambut sanggul rendah. Di kejauhan, lampu teras rumah panggungnya menyala amber.
- **VO narator:** "Sari, bidan desa, pulang malam."
- **Image prompt (JSON):** "Horor Storybook 2D, 2D storybook illustration, flat cel shading, clean black ink outlines, not real footage, not 3D. Dark teal-blue night palette dominant with warm amber lamp light, grey-blue fog. Portrait shot of Sari, a woman in her thirties, Indonesian village midwife, dark indigo kebaya with long sleeves and small buttons, dark brown selendang shawl draped over one shoulder, long black hair in a low bun, calm face, slim build, carrying a small dark midwife bag, seen in side profile, walking home along a dirt village road at night, one wooden stilt house in Kalimantan at night, steep thatched roof, weathered wooden plank walls, wooden stairs leading up to a front terrace, warm amber terrace lamp glowing in the distance, grey-blue fog, palm and banana tree silhouettes at the edges. No text, no watermark."
- **Catatan transisi:** Sari berhenti berdiri di ujung jalan, menghadap rumahnya, diam. Pose ini SAMA dengan posisi awal shot 3 (Sari menghadap rumah).
- **Gerak (opsional):** Sari melangkah masuk (SATU objek bergerak), lalu berhenti dalam pose netral. Background DIAM.

### Shot 3 — 0:06–0:09 — Suasana
- **Deskripsi visual:** WIDE: rumah panggung Sari dari jalan desa. Lampu teras amber menyala, jendela gelap. Kabut merayap di tanah. Sari kecil di ujung jalan, menghadap rumah.
- **VO narator:** "Rumahnya panggung, lampunya menyala."
- **Image prompt (JSON):** "Horor Storybook 2D, 2D storybook illustration, flat cel shading, clean black ink outlines, not real footage, not 3D. Dark teal-blue night palette dominant with warm amber lamp light, grey-blue fog. Wide shot of one wooden stilt house in Kalimantan at night, steep thatched roof, weathered wooden plank walls, wooden stairs leading up to a front terrace, warm amber terrace lamp glowing, dirt village road in front, grey-blue fog, palm and banana tree silhouettes at the edges, dark windows, Sari, a woman in her thirties, Indonesian village midwife, dark indigo kebaya with long sleeves and small buttons, dark brown selendang shawl draped over one shoulder, long black hair in a low bun, calm face, slim build, carrying a small dark midwife bag, small figure at the end of the road facing the house. No text, no watermark."
- **Catatan transisi:** Rumah diam, lampu teras menyala stabil. Sari diam di ujung jalan.
- **Gerak (opsional):** Kabut merayap pelan di tanah. Rumah dan Sari DIAM.

### Shot 4 — 0:09–0:12 — Keanehan 1
- **Deskripsi visual:** EXTREME CLOSE-UP: bulan purnama redup — bayangan hitam kepala berambut panjang melintas cepat di depannya. Langit biru gelap, tanpa bintang.
- **VO narator:** "Bayangan melintas di atas bulan."
- **Image prompt (JSON):** "Horor Storybook 2D, 2D storybook illustration, flat cel shading, clean black ink outlines, not real footage, not 3D. Dark teal-blue night palette dominant, grey-blue fog at the edges. Extreme close-up of a dim full moon in a dark blue night sky, a dark silhouette of a flying female head, long black hair trailing loose in the wind, dark silhouette with glowing amber eyes, dark shadowy tendrils hanging below the neck as a vague dark silhouette, no blood, no gore detail, no visible wound, passing quickly across the face of the moon. No text, no watermark."
- **Catatan transisi:** Bayangan selesai melintas, bulan kembali bersih dan diam. Frame sunyi.
- **Gerak (opsional):** Bayangan melintas (SATU objek bergerak). Bulan dan langit DIAM.

### Shot 5 — 0:12–0:15 — Bukti
- **Deskripsi visual:** EXTREME CLOSE-UP: di anak tangga kayu rumah panggung, sehelai rambut hitam panjang menempel basah, ujungnya menjuntai ke bawah. Tangan Sari (kebaya gelap, selendang) terulur hendak menyentuhnya, berhenti di udara.
- **VO narator:** "Rambut panjang menempel di tangga."
- **Image prompt (JSON):** "Horor Storybook 2D, 2D storybook illustration, flat cel shading, clean black ink outlines, not real footage, not 3D. Dark teal-blue night palette dominant with warm amber lamp light, grey-blue fog. Extreme close-up of the wooden stairs of one wooden stilt house in Kalimantan at night, steep thatched roof, weathered wooden plank walls, wooden stairs leading up to a front terrace, warm amber terrace lamp glowing, a single long black hair stuck wet to a wooden step, its end dangling down, the hand of Sari, a woman in her thirties, Indonesian village midwife, dark indigo kebaya with long sleeves and small buttons, dark brown selendang shawl draped over one shoulder, long black hair in a low bun, reaching toward the hair and stopping in mid-air. No text, no watermark."
- **Catatan transisi:** Tangan Sari berhenti di udara, tidak menyentuh rambut. Rambut diam menempel di tangga.
- **Gerak (opsional):** Ujung rambut bergoyang pelan (SATU objek). Tangan dan tangga DIAM.

### Shot 6 — 0:15–0:18 — Masuk lebih dalam
- **Deskripsi visual:** PORTRAIT: Sari menaiki tangga kayu rumah panggungnya, satu kaki di anak tangga tengah, tangan memegang tas bidan. Lampu teras amber di atasnya. Ia menoleh sedikit ke atas, waspada.
- **VO narator:** "Naik tangga, jantung berdegup."
- **Image prompt (JSON):** "Horor Storybook 2D, 2D storybook illustration, flat cel shading, clean black ink outlines, not real footage, not 3D. Dark teal-blue night palette dominant with warm amber lamp light, grey-blue fog. Portrait shot of Sari, a woman in her thirties, Indonesian village midwife, dark indigo kebaya with long sleeves and small buttons, dark brown selendang shawl draped over one shoulder, long black hair in a low bun, calm face, slim build, carrying a small dark midwife bag, climbing the wooden stairs of one wooden stilt house in Kalimantan at night, steep thatched roof, weathered wooden plank walls, wooden stairs leading up to a front terrace, warm amber terrace lamp glowing above her, one foot on the middle step, glancing upward warily, grey-blue fog. No text, no watermark."
- **Catatan transisi:** Sari berhenti di anak tangga atas, kaki menapak, menghadap pintu teras. Pose ini SAMA dengan posisi awal shot 9 (Sari di atas tangga menghadap jalan).
- **Gerak (opsional):** Sari naik tangga tahap demi tahap (SATU objek bergerak): bawah tangga → tengah tangga → atas tangga. Background (rumah, jalan, kabut) TETAP dan IDENTIK antar state.

### Shot 7 — 0:18–0:21 — Reveal 1
- **Deskripsi visual:** WIDE: dari halaman, kepala terbang itu mengambang tepat di atas atap rumah panggung Sari, membelakangi kamera, rambut panjang terurai ke bawah, siluet gelap organ menggantung samar. Lampu teras amber menyala di bawahnya.
- **VO narator:** "Di atas atap, kepala itu mengambang."
- **Image prompt (JSON):** "Horor Storybook 2D, 2D storybook illustration, flat cel shading, clean black ink outlines, not real footage, not 3D. Dark teal-blue night palette dominant with warm amber lamp light, grey-blue fog. Wide shot from the yard of one wooden stilt house in Kalimantan at night, steep thatched roof, weathered wooden plank walls, wooden stairs leading up to a front terrace, warm amber terrace lamp glowing, dirt village road in front, grey-blue fog, a flying female head, long black hair trailing loose in the wind, dark silhouette with glowing amber eyes, dark shadowy tendrils hanging below the neck as a vague dark silhouette, no blood, no gore detail, no visible wound, hovering above the roof seen from behind, long hair hanging down toward the roof. No text, no watermark."
- **Catatan transisi:** Kepala diam mengambang di atas atap, membelakangi kamera. Rumah dan lampu DIAM.
- **Gerak (opsional):** Rambut terurai bergoyang pelan. Kepala, rumah, dan kabut DIAM.

### Shot 8 — 0:21–0:24 — Reveal 2 / ancaman
- **Deskripsi visual:** EXTREME CLOSE-UP: kepala terbang itu berbalik menghadap kamera — wajahnya wajah Sari sendiri, pucat, mata menyala amber, rambut hitam panjang terurai di sekeliling wajah. Siluet gelap di bawah leher. (DIBISIKKAN narator.)
- **VO narator:** "Kepala itu berbalik... wajahnya Sari."
- **Image prompt (JSON):** "Horor Storybook 2D, 2D storybook illustration, flat cel shading, clean black ink outlines, not real footage, not 3D. Dark teal-blue night palette dominant with warm amber light, grey-blue fog at the edges. Extreme close-up of a flying female head, long black hair trailing loose in the wind, dark silhouette with glowing amber eyes, dark shadowy tendrils hanging below the neck as a vague dark silhouette, no blood, no gore detail, no visible wound, turned to face the camera, its face is the face of Sari, a woman in her thirties, Indonesian village midwife, long black hair in a low bun now loose and trailing, calm face, pale, glowing amber eyes staring straight at the viewer. No text, no watermark."
- **Catatan transisi:** Kepala selesai berbalik, menatap lurus ke kamera, diam. Pose akhir netral — kepala sudah berhenti bergerak.
- **Gerak (opsional):** Kepala berbalik pelan (SATU objek bergerak). Rambut dan latar DIAM.

### Shot 9 — 0:24–0:27 — Eskalasi puncak
- **Deskripsi visual:** PORTRAIT: Sari berdiri kaku di atas tangga rumah panggungnya, tas bidan terlepas dari genggaman, menatap ke atas. Kepala terbang itu turun perlahan mendekatinya dari langit, rambut terurai, mata menyala.
- **VO narator:** "Kepala itu turun mendekatinya perlahan."
- **Image prompt (JSON):** "Horor Storybook 2D, 2D storybook illustration, flat cel shading, clean black ink outlines, not real footage, not 3D. Dark teal-blue night palette dominant with warm amber lamp light, grey-blue fog. Portrait shot of Sari, a woman in her thirties, Indonesian village midwife, dark indigo kebaya with long sleeves and small buttons, dark brown selendang shawl draped over one shoulder, long black hair in a low bun, calm face, slim build, standing stiff on the wooden stairs of one wooden stilt house in Kalimantan at night, steep thatched roof, weathered wooden plank walls, wooden stairs leading up to a front terrace, warm amber terrace lamp glowing, looking up in fear, her small dark midwife bag slipping from her hand, a flying female head, long black hair trailing loose in the wind, dark silhouette with glowing amber eyes, dark shadowy tendrils hanging below the neck as a vague dark silhouette, no blood, no gore detail, no visible wound, descending slowly toward her from the sky. No text, no watermark."
- **Catatan transisi:** Kepala berhenti turun di ketinggian teras, mengambang diam di depan Sari. Sari kaku di tangga.
- **Gerak (opsional):** Kepala turun perlahan (SATU objek bergerak). Sari, rumah, dan kabut DIAM.

### Shot 10 — 0:27–0:30 — Sunyi
- **Deskripsi visual:** EXTREME CLOSE-UP: mata Sari membesar, pantulan kecil cahaya amber di matanya, wajah tegang menahan napas. Latar gelap total — hanya wajahnya. Sunyi.
- **VO narator:** "Sunyi, kepala berhenti mengambang."
- **Image prompt (JSON):** "Horor Storybook 2D, 2D storybook illustration, flat cel shading, clean black ink outlines, not real footage, not 3D. Dark teal-blue night palette dominant with a small warm amber reflection. Extreme close-up of the face of Sari, a woman in her thirties, Indonesian village midwife, dark indigo kebaya with long sleeves and small buttons, dark brown selendang shawl draped over one shoulder, long black hair in a low bun, calm face, eyes wide with fear, a small warm amber reflection in her eyes, holding her breath, dark background, total silence. No text, no watermark."
- **Catatan transisi:** Mata Sari tetap membesar, diam menatap. Frame sunyi dan diam total.
- **Gerak (opsional):** — (diam total; sunyi sebelum twist).

### Shot 11 — 0:30–0:33 — Twist
- **Deskripsi visual:** PORTRAIT: Sari di teras rumah panggungnya, menatap kepala terbang yang mengambang di depannya. Di jendela-jendela rumah tetangga yang gelap, siluet warga mengintip — mereka sudah tahu, tidak ada yang terkejut. (Nada misterius rendah.)
- **VO narator:** "Tiap Jumat... Sari berubah tanpa sadar."
- **Image prompt (JSON):** "Horor Storybook 2D, 2D storybook illustration, flat cel shading, clean black ink outlines, not real footage, not 3D. Dark teal-blue night palette dominant with warm amber lamp light, grey-blue fog. Portrait shot of Sari, a woman in her thirties, Indonesian village midwife, dark indigo kebaya with long sleeves and small buttons, dark brown selendang shawl draped over one shoulder, long black hair in a low bun, calm face, slim build, standing on the front terrace of one wooden stilt house in Kalimantan at night, steep thatched roof, weathered wooden plank walls, wooden stairs leading up to a front terrace, warm amber terrace lamp glowing, staring at a flying female head, long black hair trailing loose in the wind, dark silhouette with glowing amber eyes, dark shadowy tendrils hanging below the neck as a vague dark silhouette, no blood, no gore detail, no visible wound, hovering in front of her, in the dark windows of neighbouring stilt houses, dark silhouettes of villagers peeking out, calm and unsurprised, grey-blue fog. No text, no watermark."
- **Catatan transisi:** Sari diam di teras, kepala diam mengambang di depannya. Warga diam di jendela. Twist dibiarkan meresap.
- **Gerak (opsional):** — (diam; twist dibiarkan meresap).

### Shot 12 — 0:33–0:36 — Konfrontasi
- **Deskripsi visual:** PORTRAIT: Sari melangkah maju selangkah dari teras, mengulurkan tangan ke arah kepala terbang yang mengambang diam menunggunya. Mata kepala itu — mata Sari sendiri — menatapnya tenang, tidak menyerang.
- **VO narator:** "Sari mendekat... kepala itu menunggu."
- **Image prompt (JSON):** "Horor Storybook 2D, 2D storybook illustration, flat cel shading, clean black ink outlines, not real footage, not 3D. Dark teal-blue night palette dominant with warm amber lamp light, grey-blue fog. Portrait shot of Sari, a woman in her thirties, Indonesian village midwife, dark indigo kebaya with long sleeves and small buttons, dark brown selendang shawl draped over one shoulder, long black hair in a low bun, calm face, slim build, stepping forward from the front terrace of one wooden stilt house in Kalimantan at night, steep thatched roof, weathered wooden plank walls, wooden stairs leading up to a front terrace, warm amber terrace lamp glowing, reaching one hand toward a flying female head, long black hair trailing loose in the wind, dark silhouette with glowing amber eyes, dark shadowy tendrils hanging below the neck as a vague dark silhouette, no blood, no gore detail, no visible wound, hovering still and waiting in front of her, its calm glowing amber eyes staring back at her. No text, no watermark."
- **Catatan transisi:** Sari berhenti selangkah dari kepala, tangan terulur, diam. Kepala diam mengambang. Kedua pose netral.
- **Gerak (opsional):** Sari melangkah maju (SATU objek bergerak), lalu berhenti dalam pose netral. Kepala, rumah, dan latar DIAM.

### Shot 13 — 0:36–0:39 — Aftermath + pertanyaan
- **Deskripsi visual:** WIDE: subuh. Rumah panggung Sari dalam cahaya dingin biru-abu. Halaman kosong — hanya sehelai rambut hitam panjang tertinggal di anak tangga. Di jendela atas, siluet Sari berdiri diam menatap jalan desa yang berkabut.
- **VO narator:** "Kalau lehermu terasa ringan, berani ngaca?"
- **Image prompt (JSON):** "Horor Storybook 2D, 2D storybook illustration, flat cel shading, clean black ink outlines, not real footage, not 3D. Cold grey-blue dawn light, thin grey fog, spiky black grass silhouettes along the bottom edge. Wide shot at dawn of one wooden stilt house in Kalimantan, steep thatched roof, weathered wooden plank walls, wooden stairs leading up to a front terrace, the terrace lamp now out, dirt village road in front, thin grey fog, the yard empty, a single long black hair left on a wooden step, the dark silhouette of Sari, a woman in her thirties, Indonesian village midwife, dark indigo kebaya with long sleeves and small buttons, dark brown selendang shawl draped over one shoulder, long black hair in a low bun, standing still at the upper window looking out at the foggy village road. No text, no watermark."
- **Catatan transisi:** Gambar terakhir diam — end frame. Tidak ada gerakan tokoh tersisa.
- **Gerak (opsional):** Kabut tipis melayang pelan. Halaman dan rumah DIAM.

## Catatan
- Transisi: hard cut hanya di pose netral/selesai (aturan PDF).
- Total kata VO: 64 kata, tiap shot 5-7 kata (tempo natural, tanpa atempo).
- "..." hanya di shot 8, 11, 12 (reveal + twist + konfrontasi). Kalau segmen VO masih tumpah dari slot 3 detik: sintesis ulang dulu, baru pangkas kata; slot twist/closing boleh diperpanjang (shot 12 = 4.5s) seperti pelajaran Lentera.
- Kuyang digambarkan SILUET GELAP saja — organ menggantung hanya siluet gelap samar, tanpa darah, tanpa luka detail, tanpa gore eksplisit (aturan template + brief).
- Keputusan twist: shot 8 reveal wajah Kuyang = wajah Sari (visual), shot 11 baru dijelaskan lewat VO bahwa Sari berubah tiap Jumat tanpa sadar dan warga sudah lama tahu — twist dua lapis supaya penonton sempat menebak dulu sebelum dikonfirmasi.
- Shot rawan tumpah: shot 8 (VO 5 kata + jeda "..." ~1 detik + bisikan cenderung lebih lambat) dan shot 11 (6 kata + jeda "..."). Kalau tumpah: sintesis ulang dulu; kalau masih tumpah, hapus "..." di shot 11 (jadi "Tiap Jumat, Sari berubah tanpa sadar") atau pangkas "tanpa sadar".
- Shot 13 memakai pertanyaan penutup dari brief ("Kalau kamu bangun dan lehermu terasa ringan — berani ngaca?") yang dipangkas jadi "Kalau lehermu terasa ringan, berani ngaca?" (6 kata) supaya muat di slot 3 detik — intinya sama.
