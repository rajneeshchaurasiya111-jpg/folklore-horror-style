# HANDOFF.md — project ki current sthiti (har session ke end mein update karo)

_Last updated: 2026-12-12 (demo "Teen Dastak" render ho chuka)_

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
- [x] `SKILL.md` v8.3 + PDF guide V4 (user ne banaye). **v8.4 = Section 7 jodi gayi** (front/side/back kab, OTS blurred back-view, cut timing, animation recipes, captions, 14-parallel render).
- [x] **Demo "Teen Dastak" (24.4 s)** ban gaya: placeholder kirdaar (kishan = narrator, dadi) + 4 placeholder backgrounds + asli voiceover + lip-sync + 4-pass lighting + captions + synth SFX/BGM mix.
      Output: `out/teen_dastak_demo.mp4` (git-ignored; chat mein bheja gaya). Shot list: `shots/teen_dastak_shotlist.md`.
- [x] Renderer: `scripts/synctoon_lite.py` (rig + lighting), `scripts/demo_teen_dastak.py` (shots/captions/camera/post), `scripts/audioprep.py` (lip-sync), `scripts/mix_audio.py`.
- [x] Placeholder art: `scripts/charkit.py`, `scripts/make_backgrounds.py` -> `core/images/...` (skill ke naam + grid par; `png_density: 2`).
- [x] `.github/workflows/render-parallel.yml` — 14 shards + merge + mux (**abhi Actions par chalaya nahi / untested**).
- [x] Purana prototype: `prototypes/family-night-scene/` (Remotion SVG, sirf style demo).
- [ ] Asli kirdaar: AI image tool se master + 4 chroma-green sheets (prompts repo mein `docs/` / alag commit mein).
- [ ] `ingest_sheet.py` + `place_on_grid.py` (sheet -> parts -> canvas) — abhi likhe nahi.
- [ ] Reference video vs demo ka detailed difference analysis (user ne kaha baad mein).
- [ ] Demo ki kamiyan: kirdaar cartoon/placeholder hain (reference painterly AI-art hai), lip-sync energy-based hai (ElevenLabs timestamps nahi), `head_L/R` nahi, legs static.

## Demo chalana
```
python3 scripts/charkit.py && python3 scripts/make_backgrounds.py        # placeholder art (zaroorat par)
python3 scripts/audioprep.py audio/voice_teen_dastak.mp3 build/lipsync.json
python3 scripts/mix_audio.py audio/voice_teen_dastak.mp3 build/mix.wav 24.4
python3 scripts/demo_teen_dastak.py --stills 40,300,462                  # sirf stills
python3 scripts/demo_teen_dastak.py --all --procs 2 --out out/video_silent.mp4   # ~2 min (2 CPU)
```
Deps: python3, numpy, opencv-python-headless, pillow(+raqm), ffmpeg, rsvg-convert (sirf art generate ke liye).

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
2. USER: `docs/prompts/masterji_prompts.md` se Master + Sheet A/B banaye aur chat mein bheje -> Claude `scripts/ingest_sheet.py` real sheet par likhe/test kare. SVG kit abhi nahi (user ne mana kiya). Style abhi RENDER nahi hua — sirf measure + rules.
3. Audio side (BGM + SFX style) abhi measure nahi hua — reference audio extract karke spec banana.
4. `scripts/` pipeline code (SyncToon/engine.py repo mein nahi hai).
_Agent: pehle `CLAUDE.md` wala order padho, summary do, phir pucho._

