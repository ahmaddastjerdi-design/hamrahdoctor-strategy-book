---
name: strategic-fit-analysis
description: Synthesize verified dossiers and evidence into a strategic-fit analysis (capabilities vs. opportunities, partner fit, where-to-play/how-to-win). Trigger before writing a strategy chapter. Reasoned ANALYSIS/RECOMMENDATION built only on verified inputs.
---

# Skill — strategic-fit-analysis

## Trigger
A strategy chapter needs a synthesis step: matching Hamrah Doctor's capabilities to market/clinical
opportunities and assessing partner (e.g., CinnaGen) fit, before drafting.

## Objective
Turn verified dossiers and evidence maps into a defensible strategic-fit analysis, with reasoning
shown and every input traceable to the ledger.

## Required inputs
- Relevant `company-dossier`, `country-market-dossier`, `medical-evidence-map` outputs and ledgers.
- `MASTER.md` §1–§10 (thesis, architecture, value cases, expansion).

## Agents to invoke
- `agents/ceo.md` (lead), `agents/global_pharma.md`, `agents/market_intelligence.md`,
  `agents/healthcare_economist.md`.

## Ordered workflow
1. Restate the strategic question and the relevant thesis pillar.
2. Map capabilities vs. opportunities; assess partner fit and boundaries.
3. Derive where-to-play / how-to-win options; rank by evidence and defensibility.
4. Label every conclusion (ANALYSIS / INFERENCE / RECOMMENDATION); flag remaining UNKNOWNs.

## Required output files
- `research/analysis/fit_<topic>.md`
- Ledger updates in the topic ledger.

## Quality gates
- Every conclusion rests on a verified input or is labeled as inference/recommendation.
- No unverified market size or company fact enters the analysis.

## Stop conditions
- The fit analysis answers the strategic question with ranked, labeled conclusions.

## Rejection conditions
- Conclusions built on UNKNOWN inputs presented as fact → reject.
- CinnaGen fit implying ownership/control of the ecosystem → reject.

## Handoff to the next skill
→ `write-chapter`.
