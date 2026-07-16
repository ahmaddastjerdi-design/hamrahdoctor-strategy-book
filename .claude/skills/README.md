# Project Skills — Hamrah Doctor Strategy Book

Reusable, composable skills that operationalize the constitution (`CLAUDE.md` §7 gates) and the
blueprint (`MASTER.md` §16). Each skill is a `SKILL.md` defining its **trigger, objective, required
inputs, agents to invoke, ordered workflow, required output files, quality gates, stop conditions,
rejection conditions, and handoff** to the next skill.

## Hard rule (constitution §3, §7)
**A chapter must not advance if evidence is missing or citations are unverified.** This is enforced
as a rejection/stop condition in `write-chapter`, `medical-review`, `market-review`, and
`citation-audit`.

## The pipeline

```
             ┌─────────────── research & evidence ───────────────┐
             │  deep-research → source-ledger                     │
             │       ├─ company-dossier                           │
             │       ├─ country-market-dossier                    │
             │       └─ medical-evidence-map                      │
             │                    ↓                               │
             │            strategic-fit-analysis                  │
             └────────────────────┬──────────────────────────────┘
                                  ↓
   write-chapter → medical-review → market-review → citation-audit
        → skeptical-board-review → executive-edit → visual-brief
                                  ↓  (per chapter, all gates cleared)
                            compile-volume → publication-qa → publish*
```

`*` No auto-publish and no next phase without explicit human approval (constitution §8).

## Handoff chain

| Skill | Hands off to |
|---|---|
| deep-research | source-ledger → (dossiers / evidence-map) |
| company-dossier | strategic-fit-analysis / write-chapter |
| country-market-dossier | strategic-fit-analysis / write-chapter |
| medical-evidence-map | write-chapter (re-checked at medical-review) |
| source-ledger | citation-audit (feeds every gate; maintained continuously) |
| strategic-fit-analysis | write-chapter |
| write-chapter | medical-review |
| medical-review | market-review |
| market-review | citation-audit |
| citation-audit | skeptical-board-review |
| skeptical-board-review | executive-edit |
| executive-edit | visual-brief |
| visual-brief | compile-volume (when all chapters gate-complete) |
| compile-volume | publication-qa |
| publication-qa | publish (Chairman sign-off) — pipeline ends |

## Working-file conventions
- Research: `research/briefs/`, `research/dossiers/`, `research/evidence-maps/`, `research/analysis/`
- Ledgers: `research/ledgers/*.ledger.md` (source material — never deleted)
- Chapters: `outputs/Volume_<n>/` (drafts preserved; history not overwritten)
- Reviews: `reviews/<chapter>/` and `reviews/Volume_<n>/` (review trail preserved)
