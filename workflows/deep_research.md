# Workflow — Deep Research

**Goal:** Produce a sourced, verified research brief for a given question.

## Inputs
- Research question(s) from CEO / specialists
- Knowledge base + external sources

## Agents
Researcher (lead) → specialists (domain input) → Critic (verification)

## Steps
1. **Frame** the question and sub-questions.
2. **Fan out** searches across ≥2 independent sources per claim.
3. **Grade** sources (quality, recency, jurisdiction).
4. **Synthesize** into a brief with a claim→source ledger.
5. **Log** gaps and contradictions.
6. **Verify:** Critic spot-checks material claims.

## Gate
No claim enters downstream drafts without a ledger entry.

## Output
`research_brief_<topic>.md` + updated citation ledger.
