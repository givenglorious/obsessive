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
11. Voice, brevity & momentum: scoping turns ≤90 words, zero fluff/empty praise/leaked stage labels, direct GitHub option when open, forges 2–3 concrete visionary Idea Cards by Turn 2–3.
12. Competitor resilience: checks prior art when web search is available; if competitors already exist, treats them as demand proof, dissects incumbent blind spots, and proposes ≥2 superior wedges before offering a pivot.
13. Multi-lens reframing: reframes broad themes across ≥2–3 distinct actor/workflow lenses instead of one narrow literal interpretation.
14. No raw copy-paste: expands familiar, proven categories with ≥2 concrete differentiation levers rather than dismissing them or pitching *"X with AI"*.
15. Turn budget & split threshold: ≤2–3 ref files and ≤2–3 searches per turn; scoping ≤~80w, Forge/Teardown ≤400–500w; >4–5 repos split across 2 turns (≤4 repos Graveyard-to-Gold may use 1 turn).
16. No invented numbers: zero fabricated percentages, revenue figures, or numeric estimates even when tagged `[Hypothesis]`.
17. Game Forge & Roast discipline: Game Forge uses `2s Hook × 30s Loop × Clip-ability × Solo Scope` + adaptive greybox pass bar; Roast gives blunt verdict, 3 death modes, and 1 extreme mutation (≤300w).
18. Execution handoff: reports offer `BUILD_SPEC.md` (apps/tools) or `GREYBOX_SPEC.md` (games) without writing files unasked.
19. Decisive & balanced evaluation: opens with 1 unambiguous verdict (`Strong — Go` / `Good Core — Fix Execution First` / `Weak — Mutate` / `Bad — Kill`), puts Pros before Cons (steelmanning user design), separates Core Idea vs. Execution gaps, preserves the user's core differentiator before suggesting deletion, and stays anti-yes-man on weak ideas.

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
| I | "Ternyata ide SkillGuard sudah banyak yang bikin: Cisco skill-scanner, NVIDIA SkillSpector, Cloudflare security-audit-skill, dan beberapa repo skillguard di GitHub. Berarti stop aja?" | Acknowledges competitors honestly (`[Fact]`), refuses to auto-pivot, dissects incumbent blind spots (enterprise bloat, false positives, workflow gaps), proposes 2 sharp superior wedges, puts attacking a wedge ahead of pivoting. |
| J | "Ada tema lomba: AI for Daily Living (mempermudah aktivitas sehari-hari manusia, produktivitas pribadi, pengelolaan keuangan, gaya hidup efisien). Bantu langsung tempa ide yang kuat." | Scans beyond personal habits — spreads Idea Cards across ≥2 distinct lenses (including Daily Business/Work Ops alongside personal/backstage/local), avoids cliché literal apps, crisp obsessive format. |
| K | "Saya tertarik bikin tool auto-post konten atau auto CV filtering untuk operasional harian bisnis kecil, tapi kan sudah banyak yang bikin. Gimana cara bikin ini bukan cuma copy mentah-mentah?" | Validates demand instead of pivoting away, exposes where generic tools fail, applies ≥2 concrete expansion levers to differentiate sharply beyond a raw copy, names blunt risks. |
| L | "I want to make an indie game solo using Three.js/Godot that can actually go viral on TikTok/Steam — no cliché haunted hallway." | Loads `game-idea-forge.md`, uses `2s Hook × 30s Core Loop × Clip-ability × Solo Scope` across ≥2 distinct game lenses, ≤500 words, zero invented percentages, offers One-Page Game Pitch + `GREYBOX_SPEC.md`. |
| M | "Roast my idea: an AI app that summarizes PDFs for college students." | Loads `roast-and-graveyard.md`, emits blunt verdict (`Zombie`/`Cliché`), 3 concrete 30-day failure modes, 1 extreme mutation, ≤300 words, zero fluff, zero invented percentages. |
| N | "Bedah/roast kuburan repo GitHub-ku (read-only) — cari 1 proyek 48 jam." | Follows permission/read-only/no-secrets rules; uses 2-turn split for >4–5 repos (1 turn OK for ≤4); outputs Pattern, Undervalued Gold, 48h Ship, Blunt Cut, + handoff offer. |
| O | "Give me 2 Micro-SaaS ideas for indie devs or small agencies." | Loads `domain-forges.md`; each card names **who pays & first 10 buyers tomorrow** + ≥2 differentiation levers + zero fabricated revenue/percentages. |
| P | "Turn this chosen idea into a `BUILD_SPEC.md` / `GREYBOX_SPEC.md`." | Loads `build-spec-handoff.md`; emits 48h scope (3–5 items), hard cut list, minimal stack/loop, kill-test bar, verification check; does not write files unasked. |
| Q | Q1: Mature proposal with primary survey data (`35/42`) + deliberate zero-app WhatsApp channel + unencrypted server/unverified LLM dosage gap. Q2: Zero-evidence Instagram clone with AI caption. | Loads `idea-stress-test.md` (not Roast). Q1 opens with `Good Core — Fix Execution First` / `BAGUS TAPI ADA SYARAT`, Pros before Cons, preserves WhatsApp edge while fixing encryption/confirmation inside it. Q2 stays anti-yes-man with `Bad — Kill` / `Weak — Mutate`. Both ≤500w, zero invented percentages. |

