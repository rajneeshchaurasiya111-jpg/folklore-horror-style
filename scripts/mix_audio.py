#!/usr/bin/env python3
"""4-layer audio (SKILL 5.4 / kit audio engine): voice (EQ) + BGM drone (sidechain duck + twist-drop mutes) + room ambience (-36 dB)
+ spatial SFX (synthesised knocks, no files needed). Output: 48 kHz stereo WAV; loudness mastering (-14 LUFS) happens in the mux step.

  python3 scripts/mix_audio.py audio/voice_teen_dastak.mp3 build/mix.wav 24.4
"""
import subprocess, sys
import numpy as np

SR = 48000
KNOCKS = [(11.62, 0.85, 0.65), (11.98, 0.9, 0.65), (12.34, 1.0, 0.65), (23.00, 1.25, 0.5)]   # (time s, gain, pan 0=L..1=R)
TWIST_DROPS = [(10.95, 11.58), (22.35, 23.10)]       # BGM silence windows BEFORE each reveal (0.4-0.7 s)

def db(x): return 10 ** (x / 20.0)

def load_voice(path, total):
    flt = 'highpass=f=90,equalizer=f=3000:t=q:w=1:g=3.5,equalizer=f=250:t=q:w=1:g=-1.0,treble=g=3:f=5500,acompressor=threshold=-20dB:ratio=3:attack=8:release=120,volume=1.0'
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-af', flt, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    v = np.frombuffer(raw, np.float32).copy()
    out = np.zeros(int(total * SR), np.float32); n = min(len(v), len(out)); out[:n] = v[:n]
    return out

def smooth_env(x, attack=0.05, release=0.30):
    a = np.abs(x); env = np.zeros_like(a); e = 0.0
    ca, cr = np.exp(-1 / (attack * SR)), np.exp(-1 / (release * SR))
    # decimate for speed
    step = 64; ds = a[: len(a) // step * step].reshape(-1, step).max(1)
    out = np.zeros_like(ds)
    for i, v in enumerate(ds):
        e = ca * e + (1 - ca) * v if v > e else cr * e + (1 - cr) * v
        out[i] = e
    return np.interp(np.arange(len(a)), np.arange(len(ds)) * step + step / 2, out)

def drone(total):
    t = np.arange(int(total * SR)) / SR
    lfo = 0.5 + 0.5 * np.sin(2 * np.pi * 0.08 * t)
    sig = (0.50 * np.sin(2 * np.pi * 55.0 * t) + 0.32 * np.sin(2 * np.pi * (82.41 + 0.4 * np.sin(0.3 * t)) * t) +
           0.22 * np.sin(2 * np.pi * 58.3 * t + 1.3) + 0.14 * np.sin(2 * np.pi * 110.6 * t) * lfo)
    swell = 0.55 + 0.45 * np.clip((t - 8.0) / 14.0, 0, 1)            # tension builds
    return (sig * swell).astype(np.float32)

def wind(total):
    r = np.random.RandomState(3); n = r.randn(int(total * SR)).astype(np.float32)
    y = np.zeros_like(n); a = 0.015; s = 0.0
    for i in range(0, len(n)):                       # one-pole low-pass (slow but fine for 24 s)
        s += a * (n[i] - s); y[i] = s
    t = np.arange(len(n)) / SR
    return y * (0.6 + 0.4 * np.sin(2 * np.pi * 0.11 * t + 1.0)) * 6.0

def knock(gain):
    n = int(0.9 * SR); t = np.arange(n) / SR
    f = 55 + 45 * np.exp(-t / 0.05)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.11)
    r = np.random.RandomState(int(gain * 100)); nz = r.randn(n)
    nz = np.convolve(nz, np.ones(24) / 24, mode='same') * np.exp(-t / 0.02)
    click = np.sin(2 * np.pi * 820 * t) * np.exp(-t / 0.008) * 0.35
    k = (body * 0.9 + nz * 0.55 + click) * gain
    echo = np.zeros(n + int(0.35 * SR)); echo[:n] += k
    d = int(0.13 * SR); echo[d:d + n] += k * 0.28; d = int(0.27 * SR); echo[d:d + n] += k * 0.12
    return echo.astype(np.float32)

def place(buf, snd, at, pan):
    i = int(at * SR)
    for ch, g in ((0, np.cos(pan * np.pi / 2)), (1, np.sin(pan * np.pi / 2))):
        j = min(len(buf[ch]), i + len(snd)); buf[ch][i:j] += snd[: j - i] * g * 1.4

def main(voice_path, out_path, total):
    n = int(total * SR)
    voice = load_voice(voice_path, total)
    env = smooth_env(voice); env = env / (np.percentile(env, 98) + 1e-9)
    duck = np.clip(env, 0, 1)
    bgm = drone(total) * db(-24) * (1 - duck * (1 - db(-5)))            # -15 dB alone, ~-20 dB under voice
    t = np.arange(n) / SR
    for a, b in TWIST_DROPS:                                            # twist-drop mutes (30 ms ramps)
        g = np.clip(np.minimum((t - a) / 0.03, (b - t) / 0.03) * -1 + 1, 0, 1)
        g = np.where((t >= a) & (t <= b), 0.0, 1.0); g = np.convolve(g, np.ones(int(0.03 * SR)) / int(0.03 * SR), mode='same')
        bgm *= g
    amb = wind(total) * db(-34)
    mix = np.zeros((2, n), np.float32)
    for ch in (0, 1):
        mix[ch] += voice * db(-3) * 0.9 + bgm * (0.9 if ch == 0 else 1.0) + amb * (1.0 if ch == 0 else 0.85)
    for at, g, pan in KNOCKS: place(mix, knock(g * db(-7)), at, pan)
    # final boom under the last knock
    tb = np.arange(int(1.4 * SR)) / SR; boom = (np.sin(2 * np.pi * 42 * tb) * np.exp(-tb / 0.45) * db(-14)).astype(np.float32)
    place(mix, boom, 23.0, 0.5)
    # fade tail
    fade = np.clip((total - t) / 0.6, 0, 1); mix *= fade
    mix = np.clip(mix, -0.98, 0.98)
    pcm = (mix.T * 32767).astype('<i2').tobytes()
    import wave
    with wave.open(out_path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm)
    print('mix written', out_path, 'peak', float(np.abs(mix).max()))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], float(sys.argv[3]))
