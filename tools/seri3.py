import sys, math
from engine import *
from seri import *

# ======================= MATA BOR =======================
TB = dict(d0=3.6, d1=4.1, d2=6.8, d3=5.2, d4=7.7, d5=2.45, d6=4.95)

def bit_hook_art(d, bg, t):
    wall(d, bg, 640, 700, 340, 420, 1)
    snap = 0.9
    push = min(1, t / snap)
    if t < snap:
        bit(d, bg, 400 + push * 60 + math.sin(t * 60) * 4, 910, 1.0, 1, "besi")
    else:
        g = t - snap
        bit(d, bg, 460, 910, 1.0, 1, "besi")
        d.rectangle((520, 870, 700, 950), fill=hex2rgb(BG))      # missing front part
        # broken piece falling and spinning
        fx, fy = 600 + 40 * g, 910 + 260 * g * g
        ang = g * 4
        pts = [(-70, -30), (70, -30), (110, 0), (70, 30), (-70, 30)]
        d.polygon([(fx + px * math.cos(ang) - py * math.sin(ang), fy + px * math.sin(ang) + py * math.cos(ang)) for px, py in pts],
                  fill=hex2rgb(STEEL))
        for i in range(5):
            d.line((520, 880 + i * 14, 535 + (i % 2) * 10, 886 + i * 14), fill=hex2rgb("#5A5A5A"), width=5)

def mk_bit(kind):
    return lambda d, bg, x, y, s, a: bit(d, bg, x, y, s, a, kind)

def bit_art(kind):
    def f(d, bg, t):
        p = prog(t, 0.3, 0.45)
        if p > 0:
            bit(d, bg, 540, 880, 1.6 * ease_back(p), clamp(p * 2), kind)
            # magnifier ring on the tip
            q = prog(t, 1.2, 0.4)
            if q > 0:
                r = 95 * ease_back(q)
                d.ellipse((840 - r, 880 - r, 840 + r, 880 + r), outline=hex2rgb(Y), width=8)
    return f

SC_B = [
    ("b0", "d0", hook_scene("MATA BOR PATAH?", {"PATAH?"}, RED, bit_hook_art, "...bisa jadi salah jenis", 2.2)),
    ("b1", "d1", loop_scene("3 JENIS MATA BOR", {"3", "BOR"}, [mk_bit("kayu"), mk_bit("besi"), mk_bit("beton")],
                            "Cara bedainnya: cukup lihat ujungnya", 1.74, {"UJUNGNYA"})),
    ("b2", "d2", type_scene("1", "Mata bor kayu", "Wood / brad point",
                            [("Ujung ada jarum di tengah", True), ("Khusus buat kayu", True)], bit_art("kayu"), [1.96, 5.61])),
    ("b3", "d3", type_scene("2", "Mata bor besi", "HSS / metal",
                            [("Ujung runcing kerucut", True), ("Besi & plat tipis", True)], bit_art("besi"), [1.88, 3.48])),
    ("b4", "d4", type_scene("3", "Mata bor beton", "Masonry",
                            [("Ujung lebar, lebih gede dari batang", True), ("Tembok & beton", True)], bit_art("beton"), [2.3, 5.86], ncol=RED)),
    ("b5", "d5", sum_scene("Sebelum ngebor:", "LIHAT UJUNGNYA DULU",
                           [("Ada jarum kecil", "Kayu"), ("Runcing kerucut", "Besi"), ("Lebar & keras", "Beton")], 2.0,
                           [mk_bit("kayu"), mk_bit("besi"), mk_bit("beton")])),
    ("b6", "d6", cta_scene(1.6, "Kenalan 3 jenis fisher")),
]

# ======================= FISHER =======================
TF = dict(d0=4.15, d1=5.05, d2=7.9, d3=5.35, d4=8.05, d5=2.9, d6=5.2)

