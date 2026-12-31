# Project Knowledge Mapping

Goal: one structured picture of the user's projects and how they relate,
without assuming they should be combined.

## Steps
1. Analyze each project ([github-analysis.md](github-analysis.md)).
2. Normalize capabilities into plain verbs + objects ("extract fields from
   documents", "track hands in video", "score text against criteria").
3. Build the tree:

```text
User Projects
├── Project A: OCR Document Extractor   [Functional]
│   ├── OCR
│   ├── LLM
│   └── Structured Data Extraction
├── Project B: CV Auto Checker          [Prototype]
│   ├── Document Processing
│   ├── AI Evaluation
│   └── Candidate Matching
└── Project C: Computer Vision Game     [Experimental]
    ├── Hand Tracking
    ├── Gesture Recognition
    └── Real-time Interaction
```

4. Build a relationship table. Relation types: shared technology, similar
   capability, related domain, reusable component, complementary feature,
   overlapping research interest, unfinished experiment.

| From | To | Relation | Evidence | Strength |
|---|---|---|---|---|
| A | B | complementary: A outputs structured text, B evaluates text | `A/extract.py`, `B/score.py` | Strong |
| B | C | none meaningful | — | — |

5. Summarize: capability clusters, the user's recurring interests, gaps (things
   the user keeps needing but never built), unfinished experiments worth revisiting.

## Rules
- "No meaningful relation" is a valid and useful result. Say it.
- Strength: Strong (data/pipeline fit), Medium (shared tech or domain), Weak (only both "use AI").
- Weak relations are not combination candidates.
- Keep the map; reuse it for later questions in the session.
- Stop after presenting the audit + map (Turn 2) and ask which projects or combinations to explore next — save cross-project combinations & Idea Cards for Turn 3.
