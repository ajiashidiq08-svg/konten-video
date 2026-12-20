"""Alat 08 mur/kunci, 09 listrik pas banjir (berita BMKG+PLN), 10 satu bor (DM @catatansiboi_).
Format sama dengan alat_w51 (hook frame 0, open loop, 3 poin, ringkasan, CTA + logo, progress bar).
Timing per scene dari durasi kalimat VO (w52.durs)."""
import sys, math
from engine import *
from seri import hook_scene, STEEL, STEEL_D
from bor import drill, wall, check, BG, Y, WHITE, GRAY, DARK, C
from v2 import xmark, handle, RED, GREEN
from alat_w51 import point, summary, cta, hammer, small
from w51 import rot, render_abs, mix_audio
from w52 import layout, sfx_events
import sfx

BLUE = "#2F7FD1"; BLUE_D = "#1F5C9E"

# ---------------- drawings ----------------
def nut(d, bg, x, y, R, a, round_=0.0, col=STEEL, hole=True):
    pts = []
    for i in range(72):
        th = i / 72 * 2 * math.pi
        k = (th % (math.pi / 3)) - math.pi / 6
        rh = R * math.cos(math.pi / 6) / math.cos(k)
        rc = R * 0.9
        r = rh + (rc - rh) * round_
        pts.append((x + r * math.cos(th), y + r * math.sin(th)))
    d.polygon(pts, fill=C(col, bg, a))
    if hole:
        r = R * 0.48
        d.ellipse((x - r, y - r, x + r, y + r), fill=C(STEEL_D, bg, a))
        r2 = R * 0.36
        d.ellipse((x - r2, y - r2, x + r2, y + r2), fill=C("#141414", bg, a))

def wrench(d, bg, x, y, ang, s, a, kind, grip=Y):
    """Head centred on (x, y) (where the nut sits), handle along +ang."""
    st, sd = C(STEEL, bg, a), C(STEEL_D, bg, a)
    P = lambda pts: rot(pts, ang, s, x, y)
    d.polygon(P([(50, -24), (470, -20), (470, 20), (50, 24)]), fill=st)
    d.polygon(P([(300, -26), (520, -24), (520, 24), (300, 26)]), fill=C(grip, bg, a))
    if kind == "pas":
        d.polygon(P([(-95, -70), (40, -60), (60, 0), (40, 60), (-95, 70)]), fill=st)
        d.polygon(P([(-110, -40), (0, -40), (0, 40), (-110, 40)]), fill=C(BG, bg, 1))
    elif kind == "ring":
        e = rot([(0, 0)], ang, s, x, y)[0]
        r = 82 * s
        d.ellipse((e[0] - r, e[1] - r, e[0] + r, e[1] + r), fill=st)
        r = 52 * s
        d.ellipse((e[0] - r, e[1] - r, e[0] + r, e[1] + r), fill=C(BG, bg, 1))
    else:  # inggris (adjustable)
        d.polygon(P([(-90, -78), (70, -66), (70, 66), (-90, 50)]), fill=st)
        d.polygon(P([(-105, -40), (10, -40), (10, 40), (-105, 40)]), fill=C(BG, bg, 1))
        for k in range(5):
            d.line(P([(20 + k * 9, 46), (20 + k * 9, 64)]), fill=sd, width=max(1, int(4 * s)))

def sparks(d, x, y, t, col=Y, n=5, r=60):
    for i in range(n):
        ph = (t * 3 + i * 0.37) % 1.0
        ang = i * 2 * math.pi / n + 0.6
        rr = r * ph
        d.line((x + math.cos(ang) * rr, y + math.sin(ang) * rr, x + math.cos(ang) * (rr + 22), y + math.sin(ang) * (rr + 22)),
               fill=hex2rgb(col), width=5)

