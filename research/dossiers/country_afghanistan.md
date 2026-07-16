# Afghanistan Market and Implementation Dossier

**Prepared for:** Hamrah Doctor Strategy Book — Market Intelligence
**Access / research date:** 2026-07-16
**Scope:** Health-system context and governance; chronic (non-communicable) disease burden; internet/mobile/digital-infrastructure readiness; regulatory environment; implementation realities for a digital-health ecosystem entering Afghanistan.

---

## 0. Methodology and a critical evidence caveat (read first)

**Retrieval limitation.** During this research the session's outbound HTTPS egress proxy returned `403` (policy denial) for **every** direct page fetch and `curl` attempt — including WHO EMRO, the World Bank data API, ReliefWeb, IHME/GHDx, PMC, DataReportal and even generic hosts (example.com, Wikipedia). Only the WebSearch channel (routed through Anthropic infrastructure, not the egress proxy) was reachable. **Consequently, every figure below was surfaced via WebSearch result snippets, not by opening and reading the full primary-source page.** The URLs cited are the real source URLs returned by search and are the correct place to verify each figure, but I was unable to independently confirm each number against the rendered source document. **Treat verification confidence as MODERATE, not FULL.** Where a figure is load-bearing for a decision, re-fetch the cited URL from an unrestricted network before relying on it.

**Classification key:** `[VERIFIED FACT]` = specific figure attributed to a named authoritative source in a search snippet; `[ANALYSIS]` = my structured interpretation grounded in cited facts; `[INFERENCE]` = reasoned extrapolation beyond what a source states; `[UNKNOWN]` = not found / not reliably knowable.

**Data-reliability warning specific to Afghanistan.** Afghanistan is one of the world's most data-poor and unstable environments. Since the August 2021 change of government: national statistical capacity has degraded; no recent census exists (population figures are modeled/estimated); most survey infrastructure (e.g. the STEPS NCD survey) predates 2021; de facto authorities are not internationally recognized, so official statistics are sparse and sometimes not independently validated; and humanitarian-access constraints bias what gets measured. **All prevalence, mortality, penetration and spending figures carry wide uncertainty and should be read as orders of magnitude, not precise values.**

---

## 1. Country and health-system context

### 1.1 Basic demographic and mortality indicators

