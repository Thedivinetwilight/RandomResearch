# Stage 1C — Individual Requirement Reference Tables

**Status: DRAFT for family confirmation** (methodology Stage-1C exit criterion: *"Family confirms their data is accurate & complete"*) · generated 2026-12-04 · engine v1.0 (`engine/requirements_engine.py`, reproducible) · self-checks 13/13 passed
**Governance:** methodology v1.1 §5.3–§5.4; inputs = `family-profile.md` v1.1 (APPROVED, clarifications C1–C6); all values trace to the approved research library (docs 01–13, [S1]–[S64]). **This document is not a meal plan and sets no restrictive targets.**
**Tag legend:** `[Reference]` = ICMR-NIN 2020 population band value (doc 01, [S1]) · `[Individualized]` = member-specific per §5.3 chain · `[Provisional]` = computed with a stated open assumption (see register U1–U12) · *pending [S2]* = value lives in the ICMR full book, extraction scheduled — never guessed.

---

## Member A — male, 16 y, 167 cm, 85 kg, gym (adolescent; floors, never caps)

| Requirement | Value | Tag | Basis / notes |
|---|---|---|---|
| Energy — **floor (governs)** | **3320 kcal/day** | `[Reference floor]` | ICMR-NIN 2020 boys 16–18 band (moderate activity embedded; ref 64.4 kg; doc 01 §1.2 [S1]). Band value embeds the +300 kcal adolescent growth revision. **No reduction path exists for A in this system** (clarifications C3–C4; §5.3 minor rules). |
| Energy — cross-check | 2546 kcal/day unadjusted; 2241–2292 India-adjusted | `[Provisional cross-check]` | Mifflin-St Jeor BMR 1818.8 × PAR 1.4 ([S1]); divergence -23.3% vs band floor → reviewed per §5.3 step 4: **not a data error** — the band includes growth energy adult equations omit; floor governs. Primary FAO/WHO/UNU pattern equations pending [S2] extraction. |
| Energy — training uplift | possible, not yet quantified | `[Provisional]` | §5.3: adolescents in training receive an activity uplift from the intake description; gym frequency UNKNOWN (profile §7.2) → uplift can only ever move intake **up**, never down. |
| Protein — planning floor | **59.5 g/day** (0.70 g/kg × 85 kg) | `[Individualized]` | §5.3 step 3 (actual-weight basis); doc 01 §2.2: EAR = planning floor [S1]. |
| Protein — adequacy check | 73.1 g/day (0.86 g/kg × 85 kg) | `[Individualized]` | RDA = adequacy check, not the target mean (doc 01 §2.2). Band-table totals at ref weight: 45.1/55.4 g [Reference]. |
| Protein quality note | 1 g/kg if cereal-based diet is low-quality | `[Reference]` | ICMR official footnote (doc 01 §2.1 [S1]); household runs non-veg 4–5 d/wk incl. eggs → complementation via cereal:legume:milk 3:1:2.5 applies. |
| Micronutrients (16–18 y male RDAs) | *pending [S2]* | — | Adolescent micronutrient tables are in the ICMR full book, not the brief note/doc 01 (adult tables only). **Not proxied from adult values** (rule R4). Extraction scheduled before Stage 1D portion-matrix finalization. |
| BMI-for-age screening (C3 framing) | BMI 30.5 | screening only | BMI 30.5 exceeds EVERY published 95th-percentile cutoff for a 16-y boy (25.2–27.5 kg/m² across sources/age-in-months) → obesity category (≥95th percentile), robust across the range. It sits at/above the 120%-of-95th 'severe obesity' threshold at the low end (30.2) and below it at the high end (33.0); exact percentile/z-score requires a formal growth chart (paediatric gate C4). Adult BMI classes do not apply under 20 y. CDC 2000-style published cutoffs, retrieved 2026-12-04; formal growth-chart reading belongs to the paediatric gate. |
| **Gate (C4)** | professional assessment required | standing | Any intentional weight-management intervention for A requires professional assessment **before** it touches the plan. Until then: band floor, gym-supportive protein, growth monitoring (§5.3 monthly trajectory). The engine stores the gate, never a target. |

