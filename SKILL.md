---
name: 2d-character-synctoon-folklore-master-v8-3
version: 8.4
description: Production-Ready Master Edition 2D cutout character rigging & SyncToon animation pipeline locked to 30 fps, 100% Custom PNG Kit (PIL/OpenCV) rendering, Weighted-Gradient 4-Pass Directional Body Lighting (Z=95) with per-character point-light angles & cv2.erode Light Wrap, 1024x2048 Body + 1024x1024 Head coordinate grid with head_L/R face-offsets, 1.03x shake overscan, 3-frame Hindi lip-sync debounce, Colab RAM/BG caching, libraqm pre-flight check, and strict 3-round Coding Agent Quality Gate + DIFF_LOG + NEVER_REPEAT.md.
---

# 2D Custom Character, SyncToon & Folklore Horror Master Skill (`SKILL.md` — V8.3)

## 1. Objective & Hard Engine Override (NON-NEGOTIABLE)

This skill governs an AI coding/animation agent to produce 2D Indian folklore/horror storytelling videos (`1920x1080`, **constant `30 fps`**) using **custom transparent PNG character rigs** (`masterji`, `kaka`, `kishan`, `munni`, etc.) composited over blurred 2D sets via **SyncToon (PIL + OpenCV + FFmpeg)**.

* **HARD ENGINE OVERRIDE:** Character rendering is **100% Custom PNG Kit (PIL/OpenCV cut-out layers)**. **NEVER** draw or redraw characters using `engine.py` parametric vector rigs (`character(c, 'vikram', ...)` or `pycairo` vector puppets). Use GrowKaz/engine modules strictly for **Camera Framing/Cuts, 1080p DoF Blur, Directional Lighting, Audio Timeline (`audio_kit.py`), and QC Discipline**.
* **SINGLE FPS LOCK (`30 fps`):** The entire pipeline—`video_frames_info.csv`, lip-sync phoneme timing, blink holds, OpenCV `frame_to_video.py`, and FFmpeg muxing—MUST run strictly at **`30 fps` (`33.33 ms/frame`)**. Never mix `24 fps` and `30 fps`.
* **Core Pillars:**
  1. **Reference Style-Lock & Flat-Lit PNG Assets:** Locked `1024x2048` Body Canvas + `1024x1024` Head Canvas, combined Head + Hair base (`head_L/M/R.png`, `head_side.png`) with empty eye-sockets, resting closed lip, and `< 8%` L/R lighting variance.
  2. **Seamless Borderless Joints (`16–20 px` open-stroke caps)** + Unique Z-Index Stack + **Eye-Socket Alpha Clipping** + **`head_L/R` Face-Offset Lock** + **Parent-Child Pivot Lock**.
  3. **Weighted-Gradient 4-Pass Directional Body Lighting (`Z = 95`) + Directional Ground Shadow (`Z = 40`):** Per-character isolated RGBA canvas, auto-calculated point-light angles (`diya`/`bulb`/`torch`), weighted Multiply + Key-Light + Rim + `cv2.erode` circular Light Wrap, and zero glowing mouth/eye patches.
  4. **Resting-Lip Base + Debounced Hindi Lip-Sync:** `min_viseme_hold = 3 frames` (`100 ms`), `<= 3.0 s` static character hold cap, and `1.03x` overscan zoom on camera shakes.
  5. **Colab Performance & Pre-Flight Safety:** Shot-level blurred BG RAM caching, `PIL.features.check('raqm')` Devanagari pre-check, mandatory 6-panel `qa_rig_sheet.png` (max **3 Auto-Fix QC Rounds**), `DIFF_LOG`, and permanent **`NEVER_REPEAT.md`**.

---

## 2. Colour Palette, Visual Bans, Weighted 4-Pass Lighting & Style-Lock (1080p)

### 2.1 Strict Visual Bans & Unified Outline Lock (NEVER BREAK)

* **Unified Outline Hex Lock:** Use **ONE** consistent soft dark-brown outline across all character parts and props: **`#1E1714`** (`3.0 px` uniform outer silhouette with `stroke-linecap: round`; `1.5 px` inner facial/cloth folds). Never use harsh `#000000` outlines—Night Multiply naturally deepens `#1E1714` to `#0B0908`.
* **No Neon / Oversaturated Colours (`S > 65%` prohibited):** NEVER use neon cyan (`#4CC9F0`) or harsh `#FF0000` rim lights. Only small practical flame cores (`#F6F1D7`) and muted crimson UI accents (`#984149`) may exceed muted saturation.
* **No Pure `#FFFFFF` Source Fills:** Source PNG sclera and white cloth MUST use warm off-white **`#EAE4DE`** (never `#FFFFFF`). Only the `2 px` eye specular dot may use `#F5F2EB`. In Evening/Night renders, post-grade sclera/cloth luminance MUST stay **`<= #D2C9C6` (`82%`)**.
* **No Baked Directional Lighting in Source PNGs:** All character parts MUST be **100% flat-lit** (`< 8%` luminance delta between left and right cheeks) so horizontal flips never break light direction.

### 2.2 5-Mood Day/Night Base Preset Table (Defaults for Pass A–D)

| Scene Mood | Ambient (Wall / Floor) | Pass A: Base Multiply Tint (`Z=95`) | Pass B: Key-Light Intensity (`Screen/SoftLight`) | Default Rim & Angle | Practical Glow / Bloom | Ground Shadow (`Z=40`, WIDE only) | Radial Vignette |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Day (Courtyard / Outdoor)** | `#D8C7A6` / `#B5C2CC` | Warm `#FFF3D6` (`8%`) or `0%` | `18%` (`#F2E4C6`) | `#F2E4C6`, `2.5 px` (Top-Left `35°`) | None (`0%`) | `45%`, `#4A3820`, `10 px` blur | `15%`, feather `45%` |
| **2. Evening / Dusk** | `#3C2D25` / `#302F3B` | **Multiply `#3C2218` at `32%`** | `34%` (`#E6A96C`) | `#E6A96C`, `3.0 px` (Top-Left `45°`) | Lantern/Diya `#FFAE42` (`42 px` blur, `48%`) | `55%`, `#1C120E`, `12 px` blur | `48%`, feather `38%` |
| **3. Indoor Warm Bulb** | `#4E4D52` / `#2B170E` | **Multiply `#3A2212` at `25%`** | `36%` (`#EBCB99`) | `#EBCB99`, `3.5 px` (Top-Right `60°`) | Bare bulb `#F6F1D7` (`65 px` blur, `62%`) | `55%`, `#140B07`, `12 px` blur | `55%`, feather `35%` |
| **4. Night Indoor (Room)** | `#0E1624` / `#060A12` | **Multiply `#0D1930` at `56%`** | Moon `26%` (`#5B7399`) + Diya `42%` (`#FF9D33`) | Moon `3.0 px` + Diya `3.5 px` | Window `#5A7099` (`36 px`, `28%`) + Diya `#FF9D33` (`48 px`, `35%`) | `65%`, `#04070E`, `12 px` blur | `68%`, feather `30%` |
| **5. Night Exterior (Outdoor)** | `#090E1A` / `#151E33` | **Multiply `#081024` at `65%`** | Moon `24%` (`#4E628A`) / Torch `45%` (`#D6D4CC`) | `#4E628A`, `3.0 px` (Top-Down `15°`) | Torch cone `#D6D4CC` (`18 px` blur, `40%`) | `68%`, `#010305`, `14 px` blur | `72%`, feather `28%` |

