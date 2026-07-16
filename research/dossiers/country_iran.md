# Iran Chronic-Disease & Digital-Health Dossier

**Prepared by:** Market Intelligence + Healthcare Economist specialist
**Access date (all sources):** 2026-07-16
**Purpose:** Ground the national (Iran) strategy for HamrahDoctor (CinnaGen ecosystem) in verified evidence on health-system structure, chronic/metabolic disease burden, and the digital-health environment.

---

## 0. Evidence-integrity note (read first)

**Retrieval method / material limitation.** During this session, direct full-text retrieval was **not available**: both the `WebFetch` tool and command-line `curl` were blocked by the session's egress policy (HTTP 403 on host CONNECT for PMC, Nature, World Bank, WHO EMRO, Commonwealth Fund, DataReportal, etc.). The **only working retrieval channel was `WebSearch`**, which returns the search engine's extracted text/snippets from the named source pages. Consequently:

- Every figure below was obtained via **WebSearch extraction of the cited primary/authoritative page**, not by reading the full text end-to-end. I cite the exact page URL that the figure was extracted from.
- Figures should be treated as **high-confidence but pending full-text confirmation** where the number is load-bearing. This is flagged in the source table Notes column.
- I have **not invented any number**. Where a specific figure could not be surfaced (e.g., IDF Iran-specific diabetes headcount), it is listed as **[UNKNOWN]** rather than estimated.

**Classification legend:** `[VERIFIED FACT]` = stated in an authoritative/primary source and extracted verbatim/near-verbatim; `[ANALYSIS]` = my interpretation of sourced facts; `[INFERENCE]` = reasoned but not directly stated; `[UNKNOWN]` = not found in accessed sources.

**Observed vs modeled:** STEPS surveys, cohort studies, and DataReportal connection counts are **observed/measured**. IDF Atlas country figures, GBD age-standardized rates, and Statista smartphone-user counts are **modeled estimates**. These are kept separate in the text.

---

## 1. Health-system structure & insurance

### 1.1 Overall architecture
[VERIFIED FACT] Iran operates a predominantly **insurance-based** health system. Basic health insurers fall into three functional groups: (a) **Social Health Insurance** bodies — the Iran Health Insurance Organization (IHIO), the Social Security Organization (SSO), and the Armed Forces Medical Services Insurance Organization (AFMSIO); (b) Institutional Health Insurance Funds (covering their own employees); and (c) commercial insurers providing **supplementary** cover. (Source: *Iran health insurance system in transition*, PMC7807408.)

[VERIFIED FACT] The **Ministry of Health and Medical Education (MoHME)** is the system's steward and also a provider; medical universities run regional service delivery and host national IT nodes (see §4). (Source: irangov.ir MoHME page; SEPAS/Acta Inform Med.)

### 1.2 The two dominant basic insurers
[VERIFIED FACT] **Social Security Organization (SSO / "Tamin Ejtemaei" / Tamin)** — Iran's principal social-insurance institution, covering employees, wage-earners and parts of the self-employed. It provides coverage for **over 27 million people (~36% of the population)**; enrolment is **mandatory** for private-sector workers. (Source: WebSearch extraction of PMC7807408 / SSA "Social Security Programs Throughout the World: Iran".)

[VERIFIED FACT] **Iran Health Insurance Organization (IHIO)** — covers rural residents, civil servants, students, and informal-sector/self-employed workers. Enrolment is **automatic for rural residents, mandatory for civil servants, voluntary for others.** IHIO runs **four subfunds**: government employees & dependents; rural residents; the self-employed ("Iranians" fund) & dependents; and "other sectors" (students, professional associations, etc.). (Source: PMC7807408 / Commonwealth Fund Iran profile via WebSearch.)

[VERIFIED FACT] **Armed Forces Medical Services Insurance Organization (AFMSIO)** — covers military personnel and their families. (Source: same.)

### 1.3 Coverage, cost-sharing & financing
[VERIFIED FACT] Iran has extended public health-insurance coverage toward near-universal levels — an estimated **~95% of the population** covered by a public scheme (2017 estimate), following the **Health Transformation Plan (HTP), launched 2014**, and the 2005 rural-insurance scheme. (Source: P4H Network Iran page / tandfonline CEOR.S219802 via WebSearch.)

