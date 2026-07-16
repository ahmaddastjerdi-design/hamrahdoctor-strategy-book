# Uzbekistan Readiness Dossier — Digital-Health Ecosystem

**Prepared for:** Hamrah Doctor Strategy Book — Market Intelligence
**Access / research date:** 2026-07-16
**Analyst note on method & evidence integrity (READ FIRST):**

> In this session the `WebFetch` tool and raw `curl` were **blocked by the egress
> policy for every host** (HTTP 403 on all CONNECT tunnels, including WHO, World
> Bank, PMC, DataReportal and Wikipedia). Only the `WebSearch` tool was
> operational. **I therefore could not open and read any primary PDF/HTML source
> full-text.** Every figure below was extracted from **WebSearch result snippets**
> that surfaced the named primary source. The URLs in the Source Table are the
> real URLs returned by search, but they were **not** individually fetched and
> verified line-by-line. Consequently:
> - Figures are classed **[VERIFIED FACT — via search snippet]** where the snippet
>   explicitly attributes a specific number to an authoritative source (WHO, World
>   Bank, ITU, IDF, national statistics).
> - Where only secondary/aggregator sites carried the number, it is **[INFERENCE]**
>   or flagged as needing primary confirmation.
> - **No figures were invented.** Where search did not yield a sourced number, the
>   item is listed as **[UNKNOWN]**.
> - A follow-up pass with working WebFetch is recommended to promote
>   "via search snippet" items to fully verified.

---

## 1. Health-System & Insurance Structure; National Reform Programs

**Overview [ANALYSIS].** Uzbekistan (population ~39 million, 2026) is mid-transition
from a post-Soviet, hospital-centric, largely tax-funded and heavily
out-of-pocket (OOP) system toward a primary-health-care-led model with a
purchasing agency (the **State Health Insurance Fund, SHIF**) and a national
digital backbone. This is one of the most active health-system reform agendas in
Central Asia and is explicitly digitalisation-forward.

**Key structural facts:**

- **Financing is OOP-heavy and public spending is low.** Search snippets report
  current health expenditure (CHE) at **6.7% of GDP** (year not specified in
  snippet), while a longer-run figure cites an **average of ~5% of GDP over
  2000–2020**. **OOP is reported at 64.1% of CHE** in one snippet, ~53% in 2020 in
  another, and "over 60% of total health spending" in the World Bank strategy
  material — a genuine spread; see conflicts in Source Table. Public health
  spending was **~US$673 PPP per person (2021)**; **government health expenditure
  ~US$41 per capita (2019)**. [VERIFIED FACT — via search snippet; figures
  conflict across years/definitions — treat range as OOP ≈ 53–64% of CHE.]

- **State Health Insurance Fund (SHIF) reform.** Presidential Resolution
  **PP No. 311, dated 5 September 2024** ("On measures to implement mechanisms of
  state health insurance") launched state medical insurance in **Tashkent city and
  Syrdarya region from 1 October 2024**, extending to the **Republic of
  Karakalpakstan from 1 January 2025**. At first stage no new contributions are
  collected — existing taxes are treated as insurance contributions. A
  **guaranteed package of free medical services** (medicines + labs for common
  conditions, dispensed on electronic prescription) was to be approved by
  end-2024. WHO material states the intent to **cover the entire ~36 million
  population by 2027**; national news cites rollout to remaining regions **by end
  2026** (conflict recorded). The pilot began in **Syrdarya oblast in 2022** with
  medicines for **5 priority NCDs**. [VERIFIED FACT — via search snippet.]

- **Medicine affordability reform.** Community pharmacies are being integrated into
  a **reimbursement system paid by SHIF** to reduce patient OOP at PHC level (WHO
  Europe feature). [VERIFIED FACT — via search snippet.]

- **National Health System Strategy 2030 (World Bank-supported).** Targets a
  reformed delivery system able to manage **~80% of outpatient and ~85% of
  inpatient needs at PHC/district level by 2030**; four policy goals — equitable
  access, efficiency, quality, financial protection. Emphasis on early
  detection/management of NCDs (diabetes, hypertension), family medicine, and
  outpatient financial protection. Uzbekistan's **UHC service coverage index rose
  from the mid-50s (2000) to the mid-70s (2021)** per the strategy document.
  Uzbekistan has also joined the global **"National Health Compacts"** initiative.
  [VERIFIED FACT — via search snippet.]

- **Health workforce:** ~**27.1 physicians per 10,000 population** (national
  statistics, as of ~2020; ~91,900 doctors) plus ~107.8 paramedical per 10,000.
  [VERIFIED FACT — via search snippet; 2020 vintage, may be dated.]

## 2. Chronic / NCD Burden

- **NCDs dominate mortality.** NCDs accounted for **over 80% of all deaths in 2019**
  (79% in 2015 per an earlier WHO figure). Cardiovascular disease (CVD) is the
  single largest contributor. [VERIFIED FACT — via search snippet; 2015 vs 2019
  figures differ, both WHO-attributed.]

- **Premature NCD mortality (ages 30–70):** ~**25% probability in 2016** (30% male /
  20% female) per WHO; an alternative 2015 figure of **26.9%** (32.9% male / 21.4%
  female) also appears. [VERIFIED FACT — via search snippet; conflict recorded.]

- **Hypertension:** **>40% of adults aged 30–79** have hypertension (WHO); an
  alternative "~31% of adults" figure also appears. [VERIFIED FACT — via search
  snippet; conflict recorded.]

- **Cardiovascular death rate:** one aggregator (World Heart Federation observatory
  / related) cites **~798 CVD deaths per 100,000 (2021)**, described as among the
  world's highest. [INFERENCE — aggregator-sourced; needs IHME/GBD or WHO primary
  confirmation.]

