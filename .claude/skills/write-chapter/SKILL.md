---
name: write-chapter
description: Draft a Strategy Book chapter from a chapter brief plus verified dossiers, evidence maps, and fit analysis. Trigger after research/synthesis is complete. A chapter must NOT be drafted or advanced if evidence is missing or citations are unverified.
---

# Skill — write-chapter

## Trigger
A chapter brief exists and its supporting research (dossiers, evidence maps, fit analysis, ledger)
is complete. This is the "specialist synthesis → chapter brief → first draft" segment of the gates.

## Objective
Produce a publication-grade first draft that argues the chapter's point on verified evidence, in the
house style (constitution §6), with a complete source ledger.

## Required inputs
- Chapter brief and `templates/chapter_template.md`.
- Relevant dossiers, evidence maps, fit analyses, and the topic ledger.
- `MASTER.md` (frame) and `CLAUDE.md` (standards).

## Agents to invoke
- Lead specialist for the chapter's domain; `agents/storyteller.md` (throughline),
  `agents/editor.md` (structure/style), `agents/researcher.md` (ledger sync).

## Ordered workflow
1. Confirm the ledger covers all intended claims — **if evidence is missing, stop and return to `deep-research`.**
2. Write purpose sentence and key takeaway; draft against the template.
3. Keep the care→monitoring→evidence→learning throughline where relevant.
4. Label claims per §3; keep the ledger in sync (via `source-ledger`).
5. Apply house style; cut filler, clichés, and unsupported futurism.

## Required output files
- `outputs/Volume_<n>/<chapter>.md` (draft; preserve prior drafts, do not overwrite history).
- Updated `research/ledgers/<chapter>.ledger.md`.

## Quality gates
- Purpose + takeaway present; template structure followed.
- Every material claim classified and in the ledger.

## Stop conditions
- First draft complete with a complete ledger.

## Rejection conditions
- **Any material claim without a verified source or UNKNOWN label → chapter does not advance.**
- Fabricated content of any kind → reject.
- Aspiration written as current capability, or product-biased clinical framing → reject.

## Handoff to the next skill
→ `medical-review`.