def shelf_hook_art(d, bg, t):
    # wall on the left, shelf tearing off and rotating down
    d.rectangle((150, 640, 260, 1180), fill=hex2rgb("#B5543C"))
    for yy in range(660, 1180, 56):
        d.line((150, yy, 260, yy), fill=hex2rgb(BG), width=6)
    g = clamp((t - 0.6) / 1.2)
    ang = math.radians(55 * ease_out(g) ** 1.4)
    px, py = 260, 800 + 100 * ease_out(g) ** 2
    L, H = 380, 40
    pts = [(0, -H), (L, -H), (L, H), (0, H)]
    d.polygon([(px + x * math.cos(ang) - y * math.sin(ang), py + x * math.sin(ang) + y * math.cos(ang)) for x, y in pts],
              fill=hex2rgb("#C9A27A"))
    # books on shelf slide off
    for i in range(3):
        bx = 80 + i * 100
        ox = bx * math.cos(ang) - (-H - 70) * math.sin(ang)
        oy = bx * math.sin(ang) + (-H - 70) * math.cos(ang)
        d.rectangle((px + ox - 30, py + oy - 60, px + ox + 30, py + oy + 60), fill=hex2rgb(["#5B8DEF", "#FFC400", "#3DDC84"][i]))
    # pulled-out plug
    if g > 0.2:
        plug_plastic(d, bg, 330 + 120 * g, 800 + 80 * g, 0.55, 1)

def fisher_art(kind):
    def f(d, bg, t):
        p = prog(t, 0.3, 0.45)
        if p > 0:
            a = clamp(p * 2); s = 1.4 * ease_back(p)
            if kind == "plastik": plug_plastic(d, bg, 560, 890, s, a)
            elif kind == "gipsum": plug_gypsum(d, bg, 560, 890, s, a)
            else: plug_dyna(d, bg, 560, 890, s, a, open_=ease_out(prog(t, 2.0, 0.8)))
    return f

def mk_plug(kind):
    def f(d, bg, x, y, s, a):
        if kind == "plastik": plug_plastic(d, bg, x, y, s, a)
        elif kind == "gipsum": plug_gypsum(d, bg, x, y, s, a)
        else: plug_dyna(d, bg, x, y, s, a)
    return f

SC_F = [
    ("f0", "d0", hook_scene("RAK JATUH?", {"JATUH?"}, RED, shelf_hook_art, "...padahal udah dibor", 0.98, sub_y=1340)),
    ("f1", "d1", loop_scene("3 JENIS ANGKUR DINDING", {"3", "ANGKUR"}, [mk_plug("plastik"), mk_plug("gipsum"), mk_plug("dyna")],
                            "Nomor 3 khusus beban paling berat", 2.08, {"NOMOR", "3"})),
    ("f2", "d2", type_scene("1", "Fisher plastik", "Wall plug",
                            [("Tembok bata / beton", True), ("Beban ringan–sedang", True), ("Bingkai, rak kecil", True)],
                            fisher_art("plastik"), [2.69, 4.47, 5.96])),
    ("f3", "d3", type_scene("2", "Angkur gipsum", "Drywall anchor",
                            [("Khusus dinding gipsum", True), ("Fisher biasa? Gampang lepas", False)],
                            fisher_art("gipsum"), [1.8, 3.14])),
    ("f4", "d4", type_scene("3", "Dynabolt", "Angkur besi",
                            [("Besi, mekar di beton", True), ("Beban berat", True), ("AC, rak besar, TV", True)],
                            fisher_art("dyna"), [2.08, 4.37, 5.58], ncol=RED)),
    ("f5", "d5", sum_scene("Pilih sesuai:", "DINDING & BEBANNYA",
                           [("Bata, beban ringan", "Fisher"), ("Dinding gipsum", "Angkur gipsum"), ("Beton, beban berat", "Dynabolt")], 2.2,
                           [mk_plug("plastik"), mk_plug("gipsum"), mk_plug("dyna")])),
    ("f6", "d6", cta_scene(2.1, "Kenalan jenis-jenis paku")),
]

if __name__ == "__main__":
    which, mode = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "render")
    SC, T, out = (SC_B, TB, "bit_silent.mp4") if which == "bit" else (SC_F, TF, "fisher_silent.mp4")
    render(SC, T, out, stills=(mode == "stills"))
