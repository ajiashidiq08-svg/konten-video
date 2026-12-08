import sys, math
from engine import *

BG = "#141414"; Y = "#FFC400"; WHITE = "#FFFFFF"; GRAY = "#BDBDBD"; DARK = "#2A2A2A"

def top_label(d, bg, t, t0=-1):
    pill(d, bg, t, t0, "TIPS ALAT RUMAH", W // 2, 290, 34, DARK, Y)

def C(h, bg, a): return mix(hex2rgb(h), bg, a)

def drill(d, bg, cx, cy, a, s, spin=0.0):
    k = s
    body = C(Y, bg, a); dark = C("#3A3A3A", bg, a); steel = C("#D9D9D9", bg, a)
    d.rounded_rectangle((cx - 170*k, cy - 80*k, cx + 80*k, cy + 30*k), radius=40*k, fill=body)
    d.polygon([(cx - 90*k, cy + 20*k), (cx - 10*k, cy + 20*k), (cx - 30*k, cy + 190*k), (cx - 110*k, cy + 190*k)], fill=body)
    d.rounded_rectangle((cx - 150*k, cy + 180*k, cx + 20*k, cy + 250*k), radius=18*k, fill=dark)
    d.rounded_rectangle((cx - 20*k, cy + 35*k, cx + 0*k, cy + 85*k), radius=8*k, fill=dark)
    d.rounded_rectangle((cx + 75*k, cy - 55*k, cx + 135*k, cy + 5*k), radius=10*k, fill=dark)
    d.rectangle((cx + 135*k, cy - 32*k, cx + 260*k, cy - 18*k), fill=steel)
    for i in range(4):  # spiral marks on the bit
        x = cx + 150*k + ((i * 30 + spin * 40) % 110) * k
        d.line((x, cy - 34*k, x + 10*k, cy - 16*k), fill=C("#8C8C8C", bg, a), width=max(1, int(4*k)))
    d.ellipse((cx - 140*k, cy - 50*k, cx - 100*k, cy - 10*k), fill=dark)

def wall(d, bg, x0, y0, w, h, a):
    c = C("#B5543C", bg, a); bh = 56; bw = 120
    rows = int(h // bh)
    for r in range(rows):
        off = 0 if r % 2 == 0 else -bw / 2
        x = x0 + off
        while x < x0 + w:
            xa, xb = max(x, x0), min(x + bw - 8, x0 + w)
            if xb > xa: d.rectangle((xa, y0 + r * bh, xb, y0 + r * bh + bh - 8), fill=c)
            x += bw

def check(d, cx, cy, r, col, bgc):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    d.line((cx - r*0.45, cy, cx - r*0.1, cy + r*0.35, cx + r*0.5, cy - r*0.35), fill=bgc, width=max(2, int(r * 0.22)), joint="curve")

def hook(d, bg, t):
    top_label(d, bg, t, 0.0)
    text_block(d, bg, t, 0.1, "JANGAN BELI BOR SEBELUM CEK 3 HAL INI", 400, 104, WHITE, highlight={"BOR", "3"}, hcolor=Y, lh=1.08)
    p = prog(t, 0.6, 0.5)
    if p > 0:
        bob = math.sin(t * 6) * 6
        drill(d, bg, 500, 1000 + bob, clamp(p * 2), ease_back(p) * 1.25, spin=t * 3)
    text_block(d, bg, t, 1.3, "Biar gak salah beli dan buang uang.", 1430, 46, GRAY, weight="Medium")

def scene1(d, bg, t):
    top_label(d, bg, t)
    badge(d, bg, t, 0.0, "1", W // 2, 430, 62, Y, size=58)
    text_block(d, bg, t, 0.15, "Buat tembok beton, wajib ada mode PALU", 520, 74, WHITE, highlight={"PALU", "BETON"}, hcolor=Y, lh=1.15)
    p = prog(t, 0.5, 0.5)
    if p > 0:
        a = clamp(p * 2)
        wall(d, bg, 700, 830, 250, 370, a)
        push = ease_out(prog(t, 1.1, 0.6)) * 50 + (math.sin(t * 40) * 4 if t > 1.7 else 0)
        drill(d, bg, 330 + push, 960, a, ease_back(p) * 0.95, spin=t * 4)
    if t > 1.9:
        check(d, 870, 840, 52 * ease_back(prog(t, 1.9, 0.4)) + 0.01, C("#3DDC84", bg, 1), hex2rgb(BG))
    pill(d, bg, t, 1.6, "Mode palu / impact", W // 2, 1290, 40, Y, "#111111")
    text_block(d, bg, t, 2.2, "Bor biasa cuma kuat di kayu dan besi tipis. Di beton, mata bor cepat tumpul.", 1380, 44, GRAY, weight="Medium", lh=1.3)

def ring(d, bg, cx, cy, r_out, r_in, a, s):
    ro, ri = r_out * s, r_in * s
    d.ellipse((cx - ro, cy - ro, cx + ro, cy + ro), fill=C("#4A4A4A", bg, a))
    d.ellipse((cx - ro*0.82, cy - ro*0.82, cx + ro*0.82, cy + ro*0.82), fill=C("#6A6A6A", bg, a))
    d.ellipse((cx - ri, cy - ri, cx + ri, cy + ri), fill=C("#0C0C0C", bg, a))

def scene2(d, bg, t):
    top_label(d, bg, t)
    badge(d, bg, t, 0.0, "2", W // 2, 430, 62, Y, size=58)
    text_block(d, bg, t, 0.15, "Cek ukuran kepala bor: 10 atau 13 mm", 520, 74, WHITE, highlight={"10", "13", "MM"}, hcolor=Y, lh=1.15)
    for (cx, ro, ri, lab, sub, t0) in ((300, 120, 38, "10 mm", "Kebutuhan rumah", 0.6), (760, 160, 52, "13 mm", "Mata bor besar", 1.1)):
        p = prog(t, t0, 0.5)
        if p > 0:
            ring(d, bg, cx, 990, ro, ri, clamp(p * 2), ease_back(p))
        text_block(d, bg, t, t0 + 0.2, lab, 1170, 56, Y, width=400, cx=cx)
        text_block(d, bg, t, t0 + 0.3, sub, 1245, 40, WHITE, weight="Medium", width=400, cx=cx)
    text_block(d, bg, t, 2.0, "Untuk rumah, 10 mm sudah cukup. Pilih 13 mm kalau sering pakai mata bor besar.", 1380, 44, GRAY, weight="Medium", lh=1.3)

def scene3(d, bg, t):
    top_label(d, bg, t)
    badge(d, bg, t, 0.0, "3", W // 2, 430, 62, Y, size=58)
    text_block(d, bg, t, 0.15, "Pastikan ada pengatur kecepatan dan putar balik", 520, 74, WHITE, highlight={"KECEPATAN", "PUTAR", "BALIK"}, hcolor=Y, lh=1.15)
    p = prog(t, 0.6, 0.5)
    if p > 0:
        a = clamp(p * 2); s = ease_back(p)
        cx, cy, r = 300, 1060, 170 * s
        cols = ["#3DDC84", "#FFC400", "#FF5A5F"]
        for i, c in enumerate(cols):
            d.arc((cx - r, cy - r, cx + r, cy + r), 180 + i * 60 + 2, 180 + (i + 1) * 60 - 2, fill=C(c, bg, a), width=max(1, int(34 * s)))
        ang = math.radians(180 + 90 + 75 * math.sin((t - 0.6) * 2.2))
        d.line((cx, cy, cx + math.cos(ang) * r * 0.8, cy + math.sin(ang) * r * 0.8), fill=C(WHITE, bg, a), width=max(1, int(12 * s)))
        d.ellipse((cx - 20*s, cy - 20*s, cx + 20*s, cy + 20*s), fill=C(WHITE, bg, a))
    text_block(d, bg, t, 0.8, "Kecepatan", 1150, 44, WHITE, width=400, cx=300)
    p2 = prog(t, 1.1, 0.5)
    if p2 > 0:
        a = clamp(p2 * 2); s = ease_back(p2)
        cx, cy, r = 760, 960, 120 * s
        rot = (t - 1.1) * 90
        for k, col in ((0, Y), (180, WHITE)):
            st = rot + k
            d.arc((cx - r, cy - r, cx + r, cy + r), st, st + 140, fill=C(col, bg, a), width=max(1, int(26 * s)))
            e = math.radians(st + 140)
            hx, hy = cx + math.cos(e) * r, cy + math.sin(e) * r
            tx, ty = -math.sin(e), math.cos(e)
            nx, ny = math.cos(e), math.sin(e)
            hs = 38 * s
            d.polygon([(hx + nx * hs, hy + ny * hs), (hx - nx * hs, hy - ny * hs), (hx + tx * hs * 1.3, hy + ty * hs * 1.3)], fill=C(col, bg, a))
    text_block(d, bg, t, 1.3, "Putar balik", 1150, 44, WHITE, width=400, cx=760)
    text_block(d, bg, t, 2.0, "Biar satu alat bisa buat ngebor sekaligus pasang dan lepas sekrup.", 1380, 44, GRAY, weight="Medium", lh=1.3)

def card(d, bg, t, t0, x0, title, lines, accent):
    p = ease_out(prog(t, t0, 0.5))
    if p <= 0: return
    oy = (1 - p) * 60
    d.rounded_rectangle((x0, 800 + oy, x0 + 420, 1250 + oy), radius=36, fill=C("#222222", bg, p), outline=C(accent, bg, p), width=4)
    d.text((x0 + 210, 880 + oy), title, font=F(56), fill=C(accent, bg, p), anchor="mm")
    for i, ln in enumerate(lines):
        yy = 1000 + oy + i * 110
        check(d, x0 + 60, yy, 22, C("#3DDC84", bg, p), C("#222222", bg, p))
        for j, part in enumerate(wrap(ln, F(38, "Medium"), 300, d)):
            d.text((x0 + 100, yy - 22 + j * 46), part, font=F(38, "Medium"), fill=C(WHITE, bg, p))

def scene4(d, bg, t):
    top_label(d, bg, t)
    badge(d, bg, t, 0.0, "+", W // 2, 430, 62, WHITE, size=58)
    text_block(d, bg, t, 0.15, "Bonus: kabel atau baterai?", 520, 74, WHITE, highlight={"KABEL", "BATERAI?"}, hcolor=Y, lh=1.15)
    card(d, bg, t, 0.6, 85, "KABEL", ["Tenaga stabil", "Harga lebih murah"], WHITE)
    card(d, bg, t, 1.1, 575, "BATERAI", ["Bebas colokan", "Cek ada baterai cadangan"], Y)
    text_block(d, bg, t, 2.0, "Sering kerja di luar jangkauan colokan? Pilih baterai. Selebihnya, kabel sudah cukup.", 1380, 44, GRAY, weight="Medium", lh=1.3)

def cart(d, bg, cx, cy, a, s):
    c = C(Y, bg, a)
    d.line((cx - 170*s, cy - 120*s, cx - 120*s, cy - 120*s, cx - 80*s, cy + 60*s, cx + 130*s, cy + 60*s), fill=c, width=max(1, int(22*s)), joint="curve")
    d.polygon([(cx - 115*s, cy - 80*s), (cx + 170*s, cy - 80*s), (cx + 135*s, cy + 30*s), (cx - 90*s, cy + 30*s)], fill=c)
    for x in (cx - 55*s, cx + 105*s):
        d.ellipse((x - 26*s, cy + 85*s, x + 26*s, cy + 137*s), fill=c)

def cta(d, bg, t):
    top_label(d, bg, t)
    text_block(d, bg, t, 0.0, "Bor yang lolos 3 syarat ini ada di keranjang kuning", 440, 84, WHITE, highlight={"KERANJANG", "KUNING", "3"}, hcolor=Y, lh=1.12)
    p = prog(t, 0.5, 0.5)
    if p > 0:
        cart(d, bg, 540, 1020, clamp(p * 2), ease_back(p))
    bob = abs(math.sin(t * 4)) * 30
    arrow(d, bg, t, 0.9, 540, 1230 + bob, 120, False, Y, 26)
    text_block(d, bg, t, 1.3, "Follow buat tips alat berikutnya", 1420, 46, GRAY, weight="Medium")

SCENES = [("b0", 4.5, hook), ("b1", 7.0, scene1), ("b2", 7.0, scene2), ("b3", 7.0, scene3),
          ("b4", 7.0, scene4), ("b5", 5.0, cta)]

if __name__ == "__main__":
    if sys.argv[1:] and sys.argv[1] == "stills":
        bg = hex2rgb(BG)
        for name, dur, fn in SCENES:
            frame(bg, dur - 0.4, fn).save(f"still_{name}.png")
    else:
        parts = []
        for name, dur, fn in SCENES:
            render_scene(f"{name}.mp4", dur, BG, fn); parts.append(f"{name}.mp4")
        concat(parts, "Sampel Affiliate - Cara Pilih Bor.mp4")
