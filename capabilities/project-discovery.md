# Project Discovery

Goal: find which of the user's projects can be inspected, with permission,
without assuming access.

## 1. Check what is available
Before asking for anything, check which tools exist in this environment:
- GitHub access (a `gh` CLI that is logged in, a GitHub connector/MCP, or the API).
- Local file access (can you list and read directories?).
- Web access (for public repos only).

Never assume. If a tool is missing, say so and offer alternatives
(user pastes READMEs, describes projects, or shares a public URL).

## 2. Ask for scope and permission (blunt, 2 lines)
> *"Kasih username GitHub, nama repo, atau path folder lokalnya. Akses read-only — saya tidak ubah file apa pun. Ada repo privat yang mau dilewati?"*
>
> *(EN: "Share your GitHub username, repo names, or local folder path. Read-only — nothing gets modified. Any private repos to skip?")*

- Private repos and local folders: get explicit permission first.
- Ask whether any project is confidential and should be excluded.
- If access fails (404, permission denied), report it; do not work around it.

## 3. Sources to inspect (read-only)
In priority order:
1. README and docs (`README*`, `docs/`, `ARCHITECTURE*`, `*.md`).
2. Dependency manifests (`package.json`, `requirements.txt`, `pyproject.toml`,
   `go.mod`, `Cargo.toml`, `pom.xml`, `*.csproj`).
3. Entry points and top-level source structure.
4. Commit history summary (activity, last update, direction of work).
5. Issues / TODOs for unfinished work.
6. Project descriptions the user gives in chat.

Details per repo: [github-analysis.md](github-analysis.md).

## 4. Safety
- Read-only. No create, delete, commit, push, issue, or comment without explicit authorization.
- Never print or quote secrets, API keys, tokens, passwords, `.env` contents,
  private keys, or personal data. If found, say "a credential file exists at
  `path` (not shown)" and suggest the user rotate it if it is committed.
- Skip `node_modules`, `.venv`, `venv`, `__pycache__`, `.git`, `dist`, `build`, large binaries, and datasets.
- With many repos, list them first (name, description, language, last update)
  and let the user choose which to analyze deeply.