def socket(d, bg, x, y, s, a):
    d.rounded_rectangle((x - 110 * s, y - 110 * s, x + 110 * s, y + 110 * s), radius=24 * s, fill=C("#EDEDED", bg, a))
    r = 72 * s
    d.ellipse((x - r, y - r, x + r, y + r), fill=C("#D2D2D2", bg, a))
    for dx in (-26, 26):
        rr = 12 * s
        d.ellipse((x + dx * s - rr, y - rr, x + dx * s + rr, y + rr), fill=C("#3A3A3A", bg, a))

def plug(d, bg, x, y, s, a):
    """Plug pointing left, pins at the left."""
    d.rounded_rectangle((x - 60 * s, y - 70 * s, x + 70 * s, y + 70 * s), radius=26 * s, fill=C("#2B2B2B", bg, a))
    d.rectangle((x + 70 * s, y - 16 * s, x + 260 * s, y + 16 * s), fill=C("#2B2B2B", bg, a))
    for dy in (-26, 26):
        d.rounded_rectangle((x - 120 * s, y + dy * s - 9 * s, x - 60 * s, y + dy * s + 9 * s), radius=8 * s, fill=C(STEEL, bg, a))

def water(d, bg, level, bottom, t, a=1.0, x0=60, x1=1020):
    pts = [(x0, bottom)]
    for i in range(41):
        x = x0 + (x1 - x0) * i / 40
        pts.append((x, level + 10 * math.sin(i * 0.7 + t * 4)))
    pts.append((x1, bottom))
    d.polygon(pts, fill=C(BLUE, bg, a))
    d.line(pts[1:-1], fill=C("#8EC5FF", bg, a), width=5)

def mcb_panel(d, bg, x, y, s, a, off=0.0):
    d.rounded_rectangle((x - 230 * s, y - 170 * s, x + 230 * s, y + 170 * s), radius=24 * s, fill=C("#3A3F45", bg, a))
    d.rounded_rectangle((x - 200 * s, y - 110 * s, x + 200 * s, y + 110 * s), radius=10 * s, fill=C("#E6E6E6", bg, a))
    for i in range(4):
        bx = x - 150 * s + i * 100 * s
        d.rectangle((bx - 34 * s, y - 90 * s, bx + 34 * s, y + 90 * s), fill=C("#FAFAFA", bg, a), outline=C("#9E9E9E", bg, a), width=max(1, int(3 * s)))
        o = off if i == 0 else 0.0
        ty = y - 40 * s + 80 * s * o
        d.rounded_rectangle((bx - 18 * s, ty - 26 * s, bx + 18 * s, ty + 26 * s), radius=6 * s,
                            fill=C(RED if (i == 0 and o > 0.5) else ("#2B2B2B" if i else GREEN), bg, a))
    lab = "OFF" if off > 0.5 else "ON"
    d.text((x - 150 * s, y + 140 * s), lab, font=F(max(1, int(40 * s))), fill=C(RED if off > 0.5 else GREEN, bg, a), anchor="mm")

def tv(d, bg, x, y, s, a):
    d.rounded_rectangle((x - 130 * s, y - 85 * s, x + 130 * s, y + 85 * s), radius=10 * s, fill=C("#2B2B2B", bg, a))
    d.rectangle((x - 115 * s, y - 70 * s, x + 115 * s, y + 70 * s), fill=C("#4A6C8F", bg, a))
    d.polygon([(x - 40 * s, y + 110 * s), (x + 40 * s, y + 110 * s), (x + 15 * s, y + 85 * s), (x - 15 * s, y + 85 * s)], fill=C("#2B2B2B", bg, a))

def clipboard(d, bg, x, y, s, a, ticks=3):
    d.rounded_rectangle((x - 120 * s, y - 150 * s, x + 120 * s, y + 150 * s), radius=16 * s, fill=C("#F2F2F2", bg, a))
    d.rounded_rectangle((x - 50 * s, y - 170 * s, x + 50 * s, y - 130 * s), radius=10 * s, fill=C("#8A8A8A", bg, a))
    for i in range(3):
        yy = y - 70 * s + i * 75 * s
        d.line((x - 20 * s, yy, x + 85 * s, yy), fill=C("#B0B0B0", bg, a), width=max(1, int(10 * s)))
        if i < ticks:
            d.line((x - 85 * s, yy, x - 65 * s, yy + 18 * s, x - 35 * s, yy - 20 * s), fill=C(GREEN, bg, a), width=max(2, int(9 * s)))

