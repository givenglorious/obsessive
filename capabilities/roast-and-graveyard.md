# Roast & GitHub Graveyard-to-Gold

Two high-signal, shareable modes built for brutally honest self-audits.
Keep both crisp, evidence-backed, fair, and **free of invented percentages**.

## Mode A — Brutal Roast (`"Roast my idea: ..."`)

**Trigger boundary:** Use **Brutal Roast** ONLY when the user explicitly asks to
be roasted (*"roast my idea"*, *"roast ideku"*, *"bantai ide ini"*). When the
user asks for an objective evaluation or test (*"is this good?"*, *"bagus
nggak?"*, *"analyze this proposal"*), route to **Decisive Idea Evaluation** in
[idea-stress-test](idea-stress-test.md) instead.

1 screen, **≤300 words** max. Run up to 2 quick prior-art searches if web
search is available (otherwise mark `[Assumption — prior art not checked]`).

```markdown
### Roast — <Idea Name>
**Verdict:** Zombie | Cliché | Sharp Wedge | Gold

**3 ways this dies in 30 days:**
1. <concrete failure mode — [Fact]/[Hypothesis]/[Assumption]>
2. <concrete failure mode>
3. <concrete failure mode>

**1 extreme mutation that saves it:**
<Apply 1–2 structural levers (deletion, role flip, trust layer, zero-UI, local
wedge) to turn this into a sharper concept.>
```

Close with 1 blunt question: *accept the mutation, defend one assumption, or
kill it?*

## Mode B — GitHub Graveyard-to-Gold (`"Roast / mine my dead GitHub repos"`)

Follow every safety rule in [project-discovery](project-discovery.md):
**read-only**, ask permission first, skip `.env`/secrets (never reveal keys),
cite real files/commits, and use the **2-turn split** for >4–5 repos or full audits
(Turn 2 = audit & map → Turn 3 = Graveyard-to-Gold; ≤4 repos may fit in 1 crisp turn, ≤350 words).

Output in compact *"Developer Wrapped"* style (**≤350 words**):

```markdown
### GitHub Graveyard-to-Gold — <owner / folder>
- **The Pattern:** <recurring habit where projects stall — cite real repo evidence>
- **Undervalued Gold:** <strongest reusable module/asset sitting neglected — cite path>
- **1 Weekend (48h) Ship:** <one concrete product/micro-game assembling existing pieces>
- **1 Blunt Cut:** <which repo/habit to archive guilt-free>
```

Close by offering to turn the 48h Ship into a
[`BUILD_SPEC.md` / `GREYBOX_SPEC.md`](../templates/build-spec-handoff.md).

## Rules
- Attack the **idea or system**, never the person.
- Never invent user counts, death probabilities, or percentages.
- Only cite repos and files actually inspected.
