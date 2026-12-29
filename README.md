# visionary-thinking

An AI agent skill that turns the agent into a thinking, research and innovation
partner. It helps you discover overlooked problems, spot weak signals, challenge
assumptions, imagine plausible futures, and find new innovations hidden in your
own previous projects.

> Don't just ask what we can build with today's technology. Ask what should
> exist in the future, why it doesn't exist yet, and what would make it possible.

**Flow:** Discover → Explore → Connect → Validate → Build Vision → Idea Concept Report

It is not a brainstorming tool. It asks one meaningful question at a time,
labels evidence vs. speculation, and prefers two strong opportunities over
twenty random ones.

## Three capabilities

1. **World Intelligence** — changes in the world, emerging technology, human needs.
2. **Thinking Intelligence** — 11 thinking frameworks, loaded only when relevant.
3. **Project Intelligence** — read-only analysis of your repos and local projects,
   a project knowledge map, and evidence-based cross-project combinations.

## Modes

Quick Discovery · Deep Exploration · Future Vision · Project Intelligence
(combinable, switchable mid-session).

## Install

The skill follows the [Agent Skills](https://agentskills.io) format: a folder
with a `SKILL.md` (YAML frontmatter + instructions) and reference files.

Copy or clone the folder into your agent's skills directory, for example:

| Agent | Location |
|---|---|
| Antigravity | `~/.gemini/config/skills/visionary-thinking/` or `<workspace>/.agents/skills/visionary-thinking/` |
| Claude Code | `~/.claude/skills/visionary-thinking/` |
| Others | wherever the agent loads `SKILL.md` folders |

```bash
git clone https://github.com/givenglorious/visionary-thinking ~/.claude/skills/visionary-thinking
```

Then say things like:

- "I want to discover something interesting."
- "How might human learning change over the next 10 years?"
- "Analyze my previous GitHub projects and find reusable technology."
- "Can we combine some of my previous projects into something new?"

## Layout

```text
SKILL.md          operational instructions (always loaded)
frameworks/       11 thinking methods (definition, when, steps, example, mistakes)
capabilities/     Project Intelligence procedures
templates/        session + 4 report formats
examples/         full example sessions
evals/            7 test scenarios + rubric
scripts/check.py  structure / link self-check
```

Trend analysis is folded into `weak-signal-analysis.md` (same method, one file).
`templates/idea-concept-report.md` is added for the Idea-to-Impact output.

## Check

```bash
python scripts/check.py
```

## License

MIT
