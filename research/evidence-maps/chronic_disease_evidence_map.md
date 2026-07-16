# Medical Evidence Map — Chronic-Disease Pathways

**Owner:** Medical Affairs (HamrahDoctor Strategy Book)
**Access date for all sources:** 2026-07-16
**Status:** Working evidence map — anchors all future clinical claims. Not board-approved until `scientific_review` sign-off.

---

## 0. Purpose, scope, and how to read this map

This map documents the authoritative clinical-guideline consensus for the chronic-disease pathways central to HamrahDoctor's disease programs. Its function is to give every downstream clinical claim a traceable line back to a recognized guideline or peer-reviewed source. It is a map of **guideline consensus, not product promotion**.

**Conditions covered:** type 2 diabetes (T2D), hypertension (HTN), cardiovascular (CV) risk / primary prevention, chronic kidney disease (CKD), obesity / metabolic syndrome (MetS); with a brief note on multiple sclerosis (MS) given CinnaGen relevance.

**Evidence classification legend (applied to each claim):**
- **[VERIFIED FACT]** — stated in a recognized guideline, WHO NCD source, or peer-reviewed literature that was retrieved for this map.
- **[ANALYSIS]** — a synthesis/interpretation by Medical Affairs across sourced facts.
- **[INFERENCE]** — a reasoned implication for a digital monitoring platform; not a guideline statement.
- **[UNKNOWN]** — could not be verified from an accessed source; listed in the UNKNOWN register.

**Evidence grading conventions referenced:** ADA grades recommendations **A / B / C / E** (A = strongest RCT evidence; E = expert consensus). ESC/ESH and KDIGO use a **Class of Recommendation (I–III)** and **Level of Evidence (A–C)** framework; KDIGO additionally grades strength **1 (strong) / 2 (weak)** with evidence quality **A–D**.

### 0.1 Method and access limitation (read before relying on any URL)

> **Access method:** On the access date, direct full-page `WebFetch` to primary guideline/publisher origins (WHO fact sheets, diabetesjournals.org, KDIGO PDF, NCBI/PMC) returned **HTTP 403 (origin anti-bot)**, and several data hosts (who.int, cdn.who.int, worldbank.org, wikipedia.org) were **blocked by egress policy (403 CONNECT)**. Content below was therefore accessed and synthesized through the **web-search retrieval channel**, which returns page-derived summaries and the canonical source URLs. **Consequence:** the URLs in the SOURCE TABLE are the correct authoritative locations for each claim and were surfaced/summarized via retrieval, but the exact quoted figures were **not independently confirmed against a full-page fetch of the primary PDF/HTML**. Before any figure is published as a HamrahDoctor clinical claim, it should be re-verified against the primary document (e.g., via institutional access or an authenticated fetch). This caveat is a **known limitation**, not a licence to overstate. Numbers here carry their source; none are invented.

---

## 1. Type 2 Diabetes (T2D)

### 1.1 Definition, diagnosis, and burden
- **[VERIFIED FACT]** Diagnosis (ADA Standards of Care) is met by any of: **HbA1c ≥6.5%**, **fasting plasma glucose (FPG) ≥126 mg/dL**, **2-h plasma glucose ≥200 mg/dL on 75-g OGTT**, or **random plasma glucose ≥200 mg/dL with symptoms of hyperglycemia**. Prediabetes: **FPG 100–125 mg/dL and/or HbA1c 5.7–6.4%**. *(ADA Standards of Care in Diabetes, Section 2 — Diagnosis & Classification.)*
- **[VERIFIED FACT]** Global burden (IDF Diabetes Atlas, 11th ed., 2025 estimates): **~11.1% of adults aged 20–79 (1 in 9) live with diabetes**; **>90% have type 2 diabetes**; **>4 in 10 adults with diabetes are undiagnosed** (undiagnosed share ~58.7% / 45.5% / 28.9% in low- / middle- / high-income countries). Projected to **~853 million (1 in 8) by 2050 (+46%)**. *(IDF Diabetes Atlas 2025.)*