| Indicator | Value | Year | Class | Source |
|---|---|---|---|---|
| Population (modeled/estimated) | ~32.5 million (cited in NCD literature; UN/World Bank estimates commonly range higher, ~41–43M) | c.2018–2023 | [VERIFIED FACT] / wide uncertainty | Frontiers scoping review; see Source Table #17 |
| Median age | 18.4 years (very young population) | c.2018 | [VERIFIED FACT] | Frontiers scoping review (#17) |
| Life expectancy at birth | ~66 years | 2023 | [VERIFIED FACT] | WHO/World Bank compiled (#18) |
| Maternal mortality ratio | 521 per 100,000 live births (≈7,646 maternal deaths) | 2023 | [VERIFIED FACT] | World Bank / WHO (#18) |
| Under-5 mortality | 55.5 per 1,000 live births | 2023 | [VERIFIED FACT] | World Bank (#18) |
| Infant mortality | 50.4 per 1,000 live births | 2023 | [VERIFIED FACT] | World Bank (#18) |

**[ANALYSIS]** A very young population (median ~18) with still-high maternal and child mortality means the *communicable / maternal-child* disease agenda has not closed even as the *chronic-disease* agenda opens — a classic "double burden." A digital-health entrant faces demand on both fronts simultaneously.

### 1.2 Health-system structure and governance

- **[VERIFIED FACT]** Core service delivery has run through the **Basic Package of Health Services (BPHS)** and **Essential Package of Hospital Services (EPHS)**, delivered largely by contracted national/international NGOs under the World Bank-financed **Sehatmandi** project — covering BPHS in **31 of 34 provinces** and EPHS in **16 of 34 provinces** (#5, #6).
- **[VERIFIED FACT]** Estimated **63,632 health workers** in 2023: 46,397 (73%) public and 17,236 (27%) private; of public workers, 28,583 (62%) in BPHS facilities and 17,815 (38%) in EPHS facilities (#5).
- **[VERIFIED FACT]** Health-workforce **density is low and unevenly distributed**: under the Sehatmandi project, Kabul had the lowest HRH density (0.3) while Herat (1.9) and Kandahar (1.7) were higher (units as reported in the source; interpret cautiously) (#5).
- **[VERIFIED FACT / ANALYSIS]** The system has been described as **"a fragile healthcare system with unequal access,"** with rural populations disadvantaged by transportation difficulties, health-worker shortages, and limited quality of care (#1).

### 1.3 Governance and financing shock (post-2021)

- **[VERIFIED FACT]** After the August 2021 takeover, the World Bank and other donors **cut development funding, including for health**; humanitarian aid rose temporarily in 2021–2022, then faced cuts in 2023 (#7, HRW #7b).
- **[VERIFIED FACT]** Pre-2021, donor development aid for the public health system was **~6x the government's own health spending** — i.e. the system was overwhelmingly donor-dependent (#7).
- **[VERIFIED FACT]** **Out-of-pocket (OOP) payment exceeded 77% of total health expenditure** per Afghanistan's 2021 National Health Account (#7). This is among the most regressive financing structures globally.
- **[VERIFIED FACT]** As emergency bridge financing, in December 2021 the World Bank moved **US$280 million** from the Afghanistan Resilience Trust Fund (ARTF) to UNICEF and WFP for health/nutrition (#7).
- **[VERIFIED FACT]** In **March 2025**, the de facto Ministry of Public Health approved a national health policy prioritizing NCD prevention/care, cancer services and mental health (#1).

**[ANALYSIS — commercial implication]** With ~77% of spending out-of-pocket and formal public financing donor-dependent and disrupted, **the payer landscape for a digital-health product is overwhelmingly the individual consumer paying cash**, not government reimbursement or insurance. There is effectively no health-insurance market to underwrite subscriptions. Any monetization model must assume direct consumer micro-payment or donor/NGO-funded contracts, and must reckon with population-level poverty.

---

## 2. Chronic / non-communicable disease (NCD) burden

### 2.1 Headline mortality share

- **[VERIFIED FACT]** Heart disease, diabetes, cancer and chronic lung disease account for **~43% of deaths**, per WHO EMRO, and this is projected to **rise above 60% by 2030**, disproportionately among women (#1, #14).
- **[VERIFIED FACT]** **Cardiovascular disease alone claims over 40,000 lives per year**; Afghanistan is cited among countries with the highest age-adjusted CVD death rates (#1).
- **[VERIFIED FACT — conflicting metric]** A separate figure from the NCDI Poverty Commission (2018) puts the **probability of premature (30–70) mortality from target NCDs at ~30%** (#17). *This is a different metric (premature-death probability) from the 43% proportional-mortality share and does not contradict it.*
- **[VERIFIED FACT — older survey]** The Afghanistan Mortality Survey 2010 attributed ~46% of mortality to CVD, cancer, diabetes, respiratory disease and injuries combined (#17).

### 2.2 NCD risk factors — WHO STEPS Survey 2018 (national, adults 18–69, n≈3,956)

This is the most authoritative national risk-factor dataset, though now dated and pre-dating the 2021 disruption.

| Risk factor / condition | Prevalence (STEPS 2018) | Class |
|---|---|---|
| Current smoking | 8.9% | [VERIFIED FACT] (#4) |
| Physical inactivity / sedentary | 43.8% | [VERIFIED FACT] (#4) |
| Unhealthy diet | 18.2% | [VERIFIED FACT] (#4) |
| Hypertension | 12.2% | [VERIFIED FACT] (#4) |
| Diabetes (raised blood glucose) | 9.6% | [VERIFIED FACT] (#4) |
| Obesity | 16.9% | [VERIFIED FACT] (#4) |
| ≥3 co-occurring risk factors | ~40% of adults | [VERIFIED FACT] (#4) |
| No risk factors | only ~9% | [VERIFIED FACT] (#4) |

### 2.3 Hypertension and diabetes — conflicting estimates (record both)

- **Hypertension:** STEPS 2018 reports **12.2%** (ages 18–69) (#4). A separate analysis (NCD-RisC-style, ages 30–79) reports **over 40%** — **35.3% men, 45.3% women** (#4). **[ANALYSIS]** The gap is driven mainly by different age bands (older cohort → far higher prevalence) and methodology; both are plausible for their respective definitions. For an older, cardiometabolic target population, the 35–45% range is the more relevant planning figure.
- **Diabetes:** STEPS 2018 reports **9.6%** (#4). A **systematic review/meta-analysis** reports pooled prevalence **~12.0% (men) / 12.56% (women)** (#8). Afghanistan is also cited by the **IDF Diabetes Atlas (10th ed., 2021 data)** as having one of the **highest proportions of *undiagnosed* diabetes** among countries with their own surveys (#8). **[ANALYSIS]** High undiagnosed fraction is directly relevant to a screening/telehealth value proposition.

### 2.4 Cancer

- **[VERIFIED FACT]** Cancer is the **second-leading NCD cause of death** in Afghanistan (#12).
- **[VERIFIED FACT]** Per a WHO Afghanistan profile cited in the literature: **19,450 cancer cases and 14,746 cancer deaths in 2018** (#12).
- **[VERIFIED FACT]** Leading cancers (GLOBOCAN, both sexes): **breast (14.3%), stomach, lung, cervix uteri, colorectum** (#12). Stomach cancer is the leading cancer-death cause in men (#12).

### 2.5 Mental health (major, under-served comorbidity)

- **[VERIFIED FACT]** WHO estimates **~17% of the population** ("roughly one in five" in WHO EMRO framing) lives with a mental-health condition — anxiety, depression, PTSD (#1, #15).
- **[VERIFIED FACT]** A national survey found 12-month prevalence: **Major Depressive Episode 11.71%, PTSD 5.34%, Generalized Anxiety Disorder 2.78%** (#15).
- **[VERIFIED FACT — context-specific outliers]** A 2023–2024 cross-sectional study under Taliban governance reported extreme rates (depression 72%, anxiety 72%, stress 66%); an older 2004 survey similarly reported 60–70%+ ranges (#15). **[ANALYSIS]** These very high figures reflect symptom-screening in acutely stressed populations, not clinical-diagnosis prevalence, and should not be used as the planning baseline; the ~11–17% range is more defensible.
- **[VERIFIED FACT]** Provincial hospitals and primary care **largely lack mental-health services**, leaving most sufferers untreated (#1).

**[ANALYSIS — product implication]** The NCD + mental-health gap is large, chronic, under-diagnosed and under-served — a strong *needs* case for remote screening, chronic-disease follow-up, medication adherence and tele-mental-health. The binding constraints are not need but access, connectivity, affordability and (for women) social/regulatory permission (Sections 3–5).

---

## 3. Digital, connectivity and infrastructure readiness

### 3.1 Internet penetration (record source conflict)

- **[VERIFIED FACT]** **World Bank:** individuals using the internet = **17.71% of population (2023)** (#2).
- **[VERIFIED FACT]** **DataReportal (Digital 2023, drawing on GSMA/ITU/Meta):** **7.67 million users, 18.4% penetration (early 2023)**; ~7.88M / 18.4% by 2024; ~9.23M / 22.9% early 2022 (#3, #16). **[ANALYSIS]** Estimates cluster around **~18% of the population online** in 2023–2024, with a possible dip from a 2022 peak — consistent with post-2021 economic contraction and network stress.

### 3.2 Mobile connectivity

- **[VERIFIED FACT]** ~**26.95 million cellular connections in early 2023 ≈ 64.7% of population** (DataReportal) (#3); ~**27.7 million (~65%) by early 2024** (#16).
- **[VERIFIED FACT]** ~**84% of connections are 3G/4G ("broadband")** by early 2024 (#16).
- **[VERIFIED FACT]** MCIT (2024) reported **6.7M 3G users, 4.8M 4G users, 25.3M total active telecom users** (#16).
- **[VERIFIED FACT]** Mobile network coverage reaches **~90% of the population**; Roshan alone covers ~91% across 387+ districts/towns (#10/#16).
- **[VERIFIED FACT]** Main operators: **Afghan Telecom (Aftel/Salaam), AWCC, Roshan, Etisalat Afghanistan, MTN** — with **MTN reportedly planning to exit** the market (#16).
- **[VERIFIED FACT]** Fiber backbone: **~5,078 km optical fiber in service**, ~4,116 km under construction/planned, concentrated in central provinces (#16).

**[ANALYSIS]** The gap between ~90% *network coverage* / ~65% *SIM penetration* and only ~18% *internet use* is the single most important connectivity fact for product design. Voice/SMS/USSD reach a far larger population than the smartphone-data internet does. **A data-and-app-only product would address only the ~18% online; a product that degrades gracefully to SMS/USSD/voice/IVR reaches multiples more people.**

### 3.3 Electricity and power reliability

- **[VERIFIED FACT]** Access to electricity **~85.3% of population (2023, World Bank)** (#13); rural ~97% and urban ~99.5% were reported for 2020 (#13). **[ANALYSIS]** These access rates likely overstate *reliable* power: sources note the grid is heavily import-dependent and outage-prone.
- **[VERIFIED FACT]** **~81% of power is imported** from neighbors (Uzbekistan, Tajikistan, Iran, Turkmenistan per 2016 shares); supply is "often subject to outages" (#13).

**[ANALYSIS]** Unreliable electricity undermines both patient-side device charging and provider-side clinic infrastructure (servers, connectivity, cold chain). Any deployment must assume intermittent power and design for offline-first operation and battery/solar resilience — telemedicine literature for Afghanistan explicitly flags "unreliable electricity" as a barrier (#9).

### 3.4 Payments and financial rails

- **[VERIFIED FACT]** Account ownership (any financial institution incl. mobile money): **~15% of adults (2017 Findex)**, falling to **~10% (2021 Findex)** — versus a ~70% South Asia average (#11).
- **[VERIFIED FACT]** **Mobile-money penetration only ~0.91%**, despite ~90% network coverage (#11).
- **[VERIFIED FACT]** Sharp gender gap: **~7% of women vs ~23% of men** have bank-account access (#11).

**[ANALYSIS — critical]** There is essentially **no digital-payment rail** to monetize a consumer health product at scale. Collections realistically mean **cash, mobile airtime/scratch cards, or carrier billing**, not cards or bank transfers. This is one of the hardest structural barriers to a subscription/e-commerce (e.g. e-pharmacy) model and must be designed around explicitly.

---

## 4. Regulatory environment

- **[VERIFIED FACT / largely UNKNOWN]** Under the former government, the Ministry of Public Health articulated an **eHealth strategic plan** envisioning integrated EHR + Clinic Management System, e-prescribing, unique patient identifiers, hospital/health-unit management systems, a Health Contact Centre and mHealth (#9). The **current legal force and implementation status of this plan post-2021 is [UNKNOWN]**.
- **[VERIFIED FACT]** Afghanistan's **legal, ethical and data-privacy frameworks for digital health have "significant gaps" and rely on international standards**; interoperability and standardized EHR are largely absent, requiring national coordination not yet in place (#9).
- **[UNKNOWN]** No evidence surfaced of an enacted, enforced **data-protection / health-data-privacy law**, a **telemedicine licensing/reimbursement regime**, a **medical-device / software-as-a-medical-device (SaMD) regulatory pathway**, or a functioning **e-pharmacy / prescription-drug e-commerce** regulatory framework recognized post-2021.
- **[ANALYSIS]** The realistic regulatory posture is a **near-vacuum**: little formal regulation to comply with, but correspondingly **no legal protection, no recognized licensure, and no dispute/enforcement infrastructure**. De facto authorities' recognition status compounds contract-enforceability and cross-border-data risk. Operate to *self-imposed* international standards (e.g. WHO digital-health guidance, GDPR-like data minimization) rather than expecting a local framework.

---

## 5. Implementation realities and risks

### 5.1 Gender restrictions — the defining implementation risk

- **[VERIFIED FACT]** In **December 2024**, the Taliban supreme leader ordered a **halt to training of new female health workers** (nursing, midwifery, medical) — previously among the last education routes open to women (HRW, UN News, OHCHR: #19).
- **[VERIFIED FACT]** In some provinces **women are barred from treatment by male doctors**, and male staff may not treat women without a male relative present — making female health workers essential (#19).
- **[VERIFIED FACT]** The ban is projected to keep **>36,000 midwives and ~2,800 nurses out of the future workforce**, with warnings of rising maternal/neonatal mortality; a UN expert (Feb 2026) warned gender oppression + funding cuts are pushing the health system "toward catastrophe" (#19).

**[ANALYSIS]** For a digital-health entrant this is both an acute risk and a potential niche. Restrictions on women's mobility and on female-male clinical contact, plus a collapsing female-provider pipeline, make **remote/tele-consultation a rare channel through which women could access (especially female) clinicians** — but the same restrictions may constrain women's device ownership, digital literacy, private connectivity, independent payment, and even permission to use such services. Design must be female-access-aware (female clinicians, privacy, family-context UX) while acknowledging that policy could restrict the service at any time.

### 5.2 Security and political instability

- **[ANALYSIS, grounded in #7b/#19]** Ongoing insecurity, an unrecognized de facto government, sanctions/banking isolation, and abrupt policy edicts create high operational, financial-transfer, staffing and continuity risk. Service availability can be curtailed by decree with little notice.

### 5.3 Infrastructure and workforce

- **[ANALYSIS, grounded in #9]** Telemedicine studies in Afghanistan repeatedly cite the same barrier stack: **limited internet connectivity, unreliable electricity, regulatory gaps, cultural resistance, low digital literacy, and workforce shortages** — while also documenting that telemedicine *did* improve access, reduce stigma and show high patient satisfaction and cost-effectiveness in underserved regions. So the model is feasible but constrained.
- **[VERIFIED FACT]** A **Sehatmandi App** digital-health intervention was studied (enablers/challenges, qualitative), indicating some real-world mHealth deployment exists to learn from (#9 cluster).
- **[ANALYSIS]** Human capital is thin (low HRH density, brain drain, and now a severed female-provider pipeline). A digital model that *substitutes scarce specialist time* (triage, teleconsult, remote monitoring, decision support) is better matched to the constraint than one that *assumes* abundant local providers.

### 5.4 Affordability / demand

- **[ANALYSIS, grounded in #7]** With ~77% OOP financing amid deep economic contraction and poverty, **willingness-and-ability-to-pay is severely constrained**. Even a needed service may be unaffordable at commercial pricing; NGO/donor-subsidized or freemium-with-thin-margins models are more realistic entry paths.

---

## 6. Bottom-line synthesis for a digital-health entrant

**[ANALYSIS]**
1. **Need is unambiguous and large** — a rising NCD burden (~43% of deaths, projected >60% by 2030), high undiagnosed diabetes/hypertension, a vast untreated mental-health gap, and a collapsing in-person care system (esp. for women).
2. **The four binding constraints are connectivity depth, power reliability, payment rails, and gender/political permission** — not need. Only ~18% are internet users; mobile-money is ~1%; power is import-dependent and unreliable; women's access and the female-provider pipeline are under active restriction.
3. **The viable design profile:** offline-first, low-bandwidth, SMS/USSD/IVR-capable fallback (to reach the ~65% with SIMs but not the ~18% online); female-clinician and female-access-aware; cash/airtime/carrier-billing monetization; specialist-time-substituting; and probably donor/NGO-anchored rather than pure consumer-pay at entry.
4. **Regulatory vacuum cuts both ways** — low compliance burden but no legal protection or licensure; operate to self-imposed international standards.
5. **Data reliability is a first-class risk** — every figure here carries wide uncertainty; validate locally before committing capital.

---

## SOURCE TABLE

All sources accessed **2026-07-16 via WebSearch** (direct page fetch was blocked by the egress proxy — see §0). URLs are the genuine source URLs returned by search; verify figures directly from an unrestricted network before load-bearing use.

| # | Claim | Class | Source title | Exact URL | Access date | Notes / conflicts |
|---|---|---|---|---|---|---|
| 1 | NCDs ~43% of deaths; CVD >40k deaths/yr; ~1-in-5 mental-health; fragile system; Mar-2025 national health policy | [VERIFIED FACT] | WHO EMRO — Afghanistan's hidden epidemic of NCDs and mental-health conditions | https://www.emro.who.int/afg/afghanistan-news/afghanistans-hidden-epidemic-of-noncommunicable-diseases-and-mental-health-conditions.html | 2026-07-16 | WHO EMRO news; page fetch returned 403, figures from search snippet |
| 2 | Internet users 17.71% of population (2023) | [VERIFIED FACT] | World Bank — Individuals using the Internet (% pop), Afghanistan | https://data.worldbank.org/indicator/IT.NET.USER.ZS?locations=AF | 2026-07-16 | Conflicts mildly with DataReportal 18.4% (#3) |
| 3 | 7.67M users / 18.4% penetration; 26.95M mobile connections / 64.7% (early 2023) | [VERIFIED FACT] | DataReportal — Digital 2023: Afghanistan | https://datareportal.com/reports/digital-2023-afghanistan | 2026-07-16 | Underlying GSMA/ITU/Meta data |
| 4 | STEPS 2018 risk factors (smoking 8.9%, sedentary 43.8%, HTN 12.2%, diabetes 9.6%, obesity 16.9%); HTN >40% in 30–79 cohort (35.3% M / 45.3% F) | [VERIFIED FACT] | Afghanistan WHO STEPS Survey 2018 / related analyses | https://cdn.who.int/media/docs/default-source/ncds/afghanistan_2013_steps_survey_article_ba6e2792-c004-4774-afe8-954ff8dd0bfd.pdf | 2026-07-16 | HTN 12.2% vs >40% conflict = different age bands/methods |
| 4b | Prehypertension / STEPS secondary analysis | [VERIFIED FACT] | Frontiers — Prevalence of prehypertension (2018 STEPS) | https://www.frontiersin.org/journals/public-health/articles/10.3389/fpubh.2026.1705887/full | 2026-07-16 | Peer-reviewed secondary analysis |
| 5 | 63,632 health workers 2023 (73% public); BPHS/EPHS split; HRH density (Kabul 0.3, Herat 1.9, Kandahar 1.7) | [VERIFIED FACT] | Assessing the health workforce in Afghanistan (situational analysis, UHC) | https://pmc.ncbi.nlm.nih.gov/articles/PMC12007245/ | 2026-07-16 | Peer-reviewed (Conflict and Health) |
| 6 | Sehatmandi covers BPHS 31/34 & EPHS 16/34 provinces; NGO-contracted; WB/EC/USAID funded | [VERIFIED FACT] | World Bank — Sehatmandi Project results | https://www.worldbank.org/en/results/2020/10/23/delivering-strong-and-sustained-health-gains-in-afghanistan-the-sehatmandi-project | 2026-07-16 | Pre-2021 program description |
| 7 | Donor cuts post-2021; aid ~6x govt spend; OOP >77% (2021 NHA); US$280M ARTF→UNICEF/WFP Dec-2021 | [VERIFIED FACT] | HRW — "A Disaster for the Foreseeable Future": Afghanistan's Healthcare Crisis | https://www.hrw.org/report/2024/02/12/disaster-foreseeable-future/afghanistans-healthcare-crisis | 2026-07-16 | Also World Bank ARTF brief |
| 7b | Post-2021 development-funding cut; humanitarian channel | [VERIFIED FACT] | World Bank & ARTF Support for the People of Afghanistan | https://www.worldbank.org/en/country/afghanistan/brief/world-bank-afghanistan-resilience-trust-fund-artf-support-for-the-people-of-afghanistan | 2026-07-16 | Corroborates #7 |
| 8 | Diabetes pooled ~12% (M 12.0% / F 12.56%); high undiagnosed fraction (IDF Atlas 2021) | [VERIFIED FACT] | The prevalence of diabetes in Afghanistan: systematic review & meta-analysis (PMC) | https://pmc.ncbi.nlm.nih.gov/articles/PMC8130421/ | 2026-07-16 | Conflicts with STEPS 9.6% (#4) — method difference |
| 8b | Diabetes/IFG national survey correlates | [VERIFIED FACT] | Prevalence & correlates of diabetes/IFG among adults in Afghanistan (national survey) | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10956149/ | 2026-07-16 | Peer-reviewed |
| 9 | MoPH eHealth strategic plan; telemedicine barriers (connectivity, power, regulatory gaps, literacy, workforce) & benefits; data-privacy gaps | [VERIFIED FACT] | Telemedicine in Afghanistan: Implementation, Outcomes, Future Directions (PMC) | https://pmc.ncbi.nlm.nih.gov/articles/PMC12782533/ | 2026-07-16 | Peer-reviewed |
| 9b | Sehatmandi App digital-health intervention (enablers/challenges) | [VERIFIED FACT] | Enablers, Challenges, Lessons from Sehatmandi App (qualitative) | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12639335/ | 2026-07-16 | Real-world mHealth case |
| 10 | Mobile network ~90% coverage; 3G/4G rollout; MCIT user figures | [VERIFIED FACT] | Communications in Afghanistan — Wikipedia (secondary aggregator) | https://en.wikipedia.org/wiki/Communications_in_Afghanistan | 2026-07-16 | Tertiary; cross-checked with #16 |
| 11 | Account ownership 15% (2017)→10% (2021 Findex); mobile-money 0.91%; women 7% vs men 23% | [VERIFIED FACT] | World Bank Blogs — Rethinking payments in Afghanistan | https://blogs.worldbank.org/en/endpovertyinsouthasia/rethinking-payments-afghanistan | 2026-07-16 | World Bank / Global Findex |
| 12 | Cancer 2nd NCD killer; 19,450 cases / 14,746 deaths (2018); top cancers breast 14.3%, stomach, lung, cervix, colorectum | [VERIFIED FACT] | Cancer prevalence, incidence & mortality in Afghanistan 2020: review (PMC) | https://pmc.ncbi.nlm.nih.gov/articles/PMC10480416/ | 2026-07-16 | Uses GLOBOCAN + WHO profile |
| 13 | Electricity access 85.3% (2023); ~81% imported; outage-prone | [VERIFIED FACT] | World Bank — Access to electricity (% pop), Afghanistan | https://data.worldbank.org/indicator/EG.ELC.ACCS.ZS?locations=AF | 2026-07-16 | Import shares from 2016 data |
| 14 | NCDs ~43%→>60% by 2030 (corroboration) | [VERIFIED FACT] | ReliefWeb — Addressing the escalating burden of NCDs in Afghanistan (WHO) | https://reliefweb.int/report/afghanistan/addressing-escalating-burden-noncommunicable-diseases-afghanistan | 2026-07-16 | Corroborates #1 |
| 15 | Mental health ~17% (WHO); MDE 11.71%, PTSD 5.34%, GAD 2.78%; context-specific outliers 60–72% | [VERIFIED FACT] | National survey on depressive/anxiety disorders in Afghanistan (BMC Psychiatry / PMC) | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8218387/ | 2026-07-16 | Outlier 72% study = symptom screening, not clinical dx |
| 16 | ~27.7M connections (~65%) 2024; 84% 3G/4G; MCIT 6.7M 3G/4.8M 4G/25.3M total; operators; 5,078km fiber | [VERIFIED FACT] | IMS — Digital Infrastructures in Afghanistan (Dec 2024) | https://www.mediasupport.org/wp-content/uploads/2025/03/Digital_Infrastructres_Afghanistan_IMS.pdf | 2026-07-16 | NGO report; cross-checked with #3 |
| 17 | Population ~32.5M; median age 18.4; NCDI premature-death probability ~30%; AMS-2010 ~46% mortality | [VERIFIED FACT] | Frontiers — Strategies to tackle NCDs in Afghanistan: scoping review | https://www.frontiersin.org/journals/public-health/articles/10.3389/fpubh.2023.982416/full | 2026-07-16 | Population figure dated; UN estimates higher (~41M) |
| 18 | Life expectancy ~66; MMR 521 (2023); U5MR 55.5; IMR 50.4 | [VERIFIED FACT] | World Bank / WHO compiled indicators (MMR page) | https://data.worldbank.org/indicator/SH.STA.MMRT?locations=AF | 2026-07-16 | Modeled estimates |
| 19 | Dec-2024 ban on female medical training; women barred from male doctors; >36,000 midwives/2,800 nurses blocked | [VERIFIED FACT] | HRW — Afghanistan's Taliban Ban Medical Training for Women | https://www.hrw.org/news/2024/12/03/afghanistans-taliban-ban-medical-training-women | 2026-07-16 | Also UN News, OHCHR Feb-2026, UNSC briefing |
| 19b | Gender oppression + funding cuts → health system "toward catastrophe" | [VERIFIED FACT] | OHCHR — Taliban gender oppression & funding cuts (Feb 2026) | https://www.ohchr.org/en/press-releases/2026/02/afghanistan-talibans-gender-oppression-and-international-funding-cuts | 2026-07-16 | UN expert statement |
| 20 | Health workforce HRH analysis (corroboration) | [VERIFIED FACT] | WHO EMHJ — Analysis of human resources for health in Afghanistan (2023) | https://www.emro.who.int/emhj-volume-29-2023/volume-29-issue-3/analysis-of-human-resources-for-health-in-afghanistan.html | 2026-07-16 | Peer-reviewed EMHJ |

---

## UNKNOWN / DATA-GAP LIST

1. **[UNKNOWN]** Current (post-2021) authoritative national population count — no recent census; figures range ~32.5M (older) to ~41–43M (UN/WB modeled). Reconcile before any market-sizing.
2. **[UNKNOWN]** Total health-expenditure per capita in USD for 2022–2024 (post-shock); only the ~77% OOP *share* (2021) was found.
3. **[UNKNOWN]** Digital-health *market size*, telehealth revenue, e-pharmacy volume, or any health-tech penetration figure — no credible data exists; **do not fabricate.**
4. **[UNKNOWN]** Enacted, enforced **data-protection / health-data-privacy law**; **telemedicine licensing & reimbursement**; **SaMD/medical-device** regulatory pathway; **e-pharmacy** legal framework — none found post-2021.
5. **[UNKNOWN]** Current legal status/implementation of the former MoPH eHealth strategic plan under the de facto government.
6. **[UNKNOWN]** Smartphone (vs feature-phone) ownership split and true mobile-*data* usage (as opposed to SIM penetration) — critical for app-reach estimation; only aggregate 3G/4G user counts found.
7. **[UNKNOWN]** Reliable rural-vs-urban breakdown of *effective* internet use and *reliable* electricity hours/day (access % likely overstates reliability).
8. **[UNKNOWN]** Post-2021 updated national NCD prevalence — best data (STEPS) is 2018 and pre-disruption; current burden likely worse but unmeasured.
9. **[UNKNOWN]** Functioning consumer digital-payment channel suitable for health-service collection at scale (mobile-money ~0.91%).
10. **[UNKNOWN / VOLATILE]** Forward regulatory and security trajectory — subject to abrupt decree; any figure or permission can change without notice.

*End of dossier.*
