# Target Reference Style Spec — "Teesri Pukaar" (@ThelastWhisperrs)

Source: 2 screen recordings (8.6 s night-exterior clip, 36.8 s school-wall clip) + 3 screenshots (night room, student CU, 2-shot).
Gemini-prompt format (12 sections). Sab values **1280x720 content area** par naape gaye (recording 1600x720 hai, dono taraf 160 px black pillar). **1080p ke liye x1.5.**

Tags: **[M]** = frame se pixel/time naapa gaya · **[E]** = aankh se andaaza (eyedropper/zoom se confirm karna) · **[S]** = SKILL.md v8.3 ka existing rule.
Limit: screen recording hai (YouTube UI overlay, recompressed) -> source fps, exact outline px, blink timing yahan se exact nahi nikal sakte.

---

## 1. Overall visual style & pipeline
- Medium: **2.5D cut-out puppet** (AI-painted character parts + painterly blurred BG), 16:9. Source recording 1280x720 [M]; target 1920x1080 / 30 fps [S].
- Mood: dark, warm-amber (day-dusk school wall) ya cold-teal (night field); heavy vignette; low-key.
- Grain: local noise std **0.4–0.8 / 255 (~0.3%)** [M] -> grain lagbhag nahi; SKILL ka `2–4% film grain` is reference se zyada hai -> **1% par rakho**.
- DO NOT USE: pure `#000000` fills (siwaye silhouette ground), neon rim, flat-white sclera, hard 3D shading, parametric vector kirdaar [S], bright high-key lighting, outline > 3 px @1080.

## 2. Colour palette & lighting blueprint
| Scene | Ambient / BG hex | Key light | Rim / edge | Practical glow | Shadow | Vignette (corner÷center luminance) |
|---|---|---|---|---|---|---|
| **A. Night exterior (field, moon)** | sky top `#00010A`, horizon `#03283D`, field `#293D47` [M] | Moon, top-right (≈ 330°), cool `#B2BCC1` core, halo `#3F5666` [M] | cool blue-white soft rim on right of head/shoulder [E], ~3 px @1080 | Moon disc ≈ 62 px dia @720p + halo ≈ 180 px, Screen ≈ 35% [E] | Soft airbrush, tint `#0A1220`, ~50% [E] | **0.25** [M] -> ~75% darkening corners |
| **B. Warm school wall (dusk)** | wall `#5B3B2F` (vignetted) peak `#CC9060` (p98), lower band `#3D1913`, dark window `#010101` [M] | Warm orange from front-right, soft diagonal beam from top-left on 2-shot [E] | warm orange soft rim, ~3 px [E] | Subtle wall bloom, dust specks | Soft airbrush; skin shadow `#82402C` [M] | **0.43–0.60** [M] |
| **C. Night room (lantern + moon window)** | cool teal-grey wall, olive/teal 2-tone dado [E] | Lantern warm `~#FFAE42` [E] (bhi SKILL Mood 4) + moon via barred window | warm on lantern side | Lantern bloom ~48 px, Screen ~35–45% [E] | Dark, warm-tinted floor beam | strong [E] |
| **D. Sunset silhouette** | sky top `#29111F`, mid `#9E614A`, core `#E5B483`, ground `#0C0100` [M] | Backlight (sun behind) | none | Gradient core glow | Flat silhouette `#662915`→`#0C0100` [M] | **0.13** [M] |

Gradient-ordering: V-shaped warm gradient (top dark plum -> orange core -> near-black ground).

## 3. Reference character design & anatomy lock
- Proportion [E]: **lambe patle** — head ≈ 1/6.5–1/7 body, **lambi gardan** (CU mein gardan ≈ 22% head height), narrow shoulders, long oval face, pointed chin.
- Outline [E]: patli, **tinted-dark** line (night: `#171723` [M, darkest 4%], warm: `#120000` [M]) ≈ 2 px @720p ≈ **3 px @1080**; inner lines (jhurriyaan, nose, lips) ≈ 1–1.5 px @1080.
- Shading [E]: base fill + 1 soft airbrush shadow step (~20–30%) + painterly texture; skin freckle/age specks (old man) 2–3 px dots.
- Skin: Master (student) night `#836D7A` (moon-cheek) [M]; Kaka warm cheek lit `#A65431`, shadow `#82402C`, moustache `#AA6649` [M].
- Clothing: minimal folds, saturated blue kurta (night lit `#364F8F`, shade `#203564` [M]); Kaka dark brown kurta `#3D221B` [M], white-grey cap/moustache.

