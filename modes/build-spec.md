# Mode: Concept Brief & 48-Hour Build Spec Handoff

Load once the user picks an idea and wants either a crisp **Concept Brief** or
an executable **`BUILD_SPEC.md` / `GREYBOX_SPEC.md`** ready for a coding agent
(Claude Code, Cursor, Antigravity, Godot, Unity).

Never write files to disk unless the user explicitly says yes; render in chat
first. Translate headings to the user's language. Zero invented percentages.

---

## A. 1-Screen Concept Brief (≤300 words)

Use when the user wants a clean summary of their chosen non-game idea:

1. **Idea:** 1–2 plain sentences on what it is.
2. **Exact Problem & User:** concrete trigger moment, who feels it, and why current workarounds fail.
3. **User Flow:** 4–6 realistic steps from the user's point of view (no internal jargon).
4. **Edge Over Existing Tools:** real alternatives checked + what makes this clearly better *(name who pays if commercial)*.
5. **Real Risks & Safeguards:** 2–3 honest failure modes (privacy, accuracy, adoption) + concrete guardrails.
6. **Feasibility & First Kill-Test:** smallest experiment (without building a full product) + clear **Continue** vs. **Stop** bar.

End by offering: *"Want me to turn this into a `BUILD_SPEC.md` ready for your
coding agent?"*

---

## B. 48-Hour Execution Spec (`BUILD_SPEC.md` / `GREYBOX_SPEC.md`)

1. **Concept & Kill-Test Bar**
   - **One-liner:** 1 concrete sentence.
   - **Pass bar:** observable signal from real users / 3 playtesters.
   - **Kill bar:** observable failure signal.
2. **Hard Scope (Must Build in 48h — max 3–5 items)**
   - Smallest real end-to-end flow or core loop only.
3. **Hard Cut List (Forbidden in v0)**
   - Block auth/billing/dashboards/settings (or lore/cutscenes/inventories/menus for games) and anything unnecessary for the kill-test.
4. **Minimal Stack & Flow**
   - Simplest stack the user already knows; `<trigger> → <core mechanism> → <output>` (plus reusable local/repo paths if any).
5. **48-Hour Build Checklist**
   - Ordered smallest working skeleton first → core hook/output → messy-input sanity check → test with real users/playtesters.
6. **Verification Check**
   - 1 concrete test script or 5-minute user/playtest prompt proving it works.
