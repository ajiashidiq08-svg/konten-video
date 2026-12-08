import sys, math, json
from engine import *
from bor import drill, wall, check, BG, Y, WHITE, GRAY, DARK, C

T = json.load(open("intro_times.json")) if len(sys.argv) > 1 and sys.argv[1] == "render" else None

def logo(d, bg, cx, cy, R, a):
    """Drill-bit check logo: yellow disc, black check whose long stroke is a drill bit."""
    if a <= 0 or R <= 1: return
    y, k = C(Y, bg, a), C("#141414", bg, a)
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=y)
    sc = R * 520 / 380 / 390
    ox, oy = cx - 260 * R / 390, cy - 236 * R / 390
    P = lambda x, yy: (ox + x * sc, oy + yy * sc)
    def thick(p1, p2, w):
        d.line([P(*p1), P(*p2)], fill=k, width=max(1, int(w * sc)))
        for p in (p1, p2):
            x, yy = P(*p); rr = w * sc / 2; d.ellipse((x - rr, yy - rr, x + rr, yy + rr), fill=k)
    thick((40, 160), (150, 260), 72)
    ang = math.radians(-47.86); ca, sa = math.cos(ang), math.sin(ang)
    L = lambda x, yy: (150 + x * ca - yy * sa, 260 + x * sa + yy * ca)
    d.polygon([P(*L(*p)) for p in [(-10, -36), (240, -36), (240, 36), (-10, 36)]], fill=k)
    d.polygon([P(*L(*p)) for p in [(240, -36), (312, 0), (240, 36)]], fill=k)
    for x in (40, 78, 116, 154, 192):
        d.line([P(*L(x, -36)), P(*L(x + 28, 36))], fill=y, width=max(1, int(9 * sc)))
    x, yy = P(150, 260); rr = 36 * sc; d.ellipse((x - rr, yy - rr, x + rr, yy + rr), fill=k)
    f = F(max(1, int(58 * R / 390)))
    d.text((cx, oy + 445 * R / 390), "CEK DULU", font=f, fill=k, anchor="mm")

