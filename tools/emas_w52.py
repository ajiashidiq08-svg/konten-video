"""Melek Emas 04 (24K vs 22K vs 18K) & 05 (The Fed & emas, berita Des 2026). Format sama dengan emas_w51:
hook frame 0, open loop "jawabannya di akhir", 3 poin, jawaban, ringkasan, CTA subscribe + logo. Edukasi, bukan ajakan."""
import sys, math
from engine import *
from emas_w51 import (BG, GOLD, WHITE, GRAY, GREEN, RED, ORANGE, C, label, hook, point, summary, cta, bars, tile, pop_in)
from w51 import render_abs, mix_audio
from w52 import layout, sfx_events
import sfx

def src(d, bg, t, t0, txt, y=1560):
    text_block(d, bg, t, t0, txt, y, 30, "#8A8A8A", weight="Regular", width=900, lh=1.3)

# ---------- drawings ----------
def grid24(d, bg, cx, cy, filled, a, s=1.0, col=GOLD):
    """24 kotak (2 baris x 12): 'filled' kotak emas, sisanya abu (logam campuran)."""
    cw, gap = 62 * s, 10 * s
    x0 = cx - (12 * cw + 11 * gap) / 2
    for i in range(24):
        r, c = divmod(i, 12)
        x = x0 + c * (cw + gap); y = cy - cw - gap / 2 + r * (cw + gap)
        on = i < filled
        d.rounded_rectangle((x, y, x + cw, y + cw), radius=10 * s, fill=C(col if on else "#4A4A4A", bg, a))

def ring(d, bg, cx, cy, s, a, tag=None, dent=0.0):
    r = 140 * s
    d.ellipse((cx - r, cy - r * (1 - 0.18 * dent), cx + r, cy + r), outline=C(GOLD, bg, a), width=max(2, int(34 * s)))
    d.polygon([(cx - 40 * s, cy - r - 10 * s), (cx + 40 * s, cy - r - 10 * s), (cx, cy - r - 70 * s)], fill=C("#BFE9FF", bg, a))
    if tag:
        d.rounded_rectangle((cx + r * 0.6, cy + r * 0.4, cx + r * 0.6 + 190 * s, cy + r * 0.4 + 90 * s), radius=20 * s, fill=C(WHITE, bg, a))
        d.text((cx + r * 0.6 + 95 * s, cy + r * 0.4 + 45 * s), tag, font=F(max(1, int(56 * s))), fill=C("#141414", bg, a), anchor="mm")

def bank(d, bg, cx, cy, s, a, txt="THE FED"):
    c = C("#D9D9D9", bg, a)
    d.polygon([(cx - 200 * s, cy - 110 * s), (cx + 200 * s, cy - 110 * s), (cx, cy - 210 * s)], fill=c)
    for i in range(5):
        x = cx - 160 * s + i * 80 * s
        d.rectangle((x - 18 * s, cy - 95 * s, x + 18 * s, cy + 90 * s), fill=c)
    d.rectangle((cx - 210 * s, cy + 95 * s, cx + 210 * s, cy + 130 * s), fill=c)
    d.text((cx, cy + 175 * s), txt, font=F(max(1, int(50 * s))), fill=C(WHITE, bg, a), anchor="mm")

def coin(d, bg, cx, cy, r, a, sym="$", col="#3DDC84"):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=C(col, bg, a))
    d.ellipse((cx - r * 0.82, cy - r * 0.82, cx + r * 0.82, cy + r * 0.82), outline=C("#141414", bg, a), width=max(1, int(r * 0.06)))
    d.text((cx, cy + 2), sym, font=F(max(1, int(r * 1.1))), fill=C("#141414", bg, a), anchor="mm")

# ======================= EMAS 04: KARAT =======================
def k_hook_art(d, bg, t):
    ring(d, bg, 480, 1030, 1.2, 1, tag="18K")
    p = prog(t, 0.8, 0.45)
    if p > 0:
        d.text((540, 1360), "= ? %", font=F(max(1, int(120 * ease_back(p)))), fill=C(GOLD, bg, clamp(p * 2)), anchor="mm")

def k_loop(D):
    def draw(d, bg, t):
        label(d, bg)
        p = prog(t, 0.0, 0.4)
        if p > 0:
            a = clamp(p * 2)
            d.text((540, 520), "18%", font=F(max(1, int(170 * ease_back(p)))), fill=C(WHITE, bg, a), anchor="mm")
            if t > 0.35:
                q = ease_out(prog(t, 0.35, 0.3))
                d.line((340, 600, 340 + 400 * q, 440 - 0 * q), fill=hex2rgb(RED), width=16)
        text_block(d, bg, t, 0.2, "BUKAN", 640, 64, RED)
        text_block(d, bg, t, 0.45 * D, "Jawabannya di akhir", 780, 52, GRAY, weight="Medium")
        for i, (num, sym) in enumerate((("", "24K"), ("", "22K"), ("", "18K"))):
            q = prog(t, 0.55 * D + i * 0.2, 0.45)
            if q > 0: tile(d, bg, 230 + i * 310, 1150, 0.95 * ease_back(q), clamp(q * 2), num, sym, "karat", hot=(i == 2))
    return draw

