# Source-Quality Report — Research Phase 1

**Date:** 2026-07-16. **Scope:** all 12 Phase 1 research deliverables. **Author:** citation /
source-verification pass (constitution §4, §7).

## 1. Headline finding — environmental evidence constraint (MATERIAL)
Across **every** research stream, direct full-page retrieval (**WebFetch / curl**) to external hosts
was **blocked by this environment's network policy (HTTP 403 on CONNECT)** — confirmed via the agent
proxy status endpoint and a live WebFetch test (`clinicaltrials.gov` → 403). Recent relay failures
logged for `en.wikipedia.org`, `api.worldbank.org`, `example.com`, and others.

**Consequence:** all figures were gathered via the **WebSearch** channel (search-engine retrieval and
summarization of the named primary pages), **not** by rendering the primary documents. The cited URLs
are the correct authoritative locations, but their exact contents were **not independently verified
against full text** in this pass.

**Therefore:** load-bearing figures are, at this stage, **"search-surfaced from a named primary
source"** — a solid research grade, but **one notch below board-publishable "primary-verified."**
Every such figure must be **re-verified against its primary URL when direct fetch is available**,
before it may enter a chapter as a VERIFIED FACT.

## 2. Verification actions taken this pass
- Confirmed the egress limitation (proxy status + live WebFetch 403 test).
- Confirmed **all 11 files disclose the limitation** and classify claims accordingly.
- Ran a targeted corroboration on the highest-risk attribution: **"Reditux" (rituximab)** →
  **confirmed a Dr. Reddy's Laboratories brand, NOT CinnaGen.** The misattribution was **corrected**
  in `cinnagen_therapeutic_areas.md` and `cinnagen_products_capabilities.md`.
- Structural audit: every file carries a source table with real URLs, an UNKNOWN list, evidence
  classes, and recorded conflicts. No fabricated market sizes found; agents marked absent figures UNKNOWN.

## 3. Source counts & grade by deliverable
| Deliverable | ~Sourced rows | Primary-source anchors | Grade* |
|---|---|---|---|
| CinnaGen board dossier | 18 | company site, ClinicalTrials.gov, PubMed/PMC, GaBI | B |
| CinnaGen therapeutic areas | 12 | product pages, trials, PMC | B |
| CinnaGen products/capabilities | 17 | product pages, trials, PMC | B (1 error corrected) |
| Global biopharma benchmark | ~24 examples | company sites, WHO, journals | B− (market $ conflict) |
| Iran dossier | 33 | WHO EMRO, WB, IHME, STEPS, IDF | B+ |
| Afghanistan dossier | 22 | WHO, WB/Findex, GBD, STEPS 2018 | C+ (severe data instability) |
| Tajikistan dossier | 22 | WHO Europe, WB, ITU, STEPS | B− |
| Uzbekistan dossier | 30 | WHO, WB, national law, PMC | B |
| Kazakhstan dossier | 32 | WHO, WB, OECD, national portals | B |
| Regulatory/ethical risk register | ~18 | WHO AI ethics, EU MDCG, national laws | B (jurisdiction detail UNK) |
| Chronic-disease evidence map | 20 | ADA, ESC/ESH, AHA/ACC, KDIGO, WHO, IDF | B+ |

*Grade = research reliability given method. **A** = primary full-text verified (none, due to egress);
**B** = named primary source, search-surfaced, internally consistent; **C** = authoritative but
data-unstable/dated. No deliverable reached A this pass — purely because of the fetch constraint.

## 4. Recorded conflicts (must be resolved before publication)
- **Global digital-health market size:** Statista ~$198B vs Grand View ~$347B (2025) — ~order-of-magnitude spread; all [INFERENCE].
- **CinnaGen employee count:** 360 / 569 / 2,300 / 2,500+ across sources — true figure UNKNOWN.
- **CinnaGen founder:** Hamid Mobtaker vs Haleh Hamedifar ("Founder" vs CEO) — both recorded.
- **Iran OOP share of health spend:** 39.1% vs 43.15% vs 52.1% (year-dependent).
- **Hypertension definition/threshold:** AHA/ACC ≥130/80 vs ESC ≥140/90 — changes prevalence and targets.
- **Country connectivity figures:** several internet-penetration conflicts (Tajikistan 56.8% vs 43.6%; Iran 79.6% vs 91.16%).
- **Uzbekistan SHIF national-coverage target:** 2026 vs 2027.

## 5. Integrity assessment
- **No fabrication detected.** Agents consistently marked absent data UNKNOWN rather than inventing it — including explicitly declining to state digital-health market sizes for Iran/Central Asia/Afghanistan.
- **One factual error found and corrected** (Reditux).
- **Evidence discipline is sound**; the binding weakness is the *verification depth* imposed by the environment, not the *honesty* of the research.

## 6. Recommendation
Treat Phase 1 as a **strong evidence foundation at research grade B**, sufficient to **outline and
structure** Volume I, but **not yet** sufficient to publish load-bearing figures as VERIFIED FACT.
Schedule a **full-text re-verification pass** (when direct fetch is available) plus first-party
corroboration of Hamrah Doctor CORROBORATE items and CinnaGen internal priorities.