[VERIFIED FACT] Typical statutory cost-sharing: patients pay **~10% of inpatient** and **~30% of outpatient** service costs under most plans; civil servants contribute ~2.3% of salary; rural/marginalized coverage is government-funded. (Source: Commonwealth Fund Iran profile via WebSearch.)

[VERIFIED FACT / CONFLICT] **Out-of-pocket (OOP) share of current health expenditure** — sources differ by year and methodology:
- **39.1%** of current health expenditure in **2022** (with public sources 49.3%, voluntary prepayment 8.7%). (Source: P4H Network Iran.)
- **43.15%** of total health expenditure in **2023**. (Source: WebSearch extraction, PMC financial-protection literature.)
- Historically **~52.1% (2013)**, declining from ~53.6% pre-HTP. (Source: PMC6277713 / PMC7606373.)
- [ANALYSIS] Direction of travel: OOP fell materially after the 2014 HTP but **remains high (~40%)** — a structural driver of demand for lower-cost, digital-first care channels.

[VERIFIED FACT] **Health spending level:** current health expenditure **~5.3–5.35% of GDP (2022)**; **~US$238 per capita (2022, current US$)**. (Source: TheGlobalEconomy.com / World Bank SH.XPD.CHEX indicators via WebSearch.)

---

## 2. Burden of chronic / metabolic disease

> Iran's epidemiology is dominated by NCDs. [VERIFIED FACT] Per WHO, **NCDs are the leading cause of mortality**, contributing **~75.3% of the overall disease burden**; the four main NCDs are cardiovascular disease, cancers, diabetes and chronic respiratory disease. (Source: WHO / Nature s41598-024-58629-z via WebSearch.) [VERIFIED FACT] The probability of premature death (ages 30–70) from NCDs was **~14.95% in 2016** (down from 21.36% in 2006); other reporting cites ~17%. (Source: WHO EMRO premature-mortality study; applications.emro.who.int/emhj v27.)

### 2.1 Diabetes (metabolic — highest strategic relevance)
[VERIFIED FACT — observed] **Iran STEPS 2021 survey** (national, WHO STEPwise; laboratory step N = 18,119): diabetes mellitus prevalence **14.2% (95% CI 13.4–14.9)**; prediabetes **24.8% (95% CI 23.9–25.7)**. (Source: *Evaluation of the diabetes care cascade…*, Scientific Reports s41598-023-39433-7 / PMC10439917.)
[VERIFIED FACT — observed] Trend: diabetes prevalence rose from **10.85% (2016) to 14.15% (2021)** among adults ≥25 (nearly doubled 2007–2021). (Source: J Diabetes Metab Disord s40200-023-01308-z / PMC.)
[VERIFIED FACT — observed] **Care cascade:** treatment coverage **65.0% (62.4–67.7)**; good glycemic control (HbA1c <7%) only **28.0% (25.0–31.0)** among all people with diabetes. (Source: PMC10439917.)
[VERIFIED FACT — modeled] **IDF Diabetes Atlas:** Iran has the **3rd-highest number of adults (20–79) with diabetes in the MENA region**; MENA regional prevalence **17.6%** (highest of all IDF regions). Iran is one of three MENA countries with a primary study within the past five years. (Source: diabetesatlas.org MENA region page / NBK618740.)
[UNKNOWN] The IDF Atlas **Iran-specific headcount and diabetes-related health-expenditure figure** were not surfaced in accessed search results — see UNKNOWN list.
[ANALYSIS] The gap between 65% treatment coverage and only 28% control is the single clearest clinical-value wedge for a chronic-disease management platform: the problem is not access to a prescription but **sustained control**.

### 2.2 Hypertension
[CONFLICT — definition-dependent; report all]:
- [VERIFIED FACT — modeled pooled] Age-standardized hypertension prevalence **rose 1990→2016 to 28.8% (women) and 24.2% (men)**. (Source: *Levels and Trends of Hypertension… 1990–2016*, PubMed 34196191.)
- [VERIFIED FACT — observed] **PERSIAN cohort (2014–2020):** sex-age-standardized prevalence **22.3% (JNC7)** vs **36.5% (ACC/AHA)** — illustrating guideline sensitivity. (Source: Scientific Reports s41598-022-07896-9 / PMC8904851.)
- [VERIFIED FACT — observed] **Older adults (≥60), STEPS 2016→2021:** prevalence rose to **60.57% (men)** and **71.76% (women)** by 2021; treatment rose to 36.03% (men) / 53.70% (women). (Source: Aging Clin Exp Res s40520-026-03339-x.)
- [VERIFIED FACT — observed, older] 2005 national NCD risk-factor survey (ages 25–64): **~25% hypertensive (~6.6M)**, 46% prehypertensive; awareness 34%, treatment 25%, control among treated 24%. (Source: Am J Hypertension, Oxford, article 21/6/620.)
[ANALYSIS] Low awareness/control historically + high prevalence in the elderly = large undiagnosed and uncontrolled pool suited to remote monitoring.

