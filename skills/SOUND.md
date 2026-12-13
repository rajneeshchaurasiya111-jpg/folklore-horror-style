# SOUND skill (separate agent area, per user's notes PDF: plan sound first, voice must stay clear, mark unknowns)
## Reference [M] (full video 677 s)
- Loudness -14.5 LUFS, LRA 6.8 LU, true peak -2.4 dBFS. RMS dB p10/p50/p95 = -29.3/-17.1/-10.1. Almost no silence (quiet<-40dB only 2.4%; only 2 gaps ≥0.8 s in 11 min).
- Spectrum energy <100 Hz 13.5% | 100-500 52.9% | 500-2k 19.4% | 2k-8k 14.2%. → voice-body centred, little sub-bass, real air.
- Loud transients (+14 dB over local median): 57 → 5 per minute (SFX/stingers).
- [Not identified] exact BGM track / SFX file types: cannot be separated from a mixed stream here → uncertain.
## Our mix v2 targets
- Master -14 LUFS, TP -2.0 (scripts/master_audio.py, two-pass). Drone -24 dB (was -15), knocks -7 dB, boom -14 dB, voice treble +3 dB @5.5k, +3.5 dB @3k.
- Result [M]: bands 30.5/47.8/16.9/4.9 (v1 65/24/8.5/1.8). Still sub-100 heavy (knock+boom+drone) and thin >2k vs ref → next: high-pass drone at 45 Hz, add air layer / better SFX files.
- Keep 0.4-0.7 s BGM silence before reveals (twist drops) — design choice from SKILL, not measured in ref.
