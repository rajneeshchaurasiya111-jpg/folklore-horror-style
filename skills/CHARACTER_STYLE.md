# CHARACTER_STYLE skill + how the reference characters were (probably) made
## Honest answer [V, not provable]
- Same faces, outfits, jewellery appear identical and crisp in WIDE (ref2_1) and big CU (ref2_3/4), with uniform thin outlines and hard flat shadows → they are **one designed set of layered 2D assets** (vector-style or very high-res raster) reused at different scales and rigged cut-out style. Not code-drawn, not a 3D render, and not one fresh AI image per shot (that cannot stay identical across shots).
- Whether the master art was hand-drawn or AI-generated then cleaned/traced: cannot be told from video. Both are plausible; the *pipeline* is the same: **character sheet → split into parts → rig → animate**.
## Method for you (low effort, no drawing) = your PDF guide method
1. AI image tool (Gemini/ChatGPT/Midjourney etc., your choice) → master character reference, front view, neutral, plain background, in the style below.
2. Same tool, with the master attached → part sheets on chroma green (head, eyes, mouths x3, hands, arms, torso, legs, side/back views) per the PDF.
3. `scripts/ingest_sheet.py` (TODO) cuts sheets into PNG parts → `core/images/characters/<name>/`.
4. Rig & animate with synctoon_lite. Generate ONE character set per person, never regenerate per shot.
## Style prompt (paste into the image tool)
"2D flat vector illustration, Indian family, thin uniform dark-brown outline 2px, flat cel shading with hard-edged shadow shapes, no gradients on skin, large expressive eyes with dark thick upper lash line and small white highlight, defined thick eyebrows, small bindi/sindoor, gold jhumka earrings, detailed fabric patterns (stars, dots, stripes), muted desaturated palette, soft cheek blush ovals, neutral standing pose, plain flat chroma-green background #00FF00, high resolution"
## Background prompt
"2D flat illustration of an Indian middle-class living room at night, moonlit blue, barred window with city lights, patterned maroon curtains, framed family photo, wall clock, calendar, marigold toran on door, steel almirah, sofa with crochet doilies, side table with bowl and glass, no people, layered flat style, soft vignette, 16:9"
## Rules
- Face: eyes ~1/3 of face width each, thick brow, thin outline, cheek blush; fear = pupils small, brows up.
- Accessories (glasses, nath, bangles) are separate layers so they can be toggled/blur with DoF.
- Back-view character (ref: man watching TV) is its own asset, not the front flipped.
- Props that carry story (phone with chat UI, lock-screen notification "11:15", old TV photo) are their own drawn assets with readable text.
