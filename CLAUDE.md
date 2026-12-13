# CLAUDE.md  — AI agent ke liye (sabse pehle yahi padho)

Is repo mein kuch bhi karne se pehle, is order mein padho:
1. `HANDOFF.md`  — project kya hai, ab tak kya hua, kya decide ho chuka hai, kya baaki hai
2. `SKILL.md`    — video banane ke strict rules (rig, lighting, lip-sync, camera, QA)
3. `NEVER_REPEAT.md` — purani galtiyan jo dobara nahi karni
4. `skills/README.md` (+ BACKGROUND, LIGHTING, SHADOW, CHARACTER_STYLE, QA_GATE) — detail/background/light/shadow rules; render ke baad `scripts/qa_check.py`
5. `docs/Master_Character_Generation_Rigging_Guide_V4.pdf` — kirdaar ki images banane ki guide (user ke liye)

Phir user ko 2-3 line mein batao ki tumne kya samjha (project, current status), aur **poochho ki ab kya karna hai**.
User ke bataye bina koi kaam shuru mat karo.

Rules:
- Language: user Hinglish mein baat karta hai; jawab bhi Hinglish mein, seedha aur chhota.
- Kaam ke end mein `HANDOFF.md` ka "Status" aur "Next" update karo, aur har fix ke baad `NEVER_REPEAT.md` mein 1 line jodo.
- Bade renders / mp4 / audio repo mein commit mat karo (`.gitignore`). Bhaari render GitHub Actions / Colab par.
- User free plan par hai: limit jaldi lagti hai. Chhote steps lo, bade tool-runs aur bade files chat mein mat kholo, scripts likho jo kaam kare.
- **Har kaam ke baad (user ka standing order, free plan):** badlav `git commit` + `git push` karo, aur `HANDOFF.md` mein status/Next update karo — taaki naya chat yahin se resume ho. `HANDOFF.md` hi chat-memory file hai.
