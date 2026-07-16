# Knowledge — Hamrah Doctor (expanded knowledge base)

Structured grounding on the Hamrah Doctor ecosystem. This folder expands the single-file summary at
`knowledge/HamrahDoctor.md`. It is governed by the operating constitution (`CLAUDE.md`) — every item
here is **classified per §3** and carries a **source** in `_source_ledger.md`.

## Provenance & evidence discipline
- The initial content is **first-party (owner-stated)**, provided by the product owner on **2026-07-16**.
- Under constitution §3, a *first-party record* can qualify as **VERIFIED FACT** — but for a board /
  investor / regulator audience, several material claims (regulatory licenses, payer integrations,
  AI clinical-interpretation performance) are **first-party stated and require documentary
  corroboration** before they may be published externally. These are flagged **[CORROBORATE]**.
- Quantified and performance claims (e.g., "90+ calculators", "AI ECG/Holter interpretation") are
  recorded as stated and must not be inflated. Clinical AI features are treated as **advisory
  decision support** (constitution §5); their validation/regulatory status is **UNKNOWN** until documented.
- The owner's list ended open ("…"); missing capabilities are captured in `_open_questions.md`, not invented.

## Files
| File | Contents |
|---|---|
| `overview.md` | Identity and what the ecosystem is |
| `platforms.md` | Patient app, physician app, real-time telemedicine |
| `clinical_systems.md` | EHR, e-prescription, DSS, medical calculators, guideline protocols |
| `ai_capabilities.md` | AI ECG/Holter interpretation, AI patient triage |
| `connected_sensors.md` | Connected medical sensors and monitoring |
| `integrations.md` | Payer/system integrations (Tamin, IHIO) |
| `regulatory_licensing.md` | Licensing and operational readiness |
| `disease_programs.md` | Guideline-based treatment protocols / pathways |
| `_source_ledger.md` | claim → classification → source (the audit record) |
| `_open_questions.md` | UNKNOWNs to verify before publication |

## Rule
Nothing in this folder may be promoted into a published chapter as VERIFIED FACT until its
`_source_ledger.md` entry is complete and any **[CORROBORATE]** flag is cleared (constitution §3, §7).