### 2.3 Weighted-Gradient 4-Pass Directional Body Lighting Engine (`Z = 95`, Per-Character Group-First)

* **PER-CHARACTER ISOLATED CANVAS + FLIP-BEFORE-LIGHTING LOCK:**
  * NEVER tint individual PNG parts (`head_M.png`, `eyelids`, `lips_overlay`) separately.
  * In `2-SHOT` / `3-SHOT` scenes, NEVER merge multiple characters onto the same lighting canvas—render **each character onto its own isolated temporary RGBA canvas (`char_rgba`, alpha mask = `char_alpha`)**, apply horizontal `side/` flip (`scaleX = -1`) **BEFORE** lighting, run Passes A–D per character, and then composite characters onto the scene back-to-front.

1. **Mandatory Per-Shot `light_sources` Schema & Point-vs-Directional Priority Lock:**
   ```json
   "light_sources": [
     {
       "id": "diya_center",
       "mode": "point",
       "origin_xy": [0.50, 0.72],
       "angle_deg": null,
       "color_hex": "#FFAE42",
       "intensity": 0.42,
       "falloff_width": 0.48,
       "rim_px": 4.0,
       "rim_opacity": 0.80,
       "wrap_px": 6,
       "wrap_opacity": 0.16
     },
     {
       "id": "moon_window",
       "mode": "directional",
       "origin_xy": null,
       "angle_deg": 315,
       "color_hex": "#5B7399",
       "intensity": 0.26,
       "falloff_width": 0.45,
       "rim_px": 3.0,
       "rim_opacity": 0.70,
       "wrap_px": 5,
       "wrap_opacity": 0.14
     }
   ]
   ```
   * **Angle Resolution Rule (Fixes 2-Shot Conflict):**
     * If `mode == "point"` (diya, bulb, lantern, torch): ALWAYS compute per-character `angle_deg = degrees(atan2(origin_y - char_center_y, origin_x - char_center_x))` dynamically so characters on opposite sides of a lamp receive light on their correct facing sides.
     * If `mode == "directional"` (sun, distant moon): Use the fixed `angle_deg` (`0°` = right, `90°` = bottom, `180°` = left, `270°` = top).

2. **Single-Pass Weighted Ambient + 4-Pass Execution Order on Merged `char_rgba`:**
   * **Pass A — Weighted Gradient Ambient Multiply (Fixes Undoing-Multiply Bug):**
     * NEVER apply uniform 100% Multiply and try to "reduce" it later.
     * First generate a directional `lit_weight` gradient (`1.0` at the primary light-facing edge tapering to `0.0` at `falloff_width` across `char_bbox_w`).
     * Compute per-pixel ambient strength: `ambient_strength = base_multiply_opacity * (1.0 - 0.50 * lit_weight)` (so lit edge receives `0.50x` ambient darkness while shadow side receives `1.00x`). Apply Mood Table Multiply tint ONCE using `ambient_strength`, clipped to `char_alpha`.
   * **Pass B — Directional Body Key-Light & Opposite Core Shadow (2.5D Volume):**
     * **Lit Side (`lit_weight > 0`):** Blend `color_hex` via **Soft Light / Screen** weighted by `lit_weight * intensity` (`Day: 15–20%`, `Dusk/Bulb: 28–38%`, `Night Moon: 22–30%`, `Night Diya/Torch: 35–48%`).
     * **Opposite Core Shadow (back `40%` of bbox away from light):** Apply directional **Core Shadow Multiply** (`#050812` at `+20–28%` for Night; `#2A1C14` at `+12–18%` for Day/Dusk) to sculpt cylindrical form.
   * **Pass C — Directional Inner Rim Highlight (`light_side` ONLY):**
     * Shift `char_alpha` by `(dx, dy) = (-cos(angle_deg) * rim_px, -sin(angle_deg) * rim_px)` (`rim_px = 2.5–5.0 px`), compute `rim_mask = clamp(char_alpha - shifted_alpha, 0, 255)`, Gaussian blur `1.5–2.5 px`, tint with `color_hex`, and composite via **Screen** at `rim_opacity` (`65–85%`), clipped to `char_alpha`.
   * **Pass D — Circular Atmospheric Light Wrap (`cv2.erode` Lock):**
     * NEVER use PIL `ImageFilter.MinFilter` (creates blocky square edge artifacts). Use **`cv2.erode(char_alpha, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*wrap_px+1, 2*wrap_px+1)))`** (`wrap_px = 4–8 px`), compute inner edge band `clamp(char_alpha - eroded_alpha, 0, 255)`, Gaussian blur `4 px`, mask to the light-facing hemisphere (`dot >= 0`), and blend `color_hex` via **Screen** at `wrap_opacity` (`12–18%`).
   * **Night Luminance Clamp:** After all 4 passes, clamp Night scene RGB pixels inside `char_rgba` to `<= 215` (`#D7D7D7`), exempting only `2 px` eye specular dots and direct torch hotspots.

3. **Directional Ground Contact Shadow (`Z = 40` — `WIDE` Shots ONLY):**
   * **Auto-Disable Rule:** Render `Z = 40` ground shadow ONLY in `WIDE` shots where feet/floor are visible. Automatically **DISABLE** `Z = 40` in `MCU`, `3-SHOT`, `CU`, and `ECU` (prevents floating shadow glitches below cropped torsos).
   * Shift ground ellipse away from primary key light:
     * `shadow_offset_x = -cos(angle_deg) * (char_bbox_w * 0.22)`
     * `shadow_scale_x = 1.15` (low-angle light: diya/dusk) or `0.95` (high sun/bulb), `scaleY = 0.22`, Gaussian blur `10–14 px`.