---

## Member B — male, 11 y, reported 120 cm / 60 kg (UNVERIFIED), football

> **INDIVIDUAL CALCULATIONS BLOCKED (clarification C2).** Reported measurements are internally atypical (height well below the ~140–145 cm median for 11 y; weight far above the 99th percentile for age). Re-measurement (home scale/stadiometer or clinic) is a precondition for any individualized number. **If the figures are confirmed, paediatric assessment comes first** — the plan adjusts food, not a child's growth or medical picture (§5.3).

| Requirement | Value | Tag | Basis / notes |
|---|---|---|---|
| Energy — reference scaffolding | 2220 kcal/day | `[Reference]` | ICMR-NIN 2020 boys 10–12 band (moderate activity embedded; ref 34.9 kg; doc 01 §1.2 [S1]). Scaffolding for household planning only — **not** an individual target; no kcal/kg scaling on the reported 60 kg (would be invalid for a growing child pending verification). |
| Protein — reference scaffolding | EAR 26.2 / RDA 31.8 g/day (at ref 34.9 kg) | `[Reference]` | doc 01 §2.1 Table 2a [S1]. Individualized values blocked (C2). |
| Micronutrients (10–12 y male RDAs) | *pending [S2]* | — | Same as A (rule R4). |
| Screening (reported values, informational only) | BMI 41.7 | blocked | REPORTED VALUES UNVERIFIED (C2 gate). If accurate, BMI 41.7 is ~2× the 95th-percentile BMI for an 11-y boy (≈21.0–22.0 kg/m², approximate) — far above; paediatric assessment is a prerequisite, not a diet plan. |
| Growth monitoring | monthly weight/height trajectory | standing | §5.3: check against ICMR/ICDS growth references (WHO standards as cross-check); sustained deviation → paediatric review. Re-measurement feeds this immediately. |

---

## Member C — female, 46 y, 158 cm, 80 kg (independent assessment cleared — C5)

| Requirement | Value | Tag | Basis / notes |
|---|---|---|---|
| Energy — ICMR reference bands | 1660 / 2130 / 2720 kcal/day (sedentary / moderate / heavy; ref 55 kg) | `[Reference]` | doc 01 §1.2 [S1]. Activity band **UNKNOWN** (yoga unconfirmed, profile §7.2) → bands presented until confirmed. |
| Energy — individualized (provisional, if sedentary) | 1720–1760 kcal/day (India-adjusted); 1955 unadjusted | `[Provisional]` | Mifflin-St Jeor BMR 1396.5 (actual weight) × PAR 1.4 [S1]; India-adjustment band 0.88–0.90 applied per [S1]'s documented 10–12% overestimate — transferred to Mifflin as assumption U3. Divergence vs the 1660 reference explained by actual weight (80 kg) vs reference weight (55 kg) — reviewed per §5.3 step 4, consistent, not a data error. |
| Energy — individualized (provisional, if moderate) | 2207–2258 kcal/day (India-adjusted); 2509 unadjusted | `[Provisional]` | ICMR band-ratio scaling (2130/1660) applied to the provisional sedentary values — PAR for moderate activity is not in the brief note; pending [S2] extraction (assumption U4). Upgrades to a single [Individualized] value once C's activity is confirmed. |
| Protein — planning floor | **52.8 g/day** (0.66 g/kg × 80 kg) | `[Individualized]` | §5.3 step 3, actual-weight basis; EAR = planning floor (doc 01 §2.2 [S1]). |
| Protein — adequacy check | 66.4 g/day (0.83 g/kg × 80 kg) | `[Individualized]` | RDA as adequacy check. Band totals at ref weight: 36.3/45.7 g [Reference]. |
| Protein basis note | actual-weight basis retained; adjusted-weight alternative flagged | `[Provisional]` | At BMI 32 the actual-weight basis raises absolute protein vs the 55 kg reference — intentional (satiety, lean-mass preservation; §1.3 doc 01). If physician-directed weight management ever begins, the basis is revisited **with the clinician** — flag only, no decision here. |
| Safety floor (adults) | never <1500 kcal/day without clinical supervision; modest deficits ≤~10% per cycle only with a stated goal | standing rule | methodology §5.4 Level 2 / §5.5. No deficit is prescribed in this document; the family's "relatively low-calorie" objective is met via portion geometry, accompaniments, and cooking-fat discipline (§5.5) — nobody eats a "restricted" menu. |
| BMI screening | 32.0 | screening only | Obesity range by WHO (≥30) and Indian/Asian cut-points; **no diagnosed condition reported** (profile §2). Independent individual assessment cleared (C5); therapeutic decisions would require physician/dietitian confirmation (§5.6). |