### 1.2 Authoritative guideline(s) and core management principles
- **Primary guideline:** **ADA Standards of Care in Diabetes** (annually updated; 2025 and 2026 editions current as of access date), Section 9 *Pharmacologic Approaches to Glycemic Treatment*. The **ADA/EASD consensus report** on managing hyperglycemia is the widely used companion.
- **[VERIFIED FACT] Glycemic targets:** general goal **HbA1c <7% (<53 mmol/mol)** for many non-pregnant adults; **individualized** (e.g., <7–7.5% for older adults in good health, balancing hypoglycemia risk). For CGM users, **time-in-range (TIR, 70–180 mg/dL) goal >70%**, with **time <70 mg/dL <4%** and **time <54 mg/dL <1%** (stricter for older adults).
- **[VERIFIED FACT] Drug selection principle (2025/2026 shift):** medication choice is driven by **comorbidity and organ-protection benefit**, not glucose alone. **GLP-1 receptor agonists** and **SGLT2 inhibitors** are prioritized for their benefits in **cardiovascular disease, chronic kidney disease, heart failure, weight, and MASLD**, independent of metformin/HbA1c. The 2025 update broadened GLP-1 RA use and emphasized **earlier combination therapy** over strict stepwise escalation, and selecting agents with **sufficient efficacy to reach multiple goals simultaneously** (revised Rec. 9.8).
- **[ANALYSIS]** Metformin remains a common, low-cost first-line glucose-lowering agent, but the modern paradigm is **comorbidity-driven, individualized therapy** rather than a fixed metformin-first ladder — a nuance HamrahDoctor decision-support must reflect.

### 1.3 Evidence strength
- **[VERIFIED FACT]** Cardiovascular/renal benefits of SGLT2i and GLP-1 RA rest on large dedicated outcome RCTs and are among the **highest-graded (Grade A)** recommendations in the ADA framework. Glycemic-target recommendations are graded **A–E** by context.

### 1.4 Safety / monitoring relevant to a digital platform
- **[VERIFIED FACT]** **SGLT2 inhibitors:** risk of **(euglycemic) diabetic ketoacidosis (DKA)**, **genital mycotic infections** (risk ratio ~3.3; usually mild), **volume depletion**, and rare **Fournier's gangrene**. Sick-day rules and DKA-symptom escalation matter.
- **[VERIFIED FACT]** **GLP-1 RA:** **GI adverse events (nausea, vomiting, diarrhea, constipation) in ~40–70%**, usually transient during dose escalation; monitor at titration.
- **[INFERENCE]** A digital monitoring platform is well-suited to **HbA1c/CGM-TIR tracking, hypoglycemia flagging, titration-phase GI/DKA symptom check-ins, and annual comorbidity screening prompts** — all **advisory** to the treating physician.

### 1.5 Conflicts / caveats
- **[ANALYSIS]** ADA (US) vs. regional/EASD emphasis differ mainly in structure, not direction; the notable shift is 2024→2025 ADA moving from stepwise toward **earlier combination and comorbidity-led** therapy.

---

## 2. Hypertension (HTN)

### 2.1 Definition and burden
- **[VERIFIED FACT]** Global burden (WHO *Global report on hypertension*, 2023): **~1.28 billion adults aged 30–79 have hypertension**, two-thirds in low- and middle-income countries; **~46% are unaware**, **only ~42% are treated**, and **only ~1 in 5 (21%) have it controlled**. It contributes to an estimated **10.8 million avoidable deaths/year**; scaling coverage could avert **~76 million deaths (2023–2050)**. *(WHO 2023.)*
- **[VERIFIED FACT]** Threshold definitions differ by guideline (see 2.4).

### 2.2 Authoritative guideline(s) and core principles
- **Primary guidelines:** **2024 ESC Guidelines for the management of elevated blood pressure and hypertension** (endorsed by ESE and ESO); **2025 AHA/ACC High Blood Pressure Guideline**; **2020 ISH Global Hypertension Practice Guidelines** (global/low-resource).
- **[VERIFIED FACT] ESC 2024:** retains **hypertension diagnosis at ≥140/90 mmHg (office)**, but introduces a new **"Elevated BP" category (SBP 120–139 or DBP 70–89 mmHg)** requiring **formal CVD risk stratification (SCORE2/SCORE2-OP)** to decide on pharmacotherapy. New **on-treatment systolic target 120–129 mmHg** for most adults tolerating therapy, with **relaxed targets** for intolerance, age ≥85, symptomatic orthostasis, moderate-to-severe frailty, or limited life expectancy.
- **[VERIFIED FACT] AHA/ACC 2025:** maintains **Stage 1 hypertension = 130–139/80–89 mmHg** (continuity with 2017) and a **universal treatment target <130/80 mmHg**.
- **[VERIFIED FACT] ISH 2020:** dual **"essential" (minimum standard) vs "optimal"** care tiers, explicitly designed for **low- and high-resource settings** and use by nurses/community health workers — directly relevant to Middle East / Central Asia deployment.

