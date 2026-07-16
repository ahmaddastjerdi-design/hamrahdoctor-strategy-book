# Volume II — Approved Architecture
### The Hamrah Doctor Strategy Book · Volume II: Platform, Science & Execution

> **Status:** Architecture approved after six-reviewer revision (see `ARCHITECTURE_REVIEW_LOG.md`).
> **This is structure, not content.** Volume II is the **"how"** that makes Volume I's **"why/where"**
> buildable and defensible — for a technical, clinical, and operational due-diligence readership.
> No chapter drafts until its *required evidence* is delivered by **audited** research **and** the
> relevant **first-party corroboration** (constitution §7–§8). Theses are propositions to prove;
> recommendations are proposed pending evidence.

---

## How Volume II relates to Volume I
- **Volume I** — Strategy & Ecosystem: the thesis, the market, the partnership case, the expansion logic, the business case. *The argument.*
- **Volume II** — Platform, Science & Execution: the technical architecture, the clinical/AI science, the disease-program playbooks, the operating model, and the delivery roadmap. *The proof that it is real and buildable.*
- **Shared spine:** the same **care → monitoring → evidence → learning** loop — here shown as engineering and operations, not concept.

## Governing rules (inherited from the constitution)
1. **Evidence- and corroboration-gated drafting.** Volume II depends heavily on **first-party technical corroboration** — the Missing-Information Register's **P1** items (HD1 licenses, HD2 Tamin/IHIO integration, HD3 AI validation, HD4 live program list). No chapter asserting a capability or performance figure drafts until these are documented; unresolved items are written as ASPIRATIONAL/UNKNOWN, never as VERIFIED FACT.
2. **Medical & AI guardrails (constitution §5).** All decision support and AI are **advisory**; physician autonomy explicit; **no product-biased prescribing**; no AI accuracy/performance claim without documented validation.
3. **No invented numbers.** Cost, throughput, accuracy, and scale figures are sourced or UNKNOWN.

## Volume map (5 parts, 16 chapters)

| Part | Theme | Chapters |
|---|---|---|
| A | The Platform & Data Architecture | 1–4 |
| B | Clinical Intelligence & AI | 5–8 |
| C | Disease-Program Playbooks (science in execution) | 9–10 |
| D | The Operating Model & Delivery | 11–14 |
| E | Scale, Assurance & Roadmap | 15–16 |

**Evidence sources referenced** (audited Phase 1 + knowledge, plus required first-party corroboration):
`knowledge/hamrahdoctor/*`, `knowledge/learning_health_system.md`, `knowledge/clinical_intelligence.md`,
`research/evidence-maps/chronic_disease_evidence_map.md`, `research/registers/regulatory_ethical_risk_register.md`,
`research/registers/missing_information_register.md`, `research/dossiers/country_*` (data-sovereignty),
WHO/FDA/EMA AI & SaMD references.

---

# PART A — THE PLATFORM & DATA ARCHITECTURE

## Chapter 1 — The Learning Health System: Reference Architecture
- **Board/technical question:** What is the technical spine that turns care into continuous learning, and is it sound?
- **Central thesis (to prove):** A concrete reference architecture — data → models → decisions → learning — implements the LHS loop with defined contracts and feedback velocity.
- **Required evidence:** `learning_health_system.md`, `clinical_intelligence.md`; first-party architecture description [HD-corroborate].
- **Main sections:** Architecture overview · The four layers · Data contracts & the feedback loop · Where humans stay in control.
- **Proposed figures:** F1.1 Reference architecture (layers → loop); F1.2 Feedback-velocity diagram.
- **Proposed tables:** T1.1 Layer → function → data contract → owner.
- **Required agents:** AI Architect (lead), Medical Affairs, Editor.
- **Likely objections:** "Architecture on paper vs. built." → State build maturity honestly per component (live/planned) [HD4].
- **Practical recommendations (proposed):** Adopt the reference architecture as the build standard for every program.
- **Word-count target:** 2,800. · **Dependencies:** Volume I Ch 3, 4.

