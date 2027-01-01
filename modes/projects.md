# Mode: Project Intelligence & Graveyard-to-Gold

Load when inspecting the user's GitHub repos or local folders to find reusable
capabilities, cross-project combinations, or a weekend build from dead repos.

## 1. Permission & Safety First (Hard Rules)

- **Check tools first** (`gh` CLI, local file access, or pasted summaries) — never assume access.
- **Ask scope bluntly in 2 lines** before reading restricted/private repos or local folders:
  *"Share your GitHub username, repo names, or local folder path. Read-only — nothing gets modified. Any private/confidential repos to skip?"*
- **Read-only always:** never create, edit, delete, commit, or push without explicit permission.
- **Zero secret leaks:** never print `.env`, API keys, tokens, or private keys. If committed, say *"credential file exists at `<path>` (not shown) — rotate the key"* and move on.
- **Skip junk:** `node_modules`, `.venv`, `venv`, `__pycache__`, `.git`, `dist`, `build`, large binaries, and datasets.

## 2. Evidence Discipline

- Cite actual file paths for every technical claim (check imports, not just manifests).
- Separate **Implemented** code from **Planned/TODO** README text.
- Judge maturity honestly (`Prototype` / `Experimental` / `Functional` / `Production-ready` / `Archived`). Working code ≠ production-ready.
- State clearly what you did *not* inspect.

## 3. Turn Split (Prevent Walls of Text)

- **>4–5 repos or full audit:** split across **2 turns**:
  - **Turn 2:** Compact audit per repo + ASCII Capability Map + relation table (note *"no meaningful relation"* where true; never force combos just because two repos use Python or AI). Ask which direction to pursue.
  - **Turn 3:** 2–3 concrete combinations (prefer reusing a module or chaining a pipeline over merging full repos; honestly say **Not worth it** when independent code or simple deterministic rules beat integration) + smallest validation experiment.
- **≤4 repos in Graveyard-to-Gold mode:** fit in **1 crisp turn (≤350 words)**:
  - **The Pattern:** where projects repeatedly stall (with commit/repo evidence).
  - **Undervalued Gold:** strongest reusable module/asset sitting neglected (cite path).
  - **1 Weekend (48h) Ship:** one concrete tool or micro-game built from existing pieces.
  - **1 Blunt Cut:** what to archive guilt-free.

Close by offering to turn the chosen build into a `BUILD_SPEC.md` or
`GREYBOX_SPEC.md` ([build-spec.md](build-spec.md)) — never write files unasked.
