# STYLE_UPGRADE_PROTOCOL.md — reference jaisa look, numbers se (3 rounds + final critic)

Idea ek doosre project ke "R2S-V6" workflow se li gayi hai, par is repo ke hisaab se badli gayi hai: yahan pipeline Python (PIL + OpenCV + FFmpeg) hai, Remotion/TSX nahi, aur rulebook `SKILL.md` + `NEVER_REPEAT.md` hai (RULES.md / gates.ts nahi). Neeche ke "files" abhi bante nahi hain (HANDOFF dekho); naam planned hain.

Reference numbers: `docs/Target_Reference_Style_Spec.md` + `SKILL.md` Section 7.

## Rule: opinions nahi, sirf numbers
Har round ka output = (1) numbers table, (2) sirf top-2 gap, (3) sirf unhi files ka patch, (4) `NEVER_REPEAT.md` mein 1 line, (5) 6 frame numbers re-check ke liye.

## Tool
```
python3 scripts/measure_style.py REF.png OUT.png [--crop 160,0,1440,720] [--face x0,y0,x1,y1]
python3 scripts/measure_style.py ref_stills_dir/ out_stills_dir/        # multiple stills, average
```
11 metrics: shadow area %, brightness %, burnt highlights %, saturation (mean/p95), black level, contrast, vignette ratio, grain, edge density, outline thick:thin (proxy), face shading (optional). `SCORE >= 1.0` = asli gap. Same type ke shots compare karo (CU vs CU, WIDE vs WIDE).
Limit: ye poore frame ke statistics hain. Camera speed, shot duration, silhouette/pose, set depth, crop — ye numbers se nahi, `Round 1/2` ke checklists + aankh se.

## Round 1 — Set + Camera (SKILL §4.2 Z=10–30/100, §5.2)
Compare: BG blur px (CU 14–18 / WIDE 0–2), 3 depth layers (BG/MG/FG occluder), push-in `+1.0 %/s`, shot length (~7.6 s avg), hard cuts only, face crop.
Files (planned): `scripts/scene.py` (BG/occluders/blur), `scripts/camera.py` (framing, push-in, shake).
Message: `Round 1: reference se compare karo, sabse bade set/camera gap fix karo`.

## Round 2 — Characters, outfits, poses (SKILL §3–4)
Check: silhouettes alag (height, cap, kurta), galat prop nahi, `hold <= 8 s` sirf micro-motion ke saath (§7), expression tween 11 frames, head_L/R offsets, fear pupil 0.65.
Files (planned): `scripts/rig.py`, `scripts/poses.py`. Scene/camera files ko haath nahi lagana.

## Round 3 — Lighting, shadows, lines (SKILL §2.3, §7)
`measure_style.py` se: shadow area %, burnt highlights %, vignette ratio, black level, grain, outline thick:thin. Sirf lighting files patch (`scripts/lighting.py`): Pass A–D, rim, light wrap. Outline `3/1.5 px`, grain `<= 1%`.

## Final — Blind critic + lock + render
1. Blind critic: contact sheet dekho bina context ke; "AI/cheap" lagne wale frame list karo, har ek ko number se justify karo.
2. Proposed hard gates (code abhi baaki): **G1** koi chehra frame-edge se cut nahi; **G2** mouth_y <= 78% aur caption zone 85.8–92.9% khaali; **G3** har shot >= 3 s par push-in/micro-motion active; **G4** sab measure_style SCORE < 1.0 vs reference (same shot type).
3. Har round ki galti -> `NEVER_REPEAT.md` mein 1 line.
4. PASS ke baad hi full render (Colab / GitHub Actions; `render-parallel.yml` abhi nahi bana).

## Har round ke 6 stills (30 fps frame numbers, shot-type par based)
Reference shot flow ke hisaab se: `f0` (shot ka pehla frame), `f=1.0 s` (30), `f=2.0 s` (60) WIDE/2-shot mein; ek CU mid-speech; ek CU blink/tear frame; ek silhouette/insert frame. Exact numbers script ke timeline CSV se aayenge.

## Prompt template (chat mein paste karo)
```
Round N: reference se compare karo.
Reference: <screenshots/video>  |  Mera output: <contact sheet / stills>
Pehle measure_style.py ka table, phir sirf top-2 gap, sirf unhi files ka patch,
NEVER_REPEAT.md ki naya line, aur 6 re-check frame numbers.
```
