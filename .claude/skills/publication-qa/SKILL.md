---
name: publication-qa
description: Final quality gate before publication — verify a compiled volume cleared every prior gate, has complete evidence integrity, and is board-ready. Trigger after compile-volume. Chairman sign-off required; no auto-publish, no next phase without explicit approval.
---

# Skill — publication-qa

## Trigger
A volume has been assembled by `compile-volume` (gate 12, final).

## Objective
Confirm the volume is publication-ready: every gate cleared, evidence intact, style consistent, and
constitution-compliant — then route to Chairman sign-off.

## Required inputs
- Compiled volume, volume ledger, and the full review trail for every chapter.

## Agents to invoke
- `agents/critic.md` (lead), `agents/editor.md`, `agents/chairman.md` (sign-off).

## Ordered workflow
1. Confirm every chapter passed all twelve gates (evidence of each review present).
2. Full-volume evidence-integrity check: every claim classified and sourced; no fabrication.
3. Consistency and publication-grade quality pass.
4. Produce the QA verdict; obtain explicit Chairman sign-off.

## Required output files
- `reviews/Volume_<n>/publication_qa.md` (final checklist + verdict + sign-off record).

## Quality gates
- Zero unresolved blocking issues across the volume.
- Complete evidence integrity; constitution §3/§5/§6 satisfied throughout.

## Stop conditions
- Verdict PASS and Chairman sign-off recorded.

## Rejection conditions
- Any chapter missing a gate, any unverified citation, or any fabrication → block publication.
- No sign-off → not published.

## Handoff to the next skill
→ Publish to `outputs/`. **Do not auto-merge and do not begin the next phase without explicit
human approval** (constitution §8). Pipeline ends here.
