import numpy as np, wave, json, sys
SR = 48000
rng = np.random.default_rng(7)
def env(n, a=0.005, r=None):
    t = np.arange(n) / SR
    e = np.minimum(1, t / a)
    return e * (np.exp(-t / r) if r else 1)
def lp(x, k):  # one-pole low-pass, k may be array
    y = np.zeros_like(x); acc = 0.0
    k = np.broadcast_to(k, x.shape)
    for i in range(len(x)):
        acc += k[i] * (x[i] - acc); y[i] = acc
    return y
def whoosh(d=0.38):
    n = int(SR * d); t = np.linspace(0, 1, n)
    x = rng.standard_normal(n)
    k = 0.02 + 0.25 * np.sin(np.pi * t) ** 2
    y = lp(x, k) * np.sin(np.pi * t) ** 1.5
    return y / np.abs(y).max() * 0.55
def pop():
    n = int(SR * 0.09); t = np.arange(n) / SR
    f = 700 * np.exp(-t * 25) + 250
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 0.025) * 0.6
def ding(f=1568):
    n = int(SR * 0.7); t = np.arange(n) / SR
    return (np.sin(2*np.pi*f*t) + 0.4*np.sin(2*np.pi*f*1.5*t)) * env(n, 0.003, 0.18) * 0.35
def err():
    n = int(SR * 0.22); t = np.arange(n) / SR
    sq = np.sign(np.sin(2*np.pi*140*t)) * 0.5 + np.sin(2*np.pi*95*t)
    return lp(sq, 0.08) * env(n, 0.004, 0.09) * 0.55
def alert():
    return np.concatenate([ding(880)[:int(SR*0.14)], ding(660)])
def thud():
    n = int(SR * 0.4); t = np.arange(n) / SR
    y = np.sin(2*np.pi*(70 + 60*np.exp(-t*20))*t) * env(n, 0.002, 0.08)
    y += lp(rng.standard_normal(n), 0.15) * env(n, 0.001, 0.03) * 1.5
    return y / np.abs(y).max() * 0.8
def crackle(d=1.0):
    n = int(SR * d); y = np.zeros(n)
    for _ in range(26):
        p = rng.integers(0, n - 2000); m = int(SR * rng.uniform(0.003, 0.012))
        y[p:p+m] += rng.standard_normal(m) * env(m, 0.0005, 0.003) * rng.uniform(0.3, 0.8)
    return y * 0.6
def buzz(d=1.6):
    n = int(SR * d); t = np.arange(n) / SR
    saw = 2 * ((t * 118) % 1) - 1
    y = lp(saw, 0.12) * (0.7 + 0.3*np.sin(2*np.pi*31*t))
    e = np.minimum(1, t / 0.03) * np.minimum(1, (d - t) / 0.25)
    return y * e * 0.35
LIB = dict(whoosh=whoosh, pop=pop, ding=ding, err=err, alert=alert, thud=thud, crackle=crackle, buzz=buzz)
def build(events, dur, out):
    track = np.zeros(int(SR * dur) + SR)
    for t, name, g in events:
        s = LIB[name](); i = int(t * SR)
        track[i:i+len(s)] += s[:len(track)-i] * g
    track = np.clip(track, -1, 1)
    pcm = (track * 32767).astype(np.int16)
    with wave.open(out, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    build(spec["events"], spec["dur"], sys.argv[2])