### 2.3 Cardiovascular disease (CVD)
[VERIFIED FACT] **CVD is the leading cause of death in Iran** — cited at **~50% of all annual deaths** and ~79% of chronic-disease deaths. (Source: PMC5439040 / GBD Iran CVD study.)
[VERIFIED FACT — modeled] **GBD 2021:** age-standardized CVD mortality **~255 deaths per 100,000** (2021). CVD spans 12 subcategories (ischemic heart disease, stroke, hypertensive heart disease, etc.). (Source: *National and Subnational Burden of CVD in Iran 1990–2021*, Global Heart gh.1429 / PMC12083073.)
[VERIFIED FACT] Leading attributable risk factors for CVD burden include high systolic blood pressure and high BMI (risk-factor decomposition). (Source: Scientific Reports s41598-025-97481-7.)

### 2.4 Obesity / overweight (metabolic risk)
[VERIFIED FACT — observed] **STEPS 2021 (adults ≥18):** overweight+obesity combined **63.02%**; obesity **24.96%**; normal weight **33.61%**. Overweight/obesity **66% in women vs 53% in men**; mean BMI 27.6 (women) vs 25.54 (men) kg/m². (Source: Frontiers in Endocrinology 10.3389/fendo.2022.1043894 / PMC9798439.)

### 2.5 Chronic kidney disease (CKD)
[VERIFIED FACT — modeled meta-analysis] CKD prevalence in the Iranian general population **~15.1%** (meta-analysis, studies to 2017) — above the global average. (Source: *Prevalence of CKD in Iranian General Population*, PubMed 29974630.)
[VERIFIED FACT — modeled GBD] Age-standardized CKD prevalence **rose to ~19.6% by 2019**; CKD became the **8th leading cause of death (2017)** (up 5 ranks from 1990). Female prevalence (18.80%) ~1.7× male (10.83%). Main drivers: hypertension, diabetes, chronic glomerulonephritis. (Source: *National trend of CKD burden 1990–2019*, PMC10638225.)
[ANALYSIS] CKD is downstream of the diabetes/hypertension burden above — reinforcing that metabolic-disease control is the highest-leverage intervention point.

---

## 3. Digital-health & telemedicine environment

### 3.1 Connectivity (the demand-side enabler)
[VERIFIED FACT — observed, Jan 2025] **DataReportal "Digital 2025: Iran":**
- Internet users **73.2 million**, internet penetration **79.6%** (start of 2025).
- Cellular mobile connections **152 million ≈ 166% of population** (multi-SIM inflated; some voice/SMS-only).
- Social-media user identities **48.0 million ≈ 52.2%** of population.
- Mobile connections grew ~4.2% (2024→2025); ~93.1% of connections are broadband (3G/4G/5G).
(Source: datareportal.com/reports/digital-2025-iran.)
[CONFLICT] Internet penetration: DataReportal **79.6%** (Jan 2025) vs a Statista Market Forecast estimate of **~91.16% (2025)**. Prefer DataReportal (observed connection base) over the modeled forecast.
[VERIFIED FACT — modeled] Statista projects **~70 million smartphone users** in Iran (up from ~60M) — a modeled estimate, not an observed count. (Source: statista.com/outlook Smartphones — Iran.)

