# BACKGROUND skill (detail-heavy 2D room/aangan sets)
Reference: ref2_1.jpg (wide room), ref2_2/3 (same room, closer), ref2_4 (blurred foreground table).
## Measured [M] (ref2 screenshots, 1280x720 content)
- Palette wide night room: near-black navy #0b0e1b / #1a1c2f (60% area), wall blue #425084 / #44528f, curtain maroon #5f3e4e, warm accent pink/skin #bf84b0 #9e787d. Luma 40-76, sat 99-136.
- Wide shot sharpness (Laplacian mean) 7.6-8.4; close-up shots with blurred bg 2.7-2.9 → bg blur in CU/ECU is ~3x softer.
## Rules
1. **Min props in WIDE:** 10+ distinct objects, each with its own colour & material. Reference room: curtains with leaf pattern + curtain rod, barred window with night city + lit window, framed family photo, round wall clock, calendar, shelf with 2 items, doorway with marigold (genda) toran and cloth curtain, switchboard with wire, steel almirah with glass door + box on top, side table with bowl+glass, sofa with crochet doilies, striped rug. Fewer than 10 = FAIL.
2. **Layered, not one flat PNG:** BG_far (wall, window, night city) / BG_mid (furniture) / BG_fg (blurred foreground prop, e.g. table/bed/phone edge). Each layer separate PNG → depth blur + parallax possible.
3. **Pattern & texture:** wall has subtle noise/stain; curtains printed pattern; floor perspective lines; doilies lace. No pure flat fill larger than ~15% of frame.
4. **Writing/readable text effect:** calendar, board slogans, phone UI, clock face are real drawn elements (Devanagari where Indian). Never leave blank rectangles. Text on props blurs with DoF like everything else.
5. **Perspective:** one vanishing logic per room; floor planks/rug converge; door frame & almirah sides share it.
6. **Light-source props are emissive:** window moon, lamp, TV, phone screen are brighter than surroundings and cast glow (see LIGHTING.md).
7. **DoF:** in CU/ECU blur BG gaussian sigma ≈ 8-10 px at 1280w; the non-focus characters too. FG prop blur sigma 12+. Wide shot = no blur.
8. **Consistency:** same room = same asset in all shots (ref2_1/2/3 are the same room cropped/zoomed). Build once at 2x res (2560x1440+) so CU crop stays crisp.
9. Pillarbox: ref is 1280x720 inside 1600x720 recording; our output 1920x1080 plain, no black bars.
## Make-tool route (user can't draw)
Generate each room as layered PNGs with an AI image tool (prompt in CHARACTER_STYLE.md §Background prompt), remove bg per layer, drop into `core/images/backgrounds/<room>/{far,mid,fg}.png`. Code (make_backgrounds.py) is only for placeholders.
## DON'T (past mistakes)
- Single blurry flat gradient with 3 shapes (our demo) — FAIL rule 1.
- Same background for different rooms. - Blank calendar/clock. - Blurring wide shots.
