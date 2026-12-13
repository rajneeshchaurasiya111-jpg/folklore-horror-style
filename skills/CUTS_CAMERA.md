# CUTS + CAMERA + CAPTION skill (numbers from FULL reference 1280x720, 677 s, measured 2026-12-13)
## Cuts [M]
- 214 cuts / 677 s. Shot length avg 3.15 s, median 2.83, p10 1.5, p90 5.2, max 9.8. Histogram: <1.5s 20 | 1.5-3 91 | 3-5 81 | 5-8 22 | >8 1.
- Rule: never hold >6 s without a camera move; typical 2-4 s; <1.5 s only for shock/knock inserts. Demo v1 avg was 1.74 s (too fast) → v2 merged to 9 shots.
## Camera [M]
- Push-in rate over 142 shots: median 1.9 %/s (p10 0.55, p90 4.7); only 4% of shots static. So EVERY shot slowly pushes in. (Earlier "1%/s" came from a quiet 26 s sample — wrong for the whole video; corrected.)
- Between-cut motion (12 fps frame diff, gray): ref median 0.44; demo 0.42 → equal. Earlier "demo 4-8x busier" was a unit mistake (30 fps vs 12 fps diffs). Do NOT cut grain/dust for this reason.
## Caption [M]
- Narrow: bright-text width median 0.22 of frame width, p90 0.29; y top 0.854, bottom 0.922 (centre ~0.888). Demo v1 width up to 0.63 and top 0.844 → v2 splits into 2-3 word chunks (max 0.236) at centre 0.885.
- Chunk display time in ref median 4.1 s (p10 1.5, p90 7.4): captions hold longer than the speech chunk. Ours follow voice timing (1-1.5 s). [Open: confirm with user whether to hold longer.]
- Italic vs upright: NOT measured on full video; user screenshots upright. Open question.