### 2.3 Evidence strength
- **[ANALYSIS]** All three are consensus documents built on large RCT/meta-analytic evidence for BP-lowering reducing CV events; recommendations carry Class I–IIb / Level A–C designations within each document (specific class/level per recommendation not re-verified here — see UNKNOWN).

### 2.4 Conflicts / differing recommendations (record explicitly)
- **[VERIFIED FACT] Diagnostic-threshold conflict:** **AHA/ACC 2025 defines hypertension at ≥130/80** whereas **ESC 2024 reserves "hypertension" for ≥140/90** (labeling 130–139/80–89 as "Elevated BP"). Underlying philosophies: US = earlier intervention to limit subclinical vascular remodeling; Europe = avoid premature pharmacotherapy of low-risk people.
- **[VERIFIED FACT] Treatment-target nuance:** AHA/ACC target **<130/80**; ESC targets an **on-treatment window 120–129/70–79** with an explicit **lower safety boundary** (avoid excessive SBP reduction).
- **[INFERENCE]** HamrahDoctor logic must be **guideline-selectable** (regional default likely ESC/ISH) and must **never present a single threshold as universal truth**; clinician sets the operative guideline.

### 2.5 Safety / monitoring for a digital platform
- **[INFERENCE]** Home/ambulatory BP capture, adherence prompts, and orthostatic-symptom/hypotension flags fit the platform; over-aggressive targets in frail/elderly patients are a key safety guardrail (advisory only).

---

## 3. Cardiovascular (CV) Risk / Primary Prevention

### 3.1 Definition and approach
- **[VERIFIED FACT]** **2021 ESC Guidelines on cardiovascular disease prevention in clinical practice** anchor risk on **SCORE2 (ages 40–69)** and **SCORE2-OP (≥70)**, estimating **10-year risk of fatal AND non-fatal** CV events (a change from the older fatal-only SCORE), **regionally calibrated** to European risk regions. Categories: **low / moderate / high / very-high** risk, with defined handling of established ASCVD, diabetes, and specific risk conditions.
- **[VERIFIED FACT]** The guideline uses a **stepwise, individualized intensification** approach across LDL-C, BP, and glycemic goals.

### 3.2 LDL-C targets (core, widely cited)
- **[VERIFIED FACT]** LDL-C goals by risk (ESC): **<1.4 mmol/L (<55 mg/dL)** very-high risk; **<1.8 mmol/L (<70 mg/dL)** high risk; **<2.6 mmol/L (<100 mg/dL)** moderate risk; **<3.0 mmol/L (<116 mg/dL)** low risk. (Very-high-risk patients also generally target ≥50% LDL-C reduction.)

### 3.3 Evidence strength & conflicts
- **[ANALYSIS]** LDL-lowering ("lower is better") and BP-lowering benefits rest on large statin/ezetimibe/PCSK9 and antihypertensive RCT programs — high-grade evidence. **Regional calibration caveat:** SCORE2 is calibrated to European regions; **direct applicability to Middle East / Central Asia populations is uncertain** and may require local recalibration ([UNKNOWN] — see register).
- **[VERIFIED FACT]** ESC recognizes an **"extreme risk"** designation for recurrent events despite maximal statins / polyvascular disease.

### 3.4 Digital-platform relevance
- **[INFERENCE]** Automated SCORE2/SCORE2-OP calculation, lipid-panel trending, and goal-attainment dashboards are natural fits — presented as **advisory risk estimates**, with an explicit note when the population falls outside the tool's validated/calibrated range.

---

## 4. Chronic Kidney Disease (CKD)

### 4.1 Definition, classification, burden
- **[VERIFIED FACT]** **KDIGO 2024 Clinical Practice Guideline for the Evaluation and Management of CKD:** CKD = abnormalities of kidney structure or function present **≥3 months**. Classified by **Cause, GFR category (G1–G5), Albuminuria category (A1–A3) — the "CGA" system**. GFR categories: **G1 ≥90; G2 60–89; G3a 45–59; G3b 30–44; G4 15–29; G5 <15 mL/min/1.73 m²**.
- **[VERIFIED FACT]** Creatinine-based **eGFR** is the first-line estimate; **cystatin C** is incorporated for confirmation/specific populations and for **drug-dosing** decisions via validated equations.

