# Volume I Architecture — Review Log

The architecture (`ARCHITECTURE.md`) was submitted to six reviewers. Below: each reviewer's **major
objections** from Round 1 and the **resolution** applied. `ARCHITECTURE.md` is the post-revision (v2)
version. Status: **all major objections resolved; minor items tracked.**

---

## 1. Chairman-Reviewer
**Lens:** decision-readiness, capital discipline, the single ask.
- **MAJOR — "18 chapters dilutes the board ask; where is the decision?"**
  → Resolved: added a **board question to every chapter**; grouped into **6 parts** with a clear arc
  (context → ecosystem → evidence → partnership → expansion → the case); Part F (Ch 16–18) now carries
  the explicit ask (model, governance, roadmap).
- **MAJOR — "Independence vs. CinnaGen sponsorship must be a board-level answer, not a footnote."**
  → Resolved: Ch 12 elevates boundaries to a central section; Ch 17 governance makes independence a
  named, owned safeguard.
- **Minor:** requested a one-page executive summary at compile time — logged for `compile-volume`.
- **Verdict:** Objections resolved.

## 2. Chief Medical Officer
**Lens:** clinical validity, safety, autonomy, non-promotion.
- **MAJOR — "Clinical AI (ECG/Holter/triage) and DSS must never read as validated or autonomous."**
  → Resolved: Ch 8 & Ch 11 mark AI validation/regulatory status **UNKNOWN** and frame all AI as
  **advisory**; Ch 11 (AI Governance) is a **precondition gate** for Chapters 5–8 clinical AI claims.
- **MAJOR — "No product-biased prescribing, including toward CinnaGen."**
  → Resolved: Ch 7 states brand-neutrality and physician-final-authority as **product invariants**;
  Ch 12 preserves the non-bias boundary; Ch 9 firewalls patient support from prescribing.
- **MAJOR — "Every clinical claim needs guideline grounding + evidence grade."**
  → Resolved: Chapters 5, 6, 7, 8, 10 hard-require `chronic_disease_evidence_map.md` and a
  mandatory medical-review gate.
- **Verdict:** Objections resolved (subject to the medical-review gate at drafting).

## 3. Skeptical-Board-Reviewer
**Lens:** refute the thesis; hunt overreach and unverified claims.
- **MAJOR — "Capability claims (all licenses, Tamin/IHIO integration) are unverified."**
  → Resolved: Ch 4 & Ch 7 carry the **CORROBORATE** flags from the first-party register; maturity table
  in Ch 4 forces explicit live/stated/UNKNOWN labels.
- **MAJOR — "Expansion chapters risk optimism; do not invent market sizes."**
  → Resolved: Ch 13–16 restricted to **sourced figures or UNKNOWN**; expansion is **readiness-gated**
  (Afghanistan explicitly *conditional*); Ch 16 bans fabricated TAM/SAM/SOM and requires ranges + method.
- **MAJOR — "CinnaGen internal strategy must not be assumed."**
  → Resolved: Ch 12 required-evidence limited to the **audited public** CinnaGen profile; no assumed intent.
- **Verdict:** Objections resolved; residual risk flagged to the audit (see Reviewer 4).

## 4. Citation-Auditor
**Lens:** every claim classified and sourced; ledger discipline; no drafting before audit.
- **MAJOR — "Architecture must not license drafting on unaudited research."**
  → Resolved: added **Governing Rule 1 (evidence-gated drafting)** and per-chapter **dependencies on
  audited Phase 1 files**; global note that **no chapter drafts before Phase 1 audit**.
- **MAJOR — "Full-text verification was blocked (WebSearch-only); the architecture must acknowledge this."**
  → Resolved: this log and the Phase 1 `source_quality_report.md` record the egress limitation; load-bearing
  figures are marked **re-verify on direct fetch** before they may enter a chapter as VERIFIED FACT.
- **Minor:** each chapter must instantiate its own source ledger — logged for `write-chapter`.
- **Verdict:** Objections resolved at the architecture level; drafting remains gated.

## 5. Executive-Editor
**Lens:** message-first titles, no redundancy, realistic scope, one throughline.
- **MAJOR — "Context chapters (1–3) risk overlapping the ecosystem chapter (4)."**
  → Resolved: Ch 1–3 scoped to *concept* (future, biopharma shift, LHS), Ch 4 to *the concrete system*;
  cross-references added; no duplicated content.
- **MAJOR — "Titles must assert a message; word counts must be realistic."**
  → Resolved: titles sharpened to message-first; **per-chapter word targets** set (~46–48k total).
- **MAJOR — "One throughline or it reads as an anthology."**
  → Resolved: the **care→monitoring→evidence→learning loop** is designated the spine and mapped into
  Chapters 1, 4, 5, 8, 10, 16, 18.
- **Verdict:** Objections resolved.

## 6. Visual-Design-Director
**Lens:** every figure one message; consistent system; no decoration.
- **MAJOR — "Figure list must be curated; each figure needs a single message."**
  → Resolved: each chapter's proposed figures/tables restated as **one-message** artifacts; decorative
  figures removed.
- **MAJOR — "Define signature figures for coherence."**
  → Resolved: five signature figures named — F1.1 (the loop), F4.1 (ecosystem map), F12.1 (partnership
  boundaries), F16.2 (the moat), F18.1 (roadmap) — to anchor one visual system.
- **Minor:** accessibility/light-dark and one grid system — logged for `visual-brief`.
- **Verdict:** Objections resolved.

---

## Outcome
- **Round 1 major objections:** 16 · **Resolved:** 16 · **Open blocking:** 0.
- **Minor items** deferred to the relevant skills (`compile-volume`, `write-chapter`, `visual-brief`).
- **Architecture status: APPROVED (structure).** Drafting authorization is a separate, explicit decision
  and is **gated on completion + audit of Phase 1 research** (constitution §7–§8).
