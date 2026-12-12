#!/usr/bin/env python3
"""Voiceover -> per-frame viseme track (30 fps) for lip-sync.

Output JSON: {"fps":30,"n":N,"visemes":[ "", "open","half","o",... ],"env":[...]}
  ''  = silence  (lips_overlay HIDDEN -> resting closed lip shows)
Rules (SKILL.md 5.1): min_viseme_hold = 3 frames, silence >= 150 ms hides overlay.
Note: ElevenLabs char-timestamps nahi hain -> energy + spectral centroid se andaza (demo ke liye kaafi).
Chalao: python3 scripts/audioprep.py <voice.mp3> <out.json>
"""
import json, subprocess, sys, wave
import numpy as np

FPS = 30

def load_mono(path, sr=16000):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0, sr

def analyse(path):
    x, sr = load_mono(path)
    hop = sr // FPS
    n = len(x) // hop + 1
    env = np.zeros(n); cen = np.zeros(n)
    win = np.hanning(hop * 2)
    for i in range(n):
        seg = x[max(0, i * hop - hop // 2): i * hop + hop + hop // 2]
        if len(seg) < 64: continue
        seg = seg[:len(win)] * win[:len(seg)]
        env[i] = np.sqrt(np.mean(seg ** 2))
        sp = np.abs(np.fft.rfft(seg, 1024)); fr = np.fft.rfftfreq(1024, 1 / sr)
        cen[i] = (sp * fr).sum() / (sp.sum() + 1e-9)
    # light smoothing
    env_s = np.convolve(env, [0.25, 0.5, 0.25], mode='same')
    peak = np.percentile(env_s, 97)
    e = env_s / (peak + 1e-9)
    sil = e < 0.07
    vis = []
    for i in range(n):
        if sil[i]: vis.append(''); continue
        if cen[i] < 1100 and e[i] > 0.25: vis.append('o')
        elif e[i] > 0.52: vis.append('open')
        elif cen[i] > 2600: vis.append('half')
        else: vis.append('half' if e[i] < 0.34 else 'open')
    # silence must be >= 5 frames (150 ms) to hide; shorter dips -> keep previous viseme
    i = 0
    while i < n:
        if vis[i] == '':
            j = i
            while j < n and vis[j] == '': j += 1
            if j - i < 5 and i > 0 and j < n:
                for k in range(i, j): vis[k] = vis[i - 1]
            i = j
        else: i += 1
    # 3-frame debounce: merge runs shorter than 3 frames into previous run
    runs = []
    for i, v in enumerate(vis):
        if runs and runs[-1][0] == v: runs[-1][2] += 1
        else: runs.append([v, i, 1])
    for k in range(1, len(runs)):
        if runs[k][2] < 3 and runs[k][0] != '' and runs[k - 1][0] != '': runs[k][0] = runs[k - 1][0]
    out = []
    for v, s, l in runs: out += [v] * l
    return {'fps': FPS, 'n': n, 'duration': len(x) / sr, 'visemes': out[:n], 'env': [round(float(v), 3) for v in e]}

if __name__ == '__main__':
    d = analyse(sys.argv[1]); json.dump(d, open(sys.argv[2], 'w'))
    from collections import Counter
    print('frames', d['n'], Counter(d['visemes']))
