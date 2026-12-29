# Security Policy

## Supported Versions

| Version | Supported |
| --- | --- |
| `1.1.x` | Yes |
| `< 1.1` | No |

## Security Scope

**Obsessive** is a Markdown-based AI agent skill with read-only Project Intelligence procedures and a small local validator (`scripts/check.py`). Relevant security issues include:

- **Prompt-injection vectors** in `SKILL.md`, frameworks, capabilities, templates, or examples that could hijack an agent into unsafe actions.
- **Secret or credential exposure** — guidance or behavior that causes an agent to read, print, commit, or transmit `.env` files, API keys, tokens, or private keys during repository inspection.
- **Unauthorized write actions** — instructions that bypass the read-only, permission-first rules for GitHub or local project directories.
- **Unsafe code** in `scripts/` (e.g., command injection, arbitrary file access, or unintended network calls).

*(General output-quality issues, verbosity, or framework suggestions belong in regular GitHub Issues, not security reports.)*

## Reporting a Vulnerability

Please do **not** open a public issue for security vulnerabilities.

Report privately via [GitHub Security Advisories](https://github.com/givenglorious/obsessive/security/advisories/new) and include:

- A short description of the issue and potential impact.
- Affected file(s), version/commit, and reproduction steps (or prompt + observed agent behavior).
- Any suggested fix, if you have one.

We aim to acknowledge reports within 7 days and coordinate a fix before public disclosure.
