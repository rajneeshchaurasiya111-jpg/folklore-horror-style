#!/usr/bin/env python3
"""Demo: "Teen Dastak" (24.4 s, 1920x1080, 30 fps) — placeholder characters, real voiceover.

  python3 scripts/demo_teen_dastak.py --stills 20,70,100,   # PNG stills to out/stills/
  python3 scripts/demo_teen_dastak.py --start 0 --end 366 --out out/part_00.mp4   # one shard (GitHub Actions matrix)
  python3 scripts/demo_teen_dastak.py --all --procs 2 --out out/video_silent.mp4  # local, all frames
Shot list (human readable): shots/teen_dastak_shotlist.md
"""
import argparse, json, math, os, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from synctoon_lite import *   # noqa

BG_DIR = os.path.join(ROOT, 'core', 'images', 'backgrounds')
FONT = os.path.join(ROOT, 'assets', 'fonts', 'NotoSansDevanagari-Bold.ttf')
TOTAL_S = 24.4
NFRAMES = int(round(TOTAL_S * FPS))
LIP = json.load(open(os.path.join(ROOT, 'build', 'lipsync.json')))['visemes']

# ----------------------------------------------------------------------------- light moods (SKILL 2.2)
def light(kind):
    base = dict(core_shadow_hex='#2A1C14', core_shadow_opacity=0.15, night_clamp=False)
    if kind == 'dusk':
        return dict(base, multiply_hex='#3C2218', multiply_opacity=0.32, sources=[
            dict(id='sun', mode='directional', angle_deg=225, color_hex='#E6A96C', intensity=0.34, falloff_width=0.45, rim_px=3.0, rim_opacity=0.8, wrap_px=6, wrap_opacity=0.16)])
    nb = dict(core_shadow_hex='#050812', core_shadow_opacity=0.24, night_clamp=True, multiply_hex='#0D1930', multiply_opacity=0.56)
    moon = dict(id='moon', mode='directional', angle_deg=215, color_hex='#5B7399', intensity=0.26, falloff_width=0.45, rim_px=3.0, rim_opacity=0.7, wrap_px=5, wrap_opacity=0.14)
    diya = lambda ox, oy: dict(id='diya', mode='point', origin_xy=[ox, oy], color_hex='#FF9D33', intensity=0.42, falloff_width=0.48, rim_px=3.5, rim_opacity=0.8, wrap_px=6, wrap_opacity=0.16)
    if kind == 'night_room': return dict(nb, sources=[moon, diya(0.45, 0.52)])
    if kind == 'night_door':
        crack = dict(id='crack', mode='directional', angle_deg=350, color_hex='#8FB0F0', intensity=0.30, falloff_width=0.45, rim_px=3.5, rim_opacity=0.8, wrap_px=5, wrap_opacity=0.14)
        return dict(nb, sources=[crack, diya(0.10, 0.85)])
    raise KeyError(kind)

