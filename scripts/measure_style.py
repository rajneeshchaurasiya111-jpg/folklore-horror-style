#!/usr/bin/env python3
"""measure_style.py - numbers-only Reference vs Output comparison (STEP 1+2 of docs/STYLE_UPGRADE_PROTOCOL.md).

Usage:
  python3 scripts/measure_style.py REF.png OUT.png [--crop x0,y0,x1,y1] [--face x0,y0,x1,y1]
  python3 scripts/measure_style.py REF_DIR OUT_DIR      # compares sorted files pairwise, averages metrics

--crop   crop BOTH images (e.g. remove screen-recording pillarbox: 160,0,1440,720)
--face   face box (in 1280x720 coords AFTER crop/resize) for face-shading depth
Exit code is always 0; this is a measuring tool, not a gate.
"""
import sys, os, glob, argparse
import numpy as np
from PIL import Image
import scipy.ndimage as nd
import cv2

W, H = 1280, 720


def load(path, crop):
    im = Image.open(path).convert("RGB")
    if crop:
        im = im.crop(crop)
    return np.asarray(im.resize((W, H), Image.LANCZOS)).astype(np.float32)


def luma(a):
    return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]


def metrics(a, face=None):
    L = luma(a)
    mx, mn = a.max(2), a.min(2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0) * 100
    c = L[H // 3:2 * H // 3, W // 3:2 * W // 3].mean()
    k = 100
    corners = np.concatenate([L[:k, :k].ravel(), L[:k, -k:].ravel(), L[-k:, :k].ravel(), L[-k:, -k:].ravel()])
    hp = L - nd.gaussian_filter(L, 3)
    # outline proxy: dark thin strokes = pixels clearly darker than local blur
    line = (L - nd.gaussian_filter(L, 4)) < -10
    line_er = nd.binary_erosion(line, iterations=1)
    thick = line_er.sum()
    thin = max(line.sum() - thick, 1)
    out = {
        "shadow_area_pct (L<45)": 100 * (L < 45).mean(),
        "mean_brightness_pct": 100 * L.mean() / 255,
        "burnt_highlight_pct (L>240)": 100 * (L > 240).mean(),
        "saturation_mean_pct": sat.mean(),
        "saturation_p95_pct": np.percentile(sat, 95),
        "black_level_p1 (0-255)": np.percentile(L, 1),
        "contrast_p95_minus_p5 (0-255)": np.percentile(L, 95) - np.percentile(L, 5),
        "vignette_corner/center": corners.mean() / max(c, 1e-6),
        "grain_std (0-255)": hp[200:400, 100:300].std() if hp.size else 0.0,
        "edge_density_pct (Canny)": 100 * (cv2.Canny(L.astype(np.uint8), 60, 140) > 0).mean(),
        "outline_thick:thin (proxy)": thick / thin,
    }
    if face:
        x0, y0, x1, y1 = face
        out["face_shading_std (0-255)"] = L[y0:y1, x0:x1].std()
    return out


# tolerance = difference that counts as "1 unit of gap" (absolute, same unit as the metric)
TOL = {
    "shadow_area_pct (L<45)": 5, "mean_brightness_pct": 4, "burnt_highlight_pct (L>240)": 1,
    "saturation_mean_pct": 5, "saturation_p95_pct": 8, "black_level_p1 (0-255)": 6,
    "contrast_p95_minus_p5 (0-255)": 15, "vignette_corner/center": 0.08, "grain_std (0-255)": 0.5,
    "edge_density_pct (Canny)": 0.4, "outline_thick:thin (proxy)": 0.3, "face_shading_std (0-255)": 8,
}


def files(p):
    return sorted(glob.glob(os.path.join(p, "*.png")) + glob.glob(os.path.join(p, "*.jpg"))) if os.path.isdir(p) else [p]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ref"); ap.add_argument("out")
    ap.add_argument("--crop", type=lambda s: tuple(int(x) for x in s.split(",")))
    ap.add_argument("--face", type=lambda s: tuple(int(x) for x in s.split(",")))
    a = ap.parse_args()
    R, O = files(a.ref), files(a.out)
    if not R or not O:
        sys.exit("no images found")
    mr = [metrics(load(f, a.crop), a.face) for f in R]
    mo = [metrics(load(f, a.crop), a.face) for f in O]
    keys = list(mr[0].keys())
    rows = []
    for k in keys:
        r = float(np.mean([m[k] for m in mr])); o = float(np.mean([m[k] for m in mo]))
        gap = 100 * (o - r) / max(abs(r), 1e-6) if abs(r) > 1e-6 else 0.0
        rows.append((k, r, o, o - r, gap, abs(o - r) / TOL.get(k, 1.0)))
    print(f"{'METRIC':36s}{'REFERENCE':>12s}{'YOURS':>12s}{'DELTA':>12s}{'GAP %':>10s}{'SCORE':>8s}")
    for k, r, o, d, g, sc in rows:
        print(f"{k:36s}{r:12.2f}{o:12.2f}{d:12.2f}{g:10.1f}{sc:8.2f}")
    top = [x for x in sorted(rows, key=lambda x: -x[5])[:2] if x[5] >= 1.0]
    print("\nTOP-2 GAPS (SCORE = |delta| / tolerance; >= 1.0 is a real gap; fix ONLY these next):")
    if not top:
        print(" none - all metrics within tolerance")
    for i, (k, r, o, d, g, sc) in enumerate(top, 1):
        print(f" #{i} {k}: yours {o:.2f} vs reference {r:.2f} (delta {d:+.2f}, score {sc:.1f})")
    print("\nNote: metrics are global image statistics (1280x720, whole frame). Compare like-for-like shots (CU vs CU, WIDE vs WIDE).")


if __name__ == "__main__":
    main()
