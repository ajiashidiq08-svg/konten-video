"""Helpers minggu 53 (salinan w52, naskah dari naskah_w53): scene dibangun dari DURASI per kalimat naskah (bukan detik absolut),
jadi timing gampang diganti waktu VO asli datang.
Sumber timing: <key>_times.json {"durs": [...]} kalau ada (dari VO), kalau tidak estimasi naskah_w53."""
import json, os, subprocess
from naskah_w53 import est_durs

def durs(key):
    p = f"{key}_w53_times.json"
    if os.path.exists(p):
        return json.load(open(p))["durs"]
    return est_durs(key)

def layout(key, builders, tail=0.0):
    """builders: list of (name, fn(D) -> draw). Returns (scenes for render_abs, end, starts)."""
    ds = durs(key)
    assert len(ds) == len(builders), (key, len(ds), len(builders))
    ds = ds[:-1] + [ds[-1] + tail]
    sc, st = [], 0.0
    starts = []
    for (name, b), D in zip(builders, ds):
        sc.append((name, round(st, 3), b(D))); starts.append(st); st += D
    return sc, round(st, 3), starts, ds

def sfx_events(starts, ds, rel):
    """rel: list of (scene_idx, frac, name, gain) -> absolute events. Adds a whoosh on every cut."""
    ev = [[starts[i] + f * ds[i], n, g] for i, f, n, g in rel]
    ev += [[s - 0.12, "whoosh", 1] for s in starts[1:]]
    return ev

def silences(wav, noise="-35dB", dmin=0.18):
    out = subprocess.run(["ffmpeg", "-i", wav, "-af", f"silencedetect=noise={noise}:d={dmin}", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    res, s = [], None
    for ln in out.splitlines():
        if "silence_start" in ln: s = float(ln.split("silence_start:")[1])
        if "silence_end" in ln:
            e = float(ln.split("silence_end:")[1].split("|")[0]); res.append((s, e))
    return res

def retime(key, wav, out_dur=None):
    """Cari batas kalimat di VO: untuk tiap batas perkiraan (proporsi naskah), ambil jeda terdekat.
    Tulis <key>_times.json. Cek hasilnya manual (print)."""
    from naskah_w53 import est_durs
    est = est_durs(key)
    tot = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", wav],
                               capture_output=True, text=True).stdout)
    sil = [(s, e) for s, e in silences(wav) if e - s >= 0.2 and s > 0.3]
    scale = tot / sum(est)
    cum, bounds, used = 0.0, [], set()
    for d in est[:-1]:
        cum += d * scale
        best = min((i for i in range(len(sil)) if i not in used), key=lambda i: abs((sil[i][0] + sil[i][1]) / 2 - cum))
        used.add(best); bounds.append(round(sil[best][1] - 0.08, 2))
    bounds = sorted(bounds)
    starts = [0.0] + bounds
    end = out_dur or (tot + 0.3)
    ds = [round(b - a, 2) for a, b in zip(starts, starts[1:] + [end])]
    json.dump({"durs": ds, "vo": tot}, open(f"{key}_w53_times.json", "w"))
    print(key, "VO", round(tot, 2), "starts", starts, "durs", ds)
    return ds
