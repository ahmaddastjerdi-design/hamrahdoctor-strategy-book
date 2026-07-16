# HamrahDoctor Strategy Book

A multi-agent system that **researches, writes, critiques, and produces** a board-grade strategy
corpus for **HamrahDoctor** (in the CinnaGen ecosystem) — spanning pharma strategy, digital health,
clinical intelligence, and the Learning Health System across the Middle East and Central Asia.

## How it works
- **`MASTER.md`** — the orchestration prompt and run protocol. Start here.
- **`agents/`** — 12 specialist roles (Chairman, CEO, Medical Affairs, AI Architect, …) that collaborate under the Critic's gate.
- **`knowledge/`** — grounding material and institutional lenses (WHO, OECD, FDA, EMA) plus company/geography context.
- **`workflows/`** — repeatable pipelines (deep research → board book → reviews → publication).
- **`templates/`** — chapter, figure, slide, executive-summary, and investment-memo scaffolds.
- **`outputs/`** — where finished, critiqued deliverables are published.

## Canonical run order
```
deep_research → board_book → { scientific_review, financial_review, design_review } → executive_review → publication_review
```

## Deliverables
| Folder | Deliverable |
|---|---|
| `outputs/Volume_I/` | Strategy & Market |
| `outputs/Volume_II/` | Platform, Science & Execution |
| `outputs/Presentation/` | Board slide deck |
| `outputs/Investment_Memo/` | Investment memorandum |
| `outputs/Technical_Blueprint/` | AI / LHS architecture blueprint |

## Principle
**Nothing ships un-critiqued.** Every material claim is sourced; the Critic gates every deliverable
before it reaches `outputs/`.
