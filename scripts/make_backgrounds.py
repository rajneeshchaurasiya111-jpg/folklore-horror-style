#!/usr/bin/env python3
"""Placeholder backgrounds (code-drawn). Output: core/images/backgrounds/*.png  (1920x1080)
Baad mein AI-generated backgrounds isi naam se replace ho sakte hain.
"""
import os, random, subprocess
import numpy as np
from PIL import Image, ImageFilter

W, H = 1920, 1080
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'core', 'images', 'backgrounds')
os.makedirs(OUT, exist_ok=True)
rnd = random.Random(7)

def svg_png(body, defs=''):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>{defs}</defs>{body}</svg>'
    p = subprocess.run(['rsvg-convert', '-w', str(W), '-h', str(H), '-'], input=s.encode(), capture_output=True, check=True)
    import io
    return Image.open(io.BytesIO(p.stdout)).convert('RGB')

def texture(img, amt=0.10, scale=3, seed=1):
    """plaster / grain texture (8-12 %)."""
    r = np.random.RandomState(seed)
    n = r.randn(H // scale + 1, W // scale + 1).astype(np.float32)
    n = np.array(Image.fromarray(((n - n.min()) / (n.max() - n.min()) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255 - 0.5
    a = np.asarray(img).astype(np.float32)
    a = a * (1 + n[..., None] * amt * 2)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def planks(x0, x1, y0, y1, n, base, gap='#0b0806', seed=2, vary=0.10):
    r = random.Random(seed); out = ''; w = (x1 - x0) / n
    for i in range(n):
        k = 1 + r.uniform(-vary, vary)
        c = '#%02x%02x%02x' % tuple(int(max(0, min(255, v * k))) for v in bytes.fromhex(base[1:]))
        out += f'<rect x="{x0+i*w:.1f}" y="{y0}" width="{w-4:.1f}" height="{y1-y0}" fill="{c}"/>'
        out += f'<rect x="{x0+i*w+w-4:.1f}" y="{y0}" width="4" height="{y1-y0}" fill="{gap}"/>'
        for _ in range(7):
            gx = x0 + i * w + r.uniform(4, w - 8)
            out += f'<line x1="{gx:.1f}" y1="{y0}" x2="{gx+r.uniform(-6,6):.1f}" y2="{y1}" stroke="#000" stroke-opacity="{r.uniform(.05,.16):.2f}" stroke-width="{r.uniform(1,3):.1f}"/>'
    return out

# ----------------------------------------------------------------------- BG1 aangan dusk
def bg_aangan():
    d = '''<linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a3350"/><stop offset="1" stop-color="#d98a4a"/></linearGradient>
    <linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9a7656"/><stop offset="1" stop-color="#b48d66"/></linearGradient>
    <linearGradient id="gr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a6644"/><stop offset="1" stop-color="#6b4c31"/></linearGradient>
    <radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffb04a" stop-opacity=".8"/><stop offset="1" stop-color="#ffb04a" stop-opacity="0"/></radialGradient>'''
    b = f'<rect width="{W}" height="{H}" fill="url(#sk)"/>'
    b += '<path d="M0,120 L0,0 L1920,0 L1920,110 Q1500,150 1000,128 Q500,108 0,120 Z" fill="#3a281e"/>'       # roof eave
    for i in range(0, 1920, 46): b += f'<rect x="{i}" y="96" width="30" height="38" rx="6" fill="#4b3326" opacity=".8"/>'
    b += '<rect x="0" y="120" width="1920" height="660" fill="url(#wall)"/>'
    b += '<rect x="130" y="190" width="330" height="590" fill="#1a1210"/><rect x="118" y="178" width="354" height="26" fill="#5a3d28"/>'
    b += '<rect x="118" y="178" width="26" height="602" fill="#5a3d28"/><rect x="446" y="178" width="26" height="602" fill="#5a3d28"/>'
    b += '<path d="M130,780 L460,780 L460,700 Q300,660 130,700 Z" fill="#241a14" opacity=".8"/>'
    b += '<path d="M1420,300 Q1480,262 1540,300 L1540,420 L1420,420 Z" fill="#2a1a12" stroke="#6b4a30" stroke-width="10"/>'   # taak
    b += '<circle cx="1480" cy="390" r="130" fill="url(#glow)"/>'
    b += '<path d="M1458,408 Q1480,430 1502,408 Z" fill="#8c5a1c"/><path d="M1480,372 Q1490,388 1486,402 Q1480,408 1474,402 Q1470,388 1480,372 Z" fill="#ffb04a"/>'
    b += '<rect x="0" y="780" width="1920" height="300" fill="url(#gr)"/>'
    for _ in range(40): b += f'<ellipse cx="{rnd.uniform(0,1920):.0f}" cy="{rnd.uniform(800,1070):.0f}" rx="{rnd.uniform(30,110):.0f}" ry="{rnd.uniform(4,12):.0f}" fill="#4a3322" opacity=".18"/>'
    b += '<path d="M1580,800 L1900,800 L1880,700 L1600,700 Z" fill="#a07a56" stroke="#5a3d28" stroke-width="5"/>'               # tulsi chabutra
    b += '<path d="M1740,700 C1700,640 1690,600 1720,560 M1740,700 C1780,640 1800,610 1770,570 M1740,700 L1742,560" stroke="#3d6a3a" stroke-width="12" fill="none"/>'
    img = svg_png(b, d)
    img = texture(img, 0.10, 3, 11)
    img.save(os.path.join(OUT, 'bg_aangan_dusk.png'))

# ----------------------------------------------------------------------- BG2 night room
def bg_room_night():
    d = '''<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#101a2c"/><stop offset="1" stop-color="#17233a"/></linearGradient>
    <linearGradient id="beam" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7a9ad8" stop-opacity=".35"/><stop offset="1" stop-color="#7a9ad8" stop-opacity="0"/></linearGradient>
    <radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ff9d33" stop-opacity=".7"/><stop offset="1" stop-color="#ff9d33" stop-opacity="0"/></radialGradient>'''
    b = f'<rect width="{W}" height="{H}" fill="url(#wall)"/>'
    b += '<rect x="0" y="800" width="1920" height="280" fill="#090d16"/><rect x="0" y="796" width="1920" height="8" fill="#050810"/>'
    b += '<rect x="210" y="180" width="330" height="360" fill="#6b8bc4" stroke="#1c2840" stroke-width="16"/><rect x="368" y="180" width="14" height="360" fill="#1c2840"/><rect x="210" y="352" width="330" height="14" fill="#1c2840"/>'
    b += '<circle cx="420" cy="270" r="46" fill="#dfe8ff" opacity=".85"/>'
    b += '<polygon points="210,540 540,540 820,1010 120,1010" fill="url(#beam)"/>'
    # door (right)
    b += '<rect x="1240" y="150" width="520" height="660" fill="#0a0604"/>' + planks(1252, 1748, 160, 800, 6, '#3d2517', seed=3)
    b += '<rect x="1252" y="330" width="496" height="34" fill="#2a190f"/><rect x="1252" y="600" width="496" height="34" fill="#2a190f"/>'
    b += '<rect x="1304" y="470" width="150" height="22" rx="8" fill="#2c2c32" stroke="#101014" stroke-width="3"/><circle cx="1470" cy="482" r="16" fill="#2c2c32"/>'
    b += '<rect x="1240" y="796" width="520" height="12" fill="#8fb0f0" opacity=".55"/><ellipse cx="1500" cy="850" rx="300" ry="36" fill="#8fb0f0" opacity=".16"/>'
    # diya ledge
    b += '<rect x="780" y="600" width="170" height="18" fill="#2a1d14"/><circle cx="865" cy="560" r="150" fill="url(#glow)"/>'
    b += '<path d="M835,596 Q865,622 895,596 Z" fill="#8c5a1c"/><path d="M865,552 Q876,572 872,590 Q865,598 858,590 Q854,572 865,552 Z" fill="#ffb04a"/>'
    img = svg_png(b, d)
    img = texture(img, 0.10, 3, 12)
    img.save(os.path.join(OUT, 'bg_room_night.png'))

# ----------------------------------------------------------------------- BG3 door close-up
def bg_door_close():
    d = '''<radialGradient id="lg" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#8fb0f0" stop-opacity=".5"/><stop offset="1" stop-color="#8fb0f0" stop-opacity="0"/></radialGradient>'''
    b = f'<rect width="{W}" height="{H}" fill="#0a0604"/>' + planks(0, 1920, 0, 1080, 5, '#43291a', seed=5, vary=0.12)
    b += '<rect x="0" y="240" width="1920" height="70" fill="#2a190f"/><rect x="0" y="760" width="1920" height="70" fill="#2a190f"/>'
    for x in range(60, 1900, 150):
        for y in (275, 795): b += f'<circle cx="{x}" cy="{y}" r="9" fill="#1a1412" stroke="#000" stroke-width="2"/>'
    b += '<rect x="1470" y="480" width="330" height="40" rx="14" fill="#2c2c32" stroke="#101014" stroke-width="4"/><circle cx="1800" cy="500" r="30" fill="#2c2c32" stroke="#101014" stroke-width="4"/>'
    # the crack of cold light between planks (x = 768..784 -> second gap), slightly wider at middle
    b += '<ellipse cx="777" cy="540" rx="120" ry="620" fill="url(#lg)"/>'
    b += '<path d="M774,0 L782,0 L790,540 L782,1080 L774,1080 L768,540 Z" fill="#c8dcff"/>'
    img = svg_png(b, d)
    img = texture(img, 0.12, 2, 13)
    img.save(os.path.join(OUT, 'bg_door_close.png'))

# ----------------------------------------------------------------------- BG4 POV through the crack
def bg_pov_crack():
    d = '''<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1426"/><stop offset="1" stop-color="#34466e"/></linearGradient>
    <radialGradient id="moon" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#cfe0ff" stop-opacity=".9"/><stop offset="1" stop-color="#cfe0ff" stop-opacity="0"/></radialGradient>'''
    b = f'<rect width="{W}" height="{H}" fill="url(#sky)"/><circle cx="1180" cy="230" r="180" fill="url(#moon)"/><circle cx="1180" cy="230" r="46" fill="#eaf1ff"/>'
    b += f'<rect x="0" y="720" width="{W}" height="360" fill="#0b0f19"/><rect x="0" y="716" width="{W}" height="10" fill="#1d2740"/>'
    b += '<path d="M200,720 L200,500 Q180,420 260,380 Q300,300 380,330 Q470,300 500,400 Q560,450 500,520 L420,540 L420,720 Z" fill="#060a12"/>'    # neem tree
    b += '<rect x="1500" y="600" width="300" height="120" fill="#10172a"/><path d="M1500,600 L1650,540 L1800,600 Z" fill="#0a0f1c"/>'                # shed
    b += '<ellipse cx="960" cy="760" rx="900" ry="60" fill="#8fb0f0" opacity=".06"/>'
    img = svg_png(b, d)
    img = texture(img, 0.06, 3, 14)
    # the slit: black everywhere except a vertical sliver with soft edges
    m = Image.new('L', (W, H), 0)
    from PIL import ImageDraw
    dr = ImageDraw.Draw(m); dr.polygon([(905, 0), (987, 0), (1003, 540), (987, 1080), (905, 1080), (889, 540)], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(6))
    black = Image.new('RGB', (W, H), (2, 3, 6))
    Image.composite(img, black, m).save(os.path.join(OUT, 'bg_pov_crack.png'))
    img.save(os.path.join(OUT, 'yard_full.png'))   # (full yard, used for parallax drift inside the slit)

if __name__ == '__main__':
    bg_door_close(); bg_pov_crack()          # door close-up + POV (old code)
    import bg_detail, numpy as np                # detail-rich sets (skills/BACKGROUND.md, STYLE_JHAADU.md)
    Image.fromarray(bg_detail.bg_aangan2().astype(np.uint8)).save(os.path.join(OUT, 'bg_aangan_dusk.png'))
    Image.fromarray(bg_detail.bg_room_night2().astype(np.uint8)).save(os.path.join(OUT, 'bg_room_night.png'))
    print('backgrounds done')
