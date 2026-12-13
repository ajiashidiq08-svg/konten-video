"""Alat 05 paku, 06 hebel (PRIORITAS), 07 tang. Format sama dengan seri.py (hook, open loop, 3 poin,
ringkasan, CTA + logo, progress bar). Timing absolut dari timestamp kata VO ElevenLabs."""
import sys, math
from engine import *
from seri import *          # bit, plug_plastic, hook_scene, type_scene, STEEL...
from bor import drill, wall, check, BG, Y, WHITE, GRAY, DARK, C
from v2 import xmark, handle, RED, GREEN
from intro import logo
from w51 import rot, render_abs, mix_audio
import sfx

WOOD = "#C9A27A"; HEBELC = "#D9D6CF"; HEBEL_D = "#B9B5AC"; BETON = "#3E464E"

# ---------------- drawings ----------------
def nail(d, bg, x, y, s, a, kind):
    """Horizontal nail centred at (x, y), tip to the right."""
    if kind == "biasa":
        L, h, hh, col = 380, 9, 30, STEEL
    elif kind == "tembak":
        L, h, hh, col = 330, 6, 10, "#C8CDD2"
    else:
        L, h, hh, col = 360, 15, 30, BETON
    c = C(col, bg, a)
    x0 = x - L * s / 2; x1 = x + L * s / 2
    tip = 36 * s
    d.rectangle((x0, y - h * s, x1 - tip, y + h * s), fill=c)
    d.polygon([(x1 - tip, y - h * s), (x1, y), (x1 - tip, y + h * s)], fill=c)
    if kind == "biasa":
        d.rectangle((x0 - 10 * s, y - hh * s, x0, y + hh * s), fill=c)
    elif kind == "tembak":
        d.rectangle((x0 - 8 * s, y - hh * s, x0, y + hh * s), fill=c)
    else:
        d.polygon([(x0 - 14 * s, y - hh * s), (x0, y - h * s), (x0, y + h * s), (x0 - 14 * s, y + hh * s)], fill=c)
        for i in range(9):   # grooves
            gx = x0 + 40 * s + i * 30 * s
            d.line((gx, y - h * s, gx + 14 * s, y + h * s), fill=C("#69737C", bg, a), width=max(1, int(4 * s)))
    d.line((x0 + 6 * s, y - h * s * 0.5, x1 - tip - 6 * s, y - h * s * 0.5), fill=C("#FFFFFF", bg, a * 0.35), width=max(1, int(3 * s)))

def nail_strip(d, bg, x, y, s, a):
    for i in range(4):
        nail(d, bg, x, y - 54 * s + i * 36 * s, s, a, "tembak")
    d.rectangle((x - 120 * s, y - 64 * s, x - 100 * s, y + 64 * s), fill=C("#E8B04A", bg, a))  # glue strip

def hammer(d, bg, px, py, ang, s, a):
    """Hammer pivoting at the grip end (px, py); ang=0 points right, head at the far end."""
    d.polygon(rot([(0, -14), (300, -11), (300, 11), (0, 14)], ang, s, px, py), fill=C(WOOD, bg, a))
    d.polygon(rot([(0, -18), (90, -16), (90, 16), (0, 18)], ang, s, px, py), fill=C("#2E2E2E", bg, a))
    d.polygon(rot([(270, -78), (335, -78), (335, 52), (318, 70), (270, 60)], ang, s, px, py), fill=C(STEEL, bg, a))

