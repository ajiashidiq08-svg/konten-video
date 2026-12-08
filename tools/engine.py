import math, subprocess, os
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
FD = "/usr/share/fonts/truetype/google-fonts/"
_fc = {}
def F(size, w="Bold"):
    k = (size, w)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(FD + f"Poppins-{w}.ttf", size)
    return _fc[k]

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_back(x):
    x = clamp(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

def hex2rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def mix(c, bg, a):
    return tuple(int(bg[i] + (c[i] - bg[i]) * a) for i in range(3))

def prog(t, t0, dur=0.45): return clamp((t - t0) / dur)

def wrap(text, font, width, d):
    out = []
    for para in text.split("\n"):
        words, line = para.split(" "), ""
        for w_ in words:
            test = (line + " " + w_).strip()
            if d.textlength(test, font=font) <= width: line = test
            else:
                if line: out.append(line)
                line = w_
        out.append(line)
    return out

def text_block(d, bg, t, t0, text, y, size, color, weight="Bold", width=860,
               cx=W // 2, lh=1.18, highlight=None, hcolor=None):
    """Centered wrapped text that slides up and fades in. highlight: list of words in hcolor."""
    p = ease_out(prog(t, t0))
    if p <= 0: return y
    font = F(size, weight)
    lines = wrap(text, font, width, d)
    dy = (1 - p) * 50
    yy = y + dy
    for ln in lines:
        lw = d.textlength(ln, font=font)
        x = cx - lw / 2
        for i, word in enumerate(ln.split(" ")):
            seg = word + (" " if i < len(ln.split(" ")) - 1 else "")
            col = color
            if highlight and word.strip(".,?!:").upper() in highlight: col = hcolor
            d.text((x, yy), seg, font=font, fill=mix(hex2rgb(col), bg, p))
            x += d.textlength(seg, font=font)
        yy += size * lh
    return y + len(lines) * size * lh

def badge(d, bg, t, t0, label, cx, cy, r, fill, tcolor="#111111", size=None):
    s = ease_back(prog(t, t0, 0.5))
    if s <= 0: return
    a = clamp(prog(t, t0, 0.25))
    rr = r * s
    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=mix(hex2rgb(fill), bg, a))
    font = F(int((size or r) * s) or 1)
    d.text((cx, cy + 2), label, font=font, fill=mix(hex2rgb(tcolor), bg, a), anchor="mm")

def pill(d, bg, t, t0, label, cx, cy, size, fill, tcolor):
    a = ease_out(prog(t, t0))
    if a <= 0: return
    font = F(size)
    tw = d.textlength(label, font=font)
    pw, ph = tw + size * 1.2, size * 1.7
    oy = (1 - a) * 30
    d.rounded_rectangle((cx - pw/2, cy - ph/2 + oy, cx + pw/2, cy + ph/2 + oy), radius=ph/2,
                        fill=mix(hex2rgb(fill), bg, a))
    d.text((cx, cy + oy + 2), label, font=font, fill=mix(hex2rgb(tcolor), bg, a), anchor="mm")

def arrow(d, bg, t, t0, cx, base_y, length, up, color, width=34):
    p = ease_out(prog(t, t0, 0.6))
    if p <= 0: return
    L = length * p
    col = mix(hex2rgb(color), bg, clamp(p * 2))
    sgn = -1 if up else 1
    tip = base_y + sgn * L
    head = min(60, L * 0.5)
    d.rectangle((cx - width/2, min(base_y, tip - sgn * head), cx + width/2, max(base_y, tip - sgn * head)), fill=col)
    d.polygon([(cx - width * 1.6, tip - sgn * head), (cx + width * 1.6, tip - sgn * head), (cx, tip)], fill=col)

def gold_bar(d, bg, cx, cy, w, a=1.0, s=1.0):
    w *= s; h = w * 0.42
    top = w * 0.62
    c1, c2, c3 = hex2rgb("#F2C14E"), hex2rgb("#C9932B"), hex2rgb("#FFE29A")
    d.polygon([(cx - w/2, cy + h/2), (cx + w/2, cy + h/2), (cx + top/2, cy - h/2), (cx - top/2, cy - h/2)],
              fill=mix(c1, bg, a))
    d.polygon([(cx - w/2, cy + h/2), (cx + w/2, cy + h/2), (cx + w/2 - w*0.06, cy + h/2 - h*0.18), (cx - w/2 + w*0.06, cy + h/2 - h*0.18)],
              fill=mix(c2, bg, a))
    d.line((cx - top/2 + w*0.05, cy - h/2 + h*0.15, cx + top/2 - w*0.05, cy - h/2 + h*0.15), fill=mix(c3, bg, a), width=max(2, int(w*0.025)))

def render_scene(path, dur, bgcolor, draw_fn, fade_out=0.22):
    bg = hex2rgb(bgcolor)
    n = int(round(dur * FPS))
    tmp = path[:-4] + ".part.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
           "-pix_fmt", "yuv420p", "-r", str(FPS), tmp]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(n):
        t = i / FPS
        img = frame(bg, t, draw_fn)
        fo = clamp((t - (dur - fade_out)) / fade_out) if fade_out else 0
        if fo > 0:
            img = Image.blend(img, Image.new("RGB", (W, H), bg), fo)
        pr.stdin.write(img.tobytes())
    pr.stdin.close()
    if pr.wait() != 0: raise SystemExit("ffmpeg failed " + path)
    os.replace(tmp, path)

def frame(bg, t, draw_fn):
    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img)
    draw_fn(d, bg, t)
    return img

def concat(parts, out):
    lst = out + ".txt"
    with open(lst, "w") as f:
        for p in parts: f.write(f"file '{os.path.abspath(p)}'\n")
    tmp = out[:-4] + ".part.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-c", "copy", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, out)