### 4.2 Core management principles
- **[VERIFIED FACT]** Four evidence-based pillars: **(1) SGLT2 inhibitors** for CKD **with proteinuria, with or without diabetes**; **(2) RAAS inhibitors (ACEi/ARB)** for BP control and proteinuria reduction; **(3) statins** to reduce ASCVD risk; **(4) BP control**. (Guideline also addresses nutrition, and newer agents such as finerenone/GLP-1 RA in relevant populations.)
- **[VERIFIED FACT] Monitoring:** assess **albuminuria (UACR) and GFR at least annually** in people with CKD (more often by risk category). After starting a **hemodynamically active therapy (RAASi or SGLT2i)**, a **>30% eGFR change** on repeat testing exceeds expected variability and warrants evaluation.

### 4.3 Evidence strength
- **[VERIFIED FACT]** SGLT2i recommendations for CKD are strong (backed by dedicated renal-outcome RCTs, e.g., high-grade KDIGO recommendations). Specific 1A/2B grade per recommendation not independently re-verified here (see UNKNOWN).

### 4.4 Digital-platform relevance
- **[INFERENCE]** Platform value: **eGFR/UACR scheduling and trending, CGA-stage risk heat-map, and post-initiation eGFR-dip surveillance (the >30% rule)**, plus drug-dose-by-eGFR flags — all advisory to the clinician.

---

## 5. Obesity / Metabolic Syndrome (MetS)

### 5.1 Definitions and burden
- **[VERIFIED FACT]** WHO adult definitions: **overweight = BMI ≥25 kg/m²; obesity = BMI ≥30 kg/m²** (BMI = kg/m²). In **2022, ~2.5 billion adults were overweight, of whom ~890 million had obesity**; adult obesity has **more than doubled since 1990** (adolescent obesity quadrupled). *(WHO Obesity & Overweight fact sheet; World Obesity Atlas 2025.)*
- **[VERIFIED FACT]** **Metabolic syndrome — harmonized criteria (2009 IDF/AHA/NHLBI et al.):** ≥3 of 5: **(1) elevated waist circumference** (population-/ethnicity-specific; e.g., ≥102 cm men / ≥88 cm women in one common cut-set); **(2) triglycerides ≥150 mg/dL** (or treated); **(3) HDL <40 mg/dL men / <50 mg/dL women** (or treated); **(4) BP ≥130 systolic and/or ≥85 diastolic** (or treated); **(5) fasting glucose ≥100 mg/dL** (or treated).
- **[ANALYSIS]** Waist-circumference thresholds are **ethnicity-specific**; the harmonized statement explicitly defers to population-specific cut-points — important for a Middle East / Central Asia platform (Iranian/regional thresholds may differ from the US cut-set quoted).

### 5.2 Guidelines / management principles
- **[ANALYSIS]** Obesity management follows a **chronic-disease model**: lifestyle foundation, structured behavioral programs, and **pharmacotherapy (notably GLP-1 / dual-incretin agents)** and metabolic surgery for eligible patients; disease-specific obesity guidelines (e.g., specialty society obesity-management guidelines) were **not directly retrieved** for this map (see UNKNOWN).
- **[VERIFIED FACT]** GLP-1 RA (used as obesity medications) carry the same **GI adverse-event profile** and rare pancreatitis/gastroparesis/bowel-obstruction signals noted in §1.4; monitoring during titration applies.

### 5.3 Digital-platform relevance
- **[INFERENCE]** Weight/BMI/waist trending, MetS-component screening (BP, lipids, glucose), and behavioral-program engagement are strong fits — advisory, non-prescribing.

---

## 6. Multiple Sclerosis (MS) — brief note (CinnaGen relevance)

