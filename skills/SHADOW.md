# SHADOW skill
Reference [V]: characters use **hard-edged cel shadow shapes** (flat darker tone on one side of face/neck/clothes, no gradient), thin uniform dark outline (~1-2 px at 1280w), small blush ovals on cheeks. Under characters: soft contact shadow on floor. Background props: soft ambient occlusion where objects meet wall/floor.
## Rules
1. Character shadow = separate Z-layer "shade" per part, flat colour = base colour darkened 20-30% toward the ambient hue (never plain black), clipped to part alpha. Direction = key light side (LIGHTING.md).
2. Cast shadow: neck under chin, hair on forehead, arm on torso — hard edge. Count ≥3 per face.
3. Floor contact shadow: ellipse, blur sigma ~10, alpha 0.4, ambient-hue tinted, under every standing/sitting figure and furniture leg. Feet floating = FAIL.
4. BG shadow: furniture gets AO band 15-30 px dark gradient at the base and under shelves; doorway interior is darkest region.
5. Moving light (phone/TV flash) → shadows move/rotate with it; static scene shadows stay fixed.
6. Do not stack multiply passes past luma floor 30 (QA gate).
7. Back-view / OTS character (reference: man at TV): near-silhouette, only hair/shoulder rim light, slight blur.
