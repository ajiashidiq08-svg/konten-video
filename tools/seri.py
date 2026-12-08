"""Generic builder for the 'Kenalan 3 jenis ...' series (same look as v2/obeng)."""
import sys, math, json
from engine import *
from bor import check, wall, BG, Y, WHITE, GRAY, DARK, C
from v2 import xmark, handle, with_bar, RED, GREEN
from intro import logo

STEEL, STEEL_D, GOLDB = "#B8BEC4", "#7D848B", "#D9A441"

# ---------- drawings ----------
def bit(d, bg, x, y, s, a, kind, col=STEEL):
    """Drill bit lying horizontally, tip at right, centred at (x, y)."""
    c, cd = C(col, bg, a), C(STEEL_D, bg, a)
    L = 420 * s; h = 34 * s
    x0 = x - L / 2
    d.rectangle((x0, y - h * 0.8, x0 + L * 0.35, y + h * 0.8), fill=c)          # shank
    body_end = x0 + L * 0.9
    d.rectangle((x0 + L * 0.35, y - h, body_end, y + h), fill=c)                # fluted body
    for i in range(7):
        gx = x0 + L * 0.37 + i * (L * 0.075)
        d.line((gx, y - h, gx + L * 0.05, y + h), fill=cd, width=max(1, int(6 * s)))
    if kind == "kayu":   # brad point: centre spike + two spurs
        d.polygon([(body_end, y - h), (body_end + 18 * s, y - h), (body_end, y - h * 0.3)], fill=c)
        d.polygon([(body_end, y + h), (body_end + 18 * s, y + h), (body_end, y + h * 0.3)], fill=c)
        d.polygon([(body_end, y - 8 * s), (body_end + 46 * s, y), (body_end, y + 8 * s)], fill=c)
    elif kind == "besi":  # cone point
        d.polygon([(body_end, y - h), (body_end + 40 * s, y), (body_end, y + h)], fill=c)
    else:                 # masonry: carbide plate wider than the body
        w = h * 1.45
        d.polygon([(body_end, y - w), (body_end + 26 * s, y - w * 0.55), (body_end + 34 * s, y),
                   (body_end + 26 * s, y + w * 0.55), (body_end, y + w)], fill=C("#E7EBEF", bg, a))

def plug_plastic(d, bg, x, y, s, a):
    c = C("#E5E5E5", bg, a); r = C("#9E9E9E", bg, a)
    d.rounded_rectangle((x - 150 * s, y - 40 * s, x + 120 * s, y + 40 * s), radius=14 * s, fill=c)
    d.rectangle((x + 120 * s, y - 52 * s, x + 140 * s, y + 52 * s), fill=c)   # collar
    for i in range(6):
        gx = x - 130 * s + i * 40 * s
        d.polygon([(gx, y - 40 * s), (gx + 22 * s, y - 56 * s), (gx + 30 * s, y - 40 * s)], fill=c)
        d.polygon([(gx, y + 40 * s), (gx + 22 * s, y + 56 * s), (gx + 30 * s, y + 40 * s)], fill=c)
        d.line((gx + 20 * s, y - 30 * s, gx + 20 * s, y + 30 * s), fill=r, width=max(1, int(4 * s)))

def plug_gypsum(d, bg, x, y, s, a):
    c = C("#F2F2F2", bg, a); r = C("#A8A8A8", bg, a)
    d.polygon([(x + 140 * s, y - 50 * s), (x + 140 * s, y + 50 * s), (x - 120 * s, y + 18 * s), (x - 170 * s, y), (x - 120 * s, y - 18 * s)], fill=c)
    for i in range(6):   # big coarse thread
        gx = x + 110 * s - i * 42 * s; hh = 72 * s - i * 9 * s
        d.line((gx, y - hh, gx - 22 * s, y + hh), fill=r, width=max(1, int(7 * s)))
    d.ellipse((x + 120 * s, y - 62 * s, x + 160 * s, y + 62 * s), fill=c)

def plug_dyna(d, bg, x, y, s, a, open_=0.0):
    st, sd, nut = C(STEEL, bg, a), C(STEEL_D, bg, a), C("#8C939A", bg, a)
    d.rectangle((x - 200 * s, y - 12 * s, x + 170 * s, y + 12 * s), fill=sd)    # bolt
    e = 18 * s * open_
    d.polygon([(x - 160 * s, y - 32 * s - e), (x + 60 * s, y - 32 * s), (x + 60 * s, y + 32 * s), (x - 160 * s, y + 32 * s + e)], fill=st)  # sleeve
    d.line((x - 150 * s, y, x + 10 * s, y), fill=sd, width=max(1, int(5 * s)))
    d.rectangle((x + 70 * s, y - 40 * s, x + 100 * s, y + 40 * s), fill=nut)     # washer
    d.rectangle((x + 100 * s, y - 34 * s, x + 150 * s, y + 34 * s), fill=nut)   # nut

