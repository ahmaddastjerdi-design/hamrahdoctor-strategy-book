# Volume II Architecture — Review Log

The architecture (`ARCHITECTURE.md`) was submitted to the six reviewers. Round 1 **major objections**
and their **resolutions** below; `ARCHITECTURE.md` is the post-revision (v2) version.
Status: **all major objections resolved; minor items tracked.**

---

## 1. Chairman-Reviewer
**Lens:** decision-readiness, the ask, capital discipline.
- **MAJOR — "A technical volume can lose the board; keep it decision-relevant."**
  → Resolved: every chapter opens with a **board/technical question**; Part E (Ch 15–16) carries the
  delivery roadmap and gated capital logic; the volume ties back to Volume I's strategy at each part.
- **MAJOR — "Show what must be true to invest in the build."**
  → Resolved: Ch 16 makes the roadmap **evidence- and corroboration-gated**; Governing Rule 1 ties
  drafting (and by extension build claims) to the P1 corroboration items.
- **Verdict:** Resolved.

## 2. Chief Medical Officer
**Lens:** clinical safety, autonomy, non-promotion, AI validity.
- **MAJOR — "AI interpretation/triage must not read as validated; no accuracy claims."**
  → Resolved: Ch 6 forbids any performance figure without **documented validation** (status UNKNOWN
  until then); Ch 7 makes governance operational; both frame AI as **advisory**.
- **MAJOR — "Disease-program playbooks must stay guideline-anchored and brand-neutral."**
  → Resolved: Ch 9–10 hard-require the medical evidence map and a mandatory medical-review gate;
  brand-neutrality restated; CinnaGen relevance is program-sponsorship, not prescribing.
- **MAJOR — "Guideline threshold conflicts (AHA/ACC vs ESC) must be handled."**
  → Resolved: Ch 5 requires **selectable, versioned** guideline thresholds.
- **Verdict:** Resolved (subject to medical-review at drafting).

## 3. Skeptical-Board-Reviewer
**Lens:** refute; hunt unverified capability/performance claims.
- **MAJOR — "This volume asserts capabilities (integration, licenses, AI perf) that aren't proven."**
  → Resolved: **CORROBORATE** flags carried into Ch 3, 6, 13, 14 (AI validation, Tamin/IHIO, licensing);
  Governing Rule 1 blocks drafting these as VERIFIED FACT until documented.
- **MAJOR — "Data sovereignty is underestimated, especially Kazakhstan localization."**
  → Resolved: Ch 4 and Ch 15 require **per-market residency** from sourced law; localization built into scaling.
- **MAJOR — "Independence vs. partner/payer integration tension."**
  → Resolved: Ch 13 makes boundary enforcement a first-class section with explicit safeguards.
- **Verdict:** Resolved; residual risk routed to the corroboration gate.

## 4. Citation-Auditor
**Lens:** classification, sourcing, no drafting before audit + corroboration.
- **MAJOR — "Volume II needs first-party corroboration, not just Phase 1 audit."**
  → Resolved: Governing Rule 1 adds an explicit **first-party corroboration gate** (P1: HD1–HD4);
  per-chapter required-evidence names the corroboration item.
- **MAJOR — "Technical/performance figures must be sourced or UNKNOWN."**
  → Resolved: Governing Rule 3 bans invented cost/throughput/accuracy/scale figures.
- **Minor:** per-chapter source ledgers instantiated at `write-chapter` — logged.
- **Verdict:** Resolved at architecture level; drafting double-gated (audit + corroboration).

## 5. Executive-Editor
**Lens:** message-first titles, no redundancy with Volume I, realistic scope.
- **MAJOR — "Volume II must not restate Volume I."**
  → Resolved: explicit "How Volume II relates to Volume I" framing; Volume II is *engineering &
  operations*, Volume I is *argument*; cross-references replace repetition (e.g., governance principle
  in V1 Ch 17 → operational MLOps in V2 Ch 7).
- **MAJOR — "Titles must assert; word counts realistic."**
  → Resolved: message-first titles; per-chapter targets (~41–43k total).
- **Verdict:** Resolved.

## 6. Visual-Design-Director
**Lens:** one message per figure; consistent system; technical clarity.
- **MAJOR — "Technical figures must clarify, not decorate; define signatures."**
  → Resolved: five signature figures named — F1.1 (reference architecture), F6.1 (AI lifecycle),
  F8.1 (data→evidence), F13.1 (integration boundaries), F16.1 (delivery roadmap) — one visual system
  shared with Volume I (and the prospectus).
- **Minor:** dashboard figure (F16.2) needs data-viz discipline (one message per panel) — logged for `visual-brief`.
- **Verdict:** Resolved.

---

## Outcome
- **Round 1 major objections:** 15 · **Resolved:** 15 · **Open blocking:** 0.
- **Minor items** deferred to `write-chapter` and `visual-brief`.
- **Architecture status: APPROVED (structure).** Drafting authorization is a separate, explicit
  decision and is **double-gated** for Volume II: audited Phase 1 research **and** first-party technical
  corroboration of the P1 items (constitution §7–§8).
