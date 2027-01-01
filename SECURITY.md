# Security Policy

## Supported Versions

| Version | Supported |
| --- | --- |
| `2.0.x` | Yes |
| `< 2.0` | No |

## Security Scope

**Obsessive** is a Markdown-based AI agent skill with read-only project
inspection procedures (`modes/projects.md`) and a small local validator
(`scripts/check.py`). Relevant security issues include:

- **Prompt-injection vectors** in `SKILL.md` or `modes/` that hijack an agent
  into unsafe actions.
- **Secret or credential exposure** — guidance causing an agent to print,
  commit, or transmit `.env` files, API keys, tokens, or private keys during
  repo inspection.
- **Unauthorized write actions** — bypassing read-only, permission-first rules
  for GitHub or local folders.
- **Unsafe code** in `scripts/`.

## Reporting a Vulnerability

Do **not** open a public issue for security vulnerabilities. Report privately via
[GitHub Security Advisories](https://github.com/givenglorious/obsessive/security/advisories/new)
with affected file(s), version/commit, and reproduction steps. We aim to
acknowledge reports within 7 days.
