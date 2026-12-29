# Project Intelligence Report (template)

Use after analyzing the user's projects. Every technical claim cites a file.
Never include secrets. Mark what was not inspected.

```markdown
# Project Intelligence Report — <owner / folder>

Scope: <repos/folders inspected> · Access: read-only · Not inspected: <list, why>

## 1. Project Inventory
| Project | Language | Last activity | Maturity | Inspected depth (README / tree / code) |

## 2. Project Purpose and Status
Per project: purpose, problem, target users, status (with evidence).

## 3. Technical Capability Map
<tree from project-knowledge-mapping>

## 4. Reusable Components
| Component | Project / path | What it does | Maturity | Reuse effort |

## 5. Related Technologies
Shared stacks, models, APIs across projects.

## 6. Relationships Between Projects
| From | To | Relation | Evidence | Strength |
Include "no meaningful relation" rows where true.

## 7. Potential Project Combinations
2–3 candidates with verdict (Promising / Weak / Not worth it).

## 8. New Capabilities That Could Emerge
What becomes possible, for whom.

## 9. Technical Integration Challenges
Interfaces, data formats, maturity gaps, licensing.

## 10. Recommended Experiments
Smallest experiments first, each with success criterion.
```
