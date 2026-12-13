# LIGHTING skill
Reference [V]: ref2_1 night room: cold blue ambient (moonlight through window), warm accent from doorway, characters lit evenly cool-blue with soft glow halo (rim). Phone/TV shots: single emissive source lights faces/room cyan-white; rest near black.
## Measured [M]
- Night interior: luma 36-76, vignette (corner/centre) 0.15-0.46, sat 99-136. DEMO fails when luma <30 or >80 or vignette outside 0.15-0.65.
## Rules
1. Pick ONE mood per scene and ONE key source: MOONLIGHT (blue #44528f ambient, key from window side), LANTERN/DIYA (amber, hue ~20°, light shafts), SCREEN (cyan-white, face-only), DAY (neutral warm).
2. Ambient multiply on BG and characters with the SAME colour; no character brighter than BG unless it is the emissive source.
3. Emissive objects get additive glow (gaussian sigma 20-40, alpha 0.35) and the surfaces facing them get a coloured edge light (rim 2-3 px).
4. Warm-vs-cool contrast: doorway/lamp warm against blue room = depth cue. Use 1 warm accent max per shot.
5. Characters: outer soft glow halo 6-10 px, alpha 0.25 in focus shots (ref2_2 right figure); none on blurred background characters.
6. Flicker only at supernatural beats (screen/phone flash 1-3 frames), not constant.
7. Vignette strength per mood: night 0.25-0.45 corner/centre; never below 0.15 (pure black corners).
8. Grade per mood, not one global hue (ref1 amber hue≈20, ref2 blue night). Do NOT push every scene yellow (DEMO hue 29 was wrong for night).