- **Diabetes:** A peer-adjacent Uzbek study reports **diabetes prevalence 13.6% and
  prediabetes 7.9%** among adults; the IDF Diabetes Atlas maintains a country
  page (not fetched). Uzbekistan flagged for high undiagnosed diabetes share.
  [INFERENCE / partially VERIFIED — single-study prevalence; IDF Atlas national
  estimate not retrieved → see UNKNOWN.]

- **Tobacco:** Adult smoking prevalence **12.3% (2019, WHO)**; a more recent figure
  of **10.1% (2024, WHO)**; strongly male-skewed (~19.4% male vs ~0.9% female).
  ~16,996 smoking-related deaths (2021). [VERIFIED FACT — via search snippet.]

- **Alcohol:** No precise WHO STEPS 2019 alcohol-consumption figure was surfaced.
  [UNKNOWN.]

- **NCD screening infrastructure:** Uzbekistan has deployed a national adult NCD
  screening tool ("UZ-SPEED"), indicating operational NCD case-finding capacity
  [ANALYSIS — relevant to digital-health fit].

## 3. Internet / Mobile Penetration & Digital-Health Status

**Connectivity (strong and improving) [VERIFIED FACT — via search snippet]:**

- **Internet penetration ~89.5% (2024)** (89.51% in 2024 vs 89.01% in 2023).
- **Mobile:** ~**33.81 million cellular connections in early 2024 ≈ 95.5% of
  population** (DataReportal, drawing on GSMA/operators).
- **Mobile broadband:** active mobile-broadband penetration reported at **~107%
  (2023, ITU)**; **~97% of population with ≥4G access**; **5G at ~18% of population
  (2024)**. Fixed internet subscription ~30.3% (2023).
- Median fixed broadband ~59 Mbps; median mobile ~27 Mbps (Ookla, Jan 2024).

**Digital-health status (advanced for the region) [VERIFIED FACT — via search
snippet]:**

- **DMED** — unified national electronic health information system uniting **>20
  modules**; has registered medical data of **~37 million citizens**, issuing a
  single electronic medical card **MED-ID** usable at any facility.
- **Electronic Prescription** — phased national rollout began **10 December 2025**
  (Tashkent first); prescriptions written by INN; reported **~40% reduction in
  over-prescribing**; most medicines in Tashkent now dispensed only via
  e-prescription.
- **DMED mobile app** — appointment booking, test results, e-prescriptions,
  patient–provider interaction; centralised data.
- **SHIF systems** — "Electronic polyclinic" and "Electronic hospital" information
  systems being accelerated by the State Health Insurance Fund.
- **Donor-backed digitalisation** — "Support to Digital Reform in the Health
  Sector" project funded by **KfW (German Development Bank)**, led by the Ministry
  of Health; broader digital agenda sits within the **"Uzbekistan–2030"** national
  strategy. Telemedicine / remote consultation is an explicit strategy objective
  (UNDP rural pilots noted). [VERIFIED FACT — via search snippet; telemedicine
  maturity/scale figures = UNKNOWN.]

