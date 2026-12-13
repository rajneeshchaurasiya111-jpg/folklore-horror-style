# QA GATE (agent: yeh mat chhodo)
Before delivering any render run: `python3 scripts/qa_check.py out.mp4` (add `--crop 1280:720:160:0` for pillarboxed screen recordings).
Targets from real references [M]: avg shot 2.5-8 s (ref1 4.3, ref2 2.7), between-cut motion ≤0.2 (ref2 0.04), luma 30-80, contrast std 25-50, vignette 0.15-0.65, sat 95-150.
Manual checklist [V]: ≥10 BG props in wide · BG layered · shadows hard-edged + floor contact · one key light per scene · caption short chunks y≈0.86-0.92 · characters same asset across shots · DoF in CU.
Measured on 2026-12-13: ref2 FAILs only on luma/avg-shot at strict first draft (ranges widened to real values); our DEMO FAILs avg_shot 1.63 s and hold_motion 0.30 → needs fix (D1,D2).
