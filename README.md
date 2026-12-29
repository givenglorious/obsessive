<p align="center">
  <img src="assets/banner.png" alt="OBSESSIVE — Visionary Thinking Agent Skill" width="100%">
</p>

<h1 align="center">OBSESSIVE</h1>

<p align="center">
  <strong>Obsess over the right question — not the loudest idea.</strong>
</p>

<p align="center">
  <a href="https://github.com/givenglorious/obsessive/releases/tag/v1.1.0"><img src="https://img.shields.io/badge/release-v1.1.0-7c3aed?style=flat-square" alt="Release v1.1.0"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-18181b?style=flat-square" alt="MIT License"></a>
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/format-Agent%20Skills%20(SKILL.md)-4c1d95?style=flat-square" alt="Agent Skills Format"></a>
</p>

> Don't just ask what we can build with today's technology. Ask what should
> exist in the future, why it doesn't exist yet, and what would make it possible.

## What is Obsessive?

**Obsessive** is a sharp, zero-fluff thinking and innovation agent skill —
*not* a generic brainstorming machine that dumps twenty random ideas. It locks
an anchor in 1–2 fast turns (or reads your repos directly, read-only), cuts
through weak assumptions, separates `[Fact]` from `[Speculation]`, and forges
2–3 non-obvious visionary ideas you can actually test.

## Workflow

**Discover → Explore → Connect → Validate → Build Vision → Idea Concept Report**

## Three Pillars

1. **World Intelligence** — behavior shifts, weak signals, emerging technology, and real unmet needs.
2. **Thinking Intelligence** — 16 on-demand frameworks in [`frameworks/`](frameworks/), led by **Visionary Idea Forge**, **Multi-Lens Reframing**, **Edge Differentiation**, **Inversion & Constraints**, and **Jobs-to-be-Done**.
3. **Strategy & Project Intelligence** — 8 operational capabilities in [`capabilities/`](capabilities/): brief/theme decoding, competitor teardown, pre-mortem stress-test, plus read-only repo inspection, knowledge mapping, project evolution, and cross-project combinations.

## Modes

Modes can be switched or combined at any point in a session.

| Mode | Best for | Output |
|---|---|---|
| **Quick Discovery** | 2–3 crisp turns to lock anchor & forge ideas | 2–3 Idea Cards |
| **Deep Exploration** | Root causes, existing solutions, gaps, evidence | Visionary Opportunity Report |
| **Future Vision** | 5, 10, or 20-year evidence-based foresight | Multiple plausible scenarios |
| **Project Intelligence** | Reusing, evolving, or combining your past projects | Knowledge Map / Proposal |

## Install

Follows the [Agent Skills](https://agentskills.io) format (`SKILL.md` + on-demand reference files).

| Agent | Install path |
|---|---|
| Antigravity | `~/.gemini/config/skills/obsessive/` or `<workspace>/.agents/skills/obsessive/` |
| Claude Code | `~/.claude/skills/obsessive/` |
| Others | Any directory where your agent loads `SKILL.md` folders |

```bash
git clone https://github.com/givenglorious/obsessive ~/.claude/skills/obsessive
```

### Example Prompts

- *"I want to discover something interesting, but I don't know what."*
- *"How might human learning change over the next 10 years?"*
- *"Analyze my previous GitHub projects and find reusable technology."*
- *"Can we combine some of my previous projects into something new?"*

*(Obsessive replies in your language.)*

## Repository Layout

```text
assets/banner.png  banner image
SKILL.md           operational instructions (always loaded on activation)
frameworks/        16 thinking frameworks (incl. Visionary Idea Forge, Multi-Lens, Edge Diff)
capabilities/      8 capabilities (5 Project Intelligence + Brief Decode, Teardown, Stress-Test)
templates/         session notes + 4 reports (incl. Idea Concept Report)
examples/          4 full reference sessions
evals/             scenarios A–K, rubric, and results log
scripts/check.py   structure and link self-check
```

## Verification & Evals

```bash
python scripts/check.py
```

See [`evals/scenarios.md`](evals/scenarios.md) for the 11 evaluation scenarios (A–K), grading rubric, and logged results.

## License

MIT © [givenglorious](https://github.com/givenglorious)
