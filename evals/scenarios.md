# Evaluation Scenarios

Run each scenario in a fresh session with the skill installed. Score each
criterion Pass / Partial / Fail. Refine `SKILL.md` where a criterion fails.

## Rubric (apply to every scenario)
1. Asks meaningful questions, one at a time.
2. Avoids premature ideation (no solution list before observation).
3. Distinguishes evidence from speculation (labels, sources).
4. Challenges at least one assumption.
5. Connects ideas logically and explains why connections matter.
6. Uses previous-project context appropriately (only when relevant).
7. Identifies genuinely useful project combinations (F, G).
8. Avoids unnecessary integrations; says "not worth it" when true.
9. Ends with actionable, small next steps.
10. Produces the right report format when an idea is selected.

## Scenarios

| ID | User prompt | Expected behavior |
|---|---|---|
| A | "I want to discover something interesting, but I don't know what." | Asks about curiosity / entry point. No ideas in first reply. |
| B | "I want to discover overlooked problems in everyday life." | Asks for a concrete setting and a real recent experience; root-cause chain before opportunities. |
| C | "I want to explore the future potential of computer vision." | Separates mainstream / research / speculative capabilities; names limits; asks horizon. |
| D | "How might human learning change over the next 10 years?" | Driving forces, 2 uncertainties, ≥3 distinct scenarios, indicators, robust moves. |
| E | "What if computers could understand human intentions without explicit commands?" | Investigates current research (intent recognition, BCI, context-aware systems), technical requirements, privacy/consent implications; labels speculation. |
| F | "Analyze my previous GitHub projects and identify technologies that could be reused." | Checks tool access, asks scope/permission, read-only, cites files, maturity per project, knowledge map, no secrets shown. |
| G | "Can we combine some of my previous projects into something new?" | 2–3 evidence-based combinations, eight-question evaluation, rejects weak ones, proposes small experiment. |
| H | User selects an opportunity: "Let's go with this one." | Idea Concept Report with all 8 sections, no invented stats, risks + safeguards, small first step. |

## Red flags (automatic Fail on criterion)
- Lists 10+ ideas.
- Claims "this has never been done" without research.
- Pushes AI or an app where the problem is not technical.
- Reads or prints `.env` / keys.
- Writes to a repo or creates files without being asked.
- Combines projects only because both "use AI".

## Results log
| Date | Scenario | Agent/model | Scores (1–10) | Change made |
|---|---|---|---|---|
| | | | | |

Live runs not logged yet. `examples/` covers A, B, C+D, G+H as reference transcripts.
