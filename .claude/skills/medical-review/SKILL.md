---
name: medical-review
description: Specialty medical review gate for any chapter with clinical content. Trigger after write-chapter. Enforces evidence grading, guideline alignment, advisory-only CDS, explicit physician autonomy, and no product-biased prescribing. Blocks on any medical defect.
---

# Skill — medical-review

## Trigger
A chapter first draft containing clinical or disease-program content is ready (gate 6).

## Objective
Guarantee clinical soundness and safety per constitution §5 before the chapter proceeds.

## Required inputs
- Chapter draft and its ledger.
- Relevant `medical-evidence-map` output.

## Agents to invoke
- `agents/medical_affairs.md` (lead), `agents/critic.md` (adversarial check).

## Ordered workflow
1. Extract every clinical claim; check evidence grade and guideline alignment.
2. Verify CDS content is advisory and physician autonomy is explicit.
3. Check for product-biased prescribing or marketing overreach.
4. Flag safety, off-label, consent, and region-specific issues.
5. Record verdict and required fixes.

## Required output files
- `reviews/<chapter>/medical_review.md` (findings + verdict; preserve history).

## Quality gates
- Every clinical claim graded and guideline-linked.
- CDS advisory; physician autonomy explicit; no product bias.

## Stop conditions
- Verdict PASS with zero blocking clinical issues.

## Rejection conditions
- Overstated or unsourced clinical claim → block.
- Implied product-biased prescribing, or CDS framed as decisive → block.
- Missing evidence for a clinical claim → **chapter does not advance.**

## Handoff to the next skill
→ `market-review` (on PASS). On block → back to `write-chapter` / `deep-research`.