### C — micronutrient reference (adult women, doc 01 §4/§5 = ICMR-NIN 2020 Tables 3–4 [S1])

| Nutrient | RDA | EAR | | Nutrient | RDA | EAR |
|---|---|---|---|---|---|---|
| Vitamin A | 840 µg | 390 | | Vitamin D | 600 IU | 400 |
| Vitamin E | AI ≈10–15 mg [S2 pending]  | — | | Vitamin K | AI [S2 pending]  | — |
| B1 thiamine | 1.7 mg | 1.4 | | B2 riboflavin | 2.4 mg | 2.0 |
| B3 niacin | 14 mg | 12 | | B6 | 1.9 mg | 1.6 |
| Folate | 220 µg DFE | 180 | | B12 | 2.2 µg | 2.0 |
| Vitamin C | 65 mg | 55 | | Calcium | 1000 mg | 800 |
| Iron | 29 mg | 15 | | Zinc | 13 mg | 11 |
| Iodine | 150 µg | 95 | | Magnesium | 370 mg | 310 |
| Selenium | ~40 µg [S2 pending]  | — | | Potassium | AI ~2000+ mg [S2 pending]  | — |
| Sodium/salt | salt <5 g/day (sodium <2 g) [S5 WHO] | — | | — | — | — |

---

## Household planning anchors (apply at plan stage — Level 3/4 checks, not per-member targets)

| Anchor | Value | Source |
|---|---|---|
| Fibre (adults; scaled for children — child values *pending [S2]*) | ~40 g/day region | methodology §5.4 L3 ([S1] guidance) |
| Visible fat | ≤27 g/day at 2000 kcal reference | doc 01 / [S1] |
| Added sugar | <5% E ≈ 20–25 g/day | [S4] DGI-2024 |
| Salt | <5 g/day | [S5] WHO / [S4] |
| EFA | n-6 6.6 g + n-3 2.2 g per 2000 kcal | [S1] |
| Protein quality mix | cereal:legume:milk 3:1:2.5 | [S1] official footnote |
| Iron absorption | vitamin C with iron-rich meals (+270–350%); tea/coffee ≥1 h away (−49–67% absorption) | [S38], [S39] |
| Fermented batters | idli/dosa fermentation = iron/zinc bioavailability assets (+277%/+127% Fe; +71%/+50% Zn — in-vitro basis) | [S21], doc 04 |
| Service model | **one shared family menu, individual portions** (portion matrix; Level-4 household pass) — architecture preserved per approval | methodology §5.4 L4 |

---

## Assumptions & uncertainty register

