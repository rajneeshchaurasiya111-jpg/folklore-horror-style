---
name: detailed-2d-backgrounds
description: Build detail-rich 2D animation backgrounds (Indian aangan/courtyard, night room) with plaster texture, 10+ props, cracks, perspective floor, layered depth, lighting-per-mood and QA checks. Use whenever an animation/video needs backgrounds at the level of the "Raat ko Jhaadu" reference. Works for any character pipeline.
---

# Detailed 2D Background Skill (portable — kisi bhi animation project mein chalega)

Yeh skill sirf BACKGROUND ke liye hai (characters ke liye nahi). Neeche rules + ek working Python module (SVG -> PNG + numpy plaster texture) hai. Kisi bhi AI agent ko yeh file do aur bolo: "is skill se meri scene ka background banao".

## 0. Agent ke liye pehle kaam
1. Scene ka mood chuno: DAY/DUSK warm, NIGHT cold-blue, INDOOR bulb, ya DIYA warm. Ek mood = ek key light.
2. Props ki list likho (min 10 wide shot mein). 3. Layers decide karo (far / mid / foreground). 4. Code se render karo (neeche module). 5. QA checklist (section 6) pass karo, tabhi deliver karo.
Koi assumption nahi: jo number measured hai woh [M], jo aankh se dekha woh [V].

## 1. Reference look ("Raat ko Jhaadu part 3", 1280x720, 20 min) — measured
- [M] Frame stats median: luma 52.6 (p10-p90 23-120), contrast std 29, saturation 91 (59-129), vignette corner/centre 0.43 (0.20-0.72), crushed blacks (<12) ~1% (night up to 26%).
- [M] DAY/DUSK palette: #5e5041 #7b7667 #372a1f #bb8f58 #a79d88 #90693a #cbc4b0 (beige plaster + brown). NIGHT: #0b0a0c #1d1b1e #392c25 #2c3040 #694432 #53535e #9a8070.
- [V] Courtyard: textured plaster (mottling, damp, cracks, chipped plaster showing brick), yellow tarp awning, clothesline with 3 cloths, red swastik, tulsi chaura (white box, ORANGE TRIANGLE band, red stripes, arched niche + diya, green leaves, purple spikes), earthen pots, hand-pump, broom, bucket, stone floor in perspective.
- [V] Interior: window with bars/grid + moon, framed photo, calendar, wall clock, shelf with pots + brass lota, steel trunk, diya on ledge, plank door with iron straps, rangoli/tile floor, kitchen counter.

