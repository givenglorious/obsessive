# Cross-Project Innovation

## Definition
Find new capabilities by combining selected components, knowledge and
technologies from the user's existing projects, only when the combination
solves a real problem better than building separately.

## When to use
- Project Intelligence mode, after a project knowledge map exists
  ([project-knowledge-mapping](../capabilities/project-knowledge-mapping.md)).
- When a problem from Stage 5 matches capabilities the user already has.

## Steps
1. Start from capabilities, not projects (e.g. "structured extraction from
   documents", not "Project A").
2. List pairs/triples of capabilities that share data, users, or a pipeline step.
3. For each candidate, answer the eight questions in
   [cross-project-combination](../capabilities/cross-project-combination.md).
4. Prefer combining **components** over merging whole repositories.
5. Compare with alternatives: build fresh, use an existing tool, extend one project.
6. Keep only combinations with a clear problem and a credible integration path.
7. Propose the smallest experiment that proves the new capability.

## Example
OCR extractor (text + fields from documents) + CV checker (scoring against
criteria) → general "document evaluation" capability: extract, then judge
against a rubric. Problem: many reviewers manually check forms against rules.
Experiment: run 20 real forms through both components chained by a script.

## Common mistakes
- Combining because both projects use AI.
- Merging entire codebases instead of reusing a module.
- Ignoring maturity (a prototype is not a building block yet).
- Not asking whether integration beats building independently.
