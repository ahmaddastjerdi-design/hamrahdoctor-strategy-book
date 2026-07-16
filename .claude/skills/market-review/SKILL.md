---
name: market-review
description: Market and economics review gate for a chapter. Trigger after medical-review. Re-checks market sizing, unit economics, pricing/access logic, and competitive claims; every number sourced with a sensitivity range. Blocks on unsourced or unrealistic figures.
---

# Skill — market-review

## Trigger
A chapter has passed `medical-review` and contains market, economic, or competitive claims (gate 7).

## Objective
Validate all market and economic content: sizing, segmentation, unit economics, pricing/access, and
competitive positioning, per `MASTER.md` §5–§10 and constitution §3–§4.

## Required inputs
- Chapter draft and ledger; relevant `country-market-dossier` and `strategic-fit-analysis`.

## Agents to invoke
- `agents/market_intelligence.md` (lead), `agents/healthcare_economist.md`, `agents/critic.md`.

## Ordered workflow
1. Re-derive market sizes (top-down vs bottom-up) and reconcile.
2. Check unit economics and require sensitivity ranges on estimates.
3. Test pricing/access against verified value and reimbursement pathways.
4. Verify competitor claims are sourced; separate observed from modeled.
5. Record verdict and required fixes.

## Required output files
- `reviews/<chapter>/market_review.md` (findings + verdict).

## Quality gates
- Every number sourced; every estimate carries a sensitivity range.
- No fabricated market size, competitor claim, or projection.

## Stop conditions
- Verdict PASS with zero blocking economic issues.

## Rejection conditions
- Unsourced or fabricated figures → block.
- Point estimates with no sensitivity → block.
- Missing evidence → **chapter does not advance.**

## Handoff to the next skill
→ `citation-audit` (on PASS). On block → back to `write-chapter` / `deep-research`.