### 2.4 Reference Style-Lock & Character Ingestion Protocol

1. **Lock Metrics in `metadata.json`:** Record `head_to_body_ratio`, `outline_hex` (`#1E1714`), `outline_px` (`3.0`), `skin_hex`, `cloth_hex`, and `eye_height_ratio`. NEVER code-draw character parts—load split transparent PNGs only.
2. **Flat-Lit Source Check:** Before rigging, verify `reference_original.png` and split PNGs have `< 8%` luminance difference between left and right cheeks (zero baked directional shadows).

---

## 3. Master Folder Structure, Canvas Grid & Mandatory `metadata.json` Schema

* **Canvas Coordinate Lock (Fixes Head-vs-Body Drift):**
  * **Full-Body Master Grid (`body/`, `arms/`, `legs/`):** ALL body, arm, leg, and neck PNGs MUST be exported pre-aligned on a **`1024x2048`** transparent canvas (feet resting at `y = 1980 px`, center `x = 512 px`).
  * **Head Master Grid (`front/head/`, `side/head/`):** ALL head, eye, lid, brow, mouth, hair, and accessory PNGs MUST be exported pre-aligned on a **`1024x1024`** transparent canvas, attached to the body canvas at `metadata.json -> head_attach_xy` (`[512, 540]` default) scaled by `head_scale`.

```text
core/images/
├── characters/
│   └── <character_id>/                  # e.g., masterji, kaka, kishan, munni
│       ├── metadata.json                # REQUIRED schema below (includes head_L/R offsets)
│       ├── reference_original.png       # Master flat-lit transparent PNG reference
│       │
│       ├── front/                       # head/* = 1024x1024 | body/arms/legs/* = 1024x2048
│       │   ├── head/
│       │   │   ├── head_L.png           # Combined Head + Hair + Ears + Resting Closed Lip (NO eyes/brows)
│       │   │   ├── head_M.png           # Combined Head + Hair + Ears + Resting Closed Lip (NO eyes/brows)
│       │   │   ├── head_R.png           # Combined Head + Hair + Ears + Resting Closed Lip (NO eyes/brows)
│       │   │   ├── bangs_front.png      # OPTIONAL (Z=84): Only if forehead bangs cross eyebrows
│       │   │   ├── eye_blank_L.png / _R.png   # Fill #EAE4DE (never #FFFFFF)
│       │   │   ├── eye_ball_L.png  / _R.png   # Includes 2px #F5F2EB specular shine dot
│       │   │   ├── eyelids/             # Fill MUST match metadata.json skin_hex!
│       │   │   │   ├── eyelid_neutral_L.png         / _R.png
│       │   │   │   ├── eyelid_half_suspicious_L.png / _R.png
│       │   │   │   ├── eyelid_closed_blink_L.png    / _R.png
│       │   │   │   └── eyelid_wide_shock_L.png      / _R.png
│       │   │   ├── eyebrows/            # neutral, worried, angry, scared (_L / _R)
│       │   │   ├── lips_overlay/        # ACTIVE ONLY WHILE SPEAKING (Hidden on silence)
│       │   │   │   ├── mouth_open.png   # Borderless opaque skin_hex backing + 'A/Aa' mouth
│       │   │   │   ├── mouth_half.png   # Borderless opaque skin_hex backing + 'E/I/S/T' mouth
│       │   │   │   └── mouth_o.png      # Borderless opaque skin_hex backing + 'O/U/Shock' mouth
│       │   │   └── fx/                  # watery_eyes.png, tear_streak.png, sweat_drop.png
│       │   ├── body/                    # neck.png, torso.png, dupatta_back.png (optional)
│       │   ├── arms/                    # 16–20px borderless joint caps (arm_back_*, arm_front_*, 5 hand_* poses)
│       │   ├── legs/                    # 16–20px borderless joint caps (leg_back_*, leg_front_*, foot_*)
│       │   └── accessories/             # OPTIONAL: mustache.png, glasses.png, pagdi.png, cap.png
│       │
│       ├── side/                        # Flat-lit right-facing rig (auto-flips BEFORE Z=95)
│       │   ├── head/                    # 1024x1024: head_side.png (NO eyes/brows), eye_blank, eye_ball, eyelids/, eyebrows/, lips_overlay/
│       │   ├── body/                    # 1024x2048: neck_side.png, torso_side.png
│       │   ├── arms/ & legs/            # 1024x2048: Back limbs 12–15% darker than front limbs
│       │
│       └── back/                        # Static shots ONLY (1024x2048)
│           └── back_full.png
│
├── foreground_occluders/                # Z-Index 100: teacher_desk.png, student_heads_silhouette.png, doorframe.png
├── special_shots/                       # Top-down bed shots, covering-mouth hand, writing hand, phone inserts
└── silhouettes/                         # Black shadow crowds, ghost/entity, village night figures
```

### 3.1 Exact `metadata.json` Schema (REQUIRED per Character)

```json
{
  "character_id": "kishan",
  "canvas": {
    "body_wh": [1024, 2048],
    "head_wh": [1024, 1024],
    "head_attach_xy": [512, 540],
    "head_scale": 1.0
  },
  "height_scale": 0.86,
  "head_to_body_ratio": 0.26,
  "outline_hex": "#1E1714",
  "outline_px": 3.0,
  "skin_hex": "#D8A884",
  "cloth_hex": "#6E7F5B",
  "sclera_hex": "#EAE4DE",
  "head_angle_offsets": {
    "head_M": { "face_dx": 0, "face_dy": 0, "face_scale_x": 1.00 },
    "head_L": { "face_dx": -26, "face_dy": 2, "face_scale_x": 0.92 },
    "head_R": { "face_dx": 26, "face_dy": 2, "face_scale_x": 0.92 }
  },
  "pivots": {
    "rig_anchor": [0.50, 1.00],
    "neck": [0.50, 0.92],
    "shoulder_L": [0.36, 0.34],
    "shoulder_R": [0.64, 0.34],
    "elbow_L": [0.32, 0.52],
    "elbow_R": [0.68, 0.52]
  },
  "clamps": {
    "head_tilt_deg": [-7.0, 7.0],
    "pupil_offset_px_normal": 6,
    "pupil_offset_px_glance": 8,
    "fear_pupil_scale": 0.65
  }
}
```

---

## 4. Seamless Rigging, PNG Expressions & Unique Z-Index Stack

### 4.1 Anti-Ghosting, Eye Clipping, `head_L/R` Alignment & Motion Math

