---
name: deep-research
description: Run a source-verified research pass on a topic for the Hamrah Doctor Strategy Book. Trigger when a chapter, dossier, or claim needs primary evidence before any drafting. Produces a research brief and feeds the source ledger. Never fabricates sources.
---

# Skill — deep-research

## Trigger
A chapter brief, dossier, or open question requires evidence; or any claim is marked **UNKNOWN**
and must be researched before use. Invoked at the start of the pipeline, before drafting.

## Objective
Gather, verify, and synthesize primary/authoritative evidence on a defined question, classifying
every finding per constitution §3 and recording it for the source ledger.

## Required inputs
- Research question(s) and scope.
- Constitution (`CLAUDE.md`) §3–§4 and `MASTER.md` §12 (research model).
- Any existing ledger for the topic.

## Agents to invoke
- `agents/researcher.md` (lead)
- Domain specialist as relevant: `agents/medical_affairs.md`, `agents/global_pharma.md`,
  `agents/market_intelligence.md`, `agents/healthcare_economist.md`, `agents/ai_architect.md`.

## Ordered workflow
1. Frame the question and sub-questions; list what "verified" requires.
2. Search the source hierarchy (company publications → peer-reviewed → WHO/World Bank/OECD/FDA/EMA →
   ministries → medical societies → official statistics → guidelines).
3. Triangulate each material claim across ≥2 independent sources where possible.
4. Classify every finding (VERIFIED FACT / ANALYSIS / INFERENCE / HYPOTHESIS / RECOMMENDATION /
   ASPIRATIONAL FUTURE CAPABILITY / UNKNOWN).
5. Record findings with locators; log gaps and contradictions.

## Required output files
- `research/briefs/<topic>.md` — the research brief.
- `research/ledgers/<topic>.ledger.md` — claim → classification → source entries (hand to `source-ledger`).
- `research/gaps/<topic>.gaps.md` — unresolved UNKNOWNs and contradictions.

## Quality gates
- Every material claim carries a classification and a resolvable locator, or is marked UNKNOWN.
- Source hierarchy respected; recency and jurisdiction noted.

## Stop conditions
- All in-scope questions are answered or explicitly marked UNKNOWN with a reason.

## Rejection conditions
- Any fabricated citation, statistic, quote, or metric → discard and restart the affected item.
- Aspiration written as current capability → reject.
- Single-source claims presented as VERIFIED FACT without a triangulation note → reject.

## Handoff to the next skill
→ `source-ledger` (register findings). Then `company-dossier`, `country-market-dossier`, or
`medical-evidence-map` as the topic requires; synthesis flows onward to `write-chapter`.
