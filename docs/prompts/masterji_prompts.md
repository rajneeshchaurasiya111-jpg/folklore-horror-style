# Masterji — copy-paste prompts (Master + Sheet A face + Sheet B body)

Source: `docs/Master_Character_Generation_Rigging_Guide_V4.pdf` Prompts 1–3, Masterji ke liye bhare gaye. Sheet C (side) / D (back) baad mein, jab A+B QA pass hon.
Kirdaar original rakha gaya hai (reference video ki copy nahi): gaon ka young school master, patla lamba chehra, gol patli glasses, indigo kurta, beige jhola strap, jeb mein lal pen.

## Step 1 — Swatch card (TARGET hex; Master approve hone ke baad image se eyedropper karke inhe overwrite karo)
| Part | Hex |
|---|---|
| skin_hex | `#C89A74` |
| hair_hex | `#1F1A17` |
| shirt_hex (indigo kurta) | `#3A4E88` |
| pants_hex (off-white pyjama, NOT pure white) | `#E6DFD1` |
| shoe_hex (chappal) | `#5A3E2B` |
| satchel strap | `#B8996A` |
| iris | `#3A2A20` |
| sclera / outline / shine dot | `#EAE4DE` / `#1E1714` / `#F5F2EB` |

Kapde hare nahi hain -> background `#00FF00` theek hai.

## Prompt 1 — Master reference (`reference_original.png`)
```
2D Indian folklore horror animation character, elongated oval face (1:1.45 ratio),
slim neck with subtle collar lines and soft chin shadow, uniform soft dark-brown
outlines (#1E1714, 3px outer silhouette / 1.5px inner details), subtle 2.5D
airbrushed cel shading (NOT flat vector, NOT 3D Pixar). Completely even front-flat
studio lighting with zero directional shadows or rim light. Full-body standing
straight facing camera, centered taking 75% of frame height, resting closed mouth,
calm eyes (#EAE4DE sclera, no pure white), wearing 26-year-old Indian village
schoolteacher "Masterji", neat short dark hair (#1F1A17), skin #C89A74, thin tall
build, round thin glasses with #1E1714 frame, indigo kurta #3A4E88 with small
chest pocket holding a red pen, diagonal beige cloth satchel strap #B8996A across
the chest, off-white pyjama #E6DFD1, simple brown chappals #5A3E2B. Solid flat
bright chroma-key green background (#00FF00), zero floor shadow, no text.
```

## Prompt 2 — Sheet A: face (Master image upload karo)
```
Using the uploaded reference character image, generate a clean 1536x1024 2D
animation parts sheet on a solid flat Chroma-Key Green (#00FF00) background (zero
shadows, even flat lighting, uniform #1E1714 3px outlines). Lock exact colors:
skin=#C89A74, hair=#1F1A17, sclera=#EAE4DE. Arrange cleanly separated with
wide green spacing:
1) Three combined Head+Hair+Ears heads with resting closed lip and COMPLETELY
EMPTY eye-sockets (NO eyeballs, NO eyebrows, NO glasses): head_M (front), head_L
(subtle 12-degree turn left), head_R (subtle 12-degree turn right).
2) Eye pair (eye_blank #EAE4DE sclera + separate eye_ball irises #3A2A20 with 2px
#F5F2EB shine dot).
3) 4 eyelid pairs in exact #C89A74 with borderless outer edges (neutral, half-
closed, fully closed blink, wide shock) + 4 eyebrow pairs (neutral, worried,
angry, scared).
4) 3 mouth overlays on borderless opaque #C89A74 backing patches: mouth_open
(Aa), mouth_half (Ee), mouth_o (Oo), plus a translucent tear_streak.
5) Round thin glasses as a SEPARATE piece (front view, #1E1714 frame, lenses filled
solid #00FF00 so they key out).
```

## Prompt 3 — Sheet B: body (Master image upload karo)
```
Using the uploaded reference character image, generate a single Locked-Scale
1536x1024 body parts sheet on a solid flat Chroma-Key Green (#00FF00) background
(zero shadows, even flat lighting, identical scale and #1E1714 3px outer
outlines). Lock exact colors: skin=#C89A74, shirt=#3A4E88, pants=#E6DFD1,
shoes=#5A3E2B. Arrange cleanly separated:
- neck (borderless open top and bottom edges)
- torso (indigo kurta with chest pocket + red pen and diagonal beige satchel strap
  #B8996A drawn ON the torso, smooth empty shoulder sockets, NO arms attached)
- upper arm, lower arm, upper leg, lower leg, and footwear
- 5 expressive hands: relaxed, open talking, pointing, tense fist, and covering-
  mouth pose.
CRITICAL JOINT RULE: Keep #1E1714 outline ONLY on outer silhouette edges. Leave
every inner 18px rounded joint overlap dome (shoulder, elbow, wrist, hip, knee,
ankle) COMPLETELY BORDERLESS with pure matching fill color.
```

## QA gate (har sheet ke baad, 4/4 pass tabhi aage)
1. Background 100% solid `#00FF00`, koi shadow/checkerboard nahi.
2. Outline `#1E1714` 3 px uniform, koi baked directional light/rim nahi.
3. Inner joints borderless, teeno heads ke eye-sockets bilkul khaali (aur glasses sir par nahi).
4. Eyelids / mouth patches / neck / hands ka rang `skin_hex` se seam-free match.

## Workflow
1. Prompt 1 -> Master image ban jaaye, pasand aaye -> hex eyedropper se confirm.
2. Master upload karke Prompt 2, phir Prompt 3. QA 4/4.
3. Sheet A + Sheet B yahan chat mein bhejo (ya `core/images/characters/masterji/sheets/`). Phir main `scripts/ingest_sheet.py` / `place_on_grid.py` real sheet par test karke likhunga.
Tip: AI kabhi parts ki ginti ya jagah galat kar deta hai; 2–3 baar generate karo aur sabse saaf wali lo.
