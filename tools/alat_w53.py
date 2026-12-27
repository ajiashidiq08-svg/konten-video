"""Alat 08 listrik pas banjir (berita BMKG 21 Des + PLN), 09 mur/kunci, 10 satu bor (DM @catatansiboi_).
Pakai gambar & scene dari alat_w52 (produksi minggu 52 yang belum pernah tayang); yang diganti: sumber berita banjir,
urutan seri (bocoran video berikutnya) dan timing dari naskah_w53 / VO."""
import sys, math
from engine import *
import alat_w52 as A
from alat_w52 import (socket, plug, mcb_panel, clipboard, handle, text_block, pill, RED, WHITE, Y, BG, src)
from alat_w51 import cta
from w51 import render_abs, mix_audio
from w53 import layout, sfx_events
import sfx

def banjir_loop(D):
    def draw(d, bg, t):
        handle(d, bg)
        pill(d, bg, t, 0.0, "BMKG: WASPADA HUJAN LEBAT NATARU", W // 2, 420, 34, "#2A2A2A", Y)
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
        src(d, bg, t, 0.1, "Sumber: siaran pers BMKG 21 Des 2026 (waspada cuaca ekstrem libur Nataru); imbauan PLN (RM.id, 12 Des 2026)", y=1560)
    return draw

def replace(scenes, name, fn):
    return [(n, fn if n == name else b) for n, b in scenes]

def BANJIR():
    sc = replace(A.BANJIR(), "b1", banjir_loop)
    return replace(sc, "b6", lambda D: cta(0.3 * D, "Mur jadi bulat? Salah kunci", 0.62 * D, "Daerah lu udah hujan deras?", {"HUJAN", "DERAS?"}))

def MUR():
    return replace(A.MUR(), "m6", lambda D: cta(0.3 * D, "Cuma beli 1 bor, pilih yang mana?", 0.62 * D, "Tim kunci pas atau kunci ring?", {"PAS", "RING?"}))

VIDS = {"banjir": (BANJIR, A.BANJIR_SFX), "mur": (MUR, A.MUR_SFX), "satubor": (A.BOR, A.BOR_SFX)}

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
