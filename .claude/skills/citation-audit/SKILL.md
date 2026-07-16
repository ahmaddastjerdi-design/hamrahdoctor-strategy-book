---
name: citation-audit
description: Verify every claim in a chapter is classified and backed by a resolvable source, and the source ledger is complete. Trigger after market-review. This is the hard evidence gate — a chapter cannot advance if any citation is unverified or any claim is unsupported.
---

# Skill — citation-audit

## Trigger
A chapter has passed `medical-review` and `market-review` (gate 8).

## Objective
Prove the chapter's evidence integrity: every material claim classified (§3) and tied to a resolvable
source (§4), with a complete ledger.

## Required inputs
- Chapter draft and `research/ledgers/<chapter>.ledger.md`.

## Agents to invoke
- `agents/researcher.md` (lead), `agents/critic.md`, `agents/editor.md`.

## Ordered workflow
1. Cross-check every material claim in the draft against a ledger row.
2. Resolve every source locator; confirm it supports the claim.
3. Confirm each claim's classification is correct and honestly applied.
4. List any orphan claims, dead sources, or misclassifications.
5. Record verdict.

## Required output files
- `reviews/<chapter>/citation_audit.md` (claim-by-claim result + verdict).

## Quality gates
- 100% of material claims have a resolvable, supporting source or an honest UNKNOWN label.
- No fabricated or non-resolving citation anywhere.

## Stop conditions
- Verdict PASS: ledger complete, all sources resolve.

## Rejection conditions
- **Any unverified citation or unsupported claim → chapter does not advance.**
- Aspiration mislabeled as VERIFIED FACT → block.

## Handoff to the next skill
→ `skeptical-board-review` (on PASS). On block → back to `deep-research` / `source-ledger`.
