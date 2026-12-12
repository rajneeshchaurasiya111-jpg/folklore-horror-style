#!/usr/bin/env python3
"""synctoon_lite — PNG cut-out rig compositor (PIL/OpenCV/numpy) following SKILL.md.

 * Parts are loaded from core/images/characters/<id>/... (placeholder OR AI-generated PNGs, density from metadata.json)
 * Z-stack per SKILL 4.2, per-character isolated RGBA canvas, flip BEFORE lighting, 4-pass directional lighting (Z=95)
 * Eye-socket alpha clipping, blink 1h-3c-1h, fear pupil 0.65, head tilt about neck pivot
 * Framing presets by head-height fraction (see SKILL.md section 7), camera push-in/shake with >=1.03 overscan
"""
import json, math, os
import numpy as np
import cv2
from PIL import Image

W, H, FPS = 1920, 1080, 30
CHIN_Y = 590.0
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
CHARS = os.path.join(ROOT, 'core', 'images', 'characters')
cv2.setNumThreads(2)

# ----------------------------------------------------------------------------- matrices
def T(x, y): return np.array([[1, 0, x], [0, 1, y], [0, 0, 1]], np.float64)
def S(sx, sy=None): return np.array([[sx, 0, 0], [0, sx if sy is None else sy, 0], [0, 0, 1]], np.float64)
def R(deg, px=0, py=0):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a)
    return T(px, py) @ np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]], np.float64) @ T(-px, -py)

