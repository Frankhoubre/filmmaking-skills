# Muse Video 2 — Frank's 15-Minute Directorial Stress-Test Protocol

Run these 3 short tests on real **Muse Video 2** before finalizing field observations in `model-specs.md` or publishing a review video. Each test targets a classic AI failure mode.

---

## Test A — Dynamic Angle, Scale & Foreground Depth (`8s`, `21:9`, no reference images)
**What it tests**: Does Muse 2 obey a non-default floor-level angle and keep 3-plane spatial depth instead of collapsing to a centered eye-level wide shot?

**Prompt**:
> 35mm cinema camera look, 21:9 frame, floor-skimming 24mm wide-angle lens positioned inches above rain-slicked concrete beside a dark puddle in the immediate foreground. Slow, low forward tracking move. Heavy overcast dusk light from frame-left. A lone woman in a wet charcoal wool coat walks briskly away from camera toward frame-right through an empty brutalist pedestrian tunnel; rain beads along the concrete edges while steam vents lazily from a grate in the deep background. Damp urban chill, quiet urgency. Native audio: no music, no score; only crisp footsteps on wet concrete, distant muffled traffic, and steady rain patter.

**Pass / Fail checklist**:
- [ ] Camera actually stays low near the wet ground (no drift up to eye-level).
- [ ] Foreground puddle + midground figure + background tunnel stay spatially locked.
- [ ] No unwanted background soundtrack creeps in.

---

## Test B — Intimate Close-Up, Micro-Emotion & Silence (`8s`, `16:9`, no reference images)
**What it tests**: Can Muse 2 hold a tight close-up driven purely by physical sensation and micro-expression without plastic eyes or artificial slow-motion?

**Prompt**:
> Handheld 35mm cinema look, 85mm tight close-up slightly off-center, shallow depth of field with barely perceptible human breathing motion. Cold overcast daylight coming from a window off frame-left grazes one side of a tired man's weathered face, leaving his right cheek in soft shadow. He stares slightly off-axis past the lens; his jaw tightens once, he swallows hard, and his eyes dampen slightly without crying as he exhales slowly through his nose. Restrained grief, heavy stillness. Native audio: no music, no dialogue; only faint room tone, a quiet exhale, and distant muffled rain against glass.

**Pass / Fail checklist**:
- [ ] Micro-expression feels human (not exaggerated theatrical crying or frozen mannequin).
- [ ] Light stays consistently on the left side of the face.
- [ ] Skin texture and breathing feel grounded, not glossy "AI plastic."

---

## Test C — Multi-Shot Spatial Continuity (`18s`, `21:9`, 3 cuts, no reference images)
**What it tests**: Inside a single multi-shot Muse 2 clip, does the model preserve 180-degree eyelines, wardrobe, and lighting direction across cuts?

**Prompt**:
> Grounded 35mm film texture, 21:9 frame, cold overcast pre-dawn trench atmosphere, soft grey directional light coming from above-left throughout all shots.
> [0s–6s] Tight 85mm close-up, low oblique angle: mud-streaked fingers trembling slightly as a young soldier slips a folded, creased black-and-white photograph into the damp wool breast pocket of the soldier huddled next to him on frame-right. Cold damp tension.
> [6s–12s] Cut to a tight 50mm over-the-shoulder shot from behind the first soldier's muddy collar (frame-left), looking at the second soldier (frame-right) as he looks down at his pocket, then raises his eyes toward frame-left in quiet shock; pale breath hangs in the freezing air.
> [12s–18s] Cut to a locked-off 85mm two-shot profile close-up holding both faces tight in the same frame — revealing they are identical twin brothers staring at each other for two silent seconds before a distant whistle pierces the cold morning air.
> Native audio: no music, no score, no dialogue; only damp fabric rustling, muffled boots in mud, shallow nervous breathing, and one sharp distant trench whistle at 16 seconds.

**Pass / Fail checklist**:
- [ ] Soldier A stays frame-left / Soldier B stays frame-right across all cuts (no axis flip).
- [ ] The twin-brother reveal actually reads clearly at 12s–18s.
- [ ] The distant whistle lands near the end without triggering orchestral music.
