"""Melek Emas 04 (Emas pasti naik? berita CNBC 24 Des 2026: emas dunia -16% YTD) & 05 (spread, hook baru "bisa rugi kalau...").
Format sama dengan emas_w51/w52: hook frame 0, open loop "jawabannya di akhir", 3 poin, jawaban, ringkasan, CTA subscribe + logo.
Edukasi, bukan ajakan beli/jual, tanpa ramalan harga."""
import sys, math
from engine import *
from emas_w51 import (BG, GOLD, WHITE, GRAY, GREEN, RED, ORANGE, C, label, hook, point, summary, cta, bars, tile, e2_hook_art)
from w51 import render_abs, mix_audio
from w53 import layout, sfx_events
import sfx

def src(d, bg, t, t0, txt, y=1560):
    text_block(d, bg, t, t0, txt, y, 30, "#8A8A8A", weight="Regular", width=900, lh=1.3)

def qmark(d, bg, t, t0, cx, cy, R=90, col=GOLD, ch="?"):
    p = prog(t, t0, 0.5)
    if p <= 0: return
    r = R * ease_back(p) * (1 + 0.05 * math.sin(t * 6))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=C(col, bg, clamp(p * 2)))
    d.text((cx, cy + 4), ch, font=F(max(1, int(R * 1.3 * ease_back(p)))), fill=C("#141414", bg, clamp(p * 2)), anchor="mm")

# ======================= EMAS 04: PASTI NAIK? =======================
def n_hook_art(d, bg, t):
    bars(d, bg, 380, 960, 1, 1.1)
    flip = ease_out(prog(t, 0.9, 0.35))
    if flip < 1:
        arrow(d, bg, 1, 0, 760, 1080, 230 * (1 - flip) + 1, True, GREEN, 30)
    if flip > 0:
        arrow(d, bg, 1, 0, 760, 860, 230 * flip + 1, False, RED, 30)

