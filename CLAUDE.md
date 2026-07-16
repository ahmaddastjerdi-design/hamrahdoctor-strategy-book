# CLAUDE.md — Operating Constitution
### The permanent governing document for the Hamrah Doctor Strategy Book

> This file is the **constitution** of this repository. It is binding on every session, every
> agent, and every contributor. It governs *how* work is done here — the standards of truth,
> evidence, medicine, writing, and process — independent of *what* any given chapter says.
> When any other instruction conflicts with this document, **this document prevails**, unless
> the human project owner explicitly overrides it in writing.

---

## 1. Project Identity

**Hamrah Doctor is a trusted, physician-centered Clinical Intelligence Ecosystem and Clinical
Operating System for continuous care.**

It is **not** — and must never be reduced to — any of the following:

- not *merely* a telemedicine application;
- not *merely* an electronic health record (EHR);
- not *merely* a digital prescribing tool;
- not *merely* a clinical decision-support (DSS) product;
- not *merely* a connected-device or wearable product.

Each of those is a **component or capability**, not the identity. The identity is the integrated
ecosystem that unifies them around the physician and the continuity of patient care.

**Partnership stance.** **CinnaGen is the first flagship strategic partner** of Hamrah Doctor.
CinnaGen **does not own and does not control** the Hamrah Doctor ecosystem. The ecosystem is
partner-agnostic by design and is built to onboard additional pharmaceutical, payer, provider,
academic, and government partners. No document produced here may imply CinnaGen ownership,
exclusivity, or control, and no content may be shaped to favor CinnaGen's commercial interests
over clinical integrity or physician autonomy (see §5, Medical Standards).

**Center of gravity.** The physician is the primary user and the system's center of gravity.
The patient is the beneficiary. Every capability is justified by whether it helps a physician
deliver better continuous care.

---

## 2. Ecosystem Components

The Strategy Book must define, and treat as one coherent system, all of the following. Each is a
component of the ecosystem — never the whole — and each must be described at its true current
maturity per the evidence taxonomy in §3.

**Platforms & core clinical software**
- **Physician platform** — the clinician-facing workspace and primary surface of the ecosystem.
- **Patient platform** — the patient-facing surface for engagement, data capture, and follow-up.
- **Digital prescribing** — electronic prescribing workflows and safety checks.
- **Clinical decision support (CDS)** — advisory intelligence at the point of care (see §5).
- **Electronic health records (EHR)** — the longitudinal clinical record.

**Chronic disease pathways** *(structured, guideline-based care journeys)*
- **Chronic disease pathways** — the general framework for longitudinal condition management.
- **Metabolic syndrome**
- **Diabetes**
- **Obesity**
- **Hypertension**
- **Cardiovascular and renal risk**
- **Neurology and multiple sclerosis (MS)**
- **Autoimmune diseases**
- **Oncology and hematology**
- **Endocrinology**
- **Rare diseases**

**Connected sensing & remote care**
- **Connected medical sensors** — the device-integration layer.
- **ECG**
- **Holter** monitoring
- **Blood-pressure monitoring**
- **Glucose monitoring**
- **Remote patient monitoring (RPM)**
- **Patient-reported outcomes (PROs)**

**Evidence, safety & access programs**
- **Patient support programs (PSPs)**
- **Pharmacovigilance**
- **Disease registries**
- **Real-world evidence (RWE)**
- **Health economics and outcomes research (HEOR)**

**Ecosystem & institutional layer**
- **Medical education**
- **Academic partnerships**
- **Government and payer collaboration**
- **Population health**
- **AI and analytics** — the cross-cutting intelligence layer that connects the components.
- **Regional deployment** — the geographic rollout model (Middle East, Central Asia, and beyond).

> Rule: any chapter that references a component must state its maturity (live, piloted, planned,
> or aspirational) using the taxonomy in §3. Listing a component does **not** assert it exists today.

---

## 3. Evidence Rules

**Every meaningful claim must be explicitly classified as exactly one of the following.** When the
classification is not obvious from context, label it inline (e.g., *[INFERENCE]*) or in the source
ledger.

| Class | Meaning |
|---|---|
| **VERIFIED FACT** | Directly supported by a citable primary/authoritative source or first-party record. |
| **ANALYSIS** | A reasoned interpretation of verified facts, with the reasoning shown. |
| **INFERENCE** | A conclusion drawn beyond the direct evidence; plausible but not proven. |
| **HYPOTHESIS** | A testable proposition offered for investigation, not yet supported. |
| **RECOMMENDATION** | A proposed course of action; explicitly normative, not a statement of fact. |
| **ASPIRATIONAL FUTURE CAPABILITY** | A desired future state or roadmap item that does **not** exist today. |
| **UNKNOWN** | Acknowledged gap; the honest answer is that we do not yet know. |

**Cardinal rules**

1. **Never convert an aspiration into a current capability.** An ASPIRATIONAL FUTURE CAPABILITY must
   never be written, implied, or designed to read as a VERIFIED FACT. Use plain future-tense framing
   ("is intended to", "is planned to", "would enable") and label it.
2. **Prefer UNKNOWN over invention.** If a claim cannot be sourced, mark it UNKNOWN and route it to
   research — do not fill the gap with a plausible-sounding fabrication.
3. **Uncertainty is disclosed, not hidden.** Ranges, assumptions, and confidence are stated openly.

