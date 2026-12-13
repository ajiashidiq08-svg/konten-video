"""Melek Emas 02 (fisik vs digital vs tabungan) & 03 (kenapa Au). Format sama dengan seri alat:
hook di frame 0, open loop, 3 poin, ringkasan, CTA + logo, progress bar emas. Konten edukasi."""
import sys, math
from engine import *
from w51 import rot, render_abs, mix_audio
import sfx

BG = "#141414"; GOLD = "#F2C14E"; WHITE = "#FFFFFF"; GRAY = "#BDBDBD"; GREEN = "#3DDC84"; RED = "#FF5A5F"; ORANGE = "#FF9F43"
DISC = "Konten edukasi, bukan ajakan beli atau jual."
def C(h, bg, a): return mix(hex2rgb(h), bg, a)

def label(d, bg):
    pill(d, bg, 1, 0, "EDUKASI EMAS", W // 2, 290, 34, "#2A2A2A", GOLD)

def logo_emas(d, bg, cx, cy, R, a):
    if a <= 0 or R <= 1: return
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=C(GOLD, bg, a))
    r2 = R * 0.88
    d.ellipse((cx - r2, cy - r2, cx + r2, cy + r2), outline=C("#C9932B", bg, a), width=max(1, int(R * 0.04)))
    d.text((cx, cy - R * 0.08), "Au", font=F(max(1, int(R * 0.95))), fill=C("#141414", bg, a), anchor="mm")
    d.text((cx, cy + R * 0.52), "MELEK EMAS", font=F(max(1, int(R * 0.15))), fill=C("#141414", bg, a), anchor="mm")

def check(d, cx, cy, r, col, bgc):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    d.line((cx - r*0.45, cy, cx - r*0.1, cy + r*0.35, cx + r*0.5, cy - r*0.35), fill=bgc, width=max(2, int(r * 0.22)), joint="curve")

def warn(d, cx, cy, r, col, bgc):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    d.text((cx, cy + 1), "!", font=F(int(r * 1.5)), fill=bgc, anchor="mm")

# ---------- icons ----------
def bars(d, bg, cx, cy, a, s):
    gold_bar(d, bg, cx, cy + 30 * s, 230, a, s)
    gold_bar(d, bg, cx, cy - 55 * s, 150, a, s)

def cert(d, bg, cx, cy, a, s):
    d.rounded_rectangle((cx - 90 * s, cy - 120 * s, cx + 90 * s, cy + 120 * s), radius=12 * s, fill=C("#F4F1E8", bg, a))
    for i in range(5):
        yy = cy - 70 * s + i * 32 * s
        d.line((cx - 60 * s, yy, cx + (60 if i % 2 else 30) * s, yy), fill=C("#B5AE9C", bg, a), width=max(1, int(8 * s)))
    d.ellipse((cx + 20 * s, cy + 60 * s, cx + 70 * s, cy + 110 * s), fill=C(GOLD, bg, a))

def phone(d, bg, cx, cy, a, s):
    d.rounded_rectangle((cx - 100 * s, cy - 180 * s, cx + 100 * s, cy + 180 * s), radius=28 * s, fill=C("#3A3A3A", bg, a))
    d.rounded_rectangle((cx - 84 * s, cy - 150 * s, cx + 84 * s, cy + 150 * s), radius=14 * s, fill=C("#1E1E1E", bg, a))
    r = 52 * s
    d.ellipse((cx - r, cy - 40 * s - r, cx + r, cy - 40 * s + r), fill=C(GOLD, bg, a))
    d.text((cx, cy - 40 * s), "Au", font=F(max(1, int(46 * s))), fill=C("#141414", bg, a), anchor="mm")
    d.text((cx, cy + 60 * s), "0,1 gr", font=F(max(1, int(36 * s))), fill=C(GOLD, bg, a), anchor="mm")

def book(d, bg, cx, cy, a, s):
    d.rounded_rectangle((cx - 130 * s, cy - 160 * s, cx + 130 * s, cy + 160 * s), radius=16 * s, fill=C("#2F5D8A", bg, a))
    d.rectangle((cx - 130 * s, cy - 40 * s, cx + 130 * s, cy - 10 * s), fill=C(GOLD, bg, a))
    d.text((cx, cy + 70 * s), "gram", font=F(max(1, int(52 * s))), fill=C(WHITE, bg, a), anchor="mm")

