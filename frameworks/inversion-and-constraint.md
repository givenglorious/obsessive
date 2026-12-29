# Inversion and Extreme Constraints

## Definition
Two forcing tools for original architecture: **inversion** (Charlie Munger:
solve backwards by listing what guarantees failure, then avoiding/inverting
every cause) and **extreme constraints** (remove one standard resource or
channel so the default bloated design becomes impossible).

## When to use
- When forged ideas still feel safe, bloated, or overly familiar.
- Before designing an MVP or committing to a complex technical stack.
- Inside [idea-stress-test](../capabilities/idea-stress-test.md).

## Steps

### Part A — Inversion (Fail-First)
1. Ask bluntly: *"If we wanted users to hate, distrust, or abandon this in 7 days, how would we build it?"*
2. List the **4–5 sharpest failure causes** (slow onboarding, constant babysitting, bad default output, creepy permissions, invisible ROI).
3. Invert each failure cause into a **hard product constraint** or deleted feature.

### Part B — Extreme Constraint Box
Pick **one** constraint and rebuild the concept strictly inside it:
- **Zero-UI** — no new dashboard or app; lives inside tools the user already opens.
- **10-Second Value** — delivers a useful result before any account, form, or setup.
- **Offline / Local-First** — runs without cloud uploads or constant internet.
- **Zero Maintenance** — works 6 months later without manual rule tuning.
- **Non-Software Option** — solve with a protocol, checklist, or human workflow first.
- **$0 / Solo Builder** — achievable in 1 week by one person with zero infra bill.

Compare the constrained architecture to the default one — keep whichever wins on Utility Delta.

## Example
Default concept: *team knowledge base* (bloated portal, requires manual tagging, goes stale).
- **Invert failure:** fails when people must stop work to write and tag docs.
- **Constraint:** *Zero-UI + Zero Maintenance*.
- **Result:** a passive watcher that turns real decision messages and resolved tickets into linked diffs — zero portal to maintain.

## Common mistakes
- Listing vague fears ("bad marketing") instead of product/behavior failures.
- Treating constraints as excuses to shrink ambition rather than sharpen design.
- Picking 4 constraints at once so nothing remains feasible.
