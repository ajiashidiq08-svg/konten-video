"""Helpers for the week-51 batch (14-20 Des 2026): absolute-time scenes synced to VO word timings,
SFX track + VO mix. Same look as seri.py / v2.py."""
import math, os, subprocess, json
from engine import *

def rot(pts, ang, s, ox, oy):
    ca, sa = math.cos(ang), math.sin(ang)
    return [(ox + (x * ca - y * sa) * s, oy + (x * sa + y * ca) * s) for x, y in pts]

def render_abs(scenes, end, out, bar_color, bg_hex, stills=False, prefix="s"):
    """scenes: list of (name, start, draw(d,bg,t_rel)). Scene i lasts until next start (last: until end)."""
    bg = hex2rgb(bg_hex)
    parts = []
    for i, (name, st, fn) in enumerate(scenes):
        en = scenes[i + 1][1] if i + 1 < len(scenes) else end
        dur = en - st
        def f(d, bg_, t, fn=fn, st=st):
            fn(d, bg_, t)
            g = clamp((st + t) / end)
            d.rectangle((0, 0, W, 12), fill=mix(hex2rgb("#3A3A3A"), bg_, 1))
            d.rectangle((0, 0, int(W * g), 12), fill=hex2rgb(bar_color))
        if stills:
            frame(bg, max(0, dur - 0.3), f).save(f"{prefix}_{name}_end.png")
            frame(bg, min(dur * 0.45, 2.0), f).save(f"{prefix}_{name}_mid.png")
            if i == 0: frame(bg, 0.0, f).save(f"{prefix}_{name}_f0.png")
        else:
            p = f"{prefix}_{name}.mp4"
            render_scene(p, dur, bg_hex, f, fade_out=0.12); parts.append(p)
    if parts: concat(parts, out)

def mix_audio(silent, vo, sfx_wav, out):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", vo, "-i", sfx_wav,
        "-filter_complex",
        # loudnorm outputs 192 kHz: resample back BEFORE amix, otherwise the VO tail gets cut
        "[1:a]aresample=48000,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[v];[2:a]aresample=48000,volume=0.32[s];"
        "[v][s]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.89[a]",
        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ac", "1",
        "-shortest", "-movflags", "+faststart", out], check=True)