def box(d, bg, x, y, s, a, labels=("?", "?", "?"), shown=3):
    d.polygon([(x - 230 * s, y - 170 * s), (x + 230 * s, y - 170 * s), (x + 200 * s, y - 230 * s), (x - 200 * s, y - 230 * s)], fill=C("#B98A4E", bg, a))
    d.rectangle((x - 230 * s, y - 170 * s, x + 230 * s, y + 230 * s), fill=C("#C99A5C", bg, a))
    drill(d, bg, x - 40 * s, y - 70 * s, a, 0.55 * s)
    for i in range(3):
        yy = y + 110 * s + i * 0  # labels in a row
        xx = x - 150 * s + i * 150 * s
        d.rounded_rectangle((xx - 66 * s, y + 120 * s, xx + 66 * s, y + 190 * s), radius=12 * s, fill=C("#141414", bg, a))
        if i < shown:
            d.text((xx, y + 155 * s), labels[i], font=F(max(1, int(30 * s))), fill=C(Y, bg, a), anchor="mm")

def dial(d, bg, x, y, s, a, v):
    r = 150 * s
    d.pieslice((x - r, y - r, x + r, y + r), 180, 360, fill=C("#2A2A2A", bg, a))
    for i, col in enumerate((GREEN, Y, RED)):
        d.arc((x - r + 18 * s, y - r + 18 * s, x + r - 18 * s, y + r - 18 * s), 180 + i * 60, 240 + i * 60, fill=C(col, bg, a), width=max(2, int(20 * s)))
    ang = math.pi + v * math.pi
    d.line((x, y, x + math.cos(ang) * r * 0.8, y + math.sin(ang) * r * 0.8), fill=C(WHITE, bg, a), width=max(2, int(12 * s)))
    rr = 18 * s
    d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=C(WHITE, bg, a))

def rev_arrows(d, bg, x, y, s, a, spin=0.0):
    r = 120 * s
    for k in (0, 1):
        st = spin * 180 / math.pi + k * 180
        d.arc((x - r, y - r, x + r, y + r), st + 20, st + 150, fill=C(Y if k == 0 else WHITE, bg, a), width=max(2, int(22 * s)))
        e = math.radians(st + 150)
        ex, ey = x + math.cos(e) * r, y + math.sin(e) * r
        tx, ty = -math.sin(e), math.cos(e)
        nx, ny = math.cos(e), math.sin(e)
        d.polygon([(ex + tx * 40 * s, ey + ty * 40 * s), (ex + nx * 30 * s, ey + ny * 30 * s), (ex - nx * 30 * s, ey - ny * 30 * s)],
                  fill=C(Y if k == 0 else WHITE, bg, a))

def popin(fn, t0=0.2):
    def f(d, bg, t):
        p = prog(t, t0, 0.45)
        if p > 0: fn(d, bg, t, clamp(p * 2), ease_back(p))
    return f

def src(d, bg, t, t0, txt, y=1640):
    text_block(d, bg, t, t0, txt, y, 30, "#8A8A8A", weight="Regular", width=900, lh=1.3)

# ======================= MUR =======================
def mur_hook_art(d, bg, t):
    rnd = ease_out(clamp(t / 2.6))
    sw = math.sin(t * 9) * 0.25
    wrench(d, bg, 400, 920, -0.5 + sw, 1.0, 1, "pas", grip=RED)
    nut(d, bg, 400, 920, 100, 1, round_=rnd)
    if (t * 9) % (2 * math.pi) < 1.0:
        sparks(d, 460, 860, t, n=6, r=70)

