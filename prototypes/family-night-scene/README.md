# Family Night Scene (2D, Remotion + SVG)

Reference image ka exact scene: raat ka kamra, razai ke peeche 5 dare hue kirdaar, ghadi, frame, khidki ki neeli roshni, diya.

## Render karna
```
npm install
npm run still      # out/scene.png  (1280x720, frame 0)
npm run video      # out/scene.mp4  (5 sec: saans, palak jhapakna, diya ki lau, bete ka kaampna)
npm run studio     # live edit
npm run preview    # bina Chrome ke turant PNG (rsvg-convert chahiye)
```
Pehli baar Remotion Chrome download karta hai. Agar network block ho to:
`npx remotion still src/index.ts Scene out/scene.png --browser-executable="/path/to/chrome"`

## Kahan kya badalna hai (src/FamilyNightScene.tsx)
- `Room`  : deewar, khidki, ghadi, frame, darwaza, headboard
- `Father / Mother / Grandma / Girl / Boy` : har kirdaar alag component (rang, baal, kapde)
- `Quilt` : PALETTE aur cw/rh se patch ka size
- `Diya`  : lau ki flicker
- Light   : defs me gradients (`night`, `beam`, `winGlow`, `warm`, `vig`), `rim` filter = kinaare ki chamak, `desat` = saturation
- Coordinates reference screenshot ke hain, isliye side-by-side compare asaan hai.