# ----------------------------------------------------------------------------- parts
class Part:
    def __init__(self, path, density):
        im = Image.open(path).convert('RGBA')
        bb = im.getbbox() or (0, 0, 1, 1)
        arr = np.asarray(im.crop(bb)).astype(np.float32)
        arr[..., :3] *= arr[..., 3:4] / 255.0          # premultiply
        self.arr, self.density = arr, density
        self.x0, self.y0 = bb[0] / density, bb[1] / density
        self.cache = {}

    def scaled(self, s):
        k = round(s, 3)
        if k not in self.cache:
            h, w = self.arr.shape[:2]; f = s / self.density
            nw, nh = max(1, int(round(w * f))), max(1, int(round(h * f)))
            self.cache[k] = (cv2.resize(self.arr, (nw, nh), interpolation=cv2.INTER_AREA), w, h)
        return self.cache[k]

    def warp(self, full, s, size=(W, H)):
        """full = 3x3 logical->screen. returns (roi float32 premult RGBA, x, y) or None."""
        img, w, h = self.scaled(s)
        nh, nw = img.shape[:2]
        M = full @ T(self.x0, self.y0) @ S((w / self.density) / nw, (h / self.density) / nh)
        pts = M @ np.array([[0, nw, nw, 0], [0, 0, nh, nh], [1, 1, 1, 1]], np.float64)
        x0, y0 = int(math.floor(pts[0].min())) - 1, int(math.floor(pts[1].min())) - 1
        x1, y1 = int(math.ceil(pts[0].max())) + 1, int(math.ceil(pts[1].max())) + 1
        x0c, y0c, x1c, y1c = max(x0, 0), max(y0, 0), min(x1, size[0]), min(y1, size[1])
        if x1c <= x0c or y1c <= y0c: return None
        M2 = M.copy(); M2[0, 2] -= x0c; M2[1, 2] -= y0c
        roi = cv2.warpAffine(img, M2[:2], (x1c - x0c, y1c - y0c), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        return roi, x0c, y0c

def over(canvas, item, alpha=1.0):
    if item is None: return None
    roi, x, y = item
    h, w = roi.shape[:2]
    if alpha != 1.0: roi = roi * alpha
    dst = canvas[y:y + h, x:x + w]
    canvas[y:y + h, x:x + w] = roi + dst * (1.0 - roi[..., 3:4] / 255.0)
    return (x, y, x + w, y + h)

def clip_to(ball, blank):
    """Eye-socket alpha clipping: ball masked by blank alpha."""
    if ball is None or blank is None: return None
    rl, lx, ly = ball; rb, bx, by = blank
    mask = np.zeros(rl.shape[:2], np.float32)
    ox0, oy0 = max(lx, bx), max(ly, by)
    ox1, oy1 = min(lx + rl.shape[1], bx + rb.shape[1]), min(ly + rl.shape[0], by + rb.shape[0])
    if ox1 <= ox0 or oy1 <= oy0: return None
    mask[oy0 - ly:oy1 - ly, ox0 - lx:ox1 - lx] = rb[oy0 - by:oy1 - by, ox0 - bx:ox1 - bx, 3] / 255.0
    return rl * mask[..., None], lx, ly

# ----------------------------------------------------------------------------- character
class Character:
    def __init__(self, cid):
        self.id = cid
        base = os.path.join(CHARS, cid)
        self.meta = json.load(open(os.path.join(base, 'metadata.json')))
        self.den = self.meta.get('png_density', 1)
        self.base = base
        self.parts = {}
        for dp, _, fs in os.walk(base):
            for f in fs:
                if f.endswith('.png'):
                    rel = os.path.relpath(os.path.join(dp, f), base)
                    self.parts[rel] = Part(os.path.join(dp, f), self.den)
        m = self.meta
        self.ex = m['face']['eye_x']; self.ey = m['face']['eye_y']
        self.pv = m['pivots']
        self.hs = m['height_scale']

    def P(self, rel): return self.parts.get(rel)

    # ---- pose -> canvas
    def draw(self, s, ref_screen, flip=False, view='front', pose=None):
        pose = pose or {}
        canvas = np.zeros((H, W, 4), np.float32)
        F = np.array([[-1, 0, 1024], [0, 1, 0], [0, 0, 1]], np.float64) if flip else np.eye(3)
        rx, ry = ref_screen
        base = T(rx - s * 512, ry - s * CHIN_Y) @ S(s) @ F
        bbox = [W, H, 0, 0]
        def put(item, a=1.0):
            b = over(canvas, item, a)
            if b: bbox[0] = min(bbox[0], b[0]); bbox[1] = min(bbox[1], b[1]); bbox[2] = max(bbox[2], b[2]); bbox[3] = max(bbox[3], b[3])
        def pr(rel, M, a=1.0):
            p = self.P(rel)
            return p.warp(M, s) if p else None

        sy = pose.get('breath', 1.0)
        dy_sh = -(1440 - 690) * (sy - 1.0)
        bob = pose.get('head_bob', 0.0)
        if view == 'back':
            put(pr('back/back_full.png', base @ T(0, dy_sh * 0.5)))
            return canvas, bbox
        v = view
        sfx = '_side' if v == 'side' else ''
        # legs, neck, torso
        put(pr(f'{v}/legs/leg_front{sfx}.png', base))
        put(pr(f'{v}/body/neck{sfx}.png', base @ T(0, dy_sh * 0.6)))
        torso_M = base @ T(0, 1440) @ S(1, sy) @ T(0, -1440)
        put(pr(f'{v}/body/torso{sfx}.png', torso_M))
        # head group
        tilt = pose.get('head_tilt', 0.0)
        head_M = base @ T(pose.get('head_dx', 0), dy_sh + bob) @ R(tilt, 512, CHIN_Y + 20) @ T(0, -(920 - CHIN_Y - 20))
        hp = f'{v}/head/'
        put(pr(hp + ('head_side.png' if v == 'side' else 'head_M.png'), head_M))
        eye = pose.get('eye', 'neutral'); fear = pose.get('fear', 0.0)
        pdx, pdy = pose.get('pupil', (0, 0))
        pdx = max(-8, min(8, pdx)); pdy = max(-6, min(6, pdy))
        if v == 'front':
            for i, sd in enumerate('LR'):
                blank = pr(hp + f'eye_blank_{sd}.png', head_M)
                put(blank)
                ex, ey = self.ex[i], self.ey
                sc = 1 - (1 - self.meta['clamps']['fear_pupil_scale']) * fear
                ball_M = head_M @ T(pdx, pdy) @ T(ex, ey) @ S(sc) @ T(-ex, -ey)
                put(clip_to(pr(hp + f'eye_ball_{sd}.png', ball_M), blank))
                put(pr(hp + f'eyelids/eyelid_{eye}_{sd}.png', head_M))
                put(pr(hp + f'eyebrows/brow_{pose.get("brow", "neutral")}_{sd}.png', head_M @ T(0, pose.get('brow_dy', 0))))
            if fear > 0.5: put(pr(hp + 'fx/sweat_drop.png', head_M), 0.9)
        else:
            blank = pr(hp + 'eye_blank.png', head_M); put(blank)
            sc = 1 - (1 - self.meta['clamps']['fear_pupil_scale']) * fear
            ball_M = head_M @ T(pdx, pdy) @ T(630, 650) @ S(sc) @ T(-630, -650)
            put(clip_to(pr(hp + 'eye_ball.png', ball_M), blank))
            lid = eye if eye in ('neutral', 'closed_blink') else ('neutral' if eye != 'closed_blink' else eye)
            put(pr(hp + f'eyelids/eyelid_{lid}.png', head_M))
            put(pr(hp + f'eyebrows/brow_{pose.get("brow", "neutral") if pose.get("brow") in ("neutral", "scared") else "neutral"}.png', head_M))
        mouth = pose.get('mouth')                 # None -> hidden (resting lip on head)
        if mouth: put(pr(hp + f'lips_overlay/mouth_{mouth}.png', head_M))
        if v == 'front': put(pr(f'{v}/accessories/glasses.png', head_M))
        # arms
        if v == 'front':
            for i, sd in enumerate('LR'):
                a = pose.get('arm_' + sd, (0, 0, 'relaxed'))      # (upper deg, fore deg, hand)
                sh = self.pv['shoulder_' + sd]; el = self.pv['elbow_' + sd]
                Mu = base @ T(0, dy_sh) @ R(a[0], *sh)
                Mf = Mu @ R(a[1], *el)
                put(pr(f'{v}/arms/arm_front_upper_{sd}.png', Mu))
                put(pr(f'{v}/arms/arm_front_fore_{sd}.png', Mf))
                put(pr(f'{v}/arms/hand_{a[2]}_{sd}.png', Mf))
        else:
            put(pr('side/arms/arm_front_side.png', base @ T(0, dy_sh) @ R(pose.get('arm_swing', 0), 520, 700)))
        return canvas, bbox

# ----------------------------------------------------------------------------- lighting (SKILL 2.3, Z=95)
def hex2rgb(h): return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255.0

def screen_blend(rgb, col, k):
    return 1 - (1 - rgb) * (1 - col[None, None, :] * k[..., None])

def light_character(canvas, bbox, light, mood):
    """4-pass weighted directional lighting on the per-character canvas (in place). canvas float32 premult RGBA (0-255)."""
    x0, y0, x1, y1 = [int(v) for v in bbox]
    if x1 <= x0 or y1 <= y0: return canvas
    x0 = max(0, x0 - 12); y0 = max(0, y0 - 12); x1 = min(W, x1 + 12); y1 = min(H, y1 + 12)
    roi = canvas[y0:y1, x0:x1]
    a = np.clip(roi[..., 3] / 255.0, 0, 1)
    rgb = roi[..., :3] / 255.0 / np.maximum(a[..., None], 1e-3)
    rgb = np.clip(rgb, 0, 1)
    h, w = a.shape
    cx, cy = (bbox[0] + bbox[2]) / 2, (bbox[1] + bbox[3]) / 2
    bw = max(1.0, bbox[2] - bbox[0])
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    # ---- Pass A: weighted ambient multiply (single pass); lit edge gets 0.5x darkness
    lights = light['sources']
    prim = None; ang0 = 270.0
    for L in lights:
        if L['mode'] == 'point':
            ang = math.degrees(math.atan2(L['origin_xy'][1] * H - cy, L['origin_xy'][0] * W - cx))
        else: ang = L['angle_deg']
        L['_ang'] = ang
        if prim is None or L['intensity'] > prim['intensity']: prim = L
    ux, uy = math.cos(math.radians(prim['_ang'])), math.sin(math.radians(prim['_ang']))
    proj = (xx - cx) * ux + (yy - cy) * uy
    ap = proj[a > 0.1] if (a > 0.1).any() else proj.ravel()
    pmax, pmin = float(ap.max()), float(ap.min()); ext = max(pmax - pmin, 1.0)
    lit = np.clip(1.0 - (pmax - proj) / (prim['falloff_width'] * bw), 0, 1)
    tint = hex2rgb(light['multiply_hex'])
    amb = light['multiply_opacity'] * (1.0 - 0.5 * lit)
    rgb = rgb * (1 - amb[..., None] + amb[..., None] * tint[None, None, :])
    # ---- Pass B: key light (lit side) + opposite core shadow
    for L in lights:
        ang = L['_ang']; lx_, ly_ = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        pj = (xx - cx) * lx_ + (yy - cy) * ly_
        pm = float(pj[a > 0.1].max()) if (a > 0.1).any() else float(pj.max())
        lw = np.clip(1.0 - (pm - pj) / (L['falloff_width'] * bw), 0, 1)
        rgb = screen_blend(rgb, hex2rgb(L['color_hex']), lw * L['intensity'])
    dist = pmax - proj
    core = np.clip((dist - 0.6 * ext) / (0.4 * ext), 0, 1)
    ck = light['core_shadow_opacity']
    rgb = rgb * (1 - ck * core[..., None]) + rgb * hex2rgb(light['core_shadow_hex'])[None, None, :] * (ck * core[..., None])
    # ---- Pass C: inner rim (light side only) / Pass D: circular light wrap (cv2.erode)
    a8 = (a * 255).astype(np.uint8)
    for L in lights:
        ang = L['_ang']; lx_, ly_ = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        dx, dy = -lx_ * L['rim_px'], -ly_ * L['rim_px']
        sh = cv2.warpAffine(a8, np.float32([[1, 0, dx], [0, 1, dy]]), (w, h), flags=cv2.INTER_LINEAR)
        rim = np.clip(a8.astype(np.int16) - sh.astype(np.int16), 0, 255).astype(np.float32) / 255
        rim = cv2.GaussianBlur(rim, (0, 0), 1.8) * a
        rgb = screen_blend(rgb, hex2rgb(L['color_hex']), rim * L['rim_opacity'])
        k = 2 * L['wrap_px'] + 1
        er = cv2.erode(a8, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
        band = np.clip(a8.astype(np.int16) - er.astype(np.int16), 0, 255).astype(np.float32) / 255
        band = cv2.GaussianBlur(band, (0, 0), 4.0) * a
        pj = (xx - cx) * lx_ + (yy - cy) * ly_
        band = band * (pj >= 0)
        rgb = screen_blend(rgb, hex2rgb(L['color_hex']), band * L['wrap_opacity'])
    if light.get('night_clamp'): rgb = np.minimum(rgb, 215 / 255.0)
    out = np.clip(rgb, 0, 1) * a[..., None] * 255.0
    roi[..., :3] = out
    return canvas

# ----------------------------------------------------------------------------- framing presets (head-height fraction)
HEAD_PX = 520.0        # head height in body-canvas logical px (chin y=540, hair top ~20)
PRESETS = {            # head fraction of frame height, chin y fraction
    'MCU': (0.34, 0.60), 'CU': (0.50, 0.74), 'ECU': (0.76, 0.90),
}
def framing(preset, cx_frac, hs, scale_mul=1.0, wide_feet=0.80):
    if preset == 'WIDE':
        s = 0.30 * hs / 0.9
        feet = wide_feet * H
        return s, (cx_frac * W, feet - (1980 - CHIN_Y) * s)
    hf, cy = PRESETS[preset]
    s = hf * H / HEAD_PX * (hs / 0.9) * scale_mul
    return s, (cx_frac * W, cy * H)