## Chapter 2 — Data Architecture & Interoperability
- **Question:** Can the record travel, integrate, and stay coherent across the ecosystem?
- **Central thesis:** A standards-based data model (coding standards, HL7/FHIR-style interoperability) is what lets the EHR, sensors, and evidence engine share one truth.
- **Required evidence:** first-party EHR/data-model description [HD-corroborate]; interoperability standards; `regulatory_ethical_risk_register.md` (data).
- **Main sections:** The clinical data model · Coding & standards · Interoperability & integration · Data quality & provenance.
- **Proposed figures:** F2.1 Data-flow map (capture → record → intelligence).
- **Proposed tables:** T2.1 Data domain → standard → interoperability status.
- **Required agents:** AI Architect (lead), Medical Affairs, Researcher.
- **Likely objections:** "Interop claimed, not proven." → Status per standard marked live/planned/UNKNOWN.
- **Practical recommendations:** Commit to open standards to avoid a walled garden (benchmark lesson).
- **Word-count target:** 2,600. · **Dependencies:** Ch 1.

## Chapter 3 — Connected Sensing & Device Integration
- **Question:** Is the sensing layer clinically and technically credible end to end?
- **Central thesis:** ECG, Holter, BP, and glucose integrate into a signal pipeline that feeds monitoring, AI, and the record — with data-quality safeguards.
- **Required evidence:** `knowledge/hamrahdoctor/connected_sensors.md` + `ai_capabilities.md` [HD-corroborate]; device-evidence literature; `regulatory_ethical_risk_register.md` (device/SaMD).
- **Main sections:** Supported devices & data types · Signal ingestion & quality · RPM & PROs · Device regulatory posture.
- **Proposed figures:** F3.1 Sensor-to-record signal pipeline.
- **Proposed tables:** T3.1 Device → data → clinical use → certification status.
- **Required agents:** AI Architect (lead), Medical Affairs.
- **Likely objections:** "Device certification unclear." → Certification/validation status explicit [HD3].
- **Practical recommendations:** Establish device validation/certification evidence before scale.
- **Word-count target:** 2,400. · **Dependencies:** Ch 1, 2; feeds Ch 6.

## Chapter 4 — Security, Privacy & Data Sovereignty
- **Question:** Is patient data protected, sovereign, and auditable — market by market?
- **Central thesis:** Trust is engineered: privacy-by-design, per-market data residency, consent, and auditability are architectural, not policy afterthoughts.
- **Required evidence:** `regulatory_ethical_risk_register.md`; `country_*` data-localization findings (Kazakhstan localization, Uzbekistan ZRU-547, etc.); constitution §11.
- **Main sections:** Threat & trust model · Privacy-by-design & consent · Data residency per market · Auditability & access control.
- **Proposed figures:** F4.1 Data-sovereignty map (per-market residency requirements).
- **Proposed tables:** T4.1 Market → data-protection basis → residency requirement → status.
- **Required agents:** AI Architect (lead), Global Pharma (reg), Critic.
- **Likely objections:** "Sovereignty underestimated (esp. Kazakhstan localization)." → Per-market residency stated from sourced law; gaps UNKNOWN.
- **Practical recommendations:** Design for in-country hosting where localization applies.
- **Word-count target:** 2,800. · **Dependencies:** Ch 2; Volume I Ch 17.

---

# PART B — CLINICAL INTELLIGENCE & AI

## Chapter 5 — Clinical Decision Support Engineering
- **Question:** How is decision support built to help without ever overriding the physician?
- **Central thesis:** Guideline-encoded, advisory CDS + calculators improve care and safety while keeping the physician the decision-maker.
- **Required evidence:** `chronic_disease_evidence_map.md` (guidelines, threshold conflicts); `knowledge/hamrahdoctor/clinical_systems.md` [HD-corroborate 90+ calculators].
- **Main sections:** Guideline encoding · Advisory UX & autonomy safeguards · Calculators & tools · Keeping content current.
- **Proposed figures:** F5.1 CDS decision flow with autonomy checkpoints.
- **Proposed tables:** T5.1 CDS capability → guideline basis → advisory safeguard.
- **Required agents:** Medical Affairs (lead), AI Architect.
- **Likely objections:** "Guideline drift / hidden bias." → Selectable thresholds (AHA/ACC vs ESC); update governance; brand-neutral.
- **Practical recommendations:** Make guideline thresholds explicit and selectable; version the content.
- **Word-count target:** 2,600. · **Dependencies:** Ch 1; Volume I Ch 7; medical-review gate.

