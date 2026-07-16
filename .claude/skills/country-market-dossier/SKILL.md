---
name: country-market-dossier
description: Build a verified country/market profile (Iran, Afghanistan, Central Asian states) covering health system, regulation, data sovereignty, and adoption. Trigger for expansion or market chapters. Every figure sourced; gaps marked UNKNOWN.
---

# Skill — country-market-dossier

## Trigger
An expansion, market-sizing, or regional chapter needs a country's verified health-system and
market profile (Iran, Afghanistan, or a Central Asian state).

## Objective
Produce a sourced country dossier: health-system structure, spending, disease burden, digital
adoption, regulatory and data-sovereignty environment, and payer landscape.

## Required inputs
- Target country and scope.
- `deep-research` brief and ledger; `knowledge/MiddleEast.md`, `knowledge/CentralAsia.md`.
- `MASTER.md` §9–§10 (expansion logic).

## Agents to invoke
- `agents/researcher.md` (lead), `agents/market_intelligence.md`, `agents/healthcare_economist.md`.

## Ordered workflow
1. Compile health-system, spending, and burden data from WHO/World Bank/OECD/national statistics.
2. Document regulatory, privacy, and data-sovereignty constraints.
3. Assess digital adoption and payer structure.
4. Classify every figure; separate observed data from modeled estimates; mark gaps UNKNOWN.

## Required output files
- `research/dossiers/country_<name>.md`
- Ledger entries in `research/ledgers/country_<name>.ledger.md`.

## Quality gates
- Every number sourced with year and jurisdiction; no cross-country generalization without a note.
- No fabricated market sizes or regulations.

## Stop conditions
- Dossier complete to scope; gaps marked UNKNOWN.

## Rejection conditions
- Invented statistics, market sizes, or regulations → reject.
- Data from one country silently applied to another → reject.

## Handoff to the next skill
→ `strategic-fit-analysis` or `write-chapter` (expansion/market chapters).