## 4. Regulatory / Data Environment

- **Personal Data Law:** Law No. **ZRU-547 "On Personal Data," adopted 2 July
  2019.** Establishes the processing framework. [VERIFIED FACT — via search
  snippet.]
- **Regulator & registration:** The **State Personalization Center under the
  Cabinet of Ministers** is the authorized body; operators must **register
  databases in the State Register of Personal Data Databases** before processing.
  [VERIFIED FACT — via search snippet.]
- **Data localization:** Personal data of Uzbek citizens must be **stored on
  servers physically located in Uzbekistan** (applies to local and foreign
  operators). **Amendments to Article 27¹** are (per 2025-era snippets) introducing
  a **more flexible cross-border model**: storage/processing abroad permitted if,
  simultaneously, (a) information-security requirements are met, (b) international
  data-protection standards are complied with, and (c) Uzbek authorities retain
  oversight. [VERIFIED FACT — via search snippet; exact effective date of the
  amendment not confirmed → partial UNKNOWN.]
- **Health-data-specific regime / medical-device/software-as-medical-device
  regulation / telemedicine licensing:** No dedicated instrument surfaced.
  [UNKNOWN.]

## 5. Readiness Assessment [ANALYSIS]

**Overall: Uzbekistan presents an above-average regional readiness profile for a
digital-health / telehealth entrant, with strong connectivity and an unusually
mature state digital-health backbone, but constrained by heavy OOP financing, low
public health spend, and a strict (though liberalising) data-localization regime.**

**Tailwinds (favourable):**
1. **Connectivity is not a barrier** — ~90% internet, ~95% mobile, ~97% 4G reach
   support consumer-facing mobile health services nationally.
2. **State digital rails already exist** — DMED + MED-ID (37M records) and national
   e-prescription create integration surfaces and a digitally-primed user base; a
   private app can plug into, rather than build from zero, national identity/EHR
   infrastructure (subject to access).
3. **Reform momentum & demand** — SHIF rollout, PHC-2030 strategy, and heavy NCD
   burden (80%+ of deaths; hypertension >40%; high CVD mortality) create strong
   demand for chronic-disease management, remote monitoring, and adherence tools —
   directly aligned with a "doctor companion" model.
4. **High OOP (53–64% of CHE)** means a **large existing private-pay market** for
   consumer health services — patients already pay out-of-pocket, lowering the
   barrier to paid digital services.

**Headwinds (risks):**
1. **Data localization** — citizen personal data must reside in-country; a
   cloud/foreign-hosted product likely needs local hosting + database registration
   with the State Personalization Center. The Article 27¹ liberalisation reduces
   but does not eliminate this friction.
2. **Low public financing (~US$41/capita gov. health, 2019)** limits public
   reimbursement pathways; near-term monetisation likely private-pay or
   employer/insurer, not state.
3. **State-led digital dominance** — the government is aggressively building its own
   DMED/e-prescription/telemedicine stack; a private entrant risks being crowded
   out or must position as complementary (e.g., patient engagement, triage,
   chronic-care coaching) rather than competing with state EHR.
4. **Workforce constraints** — ~27 physicians/10,000 and PHC underfunding suggest
   supply-side capacity limits (a telehealth opportunity, but also a partner-supply
   constraint).
5. **Data vintage/uncertainty** — several core figures come from 2015–2021 and via
   secondary snippets; commercial sizing must be re-verified against primary WHO
   GHED / ITU DataHub / IHME before investment decisions.

**Confidence: MEDIUM.** Direction and structural facts (reform, connectivity,
digital backbone, NCD dominance, data-localization) are well-corroborated across
multiple independent snippets. Exact magnitudes (health-spend %, OOP %, prevalence
%, penetration decimals) carry residual uncertainty because full-text primary
verification was blocked this session.

---

## SOURCE TABLE

*Access method for all rows: WebSearch result snippet on 2026-07-16 (WebFetch/curl
blocked by egress policy — see method note). URLs are the primary/secondary source
the snippet surfaced; not individually full-text fetched.*