## 4. Custom character deep analysis & PNG kit
- Identity (masterji) [E]: round glasses ring ≈ 43–45% of head width; eyes ≈ 53% down head; brows ≈ 12% above eye line; ears at eye-nose level; ruler sash (`~#C9A56E`) + red pen in pocket as identity marks.
- Kit **SKILL.md v8.3 ka hi follow karo** (head_L/M/R with empty sockets, eye_blank/ball, eyelids, eyebrows, lips_overlay, hands). Gemini ki flat list (`eyes_neutral.png` etc.) use **mat** karo — SKILL ke saath conflict karti hai.
- Anti-sticker: Multiply tint + weighted 4-pass lighting = SKILL 2.3 (Mood 4/5 night, Mood 2 dusk). Reference mein rim cool/warm soft hai, hard nahi.

## 5. Lip-sync & speech
- Dikha hua [E]: mouth ke 3–4 simple shapes (closed, small-O, open + tongue pink `~#D9747A`), simple swap, jaw movement nahi. Lip-sync ka exact timing screen recording se nahi naapa.
- Hold: SKILL ka `min_viseme_hold = 3 f @30fps` [S] reference ke saath consistent.

## 6. Facial expressions & micro-animation
- Fear/sad: brows andar se upar (worried), aankhein half-lidded, **moist eye highlight + single tear streak** (screenshot: 1 pixel-wide pale `~#D8D4E0` line, ~3 px) [E].
- **Expression change = tween ≈ 11 frames @30 fps (~370 ms)** [M, v1 frame 19–30], instant pop nahi.
- Pupils side-glance (head fixed, eyes move) night clip mein baar baar [M].

## 7. Body animation, rig pivots, Z-order
- Effective rate: screen recording se source fps recover nahi hota. v2 ke static hold mein diff har **3rd sampled frame (≈20 Hz)** par ek chhota change [M] = dust/light flicker; characters lagbhag **still + micro-motion** [M: 97% frames unchanged @60 fps].
- Motion type: cut-out puppet + slow camera. Pivots/limits: SKILL 3.1/4.2 hi (neck `[0.50,0.92]`, tilt ±7°). Reference mein head tilt ±2–4° dikha [E].
- Z-order: BG -> MG -> character -> dust -> vignette -> captions [S] jaisa hi.

## 8. Environment & grounding
- BG blur: night field + school wall dono **heavily blurred ≈ 14–18 px @1080** [E] (CU), Hindi signboard text (`शिक्षार्थ आइए, सेवार्थ जाइए`, red `~#7A2A20`) blurred but readable [M].
- Light beam: soft diagonal shaft top-left, ~15% [E]; floor beam on night room.
- Ground shadow sirf wide shots mein [S].

## 9. Camera, framing, transitions
- Shots [M, ±0.5 s kyunki 1 fps sampling]: v2 = **2-shot 0–~16.5 s** (long static), student CU ~16.5–~18.5 s, Kaka CU ~18.5–32.6 s (hard cut at **32.63 s** [M] to silhouette). v1 = student CU 0–~7.1 s, hard cut to entity+book insert.
- **Average shot ≈ 7.6 s** (6 shots / 45.4 s) — SKILL ka "≤3 s static hold" reference se alag hai. **Decision chahiye** (neeche).
- Push-in: Kaka CU par scale **+1.96% in 2.2 s, +3.5% in 2.8 s ≈ +1.0%/s** [M] -> SKILL ka `1.00→1.06 in 4–6 s` match karta hai.
- Framing [E]: student CU = sir ≈ 51% frame height (60→430 of 720 px) [M]; Kaka CU sir frame se bhi bada (cap crop hota hai); 2-shot mein kirdaar ≈ 80–90% height; silhouettes ≈ 35% height.
- Cuts: **hard cuts** [M]; koi crossfade nahi dikha.

