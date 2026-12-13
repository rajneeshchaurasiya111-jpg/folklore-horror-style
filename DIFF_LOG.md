# DIFF_LOG — Reference vs Demo (measured, 2026-12-13)
Reference = Screen_Recording_20261212_082918.mp4 (content area 1280x720, playing part ~10.8-36.8 s). Demo = teen_dastak_demo.mp4 (1080p30, 24.4 s).
Scripts: `scripts/analyze_common.py`, `scripts/analyze_stats.py`. Label: [M]=measured, [V]=seen by eye on frames/screenshots, [N]=not measurable here.

## Measured numbers
| Item | Reference | Demo | Verdict |
|---|---|---|---|
| Cuts [M] | 6 in ~26 s: 11.53*, 17.47, 19.00, 22.77, 28.93, 32.63 (*11.53 = UI overlay, not a cut: ORB inliers 333, scale 1.0008) | 12 in 24.4 s (2.77, 5.20, 7.30, 9.07, 10.97, 12.97, 14.67, 16.40, 18.37, 20.17, 23.00, 23.30) | Demo cuts ~2x too often. Ref avg shot ~4.3 s, holds up to 6 s |
| Motion between cuts (mean frame diff, gray) [M] | 0.04-0.3 | 0.34-1.8 (peak 6.7 at end) | Demo is 4-8x busier (grain+dust+shake+push). Ref is nearly still |
| Push-in per shot, first->last frame scale [M] | 1.023-1.059 over 1.4-6 s (e.g. 22.85-28.85: 1.059 in 6 s = ~1%/s) | 1.031-1.060 over 1.5-2.5 s (~2%/s); S8 (20.25-23.2) 1.093 | Direction right, speed ~2x too fast. Slow to ~1%/s |
| Ref animation rate [M] | frozen 0.00 diff in s2-10 (paused); rest is low-diff, i.e. mostly held stills | continuous | Ref = still image + slow camera, not constant motion |
| Saturation (HSV S mean) [M] | 146 | 137 (yard 114) | Demo daytime yard too grey |
| Luma mean / contrast std [M] | 68.5 / 41.9 | 61.4 / 35.7 (yard 95 luma, night room 40) | Demo night room too dark+flat, yard too bright |
| Dominant hue (cv2 0-179) [M] | 19.9 (orange-amber) | 29.1 (yellow-green) | Demo grade shifted yellow/green; ref is warm orange |
| Vignette (corner/center luma) [M] | 0.52 (0.48-0.63) | 0.31 (end 0.24) | Demo vignette ~2x too heavy |
| Sharpness (Laplacian mean) [M] | 5.2 | 5.5 | Similar |
| HF noise/grain [M] | 8.5 | 9.2 (yard 10.9) | Slightly high; reduce grain in yard |
| Caption box [M] | y 0.858-0.92, width 0.14-0.35 of frame (short, 1-3 words/line) | y 0.844-0.906, width up to 0.78 | Demo caption too wide (long line), slightly too high. Ref uses short chunks |
| Loudness [M] (ref 11-36 s) | -20.1 LUFS, peak -2.9 dBFS | -15.1 LUFS, peak -0.9 | Demo ~5 LU louder (ref is YouTube-normalised; our -14 target is fine for upload, but peak -0.9 too hot: use -1.5 TP) |
| Spectrum [M] (% energy <100 / 100-500 / 500-2k / 2k-8k Hz) | 34 / 52 / 8.5 / 4.8 | 65 / 24 / 8.5 / 1.8 | Demo has too much sub-100 Hz (drone) and too little 100-500 (voice body) and >2k (air) |
| Dynamics [M] | RMS p10/p50/p95 -24.6/-19.3/-15.5 dB; quiet <-50 dB: 3.8% | -18.0/-13.7/-9.6; quiet 0% | Demo has no real silence; ref has pauses |

