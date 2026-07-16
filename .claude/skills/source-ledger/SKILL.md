---
name: source-ledger
description: Create and maintain the per-chapter/per-topic source ledger (claim -> classification -> source) required by the constitution. Trigger continuously as claims are made. The ledger is the object audited by citation-audit; a chapter cannot pass without it.
---

# Skill — source-ledger

## Trigger
Any time a meaningful claim is created or changed, in research or drafting. Maintained continuously,
not once.

## Objective
Keep a complete, current ledger mapping every material claim to its evidence class and source, so the
citation audit and skeptical review can verify the chapter.

## Required inputs
- Draft or brief containing claims.
- Constitution §3 (classification) and §4 (sources).

## Agents to invoke
- `agents/researcher.md` (lead), `agents/editor.md` (consistency).

## Ordered workflow
1. Extract every material claim from the artifact.
2. Assign each a classification (VERIFIED FACT / ANALYSIS / INFERENCE / HYPOTHESIS / RECOMMENDATION /
   ASPIRATIONAL FUTURE CAPABILITY / UNKNOWN).
3. Attach a resolvable source (or mark UNKNOWN and queue for `deep-research`).
4. Keep the ledger in sync as the draft changes.

## Required output files
- `research/ledgers/<chapter-or-topic>.ledger.md` — table: claim | class | source | locator | notes.

## Quality gates
- Every material claim has a ledger row; no orphan claims.
- No VERIFIED FACT without a resolvable source.

## Stop conditions
- Ledger covers 100% of the artifact's material claims.

## Rejection conditions
- A claim in the draft with no ledger row → the draft cannot advance.
- A source that does not resolve, or a fabricated citation → reject the row and the claim.

## Handoff to the next skill
→ `citation-audit` (formal verification). Feeds every review gate.
