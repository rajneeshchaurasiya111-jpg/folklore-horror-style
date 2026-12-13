#!/usr/bin/env python3
"""PLACEHOLDER character kit generator (code-drawn SVG -> transparent PNG parts).

Isse bane parts wahi file-naam aur grid use karte hain jo SKILL.md mein hain, taaki baad mein AI-generated PNG parts
bina renderer badle inki jagah aa sakein.
  - body/arms/legs canvas : 1024 x 2048 (logical)   feet y=1980, centre x=512
  - head/face canvas      : 1024 x 1024 (logical)   chin y~900, neck pivot (512, 920)
  - PNG density SS=2 (pixels = logical * 2); metadata.json -> "png_density": 2
Chalao:  python3 scripts/charkit.py            (kishan + dadi)
"""
import json, math, os, subprocess, sys

SS = 2
OUT = '#1E1714'
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'core', 'images', 'characters')

# --------------------------------------------------------------------------- svg helpers
def shade(hexc, k):
    r, g, b = (int(hexc[i:i+2], 16) for i in (1, 3, 5))
    f = (lambda v: max(0, min(255, int(v * (1 + k))))) if k < 0 else (lambda v: max(0, min(255, int(v + (255 - v) * k))))
    return '#%02x%02x%02x' % (f(r), f(g), f(b))

def skin_defs(sk):
    return (f'<defs><radialGradient id="skg" cx="0.5" cy="0.42" r="0.62"><stop offset="0" stop-color="{shade(sk,0.07)}"/>'
            f'<stop offset="0.7" stop-color="{sk}"/><stop offset="1" stop-color="{shade(sk,-0.13)}"/></radialGradient></defs>')

def svg_doc(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w*SS}" height="{h*SS}">{body}</svg>')