def fill_art(n, D, t0f=0.3, pct=None):
    def f(d, bg, t):
        p = prog(t, 0.2, 0.45)
        if p <= 0: return
        a = clamp(p * 2)
        k = int(round(n * ease_out(prog(t, t0f * D, 1.0))))
        grid24(d, bg, 540, 860, k, a)
        d.text((540, 1010), f"{k} / 24 bagian emas", font=F(44, "Medium"), fill=C(WHITE, bg, a), anchor="mm")
        if pct and t > t0f * D + 1.0:
            q = prog(t, t0f * D + 1.0, 0.4)
            d.text((540, 1110), pct, font=F(max(1, int(66 * ease_back(q)))), fill=C(GOLD, bg, clamp(q * 2)), anchor="mm")
    return f

def soft_art(D):
    def f(d, bg, t):
        p = prog(t, 0.2, 0.45)
        if p <= 0: return
        a = clamp(p * 2)
        dent = ease_out(prog(t, 0.2 * D, 0.8)) * (1 - ease_out(prog(t, 0.6 * D, 0.8)))
        ring(d, bg, 480, 950, 0.95 * ease_back(p), a, dent=dent)
        q = prog(t, 0.6 * D, 0.45)
        if q > 0:
            for i, (sym, col) in enumerate((("Ag", "#C0C4C8"), ("Cu", "#C87A4A"))):
                coin(d, bg, 800 + i * 110, 980, 46 * ease_back(q), clamp(q * 2), sym, col)
            d.text((700, 980), "+", font=F(70), fill=C(WHITE, bg, clamp(q * 2)), anchor="mm")
    return f

def k_reveal(D):
    def draw(d, bg, t):
        label(d, bg)
        text_block(d, bg, t, 0.0, "JADI, 18K =", 400, 84, WHITE, highlight={"18K"}, hcolor=GOLD)
        k = int(round(18 * ease_out(prog(t, 0.15 * D, 1.0))))
        grid24(d, bg, 540, 640, k, 1)
        text_block(d, bg, t, 0.3 * D, "18 ÷ 24 = 0,75", 780, 64, WHITE, weight="Medium")
        p = prog(t, 0.6 * D, 0.5)
        if p > 0:
            d.text((540, 1050), "75%", font=F(max(1, int(220 * ease_back(p)))), fill=C(GOLD, bg, clamp(p * 2)), anchor="mm")
        text_block(d, bg, t, 0.75 * D, "emas, 25% logam lain", 1200, 52, GRAY, weight="Medium")
    return draw

def KARAT():
    return [
        ("k0", lambda D: hook("EMAS 18K, BERAPA PERSEN?", {"18K,"}, k_hook_art, "Bukan yang lu kira", D + 5)),
        ("k1", k_loop),
        ("k2", lambda D: point("1", "Skala 24 bagian", "24 karat = 24 dari 24", fill_art(24, D, 0.15, "24K ≈ 99,9%"),
            [("24K: hampir murni", "+", 0.6 * D)])),
        ("k3", lambda D: point("2", "22 karat", "22 dari 24 bagian", fill_art(22, D, 0.2, "≈ 91,7%"),
            [("Sekitar 91,7% emas", "+", 0.6 * D)])),
        ("k4", lambda D: point("3", "Emas murni lunak", "Makanya perhiasan dicampur", soft_art(D),
            [("Gampang penyok", "!", 0.25 * D), ("Dicampur biar lebih kuat", "+", 0.6 * D)])),
        ("k5", k_reveal),
        ("k6", lambda D: summary("Ringkasnya:", "MAKIN KECIL KARAT, MAKIN SEDIKIT EMAS",
            [("24 karat", "± 99,9%", 0.15 * D), ("22 karat", "± 91,7%", 0.3 * D), ("18 karat", "75%", 0.45 * D)], 0.8 * D)),
        ("k7", lambda D: cta(0.45 * D, "Kenapa The Fed bikin emas gerak")),
    ]