| # | Assumption / uncertainty | Handling |
|---|---|---|
| U1 | PAR 1.40 is a population average ([S1]); individual variance exists | used for provisional values only; band floors govern minors |
| U2 | Primary ICMR-NIN/FAO-WHO-UNU pattern BMR equations live in the full book [S2] — not yet extracted | Mifflin-St Jeor used as the §5.3-named cross-check; primary equations upgrade values at extraction |
| U3 | The documented 10–12% Indian BMR overestimate was established for FAO/WHO/UNU pattern equations; transferring a −10% band to Mifflin-St Jeor is an assumption | presented as a range (adjusted vs unadjusted), never a point value |
| U4 | ICMR moderate/heavy PAR values are not in the brief note; C's moderate-band individual value uses ICMR band-ratio scaling (2130/1660) | labeled [Provisional]; pending [S2]; disappears once C's activity is confirmed |
| U5 | Adolescent micronutrient RDAs (16–18 y, 10–12 y) are not in the brief note/doc 01 | *pending [S2]* — never proxied from adult tables (rule R4) |
| U6 | B's measurements unverified (C2) | all B individualized outputs blocked; reference scaffolding labeled as such |
| U7 | C's activity band UNKNOWN | both scenarios shown; [Reference] bands govern until confirmed |
| U8 | Protein on actual-weight basis (§5.3) raises C's absolute protein vs reference-weight basis at BMI 32 | intentional (satiety/lean mass); adjusted-weight alternative flagged for clinician if weight management ever begins |
| U9 | A's cross-check divergence (−23%) vs band floor | reviewed per §5.3 step 4: explained by adolescent growth energy + PAR population average; data internally consistent; floor governs; no downward path exists |
| U10 | CDC BMI-for-age cutoffs at 16 y span published ranges (95th ≈ 25.2–27.5 by source/age-in-months) | A's obesity-category verdict is robust across the whole range; exact percentile deferred to formal growth chart (paediatric gate) |
| U11 | No caps anywhere for minors; no deficit prescribed for anyone in this document | enforced in code (rule R1) + self-checked |
| U12 | These tables are planning scaffolding, not medical prescriptions | therapeutic use requires physician/dietitian confirmation (§5.6); annual re-intake per §8 |

## Evidence & sources

| Source | What it provides here |
|---|---|
| [S1] ICMR-NIN 2020 RDA brief note (nin.res.in) | all energy/protein band values, PAR 1.40, Indian BMR adjustment, EAR/RDA planning rule, official footnotes — via doc 01 §1.1/§1.2/§2.1/§2.2 |
| [S2] ICMR-NIN 2020 full book | **pending extraction:** adolescent micronutrient RDAs, primary BMR pattern equations, moderate/heavy PAR, E/K/Se/K AI values, child fibre scaling |
| [S4] ICMR Dietary Guidelines 2024 | added-sugar anchor; household quantity reference |
| [S5] WHO healthy-diet fact sheet | salt <5 g/day anchor |
| [S38]/[S39] tea & iron / ascorbic-acid studies | iron-pairing and tea-timing anchors |
| [S21] Hemalatha 2007 | fermentation bioavailability anchor (in-vitro basis) |
| CDC 2000 BMI-for-age (published cutoff tables, retrieved 2026-12-04) | adolescent BMI screening framing per clarification C3 — screening only |
| Methodology v1.1 §2.3/§5.3/§5.4/§5.5/§5.6/§5.7 | individualization chain, minor rules, safety floors, labeling & audit-trail rules |
| `family-profile.md` v1.1 (APPROVED) | all member inputs; clarifications C1–C6 |

## Exit criterion & next gate

**Family confirmation required** (methodology Stage-1C exit: *"Family confirms their data is accurate & complete"*). On confirmation: Stage 1D (recipe library + portion matrix) may begin against these tables, preserving the shared-menu/individual-portioning architecture. **No meal plan is generated by this document, and none will be generated before plan-stage approval.** Open items that upgrade tables (not block them): B re-measurement (C2) · A's professional assessment before any weight-management change (C4) · C's activity confirmation · gym/football frequencies · [S2] full-book extraction.

---
*Engine v1.0 · self-checks 13/13 passed · machine-readable audit trail: `engine/requirement-tables.json` (methodology §5.7). Every number above is reproducible from intake data + library-verified sources; nothing is invented.*