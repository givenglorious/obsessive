<p align="center">
  <img src="assets/banner.png" alt="OBSESSIVE — Step #0 Before Vibe-Coding" width="100%">
</p>

<h1 align="center">OBSESSIVE</h1>

<p align="center">
  <strong>Step #0 before vibe-coding. Obsess over the right question — not the loudest idea.</strong>
</p>

<p align="center">
  <a href="https://github.com/givenglorious/obsessive/releases/tag/v1.2.2"><img src="https://img.shields.io/badge/release-v1.2.2-7c3aed?style=flat-square" alt="Release v1.2.2"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-18181b?style=flat-square" alt="MIT License"></a>
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/format-Agent%20Skills%20(SKILL.md)-4c1d95?style=flat-square" alt="Agent Skills Format"></a>
</p>

> Use **Obsessive** to find an idea actually worth building — then hand
> `BUILD_SPEC.md` or `GREYBOX_SPEC.md` to your coding agent (`ponytail`,
> `superpowers`, Claude Code, Cursor, Antigravity) to ship it without bloat.

## Install

```bash
npx skills add givenglorious/obsessive
```

Or copy/clone manually into your agent's skills folder:

| Agent | Path |
|---|---|
| Antigravity | `~/.gemini/config/skills/obsessive/` or `<workspace>/.agents/skills/obsessive/` |
| Claude Code | `~/.claude/skills/obsessive/` |
| Cursor / Codex / Others | Any directory where your agent loads `SKILL.md` folders |

```bash
git clone https://github.com/givenglorious/obsessive ~/.claude/skills/obsessive
```

## Before vs After (Real Output)

### 1. Indie Game Idea
*Prompt: "Give me a solo indie game idea using Three.js/Godot that can go viral — no haunted hallway."*

| Default AI | **Obsessive** (real output excerpt) |
| :--- | :--- |
| *"Walk down a dark haunted hallway collecting 5 keys with jump scares, plus a crafting system and lore notes."* | **HOUSE ODDS** *(Inversion of Player Role)*<br>**Hook (2s):** POV from *inside* a rigged arcade claw machine—subtly drop the grip mid-lift while a furious customer bangs the glass.<br>**Core Loop (30s):** Coin drop → tune slip timing to fake a near-miss → milk coins without maxing rage → survive closing shift.<br>**Clip Moment:** Dropping a jackpot plush right above the chute—then dodging a thrown soda can.<br>**Solo Scope & Cut:** One glass box in Three.js/Godot. Cut tycoon menus, city maps, and complex AI in v0.<br>**Market Edge & Risk:** `[Fact]` *Rigged Claw* already explores rigged cabinets. `[Hypothesis]` *Behind-the-glass live sabotage* pushes slapstick virality. Risk: passive waiting feels dull unless customers sabotage back.<br>→ Ends with **48h Greybox Kill-Test** + **`GREYBOX_SPEC.md`**. |

### 2. Brutal Idea Roast
*Prompt: "Roast my idea: an AI app that summarizes PDFs for college students."*

| Default AI | **Obsessive** (real output excerpt) |
| :--- | :--- |
| *"Great idea! Here are 10 features to add: flashcard mode, dark mode, gamification streaks, community sharing..."* | **Verdict:** Cliché — high demand, zero moat.<br>**3 ways it dies in 30 days:**<br>1. Free incumbents own it — `[Fact]` Google NotebookLM, Edge Copilot, ChatPDF, and Acrobat AI.<br>2. Summary ≠ learning — `[Hypothesis]` passive bullets create an illusion of mastery.<br>3. Zero switching cost — `[Hypothesis]` single-PDF uploaders collapse at semester end.<br>**1 extreme mutation:** Delete the summary. Build an **exam-gap interrogator** tied to syllabus + past exams with verbatim page citations.<br>*Accept the mutation, defend one assumption, or kill it?* |

## What Obsessive Solves

- **Blank page** — *"I don't know what to build."* Locks a real friction or tech wave in 1–2 fast turns.
- **Broad themes** — Hackathon, thesis, or startup briefs reframed across 6 distinct lenses so you skip the obvious cliché.
- **Crowded markets** — Treats incumbents as demand proof, exposes where they break, and builds a sharper edge (never auto-pivots).
- **Indie games** — Dedicated Game Forge + One-Page Game Pitch built for clips, replayable loops, and solo scope.
- **Brutal Roast & GitHub Graveyard-to-Gold** — 1-screen ruthless idea roast (`Zombie / Cliché / Sharp Wedge / Gold`) or a *"Developer Wrapped"* audit of dead GitHub repos (read-only, secret-safe).
- **Domain Packs** — On-demand Micro-SaaS/Extensions (buyer & first 10 users), Agents/MCP/Skills, Content Formats, and Contrarian Trend Arbitrage.
- **48h Execution Handoff** — Turns any chosen idea into `BUILD_SPEC.md` or `GREYBOX_SPEC.md` ready for your coding agent.

## Starter Prompts

- *"I don't know what to build yet — help me find an idea worth doing."*
- *"Forge 3 solo indie game ideas using Three.js/Godot with a real 2-second hook — no clichés."*
- *"Roast my idea: an AI app that summarizes PDFs for students."*
- *"Bedah kuburan repo GitHub-ku (read-only) — cari 1 proyek 48 jam dari aset lama."*
- *"This idea already has big competitors — how do I beat them instead of pivoting?"*

*(Obsessive replies in your language.)*

## What's Inside

```text
assets/banner.png  banner image
SKILL.md           core rules, turn budget, and routing (lean, always loaded on activation)
frameworks/        16 thinking tools (idea forge, multi-lens, edge diff, inversion, JTBD, foresight, etc.)
capabilities/      11 on-demand modules (Game Forge, Roast/Graveyard, Domain Forges, Brief Decode, Teardown, Stress-Test, 5 repo guides)
templates/         7 templates (Idea Concept Report, One-Page Game Pitch, BUILD_SPEC/GREYBOX_SPEC, etc.)
examples/          4 full sample sessions
evals/             17 test scenarios (A–Q), rubric, and logged results
scripts/check.py   validates frontmatter, links, asset paths, and orphan markdown files
```

## Check & Contribute

```bash
python scripts/check.py
```

- Test scenarios and rubric: [`evals/scenarios.md`](evals/scenarios.md)
- Contributing guide: [`CONTRIBUTING.md`](CONTRIBUTING.md)
- Security policy: [`SECURITY.md`](SECURITY.md)

## License

MIT © [givenglorious](https://github.com/givenglorious)