def mur_loop(D):
    def draw(d, bg, t):
        handle(d, bg)
        text_block(d, bg, t, 0.0, "3 KUNCI BUAT MUR", 400, 100, WHITE, highlight={"3", "KUNCI"}, hcolor=Y, lh=1.05)
        for i, k in enumerate(("pas", "inggris", "ring")):
            p = prog(t, 0.3 + i * 0.25, 0.45)
            if p > 0: wrench(d, bg, 210 + i * 330, 760, math.pi / 2, 0.55 * ease_back(p), clamp(p * 2), k)
        w = 0.45 * D
        p = prog(t, w, 0.4)
        if p > 0:
            r = 40 * ease_back(p) * (1 + 0.08 * math.sin(t * 9))
            d.ellipse((900 - r, 1150 - r, 900 + r, 1150 + r), fill=hex2rgb(RED))
            d.text((900, 1152), "!", font=F(max(1, int(56 * ease_back(p)))), fill=hex2rgb(WHITE), anchor="mm")
        text_block(d, bg, t, w, "Cuma 1 yang aman buat mur keras", 1240, 60, WHITE, highlight={"1", "AMAN"}, hcolor=RED, lh=1.2, width=940)
        text_block(d, bg, t, 0.75 * D, "Jawabannya di akhir", 1420, 48, GRAY, weight="Medium")
    return draw

def wr_art(kind, slip=None, glow=False):
    def f(d, bg, t):
        p = prog(t, 0.2, 0.45)
        if p <= 0: return
        a = clamp(p * 2); s = ease_back(p)
        sw = math.sin(t * 2.5) * 0.18
        wrench(d, bg, 360, 880, sw, 1.05 * s, a, kind)
        rnd = 0.0
        if slip is not None: rnd = ease_out(prog(t, slip, 1.2)) * 0.8
        nut(d, bg, 360, 880, 72 * s, a, round_=rnd)
        if glow and t > 0.8:
            r = 120 + 10 * math.sin(t * 6)
            d.ellipse((360 - r, 880 - r, 360 + r, 880 + r), outline=C(GREEN, bg, a), width=6)
    return f

def wicon(kind):
    return lambda d, bg, x, y, s, a: wrench(d, bg, x, y + 42, -math.pi / 2, s * 0.85, a, kind)

def MUR():
    return [
        ("m0", lambda D: hook_scene("MUR JADI BULAT?", {"BULAT?"}, RED, mur_hook_art, "...bukan murnya yang jelek", 0.5 * D, sub_y=1300)),
        ("m1", mur_loop),
        ("m2", lambda D: point("1", "Kunci pas", "Open-end wrench", wr_art("pas", slip=0.5 * D),
            [("Nyengkeram 2 sisi", True, 0.3 * D), ("Mur keras? Gampang selip", False, 0.55 * D)])),
        ("m3", lambda D: point("2", "Kunci inggris", "Adjustable wrench", wr_art("inggris"),
            [("Bisa disetel", True, 0.25 * D), ("Rahang longgar = mur dol", False, 0.65 * D)],
            pills=[("RAPETIN DULU", 0.5 * D, Y, "#111111")])),
        ("m4", lambda D: point("3", "Kunci ring", "Box-end wrench", wr_art("ring", glow=True),
            [("Nyengkeram semua sudut", True, 0.35 * D), ("Tenaga rata", True, 0.7 * D)], ncol=GREEN)),
        ("m5", lambda D: summary("Mur keras? Jawabannya:", "KUNCI RING",
            [("Mur keras", "Kunci ring", 0.1 * D), ("Mur ringan", "Kunci pas", 0.35 * D), ("Ukuran gak ada", "Kunci inggris", 0.55 * D)],
            [wicon("ring"), wicon("pas"), wicon("inggris")], 0.85 * D)),
        ("m6", lambda D: cta(0.3 * D, "Listrik pas banjir", 0.55 * D, "Tim kunci pas atau kunci ring?", {"PAS", "RING?"})),
    ]