## Chapter 6 — AI Interpretation & Triage: Models, Validation, Monitoring
- **Question:** Can the AI features be trusted clinically — and proven?
- **Central thesis:** AI ECG/Holter interpretation and triage are deployable at clinical grade *only* with documented validation, evaluation, and ongoing monitoring — and only as advisory tools.
- **Required evidence:** `knowledge/hamrahdoctor/ai_capabilities.md` [HD3 — validation UNKNOWN until documented]; ECG-AI validation/bias literature; FDA AI/ML-device guidance.
- **Main sections:** Model scope & intended use · Validation & evaluation methodology · Bias & subgroup performance · Monitoring & drift.
- **Proposed figures:** F6.1 Model lifecycle (design → validate → deploy → monitor).
- **Proposed tables:** T6.1 AI feature → intended use → validation requirement → current status.
- **Required agents:** AI Architect (lead), Medical Affairs, Critic.
- **Likely objections:** "Accuracy overclaimed." → **No performance figure without documented validation**; status UNKNOWN until then.
- **Practical recommendations:** Publish validation and regulatory posture before any efficacy claim.
- **Word-count target:** 2,800. · **Dependencies:** Ch 3; gated by Ch 7.

## Chapter 7 — AI Governance in Practice (MLOps & Safety)
- **Question:** How is AI governed operationally, not just on principle?
- **Central thesis:** MLOps + a formal AI-governance standard (human-in-the-loop, versioning, audit, incident response) make clinical AI safe and accountable at scale.
- **Required evidence:** WHO "Ethics & governance of AI for health"; FDA/EMA AI references; `regulatory_ethical_risk_register.md` (AI rows).
- **Main sections:** Governance framework · MLOps pipeline & versioning · Human-in-the-loop & escalation · Incident response & audit.
- **Proposed figures:** F7.1 AI governance operating model.
- **Proposed tables:** T7.1 Risk → control → owner → evidence.
- **Required agents:** AI Architect (lead), Medical Affairs, Global Pharma (reg), Critic.
- **Likely objections:** "Governance is theater." → Concrete controls, owners, and audit trails.
- **Practical recommendations:** Adopt the governance standard before scaling any AI feature.
- **Word-count target:** 2,600. · **Dependencies:** Ch 6; Volume I Ch 11.

## Chapter 8 — The Evidence Engine: Registries, RWE, Pharmacovigilance & HEOR
- **Question:** How does routine care become credible evidence, technically?
- **Central thesis:** Defined data pipelines convert care into registries, RWE, safety signals, and HEOR outputs — the loop's "evidence" stage, engineered.
- **Required evidence:** `chronic_disease_evidence_map.md`; `global_biopharma_digital_care.md` (RWE practice); `regulatory_ethical_risk_register.md` (PV obligations).
- **Main sections:** Registry design · RWE pipelines & method · Pharmacovigilance & signal detection · HEOR outputs.
- **Proposed figures:** F8.1 From routine data to evidence products.
- **Proposed tables:** T8.1 Evidence product → data source → method → stakeholder.
- **Required agents:** Medical Affairs (lead), Healthcare Economist, AI Architect.
- **Likely objections:** "RWE quality/bias." → Method and governance stated; outputs evidence-graded.
- **Practical recommendations:** Stand up registry + PV governance from program day one.
- **Word-count target:** 2,800. · **Dependencies:** Ch 2, 3; Volume I Ch 10.

---

# PART C — DISEASE-PROGRAM PLAYBOOKS

## Chapter 9 — Chronic & Metabolic Program Playbook
- **Question:** Concretely, how is a chronic-disease program built and run end to end?
- **Central thesis:** A repeatable playbook — pathway, monitoring plan, evidence outputs, safety, education — operationalizes diabetes, hypertension, CV & renal risk, and obesity.
- **Required evidence:** `chronic_disease_evidence_map.md` (ADA, ESC/ESH, KDIGO, etc.); `country_iran.md` (burden); first-party live-program status [HD4].
- **Main sections:** The playbook template · Pathway build (worked example: diabetes) · Monitoring & PROs · Evidence & safety outputs.
- **Proposed figures:** F9.1 End-to-end program pathway (diabetes worked example).
- **Proposed tables:** T9.1 Program stage → capability → guideline → evidence output.
- **Required agents:** Medical Affairs (lead), AI Architect, Healthcare Economist.
- **Likely objections:** "Clinical overreach / brand bias." → Guideline-anchored, advisory, brand-neutral; medical-review gate.
- **Practical recommendations:** Launch with one worked program; template the rest.
- **Word-count target:** 3,000. · **Dependencies:** Ch 5, 8; Volume I Ch 5.

