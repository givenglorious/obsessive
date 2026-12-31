# Build Spec Handoff (`BUILD_SPEC.md` / `GREYBOX_SPEC.md`)

A crisp 48-hour execution blueprint that turns a chosen idea into a spec you
can paste straight into **Claude Code, Cursor, Antigravity, Godot, or Unity**.
Only write a file to disk when the user explicitly confirms; otherwise render
it in chat. Translate headings to the user's language if requested.

```markdown
# <BUILD_SPEC or GREYBOX_SPEC> — <Project Name>

## 1. Concept & Kill-Test Bar
- **One-liner:** <1 concrete sentence>
- **Pass bar (continue):** <observable signal from real users / 3 playtesters>
- **Kill bar (stop/pivot):** <observable failure signal>

## 2. Hard Scope (Must Build in 48h — max 3–5 items)
1. <smallest working end-to-end flow / core loop>
2. ...

## 3. Hard Cut List (Forbidden in v0)
- <auth/billing/dashboards/settings OR lore/cutscenes/inventories/menus>
- <anything not needed to run the kill-test>

## 4. Minimal Stack & Architecture
- **Stack:** <simplest tools the user already knows>
- **Flow:** `<input / trigger> → <core logic / loop> → <output / payoff>`
- **Assets to reuse:** <paths from Project Intelligence, if any>

## 5. 48-Hour Build Checklist
1. [ ] Core skeleton running end-to-end (ugly is fine)
2. [ ] Primary hook / edge / 3 core SFX or key output verified
3. [ ] Error/edge sanity check on real messy inputs
4. [ ] Put in front of real testers / 3 friends

## 6. Verification Check
<How to prove it works before shipping: 1 concrete test script or 5-minute playtest prompt.>
```

Pair naturally with lean execution skills (e.g., `ponytail` or `superpowers`):
**Obsessive** defines *what deserves to exist*; the coding agent builds it cleanly.
