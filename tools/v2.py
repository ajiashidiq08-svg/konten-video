"""Alat 00 v2: hook-first, open loop, progress bar, logo only at the end."""
import sys, math, json
from engine import *
from bor import drill, wall, check, BG, Y, WHITE, GRAY, DARK, C
from intro import logo

T = json.load(open("v2_times.json"))
RED = "#FF5A5F"; GREEN = "#3DDC84"

def handle(d, bg):
    pill(d, bg, 1, 0, "@cekalatdulu", W // 2, 290, 34, DARK, Y)

def xmark(d, cx, cy, r, col, bgc):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    k = r * 0.42; w = max(2, int(r * 0.24))
    d.line((cx - k, cy - k, cx + k, cy + k), fill=bgc, width=w)
    d.line((cx - k, cy + k, cx + k, cy - k), fill=bgc, width=w)

CRACKS = [[(0, 0), (40, -30), (70, -20), (120, -70), (150, -60), (200, -110)],
          [(0, 0), (50, 20), (80, 60), (130, 70), (170, 120)],
          [(0, 0), (30, 50), (20, 100), (60, 150)],
          [(0, 0), (60, -5), (110, 20), (180, 10), (240, 40)]]

def s_hook(d, bg, t):
    # text is on screen from the very first frame
    text_block(d, bg, t, -1, "SALAH PILIH BOR?", 360, 118, WHITE, highlight={"BOR"}, hcolor=Y, lh=1.05)
    wall(d, bg, 600, 720, 360, 460, 1)
    hit = 0.25
    shake = math.sin(t * 55) * 6 if t > hit else 0
    push = min(1, t / hit) * 40
    drill(d, bg, 300 + push + shake, 900, 1, 1.05, spin=t * 6)
    cx, cy = 600, 860
    g = clamp((t - hit) / 1.4)
    for path in CRACKS:
        n = len(path) - 1
        seg = g * n
        pts = []
        for i in range(n):
            if seg <= i: break
            (x1, y1), (x2, y2) = path[i], path[i + 1]
            f = min(1, seg - i)
            if not pts: pts.append((cx + x1, cy + y1))
            pts.append((cx + x1 + (x2 - x1) * f, cy + y1 + (y2 - y1) * f))
        if len(pts) > 1:
            d.line(pts, fill=hex2rgb("#1A0A05"), width=9, joint="curve")
    for i in range(10):  # dust
        pt = (t - hit - i * 0.08)
        if 0 < pt < 0.9:
            ang = i * 2.1
            x = cx + math.cos(ang) * 160 * pt - 20
            y = cy + math.sin(ang) * 90 * pt + 200 * pt * pt
            r = 9 * (1 - pt)
            d.ellipse((x - r, y - r, x + r, y + r), fill=mix(hex2rgb("#C9A27A"), bg, 1 - pt))
    text_block(d, bg, t, T["h_sub"], "...tembok lu yang rusak", 1290, 62, RED, weight="Bold")

def s_loop(d, bg, t):
    handle(d, bg)
    text_block(d, bg, t, 0.0, "3 JENIS BOR", 420, 120, WHITE, highlight={"3", "BOR"}, hcolor=Y)
    for i, (cx, s) in enumerate(((240, 0.55), (530, 0.66), (830, 0.8))):
        p = prog(t, 0.2 + i * 0.2, 0.45)
        if p > 0:
            drill(d, bg, cx - 20, 860, clamp(p * 2), ease_back(p) * s, spin=t * 3)
    p = prog(t, T["l_warn"], 0.4)
    if p > 0:
        pulse = 1 + 0.08 * math.sin(t * 9)
        r = 46 * ease_back(p) * pulse
        d.ellipse((900 - r, 720 - r, 900 + r, 720 + r), fill=hex2rgb(RED))
        d.text((900, 722), "!", font=F(max(1, int(64 * ease_back(p)))), fill=hex2rgb(WHITE), anchor="mm")
    text_block(d, bg, t, T["l_warn"], "Nomor 3: jangan dibeli kalau cuma buat pasang rak", 1170, 60, WHITE, highlight={"NOMOR", "3"}, hcolor=RED, lh=1.2, width=920)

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
            (check if ok else xmark)(d, 190, yy + 26, 24, C(GREEN if ok else RED, bg, a), C(BG, bg, 1))
            d.text((240, yy), b, font=F(48, "Medium"), fill=C(WHITE if ok else "#FFB3B5", bg, a))
    return draw

def art1(d, bg, t):
    p = prog(t, 0.3, 0.45)
    if p > 0: drill(d, bg, 520, 860, clamp(p * 2), ease_back(p) * 0.95, spin=t * 4)

def art2(d, bg, t):
    p = prog(t, 0.3, 0.45)
    if p > 0:
        a = clamp(p * 2)
        wall(d, bg, 700, 760, 250, 300, a)
        drill(d, bg, 360 + math.sin(t * 40) * 3, 860, a, ease_back(p) * 0.85, spin=t * 4)
    pill(d, bg, t, T["m_palu"], "MODE PALU", 825, 1110, 32, Y, "#111111")

def art3(d, bg, t):
    p = prog(t, 0.3, 0.45)
    if p > 0:
        drill(d, bg, 470 + math.sin(t * 45) * 4, 840, clamp(p * 2), ease_back(p) * 1.05, spin=t * 5)
    pill(d, bg, t, T["m_sds"], "MATA BOR KHUSUS", 800, 1010, 30, WHITE, "#111111")

def s_sum(d, bg, t):
    handle(d, bg)
    text_block(d, bg, t, 0.0, "Sebelum beli, tanya dulu:", 420, 56, WHITE, weight="Medium")
    text_block(d, bg, t, 0.2, "MAU BUAT APA?", 500, 92, Y, lh=1.05)
    rows = [("Kayu & sekrup", "Bor biasa"), ("Bata & beton ringan", "Bor tembok"), ("Beton keras & bongkar", "Bor bobok")]
    for i, (l, r) in enumerate(rows):
        a = ease_out(prog(t, 0.6 + i * 0.25, 0.35))
        if a <= 0: continue
        yy = 700 + i * 150 + (1 - a) * 30
        d.rounded_rectangle((110, yy, 970, yy + 120), radius=28, fill=C("#222222", bg, a))
        d.text((150, yy + 60), l, font=F(42, "Medium"), fill=C(GRAY, bg, a), anchor="lm")
        d.text((930, yy + 60), r, font=F(44), fill=C(Y, bg, a), anchor="rm")
    pill(d, bg, t, T["s_save"], "SIMPAN VIDEO INI", W // 2, 1250, 40, Y, "#111111")

def s_cta(d, bg, t):
    p = prog(t, 0.0, 0.5)
    logo(d, bg, 540, 700, 230 * ease_back(p), clamp(p * 2))
    text_block(d, bg, t, 0.25, "Follow @cekalatdulu", 1000, 72, WHITE, highlight={"@CEKALATDULU"}, hcolor=Y)
    text_block(d, bg, t, 0.5, "Cek dulu sebelum beli", 1110, 48, GRAY, weight="Medium")

SC = [("h0", "d0", s_hook), ("h1", "d1", s_loop),
      ("h2", "d2", type_scene("1", "Bor biasa", "Drill / bor obeng",
          [("Kayu", True), ("Besi tipis & sekrup", True), ("Jangan dipaksa ke beton", False)], art1, ["b1a", "b1b", "b1c"])),
      ("h3", "d3", type_scene("2", "Bor tembok", "Impact / hammer drill",
          [("Bata", True), ("Beton ringan", True), ("Pasang rak & gorden", True)], art2, ["b2a", "b2b", "b2c"])),
      ("h4", "d4", type_scene("3", "Bor bobok", "Rotary hammer",
          [("Beton keras", True), ("Bongkar keramik", True), ("Cuma pasang rak? Kegedean", False)], art3, ["b3a", "b3b", "b3c"], ncol=RED)),
      ("h5", "d5", s_sum), ("h6", "d6", s_cta)]

def with_bar(fn, off, total):
    def draw(d, bg, t):
        fn(d, bg, t)
        g = clamp((off + t) / total)
        d.rectangle((0, 0, W, 12), fill=mix(hex2rgb("#3A3A3A"), bg, 1))
        d.rectangle((0, 0, int(W * g), 12), fill=hex2rgb(Y))
    return draw

if __name__ == "__main__":
    bg = hex2rgb(BG)
    total = sum(T[k] for _, k, _ in SC)
    off = 0; parts = []
    for name, k, fn in SC:
        f = with_bar(fn, off, total)
        if sys.argv[1:] == ["stills"]:
            frame(bg, T[k] - 0.3, f).save(f"still_{name}.png")
            if name == "h0": frame(bg, 0.0, f).save("still_h0_first.png")
        else:
            render_scene(f"{name}.mp4", T[k], BG, f, fade_out=0.12); parts.append(f"{name}.mp4")
        off += T[k]
    if parts: concat(parts, "v2_silent.mp4")
