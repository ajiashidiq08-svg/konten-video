import sys, math
from engine import *

BG = "#121212"; GOLD = "#F2C14E"; WHITE = "#FFFFFF"; GRAY = "#BDBDBD"
GREEN = "#3DDC84"; RED = "#FF5A5F"

def top_label(d, bg, t, t0=0):
    pill(d, bg, t, t0, "EDUKASI EMAS", W // 2, 290, 34, "#2A2A2A", GOLD)

def glyph_icon(glyph, color):
    def f(d, bg, cx, cy, a, s):
        r = 105 * s
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=mix(hex2rgb(color), bg, a))
        d.text((cx, cy + 4), glyph, font=F(max(1, int(96 * s if len(glyph) < 2 else 74 * s))),
               fill=mix(hex2rgb("#111111"), bg, a), anchor="mm")
    return f

def bank_icon(d, bg, cx, cy, a, s):
    c = mix(hex2rgb("#9EC5FF"), bg, a); w = 220 * s
    d.polygon([(cx - w/2, cy - 40*s), (cx + w/2, cy - 40*s), (cx, cy - 110*s)], fill=c)
    for i in range(4):
        x = cx - w/2 + 25*s + i * (w - 50*s) / 3
        d.rectangle((x - 14*s, cy - 30*s, x + 14*s, cy + 70*s), fill=c)
    d.rectangle((cx - w/2, cy + 78*s, cx + w/2, cy + 100*s), fill=c)

def warn_icon(d, bg, cx, cy, a, s):
    c = mix(hex2rgb("#FF9F43"), bg, a); r = 120 * s
    d.polygon([(cx, cy - r), (cx + r, cy + r * 0.8), (cx - r, cy + r * 0.8)], fill=c)
    d.text((cx, cy + 22*s), "!", font=F(max(1, int(120 * s))), fill=mix(hex2rgb("#111111"), bg, a), anchor="mm")

def gold_icon(d, bg, cx, cy, a, s):
    gold_bar(d, bg, cx, cy + 30*s, 230, a, s)
    gold_bar(d, bg, cx, cy - 55*s, 150, a, s)

