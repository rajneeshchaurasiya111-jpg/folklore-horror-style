# HANDOFF.md — project ki current sthiti (har session ke end mein update karo)

_Last updated: 2026-12-12_

## 1. Project kya hai
Hindi folklore / horror 2D animated shorts (YouTube style). Kirdaar **AI image tool se bane transparent PNG parts** hain,
jinhe code se rig karke animate kiya jaata hai (cut-out puppet), blurred background ke upar, warm/dark grade, captions ke saath.
Pipeline spec: `SKILL.md` (v8.3, SyncToon: PIL + OpenCV + FFmpeg, 1920x1080, 30 fps).
Kirdaar-image guide (user ke liye): `docs/Master_Character_Generation_Rigging_Guide_V4.pdf`.

## 2. Target style (reference)
- Reference screenshot: `references/ref_family_in_bed_night.jpg` (raat, razai ke peeche 5 dare kirdaar, diya, neeli window light).
- Doosra reference (video, repo mein nahi): YouTube short "Do Baar Naam Pukare... To Jawab Mat Dena | Teesri Pukaar" by @ThelastWhisperrs.
- Style ke findings:
  - Kirdaar + background **AI-generated** lagte hain (painterly shading, jhurriyaan/daane, dhundhla DoF background, school wall par Hindi text).
  - Animation = cut-out rig (patli seedhi bazoo, alag mutthi, blink, saans, halka sir-tilt).
  - Code/editing se: dark overlay + vignette, window beam light, rim light, dhool ke kan, diya flicker, camera push-in/zoom,
    italic Devanagari captions with **peela keyword highlight**, flat-black silhouette scenes on sunset gradient.
- Dhyan: SKILL ka "flat-lit + 3px uniform outline" reference ke painterly texture se thoda zyada cartoon ban sakta hai ->
  prompts mein "subtle skin texture, wrinkles" jodo, par directional light/shadow source PNG mein bake mat karo.

## 3. Ab tak kya hua
- [x] `SKILL.md` v8.3 + PDF guide V4 user ne banaye (≈5 ghante) — is repo mein hain.
- [x] Prototype: `prototypes/family-night-scene/` — reference screenshot ka hand-coded SVG + Remotion version (sirf style demo;
      chehre/texture exact nahi, kyunki wo AI-art hai). Alag pipeline, final video isse nahi banegi.
- [x] Reference videos (2 screen recordings) frame-by-frame padhe -> `docs/Target_Reference_Style_Spec.md` (12-section spec + SKILL Block A/B). SKILL.md mein abhi merge NAHI kiya (user ki permission baaki).
- [x] SKILL.md v8.4: Section 7 (reference style numbers + custom character lock) merge hua; static-hold `<=8 s` (micro-motion ke saath), grain `<=1%` default faisle liye gaye — user badal sakta hai.
- [x] `scripts/measure_style.py` (11 metrics, top-2 gap) + `docs/STYLE_UPGRADE_PROTOCOL.md` (3 rounds + final critic).
- [ ] Kirdaar ki master reference image + 4 chroma-green sheets (user AI tool se banayega)
- [ ] Sheets se PNG parts kaatna + canvas grid par rakhna (`scripts/ingest_sheet.py`, `scripts/place_on_grid.py` — abhi likhe nahi)
- [ ] Background images (blurred sets) generate karna
- [ ] SyncToon / `engine.py` / `audio_kit.py` code repo mein dalna (abhi user ke paas hai, yahan nahi)
- [ ] Pehla chhota test scene -> `qa_rig_sheet.png` -> render

## 4. Faisle jo ho chuke (dobara mat poochho)
- Kirdaar 100% custom PNG kit; parametric/vector rigs se kirdaar draw nahi karna.
- 30 fps lock, 1920x1080.
- Pehle sirf **front** rig (head_M, aankhein, 2 eyelids, 2 brows, 3 mouths, neck, torso, bazoo, 3 haath). Side/back/head_L/R baad mein.
- Chroma green `#00FF00` par sheets; "transparent background" AI se mat maango.
- Heavy rendering GitHub Actions / Colab par; chat mein nahi.

## 5. Open sawaal
- Kaun sa image generator use ho raha hai? (consistent character ke liye reference-image edit wala tool chahiye)
- SyncToon + `engine.py` ka asli code kahan hai / kya repo mein jaayega?
- Voiceover: MiniMax / ElevenLabs? timestamps (CSV) ka format?

## 6. Next (user batayega)
1. GitHub push ho gaya (commit 37475fb). Ab har badlav push hoga.
2. Character parts: user AI tool se Master image + Sheet A/B banayega (prompts Claude likhega), phir `scripts/ingest_sheet.py`. Style abhi RENDER nahi hua — sirf measure + rules.
3. Audio side (BGM + SFX style) abhi measure nahi hua — reference audio extract karke spec banana.
4. `scripts/` pipeline code (SyncToon/engine.py repo mein nahi hai).
_Agent: pehle `CLAUDE.md` wala order padho, summary do, phir pucho._

## 7. Repo map
```
CLAUDE.md          agent ke liye padhne ka order + rules
HANDOFF.md         ye file (status)
SKILL.md           video-making rulebook v8.3
NEVER_REPEAT.md    permanent galtiyan
docs/              PDF guide
references/        reference screenshots
core/images/       characters/<id>/..., backgrounds, foreground_occluders, silhouettes
scripts/           pipeline scripts (abhi khaali)
audio/             voiceover / bgm (git mein bade files nahi)
prototypes/        purane experiments (family-night-scene)
out/               renders (git-ignored)
```
