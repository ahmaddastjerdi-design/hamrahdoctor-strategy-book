---
name: compile-volume
description: Assemble gate-complete chapters into a coherent volume with a unified throughline, front matter, and a consolidated source ledger. Trigger when every chapter in a volume has cleared all chapter gates. Blocks if any chapter is incomplete.
---

# Skill — compile-volume

## Trigger
Every chapter in a volume has passed all chapter gates through `visual-brief`.

## Objective
Compile the volume: order chapters into one narrative (the learning-loop throughline), add front
matter and executive summary, and consolidate the source ledger.

## Required inputs
- All gate-complete chapters, ledgers, visual briefs, and review reports for the volume.
- `MASTER.md` §13 (book architecture), `templates/executive_summary.md`.

## Agents to invoke
- `agents/ceo.md`, `agents/storyteller.md` (throughline), `agents/editor.md` (lead), `agents/critic.md`.

## Ordered workflow
1. Verify each chapter is gate-complete; **block on any chapter that is not.**
2. Order chapters; write transitions and the executive summary.
3. Consolidate per-chapter ledgers into a volume ledger.
4. Run a consistency pass (terms, units, citation style, throughline).

## Required output files
- `outputs/Volume_<n>/_compiled.md` (assembled volume).
- `outputs/Volume_<n>/_volume_ledger.md` (consolidated ledger).

## Quality gates
- No chapter missing a gate; throughline coherent; ledger consolidated.

## Stop conditions
- Volume assembled and internally consistent.

## Rejection conditions
- Any chapter not gate-complete → block the compile.
- Ledger gaps at volume level → block.

## Handoff to the next skill
→ `publication-qa`.
