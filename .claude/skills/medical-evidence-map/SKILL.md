---
name: medical-evidence-map
description: Map the clinical evidence and guidelines for a disease pathway (diabetes, MS, oncology, etc.) for the Strategy Book. Trigger for any medical or disease-program content. Evidence-graded, guideline-anchored, brand-neutral; CDS stays advisory.
---

# Skill — medical-evidence-map

## Trigger
A disease-program or clinical chapter needs an evidence map — burden, guidelines, evidence grades,
and safety considerations for a condition.

## Objective
Produce an evidence-graded, guideline-anchored map for a clinical topic that any downstream clinical
claim can be checked against, upholding constitution §5 (advisory CDS, physician autonomy, no bias).

## Required inputs
- Condition/pathway in scope.
- `deep-research` brief and ledger; `knowledge/clinical_intelligence.md`, `knowledge/learning_health_system.md`.
- Relevant guidelines and peer-reviewed sources.

## Agents to invoke
- `agents/medical_affairs.md` (lead), `agents/researcher.md`.

## Ordered workflow
1. Summarize disease burden and definition from authoritative sources.
2. Map guideline consensus (society/national) and grade the evidence.
3. Flag safety, off-label, and region-specific caveats.
4. State physician-autonomy and advisory-CDS framing for downstream use.

## Required output files
- `research/evidence-maps/<condition>.md`
- Ledger entries in `research/ledgers/<condition>.ledger.md`.

## Quality gates
- Every clinical claim graded and guideline-linked; caveats explicit.
- No product-biased framing; CDS advisory only.

## Stop conditions
- Map covers burden, guidelines, evidence grades, and safety for the pathway.

## Rejection conditions
- Fabricated medical statistics or guideline claims → reject.
- Any implied product-biased prescribing → reject.
- Marketing claim outrunning evidence → reject.

## Handoff to the next skill
→ `write-chapter` (grounding), and referenced again at `medical-review`.