| # | Claim | Class | Source title | Exact URL | Access date | Notes / conflicts |
|---|-------|-------|--------------|-----------|-------------|-------------------|
| 1 | SHIF reimburses community pharmacies to cut OOP at PHC level | [VERIFIED FACT — via snippet] | WHO Europe: Uzbekistan moves to improve medicine affordability | https://www.who.int/europe/news-room/feature-stories/item/uzbekistan-moves-to-improve-medicine-affordability-at-primary-health-care-level | 2026-07-16 | Primary WHO source |
| 2 | Health system reform / SHIF as transformative force; two-year review | [VERIFIED FACT — via snippet] | WHO: Transforming the health system in Uzbekistan — two-year implementation review | https://p4h.world/app/uploads/2024/02/WHO-report_Transforming-health-system-in-Uzbekistan-two-year-implementation-review_2023_Eng.x73677.pdf | 2026-07-16 | WHO report hosted on P4H |
| 3 | Health Systems in Action 2024 profile (financing structure) | [VERIFIED FACT — via snippet] | WHO/European Observatory: Health systems in action — Uzbekistan 2024 | https://eurohealthobservatory.who.int/publications/i/health-systems-in-action-uzbekistan-2024 | 2026-07-16 | 403 on direct fetch |
| 4 | PP No.311 (05 Sep 2024) state health insurance; Tashkent+Syrdarya from 01 Oct 2024; Karakalpakstan 01 Jan 2025 | [VERIFIED FACT — via snippet] | P4H: 2024 Resolution of the President on state health insurance | https://p4h.world/en/documents/2024-resolution-of-the-president-of-the-republic-of-uzbekistan-on-state-health-insurance/ | 2026-07-16 | See #5 for nationwide-date conflict |
| 5 | Aim to cover full ~36M population by 2027 (WHO) vs remaining regions by end-2026 (news) | [VERIFIED FACT — via snippet] | UN in Uzbekistan: health reform dialogue; tihe.uz news | https://uzbekistan.un.org/en/296593-uzbekistan-steps-health-reform-high-level-dialogue-and-who-course-advance-health-financing | 2026-07-16 | CONFLICT: 2027 (WHO) vs end-2026 (national news) |
| 6 | Pilot in Syrdarya 2022 with medicines for 5 priority NCDs | [VERIFIED FACT — via snippet] | WHO Europe reform coverage (via #1/#4 snippets) | https://p4h.world/en/countries/uzbekistan | 2026-07-16 | — |
| 7 | CHE 6.7% of GDP; avg ~5% of GDP 2000–2020 | [VERIFIED FACT — via snippet] | World Bank: Current health expenditure (% of GDP) — Uzbekistan | https://data.worldbank.org/indicator/SH.XPD.CHEX.GD.ZS?locations=UZ | 2026-07-16 | CONFLICT: 6.7% vs ~5% avg — year of 6.7% unspecified |
| 8 | OOP 64.1% of CHE (also 53% in 2020; ">60% of total" in strategy) | [VERIFIED FACT — via snippet] | World Bank: OOP expenditure (% of CHE) — Uzbekistan | https://data.worldbank.org/indicator/SH.XPD.OOPC.CH.ZS?locations=UZ | 2026-07-16 | CONFLICT: 64.1% vs 53% (2020) vs ">60%" — range 53–64% |
| 9 | Public health spend ~US$673 PPP/person (2021); UHC financing context | [VERIFIED FACT — via snippet] | UNDP Uzbekistan: 2021 healthcare expenditure data | https://www.undp.org/uzbekistan/press-releases/data-healthcare-expenditures-uzbekistan-2021-are-now-publicly-available | 2026-07-16 | — |
| 10 | Gov health exp ~US$41/capita (2019); OOP >60%; UHC index mid-50s→mid-70s; PHC to manage 80% outpatient/85% inpatient by 2030 | [VERIFIED FACT — via snippet] | World Bank: Accelerating UHC — proposal for National Health System Strategy 2030 | https://documents1.worldbank.org/curated/en/099042525031049395/pdf/P178562-d782d4a3-a9a5-4b34-b47e-af93cf77ea32.pdf | 2026-07-16 | Primary World Bank strategy PDF |
| 11 | Uzbekistan joins global National Health Compacts | [VERIFIED FACT — via snippet] | Republic of Uzbekistan National Health Compact (World Bank docs) | https://thedocs.worldbank.org/en/doc/0273f33ab6ee48c5d842108b9b55c789-0140022025/related/National-Health-Compact-Uzbekistan.pdf | 2026-07-16 | — |
| 12 | Physicians ~27.1 per 10,000 (~2020; ~91,900 doctors); 107.8 paramedical/10,000 | [VERIFIED FACT — via snippet] | State Statistics Committee of Uzbekistan | https://stat.uz/en/press-center/news-of-committee/65449-skol-ko-vrachej-prikhoditsya-na-kazhdye-10-tysyach-naseleniya-uzbekistana | 2026-07-16 | 2020 vintage; WHO GHO also tracks (https://data.who.int/indicators/i/CCCEBB2/217795A) |
| 13 | NCDs >80% of deaths (2019); 79% (2015); CVD largest | [VERIFIED FACT — via snippet] | WHO NCD country profile — Uzbekistan | https://cdn.who.int/media/docs/default-source/country-profiles/ncds/uzb_en.pdf?sfvrsn=655765a0_40 | 2026-07-16 | 403 on direct fetch; CONFLICT 79%(2015) vs >80%(2019) |
| 14 | Premature NCD death (30–70) ~25% (2016; 30%M/20%F) vs 26.9% (2015) | [VERIFIED FACT — via snippet] | WHO NCD profile / Movendi WHO Europe investment case | https://movendi.ngo/wp-content/uploads/2019/03/BizzCase-UZB-Eng.pdf | 2026-07-16 | CONFLICT on year/value |
| 15 | Hypertension >40% adults 30–79 (also ~31% figure) | [VERIFIED FACT — via snippet] | Design & Implementation of Brief Interventions for NCDs in Uzbekistan (GHSP/PMC) | https://pmc.ncbi.nlm.nih.gov/articles/PMC11349505/ | 2026-07-16 | 403 on direct fetch; CONFLICT 31% vs >40% |
| 16 | CVD ~798 deaths per 100,000 (2021), among world's highest | [INFERENCE — aggregator] | World Heart Federation — World Heart Observatory: Uzbekistan | https://world-heart-federation.org/world-heart-observatory/countries/uzbekistan/ | 2026-07-16 | Needs IHME/GBD or WHO primary confirmation |
| 17 | Diabetes 13.6%, prediabetes 7.9% among adults | [INFERENCE — single study] | Determinants of Diabetes Mellitus Among Adults in Uzbekistan | https://devos.uz/article.php?id=5291 | 2026-07-16 | IDF Atlas national estimate not retrieved (https://diabetesatlas.org/data-by-location/country/uzbekistan/) |
| 18 | Adult smoking 12.3% (2019 WHO); 10.1% (2024 WHO); ~19.4%M/0.9%F; ~16,996 smoking deaths 2021 | [VERIFIED FACT — via snippet] | Global State of Tobacco Harm Reduction — Uzbekistan | https://gsthr.org/countries/profile/uzb/ | 2026-07-16 | CONFLICT 12.3%(2019) vs 10.1%(2024) |
| 19 | Internet penetration ~89.5% (2024); mobile 33.81M ≈95.5%; 4G ~97%; 5G ~18%; fixed ~30.3% | [VERIFIED FACT — via snippet] | DataReportal — Digital 2024: Uzbekistan (uses ITU/GSMA) | https://datareportal.com/reports/digital-2024-uzbekistan | 2026-07-16 | 403 on direct fetch; ITU DataHub primary: https://datahub.itu.int/data/?e=1&i=11624 |
| 20 | ITU internet-user series (primary) | [VERIFIED FACT — via snippet] | ITU DataHub — Individuals using the Internet | https://datahub.itu.int/data/?e=1&i=11624 | 2026-07-16 | Underlying primary for #19 |
| 21 | World Bank internet-use series | [VERIFIED FACT — via snippet] | World Bank: Individuals using the Internet (% pop) — Uzbekistan | https://data.worldbank.org/indicator/IT.NET.USER.ZS?locations=UZ | 2026-07-16 | — |
| 22 | DMED unifies >20 modules; ~37M citizens; MED-ID single card | [VERIFIED FACT — via snippet] | yuz.uz: A unified electronic medical card created in Uzbekistan | https://yuz.uz/en/news/v-uzbekistane-sozdana-edinaya-elektronnaya-meditsinskaya-karta-naseleniya | 2026-07-16 | State media |
| 23 | E-prescription phased rollout from 10 Dec 2025; over-prescribing −40% | [VERIFIED FACT — via snippet] | UzDaily / Tashkent Times / Euronews | https://www.uzdaily.uz/en/uzbekistan-launches-electronic-prescription-system-from-10-december/ | 2026-07-16 | Also https://www.euronews.com/business/2026/02/17/uzbekistan-overhauls-healthcare-with-digital-systems-and-modern-facilities |
| 24 | SHIF accelerating "Electronic polyclinic" & "Electronic hospital" | [VERIFIED FACT — via snippet] | P4H: Uzbekistan SHIF accelerates Electronic polyclinic/hospital | https://p4h.world/en/news/uzbekistans-state-health-insurance-fund-accelerates-the-launch-of-the-electronic-polyclinic-and-electronic-hospital-information-systems/ | 2026-07-16 | — |
| 25 | "Support to Digital Reform in Health Sector" — KfW-funded, MoH-led | [INFERENCE — vendor] | Civitta: Uzbekistan MoH advancing digital healthcare transformation | https://civitta.com/our-work/uzbekistans-ministry-of-health-advancing-digital-healthcare-transformation/ | 2026-07-16 | Vendor case study; corroborated by digital.gov.uz |
| 26 | Personal Data Law ZRU-547 adopted 02 Jul 2019 | [VERIFIED FACT — via snippet] | CIS-Legislation: Law "On Personal Data" | https://cis-legislation.com/document.fwx?rgn=116961 | 2026-07-16 | Also Legal500/DLA Piper |
| 27 | State Personalization Center = authorized body; DB registration required | [VERIFIED FACT — via snippet] | Legal500: Personal Data Compliance in Uzbekistan | https://www.legal500.com/developments/thought-leadership/personal-data-compliance-in-uzbekistan/ | 2026-07-16 | — |
| 28 | Data localization (in-country storage); Article 27¹ amendments easing cross-border | [VERIFIED FACT — via snippet] | Settle Advisory: Localization of Personal Data in Uzbekistan | https://settleadvisory.com/news-en/localization-of-personal-data-in-uzbekistan-transition-to-a-more-flexible-regulatory-model/ | 2026-07-16 | Amendment effective date not confirmed |
| 29 | Population ~39M (Jan 2026); life expectancy ~72.5 (2024) | [INFERENCE — aggregator] | Worldometer / countryeconomy (World Bank SP.DYN.LE00.IN primary) | https://data.worldbank.org/indicator/SP.DYN.LE00.IN?locations=UZ | 2026-07-16 | Aggregator values; WB primary not fetched |
| 30 | National adult NCD screening tool "UZ-SPEED" in use | [VERIFIED FACT — via snippet] | ScienceDirect: Analysis of NCD screening data using UZ-SPEED tool | https://www.sciencedirect.com/science/article/pii/S0033350626000867 | 2026-07-16 | Peer-reviewed |

---

## UNKNOWN LIST (figures NOT obtained with a sourced value — do not invent)

1. **Exact WHO GHED year-specific CHE %GDP and OOP %** — snippets gave conflicting
   values (6.7% vs ~5%; 64.1% vs 53% vs ">60%"); a single authoritative year-pair
   was not isolated. Needs WHO GHED / World Bank direct fetch.
2. **IDF Diabetes Atlas national diabetes prevalence estimate** (age-standardised,
   20–79) — only a single national study (13.6%) surfaced, not the IDF figure.
3. **Alcohol consumption** (litres pure alcohol/capita; heavy-episodic drinking %) —
   no WHO STEPS 2019 alcohol figure surfaced.
4. **Cancer and chronic-respiratory disease specific mortality shares / incidence.**
5. **Hospital beds per 1,000** and **up-to-date (2023–2024) physician density** —
   only ~2020 physician figure obtained; beds figure not surfaced.
6. **Total cancer/CVD/diabetes absolute death counts** (IHME/GBD 2021) — not fetched
   (GBD/IHME site not accessed).
7. **Telemedicine scale/utilisation metrics** (consultations, active telehealth
   providers, reimbursement status of teleconsults).
8. **SHIF guaranteed benefit package contents & tariffs** (final approved list).
9. **Health/medical-software (SaMD) regulation & telemedicine licensing regime** —
   no dedicated instrument found.
10. **Effective date & final text of Personal Data Law Article 27¹ localization
    amendment.**
11. **Smartphone (vs basic mobile) penetration** and **digital-payment penetration**
    (relevant to paid digital-health uptake).
12. **National eHealth/digital-health strategy document** as a discrete instrument
    (referenced via "Uzbekistan-2030" and donor projects, but the standalone
    strategy text was not retrieved).