1. **Empty Eye-Socket Rule:** `head_L/M/R.png` and `head_side.png` MUST contain **NO eyeballs and NO eyebrows** (only clean empty sockets + resting closed lip).
2. **`head_L` / `head_R` Face-Offset Lock (Fixes 3/4 Turn Misalignment):** Whenever switching from `head_M.png` to `head_L.png` or `head_R.png`, automatically shift and horizontally scale all face layers (`Z = 68` to `86`: eyes, lids, brows, `lips_overlay`, mustache, glasses) using `metadata.json -> head_angle_offsets[angle]` (or load dedicated `head_L/` and `head_R/` face subfolders if present).
3. **Eye-Socket Alpha Clipping (MANDATORY):** Always mask `eye_ball_L/R.png` against the exact alpha channel of `eye_blank_L/R.png` after applying pupil translation/scaling so eyeballs NEVER bleed outside eye sockets during `±8 px` side-glances.
4. **Exact `skin_hex` Match:** Every `eyelid_*.png` fill and every `lips_overlay/` backing patch MUST match `metadata.json -> skin_hex` (`0` RGB delta).
5. **PNG Fear / Shock Pupil Shrink Rule:** Whenever `Emotion` is `fear` or `shock`, scale `eye_ball_L/R.png` down to **`pupil_scale = 0.65`** (anchored at each eyeball's own center) inside `eye_blank_L/R.png`. Pair with `eyelid_wide_shock`, `+14°` inner-brow lift, and optional subtle `#2B1B17` under-eye shadow (`18%` opacity).
6. **Forehead Clearance:** Keep hairline in `head_*.png` at least `12–15 px` above eyebrows (use optional `bangs_front.png` at `Z=84` only if bangs cross eyebrows).
7. **Borderless Joint Caps (`16–20 px`):** Keep `#1E1714` outline ONLY on outer limb silhouettes. Remove outline completely on inner connecting domes (Neck, Shoulder, Elbow, Wrist, Hip, Knee, Ankle) using pure matching `skin_hex` / `cloth_hex` fill. Rotate limbs using **2x supersampling + `Image.BICUBIC`**.
8. **30 fps Blinks & Idle Motion (Exact Frame Math):**
   * **Blink cycle:** Trigger every `3.2–4.8 s`, duration **`5 frames` (`166.7 ms` at `30 fps`)**: `1f half -> 3f closed -> 1f half`.
   * **Idle breathing:** Torso `scaleY 1.000 -> 1.012` over `3.2 s` (`easeInOutSine`) + head bob `±2.5 px` Y (`+0.3 s` phase offset).

### 4.2 Exact Back-to-Front Unique Z-Index Stack (`10` to `130`)

| Z-Index | Layer Zone | Exact Asset / Pass | Rule |
| :--- | :--- | :--- | :--- |
| **`10–30`** | Background / MG | `bg_*.png` (Gaussian Blur `14–18 px` on MCU/CU, `0–2 px` on Wide) | **RAM-cached per shot** + `8–12%` plaster texture |
| **`40`** | Grounding | `ground_shadow` ellipse (`scaleY: 0.22`, `10–14 px` blur) | **`WIDE` shots ONLY**; shifted away from key light |
| **`45`** | Back Cloth | `dupatta_back.png` | Behind back limbs and torso |
| **`48`** | Back Legs | `leg_back_*` (`_back` auto-detect) | Behind torso |
| **`52`** | Back Arms | `arm_back_*` (`_back` auto-detect) | Behind torso |
| **`56`** | Near Legs | `leg_front_*` | Strictly **below** `torso.png` so kurta hem overlaps waist |
| **`58`** | Neck | `neck.png` | Tucked behind collar/head with borderless joint caps |
| **`60`** | Mid Torso | `torso.png` | Main torso body |
| **`65`** | Head Base | `head_{L,M,R}.png` or `head_side.png` | **Combined Head+Hair+Ears** + resting lip |
| **`68`** | Sclera | `eye_blank_L/R.png` | `#EAE4DE` sclera; defines clip mask for `Z=70` |
| **`70`** | Pupils | `eye_ball_L/R.png` | **Alpha-clipped to `Z=68`** (`±6 px` normal, `±8 px` glance, `0.65x` fear) |
| **`72`** | Eyelids | `eyelids/*.png` | Exact `skin_hex`; drives 5-frame blink & emotion |
| **`75`** | Eyebrows | `eyebrows/*.png` | Emotion rotation/offset |
| **`78`** | Speech | `lips_overlay/*.png` | Active ONLY during speech (`>= 3f` debounce); hidden on silence |
| **`80`** | Mustache | `mustache.png` | Strictly **above** `lips_overlay` |
| **`82`** | Face FX | `fx/watery_eyes.png`, `tear_streak.png`, `sweat_drop.png` | Emotion overlays |
| **`84`** | Front Bangs | `bangs_front.png` | Optional forehead hair over brows |
| **`86`** | Eyewear | `glasses.png` | Over brows/bangs |
| **`87`** | Headgear | `pagdi.png`, `cap.png` | Upper head accessory |
| **`88`** | Near Arm | `arm_front_*` (`_front`/`_top` auto-detect) | Gesturing arm over torso |
| **`92`** | Top Character | `hand_foreground.png` | Face-interaction hand (cover mouth / wipe tear) |
| **`95`** | **4-Pass Lighting** | **Per-Character Weighted 4-Pass Directional Lighting (`Section 2.3`)** | Applied ONCE per character over merged & oriented `char_rgba` |
| **`100`** | FG Occluders | `foreground_occluders/*.png` (`4–6 px` blur) | Doorframe, desk, front-row silhouettes |
| **`110–120`** | Atmosphere | Fog/Dust specks (`2–4 px`), Radial Vignette, `2–4%` Film Grain | Horror finish |
| **`130`** | Typography / UI | Hindi Devanagari subtitles (`y = 84%–93%`), `rule_banner`, `parchi` | Pillow + `libraqm` (or `FFmpeg + libass` fallback) |

* **Parent-Child Pivot Lock:** All head-attached parts (`Z = 65` to `87`) rotate together around `metadata.json -> pivots.neck` (`[0.50, 0.92]`).

---

## 5. Debounced Hindi Lip-Sync, Anchored Framing, Camera Overscan & Colab Performance

### 5.1 Resting-Lip Overlay & Debounced Hindi/Hinglish Viseme Map (`30 fps`)

* **Silence Toggle:** When silent (or pause `>= 150 ms`), **HIDE `lips_overlay/`** so the resting closed lip on `head_*.png` displays cleanly.
* **Mandatory 3-Frame Viseme Debounce (Fixes 1-Frame Matra Jitter):** Enforce **`min_viseme_hold = 3 frames` (`100 ms` at `30 fps`)** on ElevenLabs character timestamps—merge sub-100 ms Devanagari matras/half-letters into the preceding vowel viseme so the mouth never flickers robotically.
* **Viseme Map:**
  * `अ, आ, ा, ऐ, ै, ं, ँ, ः` / `a, aa, ai, ah` → `mouth_open.png`
  * `ओ, औ, ो, ौ, उ, ऊ, ु, ू` / `o, oo, u, au` → `mouth_o.png`
  * `इ, ई, ि, ी, ए, े, ऋ, ृ, स, श, ष, त, थ, द, ध, न, र, ल, क, ख, ग, घ, च, छ, ज, झ, ट, ठ, ड, ढ, य, ह` / `e, i, s, sh, ch, j, z, t, d, n, r, l, k, g, y, h` → `mouth_half.png`
  * `प, फ, ब, भ, म, व` / `p, b, m, f, v, w` or **Silence** → **HIDE OVERLAY**

### 5.2 5 Anchored Shot Framing Presets, Pacing & Shake Overscan Lock

* **Rig Anchor Lock:** All `y` coordinates below anchor to the **bottom-center (`[0.50, 1.00]`, feet / rig base)** of the `1024x2048` character bounding box inside the `1920x1080` frame.
* Spend **75%+ of the episode** in `MCU`, `CU`, and `ECU`. Enforce **`mouth_y <= 78%`** (except `ECU`) to protect Hindi subtitles (`y = 84%–93%`).
  * **`WIDE`:** Scale `0.50–0.55x`, `y = 78%` (brief `2–3 s` establishing; `Z=40` shadow ON).
  * **`MCU`:** Scale `0.85–0.95x`, `x = 32% / 50% / 65%`, `y = 100%` (chest crop; `Z=40` shadow OFF).
  * **`3-SHOT`:** Center `0.85x` (`0 px` blur), Sides `0.78x` (`2–3 px` blur, `85%` brightness), `x = 18%, 50%, 82%`, `y = 100%` (`Z=40` shadow OFF).
  * **`CU`:** Scale `1.15–1.25x`, `x = 50%`, `y = 105%` (shoulder crop; `Z=40` shadow OFF).
  * **`ECU`:** Scale `1.45–1.60x`, `x = 50%`, `y = 115%` (crying / shock / eye reveal; `Z=40` shadow OFF).
* **Anti-Repetition & Static-Hold Cap:**
  * Never repeat the same `(cx, scale, angle)` across 2 consecutive cuts.
  * **Max Static Character Hold (`<= 3.0 s`):** While narration/dialogue plays, NEVER leave an on-screen character frozen for `> 3.0 s` (require breathing, blink, `±2–4°` head tilt, hand gesture, or cut).
  * Never substitute a talking head for physical script actions (phone, writing, running, matchstick, torch reveal)—always cut to a dedicated prop/POV/action insert.
* **Camera Motion & Shake Overscan Lock (Fixes Black-Edge Flash):**
  * Suspense Ken Burns push-in: `1.00x -> 1.06x` over `4–6 s` (`easeOutSine`).
  * **Scare micro-shake:** `±6 px` (`15 Hz`, `0.4–0.8 s`) + `1-frame` flash (`#E8E2D8` at `35%`). ALWAYS pre-scale the shaken frame by **`1.03x` overscan zoom** (center-cropped back to `1920x1080`) so `±6 px` shifts NEVER expose black borders.

### 5.3 Colab Performance, Caching & Pre-Flight Environment Lock

1. **Devanagari `libraqm` Pre-Flight Check (MANDATORY at Script Start):**
   * Run `assert PIL.features.check('raqm')` and verify `NotoSansDevanagari-Bold.ttf` exists before rendering.
   * If missing on Colab/Linux, auto-run `apt-get install -y libraqm-dev fonts-noto-core` (and reinstall Pillow if needed) OR automatically switch subtitles to **`FFmpeg -vf subtitles=...` (`libass`)** so Hindi conjuncts/matras never break.
2. **Shot-Level Background & Frame-Diff Caching (Prevents Colab RAM/Timeouts):**
   * Pre-compute and cache blurred `bg_*.png`, `foreground_occluders`, and static radial vignette arrays **ONCE per shot** in RAM (never re-blur on every frame of an 18,000-frame render).
   * Cache identical character states (when pose, blink, viseme, and lighting parameters are unchanged from frame `N-1`) and stream frames directly into OpenCV `VideoWriter` / FFmpeg stdin pipe instead of dumping 18,000 uncompressed PNGs to disk.

### 5.4 Audio Mix & FFmpeg Export Lock

* **Audio Spec:** `48000 Hz`, stereo, AAC `192 kbps`; master loudness **`-14 LUFS`** (`±1.0 LU`), true peak **`<= -1.0 dBTP`**.
* **BGM Ducking & Pre-Scare Silence:** Duck ambient horror drone `-18 dB` to `-22 dB` under voiceover. Drop BGM completely (`-inf dB`) for **`0.4–0.7 s`** before every horror reveal/sting.
* **FFmpeg Render Lock:** `-r 30 -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart`.

---

## 6. SyncToon Bug Patches, 3-Round Quality Gate & Error Memory (NON-NEGOTIABLE)

### 6.1 Required SyncToon Patches & CSV Safety

1. **Fix `bool("False") == True` Blink Bug:** Parse booleans explicitly: `str(val).strip().lower() == "true"`.
2. **Fix ~3.6% Audio-Video Drift Bug:** Never insert extra blink rows into `video_frames_info.csv`; overwrite `Eye_Blink` on existing timeline frames so total frames strictly equal `round(audio_duration_sec * 30)`.
3. **CSV Auto-Backup:** Always copy `video_frames_info.csv` to `video_frames_info_backup.csv` before running `create_animation.py`.

### 6.2 Strict 6-Panel Quality Gate (`qa_rig_sheet.png` — Max 3 Auto-Fix Rounds)

Before ANY full MP4 render, generate **`qa_rig_sheet.png` (`3x2` grid, `1920x1080`)** and audit all 6 panels:

1. **Weighted Directional Light-Flip Audit (Left Diya `#FFAE42` vs. Right Moon `#5B7399` — Panels 1 & 2):** Render the SAME character mid-speech + blinking in Night Indoor with key light from **LEFT** (Panel 1) and **RIGHT** (Panel 2). Verify: (a) lit cheek/shoulder is visibly bright (weighted Pass A + Pass B) and opposite side shows core shadow, (b) `2.5–5 px` rim + circular `cv2.erode` light wrap appear ONLY on `light_side`, (c) zero glowing mouth/eye patch and sclera `<= #D2C9C6`, (d) `Z=40` ground shadow shifts away from light in `WIDE` and is hidden in `MCU/CU`.
2. **Eye-Clip, `head_L/R` Offset & Fear Pupil Audit (Panel 3):** Test `head_L.png` tilted `+6°` with `+8 px` side-glance and `pupil_scale = 0.65` shock look. Verify face parts align cleanly via `head_angle_offsets`, zero eyeball ghosting, and zero pupil spill outside `eye_blank`.
3. **Resting-Lip & Debounced Speech Audit (Panel 4):** Compare silent frame vs. `mouth_open.png` frame; verify clean hide/show with exact `skin_hex` match.
4. **Borderless Joint, Flip-Before-Light & Foreground Hand Audit (Panel 5):** Test bent `arm_front`, flipped `side/` profile under directional light, and `Z=92` foreground hand above face—zero cut-out seams and correct light direction.
5. **2-Shot Point-Light, DoF & Devanagari Subtitle Audit (Panel 6):** Test a `2-SHOT` with a center diya (`mode: "point"`) verifying opposite-side lighting on left vs. right characters, `14–18 px` cached BG blur, `mouth_y <= 78%`, and unbroken Hindi matras (`libraqm`) in `y = 84%–93%`.

* **Auto-Fix Loop:** If ANY check fails, immediately patch the code/assets, save complete files to disk (never `// ...rest of code` shortcuts), and re-render `qa_rig_sheet.png` for up to **3 auto-fix rounds** before reporting a crisp **PASS / FAIL** checklist.

### 6.3 `DIFF_LOG` & `NEVER_REPEAT.md` (Permanent Error Memory)

* **External `DIFF_LOG`:** Whenever the user supplies a visual `DIFF_LOG` (`D1, D2, D3...`), fix **100% of listed items** without breaking already-approved scenes.
* **Permanent `NEVER_REPEAT.md`:** Immediately after every confirmed fix (from QC rounds or user `DIFF_LOG`), append a **1-line permanent rule** to `NEVER_REPEAT.md` (e.g., `- Always compute point-light angle_deg per character and use cv2.erode MORPH_ELLIPSE for Light Wrap.`) and read `NEVER_REPEAT.md` at the start of every future session.

---

## 7. Target Reference Style Spec (v8.4 — "Teesri Pukaar" reference, measured @720p, x1.5 for 1080p)

Full measurements + [M]/[E] tags: `docs/Target_Reference_Style_Spec.md`. Compare any render against the reference with `scripts/measure_style.py` (see `docs/STYLE_UPGRADE_PROTOCOL.md`). Where this section and 2.x differ on a number, **this section wins**.

* **Vignette (corner ÷ center luminance):** Night exterior `0.25` (75% darkening), warm dusk `0.43–0.60` (40–57%), sunset silhouette `0.13` (87%).
* **Night exterior palette:** sky `#00010A -> #03283D`, field `#293D47`, moon core `#B2BCC1`, halo `#3F5666`, key light top-right (~330°).
* **Warm school-wall palette:** wall p98 `#CC9060`, mid `#5B3B2F`, dado `#3D1913`, dark window `#010101`; skin lit `#A65431` / shadow `#82402C`.
* **Silhouette scene:** sky `#29111F -> #9E614A -> #E5B483`, ground `#0C0100`, figures `#662915 -> #0C0100`, flat fill, no outline.
* **Black level:** crushed (`#000000`–`#010101` allowed in windows/ground/silhouette ground only); no lifted-grey blacks.
* **BG blur:** `14–18 px` (CU/MCU), `0–2 px` (WIDE); background signage stays readable but soft.
* **Outline:** scene-tinted dark (night `#171723`, warm `#120000` after grade); `3 px` outer / `1.5 px` inner @1080p. Source PNG stays `#1E1714`.
* **Shading:** base fill + ONE soft airbrush shadow step (`20–30%`); no hard cel shadows.
* **Film grain:** `<= 1%` (reference measured ~0.3%). Overrides the `2–4%` in Z-stack 110–120.
* **Dust specks:** `2–3 px`, warm `~#E8B070`, slow drift; light flicker allowed at ~20 Hz.
* **Camera:** hard cuts only (no crossfade); Ken Burns push-in `+1.0 %/s` (`1.00 -> 1.06` over `5–6 s`).
* **Static-hold rule (v8.4 change, decided from reference):** a character may hold `<= 8.0 s` ONLY while slow push-in + blink/breath + dust are active; with no micro-motion the old `<= 3.0 s` cap still applies. Average shot length target `~7.6 s`.
* **Expression change:** tween `11 frames (~370 ms)`, never an instant pop. Pupil side-glances with head fixed.
* **Tear FX:** single `3 px` pale streak `#D8D4E0` (`fx/tear_streak.png`) + moist eye highlight.
* **Captions:** `y = 85.8%–92.9%`; fill `#FFFCF0`; keyword highlight `#FDD341`; narration upright bold, dialogue italic inside `" "`; instant in/out (no fade).
* **Shot flow in the reference:** long 2-shot (~16 s) -> student CU (~2 s) -> Kaka CU with push-in (~14 s) -> hard cut to sunset silhouettes.

### 7.1 Custom Character Lock (reference characters → this repo's kit)

* Kit/paths/pivots/Z-stack: **unchanged**, per Sections 3–4. Do NOT use any flat `eyes_neutral.png`-style list.
* `masterji` reference palette: shirt lit `#364F8F` / shade `#203564`, ruler sash `~#C9A56E`, round glasses (ring ~`43–45%` of head width), eyes at ~`53%` of head height, long neck (~`22%` of head height), head:body ~`1:6.5–1:7` (all [E] — verify with the real master image). Moonlit skin `#836D7A` is a graded colour, NOT a source `skin_hex`.
* `kaka` reference palette: skin lit `#A65431` / shade `#82402C`, moustache `~#AA6649`->grey-white after grade, kurta `#3D221B`, white-grey cap, age freckles `2–3 px`.
* Source `skin_hex` for every character stays flat-lit; the reference look comes from Section 2.3 grading, not from baked colour.
* Identity marks (masterji): ruler sash, red pen in pocket, round glasses -> separate files in `accessories/` (`glasses.png`, `ruler_sash.png`).

### 7.2 Style-upgrade loop

After any render, run the numbers-only protocol in `docs/STYLE_UPGRADE_PROTOCOL.md` (measure -> top-2 gaps -> surgical fix -> new line in `NEVER_REPEAT.md` -> 6 stills to re-check).


---

## 7. Cinematic Shot Grammar, Camera Views, Cut Timing & 14-Parallel Render (V8.4 ADDITION)

> Reference-video analysis se aur "Teen Dastak" demo render se nikla. Demo code: `scripts/demo_teen_dastak.py`, shot list: `shots/teen_dastak_shotlist.md`.

### 7.1 Framing by HEAD-HEIGHT FRACTION (replaces the ambiguous `scale` numbers in 5.2)
Head = 520 logical px on the `1024x2048` grid (chin at `y = 590`, hair top ~`y = 70`). Scale `s = head_frac * 1080 / 520 * (height_scale / 0.9)`.

| Preset | Head height / frame | Chin y | What is visible | Typical use |
| :--- | :--- | :--- | :--- | :--- |
| `WIDE` | full body = `55%` | feet `y = 80%` | whole body + set | establish `1.5-2.2 s` only; `Z=40` shadow ON |
| `MCU` | `34%` | `60%` | waist-up | default talking shot, 2-shots, OTS |
| `CU` | `50%` | `74%` | chest-up | rule lines, emphasis, side-profile peeks |
| `ECU` | `76%` | `90%` | forehead-chin | fear / reveal / last line |

* Escalate by **one preset per emotional beat** (`WIDE -> MCU -> CU -> ECU`); never jump `WIDE -> ECU`. Never repeat the same `(preset, x, view)` in 2 consecutive cuts.
* Captions at `y = 88%` may overlap chest/chin in `CU/ECU` (allowed); mouth must stay `<= 78%` except `ECU`.

### 7.2 WHEN to use FRONT / SIDE / BACK view (character views)
| View | Use when | Duration | Notes |
| :--- | :--- | :--- | :--- |
| **Front** (`head_M`) | default: speaking to camera/viewer, emotion, reveals | any | lip-sync + blink + brows live here |
| **Side** (`side/`, facing the target) | the character **looks at / moves toward / peeks at / listens to a thing** (door, window, other person): verbs like *jhanka, dekha, bhaaga, chala, suna* | `1.5-2.5 s`, then cut to the target (POV insert) or a reaction | place the character on the side OPPOSITE the target, face the target (flip if needed), leave `look-room` in front of the nose; cool/key light comes FROM the target side |
| **Back** (`back_full.png`) | **foreground listener in an over-the-shoulder (OTS) 2-shot**; also a character walking away / leaving | `<= 3 s` per shot | static, breathing only; always blurred in OTS (see 7.3) |

* Never use side view for a character who is talking to someone in front of him (use OTS front + back instead).
* Walk-away / enter shots use side view; a turn from side to front is a CUT on movement, not an in-frame rotation.

### 7.3 Dialogue / OTS rule (the second character shows his BACK, slightly blurred)
When character **A speaks to B** in the same scene:
1. **A (speaker)**: FRONT view, sharp, `x = 62-66%` (or `34-38%` if mirrored), preset `MCU`, lip-sync ON.
2. **B (listener)**: BACK view in the **foreground**, scale `1.15x` of A, `x = 13-17%` (or `83-87%` mirrored, `flip = true`), Gaussian blur **`6-8 px`**, brightness **`0.75-0.80`**, rendered on its OWN lit canvas FIRST (lighting), blur AFTER lighting; `z` above A.
3. **BG** blur `4-6 px` (two-shot) or `14-18 px` (single).
4. **Reverse**: the next 2-shot is MIRRORED (A moves to the left, B's back to the right) to create shot/reverse-shot; cut to a CU of A between them.
5. Hold OTS `<= 2.8 s`; breathing / blink / `+-2 deg` tilt keep it alive.

### 7.4 Cut timing rules (per script line)
* Average shot length `2.0-3.0 s`; **never** hold the same frame/shot `> 3.0 s` (cut, or push-in + gesture).
* **Anticipation cut:** cut `0.30-0.45 s BEFORE` the first word of a new sentence (see `silencedetect` gaps), except on sound hits where the cut lands ON the hit.
* **Emphasis punch-in:** on the warning/key phrase cut from `CU -> ECU` (e.g. *"kabhi mat kholna"*) and push-in `1.03 -> 1.10`.
* **Physical-action word -> insert shot** (prop/POV): *dastak* -> door close-up with SFX hits ON the syllables; *jhanka* -> side peek (`1.7 s`) then POV through the crack (`1.9 s`).
* **Scene change:** `WIDE 1.5-2.2 s` establish, then `MCU`.
* **Reveal line (last line):** `ECU`, pupil shrink, sweat drop, BGM mute `0.4-0.7 s` BEFORE the final hit, `1-frame` flash `#E8E2D8 @ 35 %` + `+-7 px / 15 Hz` shake on the hit, then hold `0.3 s` and fade to black `0.7 s`.
* Typical 24 s short = `11-12` cuts: `OTS, CU, OTS(mirror), ECU, WIDE, INSERT, MCU, SIDE, POV, SIDE, ECU, black`.

### 7.5 Animation recipes (30 fps)
| Situation | Recipe |
| :--- | :--- |
| Speaking | viseme from audio (`min_viseme_hold = 3 f`); head nod `+0.9 deg` on energy; idle tilt `+-1.2 deg`, breathing `1.000 -> 1.012` / `3.2 s` |
| Listening | breathing + blink (`1h-3c-1h`, every `3.2-4.8 s`) + slow gaze shift; no mouth |
| Warning gesture (finger) | arm up `0.6 s` easeInOut (`upper -22 deg`, `fore +160 deg`, `hand_point`), hold, lower `0.6 s` |
| Fear ramp | brows `scared` / `worried`, eyelid `wide_shock`, pupil scale `1.0 -> 0.65` over `0.7 s`, `sweat_drop`, fists to chest (`fore -+128 deg`) |
| Knock hit | camera/BG shake `15 Hz`, amp `7 px`, decay `0.22 s`; flash only on the LAST / scariest hit |
| POV through crack | black frame + soft slit (`~80 px`), yard image drifts `1.12x` behind it (parallax), push-in `1.03 -> 1.10`, vignette `62 %` |
| Camera | ALWAYS `>= 1.03x` overscan; push-in ease-out `1.03 -> 1.09` (`1.13` on the final ECU) |

### 7.6 Captions (Z=130)
Devanagari `NotoSansDevanagari-Bold` (`assets/fonts/`), size `66`, **italic shear `0.20`**, white `#F5F2EB`, stroke `6 px #0C0A0A`, centre `y = 88 %`. ONE keyword per chunk in yellow **`#F5C542`** (the scariest noun/verb). Chunk = one breath group (between `silencedetect` gaps); fade `0.12 s`, visible from `-0.05 s` to `+0.15 s` around the audio chunk.

### 7.7 14-Parallel GitHub render
* The renderer is **stateless per frame** (all randomness seeded by frame index) so any frame range can be rendered alone: `python3 scripts/demo_teen_dastak.py --start A --end B --out part.mp4`.
* `.github/workflows/render-parallel.yml`: `14` matrix shards (`ceil(N / 14)` frames each, N = `round(duration * 30)`), each uploads `part_XX.mp4` (x264 `crf 16`, `-g 30`); a `merge` job concatenates (`-c copy`), muxes `build/mix.wav` (loudnorm `-14 LUFS`, AAC `192k`) and uploads `final.mp4`.
* Runners need: `ffmpeg`, `libraqm0`, `libfribidi0`, `pip install numpy opencv-python-headless pillow`. Characters/backgrounds are committed PNGs; no network at render time.
* Local fallback: `--all --procs 2`.

### 7.8 Placeholder-kit exception
`scripts/charkit.py` + `scripts/make_backgrounds.py` may draw **placeholder** parts/sets (same file names + grid, `metadata.json -> placeholder: true`) ONLY to test camera/cut/lip-sync/lighting. Final videos use AI-generated PNG parts (section 3). Swap = copy PNGs over the same paths; set `png_density` in `metadata.json` (placeholder = `2`, AI sheets at the 1024 grid = `1`).

---

## 8. Reference-Verified 2.5D Animation, Grounding & Literal Action Locks (V8.5 ADDITION)

> Directly extracted from frame-by-frame analysis of the target 2.5D Indian folklore horror reference video (`1000004147.mp4`).

### 8.1 2.5D Rendered Sets (Anti-Mismatch Background Lock)
* **Medium**: Build layered 2.5D vector/cutout architectural sets (BG sky/far wall `0.85x` parallax, MG room/courtyard/furniture `1.00x`, FG occluders like jali/window bars `1.18x`) that match character line weight (`#2B1E18`, `2.0–2.5 px` outer / `1.2–1.5 px` inner) and flat + 1-step gradient shading.
* **Surface Detail**: Matte plaster walls with `4–6%` monochrome noise, `12–18%` damp patches, `1.5 px` wall cracks, tiled floor grid lines (`10%`), and lived-in environmental props (clotheslines, matkas, swastik, wall clock, calendar, framed garlanded photo).
* **DOF Blur**: Wide `0–2 px` BG blur; Medium/OTS `6–10 px` BG + `7 px` FG blurred listener; CU/ECU `14–18 px` BG blur.

### 8.2 Strict Floor Grounding & Contact Shadows (Zero Floating)
* Every standing, walking, sitting, or kneeling character in Wide/Medium shots MUST lock `feet_y` to the set's exact floor plane (`y = 0.84–0.94 * H`).
* Render an elliptical contact shadow (`#0A0806`, `38%` opacity, `8 px` Gaussian blur, width `1.15x` foot stance) directly under the soles (Z-layer right above floor, below feet).
* Dropped props (glass, ticket, cup) must animate downward to `floor_y`, impact the floor plane, and shatter/rest ON the floor with contact shadow — never mid-air.

### 8.3 Character Anatomy, Side-Profile & Action Poses
* **Proportions**: `1:4.2` head-to-body (adults), `1:3.6` (children); eyes at `52%` head height, nose `68%`, mouth `80%`, ears `48–66%`.
* **Side-Profile Lock**: Side-view heads must have a true anatomical silhouette (forehead slope, brow ridge, nose bridge/tip, distinct upper/lower lip profile, defined chin/jawline, and cleanly seated hair crown with zero scalp gap).
* **Mandatory Pose & Rig Limits** (`%` from top-left of sprite):
  * `neck (50%, 90%) ±12°` | `shoulder (50%, 12%) -140°..+155°` | `elbow (50%, 10%) -135°..+15°` | `wrist (50%, 12%) ±45°` | `hip (50%, 8%) -95°..+45°` | `knee (50%, 10%) 0°..+115°`.
  * **Sitting Pose**: Bent hip (`-85°..-95°`) + bent knee (`+85°..+95°`), hips resting ON the bench/bed surface, feet grounded ON floor.
  * **Walk Cycle**: Stepped `12 fps` (on 2s) alternating leg stride + counter-swinging arms + subtle `±3 px` vertical bob, with held props (e.g., tea tray) parented to forearm/hand pivot.

### 8.4 Literal Action Staging & Dynamic Camera Variety
* **Show, Don't Tell**: Every physical action narrated in the script must be visually staged in sequence:
  * Opening bag -> pulling out ticket -> close-up insert of ticket.
  * Passing object -> macro hand-to-hand insert.
  * Entering with tea -> walking stride carrying tray with steaming glass.
  * Dropping glass -> low-angle floor-focused impact + radial shard & liquid spread on floor.
  * Flipping ticket -> hand turning ticket over -> cut to back-side wet ink reveal.
* **Camera Angles**: Mix POV peeking through jali/window bars, low-angle floor cameras, top-down desk/ground inserts, OTS 2-shots, subtle `2–4°` Dutch tilts on dread beats, and `1.00 -> 1.06` Ken Burns push-ins (`easeInOutSine`).

### 8.5 Reference Lighting & Anti-Sticker Blend Table
| Mood | Ambient Multiply | Rim Light (Post-Flip Screen) | Practical Glow | Vignette |
| :--- | :--- | :--- | :--- | :--- |
| **Night Courtyard** | `#0E1A33` @ `45%` | `#8FAAD8` (`2.5 px`) | Diya `#FF9D3B` (`48 px`, `55%`) | `45%` |
| **Night Indoor / Torch** | `#0B1018` @ `52%` | `#F0C98A` (`2.0 px`) | Torch cone `#F5CFA0` (`90 px`, `34%`) | `55%` |
| **Day Courtyard / Room** | `#3B2E22` @ `24%` | `#F2E4C6` (`1.5 px`) | Window `#FFF0D2` (`60 px`, `18%`) | `22%` |
| **Rain Horror Climax** | `#0C1628` @ `55%` | `#9FB5D6` (`3.0 px`) | Lightning `#E8F0FF` (`75%` Add, 2f) | `60%` |
| **Sunset Finale** | `#241418` @ `35%` | `#FFB36B` (`2.5 px`) | Fire `#FF7A24` (`110 px`, `65%`) | `30%` |