MUR_SFX = [(0, 0.0, "err", 0.8), (0, 0.15, "pop", 0.6), (0, 0.45, "err", 0.8), (0, 0.5, "pop", 0.8),
           (1, 0.1, "pop", 1), (1, 0.17, "pop", 1), (1, 0.25, "pop", 1), (1, 0.45, "alert", 1),
           (2, 0.3, "ding", 0.8), (2, 0.55, "err", 1), (3, 0.25, "ding", 0.8), (3, 0.5, "pop", 1), (3, 0.65, "err", 1),
           (4, 0.35, "ding", 0.8), (4, 0.7, "ding", 0.8), (5, 0.03, "ding", 1), (5, 0.1, "pop", 1), (5, 0.35, "pop", 1),
           (5, 0.55, "pop", 1), (5, 0.85, "ding", 0.8), (6, 0.3, "pop", 1), (6, 0.55, "ding", 0.8)]

# ======================= BANJIR =======================
def banjir_hook_art(d, bg, t):
    wall(d, bg, 140, 660, 800, 600, 1)
    socket(d, bg, 540, 900, 1.0, 1)
    lvl = 1250 - 200 * ease_out(clamp(t / 2.2))
    water(d, bg, lvl, 1262, t, 1, x0=140, x1=940)
    px = 860 - 120 * ease_out(clamp(t / 1.2))
    plug(d, bg, px, 900, 0.9, 1)
    if t > 1.0:
        a = clamp((t - 1.0) / 0.3)
        r = 95
        d.ellipse((px - 140 - r, 900 - r, px - 140 + r, 900 + r), outline=C(RED, bg, a), width=12)
        d.line((px - 140 - 65, 900 - 65, px - 140 + 65, 900 + 65), fill=C(RED, bg, a), width=12)