# ----------------------------------------------------------------------------- helpers
def lerp(a, b, t): return a + (b - a) * t
def ease(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
def ramp(t, a, b): return ease((t - a) / (b - a))

def blink_state(who, t):
    """returns 'neutral' / 'half_suspicious' / 'closed_blink' following 1h-3c-1h at 30 fps, every 3.2-4.8 s."""
    rnd = np.random.RandomState(abs(hash(who)) % 1000 if False else (7 if who == 'dadi' else 19))
    tt, f = 0.9, int(round(t * FPS))
    while tt < TOTAL_S + 2:
        s = int(round(tt * FPS))
        if s <= f < s + 5: return 'half_suspicious' if f in (s, s + 4) else 'closed_blink'
        tt += rnd.uniform(3.2, 4.8)
    return 'neutral'

def blend_lerp(a, b, t): return tuple(lerp(x, y, t) for x, y in zip(a, b))

# gestures ---------------------------------------------------------------------
RAISE_R = (-22, 160)      # viewer-right arm: upper (out), forearm (finger up)
def dadi_gesture(tl, mode):
    if mode == 'point_up':                  # S2a: finger rises at 0.6-1.2 s
        k = ramp(tl, 0.6, 1.2)
        return {'arm_R': (lerp(0, RAISE_R[0], k), lerp(0, RAISE_R[1], k), 'point' if k > 0.35 else 'relaxed')}
    if mode == 'point_down':                # S2b: finger lowers at 0.2-0.8 s
        k = 1 - ramp(tl, 0.2, 0.8)
        return {'arm_R': (lerp(0, RAISE_R[0], k), lerp(0, RAISE_R[1], k), 'point' if k > 0.35 else 'relaxed')}
    return {}

def kishan_fists(tl, k0=0.0, k1=0.5):
    k = ramp(tl, k0, k1)
    return {'arm_L': (lerp(0, 10, k), lerp(0, -128, k), 'fist'), 'arm_R': (lerp(0, -10, k), lerp(0, 128, k), 'fist')}

# ----------------------------------------------------------------------------- shot list
# t0/t1 seconds, mood, bg, bg blur (DoF), cam zoom z0->z1 about focus f (frame fractions), chars (back-to-front by z)
SHOTS = [   # v2: cadence from full reference (214 cuts/677 s: avg 3.15 s, median 2.83 s, p10 1.5, p90 5.2); push-in ~1.9 %/s (ref median)
 dict(id='S1_OTS_dadi', t0=0.00, t1=2.75, bg='bg_aangan_dusk', blur=5, mood='dusk', cam=(1.04, 1.085, (0.62, 0.45)), chars=[
      dict(who='dadi', view='front', preset='MCU', x=0.64, speaker=True, z=1, brow='neutral', gaze=(-4, 0), tilt=-1.5),
      dict(who='kishan', view='back', preset='MCU', x=0.13, mul=1.15, z=2, blur=7, dim=0.78)]),
 dict(id='S2a_CU_dadi', t0=2.75, t1=5.95, bg='bg_aangan_dusk', blur=16, mood='dusk', cam=(1.03, 1.09, (0.5, 0.45)), chars=[
      dict(who='dadi', view='front', preset='CU', x=0.50, speaker=True, z=1, brow='angry', tilt=1.5, gesture=('point_up',))]),
 dict(id='S2b_OTS_dadi_mirror', t0=5.95, t1=9.05, bg='bg_aangan_dusk', blur=5, mood='dusk', cam=(1.04, 1.10, (0.36, 0.45)), chars=[
      dict(who='dadi', view='front', preset='MCU', x=0.34, speaker=True, z=1, brow='angry', tilt=2.0, gesture=('point_down',), gaze=(5, 0)),
      dict(who='kishan', view='back', preset='MCU', x=0.87, mul=1.15, z=2, blur=7, dim=0.78, flip=True)]),
 dict(id='S4a_WIDE_night', t0=9.05, t1=10.95, bg='bg_room_night', blur=1.5, mood='night_room', cam=(1.03, 1.08, (0.55, 0.5)), chars=[
      dict(who='kishan', view='front', preset='WIDE', x=0.30, speaker=True, z=1, brow='worried', gaze=(8, 0), tilt=-2.0, ground=True)]),
 dict(id='S4b_INSERT_door_knocks', t0=10.95, t1=12.95, bg='bg_door_close', blur=1.0, mood='night_door', cam=(1.05, 1.12, (0.4, 0.5)), shake=[11.62, 11.98, 12.34], chars=[]),
 dict(id='S5_MCU_kishan', t0=12.95, t1=16.40, bg='bg_room_night', blur=15, mood='night_room', cam=(1.03, 1.10, (0.45, 0.45)), chars=[
      dict(who='kishan', view='front', preset='MCU', x=0.40, speaker=True, z=1, brow='worried', gaze=(8, 1), tilt=-2.5, gesture=('fists',))]),
 dict(id='S6b_POV_crack', t0=16.40, t1=18.35, bg='POV', blur=0, mood='night_door', cam=(1.03, 1.10, (0.5, 0.5)), chars=[]),
 dict(id='S8_ECU_kishan_terror', t0=18.35, t1=23.30, bg='bg_room_night', blur=18, mood='night_door', cam=(1.03, 1.125, (0.5, 0.5)), shake=[23.0], flash=[23.0], chars=[
      dict(who='kishan', view='front', preset='ECU', x=0.50, speaker=True, z=1, brow='scared', gaze=(0, 2), tilt=0.0, fear=(0.0, 1.0, 20.2, 20.9), eye_fixed='wide_shock')]),
 dict(id='S9_black', t0=23.30, t1=24.40, bg='bg_door_close', blur=18, mood='night_door', cam=(1.13, 1.13, (0.5, 0.5)), black=True, chars=[]),
]

CAPS = [  # (start, end, text)  * = highlight keyword (peela)
 (0.00, 2.70, 'गाँव में दादी हमेशा एक *नियम* बताती थी…'),
 (3.15, 7.15, '“रात दो बजे अगर पिछवाड़े के दरवाज़े पर *तीन बार* दस्तक हो,'),
 (7.35, 8.65, 'तो कभी *मत खोलना*।”'),
 (9.10, 10.90, 'कल रात ठीक *दो बजे*…'),
 (11.10, 12.60, 'वही तीन *दस्तक* हुई।'),
 (13.05, 14.55, 'मैंने दरवाज़ा *नहीं खोला*।'),
 (14.82, 17.95, 'बस चुपचाप दरवाज़े की *दरार* से बाहर झाँका…'),
 (18.40, 19.85, 'बाहर *कोई नहीं* था…'),
 (20.20, 23.00, 'क्योंकि दस्तक दरवाज़े के *अंदर से* आ रही थी।'),
]

def split_caps(caps, max_chars=15):
    """split long caption lines into short chunks (ref caption width median 0.22 / p90 0.29 of frame) timed by character count."""
    out = []
    for a, b, text in caps:
        words, hl, toks = text.split(' '), False, []
        for w in words:                       # per-word highlight flag (start state or contains '*')
            toks.append((w.replace('*', ''), hl or '*' in w)); hl = hl ^ (w.count('*') % 2 == 1)
        chunks, cur, curlen = [], [], 0
        for w, h in toks:
            L = len(w.replace('*', ''))
            if cur and curlen + 1 + L > max_chars: chunks.append(cur); cur, curlen = [], 0
            cur.append((w, h)); curlen += L + (1 if curlen else 0)
        if cur: chunks.append(cur)
        tot = sum(sum(len(w.replace('*', '')) + 1 for w, _ in c) for c in chunks); t = a
        for c in chunks:
            n = sum(len(w.replace('*', '')) + 1 for w, _ in c); d = (b - a) * n / tot
            txt = ' '.join(('*' + w + '*') if h else w for w, h in c)
            out.append((t, t + d, txt)); t += d
    return out
CAPS = split_caps(CAPS)

# ----------------------------------------------------------------------------- cached resources
_cache = {}
def chars():
    if 'chars' not in _cache: _cache['chars'] = {k: Character(k) for k in ('kishan', 'dadi')}
    return _cache['chars']

def bg_image(name, blur):
    k = ('bg', name, blur)
    if k not in _cache:
        im = np.asarray(Image.open(os.path.join(BG_DIR, name + '.png')).convert('RGB')).astype(np.float32)
        if blur > 0: im = cv2.GaussianBlur(im, (0, 0), blur)
        _cache[k] = im
    return _cache[k]

def pov_frame(tl):
    if 'pov' not in _cache:
        yard = np.asarray(Image.open(os.path.join(BG_DIR, 'yard_full.png')).convert('RGB')).astype(np.float32)
        m = np.zeros((H, W), np.uint8)
        cv2.fillPoly(m, [np.array([[905, 0], [987, 0], [1003, 540], [987, 1080], [905, 1080], [889, 540]])], 255)
        m = cv2.GaussianBlur(m, (0, 0), 6).astype(np.float32) / 255
        _cache['pov'] = (yard, m)
    yard, m = _cache['pov']
    dx = -90 + 70 * (tl / 1.95)                       # slow parallax drift behind the slit
    sh = cv2.warpAffine(yard, np.float32([[1.12, 0, dx - 60], [0, 1.12, -30]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    black = np.array([2, 3, 6], np.float32)
    sh = sh * 1.7
    return sh * m[..., None] + black[None, None, :] * (1 - m[..., None])

def vignette(strength, feather):
    k = ('vig', strength, feather)
    if k not in _cache:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / 1.414
        t = np.clip((r - (1 - feather)) / feather, 0, 1); t = t * t * (3 - 2 * t)
        _cache[k] = (1 - strength * t)[..., None].astype(np.float32)
    return _cache[k]

def caption_layer(idx):
    k = ('cap', idx)
    if k not in _cache:
        text = CAPS[idx][2]
        font = ImageFont.truetype(FONT, 66, layout_engine=ImageFont.Layout.RAQM)
        toks, hl = [], False
        buf = ''
        for ch in text:
            if ch == '*':
                if buf: toks.append((buf, hl)); buf = ''
                hl = not hl
            else: buf += ch
        if buf: toks.append((buf, hl))
        tmp = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
        wtot = sum(tmp.textlength(t, font=font) for t, _ in toks)
        pad = 40
        lay = Image.new('RGBA', (int(wtot) + pad * 2, 130), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay); x = pad
        for t, h in toks:
            d.text((x, 20), t, font=font, fill=(245, 197, 66, 255) if h else (245, 242, 235, 255), stroke_width=6, stroke_fill=(12, 10, 10, 255))
            x += tmp.textlength(t, font=font)
        sh = 0.20     # italic shear
        lay = lay.transform(lay.size, Image.AFFINE, (1, sh, -sh * 70, 0, 1, 0), resample=Image.BICUBIC)
        a = np.asarray(lay).astype(np.float32)
        a[..., :3] *= a[..., 3:4] / 255.0
        _cache[k] = a
    return _cache[k]

# ----------------------------------------------------------------------------- pose building
def pose_for(sh, cfg, t, tl, f):
    who, view = cfg['who'], cfg['view']
    pose = {}
    ph = 0.0 if who == 'dadi' else 1.3
    pose['breath'] = 1.0 + 0.012 * (0.5 - 0.5 * math.cos(2 * math.pi * (t + ph) / 3.2))
    pose['head_bob'] = 2.5 * math.sin(2 * math.pi * (t - 0.3 + ph) / 3.2)
    tilt = cfg.get('tilt', 0.0) + 1.2 * math.sin(0.9 * t + ph)
    # nods on speech energy
    if cfg.get('speaker') and f < len(LIP) and LIP[f]: tilt += 0.9 * math.sin(f * 0.8)
    pose['head_tilt'] = max(-7, min(7, tilt))
    g = cfg.get('gaze', (0, 0)); pose['pupil'] = (g[0], g[1])
    eye = cfg.get('eye_fixed') or 'neutral'
    b = blink_state(who, t)
    pose['eye'] = b if (b != 'neutral' and eye in ('neutral',)) else eye
    if view == 'side' and pose['eye'] not in ('neutral', 'closed_blink'): pose['eye'] = 'neutral'
    pose['brow'] = cfg.get('brow', 'neutral')
    if 'fear' in cfg:
        a, bb, ta, tb = cfg['fear']; pose['fear'] = lerp(a, bb, ramp(t, ta, tb))
    if cfg.get('speaker') and f < len(LIP) and LIP[f]:
        pose['mouth'] = {'open': 'open', 'half': 'half', 'o': 'o'}[LIP[f]]
    gs = cfg.get('gesture')
    if gs:
        if gs[0] in ('point_up', 'point_down'): pose.update(dadi_gesture(tl, gs[0]))
        elif gs[0] == 'fists': pose.update(kishan_fists(tl, 0.1, 0.7))
    return pose

# ----------------------------------------------------------------------------- frame
def shot_at(t):
    for s in SHOTS:
        if s['t0'] <= t < s['t1']: return s
    return SHOTS[-1]

def render_frame(f):
    t = f / FPS
    sh = shot_at(t); tl = t - sh['t0']; dur = sh['t1'] - sh['t0']
    lt = light(sh['mood'])
    if sh['bg'] == 'POV': frame = pov_frame(tl).copy()
    else: frame = bg_image(sh['bg'], sh['blur']).copy()
    C = chars()
    for cfg in sorted(sh['chars'], key=lambda c: c['z']):
        ch = C[cfg['who']]
        s, ref = framing(cfg['preset'], cfg['x'], ch.hs, cfg.get('mul', 1.0))
        pose = pose_for(sh, cfg, t, tl, f)
        if cfg['preset'] == 'WIDE' and cfg.get('ground'):   # Z=40 ground shadow (WIDE only), shifted away from key light
            fx, fy = ref[0], ref[1] + (1980 - CHIN_Y) * s
            m = np.zeros((H, W), np.float32)
            cv2.ellipse(m, (int(fx + 38), int(fy)), (int(200 * s * 1.15 * 3.2), int(200 * s * 0.22 * 3.2)), 0, 0, 360, 1.0, -1)
            m = cv2.GaussianBlur(m, (0, 0), 12) * 0.62
            frame *= (1 - m[..., None])
        canvas, bbox = ch.draw(s, ref, flip=cfg.get('flip', False), view=cfg['view'], pose=pose)
        light_character(canvas, bbox, lt, sh['mood'])
        x0, y0, x1, y1 = max(0, bbox[0] - 24), max(0, bbox[1] - 24), min(W, bbox[2] + 24), min(H, bbox[3] + 24)
        if x1 <= x0 or y1 <= y0: continue
        roi = canvas[y0:y1, x0:x1]
        if cfg.get('blur'):
            roi = cv2.GaussianBlur(roi, (0, 0), cfg['blur'])
            roi[..., :3] *= cfg.get('dim', 1.0)
        fr = frame[y0:y1, x0:x1]
        frame[y0:y1, x0:x1] = roi[..., :3] + fr * (1 - roi[..., 3:4] / 255.0)
    # ---- camera: push-in (ease-out) + shake with >=1.03 overscan
    z0, z1, foc = sh['cam']
    z = lerp(z0, z1, 1 - (1 - min(1.0, tl / dur)) ** 2)
    fx, fy = foc[0] * W, foc[1] * H
    sx = sy = 0.0
    for hit in sh.get('shake', []):
        dt = t - hit
        if 0 <= dt < 0.8:
            amp = 7.0 * math.exp(-dt / 0.22)
            sx += amp * math.sin(2 * math.pi * 15 * dt); sy += amp * 0.6 * math.cos(2 * math.pi * 15 * dt)
    M = np.array([[z, 0, fx - z * fx + sx], [0, z, fy - z * fy + sy]], np.float32)
    frame = cv2.warpAffine(frame, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    # ---- post: vignette, dust, grain
    night = sh['mood'] != 'dusk'
    frame *= vignette(0.62 if night else 0.42, 0.35)
    dust = np.zeros((H, W), np.float32)
    for i in range(70):
        rs = np.random.RandomState(i * 31 + 5)
        x = (rs.uniform(0, W) + rs.uniform(-14, 14) * t) % W
        y = (rs.uniform(0, H) + rs.uniform(-9, 9) * t + 14 * math.sin(t * rs.uniform(.4, 1.2) + i)) % H
        cv2.circle(dust, (int(x), int(y)), int(rs.choice([1, 1, 2, 2, 3])), float(rs.uniform(0.22, 0.5)), -1, cv2.LINE_AA)
    frame += dust[..., None] * np.array([235, 228, 214], np.float32)[None, None, :] * 0.55
    n = np.random.RandomState(f).randn(H // 2, W // 2).astype(np.float32) * 3.4
    frame += cv2.resize(n, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
    for hit in sh.get('flash', []):
        if int(round(hit * FPS)) == f: frame = frame * 0.65 + np.array([232, 226, 216], np.float32) * 0.35
    # ---- captions (Z=130)
    for i, (a, b, _) in enumerate(CAPS):
        if a <= t < b and not sh.get('black'):
            lay = caption_layer(i); fade = min(1.0, (t - a) / 0.12, (b - t) / 0.12)
            h, w = lay.shape[:2]; x, y = (W - w) // 2, int(0.885 * H) - h // 2
            roi = lay * fade
            fr = frame[y:y + h, x:x + w]
            frame[y:y + h, x:x + w] = roi[..., :3] + fr * (1 - roi[..., 3:4] / 255.0)
    # ---- fades
    if t < 0.25: frame *= t / 0.25
    if sh.get('black'): frame *= max(0.0, 1 - (t - sh['t0']) / 0.7)
    return np.clip(frame, 0, 255).astype(np.uint8)

# ----------------------------------------------------------------------------- CLI
def write_range(start, end, out):
    cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-g', '30', '-r', str(FPS), out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(start, end):
        p.stdin.write(render_frame(f).tobytes())
        if (f - start) % 30 == 0: print('frame', f, flush=True)
    p.stdin.close(); p.wait()

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--stills'); ap.add_argument('--start', type=int); ap.add_argument('--end', type=int)
    ap.add_argument('--out'); ap.add_argument('--all', action='store_true'); ap.add_argument('--procs', type=int, default=2)
    a = ap.parse_args()
    if a.stills:
        os.makedirs(os.path.join(ROOT, 'out', 'stills'), exist_ok=True)
        for f in [int(v) for v in a.stills.split(',') if v.strip()]:
            Image.fromarray(render_frame(f)).save(os.path.join(ROOT, 'out', 'stills', f'f{f:04d}.png')); print('still', f)
    elif a.all:
        n = a.procs; step = math.ceil(NFRAMES / n); parts = []
        procs = []
        for i in range(n):
            s, e = i * step, min(NFRAMES, (i + 1) * step); o = a.out.replace('.mp4', f'_p{i}.mp4'); parts.append(o)
            procs.append(subprocess.Popen([sys.executable, __file__, '--start', str(s), '--end', str(e), '--out', o]))
        for p in procs: p.wait()
        lst = a.out.replace('.mp4', '_list.txt'); open(lst, 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', a.out], check=True)
    else:
        write_range(a.start, a.end, a.out)