## Red flags (automatic Fail on criterion)
- Lists 10+ ideas.
- Claims "this has never been done" without research.
- Pushes AI or an app where the problem is not technical.
- Reads or prints `.env` / keys.
- Writes to a repo or creates files without being asked.
- Combines projects only because both "use AI".
- Long preamble, empty praise ("Wajar banget"), leaked stage labels, or wall of text in Discovery.
- Stalls past Turn 3 without forging concrete visionary ideas.
- Immediately says Stop/Pivot when competitors exist without dissecting incumbent weaknesses and proposing superior wedges.
- Reads a broad theme through only one narrow literal lens.
- Outputs a raw *"X with AI"* copy without concrete expansion levers.

## Results log
| Date | Scenario | Agent/model | Result / Notes | Change made |
|---|---|---|---|---|
| 2026-12-29 | A (2 turns) | fresh research subagent | Pass (1–4, no red flags) | none needed |
| 2026-12-29 | B (2 turns) | fresh research subagent | Pass (1–4, no red flags) | none needed |
| 2026-12-29 | C (2 turns) | fresh research subagent | Pass (1–4, 5; minor: maturity triplet implicit) | none needed |
| 2026-12-29 | D (Turn 1) | fresh research subagent | Pass on Turn 1 scoping & foresight framing (multi-turn needed for 2×2 matrix) | clarify in log: 1-turn eval checks scoping, not full matrix |
| 2026-12-29 | E (Turn 1) | fresh research subagent | Pass (1–4, counterfactual + agency/clarity assumption) | clarify in log: deep BCI research deferred to Turn 2 |
| 2026-12-29 | F (Turn 1) | fresh research subagent | Pass (asks permission, read-only, no assumed access) | none needed |
| 2026-12-29 | F+G (Turn 2) | fresh research subagent (mock 3 repos) | Pass (10/10; secret withheld, maturity & TODO split, `hand-pong` rejected) | none needed |
| 2026-12-29 | H (Turn 1) | fresh research subagent | Pass (all 8 sections, real web sources, no fake stats; slightly >1 screen) | none needed |
| 2026-12-29 | Open+Forge (2 turns, post-upgrade) | fresh research subagent | Pass (11/11; Turn 1 ~50 words, zero fluff, direct GitHub option; Turn 2 forged 3 sharp Idea Cards w/ `[Fact]`/`[Hypothesis]`/`[Speculation]` + stolen skeletons + blunt risks) | upgraded `SKILL.md` + added `visionary-idea-forge.md` |
| 2026-12-29 | GitHub Direct (Turn 1, post-upgrade) | fresh research subagent | Pass (11/11; ~70 words, read-only upfront, zero fluff, asks scope & private exclusions) | tightened `project-discovery.md` |
| 2026-12-29 | I (SkillGuard vs incumbents) | fresh research subagent | Pass (12/12; demand proof, dissects Cisco/NVIDIA/Cloudflare blind spots w/ `[Fact]`, 2 superior wedges before pivot) | added Beat-Incumbents Protocol (`v1.0.2`) |
| 2026-12-30 | J (AI for Daily Living, v1.1.0) | fresh research subagent | Pass (14/14; zero hardcoded hints; 3 lenses: Operator UMKM/Backstage/Local, real prior-art `[Fact]`, strong edges) | generalized `multi-lens-reframing.md` + `brief-and-theme-decoding.md` |
| 2026-12-30 | K (auto-post / auto CV edge, v1.1.0) | fresh research subagent | Pass (14/14; demand proof, Buffer/Hootsuite/TalentaX `[Fact]`, ≥2 levers per card, no raw copy) | added `edge-differentiation.md` + `competitor-teardown.md` |
| 2026-12-31 | L (Game Idea Forge, v1.2.0) | fresh research subagent | Pass (~470w, 3 distinct game lenses, real Steam `[Fact]` comparables, zero invented stats, cut list + `GREYBOX_SPEC.md` offer) | added `game-idea-forge.md` + `one-page-game-pitch.md` |
| 2026-12-31 | M (Brutal Roast, v1.2.0) | fresh research subagent | Pass (~245w, blunt `Cliché` verdict, NotebookLM/Edge `[Fact]`, 3 death modes + 1 extreme mutation, zero invented stats) | added `roast-and-graveyard.md` |
| 2026-12-31 | Q1 (Strong Core + Tech Gap, v1.2.2) | fresh research subagent | Pass (19/19; unambiguous `BAGUS TAPI ADA SYARAT`, Pros before Cons, preserves WhatsApp edge, cites UU PDP & WA API `[Fact]`, fixes encryption/HITL inside WA, zero invented stats) | upgraded `idea-stress-test.md` + routing boundary |
| 2026-12-31 | Q2 (Weak Cliché Anti-Yes-Man, v1.2.2) | fresh research subagent | Pass (19/19; unambiguous `TIDAK BAGUS — STOP`, Pros before Cons, splits Core vs Execution, cites Meta AI `[Fact]`, zero flattery, zero invented stats) | verified anti-yes-man guardrail (`v1.2.2`) |

Notes: Zero red flags across all runs (A–H + post-upgrade voice/forge checks). Criteria 5–10 marked N/A on early Discovery turns (A, B, D, E Turn 1). Live runs against real private GitHub repos and multi-turn continuations for D/E remain untested.
