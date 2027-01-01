# Contributing to Obsessive

Thanks for helping sharpen **Obsessive**. Keep contributions lean, practical,
and free of textbook fluff.

## Philosophy (v2+)

**Deletion beats addition.** Do not add generic MBA/textbook framework summaries
that LLMs already know, and never add repeating domain examples that prime
cliché outputs. Only add a rule or mode if it measurably fixes a real failure
case in [`evals/scenarios.md`](evals/scenarios.md).

## What You Can Contribute

- **Core rule refinements** (`SKILL.md`, hard ceiling: **≤160 lines**).
- **Focused mode playbooks** (`modes/`) — only genuinely distinct workflows.
- **Adversarial evaluations** (`evals/scenarios.md`) — real prompts where
  default AI or Obsessive produces slop, plus logged fresh-context runs.

## Branch & PR Flow

1. Fork or branch off **`dev`** (`feat/<name>`, `fix/<name>`, `docs/<name>`).
2. Open a Pull Request targeting **`dev`** (maintainers promote `dev` → `main`
   for tagged releases).
3. Validate before opening a PR:

   ```bash
   python scripts/check.py
   ```

   Must print `OK` (valid frontmatter, `SKILL.md` ≤160 lines, zero broken links
   or assets, zero orphan files in `modes/`).

## License

By contributing, you agree that your contributions are licensed under the
[MIT License](LICENSE).
