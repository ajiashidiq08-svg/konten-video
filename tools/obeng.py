"""Alat 02: 3 jenis kepala obeng. Same format as v2 (hook, open loop, progress bar)."""
import sys, math, json
from engine import *
from bor import check, BG, Y, WHITE, GRAY, DARK, C
from v2 import xmark, handle, with_bar, s_cta, RED, GREEN

T = json.load(open("obeng_times.json"))
STEEL, STEEL_D, HOLE = "#B8BEC4", "#7D848B", "#2A2D31"

def screwdriver(d, bg, x, y, s, a, kind="ph", ang=0.0):
    """Horizontal screwdriver, tip at (x, y), pointing right."""
    h = C(Y, bg, a); g = C("#3A3A3A", bg, a); st = C(STEEL, bg, a)
    d.rounded_rectangle((x - 520 * s, y - 50 * s, x - 300 * s, y + 50 * s), radius=40 * s, fill=h)
    for i in range(4):
        gx = x - 480 * s + i * 50 * s
        d.rounded_rectangle((gx, y - 38 * s, gx + 16 * s, y + 38 * s), radius=8 * s, fill=g)
    d.rounded_rectangle((x - 310 * s, y - 30 * s, x - 270 * s, y + 30 * s), radius=10 * s, fill=g)
    d.rectangle((x - 270 * s, y - 13 * s, x - 40 * s, y + 13 * s), fill=st)
    if kind == "slot":
        d.polygon([(x - 40 * s, y - 13 * s), (x, y - 20 * s), (x, y + 20 * s), (x - 40 * s, y + 13 * s)], fill=st)
    else:
        d.polygon([(x - 40 * s, y - 13 * s), (x, y), (x - 40 * s, y + 13 * s)], fill=st)

def head(d, bg, cx, cy, r, kind, a, strip=0.0, rot=0.0):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=C(STEEL, bg, a))
    d.ellipse((cx - r * 0.9, cy - r * 0.9, cx + r * 0.9, cy + r * 0.9), outline=C(STEEL_D, bg, a), width=max(1, int(r * 0.05)))
    hc = C(HOLE, bg, a)
    def arm(t, w, L):
        ca, sa = math.cos(t), math.sin(t)
        px, py = -sa * w, ca * w
        d.polygon([(cx + px, cy + py), (cx + ca * L + px * 0.6, cy + sa * L + py * 0.6),
                   (cx + ca * L - px * 0.6, cy + sa * L - py * 0.6), (cx - px, cy - py)], fill=hc)
    if kind == "slot":
        arm(rot, r * 0.12, r * 0.72); arm(rot + math.pi, r * 0.12, r * 0.72)
    else:
        for k in range(4): arm(rot + k * math.pi / 2, r * 0.14, r * 0.62)
        if kind == "pz":
            for k in range(4):
                t = rot + math.pi / 4 + k * math.pi / 2
                d.line((cx + math.cos(t) * r * 0.18, cy + math.sin(t) * r * 0.18,
                        cx + math.cos(t) * r * 0.42, cy + math.sin(t) * r * 0.42), fill=hc, width=max(1, int(r * 0.045)))
    if strip > 0:  # chewed-out centre: a ragged dark blob that grows
        pts = []
        for i in range(18):
            t = i / 18 * 2 * math.pi
            rr = r * 0.32 * strip * (0.75 + 0.35 * ((i * 7919) % 5) / 4)
            pts.append((cx + math.cos(t) * rr, cy + math.sin(t) * rr))
        d.polygon(pts, fill=hc)
        for i in range(6):
            t = i * 1.1
            d.line((cx + math.cos(t) * r * 0.3 * strip, cy + math.sin(t) * r * 0.3 * strip,
                    cx + math.cos(t) * r * 0.55 * strip, cy + math.sin(t) * r * 0.55 * strip),
                   fill=C("#E9ECEF", bg, a), width=max(1, int(r * 0.03)))

def s_hook(d, bg, t):
    text_block(d, bg, t, -1, "SEKRUP SAMPE DOL?", 360, 112, WHITE, highlight={"DOL"}, hcolor=RED, lh=1.05)
    g = clamp((t - 0.3) / 1.6)
    head(d, bg, 640, 880, 190, "ph", 1, strip=g, rot=math.sin(t * 30) * 0.06 * (t > 0.3))
    jit = math.sin(t * 50) * 5 if t > 0.3 else 0
    screwdriver(d, bg, 470 + jit, 880, 0.8, 1, "ph")
    text_block(d, bg, t, T["h_sub"], "...bisa jadi obengnya yang salah", 1220, 58, RED, width=980)

def s_loop(d, bg, t):
    handle(d, bg)
    text_block(d, bg, t, 0.0, "3 JENIS KEPALA OBENG", 400, 104, WHITE, highlight={"3", "OBENG"}, hcolor=Y, lh=1.05)
    for i, (cx, k) in enumerate(((230, "slot"), (540, "ph"), (850, "pz"))):
        p = prog(t, 0.3 + i * 0.2, 0.45)
        if p > 0: head(d, bg, cx, 860, 110 * ease_back(p), k, clamp(p * 2))
    p = prog(t, T["l_warn"], 0.4)
    if p > 0:
        r = 40 * ease_back(p) * (1 + 0.08 * math.sin(t * 9))
        d.ellipse((940 - r, 750 - r, 940 + r, 750 + r), fill=hex2rgb(RED))
        d.text((940, 752), "!", font=F(max(1, int(56 * ease_back(p)))), fill=hex2rgb(WHITE), anchor="mm")
    text_block(d, bg, t, T["l_warn"], "Nomor 3 sering dikira sama kayak nomor 2", 1100, 60, WHITE, highlight={"NOMOR", "3"}, hcolor=RED, lh=1.2, width=920)

