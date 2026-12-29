# Contributing to Obsessive

Thanks for helping sharpen **Obsessive**. Keep contributions crisp, practical, and free of filler.

## What You Can Contribute

- **Thinking frameworks** (`frameworks/`) — distinct mental models for discovery, reframing, foresight, or differentiation.
- **Operational capabilities** (`capabilities/`) — repeatable procedures for research, brief decoding, teardowns, stress-tests, or read-only project intelligence.
- **Templates & examples** (`templates/`, `examples/`) — concise report formats or reference sessions.
- **Evaluations** (`evals/scenarios.md`) — realistic prompts, rubric checks, and logged runs showing where the skill succeeds or fails.

## Branch & PR Flow

1. Fork or branch off **`dev`** (never commit directly to `main`):
   - `feat/<name>` for new frameworks, capabilities, or behaviors
   - `fix/<name>` for behavioral bugs or broken links
   - `docs/<name>` for README, examples, or community docs
2. Open a Pull Request targeting **`dev`**.
3. Maintainers promote **`dev` → `main`** for tagged releases (`v1.x.y`).

## Quality Standards

- **Keep `SKILL.md` lean** — put detailed methodology in `frameworks/` or `capabilities/` and load it on demand (progressive disclosure).
- **Keep rules domain-agnostic** — do not hardcode narrow case examples into core instructions; express reusable principles instead.
- **Match existing formats:**
  - Frameworks: `Definition`, `When to use`, `Steps`, `Example`, `Common mistakes`.
  - Capabilities: `Goal`, `Steps`, `Output`, `Rules`.
- **No fabricated claims** — cite real sources for facts and never invent benchmarks or impact statistics.
- **Validate before opening a PR:**

  ```bash
  python scripts/check.py
  ```

  It must exit with `OK` (valid `SKILL.md` frontmatter, no broken relative links or asset paths).
- **Test behavioral changes** — if you change `SKILL.md`, a framework, or a capability, add or re-run the relevant scenario in [`evals/scenarios.md`](evals/scenarios.md) in a fresh context and summarize the result in your PR.

## License

By contributing, you agree that your contributions are licensed under the [MIT License](LICENSE).
