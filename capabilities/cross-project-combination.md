# Cross-Project Combination

Goal: evaluate candidate combinations honestly. Method background:
[cross-project-innovation](../frameworks/cross-project-innovation.md).

## Candidate selection
Only Strong or Medium relations from the knowledge map. Prefer combinations
where one project's output is another's input, or where they serve the same
user at different steps.

## Evaluate each candidate (all eight)
1. **Projects involved** — which ones, which components (paths).
2. **Reusable capabilities** — what exactly is reused, at what maturity.
3. **New capability** — what exists only after combining.
4. **Problem solved** — for whom; is the pain real? [Fact]/[Assumption]
5. **Why meaningful** — why this combination and not a random one.
6. **Integration required** — interfaces, data formats, glue code, infrastructure.
7. **Limitations** — what could block it (maturity, licensing, data, performance).
8. **Integration vs. independent** — is combining better than building fresh,
   using an existing tool, or extending one project? Say if it is not.

## Combination shapes
- **Component reuse** — lift one module into another project (cheapest).
- **Pipeline** — chain outputs → inputs via a script or API.
- **Platform** — generalize a shared core used by several products.
- **Full merge** — rarely justified; explain why if proposed.

## Output
For 2–3 candidates, a short block each:
```text
Combination: A(extract) + B(score) → document evaluation
New capability: judge any form against a rubric
Problem: manual compliance checking (admins, HR, schools) [Assumption: verify]
Integration: JSON from A → B prompt; ~1 script
Blocker: B is a prototype without tests
Better than independent? Yes — both halves exist; only glue is new
Smallest experiment: 20 real forms, measure agreement with a human reviewer
Verdict: Promising / Weak / Not worth it
```
Then offer a full [Cross-Project Innovation Proposal](../templates/cross-project-innovation-proposal.md)
for the one the user picks.
