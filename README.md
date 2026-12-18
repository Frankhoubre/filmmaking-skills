# Filmmaking Skills for AI Agents

**Anti-AI-slop directing, cinematography, and shot-breakdown skills for AI agents.**  
Created by filmmaker **[Frank Houbre](https://frankhoubre.com)** — creator of ***[Lost Garden](https://lostgarden.world)*** and founder of **[Screenweaver](https://screenweaver.ai)**.

Most AI video prompts fail for the same reason: they rely on lazy buzzwords (`"cinematic, 8k, photorealistic"`) and director name-dropping (`"in the style of Christopher Nolan"`). Modern video models don't need buzzwords — they need **camera thinking, spatial geography, physical sensation, and emotional intent**.

These open-source skills teach AI agents (Claude, Claude Code, Cursor, Antigravity, Codex, etc.) how to direct scenes from a real **technical shot breakdown (*découpage technique*)** before writing a single video prompt.

---

## Core Directing Philosophy

Every skill in this repository follows five non-negotiable filmmaking principles:

1. **Think like a physical camera** — Always specify camera feel/format, lens/focal behavior, exact angle, framing, and motivated movement (or deliberate stillness).
2. **Break default AI framing** — Avoid flat, centered, eye-level "AI camera" compositions. Use dynamic, motivated angles and frequent **close-ups** to create intimacy and texture.
3. **Strict spatialization** — Establish clear geography (foreground / midground / background), eyelines, screen direction, and continuity across shots.
4. **Zero director name-dropping** — Never reference famous directors as style crutches. Describe the actual light, optics, blocking, rhythm, and atmosphere.
5. **Sensation & emotion over buzzwords** — Modern video models respond far better to concrete physical sensations and emotional subtext than to generic quality tags.

---

## Quick Install

### Via `skills.sh` CLI (Claude Code, Cursor, Codex, Antigravity, etc.)

```bash
npx skills add frankhoubre/filmmaking-skills
```

Or install a single skill:

```bash
npx skills add frankhoubre/filmmaking-skills --skill ai-cinematographer
```

### Manual / Claude Web & Desktop

Download any skill folder inside [`plugin/skills/`](./plugin/skills) as a `.zip` and upload it in Claude (`Skills` / `Plugins -> Add -> Upload`), or install directly from the official Claude Plugin Directory using subfolder `plugin`.

---

## Available Skills

| Skill | Category | What it does | Best for |
| :--- | :--- | :--- | :--- |
| **[`ai-cinematographer`](./plugin/skills/ai-cinematographer/SKILL.md)** | Pillar (Evergreen) | Turns any scene idea into anti-slop, camera-first shots driven by spatial blocking, close-ups, and physical emotion (includes a *Lost Garden* dark-fantasy worked example). | Directing individual scenes & crafting model-agnostic video prompts |
| **[`script-to-shotlist`](./plugin/skills/script-to-shotlist/SKILL.md)** | Pillar (Evergreen) | Converts a concept or script (`.fountain`, prose, dialogue) into a full director's technical shot breakdown (*découpage technique*) ready for production. | Planning multi-shot sequences, storyboards & full short films |
| **[`muse-video-2-director`](./plugin/skills/muse-video-2-director/SKILL.md)** | Model Release | Directs 4s–30s multi-beat sequences, continuations, edits, native audio, and multimodal references for Meta **Muse Video 2 (`muse-video-2.0`)**. | Getting true cinema out of Muse Video 2 without generic AI slop |

> **New video model skills** (Kling, Veo, Seedance, Runway, etc.) are added only for major releases — always grounded in the same camera-first directing method and verified against a real 3-shot directorial stress test.

---

## From Shot Breakdown to Film Production (Screenweaver)

Every skill in this repo works **100% standalone and free** — you get clean shot breakdowns, spatial notes, and ready-to-use prompts for any AI video model.

When you want to move from text prompts to real multi-scene production (characters, visual references, storyboard canvas, and video generation in one place):

* **Export & import** your script/shotlist into **[Screenweaver](https://screenweaver.ai)**.
* **Screenweaver MCP (Author & Studio plans)** — Connect your AI agent directly to `https://app.screenweaver.ai/api/mcp` so Claude can create projects, import scripts, build shotlists, and sync updates directly inside Screenweaver with zero copy-pasting.

---

## Contributing & Method

* Directing foundation: [`knowledge/frank-directing-dna.md`](./knowledge/frank-directing-dna.md)
* Model radar & new-model workflow: [`automation/`](./automation)

Licensed under [MIT](./LICENSE).