## Chapter 10 — Specialty Program Playbook
- **Question:** How does the playbook extend to specialty and complex disease?
- **Central thesis:** The same playbook generalizes to MS, autoimmune, oncology/hematology, and rare disease with specialty-specific evidence and safety.
- **Required evidence:** `chronic_disease_evidence_map.md` (MS/specialty); `cinnagen_therapeutic_areas.md` (relevance, not bias); specialty guidelines.
- **Main sections:** Generalizing the playbook · Specialty evidence & safety · Complexity handling · Prioritization.
- **Proposed figures:** F10.1 Playbook generalization across specialties.
- **Proposed tables:** T10.1 Specialty → guideline → readiness → evidence maturity.
- **Required agents:** Medical Affairs (lead), AI Architect, Researcher.
- **Likely objections:** "Scope creep." → Extend only where evidence + monitoring exist; sequence explicitly.
- **Practical recommendations:** Gate specialty expansion on evidence maturity.
- **Word-count target:** 2,400. · **Dependencies:** Ch 9; Volume I Ch 6, 12.

---

# PART D — THE OPERATING MODEL & DELIVERY

## Chapter 11 — Physician Adoption & Trust Operations
- **Question:** How do physicians actually adopt this — and keep trusting it?
- **Central thesis:** Adoption is won through workflow fit, neutrality, education, and support — trust is operated, not assumed.
- **Required evidence:** `country_iran.md` (physician context); adoption literature; first-party onboarding model [corroborate].
- **Main sections:** Workflow fit & onboarding · Neutrality as adoption driver · Education & community · Support & feedback loops.
- **Proposed figures:** F11.1 Physician adoption journey.
- **Proposed tables:** T11.1 Adoption barrier → operational response.
- **Required agents:** CEO (lead), Medical Affairs, Market Intelligence.
- **Likely objections:** "Adoption assumed." → Barriers named; responses concrete; no unbacked uptake metric.
- **Practical recommendations:** Design for workflow fit first; let neutrality drive trust.
- **Word-count target:** 2,400. · **Dependencies:** Volume I Ch 5, 9.

## Chapter 12 — Patient Engagement & Support Operations
- **Question:** How are patient support programs delivered without becoming promotion?
- **Central thesis:** Structured PSPs lift adherence and outcomes when firewalled from prescribing and grounded in consent.
- **Required evidence:** `global_biopharma_digital_care.md` (PSP archetypes); first-party PSP scope [corroborate]; `regulatory_ethical_risk_register.md` (consent).
- **Main sections:** PSP design & delivery · Adherence & outcomes · Consent & data dignity · The prescribing firewall.
- **Proposed figures:** F12.1 Patient-support journey mapped to the loop.
- **Proposed tables:** T12.1 PSP component → outcome target → evidence method.
- **Required agents:** Medical Affairs (lead), Market Intelligence.
- **Likely objections:** "PSP as marketing." → Structural firewall; neutrality explicit.
- **Practical recommendations:** Separate patient-support and commercial functions structurally.
- **Word-count target:** 2,200. · **Dependencies:** Ch 8; Volume I Ch 9.

## Chapter 13 — Partner & Payer Integration Model
- **Question:** How does a flagship partner — and a national payer — plug in, technically and operationally?
- **Central thesis:** Clear integration interfaces let partners sponsor programs and payers connect prescribing/reimbursement — without touching clinical neutrality or patient data ownership.
- **Required evidence:** `knowledge/hamrahdoctor/integrations.md` (Tamin/IHIO) [HD2 — CORROBORATE]; `fit_cinnagen_hamrahdoctor.md`; constitution §1 boundaries.
- **Main sections:** Partner integration interface · Program sponsorship & firewalls · Payer/e-prescription integration (Tamin/IHIO) · Boundary enforcement.
- **Proposed figures:** F13.1 Integration model with boundary lines.
- **Proposed tables:** T13.1 Integration point → data shared → boundary safeguard → status.
- **Required agents:** CEO (lead), Global Pharma, AI Architect, Critic.
- **Likely objections:** "Integration/independence tension; integration status unproven." → Boundaries explicit; Tamin/IHIO status marked CORROBORATE.
- **Practical recommendations:** Corroborate payer integrations; publish partner boundary contract.
- **Word-count target:** 2,600. · **Dependencies:** Ch 4; Volume I Ch 12, 16.