def tile(d, bg, cx, cy, s, a, num, sym, name, hot=True):
    w = 260 * s
    fill = GOLD if hot else "#2A2A2A"; tc = "#141414" if hot else WHITE
    d.rounded_rectangle((cx - w / 2, cy - w / 2, cx + w / 2, cy + w / 2), radius=22 * s, fill=C(fill, bg, a),
                        outline=C(GOLD, bg, a), width=max(1, int(6 * s)))
    d.text((cx - w / 2 + 22 * s, cy - w / 2 + 16 * s), num, font=F(max(1, int(40 * s))), fill=C(tc, bg, a))
    d.text((cx, cy + 4 * s), sym, font=F(max(1, int(120 * s))), fill=C(tc, bg, a), anchor="mm")
    d.text((cx, cy + w / 2 - 34 * s), name, font=F(max(1, int(32 * s)), "Medium"), fill=C(tc, bg, a), anchor="mm")

def pop_in(fn, t0):
    def f(d, bg, t):
        p = prog(t, t0, 0.45)
        if p > 0: fn(d, bg, clamp(p * 2), ease_back(p))
    return f

# ---------- scenes ----------
def hook(title, hl, art, sub, sub_t):
    def draw(d, bg, t):
        text_block(d, bg, t, -1, title, 360, 112, WHITE, highlight=hl, hcolor=GOLD, lh=1.05)
        art(d, bg, t)
        text_block(d, bg, t, sub_t, sub, 1330, 58, RED, width=980)
    return draw

