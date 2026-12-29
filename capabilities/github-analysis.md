# GitHub / Repository Analysis

Goal: describe what a project **actually does**, with file evidence.
Works for GitHub repos and local folders alike.

## Efficient reading (GitHub via `gh`, read-only)
```bash
gh repo list <owner> --limit 100 --json name,description,primaryLanguage,isPrivate,isArchived,pushedAt
gh repo view <owner>/<repo> --json description,languages,repositoryTopics,pushedAt,isArchived
gh api repos/<owner>/<repo>/git/trees/HEAD?recursive=1 --jq '.tree[].path'
gh api repos/<owner>/<repo>/contents/README.md --jq .content   # base64
gh api repos/<owner>/<repo>/commits?per_page=20 --jq '.[].commit.message'
```
Read the tree first, then only the files you need. Do not clone unless the
user agrees and the repo is large enough to need it.

## What to record per project

**Identity** — name, main purpose, problem addressed, target users, status.

**Technical capabilities** — languages, frameworks, libraries, models and
algorithms, APIs and integrations, data processing, reusable modules.

**Innovation potential** — what is interesting, what can be reused, remaining
limits, other domains that could use it, what integration could unlock.

**Maturity** — one of: Prototype · Experimental · Functional · Production-ready · Archived.
Evidence for maturity: tests, CI, error handling, config, deployment files,
recent activity, open issues, docs. Working code alone ≠ production-ready.

## Evidence rules
- Every technical claim cites a file: "OCR via Tesseract (`src/ocr.py`, `requirements.txt`)".
- Separate **Implemented** (code exists and is wired) from **Documented/Planned**
  (README or TODO only) from **Inferred** (your guess, marked [Assumption]).
- A dependency in a manifest is not proof the feature is used; check imports.
- If you only read the README, say so.

## Output per project (compact)
```text
### <name>  — <Maturity>
Purpose: ...
Implemented: capability (evidence file), ...
Planned only: ...
Reusable components: module/path — what it does
Limits: ...
Could transfer to: domain — why
```