- **[VERIFIED FACT]** Global prevalence: **~2.8 million people with MS worldwide (2020)** per the **MS International Federation, Atlas of MS, 3rd edition**; prevalence is rising.
- **[VERIFIED FACT]** **Guideline:** the **American Academy of Neurology (AAN) practice guideline on disease-modifying therapies (DMTs) for adults with MS** provides ~30 recommendations on **starting, switching, and stopping DMTs**.
- **[VERIFIED FACT] CinnaGen relevance:** CinnaGen markets **CinnoVex (biosimilar interferon beta-1a)**, approved by the Iranian FDA (2007) and used by ~11,000 patients per company/registry sources; is developing an **ocrelizumab biosimilar** (Phase III reported); and has a **peginterferon beta-1a** program. These are **biosimilar/biogeneric** products.
- **[ANALYSIS / GUARDRAIL]** Any HamrahDoctor claim touching CinnaGen MS products must (a) treat them as **biosimilars requiring their own efficacy/safety and immunogenicity evidence** (e.g., neutralizing-antibody data), (b) avoid **brand-specific prescribing recommendations**, and (c) route DMT decisions to the neurologist. MS is a note here, not a core monitoring pathway.

---

## 7. Cross-cutting implications for a digital monitoring platform (advisory framing)

- **[INFERENCE]** Across all five core conditions, the platform's defensible role is **measurement, trending, guideline-referenced flagging, and adherence/engagement support** — explicitly **advisory decision-support**, not autonomous prescribing.
- **[GUARDRAIL — constitution §5]** (1) All AI/decision-support output is **ADVISORY**; (2) **physician autonomy is explicit and final**; (3) **no product-biased or brand-specific prescribing recommendations**; (4) guideline **selectability** (region-appropriate) is required where guidelines conflict (notably HTN thresholds); (5) risk tools (SCORE2) must be labeled when used **outside their validated/calibrated population**.
- **[ANALYSIS]** Highest-confidence, guideline-anchored monitoring targets: **HbA1c/CGM-TIR (T2D); home BP + control status (HTN); LDL-C goal attainment + SCORE2 (CV risk); eGFR/UACR + post-initiation eGFR-dip rule (CKD); BMI/waist + MetS components (obesity/MetS).**

---

## 8. SOURCE TABLE