def save(body, w, h, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    subprocess.run(['rsvg-convert', '-o', path, '-'], input=svg_doc(w, h, body).encode(), check=True)

def P(d, fill='none', stroke=OUT, sw=3, extra=''):
    s = f'stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"' if stroke else 'stroke="none"'
    return f'<path d="{d}" fill="{fill}" {s} {extra}/>'

def E(cx, cy, rx, ry, fill, stroke=OUT, sw=3, rot=0):
    s = f'stroke="{stroke}" stroke-width="{sw}"' if stroke else 'stroke="none"'
    t = f' transform="rotate({rot} {cx} {cy})"' if rot else ''
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" {s}{t}/>'

def L(x1, y1, x2, y2, stroke=OUT, sw=1.5):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"/>'

def tube(p0, p1, w0, w1, fill, sw=3):
    """Borderless-joint tube: outline only on the long sides, end caps are fill-only domes."""
    (x0, y0), (x1, y1) = p0, p1
    dx, dy = x1 - x0, y1 - y0
    ln = math.hypot(dx, dy) or 1
    nx, ny = -dy / ln, dx / ln
    a0 = (x0 + nx * w0 / 2, y0 + ny * w0 / 2); b0 = (x0 - nx * w0 / 2, y0 - ny * w0 / 2)
    a1 = (x1 + nx * w1 / 2, y1 + ny * w1 / 2); b1 = (x1 - nx * w1 / 2, y1 - ny * w1 / 2)
    pts = ' '.join(f'{x:.1f},{y:.1f}' for x, y in (a0, a1, b1, b0))
    return (f'<polygon points="{pts}" fill="{fill}"/>'
            f'<circle cx="{x0}" cy="{y0}" r="{w0/2}" fill="{fill}"/><circle cx="{x1}" cy="{y1}" r="{w1/2}" fill="{fill}"/>'
            + L(*a0, *a1, stroke=OUT, sw=sw) + L(*b0, *b1, stroke=OUT, sw=sw))

def face_path(cx, top, bottom, hw, cw):
    h = bottom - top
    return (f'M{cx},{top} C{cx+hw*.75},{top} {cx+hw},{top+h*.18} {cx+hw},{top+h*.45} '
            f'C{cx+hw},{top+h*.72} {cx+cw*1.3},{bottom} {cx},{bottom} '
            f'C{cx-cw*1.3},{bottom} {cx-hw},{top+h*.72} {cx-hw},{top+h*.45} '
            f'C{cx-hw},{top+h*.18} {cx-hw*.75},{top} {cx},{top} Z')

# --------------------------------------------------------------------------- character specs
SPECS = {
    'kishan': dict(
        id='kishan', skin='#D8A884', cloth='#6E7F5B', cloth2='#566348', hair='#17120F', trouser='#D9D2C3', shoe='#4A3426',
        iris='#3A2A1E', top=400, bottom=900, hw=172, cw=62, eye_rx=40, eye_ry=28, old=False, sleeve='full', height_scale=0.92),
    'dadi': dict(
        id='dadi', skin='#C28E66', cloth='#E3DFD9', cloth2='#8C2632', hair='#B9B8C4', trouser='#E3DFD9', shoe='#4A3426',
        iris='#4A3A2C', top=430, bottom=900, hw=160, cw=60, eye_rx=36, eye_ry=25, old=True, sleeve='puff', height_scale=0.80),
}
EX = (450, 574)     # eye centres x (viewer-left, viewer-right)
EYE_Y = 650
MOUTH_Y = 812

def eye_y(s): return EYE_Y

# --------------------------------------------------------------------------- HEAD (front)
def head_front(s):
    cx = 512; sk = s['skin']; t, b, hw, cw = s['top'], s['bottom'], s['hw'], s['cw']
    h = b - t
    parts = []
    if s['old']:   # pallu hood behind face
        parts.append(P(f'M{cx-hw-52},{b-120} C{cx-hw-70},{t+30} {cx-hw*.6},{t-60} {cx},{t-62} C{cx+hw*.6},{t-60} {cx+hw+70},{t+30} {cx+hw+52},{b-120} '
                       f'L{cx+hw+70},{b+90} Q{cx},{b+130} {cx-hw-70},{b+90} Z', fill=s['cloth']))
        parts.append(P(f'M{cx-hw-44},{b-100} C{cx-hw-60},{t+40} {cx-hw*.58},{t-50} {cx},{t-52}', fill='none', stroke='#8C2632', sw=9))
        parts.append(P(f'M{cx+hw+44},{b-100} C{cx+hw+60},{t+40} {cx+hw*.58},{t-50} {cx},{t-52}', fill='none', stroke='#8C2632', sw=9))
    # ears
    for sx in (-1, 1):
        parts.append(E(cx + sx * hw, EYE_Y + 22, 22, 42, sk))
    parts.append(skin_defs(sk))
    parts.append(P(face_path(cx, t, b, hw, cw), fill='url(#skg)'))
    for sx in (-1, 1):                                   # soft cheek blush (symmetric = flat-lit safe)
        parts.append(E(cx + sx * 104, EYE_Y + 96, 38, 22, '#D2705A', stroke=None, rot=0).replace('/>', ' opacity="0.30"/>'))
        parts.append(E(cx + sx * hw, EYE_Y + 22, 11, 26, shade(sk, -0.18), stroke=None))      # inner ear
    parts.append(P(f'M{cx-hw*0.78},{b-70} Q{cx},{b+10} {cx+hw*0.78},{b-70} Q{cx},{b-26} {cx-hw*0.78},{b-70} Z', fill=shade(sk, -0.16), stroke=None, extra='opacity="0.45"'))  # jaw shade
    # nose (thin, flat-lit)
    parts.append(P(f'M{cx+8},{EYE_Y+34} Q{cx+22},{EYE_Y+88} {cx-6},{EYE_Y+98}', sw=2))
    parts.append(P(f'M{cx-26},{EYE_Y+100} Q{cx-6},{EYE_Y+112} {cx+14},{EYE_Y+100}', sw=2))
    parts.append(E(cx + 2, EYE_Y + 104, 26, 9, shade(sk, -0.22), stroke=None).replace('/>', ' opacity="0.45"/>'))
    # resting closed lip
    parts.append(P(f'M{cx-44},{MOUTH_Y} Q{cx},{MOUTH_Y+12} {cx+44},{MOUTH_Y}', sw=4.5, stroke='#3A1D18'))
    if s['old']:
        # grey hair crescent + pallu front + bindi + wrinkles
        parts.append(P(f'M{cx-hw+8},{t+h*.30} C{cx-hw*.7},{t-8} {cx+hw*.7},{t-8} {cx+hw-8},{t+h*.30} C{cx+hw*.5},{t+h*.16} {cx-hw*.5},{t+h*.16} {cx-hw+8},{t+h*.30} Z', fill=s['hair']))
        parts.append(P(f'M{cx-hw-8},{t+h*.30} C{cx-hw-10},{t-40} {cx-hw*.6},{t-58} {cx},{t-58} C{cx+hw*.6},{t-58} {cx+hw+10},{t-40} {cx+hw+8},{t+h*.30} '
                       f'C{cx+hw*.55},{t+h*.12} {cx-hw*.55},{t+h*.12} {cx-hw-8},{t+h*.30} Z', fill=s['cloth']))
        parts.append(P(f'M{cx-hw-6},{t+h*.30} C{cx-hw*.5},{t+h*.12} {cx+hw*.5},{t+h*.12} {cx+hw+6},{t+h*.30}', stroke='#8C2632', sw=8))
        parts.append(f'<circle cx="{cx}" cy="{t+h*.35}" r="7" fill="#C92C2C"/>')
        for dy in (0, 14, 28):
            parts.append(P(f'M{cx-72},{t+h*.30+dy+20} Q{cx},{t+h*.30+dy+8} {cx+72},{t+h*.30+dy+20}', stroke='#8A5A3F', sw=1.2, extra='opacity="0.55"'))
        for sx in (-1, 1):
            parts.append(P(f'M{cx+sx*100},{EYE_Y+22} q{sx*16},12 {sx*4},30', stroke='#8A5A3F', sw=1.4, extra='opacity="0.7"'))
            parts.append(P(f'M{cx+sx*70},{MOUTH_Y-24} q{sx*14},18 {sx*2},40', stroke='#8A5A3F', sw=1.4, extra='opacity="0.6"'))
            jx = cx + sx * (hw + 2)           # gold jhumka
            parts.append(P(f'M{jx-12},{EYE_Y+70} Q{jx},{EYE_Y+54} {jx+12},{EYE_Y+70} L{jx+16},{EYE_Y+104} Q{jx},{EYE_Y+114} {jx-16},{EYE_Y+104} Z', fill='#D9A93C', sw=2))
            for q in (-10, 0, 10): parts.append(f'<circle cx="{jx+q}" cy="{EYE_Y+112}" r="3.4" fill="#E9C45A" stroke="{OUT}" stroke-width="1"/>')
        parts.append(f'<circle cx="{cx-26}" cy="{EYE_Y+100}" r="8" fill="none" stroke="#D9A93C" stroke-width="3.4"/>')   # nath
    else:
        yt = t + h * .36
        parts.append(P(f'M{cx-hw-4},{yt} C{cx-hw-14},{t-10} {cx-hw*.6},{t-44} {cx+10},{t-42} C{cx+hw*.7},{t-44} {cx+hw+16},{t-10} {cx+hw+4},{yt} '
                       f'L{cx+hw-10},{yt-10} C{cx+hw-30},{t+h*.12} {cx+30},{t+h*.09} {cx-20},{t+h*.12} C{cx-hw*.6},{t+h*.15} {cx-hw+14},{t+h*.2} {cx-hw+10},{yt-6} Z',
                       fill=s['hair']))
        parts.append(P(f'M{cx-hw*.55},{t+h*.08} Q{cx-hw*.1},{t-14} {cx+hw*.4},{t+h*.05}', stroke='#4A3A33', sw=9, extra='opacity="0.55"'))    # hair shine
        parts.append(P(f'M{cx-30},{t+h*.12} Q{cx-10},{t+h*.2} {cx-40},{t+h*.27}', stroke='#0C0908', sw=3, extra='opacity="0.7"'))              # parting
        parts.append(E(cx, t + h * .34, 150, 14, shade(sk, -0.22), stroke=None).replace('/>', ' opacity="0.35"/>'))                              # hair-cast shadow on forehead
    return ''.join(parts)

# --------------------------------------------------------------------------- face layers
def eye_blank(s, side):
    ex = EX[side]
    return E(ex, EYE_Y, s['eye_rx'], s['eye_ry'], '#EAE4DE', sw=1.6)

def eye_ball(s, side):
    ex = EX[side]
    return (E(ex, EYE_Y, 23, 23, shade(s['iris'], -0.35), stroke=None) + E(ex, EYE_Y + 2, 19, 19, s['iris'], stroke=None) +
            E(ex, EYE_Y, 11, 11, '#0E0A08', stroke=None) + E(ex + 8, EYE_Y - 9, 4.6, 4.6, '#F5F2EB', stroke=None) + E(ex - 7, EYE_Y + 8, 2.2, 2.2, '#F5F2EB', stroke=None))

def eyelid(s, side, kind):
    ex = EX[side]; ey = EYE_Y; ry = s['eye_ry']
    ends = ey - 6
    ymid = {'neutral': ey - ry + 9, 'half_suspicious': ey - 3, 'closed_blink': ey + ry + 5, 'wide_shock': ey - ry - 7}[kind]
    if kind == 'closed_blink': ends = ey + 8
    yc = 2 * ymid - ends
    x0, x1 = ex - 48, ex + 48
    d = f'M{x0},{ey-90} L{x1},{ey-90} L{x1},{ends} Q{ex},{yc} {x0},{ends} Z'
    out = f'<path d="{d}" fill="{s["skin"]}"/>'
    edge = f'M{x1},{ends} Q{ex},{yc} {x0},{ends}'
    out += P(edge, stroke='#14100E', sw=4.2 if kind == 'closed_blink' else 6.0)
    if kind in ('neutral', 'half_suspicious', 'wide_shock'): out += P(f'M{x1},{ends} l12,-9', stroke='#14100E', sw=4.4)   # lash flick
    if kind in ('neutral', 'wide_shock'):
        out += P(f'M{x0+6},{ey-ry-12 if kind=="neutral" else ey-ry-30} Q{ex},{ey-ry-26 if kind=="neutral" else ey-ry-46} {x1-6},{ey-ry-12 if kind=="neutral" else ey-ry-30}',
                 stroke='#7A5238', sw=1.4, extra='opacity="0.6"')
    return out

def brow(s, side, kind):
    ex = EX[side]; sgn = -1 if side == 0 else 1        # outward direction
    ix, ox = ex - sgn * 40, ex + sgn * 48
    iy, oy = {'neutral': (594, 600), 'worried': (572, 606), 'scared': (560, 576), 'angry': (612, 586)}[kind]
    th = 12 if not s['old'] else 7
    col = s['hair'] if not s['old'] else '#9A98A6'
    d = f'M{ix},{iy-th} Q{(ix+ox)/2},{min(iy,oy)-th-8} {ox},{oy-2} Q{(ix+ox)/2},{min(iy,oy)-8} {ix},{iy+th} Z'
    return f'<path d="{d}" fill="{col}"/>'

def mouth(s, kind):
    cx = 512; y = MOUTH_Y
    back = E(cx, y + 2, 76, 36, s['skin'], stroke=None)
    dark = '#3A1512'
    if kind == 'mouth_open':
        m = E(cx, y + 12, 34, 28, dark, sw=2.4)
        if not s['old']: m += P(f'M{cx-26},{y-4} Q{cx},{y-12} {cx+26},{y-4} L{cx+24},{y+4} Q{cx},{y-2} {cx-24},{y+4} Z', fill='#EAE4DE', stroke=None)
        m += E(cx, y + 26, 18, 9, '#A8484E', stroke=None)
    elif kind == 'mouth_half':
        m = E(cx, y + 6, 31, 13, dark, sw=2.4)
        if not s['old']: m += P(f'M{cx-24},{y} Q{cx},{y-6} {cx+24},{y} L{cx+22},{y+4} Q{cx},{y+1} {cx-22},{y+4} Z', fill='#EAE4DE', stroke=None)
    else:
        m = E(cx, y + 10, 17, 23, dark, sw=2.4)
    return back + m

def glasses(s):
    out = ''
    for ex in EX:
        out += f'<circle cx="{ex}" cy="{EYE_Y}" r="52" fill="#FFFFFF" fill-opacity="0.08" stroke="#8A6A3A" stroke-width="3.4"/>'
    out += P(f'M{EX[0]+52},{EYE_Y-4} Q512,{EYE_Y-16} {EX[1]-52},{EYE_Y-4}', stroke='#8A6A3A', sw=3.4)
    out += P(f'M{EX[0]-52},{EYE_Y-6} L{512-s["hw"]-6},{EYE_Y-2}', stroke='#8A6A3A', sw=3)
    out += P(f'M{EX[1]+52},{EYE_Y-6} L{512+s["hw"]+6},{EYE_Y-2}', stroke='#8A6A3A', sw=3)
    return out

def sweat_drop():
    return P('M648,500 C640,520 628,534 634,552 C640,568 664,568 668,552 C672,534 656,520 648,500 Z', fill='#BFD6E6', sw=2)

# --------------------------------------------------------------------------- BODY (front)
def neck(s):
    sk = s['skin']
    return (f'<path d="M482,520 L482,618 Q512,636 542,618 L542,520 Z" fill="{sk}"/>' + L(482, 520, 482, 618, sw=3) + L(542, 520, 542, 618, sw=3))

def torso(s):
    c, c2 = s['cloth'], s['cloth2']
    if not s['old']:
        body = P('M330,682 C330,640 380,620 470,606 L554,606 C644,620 694,640 694,682 L706,1020 L724,1440 L300,1440 L318,1020 Z', fill=c)
        body += P('M470,606 L470,642 Q512,656 554,642 L554,606', fill=c2, sw=2)
        body += L(512, 654, 512, 1010, sw=1.5)
        for y in (700, 790, 880): body += f'<circle cx="512" cy="{y}" r="5.5" fill="#E8DFC9" stroke="{OUT}" stroke-width="1.2"/>'
        body += f'<defs><linearGradient id="tg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity=".16"/><stop offset=".25" stop-color="#000" stop-opacity="0"/><stop offset=".75" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".16"/></linearGradient></defs>'
        body += P('M330,682 C330,640 380,620 470,606 L554,606 C644,620 694,640 694,682 L706,1020 L724,1440 L300,1440 L318,1020 Z', fill='url(#tg)', stroke=None)
        for yy in range(720, 1420, 52):
            for xx in range(340 + (yy // 52 % 2) * 26, 700, 52):
                body += f'<circle cx="{xx}" cy="{yy}" r="4" fill="{shade(c, 0.28)}" opacity="0.65"/>'
        body += P('M366,1000 Q420,1030 470,1008', sw=1.3, stroke='#2E3A2A', extra='opacity="0.5"')
        body += P('M560,1190 Q610,1230 660,1196', sw=1.3, stroke='#2E3A2A', extra='opacity="0.5"')
        body += f'<rect x="388" y="880" width="74" height="58" rx="6" fill="{c2}" stroke="{OUT}" stroke-width="1.5"/>'   # pocket
        return body
    # dadi: white saree body, red blouse on top
    body = P('M326,690 C326,646 380,622 470,608 L554,608 C644,622 698,646 698,690 L716,1040 L740,1930 L284,1930 L308,1040 Z', fill=c)
    body += P('M326,690 C326,646 380,622 470,608 L554,608 C644,622 698,646 698,690 L690,830 Q512,880 334,830 Z', fill=c2, sw=2.6)
    body += P('M470,608 Q512,690 554,608', fill=s['skin'], sw=2)
    # pallu diagonal + red border
    body += P('M690,704 L420,1500', stroke='#8C2632', sw=34)
    body += P('M690,704 L420,1500', stroke='#E6BD5A', sw=2.4, extra='stroke-dasharray="2 9"')
    body += P('M330,1500 L304,1930', stroke='#8C2632', sw=18, extra='opacity="0.95"')
    body += P('M300,1500 Q512,1540 726,1500', sw=1.4, stroke='#8A8480', extra='opacity="0.5"')
    return body

def legs(s):
    if s['old']:  # saree hem covers legs; only chappals
        return (P('M372,1930 Q420,1990 470,1948 L470,1930 Z', fill=s['shoe']) + P('M554,1930 Q604,1990 652,1948 L652,1930 Z', fill=s['shoe']))
    out = ''
    for sx in (-1, 1):
        x = 512 + sx * 98
        out += P(f'M{x-62},1420 L{x+62},1420 L{x+50},1940 L{x-50},1940 Z', fill=s['trouser'], sw=3)
        out += P(f'M{x-50},1934 L{x+50},1934 L{x+sx*80},1968 Q{x+sx*44},2008 {x-sx*50},1992 Z', fill=s['shoe'], sw=3)
    return out

SHOULDER = {0: (352, 690), 1: (672, 690)}
ELBOW = {0: (322, 985), 1: (702, 985)}
WRIST = {0: (304, 1262), 1: (720, 1262)}

def arm_upper(s, side):
    sh, el = SHOULDER[side], ELBOW[side]
    if s['sleeve'] == 'full':
        return tube(sh, el, 82, 68, s['cloth'])
    mid = (sh[0] + (el[0] - sh[0]) * .36, sh[1] + (el[1] - sh[1]) * .36)
    return (tube(sh, el, 70, 56, s['skin']) + tube(sh, mid, 100, 92, s['cloth2']))

def arm_fore(s, side):
    el, wr = ELBOW[side], WRIST[side]
    if s['sleeve'] == 'full':
        out = tube(el, wr, 66, 52, s['cloth'])
        out += P(f'M{wr[0]-28},{wr[1]-6} Q{wr[0]},{wr[1]+10} {wr[0]+28},{wr[1]-6}', stroke=OUT, sw=2)
        return out
    out = tube(el, wr, 56, 44, s['skin'])
    for k in (0, 1, 2):
        out += P(f'M{wr[0]-24},{wr[1]-24-k*9} Q{wr[0]},{wr[1]-18-k*9} {wr[0]+24},{wr[1]-24-k*9}', stroke='#C92C2C', sw=3.4)
    return out

def hand(s, side, kind):
    wr = WRIST[side]; x, y = wr; sk = s['skin']
    if kind == 'relaxed':
        b = E(x, y + 50, 36, 52, sk)
        b += P(f'M{x-14},{y+30} q-2,40 4,72 M{x+2},{y+26} q2,46 -2,78 M{x+16},{y+32} q4,36 -2,66', stroke='#7A4A30', sw=1.4)
    elif kind == 'point':      # fist with index finger extended (pointing down in rest pose)
        b = E(x, y + 40, 38, 44, sk) + P(f'M{x-8},{y+60} L{x-8},{y+138} Q{x},{y+150} {x+10},{y+138} L{x+10},{y+60} Z', fill=sk)
        b += P(f'M{x+20},{y+36} q26,8 20,38', stroke=OUT, sw=3, fill=sk)
        b += P(f'M{x-26},{y+44} q10,10 24,6 M{x-26},{y+62} q10,10 24,6', stroke='#7A4A30', sw=1.4)
    else:                      # fist
        b = E(x, y + 40, 40, 42, sk) + P(f'M{x-26},{y+34} q26,10 52,0 M{x-26},{y+48} q26,10 52,0', stroke='#7A4A30', sw=1.6)
    return b

# --------------------------------------------------------------------------- SIDE + BACK (kishan only)
def head_side(s):
    sk = s['skin']; hair = s['hair']
    prof = ('M500,404 C604,398 662,452 666,522 C668,556 668,590 678,612 L704,664 Q710,682 686,690 L674,696 '
            'C672,722 676,742 686,758 Q690,768 674,774 Q690,790 682,808 C674,852 650,892 600,906 '
            'C560,926 500,902 452,872 C392,830 352,720 362,600 C368,474 420,408 500,404 Z')
    out = P(prof, fill=sk)
    out += E(500, 668, 24, 42, sk)
    out += P('M708,600 Q716,640 704,664', stroke=OUT, sw=0)   # (no-op spacing)
    out += P('M630,718 Q648,730 640,744', sw=1.6)
    out += P('M664,806 Q676,812 686,806', sw=4.2, stroke='#3A1D18')
    out += P('M504,398 C610,392 676,446 676,540 L668,518 C640,470 580,452 520,468 C474,482 436,520 412,604 L402,800 C370,770 352,680 358,590 '
             'C366,466 420,402 504,398 Z', fill=hair)
    return out

def torso_side(s):
    c, c2 = s['cloth'], s['cloth2']
    return (P('M398,690 C398,640 450,612 520,606 C590,608 640,630 646,690 L654,1020 L676,1440 L372,1440 L384,1020 Z', fill=c) +
            P('M486,606 L486,642 Q540,656 574,636 L574,606', fill=c2, sw=2) + L(600, 700, 606, 1000, sw=1.4))

def neck_side(s):
    return f'<path d="M488,520 L488,618 Q520,636 556,618 L556,520 Z" fill="{s["skin"]}"/>' + L(488, 520, 488, 618) + L(556, 520, 556, 618)

def arm_side(s):
    o = tube((520, 700), (540, 985), 82, 68, s['cloth']) + tube((540, 985), (566, 1250), 66, 52, s['cloth'])
    o += E(572, 1308, 34, 50, s['skin']) + P('M560,1290 q-2,40 4,70', stroke='#7A4A30', sw=1.4)
    return o

def eye_blank_side(s): return E(630, 650, 28, 26, '#EAE4DE', sw=1.6)
def eye_ball_side(s):  return E(640, 652, 16, 16, s['iris'], stroke=None) + E(642, 652, 8, 8, '#0E0A08', stroke=None) + E(647, 646, 2.2, 2.2, '#F5F2EB', stroke=None)
def eyelid_side(s, kind):
    ex, ey = 630, 650
    ymid = {'neutral': ey - 18, 'closed_blink': ey + 28}[kind]
    ends = ey - 4 if kind == 'neutral' else ey + 8
    yc = 2 * ymid - ends
    out = f'<path d="M{ex-40},{ey-70} L{ex+40},{ey-70} L{ex+40},{ends} Q{ex},{yc} {ex-40},{ends} Z" fill="{s["skin"]}"/>'
    return out + P(f'M{ex+40},{ends} Q{ex},{yc} {ex-40},{ends}', sw=2.6)
def brow_side(s, kind):
    iy, oy = {'neutral': (588, 594), 'scared': (556, 570)}[kind]
    return f'<path d="M668,{iy-8} Q640,{min(iy,oy)-16} 596,{oy-2} Q640,{min(iy,oy)-6} 668,{iy+8} Z" fill="{s["hair"]}"/>'
def mouth_side(s, kind):
    back = E(660, 792, 26, 24, s['skin'], stroke=None)
    if kind == 'mouth_open': m = P('M648,786 Q668,780 682,790 Q674,814 652,806 Z', fill='#3A1512', sw=2.2)
    elif kind == 'mouth_half': m = P('M650,792 Q668,788 682,794 Q672,804 652,800 Z', fill='#3A1512', sw=2.2)
    else: m = E(668, 796, 9, 12, '#3A1512', sw=2.2)
    return back + m

def back_full(s):
    sk, hair = s['skin'], s['hair']
    o = legs(s)
    o += tube((352, 690), (322, 985), 82, 68, s['cloth']) + tube((672, 690), (702, 985), 82, 68, s['cloth'])
    o += tube((322, 985), (304, 1262), 66, 52, s['cloth']) + tube((702, 985), (720, 1262), 66, 52, s['cloth'])
    o += E(300, 1312, 36, 52, sk) + E(724, 1312, 36, 52, sk)
    o += P('M330,682 C330,640 380,620 470,606 L554,606 C644,620 694,640 694,682 L706,1020 L724,1440 L300,1440 L318,1020 Z', fill=s['cloth'])
    o += P('M470,606 L470,640 Q512,652 554,640 L554,606', fill=s['cloth2'], sw=2) + L(512, 650, 512, 1430, sw=1.4)
    o += f'<path d="M482,500 L482,618 Q512,636 542,618 L542,500 Z" fill="{sk}"/>'
    o += E(340, 360, 22, 40, sk) + E(684, 360, 22, 40, sk)
    o += P('M512,24 C640,24 690,120 686,250 C682,370 640,520 512,534 C384,520 342,370 338,250 C334,120 384,24 512,24 Z', fill=hair)
    o += P('M430,470 Q512,548 594,470', sw=1.6, stroke='#463a33', extra='opacity="0.8"')
    for k in range(7):
        x = 380 + k * 44
        o += P(f'M{x},{90+abs(k-3)*18} Q{x+10},{250} {x-4+ (k-3)*4},{420-abs(k-3)*14}', sw=1.4, stroke='#3a2f29', extra='opacity="0.75"')
    return o

# --------------------------------------------------------------------------- main
def build(name):
    s = SPECS[name]; base = os.path.join(ROOT, name)
    H = lambda body, rel: save(body, 1024, 1024, os.path.join(base, rel))
    B = lambda body, rel: save(body, 1024, 2048, os.path.join(base, rel))
    H(head_front(s), 'front/head/head_M.png')
    for i, sd in enumerate(('L', 'R')):
        H(eye_blank(s, i), f'front/head/eye_blank_{sd}.png'); H(eye_ball(s, i), f'front/head/eye_ball_{sd}.png')
        for k in ('neutral', 'half_suspicious', 'closed_blink', 'wide_shock'): H(eyelid(s, i, k), f'front/head/eyelids/eyelid_{k}_{sd}.png')
        for k in ('neutral', 'worried', 'scared', 'angry'): H(brow(s, i, k), f'front/head/eyebrows/brow_{k}_{sd}.png')
    for k in ('mouth_open', 'mouth_half', 'mouth_o'): H(mouth(s, k), f'front/head/lips_overlay/{k}.png')
    H(sweat_drop(), 'front/head/fx/sweat_drop.png')
    if s['old']: H(glasses(s), 'front/accessories/glasses.png')
    B(neck(s), 'front/body/neck.png'); B(torso(s), 'front/body/torso.png'); B(legs(s), 'front/legs/leg_front.png')
    for i, sd in enumerate(('L', 'R')):
        B(arm_upper(s, i), f'front/arms/arm_front_upper_{sd}.png'); B(arm_fore(s, i), f'front/arms/arm_front_fore_{sd}.png')
        for k in ('relaxed', 'point', 'fist'): B(hand(s, i, k), f'front/arms/hand_{k}_{sd}.png')
    if name == 'kishan':
        H(head_side(s), 'side/head/head_side.png'); H(eye_blank_side(s), 'side/head/eye_blank.png'); H(eye_ball_side(s), 'side/head/eye_ball.png')
        for k in ('neutral', 'closed_blink'): H(eyelid_side(s, k), f'side/head/eyelids/eyelid_{k}.png')
        for k in ('neutral', 'scared'): H(brow_side(s, k), f'side/head/eyebrows/brow_{k}.png')
        for k in ('mouth_open', 'mouth_half', 'mouth_o'): H(mouth_side(s, k), f'side/head/lips_overlay/{k}.png')
        B(neck_side(s), 'side/body/neck_side.png'); B(torso_side(s), 'side/body/torso_side.png'); B(arm_side(s), 'side/arms/arm_front_side.png')
        B(legs(s), 'side/legs/leg_front_side.png')
        B(back_full(s), 'back/back_full.png')
    meta = {
        'character_id': name, 'png_density': SS,
        'canvas': {'body_wh': [1024, 2048], 'head_wh': [1024, 1024], 'head_attach_xy': [512, 610], 'head_pivot_xy': [512, 920], 'head_scale': 1.0},
        'height_scale': s['height_scale'], 'head_to_body_ratio': 0.26, 'outline_hex': OUT, 'outline_px': 3.0,
        'skin_hex': s['skin'], 'cloth_hex': s['cloth'], 'sclera_hex': '#EAE4DE',
        'face': {'eye_x': list(EX), 'eye_y': EYE_Y, 'mouth_y': MOUTH_Y, 'chin_body_y': 590},
        'pivots': {'shoulder_L': list(SHOULDER[0]), 'shoulder_R': list(SHOULDER[1]), 'elbow_L': list(ELBOW[0]), 'elbow_R': list(ELBOW[1]),
                   'wrist_L': list(WRIST[0]), 'wrist_R': list(WRIST[1])},
        'clamps': {'head_tilt_deg': [-7, 7], 'pupil_offset_px_normal': 6, 'pupil_offset_px_glance': 8, 'fear_pupil_scale': 0.65},
        'placeholder': True,
    }
    json.dump(meta, open(os.path.join(base, 'metadata.json'), 'w'), indent=2)
    print('built', name)

if __name__ == '__main__':
    for n in (sys.argv[1:] or SPECS): build(n)