def handle(d, bg, t, t0):
    pill(d, bg, t, t0, "@cekalatdulu", W // 2, 290, 34, DARK, Y)

def tm(key, default):
    return T.get(key, default) if T else default

def s_intro(d, bg, t):
    p = prog(t, 0.0, 0.6)
    logo(d, bg, 540, 720, 260 * ease_back(p), clamp(p * 2))
    pill(d, bg, t, tm("i_pill", 0.5), "KENALAN DULU", W // 2, 1080, 38, Y, "#111111")
    text_block(d, bg, t, tm("i_text", 1.0), "Cek alat sebelum beli, biar gak salah pilih", 1170, 66, WHITE, highlight={"CEK", "ALAT"}, hcolor=Y, lh=1.15)

def s_title(d, bg, t):
    handle(d, bg, t, -1)
    text_block(d, bg, t, 0.0, "Paling sering bikin bingung:", 420, 52, GRAY, weight="Medium")
    text_block(d, bg, t, 0.3, "3 JENIS BOR YANG WAJIB LU KENAL", 520, 108, WHITE, highlight={"3", "BOR"}, hcolor=Y, lh=1.08)
    for i, (cx, s) in enumerate(((250, 0.55), (540, 0.68), (840, 0.82))):
        p = prog(t, tm("t_drills", 1.6) + i * 0.25, 0.5)
        if p > 0:
            drill(d, bg, cx - 20, 1120, clamp(p * 2), ease_back(p) * s, spin=t * 3)

def type_scene(num, name, alias, bullets, art, keys):
    def draw(d, bg, t):
        handle(d, bg, t, -1)
        badge(d, bg, t, 0.0, num, W // 2, 430, 62, Y, size=58)
        text_block(d, bg, t, 0.15, name, 520, 96, Y, lh=1.1)
        text_block(d, bg, t, 0.35, alias, 640, 40, GRAY, weight="Medium")
        art(d, bg, t)
        for i, b in enumerate(bullets):
            t0 = tm(keys[i], 1.5 + i * 0.8)
            a = ease_out(prog(t, t0))
            if a <= 0: continue
            yy = 1200 + i * 96 + (1 - a) * 30
            check(d, 190, yy + 26, 24, C("#3DDC84", bg, a), C(BG, bg, 1))
            d.text((240, yy), b, font=F(48, "Medium"), fill=C(WHITE, bg, a))
    return draw

def art1(d, bg, t):
    p = prog(t, 0.5, 0.5)
    if p > 0: drill(d, bg, 520, 860, clamp(p * 2), ease_back(p) * 0.95, spin=t * 4)

def art2(d, bg, t):
    p = prog(t, 0.5, 0.5)
    if p > 0:
        a = clamp(p * 2)
        wall(d, bg, 700, 760, 250, 300, a)
        drill(d, bg, 360 + math.sin(t * 40) * 3, 860, a, ease_back(p) * 0.85, spin=t * 4)
    pill(d, bg, t, 0.9, "MODE PALU", 825, 1110, 32, Y, "#111111")

def art3(d, bg, t):
    p = prog(t, 0.5, 0.5)
    if p > 0:
        a = clamp(p * 2)
        drill(d, bg, 470 + math.sin(t * 45) * 4, 840, a, ease_back(p) * 1.05, spin=t * 5)
    pill(d, bg, t, 0.9, "MATA BOR SDS", 810, 1010, 30, WHITE, "#111111")

def s_sum(d, bg, t):
    handle(d, bg, t, -1)
    text_block(d, bg, t, 0.0, "Sebelum beli, tanya dulu:", 420, 56, WHITE, weight="Medium")
    text_block(d, bg, t, 0.3, "MAU DIPAKAI BUAT APA?", 510, 100, Y, lh=1.08)
    rows = [("Kayu & sekrup", "Bor biasa"), ("Bata & beton ringan", "Bor tembok"), ("Beton keras & bongkar", "Bor bobok")]
    for i, (l, r) in enumerate(rows):
        a = ease_out(prog(t, 1.0 + i * 0.35))
        if a <= 0: continue
        yy = 820 + i * 150 + (1 - a) * 30
        d.rounded_rectangle((110, yy, 970, yy + 120), radius=28, fill=C("#222222", bg, a))
        d.text((150, yy + 60), l, font=F(42, "Medium"), fill=C(GRAY, bg, a), anchor="lm")
        d.text((930, yy + 60), r, font=F(44), fill=C(Y, bg, a), anchor="rm")

def s_cta(d, bg, t):
    p = prog(t, 0.0, 0.6)
    logo(d, bg, 540, 640, 200 * ease_back(p), clamp(p * 2))
    text_block(d, bg, t, 0.3, "Follow @cekalatdulu", 900, 72, WHITE, highlight={"@CEKALATDULU"}, hcolor=Y)
    pill(d, bg, t, tm("c_next", 1.2), "BESOK", W // 2, 1080, 34, Y, "#111111")
    text_block(d, bg, t, tm("c_next", 1.2) + 0.2, "Kenalan sama jenis-jenis obeng", 1150, 56, WHITE, weight="Medium")

def scenes():
    d = lambda k, v: tm(k, v)
    return [
        ("i0", d("d0", 5.0), s_intro),
        ("i1", d("d1", 5.0), s_title),
        ("i2", d("d2", 8.0), type_scene("1", "Bor biasa", "Drill / bor obeng", ["Kayu", "Besi tipis", "Pasang sekrup"], art1, ["b1a", "b1b", "b1c"])),
        ("i3", d("d3", 8.0), type_scene("2", "Bor tembok", "Impact / hammer drill", ["Bata", "Beton ringan", "Pasang rak & gorden"], art2, ["b2a", "b2b", "b2c"])),
        ("i4", d("d4", 8.0), type_scene("3", "Bor bobok", "Rotary hammer", ["Tenaga paling besar", "Beton keras", "Bongkar keramik"], art3, ["b3a", "b3b", "b3c"])),
        ("i5", d("d5", 5.0), s_sum),
        ("i6", d("d6", 5.0), s_cta),
    ]

if __name__ == "__main__":
    bg = hex2rgb(BG)
    if sys.argv[1:] and sys.argv[1] == "stills":
        for name, dur, fn in scenes():
            frame(bg, dur - 0.3, fn).save(f"still_{name}.png")
    else:
        parts = []
        for name, dur, fn in scenes():
            render_scene(f"{name}.mp4", dur, BG, fn); parts.append(f"{name}.mp4")
        concat(parts, "intro_silent.mp4")
