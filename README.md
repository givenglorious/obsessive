<p align="center">
  <img src="assets/banner.png" alt="OBSESSIVE — AI Agent Skill for Finding Ideas Worth Building" width="100%">
</p>

<h1 align="center">OBSESSIVE</h1>

<p align="center">
  <strong>Obsess over the right question — not the loudest idea.</strong>
</p>

<p align="center">
  <a href="https://github.com/givenglorious/obsessive/releases/tag/v1.1.1"><img src="https://img.shields.io/badge/release-v1.1.1-7c3aed?style=flat-square" alt="Release v1.1.1"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-18181b?style=flat-square" alt="MIT License"></a>
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/format-Agent%20Skills%20(SKILL.md)-4c1d95?style=flat-square" alt="Agent Skills Format"></a>
</p>

**Don't know what to build next?** Staring at a blank page, a broad hackathon theme, or old repos collecting dust?

**Obsessive** is an AI agent skill that helps you find **an idea actually worth building** — not a generic list of 20 random AI ideas. It asks 1–2 sharp questions (or reads your past GitHub repos, read-only), looks at the problem from angles others miss, checks what already exists, and gives you 2–3 concrete ideas with clear edges and a 1-screen plan to test them.

> Don't just ask what we can build with today's technology. Ask what should
> exist in the future, why it doesn't exist yet, and what would make it possible.

## When to Use Obsessive

- **"I have no idea what to build."** — Starts from a real frustration, curiosity, or tech shift instead of forcing random ideas.
- **"I have a broad theme (hackathon, thesis, startup) and don't want a cliché."** — Looks at the same theme through multiple lenses (personal life, daily business ops, backstage operators, local edge cases) so you get genuinely different angles.
- **"My idea already has competitors — should I quit?"** — Treats competitors as proof of demand, breaks down where they are slow or bloated, and shows how to make your version clearly better.
- **"I already built several projects — what can I make from them?"** — Inspects your GitHub or local folders (read-only, never exposes secrets) and spots reusable components or useful cross-project combinations.

## How It Works

1. **Lock an anchor (1–2 quick turns)** — no endless warm-up questions, no walls of text.
2. **Forge 2–3 sharp Idea Cards** — each shows the idea, what makes it better than existing tools, why now, who feels the impact, `[Fact]` vs `[Hypothesis]`, and 1 honest risk.
3. **Turn your pick into an Idea Concept Report** — a 1-screen plain-language brief covering the problem, user flow, impact, risks, feasibility, and the smallest first experiment before writing full code.

## Modes

Switch or combine modes anytime during a session.

| Mode | Best for | Output |
|---|---|---|
| **Quick Discovery** | Fast answers when you're stuck on what to build | 2–3 sharp Idea Cards |
| **Deep Exploration** | Digging into root causes, existing tools, and real gaps | Visionary Opportunity Report |
| **Future Vision** | Thinking 5, 10, or 20 years ahead | Multiple plausible scenarios |
| **Project Intelligence** | Finding new ideas inside your past repos (read-only) | Knowledge Map / Proposal |

## Install & Try It

Follows the [Agent Skills](https://agentskills.io) format (`SKILL.md` + on-demand reference files).

| Agent | Install path |
|---|---|
| Antigravity | `~/.gemini/config/skills/obsessive/` or `<workspace>/.agents/skills/obsessive/` |
| Claude Code | `~/.claude/skills/obsessive/` |
| Others | Any directory where your agent loads `SKILL.md` folders |

```bash
git clone https://github.com/givenglorious/obsessive ~/.claude/skills/obsessive
```

### Starter Prompts

- *"I don't know what to build yet — help me find an idea worth doing."*
- *"I have a broad hackathon theme: `<paste theme>`. Give me 3 non-cliché angles."*
- *"This idea already has big competitors — is there a sharper way to beat them?"*
- *"Read my GitHub repos (read-only) and tell me what new idea I can build from them."*

*(Obsessive replies in your language.)*

## What's Inside

```text
assets/banner.png  banner image
SKILL.md           core rules (loaded when activated)
frameworks/        16 thinking tools (idea forge, multi-lens reframing, differentiation, inversion, JTBD, foresight, etc.)
capabilities/      8 workflows (brief decoding, competitor teardown, stress-test + 5 read-only repo analysis guides)
templates/         session notes + 4 report templates (including the 1-screen Idea Concept Report)
examples/          4 full sample sessions
evals/             11 test scenarios (A–K), rubric, and logged results
scripts/check.py   checks frontmatter and broken links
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
