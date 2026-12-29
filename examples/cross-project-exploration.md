# Example — Cross-Project Exploration (Project Intelligence)

Shows: tool check, permission, read-only evidence, knowledge map, rejecting a
weak combination, small experiment. Repo names are illustrative.

---

**User:** Can we combine some of my previous projects into something new?

**Agent:** I can read GitHub repos here (read-only; I won't change anything).
Which should I look at — your whole GitHub account, specific repos, or a local
folder? Anything confidential I should skip?

**User:** My GitHub, user `alex-dev`. Skip anything private.

**Agent:** Found 14 public repos. Most active ones:

| Repo | Language | Last push | Description |
|---|---|---|---|
| ocr-extractor | Python | 2 mo | Extract fields from invoices |
| cv-checker | Python | 6 mo | Score CVs vs. job description |
| gesture-game | JS | 1 yr | Hand-tracking browser game |
| … | | | |

I'll analyze these three in depth unless you want others.

**User:** Go.

**Agent:** *(github-analysis — evidence cited)*

- **ocr-extractor** — Functional. Implemented: Tesseract OCR
  (`ocr/engine.py`), LLM field extraction to JSON (`extract/llm.py`), tests
  (`tests/`). Planned only: table extraction (README TODO).
- **cv-checker** — Prototype. Implemented: PDF text parsing
  (`parse.py`), LLM rubric scoring (`score.py`). No tests. A `.env` file is
  committed (contents not shown — consider rotating the key).
- **gesture-game** — Experimental. Implemented: MediaPipe hand tracking
  (`src/hands.js`), gesture classifier with 4 gestures (`src/gestures.js`).

```text
alex-dev
├── ocr-extractor [Functional]: OCR · LLM extraction · JSON output
├── cv-checker    [Prototype]:  PDF parsing · LLM rubric scoring
└── gesture-game  [Experimental]: hand tracking · gesture recognition
```

| From | To | Relation | Strength |
|---|---|---|---|
| ocr-extractor | cv-checker | Pipeline: structured JSON → rubric scoring | Strong |
| gesture-game | others | Only "uses ML" | Weak |

**Combination 1 — ocr-extractor + cv-checker → document evaluation**
- New capability: extract any scanned document, then judge it against rules.
- Problem: manual checking of forms against requirements (admissions, HR,
  grants) [Assumption — verify with 2–3 people who do this].
- Integration: JSON from `extract/llm.py` into `score.py` prompt; one script.
- Blocker: cv-checker lacks tests; OCR quality on photos untested.
- Better than independent? Yes — both halves exist.
- Verdict: **Promising.**

**Combination 2 — gesture-game + cv-checker** — no shared data, users or
pipeline. Verdict: **Not worth it.** Better path for gesture-game alone:
*transfer* to physical-education exercises (see project-evolution).

**Smallest experiment:** run 20 real scanned forms through
extract → score; compare with a human reviewer's decisions. Success = the
pipeline flags the same problems in most cases.

Want the full Cross-Project Innovation Proposal for Combination 1, or an
Idea Concept Report?
