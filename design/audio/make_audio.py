# -*- coding: utf-8 -*-
"""
Original sound effects and placeholder music for Kings of the Pitch.
Everything is synthesised from scratch here (oscillators, noise, plucked-string
models). No samples, no generated voices.

    python3 design/audio/make_audio.py     (needs numpy + ffmpeg)

Writes .ogg files to game/assets/audio/.
"""
import os
import subprocess
import wave

import numpy as np

SR = 44100
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, "..", "..", "game", "assets", "audio"))
TMP = os.path.join(HERE, "_tmp")
os.makedirs(OUT, exist_ok=True)
os.makedirs(TMP, exist_ok=True)
rng = np.random.default_rng(2041)


def write(name, x, stereo=False, q=5):
    x = np.asarray(x, dtype=np.float64)
    peak = np.max(np.abs(x)) or 1.0
    x = x / peak * 0.89
    if stereo and x.ndim == 1:
        x = np.stack([x, x], axis=1)
    data = (x * 32767).astype(np.int16)
    tmp = os.path.join(TMP, name + ".wav")
    with wave.open(tmp, "wb") as w:
        w.setnchannels(2 if data.ndim == 2 else 1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data.tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-c:a", "libvorbis", "-q:a", str(q),
                    os.path.join(OUT, name + ".ogg")], check=True)
    os.remove(tmp)


def t(d):
    return np.arange(int(SR * d)) / SR


def env(n, a=0.005, r=0.1, total=None):
    total = total or n / SR
    e = np.ones(n)
    na = max(1, int(a * SR))
    nr = max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, na)
    e[-nr:] *= np.linspace(1, 0, nr)
    return e