def banjir_loop(D):
    def draw(d, bg, t):
        handle(d, bg)
        pill(d, bg, t, 0.0, "BMKG: HUJAN LEBAT JELANG NATARU", W // 2, 420, 34, "#2A2A2A", Y)
        text_block(d, bg, t, 0.25 * D, "3 LANGKAH DARI PLN", 520, 96, WHITE, highlight={"3", "PLN"}, hcolor=Y, lh=1.05)
        items = [lambda d, bg, a, s: mcb_panel(d, bg, 230, 880, 0.5 * s, a),
                 lambda d, bg, a, s: (socket(d, bg, 520, 880, 0.6 * s, a), plug(d, bg, 640, 880, 0.45 * s, a)),
                 lambda d, bg, a, s: clipboard(d, bg, 860, 880, 0.6 * s, a)]
        for i, fn in enumerate(items):
            p = prog(t, 0.3 * D + i * 0.2, 0.45)
            if p > 0: fn(d, bg, clamp(p * 2), ease_back(p))
        w = 0.65 * D
        p = prog(t, w, 0.4)
        if p > 0:
            r = 40 * ease_back(p) * (1 + 0.08 * math.sin(t * 9))
            d.ellipse((900 - r, 1110 - r, 900 + r, 1110 + r), fill=hex2rgb(RED))
            d.text((900, 1112), "!", font=F(max(1, int(56 * ease_back(p)))), fill=hex2rgb(WHITE), anchor="mm")
        text_block(d, bg, t, w, "Nomor 3 paling sering dilupain", 1200, 60, WHITE, highlight={"NOMOR", "3"}, hcolor=RED, lh=1.2, width=940)
        src(d, bg, t, 0.1, "Sumber: BMKG (prakiraan 18-24 Des, rilis 17 Des 2026); imbauan PLN (RM.id, 12 Des 2026)", y=1560)
    return draw

def mcb_art(D):
    def f(d, bg, t):
        p = prog(t, 0.2, 0.45)
        if p <= 0: return
        mcb_panel(d, bg, 540, 870, ease_back(p) * 0.95, clamp(p * 2), off=ease_out(prog(t, 0.28 * D, 0.3)))
    return f

def colokan_art(D):
    def f(d, bg, t):
        p = prog(t, 0.2, 0.45)
        if p <= 0: return
        a = clamp(p * 2); s = ease_back(p)
        socket(d, bg, 300, 960, 0.75 * s, a)
        out = ease_out(prog(t, 0.15 * D, 0.6))
        plug(d, bg, 400 + 180 * out, 960 - 40 * out, 0.6 * s, a)
        up = ease_out(prog(t, 0.55 * D, 0.8))
        d.rectangle((640, 950, 980, 970), fill=C("#8A6A4A", bg, a * up))
        tv(d, bg, 810, 1080 - 218 * up, 0.8 * s, a)
        water(d, bg, 1110, 1140, t, a, x0=140, x1=980)
    return f

def surut_art(D):
    def f(d, bg, t):
        p = prog(t, 0.2, 0.45)
        if p <= 0: return
        a = clamp(p * 2)
        wall(d, bg, 140, 700, 800, 400, a)
        socket(d, bg, 330, 860, 0.7, a)
        lvl = 900 + 200 * ease_out(prog(t, 0.1 * D, 1.5))
        if lvl < 1095: water(d, bg, lvl, 1100, t, a, x0=140, x1=940)
        q = prog(t, 0.55 * D, 0.45)
        if q > 0: clipboard(d, bg, 720, 880, 0.85 * ease_back(q), clamp(q * 2))
    return f

def BANJIR():
    return [
        ("b0", lambda D: hook_scene("JANGAN COLOK DULU!", {"JANGAN"}, RED, banjir_hook_art, "...air udah masuk rumah", 0.45 * D, sub_y=1320)),
        ("b1", banjir_loop),
        ("b2", lambda D: point("1", "Matiin MCB", "Selagi panel masih kering", mcb_art(D),
            [("Air mulai masuk: MCB OFF", True, 0.28 * D), ("Air sampai meteran? Jauhi", False, 0.6 * D)],
            pills=[("TELEPON PLN 123", 0.8 * D, Y, "#111111")])),
        ("b3", lambda D: point("2", "Cabut colokan", "Elektronik naik ke atas", colokan_art(D),
            [("Cabut semua colokan", True, 0.2 * D), ("Elektronik ke tempat tinggi", True, 0.55 * D)])),
        ("b4", lambda D: point("3", "Surut? Cek dulu", "Jangan langsung dinyalain", surut_art(D),
            [("Air surut belum tentu aman", False, 0.3 * D), ("Dicek petugas / teknisi", True, 0.65 * D)], ncol=RED)),
        ("b5", lambda D: summary("Air masuk rumah:", "MATIIN, CABUT, CEK",
            [("MCB", "Matiin", 0.15 * D), ("Colokan", "Cabut", 0.3 * D), ("Sebelum nyala", "Cek dulu", 0.5 * D)],
            [lambda d, bg, x, y, s, a: mcb_panel(d, bg, x, y, s * 0.9, a, off=1.0),
             lambda d, bg, x, y, s, a: plug(d, bg, x - 20, y, s * 2.0, a),
             lambda d, bg, x, y, s, a: clipboard(d, bg, x, y, s * 1.4, a)], 0.8 * D)),
        ("b6", lambda D: cta(0.3 * D, "Cuma beli 1 bor, pilih yang mana?", 0.62 * D, "Daerah lu udah hujan deras?", {"HUJAN", "DERAS?"})),
    ]
BANJIR_SFX = [(0, 0.0, "crackle", 0.6), (0, 0.3, "err", 0.9), (0, 0.45, "pop", 0.8),
              (1, 0.0, "pop", 1), (1, 0.25, "ding", 0.8), (1, 0.3, "pop", 1), (1, 0.36, "pop", 1), (1, 0.42, "pop", 1), (1, 0.65, "alert", 1),
              (2, 0.28, "thud", 0.7), (2, 0.6, "err", 1), (2, 0.8, "pop", 1), (3, 0.2, "pop", 1), (3, 0.55, "ding", 0.8),
              (4, 0.3, "err", 1), (4, 0.55, "pop", 1), (4, 0.65, "ding", 0.8), (5, 0.15, "pop", 1), (5, 0.3, "pop", 1), (5, 0.5, "pop", 1),
              (5, 0.8, "ding", 0.8), (6, 0.3, "pop", 1), (6, 0.62, "ding", 0.8)]

# ======================= SATU BOR =======================
def bor_hook_art(d, bg, t):
    drill(d, bg, 470, 860, 1, 1.15, spin=t * 4)
    p = prog(t, 1.0, 0.45)
    if p > 0:
        drill(d, bg, 700, 1040, clamp(p * 2), 0.8 * ease_back(p), spin=t * 4)
        a = clamp(p * 2)
        d.ellipse((800, 1110, 960, 1270), fill=C(RED, bg, a))
        d.text((880, 1192), "2x", font=F(max(1, int(70 * ease_back(p)))), fill=C(WHITE, bg, a), anchor="mm")

def bor_loop(D):
    def draw(d, bg, t):
        handle(d, bg)
        text_block(d, bg, t, 0.0, "3 TULISAN DI KOTAKNYA", 400, 96, WHITE, highlight={"3", "TULISAN"}, hcolor=Y, lh=1.05)
        p = prog(t, 0.25, 0.45)
        if p > 0: box(d, bg, 540, 900, ease_back(p) * 1.0, clamp(p * 2))
        w = 0.5 * D
        q = prog(t, w, 0.4)
        if q > 0:
            r = 40 * ease_back(q) * (1 + 0.08 * math.sin(t * 9))
            d.ellipse((840 - r, 1100 - r, 840 + r, 1100 + r), fill=hex2rgb(RED))
            d.text((840, 1102), "!", font=F(max(1, int(56 * ease_back(q)))), fill=hex2rgb(WHITE), anchor="mm")
        text_block(d, bg, t, w, "Nomor 3 paling sering dilewatin", 1240, 60, WHITE, highlight={"NOMOR", "3"}, hcolor=RED, lh=1.2, width=940)
    return draw

def hammer_art(D):
    def f(d, bg, t):
        p = prog(t, 0.2, 0.45)
        if p <= 0: return
        a = clamp(p * 2); s = ease_back(p)
        wall(d, bg, 760, 700, 220, 380, a)
        jit = math.sin(t * 60) * 5 if t > 0.4 * D else 0
        drill(d, bg, 470 + jit, 830, a, 0.85 * s, spin=t * 6)
        pill(d, bg, t, 0.3 * D, "MODE PALU / HAMMER", W // 2, 1110, 34, Y, "#111111")
    return f

def speed_art(D):
    def f(d, bg, t):
        p = prog(t, 0.2, 0.45)
        if p <= 0: return
        a = clamp(p * 2); s = ease_back(p)
        v = 0.85 - 0.65 * ease_out(prog(t, 0.45 * D, 0.8))
        dial(d, bg, 540, 960, 1.4 * s, a, v)
        text_block(d, bg, t, 0.5 * D, "BESI: PELAN", 1000, 44, GREEN)
    return f

def rev_art(D):
    def f(d, bg, t):
        p = prog(t, 0.2, 0.45)
        if p <= 0: return
        rev_arrows(d, bg, 540, 880, 1.2 * ease_back(p), clamp(p * 2), spin=-t * 2.2)
        pill(d, bg, t, 0.25 * D, "REVERSE", W // 2, 1110, 34, WHITE, "#111111")
    return f

def BOR():
    return [
        ("o0", lambda D: hook_scene("CUMA BELI 1 BOR?", {"1", "BOR?"}, Y, bor_hook_art, "...salah pilih, ujungnya beli 2", 0.45 * D, sub_y=1330)),
        ("o1", bor_loop),
        ("o2", lambda D: point("1", "Mode palu", "Tulisan: Hammer / Impact Drill", hammer_art(D),
            [("Tembok bata & beton", True, 0.45 * D), ("Gak ada? Tembok susah tembus", False, 0.7 * D)])),
        ("o3", lambda D: point("2", "Speed diatur", "Variable speed", speed_art(D),
            [("Besi kanopi: pelan & stabil", True, 0.5 * D), ("Kayu & tembok: lebih cepat", True, 0.8 * D)])),
        ("o4", lambda D: point("3", "Putar balik", "Reverse (R / L)", rev_art(D),
            [("Lepas sekrup", True, 0.45 * D), ("Narik mata bor nyangkut", True, 0.7 * D)], ncol=RED)),
        ("o5", lambda D: summary("Cek di kotaknya:", "HAMMER, SPEED, REVERSE",
            [("Tembok", "Hammer", 0.12 * D), ("Besi", "Speed", 0.25 * D), ("Sekrup", "Reverse", 0.38 * D)],
            [lambda d, bg, x, y, s, a: hammer(d, bg, x - 60, y + 20, -0.6, s * 0.9, a),
             lambda d, bg, x, y, s, a: dial(d, bg, x, y + 25, s * 1.4, a, 0.25),
             lambda d, bg, x, y, s, a: rev_arrows(d, bg, x, y, s * 1.6, a)], 0.85 * D)),
        ("o6", lambda D: cta(0.3 * D, "Kunci L vs torx", 0.55 * D, "Udah punya bor, atau masih pinjem tetangga?", {"PUNYA", "PINJEM"})),
    ]
BOR_SFX = [(0, 0.0, "buzz", 0.7), (0, 0.25, "pop", 0.9), (0, 0.3, "err", 0.8), (0, 0.45, "pop", 0.8),
           (1, 0.06, "pop", 1), (1, 0.5, "alert", 1), (2, 0.3, "pop", 1), (2, 0.4, "buzz", 0.5), (2, 0.45, "ding", 0.8), (2, 0.7, "err", 1),
           (3, 0.5, "ding", 0.8), (3, 0.8, "ding", 0.8), (4, 0.25, "pop", 1), (4, 0.45, "ding", 0.8), (4, 0.7, "ding", 0.8),
           (5, 0.12, "pop", 1), (5, 0.25, "pop", 1), (5, 0.38, "pop", 1), (5, 0.85, "ding", 0.8), (6, 0.3, "pop", 1), (6, 0.55, "ding", 0.8)]

VIDS = {"mur": (MUR, MUR_SFX), "banjir": (BANJIR, BANJIR_SFX), "satubor": (BOR, BOR_SFX)}

def build(which):
    b, rel = VIDS[which]
    sc, end, starts, ds = layout(which, b(), tail=0.4)
    return sc, end, sfx_events(starts, ds, rel)

if __name__ == "__main__":
    which, mode = sys.argv[1], sys.argv[2]
    sc, end, ev = build(which)
    if mode == "stills":
        render_abs(sc, end, None, Y, BG, stills=True, prefix=which)
    else:
        render_abs(sc, end, f"{which}_silent.mp4", Y, BG, prefix=which)
        sfx.build(ev, end, f"{which}_sfx.wav")
        if len(sys.argv) > 4:
            mix_audio(f"{which}_silent.mp4", sys.argv[3], f"{which}_sfx.wav", sys.argv[4])
        else:   # draft tanpa VO
            import subprocess
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{which}_silent.mp4", "-i", f"{which}_sfx.wav",
                            "-filter_complex", "[1:a]aresample=48000,volume=0.5[a]", "-map", "0:v", "-map", "[a]",
                            "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ac", "1", "-shortest", "-movflags", "+faststart",
                            sys.argv[3]], check=True)