def type_scene(num, name, alias, bullets, art, keys, ncol=Y):
    def draw(d, bg, t):
        handle(d, bg)
        badge(d, bg, t, 0.0, num, W // 2, 430, 62, ncol, size=58)
        text_block(d, bg, t, 0.1, name, 520, 96, Y, lh=1.1)
        text_block(d, bg, t, 0.25, alias, 640, 40, GRAY, weight="Medium")
        art(d, bg, t)
        for i, (b, ok) in enumerate(bullets):
            a = ease_out(prog(t, T[keys[i]], 0.35))
            if a <= 0: continue
            yy = 1200 + i * 96 + (1 - a) * 30
            (check if ok else xmark)(d, 170, yy + 26, 24, C(GREEN if ok else RED, bg, a), C(BG, bg, 1))
            d.text((220, yy), b, font=F(46, "Medium"), fill=C(WHITE if ok else "#FFB3B5", bg, a))
    return draw

def art_one(kind):
    def f(d, bg, t):
        p = prog(t, 0.3, 0.45)
        if p > 0:
            a = clamp(p * 2)
            head(d, bg, 730, 900, 150 * ease_back(p), kind, a, rot=(t - 0.3) * 0.8)
            screwdriver(d, bg, 560, 900, 0.75, a, kind)
    return f

def art_pz(d, bg, t):
    for i, (cx, k, lab) in enumerate(((330, "ph", "Plus (PH)"), (750, "pz", "Pozidriv (PZ)"))):
        p = prog(t, 0.3 + i * 0.3, 0.45)
        if p > 0:
            head(d, bg, cx, 900, 150 * ease_back(p), k, clamp(p * 2))
            text_block(d, bg, t, 0.4 + i * 0.3, lab, 1065, 40, WHITE if k == "ph" else Y, width=360, cx=cx)
    p = prog(t, T["pz_mark"], 0.4)
    if p > 0:  # ring around the extra lines
        r = 75 * ease_back(p)
        d.ellipse((750 - r, 900 - r, 750 + r, 900 + r), outline=hex2rgb(RED), width=8)

def s_sum(d, bg, t):
    handle(d, bg)
    text_block(d, bg, t, 0.0, "Sebelum muter:", 420, 56, WHITE, weight="Medium")
    text_block(d, bg, t, 0.2, "CEK KEPALA SEKRUPNYA", 500, 74, Y, lh=1.05, width=980)
    rows = [("slot", "Satu garis", "Obeng minus"), ("ph", "Tanda plus", "Obeng plus"), ("pz", "Plus + garis kecil", "Obeng PZ")]
    for i, (k, l, r) in enumerate(rows):
        a = ease_out(prog(t, 0.5 + i * 0.25, 0.35))
        if a <= 0: continue
        yy = 720 + i * 150 + (1 - a) * 30
        d.rounded_rectangle((90, yy, 990, yy + 120), radius=28, fill=C("#222222", bg, a))
        head(d, bg, 160, yy + 60, 40, k, a)
        d.text((225, yy + 60), l, font=F(40, "Medium"), fill=C(GRAY, bg, a), anchor="lm")
        d.text((950, yy + 60), r, font=F(42), fill=C(Y, bg, a), anchor="rm")
    pill(d, bg, t, T["s_save"], "SIMPAN VIDEO INI", W // 2, 1270, 40, Y, "#111111")

SC = [("o0", "d0", s_hook), ("o1", "d1", s_loop),
      ("o2", "d2", type_scene("1", "Obeng minus", "Flat / slotted",
          [("Sekrup kepala satu garis", True), ("Jangan buat nyongkel", False)], art_one("slot"), ["b1a", "b1b"])),
      ("o3", "d3", type_scene("2", "Obeng plus", "Phillips (PH)",
          [("Paling umum di rumah", True), ("Kekencengan? Loncat keluar", False)], art_one("ph"), ["b2a", "b2b"])),
      ("o4", "d4", type_scene("3", "Pozidriv", "PZ, mirip plus",
          [("Ada garis kecil tambahan", True), ("Sekrup furnitur rakitan", True), ("Pakai obeng plus? Dol", False)], art_pz, ["b3a", "b3b", "b3c"], ncol=RED)),
      ("o5", "d5", s_sum), ("o6", "d6", s_cta)]

if __name__ == "__main__":
    bg = hex2rgb(BG)
    total = sum(T[k] for _, k, _ in SC)
    off = 0; parts = []
    for name, k, fn in SC:
        f = with_bar(fn, off, total)
        if sys.argv[1:] == ["stills"]:
            frame(bg, T[k] - 0.3, f).save(f"still_{name}.png")
        else:
            render_scene(f"{name}.mp4", T[k], BG, f, fade_out=0.12); parts.append(f"{name}.mp4")
        off += T[k]
    if parts: concat(parts, "obeng_silent.mp4")
