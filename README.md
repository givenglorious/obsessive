> [!NOTE]
> **Archived (2027-01-01):** This experiment is closed and read-only.
> Honest takeaway: a prompt-only Markdown skill for general idea generation hits
> a hard ceiling over a vanilla LLM — real ideas come from real user pain and
> live data, not better prompt templates. Kept public as a reference.

<p align="center">
  <img src="assets/banner.png" alt="OBSESSIVE — Step #0 Before Building" width="100%">
</p>

<h1 align="center">OBSESSIVE</h1>

<p align="center">
  <strong>Step #0 before building. Obsess over real mechanisms — not shiny AI slop.</strong>
</p>

<p align="center">
  <a href="https://github.com/givenglorious/obsessive/releases/tag/v2.0.0"><img src="https://img.shields.io/badge/release-v2.0.0-7c3aed?style=flat-square" alt="Release v2.0.0"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-18181b?style=flat-square" alt="MIT License"></a>
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/format-Agent%20Skills%20(SKILL.md)-4c1d95?style=flat-square" alt="Agent Skills Format"></a>
</p>

> **v2.0 radical simplification:** stripped 32 bloated textbook files down to
> **5 sharp operational files** (`SKILL.md` is 104 lines). Zero MBA theater,
> zero example-poisoning clichés, zero fake percentages — just a co-founder-grade
> thinking partner that actually helps you solve real problems and find ideas
> buildable in the real world.

## Install

```bash
npx skills add givenglorious/obsessive
```

Or clone manually into your agent's skills directory:

| Agent | Path |
|---|---|
| Antigravity | `~/.gemini/config/skills/obsessive/` or `<workspace>/.agents/skills/obsessive/` |
| Claude Code | `~/.claude/skills/obsessive/` |
| Cursor / Codex / Others | Any directory where your agent loads `SKILL.md` folders |

```bash
git clone https://github.com/givenglorious/obsessive ~/.claude/skills/obsessive
```

## Before vs After (Real v2.0 Output)

### 1. Broad 5-Track Hackathon Brief (48h Build)
*Prompt: 5 broad AI tracks (Daily Living, Health, Inclusive Access, Learning, Community Impact) — "Give me 3 strong, realistic, non-cliché ideas buildable in 48 hours."*

| Default AI / Bloated Skills | **Obsessive v2.0** (real output) |
| :--- | :--- |
| Spits out NGO-brochure clichés using the same voice/WA chatbot pattern: *"elderly screenshot anti-scam bot"*, *"Posyandu stunting voice note"*, *"student teaches confused AI tutor"* — reliant on miraculous habits or closed APIs. | Generates **3 completely different, 48h-buildable mechanisms**:<br>1. **SatuLangkah** — Chrome extension reading *live DOM* (not screenshots) to split dense public-service web forms into giant 1-step cards (*beats UserWay/Helperbird*).<br>2. **PahamCommit** — CLI `pre-push` git hook inspecting non-boilerplate diffs for a 20s terminal bug-prediction check (*beats passive Cursor/CodeRabbit explanations*).<br>3. **SudutPulih** — Local browser MediaPipe Pose detecting posture compensation during home physio (*no install, zero video leaves device; beats B2B-locked Hinge Health/Kemtai*). |

### 2. Concrete Product Problem (Zero Pitch-Card Theater)
*Prompt: "I built an invoice & contract tool for freelancers — users try it once and never come back. How do I fix this?"*

| Default AI | **Obsessive v2.0** (real output) |
| :--- | :--- |
| Lists 10 generic feature wishes (*"add dark mode, referral points, AI templates, better onboarding emails..."*). | Immediately diagnoses the **"download PDF and leave" trap** (next month it's faster to duplicate last month's local file than log in), gives 3 concrete product mechanisms (*Hosted Link + open tracking + pausable auto-reminders*, *Contract → Milestone → Invoice chain*, *payment/tax capture*) with real tradeoffs (finance still wants PDFs, gateway KYC/fees), and recommends **#1** first. |

## What Obsessive Handles

- **Real problem-solving** — diagnoses bottlenecks directly with concrete mechanisms and tradeoffs (no forced pitch cards).
- **Non-slop idea generation** — Reality Filter kills miraculous behavior habits, closed/impossible APIs, NGO fluff, and cliché defaults before showing 2–3 buildable ideas.
- **Decisive Idea Evaluation & Roast** ([`modes/evaluate.md`](modes/evaluate.md)) — 1 unambiguous verdict (`Strong — Go` / `Good Core — Fix Execution First` / `Weak — Mutate` / `Bad — Kill`), Pros before Cons, preserves your real edge while fixing execution flaws, plus explicit Brutal Roast mode.
- **GitHub & Local Project Mining** ([`modes/projects.md`](modes/projects.md)) — strictly read-only, permission-first, secret-safe audits, cross-project combinations, and Graveyard-to-Gold Wrapped.
- **Indie Game Forge** ([`modes/games.md`](modes/games.md)) — `2s Hook × 30s Core Loop × Clip-ability × Solo Scope` + adaptive 48h Greybox Kill-Test.
- **48-Hour Execution Handoff** ([`modes/build-spec.md`](modes/build-spec.md)) — 1-screen Concept Brief + `BUILD_SPEC.md` / `GREYBOX_SPEC.md` ready for Claude Code, Cursor, Antigravity, Godot, or Unity.

## What's Inside

```text
assets/banner.png    compressed banner (60 KB)
SKILL.md             core thinking engine & Reality Filter (104 lines, hard cap ≤160)
modes/
  evaluate.md        decisive evaluation (Pros → Cons → Preserve-Edge) & explicit Brutal Roast
  projects.md        read-only GitHub/local audit, capability map & Graveyard-to-Gold
  games.md           indie game forge & One-Page Game Pitch (48h greybox test)
  build-spec.md      1-screen Concept Brief & 48h BUILD_SPEC / GREYBOX_SPEC handoff
evals/scenarios.md   adversarial anti-slop evaluation suite & logged v2.0 runs
scripts/check.py     validates frontmatter, ≤160-line cap, links, assets & zero orphans
```

## Check & Contribute

```bash
python scripts/check.py
```

- Adversarial evals: [`evals/scenarios.md`](evals/scenarios.md)
- Contributing guide: [`CONTRIBUTING.md`](CONTRIBUTING.md)
- Security policy: [`SECURITY.md`](SECURITY.md)

## License

MIT © [givenglorious](https://github.com/givenglorious)
