---
name: skeptical-board-review
description: Adversarial board-level review that tries to refute the chapter's thesis and every material claim. Trigger after citation-audit. Simulates a demanding board (chairman, CFO, CMO). Blocks on any surviving material weakness.
---

# Skill — skeptical-board-review

## Trigger
A chapter has passed `citation-audit` (gate 9).

## Objective
Attack the chapter as a skeptical board would and confirm the thesis and every material claim
survive; surface risks, weak logic, and overreach before executives ever see it.

## Required inputs
- Chapter draft, ledger, and all prior review reports.

## Agents to invoke
- `agents/critic.md` (lead), `agents/chairman.md`, `agents/ceo.md`; specialists as needed.

## Ordered workflow
1. Attempt to refute the core thesis and each material claim.
2. Stress logic, math, internal consistency, and hidden assumptions.
3. Test the "so what" for each executive persona (chairman, CFO, CMO, investor).
4. Classify findings: blocking / major / minor.
5. Record verdict and required rework.

## Required output files
- `reviews/<chapter>/skeptical_board_review.md` (findings by severity + verdict).

## Quality gates
- No surviving blocking finding; thesis and claims withstand refutation.
- Risks named explicitly.

## Stop conditions
- Verdict PASS with zero unresolved blocking findings.

## Rejection conditions
- Thesis or a material claim refuted and unrepaired → block.
- Decision-relevance missing for the intended audience → block.

## Handoff to the next skill
→ `executive-edit` (on PASS). On block → back to `write-chapter` / `deep-research`.