def hebel_wall(d, bg, x0, y0, w, h, a):
    c = C(HEBELC, bg, a); seam = C(HEBEL_D, bg, a)
    d.rectangle((x0, y0, x0 + w, y0 + h), fill=c)
    bh = 150
    for r in range(int(h // bh) + 1):
        yy = y0 + r * bh
        if r: d.line((x0, yy, x0 + w, yy), fill=seam, width=6)
        off = 0 if r % 2 == 0 else 150
        x = x0 + off
        while x < x0 + w:
            if x > x0: d.line((x, yy, x, min(yy + bh, y0 + h)), fill=seam, width=6)
            x += 300
    rnd = [(37, 91), (120, 33), (210, 140), (65, 210), (290, 60), (180, 260), (30, 330), (250, 380), (140, 420), (300, 300)]
    for px, py in rnd:   # pores
        if px < w and py < h:
            d.ellipse((x0 + px - 5, y0 + py - 5, x0 + px + 5, y0 + py + 5), fill=seam)

def plug_aac(d, bg, x, y, s, a):
    """Plug for aerated concrete: body with big wide fins."""
    c = C("#E5E5E5", bg, a); r = C("#9E9E9E", bg, a)
    d.rectangle((x - 150 * s, y - 26 * s, x + 130 * s, y + 26 * s), fill=c)
    d.rectangle((x + 130 * s, y - 50 * s, x + 150 * s, y + 50 * s), fill=c)
    for i in range(5):
        gx = x - 140 * s + i * 52 * s
        d.polygon([(gx, y - 26 * s), (gx + 46 * s, y - 80 * s), (gx + 46 * s, y - 26 * s)], fill=c)
        d.polygon([(gx, y + 26 * s), (gx + 46 * s, y + 80 * s), (gx + 46 * s, y + 26 * s)], fill=c)
        d.line((gx + 44 * s, y - 74 * s, gx + 44 * s, y + 74 * s), fill=r, width=max(1, int(3 * s)))

JAWS = {
    "kombinasi": [(-30, -8), (0, -8), (0, -160), (-20, -165), (-34, -100)],
    "lancip":    [(-26, -8), (0, -8), (0, -270), (-5, -270), (-14, -150)],
    "potong":    [(-38, -8), (0, -8), (0, -105), (-16, -112), (-40, -70)],
}
def pliers(d, bg, x, y, s, a, kind, open_=0.0, grip=Y, turn=0.0):
    st, sd, g = C(STEEL, bg, a), C(STEEL_D, bg, a), C(grip, bg, a)
    for sg in (-1, 1):
        ang = -sg * open_ + turn
        m = lambda pts: [(sg * px, py) for px, py in pts]
        d.polygon(rot(m([(-24, 0), (0, 0), (-14, 70), (-40, 70)]), ang, s, x, y), fill=st)           # neck
        d.polygon(rot(m([(-40, 66), (-14, 66), (-40, 320), (-76, 316)]), ang, s, x, y), fill=g)       # grip
        d.polygon(rot(m(JAWS[kind]), ang, s, x, y), fill=st)
        if kind == "kombinasi":
            for k in range(5):
                yy = -150 + k * 12
                d.line(rot(m([(-16, yy), (-2, yy)]), ang, s, x, y), fill=sd, width=max(1, int(3 * s)))
            d.polygon(rot(m([(0, -60), (-14, -48), (0, -36)]), ang, s, x, y), fill=C(BG, bg, 1))      # cutter notch
        if kind == "potong":
            d.line(rot(m([(-2, -100), (-2, -20)]), ang, s, x, y), fill=sd, width=max(1, int(4 * s)))
    r = 22 * s
    d.ellipse((x - r, y - r, x + r, y + r), fill=sd)
    d.ellipse((x - r * 0.45, y - r * 0.45, x + r * 0.45, y + r * 0.45), fill=st)

def small(fn, k):
    return lambda d, bg, x, y, s, a: fn(d, bg, x, y, s * k, a)

# ---------------- generic scenes ----------------
def bullets_draw(d, bg, t, bullets):
    for i, (b, ok, tt) in enumerate(bullets):
        a = ease_out(prog(t, tt, 0.35))
        if a <= 0: continue
        yy = 1200 + i * 96 + (1 - a) * 30
        (check if ok else xmark)(d, 170, yy + 26, 24, C(GREEN if ok else RED, bg, a), C(BG, bg, 1))
        d.text((220, yy), b, font=F(46, "Medium"), fill=C(WHITE if ok else "#FFB3B5", bg, a))

def point(num, name, alias, art, bullets, ncol=Y, pills=()):
    def draw(d, bg, t):
        handle(d, bg)
        badge(d, bg, t, 0.0, num, W // 2, 430, 62, ncol, size=58)
        text_block(d, bg, t, 0.1, name, 520, 92, Y, lh=1.1)
        text_block(d, bg, t, 0.25, alias, 635, 40, GRAY, weight="Medium")
        art(d, bg, t)
        for txt, pt, fill, tc in pills:
            pill(d, bg, t, pt, txt, W // 2, 1100, 34, fill, tc)
        bullets_draw(d, bg, t, bullets)
    return draw

def summary(top, big, rows, icons, save_t):
    """rows: (left, right, t_rel)"""
    def draw(d, bg, t):
        handle(d, bg)
        text_block(d, bg, t, 0.0, top, 420, 56, WHITE, weight="Medium")
        text_block(d, bg, t, 0.15, big, 500, 74, Y, lh=1.05, width=980)
        for i, (l, r, tt) in enumerate(rows):
            a = ease_out(prog(t, tt, 0.35))
            if a <= 0: continue
            yy = 720 + i * 150 + (1 - a) * 30
            d.rounded_rectangle((90, yy, 990, yy + 120), radius=28, fill=C("#222222", bg, a))
            icons[i](d, bg, 175, yy + 60, 0.22, a)
            d.text((285, yy + 60), l, font=F(40, "Medium"), fill=C(GRAY, bg, a), anchor="lm")
            d.text((950, yy + 60), r, font=F(42), fill=C(Y, bg, a), anchor="rm")
        pill(d, bg, t, save_t, "SIMPAN VIDEO INI", W // 2, 1270, 40, Y, "#111111")
    return draw

def cta(next_t, next_txt, q_t, q_txt, q_hl):
    def draw(d, bg, t):
        p = prog(t, 0.0, 0.5)
        logo(d, bg, 540, 560, 190 * ease_back(p), clamp(p * 2))
        text_block(d, bg, t, 0.25, "Follow @cekalatdulu", 830, 70, WHITE, highlight={"@CEKALATDULU"}, hcolor=Y)
        pill(d, bg, t, next_t, "VIDEO BERIKUTNYA", W // 2, 980, 34, Y, "#111111")
        text_block(d, bg, t, next_t + 0.15, next_txt, 1050, 54, WHITE, weight="Medium")
        a = ease_out(prog(t, q_t, 0.4))
        if a > 0:
            oy = (1 - a) * 40
            d.rounded_rectangle((90, 1225 + oy, 990, 1500 + oy), radius=36, fill=C("#222222", bg, a), outline=C(Y, bg, a), width=4)
        text_block(d, bg, t, q_t, q_txt, 1265, 58, WHITE, highlight=q_hl, hcolor=Y, lh=1.18, width=840)
        text_block(d, bg, t, q_t + 0.5, "Tulis di komen", 1425, 38, GRAY, weight="Medium")
    return draw

# ======================= PAKU =======================
def paku_hook_art(d, bg, t):
    wall(d, bg, 640, 690, 340, 460, 1)
    hits = [0.0, 0.55, 1.1, 1.65]
    bend = 0.2 + ease_out(clamp(t / 1.7)) * 0.6            # radians
    # nail: tip stuck in wall at (660, 910); straight part to bend point, then bent part to head
    bx, by = 560, 910
    d.rectangle((bx, by - 9, 660, by + 9), fill=hex2rgb(STEEL))
    L = 160
    hx, hy = bx - L * math.cos(bend), by - L * math.sin(bend)
    d.line((bx, by, hx, hy), fill=hex2rgb(STEEL), width=18)
    nx, ny = math.sin(bend), -math.cos(bend)
    d.line((hx + nx * 32, hy + ny * 32, hx - nx * 32, hy - ny * 32), fill=hex2rgb(STEEL), width=12)
    # hammer swinging onto the head
    last = max(h for h in hits if h <= t) if t >= 0 else 0
    ph = (t - last) / 0.55
    swing = -1.3 + 0.7 * ease_out(clamp(ph / 0.35)) - 0.7 * clamp((ph - 0.45) / 0.55)
    hammer(d, bg, 150, 1040, swing, 1.0, 1)
    if ph < 0.25:   # impact flash
        r = 40 + 80 * ph
        d.ellipse((hx - r, hy - r, hx + r, hy + r), outline=hex2rgb(Y), width=6)

PAKU = [
    ("p0", 0.0, hook_scene("PAKU BENGKOK?", {"BENGKOK?"}, RED, paku_hook_art, "...bukan salah palunya", 4.28, sub_y=1300)),
    ("p1", 5.95, loop_scene("3 JENIS PAKU", {"3", "PAKU"},
        [lambda d, bg, x, y, s, a: nail(d, bg, x, y, s * 1.4, a, "biasa"),
         lambda d, bg, x, y, s, a: nail(d, bg, x, y, s * 1.4, a, "tembak"),
         lambda d, bg, x, y, s, a: nail(d, bg, x, y, s * 1.4, a, "beton")],
        "Cuma 1 yang kuat masuk tembok bata", 7.68 - 5.95, {"1", "TEMBOK", "BATA"})),
    ("p2", 10.05, point("1", "Paku biasa", "Paku kayu",
        lambda d, bg, t: nail(d, bg, 540, 880, 1.6 * ease_back(prog(t, 0.3, 0.45)), clamp(prog(t, 0.3, 0.45) * 2), "biasa"),
        [("Buat kayu", True, 11.68 - 10.05), ("Ke tembok? Bengkok", False, 12.56 - 10.05)])),
    ("p3", 14.72, point("2", "Paku tembak", "Paku F / brad",
        lambda d, bg, t: nail_strip(d, bg, 560, 880, 1.6 * ease_back(prog(t, 0.3, 0.45)), clamp(prog(t, 0.3, 0.45) * 2)),
        [("Wajib pakai alat tembak", True, 17.6 - 14.72), ("Kayu & list", True, 19.36 - 14.72)])),
    ("p4", 20.66, point("3", "Paku beton", "Concrete nail",
        lambda d, bg, t: nail(d, bg, 540, 880, 1.6 * ease_back(prog(t, 0.3, 0.45)), clamp(prog(t, 0.3, 0.45) * 2), "beton"),
        [("Bata & beton", True, 24.12 - 20.66), ("Getas: dipukul miring patah", False, 27.6 - 20.66)],
        ncol=RED, pills=[("PAKAI KACAMATA", 29.96 - 20.66, Y, "#111111")])),
    ("p5", 31.28, summary("Pilih paku sesuai:", "PERMUKAANNYA",
        [("Kayu", "Paku biasa", 32.0 - 31.28), ("Kerjaan cepat", "Paku tembak", 33.6 - 31.28), ("Tembok", "Paku beton", 35.48 - 31.28)],
        [lambda d, bg, x, y, s, a: nail(d, bg, x, y, s * 1.2, a, "biasa"), lambda d, bg, x, y, s, a: nail(d, bg, x, y, s * 1.2, a, "tembak"),
         lambda d, bg, x, y, s, a: nail(d, bg, x, y, s * 1.2, a, "beton")], 37.04 - 31.28)),
    ("p6", 38.05, cta(39.36 - 38.05, "Ngebor tembok hebel", 41.68 - 38.05, "Lu tim paku beton atau fisher?", {"PAKU", "BETON", "FISHER?"})),
]
PAKU_END = 45.3
PAKU_SFX = [[0.0, "thud", 1], [0.55, "thud", 0.9], [1.1, "thud", 0.9], [1.65, "thud", 0.9], [0.9, "err", 0.7],
            [4.28, "pop", 0.8], [7.68, "alert", 1], [6.2, "pop", 1], [6.4, "pop", 1], [6.6, "pop", 1],
            [11.68, "ding", 0.8], [12.56, "err", 1], [17.6, "ding", 0.8], [19.36, "ding", 0.8],
            [24.12, "ding", 0.8], [27.6, "err", 1], [29.96, "pop", 1], [32.0, "pop", 1], [33.6, "pop", 1], [35.48, "pop", 1],
            [37.04, "ding", 0.8], [39.36, "pop", 1], [41.68, "ding", 0.8]]

# ======================= HEBEL =======================
def hebel_hook_art(d, bg, t):
    hebel_wall(d, bg, 620, 660, 360, 520, 1)
    r = 22 + 55 * ease_out(clamp(t / 2.2))
    cx, cy = 640, 900
    d.ellipse((cx - r * 0.5, cy - r, cx + r * 0.6, cy + r), fill=hex2rgb("#4A4740"))
    for i in range(14):   # crumbs falling
        pt = ((t * 1.3 + i * 0.13) % 1.0)
        x = cx - 10 - (i % 4) * 22 - 40 * pt
        y = cy + 20 + 300 * pt * pt + (i % 3) * 10
        rr = 6 + (i % 3) * 3
        d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=hex2rgb(HEBEL_D))
    drill(d, bg, 300 + math.sin(t * 55) * 6, 900, 1, 1.0, spin=t * 6)

def hebel_drill_art(d, bg, t):
    p = prog(t, 0.2, 0.45)
    if p > 0:
        drill(d, bg, 480, 800, clamp(p * 2), ease_back(p) * 0.85, spin=t * 4)
    a = ease_out(prog(t, 9.84 - 9.15, 0.35))
    if a > 0:   # MODE PALU crossed out
        pill(d, bg, t, 9.84 - 9.15, "MODE PALU", 330, 1110, 32, "#3A3A3A", WHITE)
        d.line((210, 1114, 450, 1106), fill=C(RED, bg, a), width=8)
    pill(d, bg, t, 15.28 - 9.15, "MODE BOR", 760, 1110, 32, GREEN, "#111111")

def hebel_size_art(d, bg, t):
    p = prog(t, 0.2, 0.45)
    if p > 0:
        a = clamp(p * 2); s = ease_back(p) * 1.3
        bit(d, bg, 520, 800, s, a, "beton")
        plug_plastic(d, bg, 540, 970, s * 0.9, a)
    a = ease_out(prog(t, 18.56 - 16.95, 0.35))
    if a > 0:
        c = C(Y, bg, a)
        for xx in (880, 905):
            pass
        d.line((860, 745, 860, 1025), fill=c, width=6)
        d.line((840, 745, 880, 745), fill=c, width=6); d.line((840, 1025, 880, 1025), fill=c, width=6)
        d.text((920, 885), "=", font=F(90), fill=c, anchor="lm")

def hebel_plug_art(d, bg, t):
    p = prog(t, 0.2, 0.45)
    if p > 0:
        a = clamp(p * 2)
        hebel_wall(d, bg, 560, 760, 420, 260, a)
        x = 760 - 260 * (1 - ease_out(prog(t, 0.6, 0.9)))
        plug_aac(d, bg, x, 890, 1.15, a)

def drill_icon(d, bg, x, y, s, a): drill(d, bg, x + 15, y - 10, a, s * 1.05)
HEBEL = [
    ("h0", 0.0, hook_scene("HEBEL JEBOL?", {"JEBOL?"}, RED, hebel_hook_art, "...lubangnya malah gede", 2.48, sub_y=1300)),
    ("h1", 5.3, loop_scene("3 HAL WAJIB", {"3", "WAJIB"},
        [small(drill_icon, 0.5), lambda d, bg, x, y, s, a: bit(d, bg, x, y, s, a, "beton"), small(plug_aac, 0.7)],
        "Nomor 3 paling sering kelewat", 6.84 - 5.3, {"NOMOR", "3"})),
    ("h2", 9.15, point("1", "Matiin mode palu", "Hebel lunak & berpori", hebel_drill_art,
        [("Getaran: lubang rontok", False, 13.12 - 9.15), ("Pakai mode bor biasa", True, 15.28 - 9.15)])),
    ("h3", 16.95, point("2", "Mata bor pas", "Ukuran sama dengan fisher", hebel_size_art,
        [("Jangan digoyang", False, 20.4 - 16.95), ("Kebesaran = fisher longgar", False, 21.68 - 16.95)])),
    ("h4", 24.8, point("3", "Fisher hebel", "Fisher khusus bata ringan", hebel_plug_art,
        [("Jangan fisher biasa", False, 26.08 - 24.8), ("Sirip lebar, nyengkeram", True, 27.4 - 24.8)], ncol=RED)),
    ("h5", 29.7, summary("Ngebor hebel:", "INGET 3 INI",
        [("Mode", "Bor biasa", 30.32 - 29.7), ("Mata bor", "Pas fisher", 31.52 - 29.7), ("Fisher", "Khusus hebel", 32.6 - 29.7)],
        [drill_icon, lambda d, bg, x, y, s, a: bit(d, bg, x, y, s, a, "beton"), plug_aac], 33.8 - 29.7)),
    ("h6", 35.0, cta(36.28 - 35.0, "3 jenis tang", 38.29 - 35.0, "Rumah lu bata merah atau hebel?", {"BATA", "MERAH", "HEBEL?"})),
]
HEBEL_END = 41.6
HEBEL_SFX = [[0.0, "buzz", 0.8], [0.6, "crackle", 0.8], [1.2, "err", 0.7], [2.48, "pop", 0.8], [6.84, "alert", 1],
             [5.6, "pop", 1], [5.8, "pop", 1], [6.0, "pop", 1], [9.84, "err", 0.8], [13.12, "err", 1], [15.28, "ding", 0.8],
             [18.56, "ding", 0.8], [20.4, "err", 1], [21.68, "err", 0.8], [26.08, "ding", 0.8], [27.4, "ding", 0.8],
             [30.32, "pop", 1], [31.52, "pop", 1], [32.6, "pop", 1], [33.8, "ding", 0.8], [36.28, "pop", 1], [38.29, "ding", 0.8]]

# ======================= TANG =======================
def tang_hook_art(d, bg, t):
    # pliers biting a thick nail, a chip of the blade flies off
    nail(d, bg, 540, 808, 1.3, 1, "beton")
    sq = 0.10 + 0.04 * math.sin(t * 30) * (1 if t < 1.2 else 0.2)
    pliers(d, bg, 540, 900, 1.15, 1, "potong", open_=sq, grip=RED)
    for i in range(3):
        pt = ((t - 0.35 - i * 0.5) % 1.5)
        if 0 < pt < 0.9:
            x = 560 + 260 * pt + i * 20; y = 760 - 200 * pt + 420 * pt * pt
            d.polygon([(x, y), (x + 18, y + 6), (x + 6, y + 20)], fill=hex2rgb(STEEL))
            r = 30 * (1 - pt)
            if pt < 0.2:
                d.ellipse((545 - r, 760 - r, 545 + r, 760 + r), outline=hex2rgb(Y), width=5)

def tang_loop(d, bg, t):
    handle(d, bg)
    text_block(d, bg, t, 0.0, "3 JENIS TANG", 400, 110, WHITE, highlight={"3", "TANG"}, hcolor=Y, lh=1.05)
    for i, (k, g) in enumerate((("kombinasi", Y), ("lancip", "#5B8DEF"), ("potong", RED))):
        p = prog(t, 0.2 + i * 0.2, 0.45)
        if p > 0: pliers(d, bg, 230 + i * 310, 820, 0.85 * ease_back(p), clamp(p * 2), k, open_=0.12, grip=g)
    w = 5.76 - 4.15
    p = prog(t, w, 0.4)
    if p > 0:
        r = 40 * ease_back(p) * (1 + 0.08 * math.sin(t * 9))
        d.ellipse((850 - r, 1150 - r, 850 + r, 1150 + r), fill=hex2rgb(RED))
        d.text((850, 1152), "!", font=F(max(1, int(56 * ease_back(p)))), fill=hex2rgb(WHITE), anchor="mm")
    text_block(d, bg, t, w, "Nomor 3 sering salah pakai", 1240, 60, WHITE, highlight={"NOMOR", "3"}, hcolor=RED, lh=1.2, width=940)

def tang_art(kind, grip):
    def f(d, bg, t):
        p = prog(t, 0.2, 0.45)
        if p > 0:
            op = 0.10 + 0.06 * math.sin(t * 3)
            pliers(d, bg, 500, 900, 1.05 * ease_back(p), clamp(p * 2), kind, open_=op, grip=grip, turn=math.pi / 2)
    return f

def pl_icon(kind, grip):
    return lambda d, bg, x, y, s, a: pliers(d, bg, x, y + 18, s * 0.8, a, kind, open_=0.1, grip=grip)

TANG = [
    ("t0", 0.0, hook_scene("TANG CEPET RUSAK?", {"RUSAK?"}, RED, tang_hook_art, "...gara-gara 1 tang buat semua", 2.16, sub_y=1330)),
    ("t1", 4.15, tang_loop),
    ("t2", 8.05, point("1", "Tang kombinasi", "Combination pliers", tang_art("kombinasi", Y),
        [("Jepit & puntir", True, 10.04 - 8.05), ("Potong kabel tipis", True, 11.68 - 8.05)],
        pills=[("PALING SERBA BISA", 12.8 - 8.05, WHITE, "#111111")])),
    ("t3", 14.1, point("2", "Tang lancip", "Long nose pliers", tang_art("lancip", "#5B8DEF"),
        [("Tempat sempit", True, 16.76 - 14.1), ("Bengkokin kawat kecil", True, 17.88 - 14.1)])),
    ("t4", 19.15, point("3", "Tang potong", "Diagonal cutter", tang_art("potong", RED),
        [("Khusus kabel & kawat", True, 20.64 - 19.15), ("Kawat keras / paku", False, 23.36 - 19.15)],
        ncol=RED, pills=[("MATA BISA GOMPAL", 25.52 - 19.15, RED, WHITE)])),
    ("t5", 27.2, summary("Pilih sesuai kerjaan:", "BEDA KERJA, BEDA TANG",
        [("Jepit & puntir", "Kombinasi", 27.92 - 27.2), ("Tempat sempit", "Lancip", 29.48 - 27.2), ("Motong kabel", "Tang potong", 31.12 - 27.2)],
        [pl_icon("kombinasi", Y), pl_icon("lancip", "#5B8DEF"), pl_icon("potong", RED)], 32.4 - 27.2)),
    ("t6", 33.6, cta(34.84 - 33.6, "Kenapa mur bisa jadi bulat", 37.52 - 33.6, "Lu paling sering pakai kombinasi atau lancip?", {"KOMBINASI", "LANCIP?"})),
]
TANG_END = 40.9
TANG_SFX = [[0.0, "err", 0.8], [0.35, "pop", 0.8], [0.85, "pop", 0.8], [1.35, "err", 0.8], [2.16, "pop", 0.8],
            [4.4, "pop", 1], [4.6, "pop", 1], [4.8, "pop", 1], [5.76, "alert", 1], [10.04, "ding", 0.8], [11.68, "ding", 0.8],
            [12.8, "pop", 1], [16.76, "ding", 0.8], [17.88, "ding", 0.8], [20.64, "ding", 0.8], [23.36, "err", 1], [25.52, "err", 0.8],
            [27.92, "pop", 1], [29.48, "pop", 1], [31.12, "pop", 1], [32.4, "ding", 0.8], [34.84, "pop", 1], [37.52, "ding", 0.8]]

VIDS = {"paku": (PAKU, PAKU_END, PAKU_SFX), "hebel": (HEBEL, HEBEL_END, HEBEL_SFX), "tang": (TANG, TANG_END, TANG_SFX)}

if __name__ == "__main__":
    which, mode = sys.argv[1], sys.argv[2]
    sc, end, ev = VIDS[which]
    for i, (n, st, fn) in enumerate(sc[1:], 1):     # whoosh on every cut
        ev = ev + [[st - 0.12, "whoosh", 1]]
    if mode == "stills":
        render_abs(sc, end, None, Y, BG, stills=True, prefix=which)
    else:
        render_abs(sc, end, f"{which}_silent.mp4", Y, BG, prefix=which)
        sfx.build(ev, end, f"{which}_sfx.wav")
        mix_audio(f"{which}_silent.mp4", sys.argv[3], f"{which}_sfx.wav", sys.argv[4])
