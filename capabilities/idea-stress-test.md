# Idea Stress-Test (Pre-Mortem Red-Team)

Goal: try to **kill your favorite idea in 1 turn** before wasting weeks
building it. Expose lethal flaws early, then convert each into a design fix or
the smallest kill-test.

## Steps
Assume: *"12 months after launch, nobody uses this. Why?"*
Attack the concept from **5 blunt angles**:

1. **Adoption & Setup Friction** — would a busy user finish setup in <2 minutes?
   What habit change does it demand?
2. **Accuracy / Messy-Data Cliff** — where do real inputs (typos, slang, bad
   scans, edge cases, multi-format docs) break the core promise?
3. **Trust, Privacy & Distribution** — why would someone hesitate to grant
   access/data or pay? How does the first user even find it?
4. **Incumbent Response** — if this works, could an existing giant copy it in
   one release cycle? What moat or workflow lock-in actually protects it?
5. **Maintenance & Unit Cost Drag** — API bills, drifting formats, manual rule
   updates, or human review bottlenecks that quietly kill sustainability.

Cross-check with [inversion-and-constraint](../frameworks/inversion-and-constraint.md)
when fixing the top flaws.

## Output (compact)
```markdown
### Stress-Test — <Concept Name>
| Surface | Lethal Failure Mode | Fix OR Smallest Kill-Test |
|---|---|---|
| Adoption | ... | ... |
| Data/Accuracy | ... | ... |
| Trust/Dist. | ... | ... |
| Incumbent | ... | ... |
| Maintenance | ... | ... |

**Verdict:** Build-test / Narrow first / Kill (because ...)
**Single kill-test to run first:** <concrete 1–3 day experiment + pass/fail bar>
```

## Rules
- Be genuinely adversarial — praise kills good ideas by hiding blind spots.
- Do not invent failure statistics; label `[Hypothesis]` / `[Assumption]`.
- Keep it tight enough to read in 30 seconds.