| # | Claim | Class | Guideline / Source | Exact URL | Access date | Notes / conflicts |
|---|-------|-------|--------------------|-----------|-------------|-------------------|
| 1 | T2D diagnostic thresholds (HbA1c ≥6.5%, FPG ≥126, 2-h ≥200, random ≥200 + symptoms); prediabetes ranges | VERIFIED FACT | ADA Standards of Care 2025, Sec. 2 (via Medscape/Exploration summaries) | https://emedicine.medscape.com/article/2172154-overview ; https://www.explorationpub.com/Journals/eemd/Article/101428 | 2026-07-16 | Standard ADA criteria; re-verify vs primary ADA Sec. 2 |
| 2 | Global diabetes burden 11.1% adults, >90% T2D, >40% undiagnosed, 853M by 2050 | VERIFIED FACT | IDF Diabetes Atlas 2025 (11th ed.) | https://idf.org/about-diabetes/diabetes-facts-figures/ ; https://diabetesatlas.org/resources/idf-diabetes-atlas-2025/ | 2026-07-16 | Undiagnosed detail: https://diabetesjournals.org/care/article/49/3/490/164378 |
| 3 | ADA glycemic targets: HbA1c <7% general, TIR >70%, hypoglycemia limits | VERIFIED FACT | ADA Standards of Care 2025, Sec. 6 (via TimeInRange / US Pharmacist summaries) | https://www.timeinrange.org/time-in-range-in-the-2025-ada-standards-of-care/ ; https://www.uspharmacist.com/article/attaining-ada-glycemic-targets | 2026-07-16 | Individualized targets for older adults |
| 4 | T2D drug selection driven by CV/renal/weight comorbidity; SGLT2i & GLP-1 RA prioritized; earlier combination (2025 shift) | VERIFIED FACT | ADA Standards of Care 2025/2026, Sec. 9 | https://diabetesjournals.org/care/article/49/Supplement_1/S183/163934/9-Pharmacologic-Approaches-to-Glycemic-Treatment ; https://www.explorationpub.com/Journals/eemd/Article/101428 | 2026-07-16 | 2025 emphasizes combination over stepwise; Rec. 9.8 revised |
| 5 | SGLT2i safety: euglycemic DKA, genital mycotic infection (RR~3.3), Fournier's | VERIFIED FACT | StatPearls / peer-reviewed meta-analyses | https://www.ncbi.nlm.nih.gov/books/NBK576405/ ; https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10613530/ | 2026-07-16 | Class-effect safety signals |
| 6 | GLP-1 RA safety: GI AEs 40–70%, transient; pancreatitis signal debated | VERIFIED FACT | Peer-reviewed safety reviews / FAERS analyses | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12904723/ ; https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10891568/ | 2026-07-16 | Long-term RCTs largely dispel pancreatic-cancer concern |
| 7 | HTN global burden 1.28B (30–79); 46% unaware, 42% treated, ~21% controlled; 10.8M deaths/yr | VERIFIED FACT | WHO Global report on hypertension 2023 | https://www.who.int/news/item/19-09-2023-first-who-report-details-devastating-impact-of-hypertension-and-ways-to-stop-it | 2026-07-16 | WHO host egress-blocked; figures via retrieval + Nature summary https://www.nature.com/articles/s41440-024-01622-w |
| 8 | ESC 2024: HTN ≥140/90; new "Elevated BP" 120–139/70–89; on-treatment SBP target 120–129 | VERIFIED FACT | 2024 ESC Guidelines (Eur Heart J) | https://academic.oup.com/eurheartj/article/45/38/3912/7741010 | 2026-07-16 | Endorsed by ESE, ESO |
| 9 | AHA/ACC 2025: Stage 1 HTN 130–139/80–89; target <130/80 | VERIFIED FACT | 2025 AHA/ACC High BP Guideline (JACC/Hypertension) | https://www.jacc.org/doi/10.1016/j.jacc.2025.07.010 ; https://www.ahajournals.org/doi/10.1161/HYPERTENSIONAHA.125.25418 | 2026-07-16 | **CONFLICT with ESC threshold** |
| 10 | ESC vs AHA/ACC HTN threshold & target conflict (philosophy) | VERIFIED FACT | Comparative review | https://hvt-journal.com/articles/art654 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12995957/ | 2026-07-16 | Core recorded conflict |
| 11 | ISH 2020 "essential vs optimal" tiered care for low-resource settings | VERIFIED FACT | 2020 ISH Global Hypertension Practice Guidelines | https://www.ahajournals.org/doi/10.1161/HYPERTENSIONAHA.120.15026 ; https://ish-world.com/global-hypertension-practice-guidelines | 2026-07-16 | Relevant to ME/Central Asia deployment |
| 12 | ESC 2021 prevention: SCORE2 (40–69) / SCORE2-OP (≥70), fatal+non-fatal 10-yr risk, regional calibration, risk categories | VERIFIED FACT | 2021 ESC CVD Prevention Guidelines | https://www.acc.org/Latest-in-Cardiology/Articles/2022/01/31/18/12/Whats-New-in-the-2021-ESC-Guidelines-on-CVD-Prevention ; https://eas-society.org/wp-content/uploads/2022/05/2021-Prevention-Guidelines.pdf | 2026-07-16 | "Extreme risk" designation noted |
| 13 | ESC LDL-C goals: <1.4 / <1.8 / <2.6 / <3.0 mmol/L by risk | VERIFIED FACT | 2021 ESC Prevention / 2019 ESC-EAS dyslipidaemia | https://pmc.ncbi.nlm.nih.gov/articles/PMC8555443/ ; https://www.cardionerds.com/2021-esc-cvpreventionguidelines/ | 2026-07-16 | mg/dL: 55/70/100/116 |
| 14 | KDIGO 2024 CKD def (≥3 mo), CGA classification, GFR categories G1–G5 | VERIFIED FACT | KDIGO 2024 CKD Guideline | https://kdigo.org/wp-content/uploads/2024/03/KDIGO-2024-CKD-Guideline.pdf | 2026-07-16 | PDF origin 403; via ScienceDirect exec summary https://www.sciencedirect.com/science/article/pii/S0085253823007640 |
| 15 | KDIGO 2024 pillars: SGLT2i (proteinuric CKD ± diabetes), RAASi, statins, BP; annual eGFR/UACR; >30% eGFR-change rule after RAASi/SGLT2i | VERIFIED FACT | KDIGO 2024 CKD Guideline (+ pharmacist primer) | https://pmc.ncbi.nlm.nih.gov/articles/PMC12158546/ | 2026-07-16 | eGFR (creatinine) first; cystatin C for confirmation/dosing |
| 16 | WHO obesity/overweight definitions & burden: BMI ≥25 / ≥30; 2.5B overweight, 890M obesity (2022) | VERIFIED FACT | WHO Obesity & Overweight fact sheet; World Obesity Atlas 2025 | https://www.who.int/news-room/fact-sheets/detail/obesity-and-overweight ; https://data.worldobesity.org/publications/world-obesity-atlas-2025-v7.pdf | 2026-07-16 | WHO host egress-blocked; figures via retrieval |
| 17 | Metabolic syndrome harmonized criteria (≥3 of 5) | VERIFIED FACT | 2009 Harmonizing the Metabolic Syndrome (Circulation) | https://www.ahajournals.org/doi/10.1161/circulationaha.109.192644 ; https://world-heart-federation.org/wp-content/uploads/2017/05/1640.full_.pdf | 2026-07-16 | Waist cut-points ethnicity-specific |
| 18 | MS global prevalence ~2.8M (2020) | VERIFIED FACT | MSIF Atlas of MS, 3rd ed. | https://pmc.ncbi.nlm.nih.gov/articles/PMC7720355/ ; https://www.msif.org/wp-content/uploads/2020/10/Atlas-3rd-Edition-Epidemiology-report-EN-updated-30-9-20.pdf | 2026-07-16 | — |
| 19 | AAN MS DMT practice guideline (~30 recs: start/switch/stop) | VERIFIED FACT | AAN Practice Guideline (Neurology 2018) | https://www.neurology.org/doi/10.1212/WNL.0000000000005347 ; https://pubmed.ncbi.nlm.nih.gov/29686116/ | 2026-07-16 | — |
| 20 | CinnaGen MS biosimilars: CinnoVex (IFN β-1a, IR-FDA 2007), ocrelizumab biosimilar (Ph III), peginterferon β-1a | VERIFIED FACT | AdisInsight / GaBI / ClinicalTrials.gov | https://adisinsight.springer.com/drugs/800056021 ; https://gabionline.net/pharma-news/phase-iii-trial-results-of-cinnagen-s-ocrelizumab-similar-biotherapeutic-product ; https://clinicaltrials.gov/study/NCT05242133 | 2026-07-16 | Treat as biosimilars; verify company facts vs primary CinnaGen sources |

