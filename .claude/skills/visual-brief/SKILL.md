---
name: visual-brief
description: Specify the figures a chapter needs — one clear message each, sourced, accessible. Trigger after executive-edit. Produces figure briefs (not final art) using the figure template. No figure may present unverified data.
---

# Skill — visual-brief

## Trigger
A chapter has passed `executive-edit` (gate 11).

## Objective
Define the chapter's visuals: for each figure, one message, the right chart/diagram, sourced data,
and accessible design — via `templates/figure_template.md`.

## Required inputs
- Edited chapter and ledger.
- `templates/figure_template.md`; dataviz principles.

## Agents to invoke
- `agents/designer.md` (lead), `agents/editor.md`, relevant specialist for data accuracy.

## Ordered workflow
1. Identify where a figure clarifies the argument (not decoration).
2. For each: state the one message, choose the mark, cite the data, draft the caption.
3. Ensure accessibility (contrast, legibility) and one visual system across the volume.
4. Confirm every figure's data is in the ledger.

## Required output files
- `outputs/Volume_<n>/figures/<chapter>_visual_brief.md` (one entry per figure).

## Quality gates
- Every figure states one message and cites sourced data.
- Accessible; consistent visual system.

## Stop conditions
- Each needed figure has a complete, sourced brief.

## Rejection conditions
- A figure using unverified or unsourced data → reject.
- Decorative figure with no message → drop it.

## Handoff to the next skill
→ chapter is gate-complete. When all chapters in a volume are gate-complete → `compile-volume`.