def point(num, name, alias, art, bullets, ncol=GOLD):
    def draw(d, bg, t):
        label(d, bg)
        badge(d, bg, t, 0.0, num, W // 2, 430, 62, ncol, size=58)
        text_block(d, bg, t, 0.1, name, 520, 88, GOLD, lh=1.1)
        text_block(d, bg, t, 0.25, alias, 630, 40, GRAY, weight="Medium")
        art(d, bg, t)
        for i, (b, kind, tt) in enumerate(bullets):
            a = ease_out(prog(t, tt, 0.35))
            if a <= 0: continue
            yy = 1200 + i * 96 + (1 - a) * 30
            (check if kind == "+" else warn)(d, 170, yy + 26, 24, C(GREEN if kind == "+" else ORANGE, bg, a), C(BG, bg, 1))
            d.text((220, yy), b, font=F(46, "Medium"), fill=C(WHITE, bg, a))
    return draw

def summary(top, big, rows, save_t, note=None):
    def draw(d, bg, t):
        label(d, bg)
        text_block(d, bg, t, 0.0, top, 420, 56, WHITE, weight="Medium")
        text_block(d, bg, t, 0.1, big, 500, 74, GOLD, lh=1.05, width=980)
        for i, (l, r, tt) in enumerate(rows):
            a = ease_out(prog(t, tt, 0.3))
            if a <= 0: continue
            yy = 700 + i * 140 + (1 - a) * 30
            d.rounded_rectangle((90, yy, 990, yy + 112), radius=28, fill=C("#222222", bg, a))
            d.text((140, yy + 56), l, font=F(40, "Medium"), fill=C(GRAY, bg, a), anchor="lm")
            d.text((950, yy + 56), r, font=F(44), fill=C(GOLD, bg, a), anchor="rm")
        y_s = 700 + len(rows) * 140 + 40
        pill(d, bg, t, save_t, "SIMPAN VIDEO INI", W // 2, y_s + 30, 40, GOLD, "#111111")
    return draw

def cta(next_t=None, next_txt=None):
    def draw(d, bg, t):
        p = prog(t, 0.0, 0.5)
        logo_emas(d, bg, 540, 620, 200 * ease_back(p), clamp(p * 2))
        text_block(d, bg, t, 0.2, "Subscribe Melek Emas", 900, 70, WHITE, highlight={"MELEK", "EMAS"}, hcolor=GOLD)
        text_block(d, bg, t, 0.45, "Biar gak ketinggalan info emas", 1000, 44, GRAY, weight="Medium")
        if next_t is not None:
            pill(d, bg, t, next_t, "VIDEO BERIKUTNYA", W // 2, 1150, 34, GOLD, "#111111")
            text_block(d, bg, t, next_t + 0.15, next_txt, 1215, 54, WHITE, weight="Medium")
        text_block(d, bg, t, 0.6, DISC, 1420, 34, "#8A8A8A", weight="Regular")
    return draw

# ======================= EMAS 02 =======================
def e2_hook_art(d, bg, t):
    bars(d, bg, 300, 900, 1, 1.0)
    p = ease_out(clamp(t / 0.8))
    d.rectangle((450, 890, 450 + 160 * p, 910), fill=hex2rgb("#6E6E6E"))
    if p > 0.9: d.polygon([(610, 870), (650, 900), (610, 930)], fill=hex2rgb("#6E6E6E"))
    a = clamp((t - 0.6) / 0.4)
    if a > 0:
        d.rounded_rectangle((680, 800, 960, 1000), radius=30, fill=C("#2A2A2A", bg, a))
        d.text((820, 900), "Rp ?", font=F(80), fill=C(WHITE, bg, a), anchor="mm")
        arrow(d, bg, t, 1.2, 930, 1010, 140, False, RED, 26)

def e2_loop(d, bg, t):
    label(d, bg)
    text_block(d, bg, t, 0.0, "1 BIAYA YANG SERING DILUPAKAN", 400, 86, WHITE, highlight={"1", "BIAYA"}, hcolor=GOLD, lh=1.08)
    p = prog(t, 0.2, 0.5)
    if p > 0:
        r = 90 * ease_back(p) * (1 + 0.05 * math.sin(t * 6))
        d.ellipse((540 - r, 770 - r, 540 + r, 770 + r), fill=C(GOLD, bg, clamp(p * 2)))
        d.text((540, 774), "?", font=F(max(1, int(120 * ease_back(p)))), fill=C("#141414", bg, clamp(p * 2)), anchor="mm")
    text_block(d, bg, t, 7.92 - 5.4, "Jawabannya di akhir", 890, 50, GRAY, weight="Medium")
    text_block(d, bg, t, 9.84 - 5.4, "3 CARA PUNYA EMAS", 1020, 72, GOLD)
    for i, (fn, x) in enumerate(((bars, 230), (phone, 540), (book, 850))):
        p = prog(t, 10.08 - 5.4 + i * 0.25, 0.45)
        if p > 0: fn(d, bg, x, 1280, clamp(p * 2), ease_back(p) * 0.6)

def e2_spread(d, bg, t):
    label(d, bg)
    text_block(d, bg, t, 0.0, "Biaya yang sering dilupakan:", 410, 52, WHITE, weight="Medium")
    text_block(d, bg, t, 33.92 - 31.6, "SELISIH HARGA BELI & BUYBACK", 490, 74, GOLD, lh=1.05, width=980)
    for i, (lab, val, w, tt) in enumerate((("Harga beli", "Rp2.485.000", 900, 38.88), ("Harga buyback", "Rp2.195.000", int(900 * 2195 / 2485), 42.04))):
        a = ease_out(prog(t, tt - 31.6, 0.5))
        if a <= 0: continue
        yy = 760 + i * 190
        d.text((90, yy), lab, font=F(42, "Medium"), fill=C(GRAY, bg, a))
        d.rounded_rectangle((90, yy + 60, 90 + w * a, yy + 140), radius=20, fill=C(GOLD if i == 0 else "#C9932B", bg, a))
        d.text((90 + w * a - 24, yy + 100), val, font=F(46), fill=C("#141414", bg, a), anchor="rm")
    a = ease_out(prog(t, 42.7 - 31.6, 0.4))
    if a > 0:
        x0 = 90 + int(900 * 2195 / 2485)
        d.line((x0 + 12, 1050, 990, 1050), fill=C(RED, bg, a), width=6)
        d.line((x0 + 12, 1030, x0 + 12, 1070), fill=C(RED, bg, a), width=6); d.line((990, 1030, 990, 1070), fill=C(RED, bg, a), width=6)
    pill(d, bg, t, 42.7 - 31.6, "SELISIH Rp290.000 / GRAM", W // 2, 1170, 40, RED, WHITE)
    text_block(d, bg, t, 39.0 - 31.6, "Logam Mulia 1 gram, 11 Des 2026, sebelum pajak (sumber: Kontan). Harga berubah tiap hari.",
               1270, 32, "#8A8A8A", weight="Regular", width=900, lh=1.3)

E2 = [
    ("e0", 0.0, hook("LANGSUNG JUAL, RUGI?", {"RUGI?"}, e2_hook_art, "Balik utuh? Belum tentu.", 4.4)),
    ("e1", 5.4, e2_loop),
    ("e2", 11.5, point("1", "Emas fisik", "Logam mulia", pop_in(lambda d, bg, a, s: (bars(d, bg, 420, 900, a, s), cert(d, bg, 700, 900, a, s * 0.9)), 0.2),
        [("Bisa dipegang", "+", 13.2 - 11.5), ("Jaga sertifikat sendiri", "!", 14.72 - 11.5)])),
    ("e3", 17.75, point("2", "Emas digital", "Lewat aplikasi", pop_in(lambda d, bg, a, s: phone(d, bg, 540, 900, a, s), 0.2),
        [("Mulai nominal kecil", "+", 20.16 - 17.75), ("Cek izin resmi dulu", "!", 22.48 - 17.75)])),
    ("e4", 24.72, point("3", "Tabungan emas", "Saldo dicatat lembaga", pop_in(lambda d, bg, a, s: book(d, bg, 540, 900, a, s), 0.2),
        [("Saldo dalam gram", "+", 26.48 - 24.72), ("Cetak fisik ada biayanya", "!", 28.96 - 24.72)])),
    ("e5", 31.6, e2_spread),
    ("e6", 45.0, summary("Sebelum mutusin, cek:", "HARGA BELI & BUYBACK",
        [("Emas fisik", "Simpan sendiri", 0.15), ("Emas digital", "Cek izin", 0.4), ("Tabungan emas", "Biaya cetak", 0.65)], 47.54 - 45.0)),
    ("e7", 48.9, cta()),
]
E2_END = 53.5
E2_SFX = [[0.0, "whoosh", 0.8], [0.8, "pop", 0.8], [1.2, "err", 0.8], [4.4, "pop", 0.8], [5.6, "alert", 1], [9.84, "ding", 0.8],
          [10.08, "pop", 1], [10.33, "pop", 1], [10.58, "pop", 1], [13.2, "ding", 0.8], [14.72, "pop", 1], [20.16, "ding", 0.8],
          [22.48, "pop", 1], [26.48, "ding", 0.8], [28.96, "pop", 1], [33.92, "ding", 0.8], [38.88, "pop", 1], [42.04, "pop", 1],
          [42.7, "err", 0.9], [45.15, "pop", 1], [45.4, "pop", 1], [45.65, "pop", 1], [47.54, "ding", 0.8], [49.0, "ding", 0.6]]

# ======================= EMAS 03 =======================
def a0_art(d, bg, t):
    tile(d, bg, 540, 870, 1.4, 1, "79", "Au", "Emas")
    for i, (sym, x, tt) in enumerate((("E?", 330, 2.56), ("G?", 750, 3.12))):
        p = prog(t, tt, 0.4)
        if p > 0:
            a = clamp(p * 2)
            tile(d, bg, x, 1200, 0.7 * ease_back(p), a, "", sym, "", hot=False)
            if t > tt + 0.15:
                d.line((x - 80, 1120, x + 80, 1280), fill=hex2rgb(RED), width=10)

def a1_loop(d, bg, t):
    label(d, bg)
    text_block(d, bg, t, 0.0, "JAWABANNYA DARI BAHASA KUNO", 400, 78, WHITE, highlight={"BAHASA", "KUNO"}, hcolor=GOLD, lh=1.08)
    p = prog(t, 0.3, 0.5)
    if p > 0:   # scroll
        a = clamp(p * 2); s = ease_back(p)
        d.rounded_rectangle((540 - 230 * s, 780 - 120 * s, 540 + 230 * s, 780 + 120 * s), radius=10, fill=C("#E9DDBF", bg, a))
        for x in (-1, 1):
            d.rounded_rectangle((540 + x * 230 * s - 22 * s, 780 - 140 * s, 540 + x * 230 * s + 22 * s, 780 + 140 * s), radius=20, fill=C("#C8B68E", bg, a))
        d.text((540, 780), "? ? ?", font=F(max(1, int(80 * s))), fill=C("#8A6D3B", bg, a), anchor="mm")
    text_block(d, bg, t, 5.68 - 3.6, "Kita buka di akhir", 1000, 56, GRAY, weight="Medium")

def a3_art(d, bg, t):
    for sym, num, name, x, tt in (("Ag", "47", "Perak", 330, 16.24), ("Fe", "26", "Besi", 750, 17.88)):
        p = prog(t, tt - 12.95, 0.45)
        if p > 0: tile(d, bg, x, 900, 1.0 * ease_back(p), clamp(p * 2), num, sym, name, hot=False)

def a4_art(d, bg, t):
    p = prog(t, 23.76 - 21.0, 0.45)
    if p > 0:
        a = clamp(p * 2); s = ease_back(p)
        d.rounded_rectangle((540 - 300 * s, 900 - 90 * s, 540 + 300 * s, 900 + 90 * s), radius=30 * s, fill=C("#222222", bg, a), outline=C(GOLD, bg, a), width=5)
        d.text((540, 900), "XAU/USD", font=F(max(1, int(96 * s))), fill=C(GOLD, bg, a), anchor="mm")
    else:
        bars(d, bg, 540, 900, 1, 0.9)

def a5_reveal(d, bg, t):
    label(d, bg)
    text_block(d, bg, t, 0.0, "JADI, KENAPA Au?", 420, 84, WHITE, highlight={"AU?"}, hcolor=GOLD)
    p = prog(t, 32.56 - 29.5, 0.5)
    if p > 0:
        s = ease_back(p); a = clamp(p * 2)
        d.text((540, 780), "AURUM", font=F(max(1, int(170 * s))), fill=C(GOLD, bg, a), anchor="mm")
    text_block(d, bg, t, 33.16 - 29.5, "Bahasa Latin, artinya emas", 920, 56, WHITE, weight="Medium")
    p = prog(t, 33.6 - 29.5, 0.45)
    if p > 0:
        d.text((540, 1180), "AUrum = Au", font=F(max(1, int(84 * ease_back(p)))), fill=C(WHITE, bg, clamp(p * 2)), anchor="mm")

E3 = [
    ("a0", 0.0, hook("KENAPA Au?", {"AU?"}, a0_art, "Bukan E, bukan G", 2.3)),
    ("a1", 3.6, a1_loop),
    ("a2", 6.9, point("1", "Simbol kimia", "Tabel periodik unsur", pop_in(lambda d, bg, a, s: tile(d, bg, 540, 900, 1.3 * s, a, "79", "Au", "Emas"), 0.2),
        [("Simbolnya: Au", "+", 8.56 - 6.9), ("Nomor atom: 79", "+", 10.88 - 6.9)])),
    ("a3", 12.95, point("2", "Bukan dari Inggris", "Simbol dari nama lama", a3_art,
        [("Gold, tapi bukan G", "!", 14.48 - 12.95), ("Perak Ag, besi Fe", "+", 17.88 - 12.95)])),
    ("a4", 21.0, point("3", "Kode pasar: XAU", "Pasar emas dunia", a4_art,
        [("Harga per troy ounce", "+", 25.44 - 21.0), ("1 troy oz ≈ 31,1 gram", "+", 27.12 - 21.0)])),
    ("a5", 29.5, a5_reveal),
    ("a6", 34.4, summary("Ringkasnya:", "EMAS = Au", [("Simbol kimia", "Au", 0.15), ("Nomor atom", "79", 0.4), ("Kode pasar", "XAU", 0.65),
        ("Bahasa Latin", "Aurum", 0.9)], 37.19 - 34.4)),
    ("a7", 38.2, cta(41.92 - 38.2, "Emas 24K vs 22K vs 18K")),
]
E3_END = 47.6
E3_SFX = [[0.0, "ding", 0.6], [2.56, "err", 0.8], [3.12, "err", 0.8], [3.9, "alert", 1], [8.56, "ding", 0.8], [10.88, "ding", 0.8],
          [14.48, "pop", 1], [16.24, "pop", 1], [17.88, "pop", 1], [23.76, "ding", 0.8], [25.44, "pop", 1], [27.12, "pop", 1],
          [32.56, "ding", 1], [33.6, "pop", 1], [34.55, "pop", 1], [34.8, "pop", 1], [35.05, "pop", 1], [35.3, "pop", 1],
          [37.19, "ding", 0.8], [38.3, "ding", 0.6], [41.92, "pop", 1]]

VIDS = {"emas2": (E2, E2_END, E2_SFX), "emas3": (E3, E3_END, E3_SFX)}

if __name__ == "__main__":
    which, mode = sys.argv[1], sys.argv[2]
    sc, end, ev = VIDS[which]
    for n, st, fn in sc[1:]:
        ev = ev + [[st - 0.12, "whoosh", 1]]
    if mode == "stills":
        render_abs(sc, end, None, GOLD, BG, stills=True, prefix=which)
    else:
        render_abs(sc, end, f"{which}_silent.mp4", GOLD, BG, prefix=which)
        sfx.build(ev, end, f"{which}_sfx.wav")
        mix_audio(f"{which}_silent.mp4", sys.argv[3], f"{which}_sfx.wav", sys.argv[4])
