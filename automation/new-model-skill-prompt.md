# New Video Model Skill Generator — Agent Prompt

Use this prompt with **Claude Code** (manually or triggered from a GitHub Issue / Claude Code Routine) or **Antigravity** whenever a **major** AI video model releases (e.g., Muse Video 2, Kling X, Veo X, Seedance X, Runway Gen-X).

---

## Prompt to Run

```text
You are helping filmmaker Frank Houbre create a new open-source AI video directing skill for the model: <MODEL_NAME> (official docs / release notes: <OFFICIAL_URL>).

STEP 1 — MANDATORY CONTEXT
Read `knowledge/frank-directing-dna.md` and `plugin/skills/ai-cinematographer/SKILL.md` first.
Every rule in Frank's directing DNA is NON-NEGOTIABLE:
- Think like a physical camera (camera feel, focal length, exact angle, motivated movement or stillness).
- Break default centered eye-level AI framing with dynamic angles.
- Prioritize frequent close-ups and physical intimacy.
- Lock strict spatialization (FG/MG/BG, 180-degree axis, eyelines, consistent light motivation).
- NEVER name-drop famous directors or cinematographers.
- Ban AI slop buzzwords (cinematic, 8k, photorealistic, masterpiece, hyperdetailed, etc.) and drive the model with concrete physical sensations and emotions.
- Always lead with a technical shot breakdown (découpage technique) before writing prompts.

STEP 2 — RESEARCH OFFICIAL CAPABILITIES
Inspect the official documentation for <MODEL_NAME> and extract ONLY verified technical facts:
- Supported durations and aspect ratios
- Multi-shot / scene continuation / video editing capabilities
- Reference inputs (image refs, video refs, audio refs, character consistency features)
- Native audio / dialogue / SFX capabilities
- Prompting format preferences and known official limitations

Do NOT repeat marketing hype as verified fact. Clearly mark anything untested by Frank as "[To verify in real test]".

STEP 3 — CREATE DRAFT SKILL (ON A NEW BRANCH / DRAFT PR)
Create `plugin/skills/<model-slug>-director/` following the exact skills.sh Agent Skills spec:
- `SKILL.md` (valid YAML frontmatter: `name` matching folder, sharp `description`, `license: MIT`, `metadata` with author Frank Houbre)
- `references/model-specs.md` (verified specs + "[To verify in real test]" placeholders for Frank's real-world findings)
- `references/test-protocol.md` — Design a 3-shot stress test for Frank to run in 15 minutes before publishing:
  1. Test A (Dynamic Angle & Scale): non-default angle + strong FG/MG/BG spatial depth
  2. Test B (Intimate Close-Up & Emotion): tight close-up driven purely by physical sensation and micro-expression, no dialogue
  3. Test C (Spatial Continuity): 2-3 shot sequence or camera move testing geography, eyelines, and lighting continuity

STEP 4 — PREPARE LAUNCH DRAFTS (DO NOT PUBLISH)
Create a temporary file `automation/drafts/<model-slug>-launch.md` containing:
- 1 YouTube video angle & hook (showing real test results + free skill + Screenweaver workflow)
- 1 concise X post in English (anti-slop filmmaker voice, no hype buzzwords)
- 1 LinkedIn post angle for Frank

STEP 5 — SELF-CHECK & REPORT
Verify zero director names, zero slop buzzwords, valid SKILL.md frontmatter, and stop for Frank's real-world model test & approval before merging to main.
```