### 3.2 Telemedicine adoption & the platform landscape
[VERIFIED FACT] Telemedicine adoption accelerated during **COVID-19**, when MoHME and providers deployed remote services for NCD patients. WHO EMRO documents Iran's remote NCD service provision during the pandemic. (Source: WHO EMRO "Islamic Republic of Iran: Remote health services provision during the COVID-19 pandemic".)
[VERIFIED FACT] Named consumer telemedicine / e-booking platforms include **Paziresh24, Doctorto, DrSaina, DrDr, Sbm24**, plus super-app entrants (**Snapp**) and app-based services (**Mask**), and hospital virtual clinics (e.g., Imam Khomeini Hospital). (Source: BMC Health Serv Res s12913-023-10488-6; Gulf City Pedia platform roundup.)
[VERIFIED FACT] **Paziresh24** — founded **2015 in Yazd** (founder Aboulfazl Sajedi); doctor search + free online appointment booking + text/audio/video consultation; ranked 1st among its active competitors; ~44 employees (Apr 2026). (Source: Tracxn / medicalstartups.org / ZoomInfo via WebSearch — company-data aggregators, secondary tier.)
[UNKNOWN] Reliable **user counts, consultation volumes, or telemedicine market size (USD)** for Iranian platforms were not found in authoritative sources — see UNKNOWN list. Aggregator "funding: $5M" claims are unverified.

### 3.3 National health-information backbone
[VERIFIED FACT] **SEPAS** — Iran's national Electronic Health Record program, introduced **2007**, aiming at an integrated EHR for every citizen. Data (demographics, diagnoses, procedures, para-clinical results, billing) flow from hospital information systems via university-hosted **SEPAS nodes** into MoHME databases; **ISO 13606** is the core standard; the **Management Centre of Statistics and Information Technology** of MoHME is accountable. (Source: ITU WSIS project record; Acta Informatica Medica / PMC4720822; BMC Med Inform Decis Mak s12911-023-02100-y.)
[VERIFIED FACT] Documented limitation: SEPAS linkage is largely restricted to health-care centers and does not yet cover the full National Health Information Network. (Source: same.)

---

## 4. Health-data & telemedicine regulation (high level)

[VERIFIED FACT] As characterized in health-policy research, Iran has **historically lacked a dedicated, specific telemedicine regulation** — no defined national telemedicine program embedded in the health system or insurance organizations, and MoHME (as system policymaker) has been criticized for not setting standards and reimbursement conditions. (Source: BMC Health Serv Res s12913-023-10488-6, "Challenges and solutions for implementing telemedicine in Iran.")
[VERIFIED FACT] Recent research documents **ethical and governance gaps** in Iran's digital-health sector from the perspective of users and startups. (Source: BMC Health Serv Res s12913-026-14439-9, 2026.)
[VERIFIED FACT] WHO EMRO has argued for the **necessity of implementing telemedicine systems** in Iran, implying an unmet governance/infrastructure need. (Source: WHO EMRO, EMHJ 27(2), 2021.)
[ANALYSIS] Regulatory posture is **permissive-but-unstructured**: platforms operate and grew through COVID-19, but the absence of clear telemedicine standards, data-protection specifics, and insurer reimbursement pathways is both a **risk** (rules could tighten) and an **opportunity** (a compliant, standards-aligned platform could help define the category and integrate with SEPAS/insurers).
[UNKNOWN] A specific Iranian statute on health-data protection / patient-data privacy (name, year, enforcement body) was not identified in accessed sources — see UNKNOWN list.

---

## 5. Strategic read-through (ANALYSIS — clearly separated from fact)

1. [ANALYSIS] **Metabolic disease is the market.** Diabetes 14.2% + prediabetes 24.8% (STEPS 2021), overweight/obesity 63%, hypertension 22–37%, CKD ~15–20% — a large, growing, interlinked chronic burden. The clinical failure mode is **control, not access** (65% treated but 28% controlled for diabetes).
2. [ANALYSIS] **Demand-side infrastructure is ready.** ~79.6% internet penetration and a broadband-dominant mobile base make a smartphone-first chronic-care model feasible at national scale.
3. [ANALYSIS] **Financial pressure favors digital.** OOP ~40% of health spending sustains demand for cheaper, remote, adherence-focused care.
4. [ANALYSIS] **Regulatory whitespace + SEPAS** = a first-mover opportunity to build standards-aligned, insurer-integrable infrastructure — but with governance/data-protection ambiguity as the principal risk.
5. [ANALYSIS] **Fragmented insurers (SSO/Tamin, IHIO, AFMSIO)** mean reimbursement integration must be negotiated pool-by-pool; there is no single national payer to plug into.

---

## 6. SOURCE TABLE

