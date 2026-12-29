# Example — Problem Exploration (Deep Exploration)

Shows: investigating real situations and root causes before any solution;
willingness to conclude a direction is weak.

---

**User:** I want to discover overlooked problems in everyday life.

**Agent:** Let's look for friction people have stopped noticing. Which
everyday setting do you know best — home, commuting, work, shopping, health,
or dealing with institutions (forms, government, banks)?

**User:** Dealing with institutions. Forms drive me crazy.

**Agent:** Think of the last form that frustrated you. What happened, step by
step?

**User:** A visa form. I filled 6 pages, uploaded documents, got rejected
weeks later for a missing stamp.

**Agent:** *(Stage 2 — observation)*
- [Fact, your case] the error was found weeks after submission.
- [Assumption] many rejections are for fixable, mechanical errors.

*(Root Cause Analysis)* Why weeks? Checking happens in a batch queue.
Why found late? Validation is human and happens only after submission.
Why not checked at upload? Rules live in officers' heads and PDFs, not in
the system. → Root cause candidate: **rules are not machine-readable at the
point of submission.**

*(Stage 3)* Assumption people accept: "the institution checks, the applicant
waits." What if checking happened while you fill it in?

Before solutions — do you want me to research how common these rejections
are and what already exists?

**User:** Yes.

**Agent:** *(Research, labeled)*
- [Fact — cite sources found] some e-government portals already validate
  fields at entry.
- [Unknown] public data on rejection reasons is scarce; I could not verify
  what share are mechanical.
- Existing: form validators, document-checklist services, immigration lawyers.
- Gap: document *content* (stamps, dates, matching names) is rarely checked
  before submission.

*(Stage 5)* Opportunity:
> Applicants get rejected late for fixable document errors because the rules
> are not machine-readable at submission. Existing validators check fields,
> not document contents. Document understanding is now cheap enough to check
> contents at upload.

*(Stage 7 — reality check)* Barriers: institutions must publish rules; legal
liability if the checker is wrong; privacy of identity documents. This may be
stronger as a tool *for institutions* than for applicants.

Do you want to go deeper on this one, or look at another everyday setting
first?
