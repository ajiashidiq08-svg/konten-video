# Panduan Produksi Mingguan

Pemilik: Aji (CEO, approve). Pelaksana: Claude (riset, naskah, video, jadwal).

## Akun dan ID

- Buffer organization "My organization": `6b17d03bc4394da227646cff`
- Instagram @cekalatdulu: channel `6b1851c05ead0a865d5e18c6` (Reels: type reel, shouldShareToFeed true)
- TikTok @cekalatdulu: channel `6b1851f65ead0a865d5e1e90`
- YouTube Melek Emas (@melekemasid): channel `6b1858075ead0a865d5ed633` (type short, categoryId 27, madeForKids false)
- ElevenLabs model `eleven_v4`. Suara alat: Ucan `9xbpr4eAs6X2XRr5hfZ3`. Suara emas: Reyy `wMKUNhmaI6q0edIyjs4l`.
- Video disimpan di repo ini, branch `videos`. Link untuk Buffer:
  `https://raw.githubusercontent.com/ajiashidiq08-svg/konten-video/videos/<nama-file>.mp4`
- Unduh audio ElevenLabs dari domain `elevenlabsusercontent.com` (sudah diizinkan).

## Jadwal tayang (berdasarkan riset, ditinjau ulang tiap 2–3 minggu pakai insight akun)

| Akun | Frekuensi | Hari | Jam WIB |
|---|---|---|---|
| IG Reels @cekalatdulu | 3x/minggu, berseri | Sel, Kam, Min | 19.00 |
| TikTok @cekalatdulu | 3x/minggu (video sama dengan IG) | Sel, Kam, Min | 19.50 |
| YouTube Shorts Melek Emas | 2x/minggu | Jum 16.00, Sab 17.00 | lihat kolom hari |

Satu video alat dipakai untuk IG dan TikTok sekaligus. Total produksi: 3 video alat + 2 video emas per minggu. Video alat dibuat berseri: tiap video ditutup dengan bocoran topik berikutnya.

Hemat kredit ElevenLabs: generate 1 versi suara saja (generations_count 1), ~600 kredit per video.
Paket gratis tidak punya lisensi komersial: sebelum akun dimonetisasi, pakai paket Starter (30.000 kredit/bulan) atau ganti ke suara Aji sendiri.

## Alur mingguan

1. Ambil ide teratas `[ ]` dari `IDE-KONTEN.md`. Riset tren minggu ini dan tambah minimal 5 ide baru per akun.
2. Tulis naskah gaya ngobrol santai. Struktur wajib: hook di detik 0 (tanpa logo), rasa penasaran di detik 3–6 yang baru dijawab di akhir, 3 poin, ringkasan, ajakan simpan & follow, logo di akhir.
3. Voice over (kalau pakai): generate di ElevenLabs, unduh versi pertama, cari jeda dengan `ffmpeg silencedetect`, susun timing scene.
4. Render dengan skrip di `tools/` (lihat `tools/v2.py` dan `tools/obeng.py` sebagai template; `tools/sfx.py` untuk efek suara). Ukuran 1080x1920, 30 fps.
5. Kirim semua video + caption + jadwal ke Aji untuk approve. Jangan jadwalkan sebelum approve.
6. Setelah approve: commit video ke branch `videos`, push, lalu buat postingan terjadwal di Buffer dengan link raw di atas.
7. Tandai ide `[x]`, commit `IDE-KONTEN.md`.

## Aturan konten

- Fase sekarang: edukasi & perkenalan, kejar follower. Belum ada keranjang kuning / link produk sampai Aji bilang mulai affiliate.
- Jangan pernah mengarang hasil uji produk atau angka. Klaim harus umum dan benar.
- Konten emas: edukasi, bukan ajakan beli/jual, tidak ada janji untung, cantumkan disclaimer.
- Tanpa backsound di IG/TikTok (keputusan Aji); voice over + efek suara saja.
- Caption (keputusan Aji, 12 Des):
  - Baris pertama = umpan biar orang mau nonton: masalah/rasa penasaran, JANGAN bocorin jawabannya (contoh pola: "Nomor 3 ini yang bikin tembok lu retak 😬 cek sebelum beli"). Jangan tulis daftar jawaban lengkap di caption.
  - Hashtag campuran: 2–3 niche spesifik topik (mis. #matabor #alatbangunan #tukang) + 2–3 yang rame/FYP (mis. #fyp #fypシ #viral) + #cekalatdulu. Total 6–9.
  - Tiap Minggu sebelum produksi: cek hashtag yang lagi naik di niche rumah/alat/DIY (mis. TikTok Creative Center). Pakai hanya yang memang terlihat naik di sumber; jangan ngarang.
- Gaya visual: latar #141414, kuning #FFC400 (alat) / emas #F2C14E (emas), font Poppins, garis progres di atas.

## Belajar dari data
- SEBELUM nulis script, baca PELAJARAN.md dan terapkan semua poin di "Pelajaran yang sudah terbukti".
- Tiap video baru harus bisa dijelaskan: pelajaran mana yang diterapkan, dan hipotesis mana yang lagi dites.

## Prioritas
- Ide bertanda **PRIORITAS** di IDE-KONTEN.md wajib masuk produksi minggu itu, sebelum ide lain.
- Ide dari komentar penonton: sebut akun yang ngasih masukan di caption (ucapan terima kasih).

## Sistem Batch (biar penonton gak bosan)
- **Batch 1: "Kenalan Alat"** (gaya sekarang: latar gelap, kuning #FFC400, 3 poin, kartu ringkasan, CTA "video berikutnya"). Target 30–50 video IG/TikTok.
- Penghitung batch 1: 7 video (Alat 00 bor, 02 obeng, 03 mata bor, 04 fisher, 05 paku, 06 bor hebel, 07 tang). Update angka ini tiap upload.
- Di dalam batch tetap ada variasi kecil tiap minggu: ganti tipe hook (pertanyaan / salah kaprah / angka), urutan scene, ilustrasi hook baru, warna aksen per seri.
- Saat batch 1 mencapai ±30 video, usulkan 2–3 gaya batch 2 ke Aji (contoh: "Mitos vs Fakta", "Salah vs Benar" split-screen, "Tebak Alatnya" kuis, palet warna baru). Ganti gaya hanya setelah Aji pilih.
- Engine seri: tools/seri.py (builder umum) + tools/seri3.py (contoh pemakaian).

## Selalu update & berkembang (arahan Aji, 13 Des)
- Tiap minggu, di ketiga platform (IG, TikTok, YouTube), minimal 1 video per akun harus nyambung ke berita/tren minggu itu (harga emas terbaru, musim/cuaca, produk yang lagi rame, kejadian yang lagi dibahas). Cantumkan sumber + tanggal di caption kalau pakai angka.
- Tiap minggu wajib ada minimal 1 hal baru yang dites (hook, gaya visual, format, CTA, jam, hashtag) dan dicatat di PELAJARAN.md sebagai hipotesis. Jangan ulang format yang sama persis terus-terusan.
- Video Melek Emas ditutup ajakan subscribe + bocoran topik video berikutnya (sama seperti seri alat).
- Laporan ke Aji tiap Minggu sebutkan: berita apa yang dipakai, dan apa yang baru/berkembang minggu ini.