## Chapter 14 — Quality, Safety & Regulatory Assurance
- **Question:** How is clinical safety and regulatory compliance assured as a system?
- **Central thesis:** A clinical safety management system + SaMD-aware regulatory posture + audit make the platform defensible to regulators and partners.
- **Required evidence:** `regulatory_ethical_risk_register.md`; FDA/EMA SaMD references; first-party licensing status [HD1 — CORROBORATE].
- **Main sections:** Clinical safety management · SaMD/regulatory posture per market · Audit & assurance · Liability & accountability.
- **Proposed figures:** F14.1 Assurance operating model.
- **Proposed tables:** T14.1 Assurance domain → requirement → status → owner.
- **Required agents:** Medical Affairs (lead), Global Pharma (reg), Critic.
- **Likely objections:** "License/SaMD claims unverified." → Licensing marked CORROBORATE; SaMD posture stated, gaps UNKNOWN.
- **Practical recommendations:** Formalize a clinical safety management system; corroborate licenses before external claims.
- **Word-count target:** 2,600. · **Dependencies:** Ch 6, 7; Volume I Ch 11, 17.

---

# PART E — SCALE, ASSURANCE & ROADMAP

## Chapter 15 — Scaling & Regional Deployment Engineering
- **Question:** How does the platform scale across countries with different data and health-system realities?
- **Central thesis:** A multi-tenant, localizable architecture with per-market data residency lets the ecosystem scale Iran → Afghanistan → Central Asia without re-platforming.
- **Required evidence:** `country_*` dossiers (readiness, localization); Ch 4 residency model; `regulatory_ethical_risk_register.md`.
- **Main sections:** Multi-country architecture · Localization (language, pathways, residency) · Deployment sequencing · Infra & resilience per market.
- **Proposed figures:** F15.1 Regional deployment topology (data residency per market).
- **Proposed tables:** T15.1 Market → localization need → residency → readiness.
- **Required agents:** AI Architect (lead), Market Intelligence, Critic.
- **Likely objections:** "Scale outruns readiness." → Deployment gated on sourced readiness; residency built-in.
- **Practical recommendations:** Sequence deployment on readiness; never enter ahead of data-governance capability.
- **Word-count target:** 2,600. · **Dependencies:** Ch 4; Volume I Ch 13–15.

## Chapter 16 — Technology & Delivery Roadmap + the Learning Dashboard
- **Question:** What gets built in what order, and how do we know it is working?
- **Central thesis:** A staged, evidence-gated technology roadmap plus a metrics/learning dashboard turn the architecture into delivery with measurable feedback velocity.
- **Required evidence:** all Volume II chapters; `missing_information_register.md` (what to corroborate/build first); first-party roadmap [corroborate].
- **Main sections:** Build sequence & capabilities · Evidence & delivery gates · The learning dashboard (KPIs, feedback velocity) · Key risks & mitigations.
- **Proposed figures:** F16.1 Delivery roadmap (phases × capabilities × gates); F16.2 The learning dashboard.
- **Proposed tables:** T16.1 Capability → milestone → gate → metric.
- **Required agents:** AI Architect + CEO (co-lead), Critic, Healthcare Economist.
- **Likely objections:** "Roadmap outruns evidence/corroboration." → Every phase carries an evidence/corroboration gate; unknowns surfaced from the register.
- **Practical recommendations:** Do not advance a build phase without clearing its gate (constitution §8); measure feedback velocity from day one.
- **Word-count target:** 2,800. · **Dependencies:** All Volume II; Volume I Ch 18.

---

## Volume-level summary
- **Chapters:** 16 · **Parts:** 5 · **Target length:** ~41,000–43,000 words (excl. front/back matter).
- **Signature figures:** F1.1 (reference architecture), F6.1 (AI model lifecycle), F8.1 (data→evidence), F13.1 (integration boundaries), F16.1 (delivery roadmap).
- **Hard gates:** Chapters 3, 5, 6, 9, 10, 14 require the medical evidence map + medical-review; Chapters 6, 7, 14 require documented **AI validation & licensing corroboration** before any performance/compliance claim; Chapter 13 requires **Tamin/IHIO integration corroboration**; nothing drafts before Phase 1 audit **and** first-party corroboration of P1 items.

*Approved as architecture only. Drafting authorization is a separate, explicit decision (constitution §8),
and for Volume II is additionally conditional on first-party technical corroboration.*
