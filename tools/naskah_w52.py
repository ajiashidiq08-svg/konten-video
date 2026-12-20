"""Naskah VO minggu 52 (21-27 Des 2026). Satu entri per scene, urut. Dipakai untuk prompt ElevenLabs
dan untuk estimasi timing draft (sebelum VO ada). Setelah VO ada: jalankan retime (lihat w52.py)."""

NASKAH = {
    # ---------- @cekalatdulu (suara Ucan) ----------
    "mur": [
        "Mur lu jadi bulat? Bukan murnya yang jelek.",
        "Ada tiga kunci buat mur. Cuma satu yang aman buat mur keras, jawabannya di akhir.",
        "Satu, kunci pas. Cuma nyengkeram dua sisi. Murnya keras? Gampang selip, sudutnya kemakan.",
        "Dua, kunci inggris. Bisa disetel, tapi rahangnya wajib dirapetin. Longgar dikit, mur dol.",
        "Tiga, kunci ring. Nyengkeram semua sudut, tenaganya rata.",
        "Jadi buat mur keras: kunci ring. Kunci pas buat yang ringan, kunci inggris kalau ukurannya gak ada. Simpan videonya.",
        "Follow cekalatdulu buat info alat lainnya. Video berikutnya: listrik pas banjir. Lu tim kunci pas atau kunci ring? Tulis di komen.",
    ],
    "banjir": [
        "Jangan colok dulu! Air masuk rumah, listriknya gimana?",
        "BMKG ngingetin hujan lebat jelang Nataru. Ini tiga langkah dari PLN, nomor tiga paling sering dilupain.",
        "Satu, air mulai masuk? Matiin MCB, selama panelnya masih kering. Air udah sampai meteran? Jangan didekati, telepon PLN satu dua tiga.",
        "Dua, cabut semua colokan, pindahin barang elektronik ke tempat tinggi.",
        "Tiga, pas air udah surut, jangan langsung nyalain. Instalasinya dicek dulu sama petugas atau teknisi.",
        "Inget: MCB mati, colokan dicabut, cek dulu sebelum nyala. Simpan videonya.",
        "Follow cekalatdulu buat info lainnya. Video berikutnya: cuma mau beli satu bor, pilih yang mana? Daerah lu udah hujan deras? Tulis di komen.",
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
    "karat": [
        "Emas delapan belas karat, itu emasnya berapa persen?",
        "Bukan delapan belas persen. Jawabannya di akhir.",
        "Satu, karat itu skala dua puluh empat bagian. Dua puluh empat karat artinya hampir murni.",
        "Dua, dua puluh dua karat, artinya dua puluh dua dari dua puluh empat bagian. Sekitar sembilan puluh dua persen.",
        "Tiga, emas murni itu lunak. Makanya perhiasan dicampur logam lain, biar lebih kuat.",
        "Jadi, delapan belas karat itu delapan belas dibagi dua puluh empat: tujuh puluh lima persen emas.",
        "Ringkasnya: makin kecil karatnya, makin sedikit emasnya. Simpan videonya.",
        "Subscribe Melek Emas buat info emas lainnya. Video berikutnya: kenapa rapat The Fed bikin harga emas gerak.",
    ],
    "fed": [
        "Rapatnya di Amerika, kok harga emas di sini ikut gerak?",
        "Desember ini, The Fed naikin suku bunga jadi empat koma dua lima persen. Kenapa ngaruh ke emas? Jawabannya di akhir.",
        "Satu, emas gak ngasih bunga. Kalau bunga deposito dan obligasi naik, sebagian orang lirik ke sana.",
        "Dua, suku bunga naik biasanya bikin dolar menguat. Dan harga emas dunia dihitung pakai dolar.",
        "Tiga, harga emas di sini ikut harga dunia dan kurs rupiah. Itu sebabnya angka di toko ikut naik turun.",
        "Jadi jawabannya: biaya peluang. Pegang emas artinya ngelewatin bunga. Tapi ini bukan rumus pasti, faktor lain juga ngaruh.",
        "Ringkasnya: bunga naik, dolar kuat, emas sering tertekan. Simpan videonya.",
        "Subscribe Melek Emas buat info emas lainnya. Video berikutnya: perhiasan versus logam mulia.",
    ],
}

VOICE = {"mur": "9xbpr4eAs6X2XRr5hfZ3", "banjir": "9xbpr4eAs6X2XRr5hfZ3", "satubor": "9xbpr4eAs6X2XRr5hfZ3",
         "karat": "wMKUNhmaI6q0edIyjs4l", "fed": "wMKUNhmaI6q0edIyjs4l"}

def prompt(key):
    return " ".join(NASKAH[key])

def est_durs(key, cps=14.0, gap=0.35):
    """Draft timing: chars per second of Indonesian TTS (dari video lama ±14) + jeda antar kalimat."""
    return [round(len(s) / cps + gap, 2) for s in NASKAH[key]]

if __name__ == "__main__":
    for k in NASKAH:
        d = est_durs(k); print(k, len(prompt(k)), "chars", round(sum(d), 1), "dtk", d)