## 2. Hard rules (galti rokne ke liye)
1. WIDE shot mein 10+ alag props, har ek ka apna colour/material. Kam = FAIL.
2. Background single flat PNG nahi: far (deewar/khidki/sky), mid (furniture/props), fg (blurred prop) alag layers; kam se kam far+mid alag PNG save karo agar parallax/DoF chahiye.
3. Koi bhi bada flat-fill region (>15% frame) nahi: plaster mottling (fbm noise 6.5% wall, 6% floor), damp band deewar ke neeche, 2-4 patli cracks, chipped-plaster patch with brick lines.
4. Perspective: floor lines ek vanishing point par; door/almirah sides usi logic par.
5. Emissive cheezein (diya, window-moon, bulb, phone) background mein glow (radial gradient, 140px radius, alpha .7-.85) ke saath; baaki sab unse dim.
6. Text wali cheezein (calendar, clock, slogan) real drawn ho, blank rectangle nahi.
7. Same room = same asset har shot mein; 1920x1080 (ya 2x) mein banao taaki close-up crop crisp rahe.
8. DoF: wide = blur 0-2 px; MCU/CU = BG blur 14-18 px (1080p); foreground prop 12+ px.
9. Colour per mood grade karo (night = multiply [0.34,0.42,0.72]); sab scenes peele-hare mat karo.
10. Cracks bahut mote/kaale mat banao (width 1-2 px, colour #46382c, light edge) — dikhe par chillaye nahi. Mottling cloudy blotch jaisa dikhe to amplitude kam karo.
11. Pillarbox/black bars nahi.

## 3. Render recipe
- Shapes: SVG (rsvg-convert) 1920x1080 -> numpy float. Texture: `finish()` multiply by fbm. Cracks: `cracks()` cv2 polylines. Night variant: multiply by colour vector.
- Add vignette + dust specks + <=1-2% grain in the compositor (not baked) so camera moves stay clean.
- Pre-blur and cache BG per shot (RAM) — har frame re-blur mat karo.

## 4. Props cookbook (copy-paste in module below)
`pot(cx,cy,rx,ry,base)` matka · `cloth(x,y,w,h,col)` rassi par kapda · `tulsi(x,y,w,h)` tulsi chaura (triangle pattern) · planks() for wooden door (see make_backgrounds.py) · swastik path: `M980,535 V615 M940,575 H1020 M980,535 h28 M1020,575 v28 M980,615 h-28 M940,575 v-28` (stroke 9, #c0281c).

## 5. Scene recipes
- AANGAN (dusk): eave tiles on top, wall gradient #9c8a6c->#bfa880, door left with arch frame, barred window, yellow tarp, clothesline across, swastik, taak (niche) with diya glow right, ground gradient + perspective lines + pebbles, pots + hand-pump + bucket + broom + tulsi chaura (right). Night: multiply [.34,.42,.72].
- NIGHT ROOM: wall #1a2640->#202e4a, barred window + moon + light beam on floor, photo, calendar, clock, shelf with pots, diya ledge with warm glow, trunk, mat, plank door with cold light under it.
- Apni scene ke liye same helper functions se naye props jodo (charpai, rangoli tiles, kitchen counter, school wall).

## 6. QA checklist (deliver se pehle)
[ ] 10+ props wide [ ] layers alag [ ] plaster texture + damp + cracks [ ] perspective floor [ ] emissive glow [ ] readable text props [ ] luma 30-80, saturation 95-150, vignette 0.15-0.65 (video-level) [ ] mood colour grade [ ] DoF per shot type.
Agar koi box unchecked hai to fix karo, phir dikhao.

## 7. Working module (verbatim `bg_detail.py`; needs: python3, numpy, opencv-python, pillow, rsvg-convert)
Note: `bg_room_night2()` ek helper `make_backgrounds.planks()` import karta hai — standalone use mein usse apni `planks` function se badlo (vertical wood planks with dark gaps).

```python
"""Detail-rich placeholder sets in the 'Raat ko Jhaadu' reference look (see skills/STYLE_JHAADU.md):
plaster mottling + chipped brick + cracks + damp stains, 10+ props, perspective floor. Output 1920x1080."""
import io, random, subprocess
import numpy as np, cv2
from PIL import Image
W, H = 1920, 1080

def svg_png(body, defs=''):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>{defs}</defs>{body}</svg>'
    p = subprocess.run(['rsvg-convert', '-w', str(W), '-h', str(H), '-'], input=s.encode(), capture_output=True, check=True)
    return np.asarray(Image.open(io.BytesIO(p.stdout)).convert('RGB')).astype(np.float32)

def fbm(seed, octaves=((6, .5), (14, .3), (40, .2))):
    r = np.random.RandomState(seed); out = np.zeros((H, W), np.float32)
    for cells, amp in octaves:
        n = r.rand(cells, int(cells * W / H) + 1).astype(np.float32)
        out += cv2.resize(n, (W, H), interpolation=cv2.INTER_CUBIC) * amp
    return (out - out.mean()) / (out.std() + 1e-6)

def cracks(img, seed, region, n=5, col=(70, 56, 44)):
    r = random.Random(seed); x0, y0, x1, y1 = region
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y0 + (y1 - y0) * .5); pts = [(x, y)]
        for _ in range(r.randint(10, 22)):
            x += r.uniform(-18, 18); y += r.uniform(10, 34); pts.append((x, y))
            if y > y1: break
        p = np.array(pts, np.int32)
        cv2.polylines(img, [p + [2, 1]], False, (225, 210, 190), 2, cv2.LINE_AA)       # light edge
        cv2.polylines(img, [p], False, col, 2, cv2.LINE_AA)
        for k in range(1, len(pts) - 2, 3):                                              # branches
            bx, by = pts[k]; ex = bx + r.uniform(-60, 60); ey = by + r.uniform(8, 44)
            cv2.line(img, (int(bx), int(by)), (int(ex), int(ey)), col, 1, cv2.LINE_AA)

def finish(img, wall_y, seed, wall_amt=0.065, floor_amt=0.06):
    f = fbm(seed); g = fbm(seed + 1, ((30, .6), (90, .4)))
    m = np.ones((H, W), np.float32); m[:wall_y] = 1 + f[:wall_y] * wall_amt; m[wall_y:] = 1 + f[wall_y:] * floor_amt
    img = img * m[..., None] * (1 + g[..., None] * 0.035)
    return np.clip(img, 0, 255)

def pot(cx, cy, rx, ry, base='#9a5a34'):
    return (f'<ellipse cx="{cx}" cy="{cy+ry*.9}" rx="{rx*.8}" ry="{ry*.12}" fill="#000" opacity=".25"/>'
            f'<path d="M{cx-rx*.45},{cy-ry} Q{cx-rx*.4},{cy-ry*1.14} {cx},{cy-ry*1.14} Q{cx+rx*.4},{cy-ry*1.14} {cx+rx*.45},{cy-ry} C{cx+rx*1.3},{cy-ry*.5} {cx+rx},{cy+ry*.95} {cx},{cy+ry} C{cx-rx},{cy+ry*.95} {cx-rx*1.3},{cy-ry*.5} {cx-rx*.45},{cy-ry} Z" fill="{base}" stroke="#4a2a18" stroke-width="3"/>'
            f'<path d="M{cx-rx*.7},{cy-ry*.2} Q{cx-rx*.35},{cy-ry*.7} {cx-rx*.2},{cy-ry*.1}" stroke="#d99a6a" stroke-width="6" fill="none" opacity=".5" stroke-linecap="round"/>'
            f'<rect x="{cx-rx*.62}" y="{cy-ry*.1}" width="{rx*1.24}" height="7" fill="#6a3a22" opacity=".6"/>')

def cloth(x, y, w, h, col, sag=14):
    return (f'<path d="M{x},{y} Q{x+w/2},{y+sag} {x+w},{y} L{x+w-6},{y+h} Q{x+w/2},{y+h+sag*.6} {x+6},{y+h} Z" fill="{col}" stroke="#2a1a14" stroke-width="2.5"/>'
            f'<path d="M{x+w*.3},{y+6} L{x+w*.28},{y+h-8} M{x+w*.62},{y+6} L{x+w*.64},{y+h-8}" stroke="#000" stroke-opacity=".12" stroke-width="3"/>'
            f'<rect x="{x+w*.2}" y="{y-8}" width="9" height="16" rx="2" fill="#d8b24a" stroke="#4a3a1a" stroke-width="1.5"/><rect x="{x+w*.75}" y="{y-8}" width="9" height="16" rx="2" fill="#d8b24a" stroke="#4a3a1a" stroke-width="1.5"/>')

def tulsi(x, y, w, h):
    """tulsi chaura: white-lime box, orange triangle band, red stripe, arched niche with diya, plant with purple spikes"""
    b = f'<ellipse cx="{x+w/2}" cy="{y+h+8}" rx="{w*.62}" ry="16" fill="#000" opacity=".28"/>'
    b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#e8e0cc" stroke="#3a2a20" stroke-width="4"/>'
    b += f'<path d="M{x-14},{y} L{x+w+14},{y} L{x+w-18},{y-34} L{x+18},{y-34} Z" fill="#d9cdb4" stroke="#3a2a20" stroke-width="4"/>'
    b += f'<path d="M{x+30},{y-30} L{x+w-30},{y-30} L{x+w-44},{y-6} L{x+44},{y-6} Z" fill="#4a2e1a"/>'                       # soil
    n = 9; tw = w / n
    for i in range(n): b += f'<path d="M{x+i*tw},{y+h*.22} L{x+i*tw+tw/2},{y+h*.02} L{x+(i+1)*tw},{y+h*.22} Z" fill="#f08a24" stroke="#7a3a10" stroke-width="2"/>'
    for i in range(n): b += f'<path d="M{x+i*tw},{y+h} L{x+i*tw+tw/2},{y+h*.8} L{x+(i+1)*tw},{y+h} Z" fill="#f08a24" stroke="#7a3a10" stroke-width="2"/>'
    b += f'<rect x="{x}" y="{y+h*.26}" width="{w}" height="9" fill="#c0392b"/><rect x="{x}" y="{y+h*.74}" width="{w}" height="9" fill="#c0392b"/>'
    nx, nw = x + w * .36, w * .28
    b += f'<path d="M{nx},{y+h*.74} L{nx},{y+h*.5} Q{nx+nw/2},{y+h*.34} {nx+nw},{y+h*.5} L{nx+nw},{y+h*.74} Z" fill="#1c120c" stroke="#3a2a20" stroke-width="3"/>'
    b += f'<path d="M{nx+nw*.3},{y+h*.72} Q{nx+nw/2},{y+h*.78} {nx+nw*.7},{y+h*.72} Z" fill="#c07a22"/><path d="M{nx+nw/2},{y+h*.6} q8,10 0,18 q-8,-8 0,-18 Z" fill="#ffb04a"/>'
    for k in range(34):                                                                                                      # leaves
        r = random.Random(k); lx = x + w * .5 + r.uniform(-w * .42, w * .42); ly = y - 34 - r.uniform(10, h * 1.3) * (1 - abs(lx - x - w / 2) / w * .9)
        b += f'<ellipse cx="{lx:.0f}" cy="{ly:.0f}" rx="{r.uniform(14,24):.0f}" ry="{r.uniform(8,12):.0f}" transform="rotate({r.uniform(-70,70):.0f} {lx:.0f} {ly:.0f})" fill="{r.choice(["#3f7a3a","#4e8e44","#2f6230"])}" stroke="#1a3a1a" stroke-width="1.5"/>'
    for k in range(5):
        sx = x + w * (.25 + k * .13); b += f'<path d="M{sx},{y-60} L{sx+r.uniform(-8,8)},{y-h*1.5-r.uniform(0,40)}" stroke="#6a4a8a" stroke-width="9" stroke-linecap="round"/>'
    return b

def bg_aangan2(night=False):
    d = '''<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9c8a6c"/><stop offset="1" stop-color="#bfa880"/></linearGradient>
    <linearGradient id="gr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8d7a5c"/><stop offset="1" stop-color="#5d4a35"/></linearGradient>
    <radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffb04a" stop-opacity=".85"/><stop offset="1" stop-color="#ffb04a" stop-opacity="0"/></radialGradient>'''
    b = f'<rect width="{W}" height="{H}" fill="#3a2a22"/>'
    b += '<path d="M0,0 L1920,0 L1920,118 Q1500,150 1000,130 Q500,112 0,122 Z" fill="#3a281e"/>'
    for i in range(0, 1920, 46): b += f'<rect x="{i}" y="92" width="30" height="40" rx="6" fill="#4b3326" opacity=".85"/>'
    b += '<rect x="0" y="122" width="1920" height="660" fill="url(#wall)"/>'
    # chipped plaster showing brick (two patches)
    for (px, py, pw, ph, s) in ((560, 520, 190, 150, 1), (1180, 190, 140, 110, 2)):
        b += f'<path d="M{px},{py+20} L{px+pw*.3},{py} L{px+pw*.8},{py+14} L{px+pw},{py+ph*.6} L{px+pw*.6},{py+ph} L{px+pw*.1},{py+ph*.8} Z" fill="#a8613a" stroke="#6a3a22" stroke-width="3"/>'
        for r_ in range(1, 5): b += f'<line x1="{px}" y1="{py+r_*ph/5}" x2="{px+pw}" y2="{py+r_*ph/5}" stroke="#6a3a22" stroke-width="2" opacity=".7"/>'
    b += '<rect x="0" y="650" width="1920" height="132" fill="#7a6246" opacity=".35"/>'                     # damp band at bottom of wall
    # door (left) with arch frame, window with bars
    b += '<rect x="118" y="168" width="354" height="620" fill="#5a3d28"/><rect x="134" y="196" width="322" height="592" fill="#1a1210"/>'
    b += '<path d="M134,200 Q295,120 456,200" fill="#5a3d28" stroke="#3a281c" stroke-width="6"/><rect x="134" y="196" width="322" height="40" fill="#2a1b14" opacity=".8"/>'
    b += '<rect x="640" y="250" width="190" height="230" fill="#10100e" stroke="#5a3d28" stroke-width="16"/>'
    for i in range(1, 5): b += f'<rect x="{640+i*38}" y="256" width="6" height="218" fill="#3a3a3a"/>'
    b += '<rect x="636" y="480" width="198" height="14" fill="#6a4a32"/>'
    # awning (yellow tarp) + rope, clothesline + cloths, swastik, taak
    b += '<path d="M900,128 L1580,128 L1620,330 Q1420,372 1210,350 Q1040,336 880,350 Z" fill="#cf9f2e" stroke="#7a5a14" stroke-width="5"/>'
    for i in range(6): b += f'<path d="M{930+i*115},132 Q{960+i*115},230 {920+i*118},346" stroke="#8a6a18" stroke-width="3" fill="none" opacity=".6"/>'
    b += '<path d="M880,350 L600,420" stroke="#4a3a2a" stroke-width="4"/>'
    b += '<path d="M470,380 Q1000,430 1700,360" stroke="#3a2c22" stroke-width="3" fill="none"/>'
    b += cloth(560, 392, 150, 120, '#ece6d6') + cloth(1250, 388, 110, 150, '#6a3a78') + cloth(1400, 380, 130, 100, '#8a2a30')
    b += '<g stroke="#c0281c" stroke-width="9" fill="none" stroke-linecap="round"><path d="M980,535 V615 M940,575 H1020 M980,535 h28 M1020,575 v28 M980,615 h-28 M940,575 v-28"/></g>'
    b += '<path d="M1640,300 Q1700,255 1760,300 L1760,430 L1640,430 Z" fill="#2a1a12" stroke="#6b4a30" stroke-width="12"/><circle cx="1700" cy="392" r="140" fill="url(#glow)"/>'
    b += '<path d="M1676,412 Q1700,434 1724,412 Z" fill="#8c5a1c"/><path d="M1700,374 Q1711,392 1707,406 Q1700,412 1693,406 Q1689,392 1700,374 Z" fill="#ffb04a"/>'
    # ground
    b += '<rect x="0" y="782" width="1920" height="298" fill="url(#gr)"/>'
    for i in range(-6, 14): b += f'<line x1="{960+(i-4)*40}" y1="782" x2="{960+(i-4)*320}" y2="1080" stroke="#3a2a1a" stroke-width="3" opacity=".35"/>'
    for y in (830, 890, 970, 1070): b += f'<line x1="0" y1="{y}" x2="1920" y2="{y}" stroke="#3a2a1a" stroke-width="3" opacity=".3"/>'
    rr = random.Random(5)
    for _ in range(70): b += f'<ellipse cx="{rr.uniform(0,1920):.0f}" cy="{rr.uniform(800,1070):.0f}" rx="{rr.uniform(8,26):.0f}" ry="{rr.uniform(3,8):.0f}" fill="{rr.choice(["#5a4632","#a89478","#4a3a2a"])}" opacity=".55"/>'
    # props: pots by the door, hand-pump, bucket + broom, charpai edge, tulsi
    b += pot(520, 742, 48, 56) + pot(590, 758, 38, 44, '#8a4a2c')
    b += '<rect x="700" y="560" width="22" height="230" fill="#555a5e" stroke="#2a2a2a" stroke-width="3"/><path d="M706,572 Q770,540 800,580 L788,588 Q766,560 716,590 Z" fill="#555a5e" stroke="#2a2a2a" stroke-width="3"/><rect x="684" y="780" width="60" height="14" fill="#444" stroke="#222" stroke-width="2"/>'
    b += '<path d="M860,730 L890,730 L884,790 L866,790 Z" fill="#7a8a96" stroke="#2a3a46" stroke-width="3"/><path d="M958,706 L1012,790" stroke="#8a6a3a" stroke-width="7" stroke-linecap="round"/><path d="M1000,770 L1030,800 L996,802 Z" fill="#b89a52" stroke="#4a3a1a" stroke-width="2"/>'
    b += tulsi(1500, 640, 330, 150)
    img = svg_png(b, d)
    img = finish(img, 782, 21)
    cracks(img, 3, (1020, 340, 1180, 700), 1); cracks(img, 9, (1330, 480, 1450, 720), 1)
    if night: img = img * np.array([.34, .42, .72], np.float32)
    return img

def bg_room_night2():
    d = '''<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a2640"/><stop offset="1" stop-color="#202e4a"/></linearGradient>
    <linearGradient id="beam" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7a9ad8" stop-opacity=".38"/><stop offset="1" stop-color="#7a9ad8" stop-opacity="0"/></linearGradient>
    <radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ff9d33" stop-opacity=".7"/><stop offset="1" stop-color="#ff9d33" stop-opacity="0"/></radialGradient>'''
    b = f'<rect width="{W}" height="{H}" fill="url(#wall)"/>'
    b += '<rect x="0" y="790" width="1920" height="290" fill="#10131c"/>'
    for i in range(0, 1920, 120): b += f'<line x1="{i}" y1="790" x2="{960+(i-960)*2.4:.0f}" y2="1080" stroke="#0a0c12" stroke-width="3" opacity=".7"/>'
    for y in (840, 920, 1020): b += f'<line x1="0" y1="{y}" x2="1920" y2="{y}" stroke="#0a0c12" stroke-width="3" opacity=".6"/>'
    b += '<rect x="0" y="780" width="1920" height="14" fill="#0a0d14"/><rect x="0" y="640" width="1920" height="140" fill="#2a3a58" opacity=".35"/>'  # dado band
    b += '<rect x="196" y="170" width="360" height="380" fill="#6b8bc4" stroke="#2a3858" stroke-width="18"/>'
    for i in range(1, 5): b += f'<rect x="{196+i*72}" y="170" width="7" height="380" fill="#262e44"/>'
    b += '<rect x="196" y="352" width="360" height="14" fill="#2a3858"/><circle cx="420" cy="262" r="46" fill="#dfe8ff" opacity=".9"/><rect x="176" y="548" width="400" height="22" fill="#34415f"/>'
    b += '<polygon points="196,550 556,550 860,1010 100,1010" fill="url(#beam)"/>'
    b += '<rect x="640" y="215" width="150" height="190" fill="#2a1d18" stroke="#6b4a30" stroke-width="10"/><rect x="662" y="237" width="106" height="146" fill="#8a7a62"/><circle cx="715" cy="290" r="26" fill="#3a2a22"/><path d="M670,383 Q715,320 760,383 Z" fill="#3a2a22"/>'   # framed photo
    b += '<path d="M650,215 q60,-40 140,0" stroke="#d9a830" stroke-width="7" fill="none"/>'
    b += '<rect x="880" y="190" width="120" height="156" fill="#e8e2d0" stroke="#3a2a20" stroke-width="4"/><rect x="880" y="190" width="120" height="38" fill="#b02a2a"/><g stroke="#555" stroke-width="3" opacity=".7"><path d="M894,250 h92 M894,272 h92 M894,294 h92 M894,316 h92"/></g>'   # calendar
    b += '<circle cx="1120" cy="262" r="62" fill="#e8e2d0" stroke="#3a2a20" stroke-width="8"/><path d="M1120,262 L1120,222 M1120,262 L1148,276" stroke="#222" stroke-width="6" stroke-linecap="round"/>'                                        # clock
    # right: door
    b += '<rect x="1240" y="150" width="520" height="660" fill="#0a0604"/>'
    import make_backgrounds as mb
    b += mb.planks(1252, 1748, 160, 800, 6, '#3d2517', seed=3)
    b += '<rect x="1252" y="330" width="496" height="34" fill="#2a190f"/><rect x="1252" y="600" width="496" height="34" fill="#2a190f"/>'
    b += '<rect x="1304" y="470" width="150" height="22" rx="8" fill="#2c2c32" stroke="#101014" stroke-width="3"/><circle cx="1470" cy="482" r="16" fill="#2c2c32"/>'
    b += '<rect x="1240" y="796" width="520" height="12" fill="#8fb0f0" opacity=".55"/><ellipse cx="1500" cy="850" rx="300" ry="36" fill="#8fb0f0" opacity=".16"/>'
    # shelf w/ pots + lota, diya ledge, peti (trunk), charpai leg, mat
    b += '<rect x="1000" y="540" width="190" height="14" fill="#4a3a2a"/>' + pot(1040, 508, 26, 30, '#7a4a30') + pot(1100, 512, 20, 26, '#6a3a28') + '<path d="M1140,470 Q1170,460 1176,500 Q1176,532 1140,534 Z" fill="#b89a52" stroke="#4a3a1a" stroke-width="3"/>'
    b += '<rect x="780" y="600" width="170" height="18" fill="#2a1d14"/><circle cx="865" cy="560" r="150" fill="url(#glow)"/>'
    b += '<path d="M835,596 Q865,622 895,596 Z" fill="#8c5a1c"/><path d="M865,552 Q876,572 872,590 Q865,598 858,590 Q854,572 865,552 Z" fill="#ffb04a"/>'
    b += '<rect x="40" y="640" width="260" height="170" fill="#3a4a5a" stroke="#1a2430" stroke-width="5"/><rect x="40" y="690" width="260" height="10" fill="#222d3a"/><rect x="150" y="715" width="42" height="26" fill="#9aa4ae" stroke="#222" stroke-width="3"/>'
    b += '<ellipse cx="690" cy="900" rx="260" ry="46" fill="#7a2a2a" opacity=".5"/><path d="M450,900 L930,900" stroke="#c9a04a" stroke-width="5" opacity=".5"/>'
    img = svg_png(b, d)
    img = finish(img, 790, 31, 0.14, 0.10)
    cracks(img, 6, (1180, 300, 1230, 640), 1, (12, 16, 30))
    return img
```