## 8. Master checklist — kya baaki hai (2026-12-12)
**A. Visual style (reference copy)**
- [x] Reference naapa: palette, vignette, grain, camera, captions, shot flow (`docs/Target_Reference_Style_Spec.md`, SKILL §7)
- [ ] [E] values confirm (eyedropper): outline px, glow/bloom radius, kirdaar proportions, night-room (lantern) scene numbers
- [ ] Face-shading depth, tear/sweat fx, expression sprites ke numbers
- [ ] 2nd reference: Gemini report (Dadi/Nikhil, 11:50, 148 shots) Sections 4–8 poori mangwa ke spec mein jodna
- [ ] Style CODE: grade/vignette/grain/DoF blur, dust, light beam, captions renderer (libraqm, italic quotes, `#FDD341` highlight)
- [ ] Pehla test scene RENDER -> `measure_style.py` vs reference -> Round 1/2/3 (`docs/STYLE_UPGRADE_PROTOCOL.md`)
- [ ] Hard gates G1–G4 ka code
**B. Audio (BGM + SFX style) — abhi 0% measure hua**
- [ ] Reference audio extract: loudness (LUFS), BGM drone, silence gaps pehle reveal, SFX list + timing
- [ ] `audio_kit.py` (repo mein nahi), ducking, stings
**C. Characters**
- [x] Masterji prompts tayyar: `docs/prompts/masterji_prompts.md` (Master + Sheet A face + Sheet B body, target hex). User ko AI tool se images banani hain.
- [ ] Masterji: Master image + Sheet A/B generate (USER) -> phir ingest scripts
- [ ] Kaka: prompts (Masterji ke baad)
- [ ] `scripts/ingest_sheet.py`, `scripts/place_on_grid.py`, `metadata.json`
- [ ] User ki request: SVG/HTML se character parts AUTHOR karna (export -> PNG parts). **Confirm chahiye**: SKILL "Hard Engine Override" render-time par parametric rigs mana karta hai; SVG->PNG export us rule se takraata nahi, par SKILL.md abhi badla nahi gaya.
**D. Pipeline (script -> video)**
- [ ] SyncToon / `engine.py` code repo mein dalna (user ke paas hai)
- [ ] Script input format + shot planner + timeline CSV (voiceover tool: MiniMax/ElevenLabs? decide)
- [ ] Lip-sync, blink, 3-frame debounce code; `qa_rig_sheet.png`
- [ ] GitHub Actions: `render-stills.yml` (2-min contact sheet), `render-parallel.yml` (full 1080p)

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


## Update 2026-12-13 — DIFF_LOG
Measured comparison ref vs demo done: see `DIFF_LOG.md` (D1-D12). Next: apply D1-D6 to demo script (cuts, motion, push speed, grade, caption, audio) and re-render; D7-D9 need real art + new presets; D5 ask user upright vs italic.

## Update 2026-12-13 (2) — skills/ + QA gate
Added `skills/` (BACKGROUND, LIGHTING, SHADOW, CHARACTER_STYLE, QA_GATE), `scripts/qa_check.py`, `references/style_ref2/`. User wants ref2 style: detailed layered backgrounds (10+ props), hard cel shadows, glow halo, DoF, AI-made character/bg assets (no drawing). Next: user generates master character + part sheets & room layers with AI tool (prompts in skills/CHARACTER_STYLE.md); then write ingest_sheet.py + layered-BG support in synctoon_lite; fix D1-D6 and re-render; run qa_check.

## Update 2026-12-13 (3) — v2 demo (cuts/caption/audio)
Full ref analysed (analyze_full.py). demo_teen_dastak.py v2: 9 shots, push-in ~1.9%/s, narrow caption chunks (split_caps); mix_audio.py retuned + master_audio.py (-14 LUFS, TP -2). out/teen_dastak_demo_v2.mp4 (not committed). OPEN: avg shot 2.2-2.4 vs 3.15; sub-100Hz heavy/thin highs; caption italic vs upright + hold time; real AI characters/backgrounds (skills/CHARACTER_STYLE.md); ingest_sheet.py; 14-shard workflow untested (TP changed to -2.0). User notes PDF in docs/, Gemini analysis prompt in prompts/.

## Update 2026-12-13 (4) — reference video added
Added reference video `references/raat_ko_jhaadu_part3.mp4` (58.5 MB, 720p — "Raat Ko Jhaadu Mat Lagana Part 3") with `!references/*.mp4` exception in `.gitignore`. Next: same open items as Update (3) above.

## Update 2026-12-13 (4) — v3 + new reference
User added references/raat_ko_jhaadu_part3.mp4 (the level they want). Skills: skills/STYLE_JHAADU.md. User's SKILL.md has V8.5 section 8 (synced). Conflict note: SKILL.md §7 'avg shot ~7.6 s, no hard cel shadows, grain<=1%' came from a 26 s sample; full-video numbers (3.15 s / 3.57 s avg) win. v3 demo: out/teen_dastak_demo_v3.mp4 (not committed). Next: fix back-view blob, top rule-banner caption, more sets (rangoli, kitchen), decide outline vs outline-less bodies; ask user which.
