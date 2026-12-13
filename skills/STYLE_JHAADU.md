# STYLE_JHAADU — reference `references/raat_ko_jhaadu_part3.mp4` (1280x720, 30 fps, 1196 s, user ne repo mein daala)
Measured 2026-12-13 (scripts/analyze_full.py + frame sampling every 6 s, 199 frames). [M]=measured, [V]=seen on frames.
## Numbers [M]
- Cuts 334 / 1196 s: avg shot 3.57 s, median 2.92, p10 0.58, p90 6.88, max 25.8. Histogram <1.5s 89 | 1.5-3 79 | 3-5 82 | 5-8 63 | >8 22.
- Push-in median 3.0 %/s over 168 shots (p10 0.58, p90 7.5); only 7% static. Between-cut motion median 0.345 (12 fps gray diff).
- Frame stats (per-frame, median / p10-p90): luma 52.6 (22.9-120), contrast std 29 (13-44), saturation 91 (59-129), vignette corner/centre 0.43 (0.20-0.72), Laplacian 4.4, hf-noise 4.8, crushed blacks (<12) 1% median (night up to 26%).
- DAY/DUSK palette (k-means): #5e5041 #7b7667 #372a1f #bb8f58 #a79d88 #90693a #cbc4b0 (beige plaster + brown). NIGHT: #0b0a0c #1d1b1e #392c25 #2c3040 #694432 #53535e #9a8070 (near-black, warm brown, cold blue accents).
- Caption chunks (narrow bottom captions) width median 0.19 (p90 0.28) of frame; rule/title banner at top-centre (large bold white + red keyword, y~0.10-0.25) [V].
## Look [V]
- Sets: aangan/courtyard with textured plaster (mottling, damp, cracks, chipped plaster showing brick), yellow tarp awning, clothesline with cloths, swastik, tulsi chaura (white box, ORANGE TRIANGLE band, red stripes, arched niche with diya, green leaves + purple spikes), pots, hand pump, stone floor; interior with rangoli-colour tile floor, kitchen counter, window with grid, blue/teal wall.
- Characters: simple rounded 2D puppets (round heads, no hard outlines on body), soft shading, polka-dot clothes (girl pink w/ white dots + red bows), plain tunic (boy/man), white saree + glasses (old woman). Side-profile views used a lot. Eyes simple with small pupils.
- Night: blue ambient, warm window/diya glow, crushed blacks; moon in sky at establishing shots.
## What our code now does (v3, 2026-12-13)
- `scripts/bg_detail.py`: aangan (15+ props, tulsi chaura w/ triangle pattern, tarp, clothesline, swastik, pots, hand pump, broom, bucket, brick patches, floor perspective) and night room (window+moon, photo, calendar, clock, shelf+pots, trunk, diya, door, mat). Plaster mottling via numpy fbm.
- `scripts/charkit.py` v2: gradient skin, cheek blush, jaw/hair-cast shade (symmetric = flat-lit rule safe), bigger glossy iris, thick lash line, thicker brows, jhumka + nath for dadi, fabric dots on kurta.
## Gaps still open
- Character body style differs (ours have outlines; ref body is outline-less rounded) → decide with user. Back-view OTS character is a dark blob. No rangoli/kitchen sets. No top "rule banner" caption yet. Real-time cloth/hair sway absent.
