"""Shared helpers for reference-vs-demo analysis (real measurements, no assumptions)."""
import subprocess, numpy as np
A = '/mnt/user-data/attachments/fd658790-411e-5373-b9ad-02f960a0e4dc/'
REF = A + '6474bf45-Screen_Recording_20261212_082918.mp4'
DEMO = A + 'edd17846-teen_dastak_demo.mp4'
REF_CROP = 'crop=1280:720:160:0'          # 16:9 content area inside the 1600x720 screen recording
def decode(path, w, h, fps, crop=None, gray=False):
    vf = ([crop] if crop else []) + [f'fps={fps}', f'scale={w}:{h}:flags=area']
    pix = 'gray' if gray else 'rgb24'
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', ','.join(vf), '-f', 'rawvideo', '-pix_fmt', pix, '-'], capture_output=True, check=True).stdout
    c = 1 if gray else 3
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, c) if not gray else np.frombuffer(raw, np.uint8).reshape(-1, h, w)
