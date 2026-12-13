# NEVER_REPEAT.md  (permanent galtiyan -> 1 line rule; har session ki shuruaat mein padho)
- Style-gap ranking absolute tolerance score se karo, percent se nahi (0.2% jaise chhote reference values 100% fake gap dete hain) — `scripts/measure_style.py`.
- Framing hamesha head-height fraction se (MCU 34% / CU 50% / ECU 76%, CHIN_Y=590), "scale 0.9" jaise vague numbers se nahi.
- Head ko chin y=590 par attach karo (neck gap <= ~50 px); 540 par gardan bahut lambi dikhti hai.
- Side-view mouth ka skin backing patch profile outline ke ANDAR rakho, warna "bulb nose" bump banta hai.
- OTS mein peeche wala kirdaar BACK view, 1.15x, blur 6-8 px, dim 0.78, lighting ke BAAD blur.
- Bhaari render chat mein nahi: `--all --procs 2` ya GitHub Actions 14-shard; chat mein sirf stills dekho.
- Placeholder kirdaar sirf test ke liye (scripts/charkit.py); final video AI PNG parts se.
- Demo cuts/motion must follow measured ref: ~4 s shots, push-in ~1%/s, near-still holds, vignette corner/center ~0.5, warm hue (see DIFF_LOG.md).
- Background: 10+ props, layered far/mid/fg, readable text props; shadows hard-edged + floor contact; hue per mood (not global yellow). Run scripts/qa_check.py before delivering.