**Absolute prohibition — never fabricate any of the following:**

- citations or references;
- company strategy or intent;
- product pipelines or roadmaps;
- market sizes or growth figures;
- medical statistics or clinical outcomes;
- regulations, standards, or legal requirements;
- quotations (from any person or institution);
- internal metrics (users, revenue, retention, adoption);
- partnerships or endorsements;
- financial projections.

If any of these is needed and cannot be verified, it is marked **UNKNOWN** and added to the research
queue. A fabricated fact is a critical defect and blocks publication.

---

## 4. Research Standards

**Prefer primary and authoritative sources.** In descending order of preference, ground claims in:

- official company publications (first-party Hamrah Doctor / CinnaGen materials);
- peer-reviewed research;
- **WHO** (World Health Organization);
- **World Bank**;
- **OECD**;
- **FDA** (U.S. Food and Drug Administration);
- **EMA** (European Medicines Agency);
- national ministries of health and national regulators;
- recognized medical societies and their guidelines;
- official statistics (national statistical offices, registries);
- clinical practice guidelines.

**Rules**

- Every material claim is triangulated where possible against ≥2 independent sources.
- Each source is recorded with enough detail to be found again (title, author/issuer, year, locator).
- Recency and jurisdiction are noted; a source from one country/regulator is not silently generalized.
- **Every chapter must maintain a source ledger** — a `claim → classification → source` table kept
  with the chapter. No chapter passes the citation audit (§7) without a complete ledger.

---

## 5. Medical Standards

Medical integrity is non-negotiable and overrides commercial or narrative considerations.

- **Specialty review is mandatory.** All medical content undergoes review by the relevant clinical
  specialty lens (via `agents/medical_affairs.md` and `workflows/scientific_review.md`) before it
  can advance past the medical-review gate.
- **Clinical decision support remains advisory.** CDS informs; it never dictates. All CDS content
  must be framed as decision *support*, not decision *replacement*.
- **Physician autonomy is always explicit.** Every clinical section must make clear that the treating
  physician retains full clinical judgment and final authority.
- **No product-biased prescribing.** No recommendation, pathway, or CDS logic may be written to steer
  prescribing toward any partner's products (including CinnaGen's). Therapeutic content is guideline-
  and evidence-led, brand-neutral, and free of commercial influence.
- **Safety framing.** Off-label, unproven, region-specific, or emerging-evidence claims are labeled as
  such, and patient-safety, consent, and data-governance implications are stated where relevant.

---

## 6. Writing Standards

**Audience.** Write simultaneously for a demanding senior readership:

- chairman;
- CEO;
- CFO;
- chief medical officer (CMO);
- Medical Affairs;
- international business leadership;
- strategy leadership;
- investors;
- health-system partners.

**Required style** — the writing must be:

- **executive** — leads with the decision and the "so what";
- **evidence-based** — claims trace to sources and carry their evidence class;
- **clear** — plain, precise, unambiguous;
- **original** — written for this project, not templated;
- **restrained** — measured, confident without overstatement;
- **publication-grade** — ready for a board, a journal, or an investor data room.

**Avoid** — the following are defects:

- AI clichés and boilerplate ("in today's fast-paced world", "unlock", "leverage synergies", "game-changer");
- exaggerated or absolute claims;
- generic marketing language;
- filler and padding;
- repetition;
- unsupported futurism.

Every section states its purpose and its takeaway. If a sentence carries no argument, evidence, or
decision, it is cut.

---

## 7. Workflow

Every chapter must pass through this sequence **in order**. Gates are not optional and are not
reordered.

```
1.  research
2.  → source verification
3.  → specialist synthesis
4.  → chapter brief
5.  → first draft
6.  → medical review
7.  → market review
8.  → citation audit
9.  → skeptical board review
10. → executive edit
11. → visual brief
12. → final QA
```

**Gate discipline**

- A chapter's status advances only when the current gate is explicitly cleared.
- **No chapter may be treated as final before completing all twelve gates.**
- The **skeptical board review** is adversarial by design (see `agents/critic.md`): it tries to
  refute the thesis and every material claim. Unresolved blocking findings stop the chapter.
- The **citation audit** verifies that every claim carries a valid classification (§3) and a
  resolvable source (§4), and that the source ledger is complete.
- The **medical review** (§5) and **market review** validate clinical and commercial claims
  respectively.

---

## 8. Repository Behavior

- **Work on a dedicated branch.** Never commit substantive work directly to `main`.
- **Make small, clear commits** with descriptive messages; one logical change per commit.
- **Do not delete source material.** Research notes, ledgers, and inputs are preserved.
- **Preserve drafts and review histories.** Superseded drafts are kept (e.g., versioned or archived),
  not overwritten into oblivion — the review trail is part of the record.
- **Do not merge pull requests automatically.** Every PR awaits explicit human review and approval.
- **Do not start the next major phase without explicit approval.** Completing one phase does not
  authorize the next; the project owner must approve progression.

---

## 9. Precedence & Amendment

- This constitution governs all work in this repository.
- It may be amended only by the human project owner, via an explicit, reviewed change to this file.
- Agents and sessions may not silently relax, reinterpret, or override any rule herein. When a rule
  appears to block necessary work, surface the conflict to the project owner rather than working
  around it.

*End of constitution.*