## Errors list (D#) and fix
- D1 Cut cadence 2x too fast → SKILL 7.4: min shot 3 s, normal 4-6 s, only knock/twist shots may be <1.5 s. Merge S2a/S2b etc.
- D2 Too much constant motion → remove always-on dust drift/shake outside horror beats; hold shots still; grain amplitude down ~15%.
- D3 Push-in speed ~2%/s → target 1%/s (end scale 1.04-1.06 over 4-6 s).
- D4 Colour: hue 29 vs 20, vignette 0.31 vs 0.52 → warm-amber grade (shift hue toward orange), vignette strength about half. Night room luma up to ~60, contrast std ~40; yard luma down, saturation up.
- D5 Caption: short 1-3 word chunks, y centre ~0.89, narrower. Italic vs upright: the 2 user screenshots show upright; screen recording italic [V] → [N] decide with user, default upright.
- D6 Audio: reduce <100 Hz drone (-6 dB), add voice-body/air EQ, leave real pauses, true peak -1.5.
- D7 [V] Characters: demo is flat cartoon placeholder; ref has painterly texture, wrinkles, glasses, tear streak. Only fixable with real AI-generated part sheets (user's PDF guide). No code fix.
- D8 [V] Wide set (screenshot 2): ref has lantern with light shafts, barred window+moon, calendar, bookshelf, chalkboard, hanging bag, rug, perspective plank floor, blurred foreground bed. Demo backgrounds are sparse. → SKILL: set-dressing checklist (min 6 props in WIDE), foreground blur prop layer, lantern warm-light with shafts preset.
- D9 [V] Missing rig poses: seated hugging knees; crying (tear FX); glasses layer; silhouette-lineup scene (ref 33-36 s). → add poses/presets.
- D10 [V] Ref 2-shot (11-17 s) composes two characters side by side facing camera; our OTS rule differs. Keep OTS only for dialogue; allow 2-shot hold.
- D11 [N] Lip-sync accuracy, exact animation timing of ref parts (ref is held stills, so likely none) — not measurable from video.
- D12 [N] Whether ref head sizes match our fractions: eyeballed old man ~45%→65% of frame height; no skin-segmentation measure done.

## Correction + ref2 (2026-12-13)
- D4 'warm hue' sirf ref1 (lantern/amber) par lagta hai. ref2 (family night, phone shots) blue-night hai: palette navy/blue + maroon/pink accents. Hue per-mood hona chahiye (skills/LIGHTING.md).
- ref2 recording (24.4 s) [M]: 8 cuts (avg shot 2.7 s), between-cut motion 0.04, luma 36, std 29, vignette 0.36, sat 124. DEMO: 14 cuts (1.6 s), motion 0.30 -> D1/D2 confirm.
- ref2 [V]: back-view OTS exists (man at TV), phone UI / lock-screen assets, glow halo on in-focus characters, DoF on others.

## Correction after FULL reference (677 s, 1280x720) — 2026-12-13
Earlier numbers came from a 26 s sample; full video changes them (scripts/analyze_full.py, scripts/qa_check.py):
- D1 cuts: ref avg 3.15 s / median 2.83 (214 cuts). Demo v1 1.74 → v2 2.22 (9-10 shots). Better, still a bit fast (2.44 vs 2.6-4.0 gate). OPEN.
- D2 motion: WRONG earlier. Same-unit (12 fps) between-cut motion ref 0.44 vs demo 0.42 → equal. No fix needed.
- D3 push-in: WRONG earlier. Ref median 1.9 %/s; demo v2 1.93 %/s → matches.
- D5 caption: ref width median 0.22 (p90 0.29), y 0.854-0.922. Demo v2: chunks width median 0.15 (p90 0.19), y 0.844-0.905 → narrow OK; top slightly high. Italic vs upright still open; ref chunks stay ~4 s, ours follow voice (0.8 s) — open.
- D6 audio: ref -14.5 LUFS, TP -2.4, bands 13.5/52.9/19.4/14.2. Demo v2 mastered -14.3 LUFS, TP -1.9, bands 30.5/47.8/16.9/4.9 (v1 65/24/8.5/1.8). Sub-100 still high, >2k thin → OPEN (better SFX/air).

## v3 (2026-12-13) vs NEW reference raat_ko_jhaadu_part3 (1196 s)
- Ref cuts avg 3.57 s / median 2.92; push-in median 3.0 %/s; palette/vignette (0.43) in skills/STYLE_JHAADU.md. Demo v3: avg 2.44 s (still FAIL vs gate 2.6), vignette 0.30, luma 61.6, sat 125 → in range.
- Fixed vs v2: backgrounds now 15+ props + plaster texture (bg_detail.py); faces v2 (blush, jhumka, nath, lash line, glossy iris).
- OPEN: back-view OTS blob; body style (outline vs outline-less); rule banner caption; rangoli/kitchen sets; ingest of real AI parts.