def band(x, lo, hi):
    """FFT band-pass."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    m = ((f >= lo) & (f <= hi)).astype(float)
    # soft edges
    m = np.convolve(m, np.hanning(64) / np.hanning(64).sum(), mode="same")
    return np.fft.irfft(X * m, n=len(x))


def pink(n):
    w = rng.standard_normal(n)
    X = np.fft.rfft(w)
    f = np.fft.rfftfreq(n, 1 / SR)
    f[0] = 1
    return np.fft.irfft(X / np.sqrt(f), n=n)


def loopify(x, fade=1.0):
    n = int(fade * SR)
    head, tail = x[:n], x[-n:]
    w = np.linspace(0, 1, n)
    out = x[n:].copy()
    out[-n:] = tail * (1 - w) + head * w
    return out


# ---------------------------------------------------------------- crowd
def crowd_bed(d=20.0, energy=1.0):
    n = int(SR * d)
    base = band(pink(n), 150, 2500)
    # thousands of voices: slow random swells
    mod = band(rng.standard_normal(n), 0.05, 1.2)
    mod = 0.75 + 0.25 * mod / np.max(np.abs(mod))
    chatter = band(rng.standard_normal(n), 500, 3500) * (0.5 + 0.5 * np.abs(
        band(rng.standard_normal(n), 2, 8)))
    x = base * mod + 0.15 * chatter / np.max(np.abs(chatter)) * np.max(np.abs(base))
    return loopify(x * energy, 1.5)


def crowd_swell(d, peak_at, lo=200, hi=3000, voiced=True):
    n = int(SR * d)
    x = band(pink(n), lo, hi)
    tt = np.linspace(0, d, n)
    e = np.exp(-((tt - peak_at) / (d * 0.28)) ** 2)
    e = np.where(tt < peak_at, (tt / peak_at) ** 1.5, np.exp(-(tt - peak_at) * 1.4))
    if voiced:  # a broad vowel-like resonance ('ohhh')
        f0 = 180 + 30 * np.sin(2 * np.pi * 0.3 * tt)
        ph = np.cumsum(2 * np.pi * f0 / SR)
        vow = sum(np.sin(k * ph) / k for k in range(1, 12))
        vow = band(vow * (1 + 0.3 * rng.standard_normal(n)), 250, 1200)
        x = x / np.max(np.abs(x)) + 0.35 * vow / np.max(np.abs(vow))
    return x * e


def whistle(d=0.35, f=3100.0, trill=True):
    tt = t(d)
    fm = f + (60 * np.sin(2 * np.pi * 42 * tt) if trill else 0)
    ph = np.cumsum(2 * np.pi * fm / SR)
    x = np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.05 * rng.standard_normal(len(tt))
    am = 0.8 + 0.2 * np.sin(2 * np.pi * 42 * tt) if trill else 1
    return x * am * env(len(tt), 0.01, 0.05)


def kick(strength=1.0):
    tt = t(0.25)
    f = 90 + 140 * np.exp(-tt * 40)
    body = np.sin(np.cumsum(2 * np.pi * f / SR)) * np.exp(-tt * 18)
    click = band(rng.standard_normal(len(tt)), 1500, 6000) * np.exp(-tt * 120)
    return body * strength + 0.6 * click


def net():
    tt = t(0.7)
    x = band(rng.standard_normal(len(tt)), 2000, 9000) * np.exp(-tt * 6)
    return x * (1 - np.exp(-tt * 80))


def ui_tick(f=1400, d=0.06):
    tt = t(d)
    return np.sin(2 * np.pi * f * tt) * np.exp(-tt * 60) + 0.3 * np.sin(2 * np.pi * f * 2 * tt) * np.exp(-tt * 90)


def ui_select():
    a = ui_tick(880, 0.12)
    b = ui_tick(1320, 0.18)
    out = np.zeros(int(SR * 0.25))
    out[:len(a)] += a
    out[int(0.06 * SR):int(0.06 * SR) + len(b)] += b
    return out


def ui_back():
    a = ui_tick(990, 0.12)
    b = ui_tick(660, 0.16)
    out = np.zeros(int(SR * 0.25))
    out[:len(a)] += a
    out[int(0.05 * SR):int(0.05 * SR) + len(b)] += b
    return out


# ---------------------------------------------------------------- music
def pluck(freq, d, bright=0.5):
    """Karplus-Strong plucked tine - an mbira-like voice."""
    n = int(SR * d)
    p = max(2, int(SR / freq))
    buf = rng.uniform(-1, 1, p) * np.hanning(p)
    out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = 0.5 * (buf[i % p] + buf[(i + 1) % p]) * (0.994 + 0.004 * bright)
    tt = np.arange(n) / SR
    out += 0.25 * np.sin(2 * np.pi * freq * 2.01 * tt) * np.exp(-tt * 9)  # metallic overtone
    return out


def log_drum(freq, d=0.45):
    tt = t(d)
    f = freq * (1 + 0.6 * np.exp(-tt * 30))
    x = np.sin(np.cumsum(2 * np.pi * f / SR))
    x = np.tanh(2.2 * x) * np.exp(-tt * 5.5)
    return x


def kick_drum():
    tt = t(0.35)
    f = 48 + 110 * np.exp(-tt * 35)
    return np.sin(np.cumsum(2 * np.pi * f / SR)) * np.exp(-tt * 9)


def hat(d=0.06, open_=False):
    tt = t(0.25 if open_ else d)
    return band(rng.standard_normal(len(tt)), 6000, 14000) * np.exp(-tt * (12 if open_ else 70))


def shaker():
    tt = t(0.09)
    return band(rng.standard_normal(len(tt)), 4000, 11000) * np.sin(np.pi * np.arange(len(tt)) / len(tt)) ** 2


def clap():
    tt = t(0.25)
    x = band(rng.standard_normal(len(tt)), 900, 5000)
    e = np.exp(-tt * 25)
    for off in (0.01, 0.02):
        k = int(off * SR)
        e[k:] += np.exp(-tt[:len(tt) - k] * 30) * 0.6
    return x * e


def pad(freqs, d):
    tt = t(d)
    x = np.zeros(len(tt))
    for f in freqs:
        for det in (-0.004, 0, 0.004):
            ph = 2 * np.pi * f * (1 + det) * tt
            x += (2 / np.pi) * np.arcsin(np.sin(ph)) * 0.5 + 0.3 * np.sin(ph)
    x = band(x, 80, 2200)
    return x * env(len(tt), 0.4, 0.6)


def place(track, sample, at, gain=1.0):
    i = int(at * SR)
    j = min(len(track), i + len(sample))
    if i < len(track):
        track[i:j] += sample[:j - i] * gain


def note(n):  # midi -> Hz
    return 440.0 * 2 ** ((n - 69) / 12)


def song(bpm, bars, key_root, prog, melody, swing=0.0, logpat=None, seed=0, style="amapiano"):
    global rng
    rng = np.random.default_rng(seed)
    beat = 60.0 / bpm
    bar = beat * 4
    d = bars * bar + 2
    L = np.zeros(int(SR * d))
    R = np.zeros(int(SR * d))
    kd, cl, sh = kick_drum(), clap(), shaker()
    logpat = logpat or [0, 0.75, 1.5, 2.5, 3.25]
    for b in range(bars):
        t0 = b * bar
        chord = prog[b % len(prog)]
        # drums
        for q in range(4):
            if style == "amapiano" and q in (0, 2) or style != "amapiano":
                place(L, kd, t0 + q * beat, 0.9); place(R, kd, t0 + q * beat, 0.9)
        for q in (1, 3):
            place(L, cl, t0 + q * beat, 0.35); place(R, cl, t0 + q * beat + 0.004, 0.35)
        for s in range(16):
            sw = swing * beat / 4 if s % 2 else 0
            g = 0.18 if s % 4 else 0.26
            place(L if s % 2 else R, sh, t0 + s * beat / 4 + sw, g)
        if b % 2 == 1:
            place(L, hat(open_=True), t0 + 3.5 * beat, 0.15)
        # log drum bass line (amapiano signature)
        if b >= 2:
            for k, pos in enumerate(logpat):
                f = note(key_root - 12 + chord[0] + (7 if k == 3 else 0))
                ld = log_drum(f)
                place(L, ld, t0 + pos * beat, 0.55); place(R, ld, t0 + pos * beat, 0.55)
        # pad
        if b >= 4 or bars < 8:
            p_ = pad([note(key_root + c) for c in chord], bar)
            place(L, p_, t0, 0.12); place(R, p_, t0, 0.12)
        # mbira melody
        if b >= 4:
            for (pos, deg, dur) in melody[b % len(melody)]:
                f = note(key_root + 12 + deg)
                pk = pluck(f, max(0.35, dur * beat * 1.5))
                pan = 0.5 + 0.35 * np.sin(deg)
                place(L, pk, t0 + pos * beat, 0.32 * (1 - pan) * 2)
                place(R, pk, t0 + pos * beat + 0.006, 0.32 * pan * 2)
    # gentle intro/outro fades
    n = len(L)
    fade = np.ones(n)
    fi = int(SR * 2)
    fade[:fi] = np.linspace(0, 1, fi)
    fade[-fi:] = np.linspace(1, 0, fi)
    return np.stack([np.tanh(L * 1.1) * fade, np.tanh(R * 1.1) * fade], axis=1)


def main():
    write("crowd_bed", crowd_bed(24.0), stereo=True)
    write("crowd_cheer", crowd_swell(5.0, 0.9), stereo=True)
    write("crowd_ooh", crowd_swell(2.8, 0.6, 200, 1500), stereo=True)
    write("crowd_groan", crowd_swell(2.5, 0.4, 120, 900), stereo=True)
    write("whistle_short", whistle(0.32))
    long_w = np.concatenate([whistle(0.35), np.zeros(int(0.12 * SR)), whistle(0.35),
                             np.zeros(int(0.12 * SR)), whistle(0.9)])
    write("whistle_end", long_w)
    write("whistle_long", whistle(0.8))
    write("kick", kick(1.0))
    write("kick_soft", kick(0.5))
    write("net", net())
    write("ui_move", ui_tick())
    write("ui_select", ui_select())
    write("ui_back", ui_back())
    # three original menu tracks (placeholder score)
    # chords as semitone offsets from key root
    prog_a = [[0, 3, 7, 10], [5, 8, 12, 15], [3, 7, 10, 14], [-2, 2, 5, 9]]
    mel_a = [[(0, 0, 1), (1, 3, 0.5), (1.5, 7, 0.5), (2.5, 10, 1), (3.5, 7, 0.5)],
             [(0, 5, 1), (0.75, 8, 0.5), (1.5, 12, 1), (3, 10, 1)],
             [(0, 3, 0.5), (0.5, 7, 0.5), (1, 10, 1), (2, 14, 1), (3, 12, 1)],
             [(0, 2, 1), (1, 5, 0.5), (1.75, 9, 0.5), (2.5, 7, 1.5)]]
    write("music_bulawayo_sunrise", song(112, 40, 57, prog_a, mel_a, swing=0.12, seed=1), q=4)
    prog_b = [[0, 4, 7, 11], [9, 12, 16, 19], [5, 9, 12, 16], [7, 11, 14, 17]]
    mel_b = [[(0, 7, 0.5), (0.5, 11, 0.5), (1, 12, 0.5), (2, 16, 1), (3, 14, 1)],
             [(0, 9, 1), (1.5, 12, 0.5), (2, 16, 1), (3.5, 14, 0.5)],
             [(0, 5, 0.5), (0.5, 9, 0.5), (1.25, 12, 0.75), (2.5, 9, 1)],
             [(0, 7, 1), (1, 11, 0.5), (2, 14, 1), (3, 19, 1)]]
    write("music_constellation", song(118, 40, 60, prog_b, mel_b, swing=0.08, seed=2,
                                      logpat=[0, 1, 1.75, 2.5, 3.5], style="house"), q=4)
    prog_c = [[0, 3, 7], [-4, 0, 3], [-2, 2, 5], [-5, -2, 2]]
    mel_c = [[(0, 12, 0.5), (0.5, 10, 0.5), (1, 7, 1), (2.5, 3, 0.5), (3, 5, 1)],
             [(0, 8, 1), (1, 7, 0.5), (1.5, 3, 1), (3, 0, 1)],
             [(0, 10, 0.5), (0.75, 9, 0.5), (1.5, 5, 1), (3, 2, 1)],
             [(0, 7, 1), (1, 10, 0.5), (2, 14, 1), (3, 12, 1)]]
    write("music_matobo_nights", song(108, 40, 55, prog_c, mel_c, swing=0.15, seed=3,
                                      logpat=[0, 0.5, 1.5, 2.75, 3.5]), q=4)
    os.rmdir(TMP)
    print("audio written to", OUT)


if __name__ == "__main__":
    main()