| # | Claim | Class | Source title | Exact URL | Access date | Notes / conflicts |
|---|-------|-------|--------------|-----------|-------------|-------------------|
| 1 | Iran is insurance-based; 3 basic-insurer groups (IHIO/SSO/AFMSIO) + supplementary | VERIFIED FACT | Iran health insurance system in transition: equity concerns and steps to achieve UHC | https://pmc.ncbi.nlm.nih.gov/articles/PMC7807408/ | 2026-07-16 | Via WebSearch extraction (full-text fetch blocked by egress policy) |
| 2 | SSO/Tamin covers >27M (~36%), mandatory for private-sector workers | VERIFIED FACT | Social Security Programs Throughout the World: Iran (SSA) / PMC7807408 | https://www.ssa.gov/policy/docs/progdesc/ssptw/2018-2019/asia/iran.html | 2026-07-16 | Via WebSearch; 2018/2019 vintage |
| 3 | IHIO covers rural/civil servants/students/self-employed; 4 subfunds | VERIFIED FACT | Commonwealth Fund — Iran; PMC7807408 | https://www.commonwealthfund.org/international-health-policy-center/countries/iran | 2026-07-16 | Via WebSearch; direct fetch 403 |
| 4 | ~95% population covered by public insurance (2017 est) after 2014 HTP | VERIFIED FACT | Moving Toward UHC: Four Decades of Iranian Health System | https://www.tandfonline.com/doi/full/10.2147/CEOR.S219802 | 2026-07-16 | Via WebSearch; also P4H Network |
| 5 | Cost-sharing ~10% inpatient / ~30% outpatient | VERIFIED FACT | Commonwealth Fund — Iran | https://www.commonwealthfund.org/international-health-policy-center/countries/iran | 2026-07-16 | Via WebSearch |
| 6 | OOP 39.1% of CHE (2022); public 49.3%, voluntary 8.7% | VERIFIED FACT | P4H Network — Iran (Islamic Republic of) | https://p4h.world/en/countries/iran-islamic-republic-of/ | 2026-07-16 | CONFLICT with #7 (43.15%, 2023) and historical 52.1% (2013) |
| 7 | OOP 43.15% of total health expenditure (2023) | VERIFIED FACT | Financial-protection / OOP literature (PMC) | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7606373/ | 2026-07-16 | Conflicts w/ #6 — different year/method |
| 8 | Current health exp ~5.3–5.35% GDP; ~US$238/capita (2022) | VERIFIED FACT | World Bank SH.XPD.CHEX (via TheGlobalEconomy) | https://data.worldbank.org/indicator/SH.XPD.CHEX.GD.ZS?locations=IR | 2026-07-16 | Direct fetch 403; via WebSearch |
| 9 | NCDs = ~75.3% of disease burden; leading cause of mortality | VERIFIED FACT | Trend & projection of NCD risk factors in Iran 2001–2030 (Sci Rep) | https://www.nature.com/articles/s41598-024-58629-z | 2026-07-16 | Via WebSearch; WHO-attributed |
| 10 | Premature (30–70) NCD death probability ~14.95% (2016) | VERIFIED FACT | WHO EMRO — Trends in premature mortality in Iran | https://www.emro.who.int/images/stories/emhj/documents/in_press/research19-000334.pdf | 2026-07-16 | Direct fetch 403; via WebSearch; other reporting cites ~17% |
| 11 | Diabetes 14.2% (CI 13.4–14.9); prediabetes 24.8%; N=18,119 (STEPS 2021) | VERIFIED FACT (observed) | Evaluation of the diabetes care cascade… STEPS 2021 (Sci Rep) | https://www.nature.com/articles/s41598-023-39433-7 | 2026-07-16 | Also PMC10439917; via WebSearch |
| 12 | Diabetes rose 10.85% (2016) → 14.15% (2021), adults ≥25 | VERIFIED FACT (observed) | The diabetes cascade of care through 14 years in Iran | https://link.springer.com/article/10.1007/s40200-023-01308-z | 2026-07-16 | Via WebSearch |
| 13 | Diabetes treatment coverage 65.0%; glycemic control 28.0% | VERIFIED FACT (observed) | Evaluation of the diabetes care cascade… (PMC) | https://pmc.ncbi.nlm.nih.gov/articles/PMC10439917/ | 2026-07-16 | Direct fetch 403; via WebSearch |
| 14 | Iran 3rd-highest diabetes headcount in MENA; MENA prevalence 17.6% | VERIFIED FACT (modeled) | IDF Diabetes Atlas — MENA region | https://diabetesatlas.org/data-by-location/region/middle-east-and-north-africa/ | 2026-07-16 | Iran-specific headcount NOT surfaced (see UNKNOWN) |
| 15 | Hypertension age-std rose to 28.8% (W)/24.2% (M) by 2016 | VERIFIED FACT (modeled pooled) | Levels & Trends of Hypertension in Iran 1990–2016 | https://pubmed.ncbi.nlm.nih.gov/34196191/ | 2026-07-16 | Via WebSearch; definition-dependent |
| 16 | Hypertension 22.3% (JNC7) / 36.5% (ACC/AHA), PERSIAN cohort | VERIFIED FACT (observed) | Hypertension ACC/AHA vs JNC7 in PERSIAN cohort (Sci Rep) | https://www.nature.com/articles/s41598-022-07896-9 | 2026-07-16 | CONFLICT-by-definition w/ #15, #17 |
| 17 | HTN in ≥60: 60.57% (M)/71.76% (W) by 2021 (STEPS) | VERIFIED FACT (observed) | Prehypertension & hypertension among older adults, STEPS 2016 & 2021 | https://link.springer.com/article/10.1007/s40520-026-03339-x | 2026-07-16 | Via WebSearch; elderly subgroup only |
| 18 | 2005 survey: ~25% HTN (25–64), awareness 34%/treatment 25% | VERIFIED FACT (observed, dated) | National Survey of Risk Factors for NCDs of Iran (Am J Hypertens) | https://academic.oup.com/ajh/article/21/6/620/169559 | 2026-07-16 | Older baseline |
| 19 | CVD leading cause of death (~50% of deaths) | VERIFIED FACT | Modeling the Burden of CVD in Iran 2005–2025 (PMC) | https://pmc.ncbi.nlm.nih.gov/articles/PMC5439040/ | 2026-07-16 | Via WebSearch |
| 20 | CVD age-std mortality ~255/100,000 (2021, GBD) | VERIFIED FACT (modeled) | National & Subnational Burden of CVD in Iran 1990–2021 (Global Heart) | https://globalheartjournal.com/articles/10.5334/gh.1429 | 2026-07-16 | Also PMC12083073; direct fetch 403 |
| 21 | CVD risk-factor burden: high SBP, high BMI leading | VERIFIED FACT (modeled) | Temporal trends in CVD risk factors burden in Iran 1990–2021 (Sci Rep) | https://www.nature.com/articles/s41598-025-97481-7 | 2026-07-16 | Via WebSearch |
| 22 | Overweight+obesity 63.02%; obesity 24.96% (STEPS 2021, ≥18) | VERIFIED FACT (observed) | BMI & obesity patterns, Iran STEPS 2021 (Frontiers Endocrinol) | https://www.frontiersin.org/journals/endocrinology/articles/10.3389/fendo.2022.1043894/full | 2026-07-16 | Also PMC9798439; direct fetch 403 |
| 23 | CKD prevalence ~15.1% (general population, meta-analysis) | VERIFIED FACT (modeled) | Prevalence of CKD in Iranian General Population: Meta-analysis | https://pubmed.ncbi.nlm.nih.gov/29974630/ | 2026-07-16 | Studies to 2017 |
| 24 | CKD age-std prevalence ~19.6% by 2019; 8th leading death cause (2017) | VERIFIED FACT (modeled GBD) | National trend of CKD burden in Iran 1990–2019 (PMC) | https://pmc.ncbi.nlm.nih.gov/articles/PMC10638225/ | 2026-07-16 | Direct fetch 403; via WebSearch |
| 25 | Internet users 73.2M / 79.6% penetration; mobile 152M/166%; social 48.0M (Jan 2025) | VERIFIED FACT (observed) | DataReportal — Digital 2025: Iran | https://datareportal.com/reports/digital-2025-iran | 2026-07-16 | Direct fetch 403; via WebSearch. CONFLICT w/ Statista 91.16% forecast |
| 26 | ~70M smartphone users (modeled forecast) | VERIFIED FACT (modeled) | Statista Market Forecast — Smartphones, Iran | https://www.statista.com/outlook/cmo/consumer-electronics/telephony/smartphones/iran | 2026-07-16 | Modeled estimate, not observed count |
| 27 | COVID-19 drove remote NCD service provision | VERIFIED FACT | WHO EMRO — Remote health services during COVID-19, Iran | https://www.emro.who.int/noncommunicable-diseases/highlights/islamic-republic-of-iran-remote-health-services-provision-during-the-covid-19-pandemic.html | 2026-07-16 | Direct fetch 403; via WebSearch |
| 28 | Platform landscape (Paziresh24, DrSaina, Sbm24, Snapp, Mask, hospital virtual clinics) | VERIFIED FACT | Challenges & solutions for implementing telemedicine in Iran (BMC HSR) | https://link.springer.com/article/10.1186/s12913-023-10488-6 | 2026-07-16 | Via WebSearch |
| 29 | Paziresh24 founded 2015, Yazd; booking + consultation | VERIFIED FACT (secondary) | Tracxn / medicalstartups.org company profiles | https://tracxn.com/d/companies/paziresh24/__ttofuqL6G6_zy2K1Eev1vedM3o4VuMoSEmndWiS4GUE | 2026-07-16 | Aggregator (secondary tier); user/funding claims unverified |
| 30 | SEPAS national EHR since 2007; ISO 13606; MoHME-run nodes | VERIFIED FACT | Evaluation of SEPAS National EHR (Acta Inform Med / PMC) | https://pmc.ncbi.nlm.nih.gov/articles/PMC4720822/ | 2026-07-16 | Also ITU WSIS record; via WebSearch |
| 31 | No dedicated telemedicine regulation; MoHME criticized as policymaker | VERIFIED FACT | Challenges & solutions for implementing telemedicine in Iran (BMC HSR) | https://link.springer.com/article/10.1186/s12913-023-10488-6 | 2026-07-16 | Via WebSearch |
| 32 | Documented ethical/governance gaps in Iran digital health | VERIFIED FACT | Bridging ethical & governance gaps in digital health (BMC HSR, 2026) | https://link.springer.com/article/10.1186/s12913-026-14439-9 | 2026-07-16 | Via WebSearch |
| 33 | WHO EMRO argues necessity of telemedicine systems in Iran | VERIFIED FACT | WHO EMRO / EMHJ 27(2) 2021 — Necessity of telemedicine in Iran | https://www.emro.who.int/emhj-volume-27-2021/volume-27-issue-2/the-necessity-of-implementing-telemedicine-systems-in-the-islamic-republic-of-iran.html | 2026-07-16 | Direct fetch 403; via WebSearch |

