"""Naskah VO minggu 53 (tayang 29 Des 2026 - 3 Jan 2027). Satu entri per scene, urut.
Alat: banjir (berita BMKG 21 Des + PLN), mur, satubor (DM @catatansiboi_) -> naskah dari minggu 52 yang belum pernah tayang,
CTA/berita diperbarui. Emas: naik (berita CNBC 24 Des: emas 2026 turun), spread (hook baru "bisa rugi kalau...")."""

NASKAH = {
    # ---------- @cekalatdulu (suara Ucan) ----------
    "banjir": [
        "Jangan colok dulu! Air masuk rumah, listriknya gimana?",
        "BMKG ngingetin hujan lebat selama libur Nataru. Ini tiga langkah dari PLN, nomor tiga paling sering dilupain.",
        "Satu, air mulai masuk? Matiin MCB, selama panelnya masih kering. Air udah sampai meteran? Jangan didekati, telepon PLN satu dua tiga.",
        "Dua, cabut semua colokan, pindahin barang elektronik ke tempat tinggi.",
        "Tiga, pas air udah surut, jangan langsung nyalain. Instalasinya dicek dulu sama petugas atau teknisi.",
        "Inget: MCB mati, colokan dicabut, cek dulu sebelum nyala. Simpan videonya.",
        "Follow cekalatdulu buat info lainnya. Video berikutnya: mur jadi bulat gara-gara salah kunci. Daerah lu udah hujan deras? Tulis di komen.",
    ],
    "mur": [
        "Mur lu jadi bulat? Bukan murnya yang jelek.",
        "Ada tiga kunci buat mur. Cuma satu yang aman buat mur keras, jawabannya di akhir.",
        "Satu, kunci pas. Cuma nyengkeram dua sisi. Murnya keras? Gampang selip, sudutnya kemakan.",
        "Dua, kunci inggris. Bisa disetel, tapi rahangnya wajib dirapetin. Longgar dikit, mur dol.",
        "Tiga, kunci ring. Nyengkeram semua sudut, tenaganya rata.",
        "Jadi buat mur keras: kunci ring. Kunci pas buat yang ringan, kunci inggris kalau ukurannya gak ada. Simpan videonya.",
        "Follow cekalatdulu buat info alat lainnya. Video berikutnya: cuma mau beli satu bor, pilih yang mana? Lu tim kunci pas atau kunci ring? Tulis di komen.",
    ],
    "satubor": [
        "Cuma mau beli satu bor? Salah pilih, ujungnya beli dua.",
        "Ada tiga tulisan yang wajib dicek di kotaknya. Nomor tiga paling sering dilewatin.",
        "Satu, mode palu, atau hammer. Ini yang bikin bor tembus tembok bata dan beton.",
        "Dua, kecepatan bisa diatur. Ngebor besi kanopi butuh putaran pelan dan stabil.",
        "Tiga, bisa putar balik, atau reverse. Buat lepas sekrup, atau narik mata bor yang nyangkut.",
        "Jadi cek tiga ini: hammer, speed, reverse. Ada semua? Buat kerjaan rumah biasanya udah cukup. Simpan videonya.",
        "Follow cekalatdulu buat info alat lainnya. Video berikutnya: kunci L versus torx. Lu udah punya bor, atau masih pinjem tetangga? Tulis di komen.",
    ],
    # ---------- Melek Emas (suara Reyy) ----------
    "naik": [
        "Katanya emas pasti naik. Beneran?",
        "Tahun ini, harga emas dunia malah turun sekitar enam belas persen. Kok bisa? Jawabannya di akhir.",
        "Satu, Januari lalu emas cetak rekor. Sekarang sekitar tiga puluh lima persen di bawah puncaknya.",
        "Dua, bukan pertama kali. Tahun dua ribu tiga belas, emas juga turun sekitar dua puluh delapan persen.",
        "Tiga, harga di sini ikut. Antam satu gram sekarang lebih murah dari Natal tahun lalu.",
        "Kenapa turun? Bunga tinggi dan dolar kuat. Emas gak ngasih bunga, jadi pas bunga tinggi, emas kurang dilirik.",
        "Ringkasnya: emas bisa turun, kadang bertahun-tahun. Pahami risikonya dulu. Simpan videonya.",
        "Subscribe Melek Emas buat info emas lainnya. Video berikutnya: bisa rugi kalau lu gak tau satu hal ini.",
    ],
    "spread": [
        "Lu bisa rugi beli emas, kalau gak tau satu hal ini.",
        "Dan ini bukan soal harga naik turun. Jawabannya di akhir.",
        "Satu, toko emas punya dua harga: harga jual ke lu, dan harga beli balik, namanya buyback.",
        "Dua, dua puluh lima Desember, Antam satu gram dijual dua juta empat ratus empat puluh dua ribu. Buyback dua juta seratus tujuh puluh dua ribu.",
        "Tiga, selisihnya dua ratus tujuh puluh ribu per gram.",
        "Itulah spread. Beli hari ini, jual hari ini, nilainya langsung kurang sekitar sebelas persen, belum pajak.",
        "Ringkasnya: cek harga jual dan buyback, jangan cuma satu. Simpan videonya.",
        "Subscribe Melek Emas buat info emas lainnya. Video berikutnya: emas delapan belas karat itu emasnya berapa persen?",
    ],
}

U, R = "9xbpr4eAs6X2XRr5hfZ3", "wMKUNhmaI6q0edIyjs4l"
VOICE = {"banjir": U, "mur": U, "satubor": U, "naik": R, "spread": R}

def prompt(key):
    return " ".join(NASKAH[key])

def est_durs(key, cps=14.0, gap=0.35):
    return [round(len(s) / cps + gap, 2) for s in NASKAH[key]]

if __name__ == "__main__":
    tot = 0
    for k in NASKAH:
        d = est_durs(k); tot += len(prompt(k))
        print(k, len(prompt(k)), "chars", round(sum(d), 1), "dtk")
    print("total chars", tot)