KARAT_SFX = [(0, 0.0, "ding", 0.6), (0, 0.2, "pop", 0.8), (1, 0.05, "pop", 1), (1, 0.1, "err", 0.9), (1, 0.45, "alert", 1),
             (1, 0.55, "pop", 1), (1, 0.62, "pop", 1), (1, 0.7, "pop", 1), (2, 0.6, "ding", 0.8), (3, 0.6, "ding", 0.8),
             (4, 0.25, "err", 0.8), (4, 0.6, "pop", 1), (5, 0.3, "pop", 1), (5, 0.6, "ding", 1), (6, 0.15, "pop", 1), (6, 0.3, "pop", 1),
             (6, 0.45, "pop", 1), (6, 0.8, "ding", 0.8), (7, 0.05, "ding", 0.6), (7, 0.45, "pop", 1)]

# ======================= EMAS 05: THE FED =======================
def f_hook_art(d, bg, t):
    bank(d, bg, 300, 1010, 0.85, 1)
    p = ease_out(clamp(t / 0.8))
    d.rectangle((480, 995, 480 + 150 * p, 1015), fill=hex2rgb("#6E6E6E"))
    if p > 0.9: d.polygon([(630, 975), (670, 1005), (630, 1035)], fill=hex2rgb("#6E6E6E"))
    a = clamp((t - 0.5) / 0.4)
    if a > 0:
        bars(d, bg, 830, 1020, a, 0.9)
        up = math.sin(t * 5) > 0
        arrow(d, bg, 1, 0, 980, 950 if up else 1070, 90, up, GREEN if up else RED, 18)