---

## 9. UNKNOWN register (verify before publication)

1. **[UNKNOWN]** Exact WHO diabetes fact-sheet figures (deaths attributable, undiagnosed %) — WHO fact-sheet host was egress-blocked; diabetes burden here is sourced to **IDF Atlas 2025** instead. Re-verify against WHO diabetes fact sheet directly.
2. **[UNKNOWN]** Specific **Class of Recommendation / Level of Evidence** letters for individual ESC 2024 HTN, ESC 2021 prevention, and KDIGO 2024 recommendations (I/IIa/IIb; A/B/C; 1A/2B) — not independently re-verified per-recommendation from primary PDFs (origin 403). Direction/strength characterized qualitatively.
3. **[UNKNOWN]** Whether current (2026) ADA edition changes any T2D target/selection statement quoted from the 2025 edition — 2026 edition exists; confirm section 9 wording before citing 2026.
4. **[UNKNOWN]** **Regional recalibration** of SCORE2/SCORE2-OP for Middle East / Central Asia (Iran) populations — applicability outside European calibration regions is uncertain; needs local validation source.
5. **[UNKNOWN]** **Ethnicity/region-specific waist-circumference cut-points** applicable to Iranian/regional populations (the harmonized statement defers to population-specific values; the US cut-set quoted may not apply).
6. **[UNKNOWN]** A dedicated **obesity-management clinical guideline** (specialty society) was not directly retrieved; obesity management principles here are [ANALYSIS]. Retrieve a primary obesity guideline before making graded obesity-treatment claims.
7. **[UNKNOWN]** Exact **CinnaGen product facts** (patient counts, approval dates, pipeline stage) require verification against **primary CinnaGen / regulatory** sources per CLAUDE.md non-negotiable on company facts.
8. **[UNKNOWN]** Primary-document confirmation of all quoted numerics — see §0.1 access limitation; every figure should be re-fetched from the primary PDF/HTML before publication.

---

*Prepared by Medical Affairs. All decision-support framing is ADVISORY; physician autonomy is explicit; no brand-specific prescribing recommendations. Hand off to Researcher (source re-verification) and Critic (`scientific_review`).*