def n_loop(D):
    def draw(d, bg, t):
        label(d, bg)
        pill(d, bg, t, 0.0, "SEPANJANG 2026", W // 2, 420, 36, "#2A2A2A", GOLD)
        text_block(d, bg, t, 0.1, "HARGA EMAS DUNIA", 500, 76, WHITE, highlight={"EMAS"}, hcolor=GOLD)
        p = prog(t, 0.25 * D, 0.5)
        if p > 0:
            d.text((470, 760), "-16%", font=F(max(1, int(190 * ease_back(p)))), fill=C(RED, bg, clamp(p * 2)), anchor="mm")
            arrow(d, bg, t, 0.25 * D, 860, 660, 190, False, RED, 26)
        text_block(d, bg, t, 0.35 * D, "Sejak awal tahun", 900, 44, GRAY, weight="Medium")
        text_block(d, bg, t, 0.6 * D, "Kok bisa turun?", 1060, 64, WHITE, highlight={"TURUN?"}, hcolor=RED)
        text_block(d, bg, t, 0.72 * D, "Jawabannya di akhir", 1170, 50, GRAY, weight="Medium")
        src(d, bg, t, 0.3 * D, "Sumber: CNBC Indonesia, 24 Des 2026 (US$3.623/troy ons per 23 Des, -16,03% sejak awal 2026)", y=1520)
    return draw

def peak_art(D):
    pts = [(0, 0.55), (0.08, 0.1), (0.2, 0.3), (0.35, 0.45), (0.5, 0.62), (0.65, 0.7), (0.8, 0.78), (1.0, 0.75)]
    x0, x1, y0, y1 = 150, 930, 730, 1110
    def f(d, bg, t):
        p = prog(t, 0.2, 0.45)
        if p <= 0: return
        a = clamp(p * 2)
        d.line((x0, y1 + 10, x1, y1 + 10), fill=C("#4A4A4A", bg, a), width=4)
        k = ease_out(prog(t, 0.25, 0.4 * D))
        xy = [(x0 + (x1 - x0) * u, y0 + (y1 - y0) * v) for u, v in pts]
        n = max(2, int(round(1 + k * (len(xy) - 1))))
        d.line(xy[:n], fill=C(GOLD, bg, a), width=10, joint="curve")
        px, py = xy[1]
        d.ellipse((px - 16, py - 16, px + 16, py + 16), fill=C(GOLD, bg, a))
        d.text((px + 10, py - 50), "Jan: rekor", font=F(36), fill=C(GOLD, bg, a), anchor="lm")
        q = prog(t, 0.5 * D, 0.4)
        if q > 0:
            ex, ey = xy[-1]
            d.line((ex - 20, py, ex - 20, ey - 20), fill=C(RED, bg, clamp(q * 2)), width=6)
            d.text((ex - 40, (py + ey) / 2), "±35%", font=F(max(1, int(52 * ease_back(q)))), fill=C(RED, bg, clamp(q * 2)), anchor="rm")
        d.text((x0, y1 + 30), "Jan 2026", font=F(30, "Medium"), fill=C(GRAY, bg, a))
        d.text((x1, y1 + 30), "Des", font=F(30, "Medium"), fill=C(GRAY, bg, a), anchor="ra")
    return f

def y2013_art(D):
    def f(d, bg, t):
        p = prog(t, 0.2, 0.45)
        if p <= 0: return
        a = clamp(p * 2); s = ease_back(p)
        d.rounded_rectangle((360 - 210 * s, 900 - 140 * s, 360 + 210 * s, 900 + 140 * s), radius=26 * s, fill=C("#2A2A2A", bg, a), outline=C(GOLD, bg, a), width=6)
        d.text((360, 880), "2013", font=F(max(1, int(130 * s))), fill=C(WHITE, bg, a), anchor="mm")
        d.text((360, 990), "setahun", font=F(max(1, int(40 * s)), "Medium"), fill=C(GRAY, bg, a), anchor="mm")
        q = prog(t, 0.45 * D, 0.45)
        if q > 0:
            d.text((800, 860), "-28%", font=F(max(1, int(110 * ease_back(q)))), fill=C(RED, bg, clamp(q * 2)), anchor="mm")
            arrow(d, bg, t, 0.45 * D, 800, 930, 140, False, RED, 22)
    return f

def antam_art(D):
    rows = (("Natal 2025", "Rp2.576.000", 1.0, 0.1), ("Natal 2026", "Rp2.442.000", 2442 / 2576, 0.35))
    def f(d, bg, t):
        for i, (lab, val, k, tf) in enumerate(rows):
            a = ease_out(prog(t, tf * D, 0.5))
            if a <= 0: continue
            yy = 730 + i * 190; w = 860 * k
            d.text((110, yy), lab, font=F(40, "Medium"), fill=C(GRAY, bg, a))
            d.rounded_rectangle((110, yy + 55, 110 + w * a, yy + 135), radius=20, fill=C(GOLD if i else "#7A6328", bg, a))
            d.text((110 + w * a - 24, yy + 95), val, font=F(44), fill=C("#141414" if i else WHITE, bg, a), anchor="rm")
        src(d, bg, t, 0.35 * D, "Antam 1 gram, harga 25 Des 2025 & 25 Des 2026 (Kontan, 26 Des 2026)", y=1085)
    return f

def n_reveal(D):
    def draw(d, bg, t):
        label(d, bg)
        text_block(d, bg, t, 0.0, "JADI, KENAPA TURUN?", 420, 64, WHITE)
        p = prog(t, 0.08 * D, 0.5)
        if p > 0:
            a = clamp(p * 2); s = ease_back(p)
            d.text((540, 600), "BUNGA TINGGI", font=F(max(1, int(104 * s))), fill=C(GOLD, bg, a), anchor="mm")
            d.text((540, 720), "+ DOLAR KUAT", font=F(max(1, int(104 * s))), fill=C(GOLD, bg, a), anchor="mm")
        text_block(d, bg, t, 0.4 * D, "Emas gak ngasih bunga", 860, 56, WHITE, weight="Medium")
        text_block(d, bg, t, 0.6 * D, "Bunga tinggi = emas kurang dilirik", 950, 48, GRAY, weight="Medium", width=920)
        pill(d, bg, t, 0.75 * D, "BUKAN RAMALAN HARGA", W // 2, 1130, 40, ORANGE, "#141414")
        src(d, bg, t, 0.3 * D, "Alasan menurut CNBC Indonesia (24 Des 2026): imbal hasil obligasi AS >5%, dolar menguat, ekspektasi bunga The Fed naik.", y=1260)
    return draw

def NAIK():
    return [
        ("n0", lambda D: hook("EMAS PASTI NAIK?", {"NAIK?"}, n_hook_art, "Cek data tahun ini", 0.5 * D)),
        ("n1", n_loop),
        ("n2", lambda D: point("1", "Sempat rekor", "Januari 2026", peak_art(D),
            [("Jan: rekor tertinggi", "+", 0.3 * D), ("Sekarang ±35% di bawahnya", "!", 0.55 * D)])),
        ("n3", lambda D: point("2", "Pernah terjadi", "Tahun 2013", y2013_art(D),
            [("Turun ±28% dalam setahun", "!", 0.5 * D)])),
        ("n4", lambda D: point("3", "Harga lokal ikut", "Antam 1 gram", antam_art(D),
            [("Lebih murah dari tahun lalu", "!", 0.55 * D)])),
        ("n5", n_reveal),
        ("n6", lambda D: summary("Ringkasnya:", "EMAS BISA TURUN",
            [("2026 (s.d. 23 Des)", "± -16%", 0.12 * D), ("2013", "± -28%", 0.27 * D), ("Sebelum mutusin", "Pahami risiko", 0.45 * D)], 0.8 * D)),
        ("n7", lambda D: cta(0.45 * D, "Bisa rugi kalau gak tau 1 hal ini")),
    ]
NAIK_SFX = [(0, 0.0, "whoosh", 0.8), (0, 0.3, "err", 0.8), (0, 0.5, "pop", 0.8), (1, 0.05, "pop", 1), (1, 0.25, "err", 1),
            (1, 0.6, "alert", 1), (2, 0.3, "ding", 0.8), (2, 0.5, "err", 0.8), (3, 0.2, "pop", 1), (3, 0.45, "err", 0.9),
            (4, 0.1, "pop", 1), (4, 0.35, "pop", 1), (4, 0.55, "err", 0.8), (5, 0.08, "ding", 1), (5, 0.75, "pop", 1),
            (6, 0.12, "pop", 1), (6, 0.27, "pop", 1), (6, 0.45, "pop", 1), (6, 0.8, "ding", 0.8), (7, 0.05, "ding", 0.6), (7, 0.45, "pop", 1)]

# ======================= EMAS 05: SPREAD =======================
def s_loop(D):
    def draw(d, bg, t):
        label(d, bg)
        text_block(d, bg, t, 0.0, "BUKAN SOAL HARGA NAIK TURUN", 420, 80, WHITE, highlight={"BUKAN"}, hcolor=RED, lh=1.08)
        p = prog(t, 0.15, 0.4)
        if p > 0:
            a = clamp(p * 2)
            arrow(d, bg, 1, 0, 420, 900, 170, True, GREEN, 26)
            arrow(d, bg, 1, 0, 660, 730, 170, False, RED, 26)
            q = ease_out(prog(t, 0.35, 0.3))
            d.line((320, 690, 320 + 440 * q, 690 + 260 * q), fill=C(RED, bg, a), width=16)
        qmark(d, bg, t, 0.45 * D, 540, 1120)
        text_block(d, bg, t, 0.5 * D, "Jawabannya di akhir", 1260, 50, GRAY, weight="Medium")
    return draw

def tag(d, bg, cx, cy, s, a, txt, col):
    d.rounded_rectangle((cx - 200 * s, cy - 60 * s, cx + 200 * s, cy + 60 * s), radius=24 * s, fill=C(col, bg, a))
    d.text((cx, cy + 2), txt, font=F(max(1, int(46 * s))), fill=C("#141414", bg, a), anchor="mm")

def two_price_art(D):
    def f(d, bg, t):
        p = prog(t, 0.2, 0.45)
        if p <= 0: return
        a = clamp(p * 2); s = ease_back(p)
        d.text((240, 760), "TOKO", font=F(48), fill=C(WHITE, bg, a), anchor="mm")
        d.text((840, 760), "LU", font=F(48), fill=C(WHITE, bg, a), anchor="mm")
        q1 = ease_out(prog(t, 0.25 * D, 0.5))
        if q1 > 0:
            d.line((330, 860, 330 + 420 * q1, 860), fill=C(GOLD, bg, a), width=10)
            if q1 > 0.95: d.polygon([(750, 835), (790, 860), (750, 885)], fill=C(GOLD, bg, a))
            tag(d, bg, 540, 935, 0.9 * s, q1, "HARGA JUAL", GOLD)
        q2 = ease_out(prog(t, 0.55 * D, 0.5))
        if q2 > 0:
            d.line((750 - 420 * q2, 1030, 750, 1030), fill=C("#C9932B", bg, a), width=10)
            if q2 > 0.95: d.polygon([(330, 1005), (290, 1030), (330, 1055)], fill=C("#C9932B", bg, a))
            tag(d, bg, 540, 1115, 0.9 * s, q2, "BUYBACK", "#C9932B")
    return f

def price_bars(D, t_buy=0.1, t_bb=0.55, show_gap=None):
    def f(d, bg, t):
        k = 2172 / 2442
        for i, (lab, val, w, tf) in enumerate((("Harga jual", "Rp2.442.000", 860, t_buy), ("Buyback", "Rp2.172.000", int(860 * k), t_bb))):
            a = ease_out(prog(t, tf * D, 0.5))
            if a <= 0: continue
            yy = 720 + i * 180
            d.text((110, yy), lab, font=F(40, "Medium"), fill=C(GRAY, bg, a))
            d.rounded_rectangle((110, yy + 55, 110 + w * a, yy + 135), radius=20, fill=C(GOLD if i == 0 else "#C9932B", bg, a))
            d.text((110 + w * a - 24, yy + 95), val, font=F(44), fill=C("#141414", bg, a), anchor="rm")
        if show_gap is not None:
            a = ease_out(prog(t, show_gap * D, 0.4))
            if a > 0:
                x0 = 110 + int(860 * k)
                d.line((x0 + 10, 1040, 970, 1040), fill=C(RED, bg, a), width=6)
                d.line((x0 + 10, 1020, x0 + 10, 1060), fill=C(RED, bg, a), width=6); d.line((970, 1020, 970, 1060), fill=C(RED, bg, a), width=6)
                d.text((900, 1100), "Rp270.000", font=F(max(1, int(56 * ease_back(a)))), fill=C(RED, bg, a), anchor="rm")
        src(d, bg, t, t_buy * D, "Antam 1 gram, 25 Des 2026, sebelum pajak (Kontan, 26 Des 2026). Harga berubah tiap hari.", y=1150 if show_gap is None else 1160)
    return f

def s_reveal(D):
    def draw(d, bg, t):
        label(d, bg)
        text_block(d, bg, t, 0.0, "JADI, 1 HAL ITU:", 420, 64, WHITE)
        p = prog(t, 0.08 * D, 0.5)
        if p > 0:
            d.text((540, 620), "SPREAD", font=F(max(1, int(170 * ease_back(p)))), fill=C(GOLD, bg, clamp(p * 2)), anchor="mm")
        text_block(d, bg, t, 0.3 * D, "Beli & jual di hari yang sama:", 800, 50, WHITE, weight="Medium")
        p = prog(t, 0.45 * D, 0.5)
        if p > 0:
            d.text((540, 960), "± -11%", font=F(max(1, int(130 * ease_back(p)))), fill=C(RED, bg, clamp(p * 2)), anchor="mm")
        text_block(d, bg, t, 0.5 * D, "270.000 ÷ 2.442.000 ≈ 11%", 1070, 42, GRAY, weight="Medium")
        pill(d, bg, t, 0.75 * D, "BELUM TERMASUK PAJAK", W // 2, 1210, 40, ORANGE, "#141414")
    return draw

def SPREAD():
    return [
        ("s0", lambda D: hook("BISA RUGI KALAU...", {"RUGI"}, e2_hook_art, "...gak tau 1 hal ini", 0.45 * D)),
        ("s1", s_loop),
        ("s2", lambda D: point("1", "Ada 2 harga", "Harga jual & buyback", two_price_art(D),
            [("Jual: toko ke lu", "+", 0.3 * D), ("Buyback: lu jual balik", "+", 0.6 * D)])),
        ("s3", lambda D: point("2", "Contoh 25 Des", "Antam 1 gram", price_bars(D, 0.2, 0.6), [])),
        ("s4", lambda D: point("3", "Selisihnya", "Per gram", price_bars(D, 0.0, 0.0, show_gap=0.25), [])),
        ("s5", s_reveal),
        ("s6", lambda D: summary("Sebelum mutusin, cek:", "HARGA JUAL & BUYBACK",
            [("Harga jual", "Rp2.442.000", 0.12 * D), ("Buyback", "Rp2.172.000", 0.27 * D), ("Spread", "Rp270.000 (±11%)", 0.42 * D)], 0.78 * D)),
        ("s7", lambda D: cta(0.45 * D, "Emas 18K berapa persen?")),
    ]
SPREAD_SFX = [(0, 0.0, "whoosh", 0.8), (0, 0.2, "pop", 0.8), (0, 0.3, "err", 0.8), (0, 0.45, "pop", 0.8), (1, 0.05, "err", 0.9),
              (1, 0.45, "alert", 1), (2, 0.25, "pop", 1), (2, 0.55, "pop", 1), (3, 0.2, "pop", 1), (3, 0.6, "pop", 1),
              (4, 0.25, "err", 1), (5, 0.08, "ding", 1), (5, 0.45, "err", 0.8), (5, 0.75, "pop", 1),
              (6, 0.12, "pop", 1), (6, 0.27, "pop", 1), (6, 0.42, "pop", 1), (6, 0.78, "ding", 0.8), (7, 0.05, "ding", 0.6), (7, 0.45, "pop", 1)]

VIDS = {"naik": (NAIK, NAIK_SFX), "spread": (SPREAD, SPREAD_SFX)}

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