def point_scene(num, heading, hl, left, right, expl, ncolor=GOLD, et=None):
    def draw(d, bg, t):
        top_label(d, bg, t, -1)
        badge(d, bg, t, 0.0, num, W // 2, 430, 62, ncolor, size=58)
        text_block(d, bg, t, 0.15, heading, 520, 74, WHITE, highlight=hl, hcolor=GOLD, lh=1.15)
        for (col, (label, icon, up, t_icon)) in ((270, left), (740, right)):
            p = prog(t, t_icon, 0.5)
            if p > 0:
                icon(d, bg, col, 990, clamp(p * 2), ease_back(p))
                text_block(d, bg, t, t_icon + 0.1, label, 1150, 44, WHITE, width=420, cx=col)
            arrow(d, bg, t, t_icon + 0.45, col + 150, 1075 if up else 905, 170, up, GREEN if up else RED, width=28)
        pa = ease_out(prog(t, right[3] - 0.2, 0.4))
        if pa > 0:
            c = mix(hex2rgb("#6E6E6E"), bg, pa)
            d.rectangle((478, 984, 518, 996), fill=c)
            d.polygon([(516, 970), (540, 990), (516, 1010)], fill=c)
        text_block(d, bg, t, et if et is not None else right[3] + 1.0, expl, 1290, 44, GRAY, weight="Medium", lh=1.3)
    return draw

def hook(d, bg, t):
    top_label(d, bg, t, 0.0)
    text_block(d, bg, t, 0.1, "KENAPA HARGA EMAS NAIK TURUN?", 420, 112, WHITE, highlight={"EMAS"}, hcolor=GOLD, lh=1.08)
    p = prog(t, 0.5, 0.5)
    if p > 0:
        bob = math.sin(t * 3.2) * 18
        gold_icon(d, bg, 540, 1060 + bob, clamp(p * 2), ease_back(p) * 1.25)
    arrow(d, bg, t, 0.9, 250, 1130, 200, True, GREEN, 30)
    arrow(d, bg, t, 1.1, 830, 990, 200, False, RED, 30)
    text_block(d, bg, t, 2.3, "4 penggerak utamanya.\nBukan feeling.", 1300, 52, GRAY, weight="Medium")

def cta(d, bg, t):
    top_label(d, bg, t, -1)
    text_block(d, bg, t, 0.0, "SIMPAN video ini biar gak lupa", 470, 92, WHITE, highlight={"SIMPAN"}, hcolor=GOLD, lh=1.12)
    pill(d, bg, t, 1.9, "NEXT VIDEO", W // 2, 860, 34, GOLD, "#111111")
    text_block(d, bg, t, 2.1, "Emas fisik vs digital: biaya sebenarnya", 940, 60, WHITE, lh=1.2)
    text_block(d, bg, t, 6.2, "Follow biar gak ketinggalan", 1180, 46, GRAY, weight="Medium")
    text_block(d, bg, t, 2.6, "Konten edukasi, bukan ajakan beli atau jual.", 1420, 34, "#8A8A8A", weight="Regular")

SCENES = [
    ("f0", 5.35, hook),
    ("f1", 9.3, point_scene("1", "Suku bunga naik, emas cenderung turun", {"SUKU", "BUNGA", "EMAS"},
        ("Suku bunga", glyph_icon("%", "#9EC5FF"), True, 1.8), ("Emas", gold_icon, False, 2.6),
        "Emas tidak memberi bunga. Saat bunga tinggi, uang pindah ke tabungan dan obligasi.", et=4.3)),
    ("f2", 9.5, point_scene("2", "Dolar AS menguat, emas cenderung melemah", {"DOLAR", "AS", "EMAS"},
        ("Dolar AS", glyph_icon("$", "#7BE0A8"), True, 1.9), ("Emas", gold_icon, False, 2.9),
        "Emas dihargai dalam dolar. Dolar mahal, emas jadi mahal buat pembeli negara lain.", et=4.5)),
    ("f3", 6.35, point_scene("3", "Krisis dan perang, orang lari ke emas", {"KRISIS", "PERANG", "EMAS"},
        ("Ketidakpastian", warn_icon, True, 2.0), ("Emas", gold_icon, True, 3.3),
        "Emas dianggap aset aman saat ekonomi tidak pasti.", et=4.4)),
    ("f4", 5.95, point_scene("4", "Bank sentral borong emas, harga terdorong naik", {"BANK", "SENTRAL", "EMAS"},
        ("Pembelian bank sentral", bank_icon, True, 1.7), ("Emas", gold_icon, True, 3.2),
        "Bank sentral dunia menyimpan emas sebagai cadangan negara.", et=4.0)),
    ("f5", 8.55, point_scene("+", "Di Indonesia, kurs rupiah ikut menentukan", {"RUPIAH", "INDONESIA"},
        ("Rupiah melemah", glyph_icon("Rp", "#FF8A8A"), False, 3.4), ("Emas dalam rupiah", gold_icon, True, 5.6),
        "Harga emas dunia diam pun, harga dalam rupiah bisa naik kalau rupiah melemah.", ncolor=WHITE, et=6.6)),
    ("f6", 8.0, cta),
]

if __name__ == "__main__":
    if sys.argv[1:] and sys.argv[1] == "stills":
        bg = hex2rgb(BG)
        for name, dur, fn in SCENES:
            frame(bg, dur - 0.4, fn).save(f"still_{name}.png")
    else:
        parts = []
        for name, dur, fn in SCENES:
            render_scene(f"{name}.mp4", dur, BG, fn); parts.append(f"{name}.mp4")
        concat(parts, "emas_vo_silent.mp4")