## 10. Grading, post-FX, typography
- Black level: crushed (`#000000` window/ground) lekin sky `#00010A`. Saturation: moderate-high warm scenes, low-mid night. Chromatic aberration: nahi.
- Dust specks 2–3 px warm `~#E8B070` slow drift [E]; fog layer on night field (low contrast, ~20%).
- **Captions** [M]: rows **85.8%–92.9%** of height (SKILL 84–93 ✔), centered; white `#FFFCF0`, **keyword highlight `#FDD341`**; narration = upright bold Devanagari, dialogue = **italic with “ ” quotes**; dark soft shadow/stroke ~2 px [E]; text line ≈ 51 px @720p ≈ 77 px @1080 (matra samet).
- Entry/exit: instant swap (no fade) [E].

## 11. Audio-visual sync
- Voiceover-led, low drone; silence/pause before reveal (entity hard-cut at ~7.1 s) [E]. Exact dB/gaps: audio extract nahi kiya — chahiye to alag se naapunga.

## 12. SKILL.md lock blocks

### Block A — `## Target Reference Style Spec`
- Frame 1920x1080 @30 fps; sab pixel values 720p-reference ×1.5.
- Vignette strength by mood: **night exterior 75%, warm dusk 40–57%, sunset silhouette 87%** (corner÷center luminance 0.25 / 0.43–0.60 / 0.13).
- Night sky `#00010A→#03283D`; field `#293D47`; moon `#B2BCC1`, halo `#3F5666`, key top-right ≈330°.
- Warm wall: p98 `#CC9060`, mid `#5B3B2F`, dado `#3D1913`; skin lit `#A65431` / shadow `#82402C`.
- Silhouette scene: `#29111F → #9E614A → #E5B483`, ground `#0C0100`, figures `#662915→#0C0100`.
- BG blur 14–18 px (CU/MCU), 0–2 px wide [S].
- Outline tinted-dark, 3 px outer / 1.5 px inner @1080 (hex `#1E1714` source, scene grade tints it).
- Shading: 1 soft airbrush step 20–30%, no hard cel.
- Grain ≤1%; dust 2–3 px, drift slow.
- Camera push-in +1.0 %/s (1.00→1.06 over 5–6 s); hard cuts only.
- Expression tween 11 frames (~370 ms); blink/idle SKILL 4.1.
- Captions y 85.8–92.9%, white `#FFFCF0`, highlight `#FDD341`, narration upright / dialogue italic + quotes.
- Tear fx: 3 px pale streak `#D8D4E0` single line.

### Block B — `## Custom Character Lock & Asset Registry` (template, SKILL v8.3 structure)
- Path: `core/images/characters/<id>/{front,side,back}/...`, grids 1024x2048 body / 1024x1024 head [S].
- masterji palette (reference se): shirt lit `#364F8F` / shade `#203564`, ruler sash `~#C9A56E` [E], night skin `#836D7A` (grade ke baad). **Source PNG skin_hex flat-lit alag rakho** — grade code se aayega.
- kaka palette: skin lit `#A65431`, shade `#82402C`, moustache/cap grey-white, kurta `#3D221B`.
- Lighting blend: Night Exterior Multiply `#081024` @65% / Dusk `#3C2218` @32% [S]; rim ≈3 px, soft.
- Pivots/Z-stack: SKILL 3.1 & 4.2 (change nahi).

---

## Reference vs SKILL.md v8.3 — gaps (user decision)
1. **Static hold:** reference ~7.6 s average shot (2-shot ~16 s, Kaka CU ~14 s), SKILL `≤3 s`. Rakhna hai ya relax karna?
2. **Texture:** reference painterly (AI-art); SKILL flat-lit PNG. Prompts mein "subtle skin texture" hi sahi, light bake mat karo (HANDOFF note).
3. **Outline colour:** reference scene-tinted; SKILL fixed `#1E1714` + night Multiply — kaafi close.
4. **Grain:** reference ~0.3%, SKILL 2–4% -> ghatane ka suggestion.
5. **Hard cuts only** reference mein; SKILL double-exposure nahi bolta, ok.