# ---------- scene builders ----------
def hook_scene(title, hl, hcolor, art, sub, sub_t, sub_y=1250):
    def draw(d, bg, t):
        text_block(d, bg, t, -1, title, 360, 112, WHITE, highlight=hl, hcolor=hcolor, lh=1.05)
        art(d, bg, t)
        text_block(d, bg, t, sub_t, sub, sub_y, 58, RED, width=980)
    return draw

def loop_scene(title, hl, items, warn, warn_t, warn_hl):
    def draw(d, bg, t):
        handle(d, bg)
        text_block(d, bg, t, 0.0, title, 400, 100, WHITE, highlight=hl, hcolor=Y, lh=1.05)
        for i, fn in enumerate(items):
            p = prog(t, 0.3 + i * 0.2, 0.45)
            if p > 0: fn(d, bg, 540, 760 + i * 130, ease_back(p) * 0.85, clamp(p * 2))
        p = prog(t, warn_t, 0.4)
        if p > 0:
            r = 40 * ease_back(p) * (1 + 0.08 * math.sin(t * 9))
            d.ellipse((900 - r, 1020 - r, 900 + r, 1020 + r), fill=hex2rgb(RED))
            d.text((900, 1022), "!", font=F(max(1, int(56 * ease_back(p)))), fill=hex2rgb(WHITE), anchor="mm")
        text_block(d, bg, t, warn_t, warn, 1180, 58, WHITE, highlight=warn_hl, hcolor=RED, lh=1.2, width=940)
    return draw

def type_scene(num, name, alias, bullets, art, times, ncol=Y, pill_txt=None, pill_t=0):
    def draw(d, bg, t):
        handle(d, bg)
        badge(d, bg, t, 0.0, num, W // 2, 430, 62, ncol, size=58)
        text_block(d, bg, t, 0.1, name, 520, 92, Y, lh=1.1)
        text_block(d, bg, t, 0.25, alias, 635, 40, GRAY, weight="Medium")
        art(d, bg, t)
        if pill_txt: pill(d, bg, t, pill_t, pill_txt, W // 2, 1090, 34, WHITE, "#111111")
        for i, (b, ok) in enumerate(bullets):
            a = ease_out(prog(t, times[i], 0.35))
            if a <= 0: continue
            yy = 1200 + i * 96 + (1 - a) * 30
            (check if ok else xmark)(d, 170, yy + 26, 24, C(GREEN if ok else RED, bg, a), C(BG, bg, 1))
            d.text((220, yy), b, font=F(46, "Medium"), fill=C(WHITE if ok else "#FFB3B5", bg, a))
    return draw

def sum_scene(top, big, rows, save_t, icon_fns):
    def draw(d, bg, t):
        handle(d, bg)
        text_block(d, bg, t, 0.0, top, 420, 56, WHITE, weight="Medium")
        text_block(d, bg, t, 0.2, big, 500, 74, Y, lh=1.05, width=980)
        for i, (l, r) in enumerate(rows):
            a = ease_out(prog(t, 0.5 + i * 0.25, 0.35))
            if a <= 0: continue
            yy = 720 + i * 150 + (1 - a) * 30
            d.rounded_rectangle((90, yy, 990, yy + 120), radius=28, fill=C("#222222", bg, a))
            icon_fns[i](d, bg, 170, yy + 60, 0.22, a)
            d.text((260, yy + 60), l, font=F(40, "Medium"), fill=C(GRAY, bg, a), anchor="lm")
            d.text((950, yy + 60), r, font=F(42), fill=C(Y, bg, a), anchor="rm")
        pill(d, bg, t, save_t, "SIMPAN VIDEO INI", W // 2, 1270, 40, Y, "#111111")
    return draw

def cta_scene(next_t, next_txt):
    def draw(d, bg, t):
        p = prog(t, 0.0, 0.5)
        logo(d, bg, 540, 640, 210 * ease_back(p), clamp(p * 2))
        text_block(d, bg, t, 0.25, "Follow @cekalatdulu", 930, 70, WHITE, highlight={"@CEKALATDULU"}, hcolor=Y)
        pill(d, bg, t, next_t, "VIDEO BERIKUTNYA", W // 2, 1080, 34, Y, "#111111")
        text_block(d, bg, t, next_t + 0.15, next_txt, 1150, 54, WHITE, weight="Medium")
    return draw

def render(SC, T, out, stills=False):
    bg = hex2rgb(BG)
    total = sum(T[k] for _, k, _ in SC); off = 0; parts = []
    for name, k, fn in SC:
        f = with_bar(fn, off, total)
        if stills:
            frame(bg, T[k] - 0.3, f).save(f"still_{name}.png")
        else:
            render_scene(f"{name}.mp4", T[k], BG, f, fade_out=0.12); parts.append(f"{name}.mp4")
        off += T[k]
    if parts: concat(parts, out)
