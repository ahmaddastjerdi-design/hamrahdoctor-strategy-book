---
name: company-dossier
description: Build a verified profile of a company (Hamrah Doctor, CinnaGen, or a competitor) for the Strategy Book. Trigger when a chapter needs company facts, strategy, or positioning. Only verified facts; unverifiable items are marked UNKNOWN, never invented.
---

# Skill — company-dossier

## Trigger
A chapter or analysis requires a company's verified profile (identity, offerings, footprint,
positioning) — e.g., Hamrah Doctor, CinnaGen, or a named competitor.

## Objective
Produce a fact-checked company dossier grounded in first-party and authoritative sources, with the
CinnaGen non-ownership boundaries (constitution §1, `MASTER.md` §8) preserved where relevant.

## Required inputs
- Company name and scope of interest.
- `deep-research` brief and ledger for the company.
- `knowledge/CinnaGen.md`, `knowledge/HamrahDoctor.md` as applicable.

## Agents to invoke
- `agents/researcher.md` (lead), `agents/global_pharma.md`, `agents/ceo.md` (positioning read).

## Ordered workflow
1. Assemble verified identity, offerings, footprint, and public strategy from primary sources.
2. Separate VERIFIED FACT from ANALYSIS/INFERENCE; mark gaps UNKNOWN.
3. For CinnaGen, state partnership boundaries explicitly (no ownership/control of data, physicians, or ecosystem).
4. Note any commercial-bias risks for the medical review to watch.

## Required output files
- `research/dossiers/company_<name>.md`
- Ledger entries appended to `research/ledgers/company_<name>.ledger.md`.

## Quality gates
- No invented strategy, pipeline, partnership, or metric.
- CinnaGen boundaries present and correct where CinnaGen appears.

## Stop conditions
- Profile complete to the scope, with all gaps explicitly UNKNOWN.

## Rejection conditions
- Fabricated company facts, pipelines, or partnerships → reject.
- CinnaGen implied to own/control the ecosystem → reject.

## Handoff to the next skill
→ `strategic-fit-analysis` (fit and positioning) or directly to `write-chapter`.
