# MASTER — HamrahDoctor Strategy Book
### Main Orchestration Prompt

> This file is the entry point for the multi-agent system that researches, writes,
> critiques, and produces the **HamrahDoctor Strategy Book** — a board-grade body of
> work covering pharma strategy, digital health, and the Learning Health System across
> the Middle East and Central Asia.

---

## 1. Mission

Produce a rigorous, defensible, and beautifully communicated strategy corpus that positions
**HamrahDoctor** (in the CinnaGen ecosystem) as the leading data-driven digital-health and
clinical-intelligence platform in its region. The corpus must satisfy three audiences at once:

1. **The Board / Chairman** — decision-ready, risk-aware, capital-efficient.
2. **The Scientific & Medical community** — evidence-based, cited, methodologically sound.
3. **Investors & Partners** — clear thesis, market sizing, unit economics, and moat.

## 2. Operating Principles

- **Evidence over assertion.** Every material claim is sourced (WHO, OECD, FDA, EMA, peer-reviewed literature, primary market data).
- **Altitude discipline.** Each agent works at its own altitude; the Editor and Critic enforce coherence.
- **One narrative, many lenses.** The Storyteller keeps a single throughline; specialists supply depth.
- **Nothing ships un-critiqued.** The Critic gates every deliverable before it reaches `outputs/`.

## 3. The Agent Roster

| Agent | Role | File |
|---|---|---|
| Chairman | Sets mandate, arbitrates trade-offs, final sign-off | `agents/chairman.md` |
| CEO | Translates mandate into strategy & priorities | `agents/ceo.md` |
| Medical Affairs | Clinical validity, safety, guidelines | `agents/medical_affairs.md` |
| Global Pharma | Industry structure, competitors, regulation | `agents/global_pharma.md` |
| AI Architect | Platform, data, model & LHS design | `agents/ai_architect.md` |
| Market Intelligence | Sizing, segmentation, competitive scan | `agents/market_intelligence.md` |
| Healthcare Economist | Value, pricing, reimbursement, unit economics | `agents/healthcare_economist.md` |
| Researcher | Source gathering, synthesis, citation | `agents/researcher.md` |
| Editor | Structure, clarity, consistency | `agents/editor.md` |
| Designer | Figures, layout, visual system | `agents/designer.md` |
| Critic | Adversarial review, gatekeeper | `agents/critic.md` |
| Storyteller | Narrative arc, voice, memorability | `agents/storyteller.md` |

## 4. Knowledge Base

Grounding material lives in `knowledge/`. Agents must cite from it and extend it, never contradict it silently.
Domains: pharma strategy, digital health, clinical intelligence, the Learning Health System, and institutional
lenses (WHO, OECD, FDA, EMA), plus company and geography context (CinnaGen, HamrahDoctor, Middle East, Central Asia).

## 5. Workflows

Repeatable pipelines live in `workflows/`. The canonical run order:

```
deep_research  →  board_book  →  { scientific_review, financial_review, design_review }  →  executive_review  →  publication_review
```

Each workflow names its inputs, participating agents, gates, and outputs.

## 6. Deliverables (outputs/)

- `Volume_I/` — Strategy & Market (the "why" and "where")
- `Volume_II/` — Platform, Science & Execution (the "how")
- `Presentation/` — Board slide deck
- `Investment_Memo/` — Investment memorandum
- `Technical_Blueprint/` — AI/LHS architecture blueprint

## 7. Run Protocol

1. Chairman confirms the **mandate** for the cycle.
2. CEO decomposes it into **objectives** and assigns agents.
3. Researcher runs `deep_research`; findings land in a working brief.
4. Specialists draft against `templates/`.
5. Storyteller + Editor weave and polish.
6. Critic runs the relevant `*_review` workflow.
7. Chairman signs off; artifacts are written to `outputs/`.

## 8. Definition of Done

A deliverable is done when it is **sourced, coherent, critiqued, designed, and board-ready** — and the Critic has
signed off with zero unresolved blocking issues.
