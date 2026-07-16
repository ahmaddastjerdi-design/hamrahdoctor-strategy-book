---
name: executive-edit
description: Executive polish pass — tighten a reviewed chapter to publication-grade, decision-first prose for a senior readership. Trigger after skeptical-board-review. Removes clichés, filler, and repetition without altering verified meaning.
---

# Skill — executive-edit

## Trigger
A chapter has passed `skeptical-board-review` (gate 10).

## Objective
Bring the chapter to publication-grade executive quality per constitution §6, without changing any
verified claim or its evidence class.

## Required inputs
- Chapter draft and its ledger; prior review reports.

## Agents to invoke
- `agents/editor.md` (lead), `agents/storyteller.md`, `agents/ceo.md`.

## Ordered workflow
1. Lead with the decision and the takeaway; tighten structure.
2. Cut AI clichés, marketing language, filler, repetition, unsupported futurism.
3. Enforce consistent terminology, units, and citation style.
4. Confirm no claim or classification was altered by the edit (ledger unchanged in substance).

## Required output files
- `outputs/Volume_<n>/<chapter>.md` (updated; prior draft preserved in history).

## Quality gates
- Executive, clear, restrained, original, publication-grade.
- No verified claim or evidence class changed.

## Stop conditions
- Chapter reads as board-ready prose with intact evidence.

## Rejection conditions
- Edit introduces an unsupported claim or softens an UNKNOWN into a fact → reject the edit.
- Style still contains clichés/filler → not done.

## Handoff to the next skill
→ `visual-brief`.
