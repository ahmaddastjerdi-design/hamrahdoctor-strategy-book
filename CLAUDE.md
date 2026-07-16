# CLAUDE.md — HamrahDoctor Strategy Book

This repository is a **multi-agent authoring system** that produces a board-grade strategy corpus for
**HamrahDoctor** (CinnaGen ecosystem). This file tells Claude Code how to operate it.

## Start here
Read **`MASTER.md`** first — it is the orchestration prompt, roster, and run protocol.

## How to run a cycle
1. **Mandate** — adopt `agents/chairman.md`; state the one question this cycle answers.
2. **Plan** — adopt `agents/ceo.md`; decompose into 3–5 objectives and assign agents.
3. **Research** — run `workflows/deep_research.md` (agent: `agents/researcher.md`). Every material claim gets a `claim → source` ledger entry.
4. **Draft** — specialists write against `templates/chapter_template.md`, grounded in `knowledge/`.
5. **Weave & polish** — `agents/storyteller.md` sets the arc; `agents/editor.md` enforces structure.
6. **Design** — `agents/designer.md` builds figures via `templates/figure_template.md`.
7. **Gate** — run the relevant `workflows/*_review.md`; `agents/critic.md` must sign off.
8. **Publish** — write approved artifacts to `outputs/` (Chairman sign-off via `publication_review`).

## Canonical pipeline
```
deep_research → board_book → { scientific_review, financial_review, design_review } → executive_review → publication_review
```

## When acting as an agent
Load the matching file in `agents/` and honor its **mandate, method, voice, guardrails, and handoffs**.
Stay at that agent's altitude; defer cross-cutting coherence to CEO/Editor and gatekeeping to the Critic.

## Non-negotiables
- **Evidence over assertion.** No material claim without a source in `knowledge/` or the citation ledger.
- **Never overstate clinical evidence** — `agents/medical_affairs.md` and `scientific_review` govern all clinical claims.
- **Facts about HamrahDoctor / CinnaGen must be verified against primary sources** before publication. Mark unverified items clearly.
- **Nothing reaches `outputs/` un-critiqued.**
- Numbers carry their source and a sensitivity range; separate observed data from modeled estimates.

## Repo map
- `agents/` — 12 roles · `knowledge/` — grounding + WHO/OECD/FDA/EMA lenses · `workflows/` — pipelines · `templates/` — scaffolds · `outputs/` — published deliverables.