---

## 7. UNKNOWN LIST (gaps — not estimated)

1. **[UNKNOWN]** IDF Diabetes Atlas **Iran-specific figures**: total adults (20–79) with diabetes, national prevalence %, undiagnosed count, diabetes-related deaths, and diabetes-related health expenditure (USD/ID). Only the MENA regional aggregate (17.6%, and Iran ranked 3rd by headcount) was surfaced. Direct diabetesatlas.org country page fetch was blocked.
2. **[UNKNOWN]** Iranian telemedicine/digital-health **market size (USD)**, consultation volumes, and verified **active-user counts** for Paziresh24 or peers. Aggregator "$5M funding" claim is unverified.
3. **[UNKNOWN]** A named Iranian **health-data-protection / patient-privacy statute** (title, year, enforcement authority) — governance is described as gap-ridden but no specific law was identified in accessed sources.
4. **[UNKNOWN]** Current (2024–2025) exact **SSO/Tamin and IHIO enrollee counts** (the ~27M/36% SSO figure derives from ~2018-vintage sourcing).
5. **[UNKNOWN]** Insurer **reimbursement status for telemedicine consultations** (whether SSO/IHIO reimburse remote visits, and at what tariff).
6. **[UNKNOWN]** Iran-specific **smartphone penetration as % of population** (observed) — only a modeled Statista user-count forecast (~70M) and total mobile connections (152M, multi-SIM inflated) were available.
7. **[UNKNOWN]** Full-text confirmation of every extracted figure — all numbers here were obtained via WebSearch extraction because direct WebFetch/curl were blocked (403) this session; load-bearing figures warrant a follow-up full-text verification pass when direct fetching is available.

---

*End of dossier. All figures carry their source; observed survey/connection data are separated from modeled estimates (IDF Atlas, GBD age-standardized rates, Statista forecasts). Prepared 2026-07-16.*