def f_loop(D):
    def draw(d, bg, t):
        label(d, bg)
        pill(d, bg, t, 0.0, "DESEMBER 2026", W // 2, 420, 36, "#2A2A2A", GOLD)
        text_block(d, bg, t, 0.1, "THE FED NAIKIN SUKU BUNGA", 500, 76, WHITE, highlight={"NAIKIN"}, hcolor=GOLD, lh=1.08)
        p = prog(t, 0.25 * D, 0.5)
        if p > 0:
            d.text((500, 860), "4,25%", font=F(max(1, int(170 * ease_back(p)))), fill=C(GOLD, bg, clamp(p * 2)), anchor="mm")
            arrow(d, bg, t, 0.25 * D, 870, 940, 170, True, GREEN, 26)
        text_block(d, bg, t, 0.4 * D, "Batas atas, naik 0,25 poin", 990, 42, GRAY, weight="Medium")
        text_block(d, bg, t, 0.6 * D, "Kenapa ngaruh ke emas?", 1120, 60, WHITE, highlight={"EMAS?"}, hcolor=GOLD)
        text_block(d, bg, t, 0.75 * D, "Jawabannya di akhir", 1230, 50, GRAY, weight="Medium")
        src(d, bg, t, 0.3 * D, "Sumber: Bisnis.com, 10 Des 2026 (kisaran 4%–4,25%)")
    return draw

def interest_art(D):
    def f(d, bg, t):
        p = prog(t, 0.2, 0.45)
        if p <= 0: return
        a = clamp(p * 2); s = ease_back(p)
        bars(d, bg, 300, 900, a, 0.8 * s)
        d.text((300, 1040), "Bunga: 0%", font=F(44), fill=C(GRAY, bg, a), anchor="mm")
        q = prog(t, 0.45 * D, 0.45)
        if q > 0:
            coin(d, bg, 780, 890, 100 * ease_back(q), clamp(q * 2), "%", GOLD)
            d.text((780, 1040), "Deposito, obligasi", font=F(40, "Medium"), fill=C(WHITE, bg, clamp(q * 2)), anchor="mm")
            arrow(d, bg, t, 0.5 * D, 930, 900, 120, True, GREEN, 18)
    return f

def dollar_art(D):
    def f(d, bg, t):
        p = prog(t, 0.2, 0.45)
        if p <= 0: return
        a = clamp(p * 2)
        g = 1 + 0.3 * ease_out(prog(t, 0.2 * D, 0.8))
        coin(d, bg, 330, 900, 90 * g * ease_back(p), a, "$")
        q = prog(t, 0.55 * D, 0.45)
        if q > 0:
            bars(d, bg, 770, 900, clamp(q * 2), 0.75 * ease_back(q))
            d.text((770, 1040), "Harga per ounce: USD", font=F(36, "Medium"), fill=C(WHITE, bg, clamp(q * 2)), anchor="mm")
    return f

def kurs_art(D):
    def f(d, bg, t):
        items = [("Harga dunia", "USD", 0.1), ("×", "", 0.3), ("Kurs", "Rp/USD", 0.35), ("=", "", 0.55), ("Harga lokal", "Rp", 0.6)]
        xs = [190, 345, 540, 715, 890]
        for (top, bot, tf), x in zip(items, xs):
            q = prog(t, tf * D, 0.4)
            if q <= 0: continue
            a = clamp(q * 2)
            if bot:
                d.rounded_rectangle((x - 125, 820, x + 125, 980), radius=24, fill=C("#222222", bg, a), outline=C(GOLD, bg, a), width=4)
                d.text((x, 870), top, font=F(30, "Medium"), fill=C(GRAY, bg, a), anchor="mm")
                d.text((x, 930), bot, font=F(50), fill=C(GOLD, bg, a), anchor="mm")
            else:
                d.text((x, 900), top, font=F(70), fill=C(WHITE, bg, a), anchor="mm")
    return f

def f_reveal(D):
    def draw(d, bg, t):
        label(d, bg)
        text_block(d, bg, t, 0.0, "JADI, JAWABANNYA:", 420, 64, WHITE)
        p = prog(t, 0.1 * D, 0.5)
        if p > 0:
            d.text((540, 620), "BIAYA PELUANG", font=F(max(1, int(110 * ease_back(p)))), fill=C(GOLD, bg, clamp(p * 2)), anchor="mm")
        text_block(d, bg, t, 0.3 * D, "Pegang emas = ngelewatin bunga", 760, 56, WHITE, weight="Medium", width=900)
        pill(d, bg, t, 0.6 * D, "BUKAN RUMUS PASTI", W // 2, 1000, 44, ORANGE, "#141414")
        text_block(d, bg, t, 0.7 * D, "Faktor lain juga ngaruh", 1090, 48, GRAY, weight="Medium")
    return draw

def FED():
    return [
        ("f0", lambda D: hook("RAPAT DI AS, EMAS IKUT GERAK?", {"EMAS"}, f_hook_art, "Kok bisa?", 0.6 * D)),
        ("f1", f_loop),
        ("f2", lambda D: point("1", "Emas tanpa bunga", "Bandingin sama deposito", interest_art(D),
            [("Bunga naik, orang lirik ke sana", "!", 0.55 * D)])),
        ("f3", lambda D: point("2", "Dolar menguat", "Biasanya ikut bunga naik", dollar_art(D),
            [("Emas dunia dihitung USD", "+", 0.55 * D)])),
        ("f4", lambda D: point("3", "Harga lokal", "Ikut dunia & kurs rupiah", kurs_art(D),
            [("Makanya harga toko naik turun", "+", 0.6 * D)])),
        ("f5", f_reveal),
        ("f6", lambda D: summary("Ringkasnya:", "BUNGA NAIK, EMAS SERING TERTEKAN",
            [("Bunga naik", "Emas kurang dilirik", 0.15 * D), ("Dolar", "Cenderung kuat", 0.3 * D),
             ("Harga lokal", "Dunia × kurs", 0.45 * D)], 0.75 * D)),
        ("f7", lambda D: cta(0.45 * D, "Perhiasan vs logam mulia")),
    ]
FED_SFX = [(0, 0.0, "whoosh", 0.8), (0, 0.15, "pop", 0.8), (0, 0.6, "pop", 0.8), (1, 0.05, "pop", 1), (1, 0.25, "ding", 1),
           (1, 0.6, "alert", 1), (2, 0.45, "pop", 1), (2, 0.55, "err", 0.8), (3, 0.2, "pop", 1), (3, 0.55, "ding", 0.8),
           (4, 0.1, "pop", 1), (4, 0.35, "pop", 1), (4, 0.6, "ding", 0.8), (5, 0.1, "ding", 1), (5, 0.6, "err", 0.8),
           (6, 0.15, "pop", 1), (6, 0.3, "pop", 1), (6, 0.45, "pop", 1), (6, 0.75, "ding", 0.8), (7, 0.05, "ding", 0.6), (7, 0.45, "pop", 1)]

VIDS = {"karat": (KARAT, KARAT_SFX), "fed": (FED, FED_SFX)}

def build(which):
    b, rel = VIDS[which]
    sc, end, starts, ds = layout(which, b(), tail=0.6)
    return sc, end, sfx_events(starts, ds, rel)

if __name__ == "__main__":
    which, mode = sys.argv[1], sys.argv[2]
    sc, end, ev = build(which)
    if mode == "stills":
        render_abs(sc, end, None, GOLD, BG, stills=True, prefix=which)
    else:
        render_abs(sc, end, f"{which}_silent.mp4", GOLD, BG, prefix=which)
        sfx.build(ev, end, f"{which}_sfx.wav")
        if len(sys.argv) > 4:
            mix_audio(f"{which}_silent.mp4", sys.argv[3], f"{which}_sfx.wav", sys.argv[4])
        else:
            import subprocess
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{which}_silent.mp4", "-i", f"{which}_sfx.wav",
                            "-filter_complex", "[1:a]aresample=48000,volume=0.5[a]", "-map", "0:v", "-map", "[a]",
                            "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ac", "1", "-shortest", "-movflags", "+faststart",
                            sys.argv[3]], check=True)
