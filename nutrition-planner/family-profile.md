# Family Profile — Stage 1A Intake (Consolidated)

**Status: APPROVED (2026-12-04)** · compiled 2026-12-04 · Stage 1A deliverable
**Owner clarifications at approval (C1–C6):** (C1) household is definitively **THREE members — no fourth**; (C2) Member B's height/weight **must be re-measured before individual nutritional calculations**; (C3) Member A's assessment must use **adolescent BMI-for-age references and growth information, not adult BMI classifications**; (C4) any intentional weight-management intervention for **either minor requires appropriate professional assessment**; (C5) Member C's adult nutritional assessment **may proceed independently**; (C6) missing non-blocking preferences **may be collected later**.
**Governance:** `stage1-planning-methodology.md` v1.1 (APPROVED) §2 / Appendix B; research library `research/` docs 01–13 incl. independent audit (commit `59ba5c5`) are permanent references.
**Privacy:** Members are labeled **A / B / C**. No names, Aadhaar, phone numbers, addresses, or other identifying information were collected or are stored (safeguard 7). Health data recorded only as food-relevant (safeguard 6).
**No meal plan and no calorie targets are contained in this document, by design.** Individual requirement tables are computed in Stage 1C from ICMR-NIN 2020 values (doc 01 §1.2/§2.1) with `[Reference]` / `[Individualized]` tags per methodology §5.3.

---

## 1. Household composition

| Label | Sex | Age | Role | Daily routine |
|---|---|---|---|---|
| **A** | Male | 16 | Teenager | Gym training (frequency UNKNOWN) |
| **B** | Male | 11 | Child | Football (frequency UNKNOWN) |
| **C** | Female | 46 | Mother — primary cook (assumed from intake note; the only female listed — **confirm**) | Work/household routine UNKNOWN; yoga participation unconfirmed |

> **RESOLVED (clarification C1, 2026-12-04):** the household is definitively **three members — no fourth member**. Member C is the mother/primary cook. The earlier "3–4 people" answer is superseded.

## 2. Per-member intake (methodology §2.1, fields 1–14)

| # | Field | A (M, 16) | B (M, 11) | C (F, 46) |
|---|---|---|---|---|
| 1 | Role | Teen son | Younger son | Mother, primary cook |
| 2 | Age | 16 y | 11 y | 46 y |
| 3 | Sex | Male | Male | Female |
| 4 | Height / weight | 167 cm / 85 kg | **120 cm / 60 kg — UNVERIFIED (owner-flagged)** | 158 cm / 80 kg |
| 5 | Activity | Gym ("moderate+" pending frequency) | Football ("moderate+" pending frequency) | **UNKNOWN** (yoga unconfirmed) |
| 6 | Growth stage | Adolescent (13–18 band rules; floors, never caps) | Child (11 y band rules; floors, never caps) | Adult female |
| 7 | Medical conditions | None reported | None reported | None reported |
| 8 | Allergies / intolerances | None reported | None reported | None reported |
| 9 | Disliked ingredients/dishes | UNKNOWN (see §5 household-level) | UNKNOWN | UNKNOWN |
| 10 | Favorite dishes (top 5) | UNKNOWN (see §5 household-level) | UNKNOWN | UNKNOWN |
| 11 | Spice tolerance | High (household: "very spicy") | High (assumed household-wide — confirm) | High (household-wide) |
| 12 | Dietary pattern | Non-veg incl. eggs (household pattern; individual deviations UNKNOWN) | same — confirm | Non-veg incl. eggs (household pattern) |
| 13 | Eating times / where | 3 main meals + snacks; all meals generally homemade; school/college tiffin UNKNOWN | 3 main meals + snacks; school tiffin UNKNOWN | 3 main meals; home |
| 14 | Fasts / eating out | UNKNOWN | UNKNOWN | UNKNOWN |

*As-reported note: "no known allergies, diagnosed medical conditions, regular medication or digestive issues" was stated for the household at intake. Per methodology §8 re-intake cycle, this is re-verified annually and at any plan change.*

## 3. Household-level intake (methodology §2.2, fields 1–7)

| # | Field | Value |
|---|---|---|
| 1 | Budget | **UNKNOWN** |
| 2 | Shopping pattern (venues/frequency/transport) | **UNKNOWN** (Salem market reference data exists in Appendix D; household pattern needed for routing) |
| 3 | Who cooks / time available | **C (mother), primary cook**; more than one hour available for cooking; weekday vs weekend split UNKNOWN |
| 4 | Kitchen equipment | **UNKNOWN** (burners, pressure cooker, mixer/grinder, microwave, fridge/freezer, fridge thermometer — Appendix A calibration sheet also pending) |
| 5 | Meals at home per day | 3 main meals at home (per-member attendance — who eats together/separately — UNKNOWN) |
| 6 | Typical week's menu snapshot | **UNKNOWN** (household taste data partially captured in §5) |
| 7 | Supplements/medications tied to food | None reported |

## 4. Anthropometric screening — flags only, NOT targets

| Member | BMI (as reported) | Screening flag | Gate before any calculation |
|---|---|---|---|
| **A** (16 y) | 30.5 | **Adolescent BMI-for-age framing (clarification C3):** published 95th-percentile cutoffs for a 16-y boy span ≈25.2–27.5 kg/m² (varies by age-in-months and reference vintage); 30.5 exceeds **every** published cutoff → obesity category (≥95th percentile), and at/above the 120%-of-95th "severe obesity" threshold at the low end of the range (1.2×25.2 ≈ 30.2) while below it at the high end (1.2×27.5 ≈ 33.0). Exact percentile/z-score to be read from a formal growth chart. Adult BMI classes (25/30) do **not** apply under 20 y. | **No energy reduction and no cap — the ICMR 16–18 band floor governs (Stage 1C).** Any intentional weight-management intervention requires **professional assessment** before it touches the plan (clarification C4); the engine records this gate, never a target. Protein floors prioritized from the 16–18 band (doc 01 Table 2a) given gym training. |
| **B** (11 y) | 41.7 *if accurate* | **Measurements internally atypical:** 120 cm is well below the ~140–145 cm median for 11 y, and 60 kg is far above the 99th percentile for age. Either value could be a recording error. | **BLOCKED — verification required before any nutritional calculation** (owner-flagged + safeguard 3). Re-measure at home (stadiometer/scale) or at a clinic; **if the figures are confirmed, paediatric assessment is warranted** (growth and weight together — this combination should not be managed by a diet plan alone). |
| **C** (46 y) | 32.0 | Obesity range by WHO (≥30) and Indian/Asian cut-points (≥25) | **Assessed independently** (safeguard 4): her own individualized table in Stage 1C from her height/weight/activity — never folded into household averages. The "relatively low-calorie" objective applies to adults only within safe ranges; any therapeutic deficit requires physician/dietitian confirmation. Activity band UNKNOWN until yoga question is answered → `[Reference]` label until then. |

## 5. Shared food profile & taste-first constraints (household-level)

- **Pattern:** non-vegetarian **including eggs**; non-veg meals **4–5 days/week** (veg-lean days balanced with egg/dal/protein sources). Per-member deviations UNKNOWN.
- **Spice:** **very spicy** — household tolerance HIGH; the recipe library's full/medium/mild dial (methodology §2) defaults to full, with mild variants kept available for guests/adjustments.
- **Vegetables:** **almost all green vegetables accepted** — strong acceptance base; specific dislikes UNKNOWN.
- **Cuisine style:** traditional South Indian **and restaurant-style**; homemade daily meals with **special weekend preparations** (weekend = the family's enjoyment anchor — protected, not trimmed).
- **Meal structure:** 3 main meals + snacks as needed; all meals generally prepared at home; cooking time available >1 hour.
- **Primary objective (owner-stated):** a **delicious, relatively low-calorie, nutritionally balanced** family food system — taste is a primary constraint (methodology principle), "relatively low-calorie" applies to **adults within safe ranges only** (see §4 gates), achieved via portions, cooking-fat choices, and dish composition — **never** via minor-restriction.
- **Service model (safeguard 6):** **one shared family menu** with individual portions and per-member adjustments (methodology Level-4 household pass + portion matrix), not separately cooked meals — unless a standing individual item is approved later at intake.

## 6. Critical safeguards — compliance mapping

| # | Safeguard (owner-stated) | How this profile complies |
|---|---|---|
| 1 | No restrictive weight-loss calorie targets for either minor | §4: A and B have physician/verification gates; floors-not-caps rule recorded; no targets computed for minors anywhere in this document |
| 2 | Prioritize growth, development, physical activity | §4/§5: adolescent & child band rules; activity (gym/football) recorded as planning input, not a restriction lever |
| 3 | Assess the 11-year-old's measurements before calculations | §4: B is **BLOCKED** pending re-measurement; paediatric referral flagged if confirmed |
| 4 | Assess mother's requirements independently | §4: C gets her own individualized Stage 1C table; never averaged into the household |
| 5 | Taste as primary planning constraint | §5: spice/cuisine/weekend-special anchors recorded; per-member favorites/dislikes queued as the top later-fill item |
| 6 | One shared family menu, individual portions | §5 service model recorded |
| 7 | No Aadhaar/phone/address/unnecessary identifiers | §Header: labels A/B/C only; nothing identifying collected or stored |

## 7. Missing information

### 7.1 Blocking items — resolution status (updated at approval, 2026-12-04)
1. **B's height/weight verification** — **OPEN; carried as a Stage 1C gate.** B's individualized calculations remain blocked until re-measured values exist (clarification C2). `[Reference]` age-band scaffolding in Stage 1C is not an individualized calculation and is provided.
2. **Household size confirmation** — **RESOLVED:** definitively three members, no fourth (clarification C1); C = mother confirmed.
3. **Professional-assessment gate for the minors** — **RESOLVED as a standing gate (clarifications C3–C4):** A's assessment uses adolescent BMI-for-age references, not adult BMI classes; any intentional weight-management intervention for A or B requires professional assessment before it affects the plan. Stage 1C records the gate; it sets no reduction.

### 7.2 Later-fill (non-blocking; profile can be approved without them)
4. **Per-member favorite dishes (top 5) and dislikes** — the taste-first core; needed before the Stage 1C dish-rotation pools are built. Highest-value later-fill item.
5. **C's activity level** (yoga? walking? household-work load?) — sets her `[Reference]` → `[Individualized]` upgrade.
6. **A's and B's exact training frequency** (sessions/week) — activity-band mapping.
7. **Meal times; school/office tiffin arrangements; who eats together vs separately.**
8. **Kitchen equipment + fridge/freezer/thermometer; budget; shopping pattern** — Stage 1C/2 validators.
9. **Fasting days / eating-out pattern.**
10. **Appendix A household measure calibration** (kappal/ladle → grams) — needed for the Stage 1C calculator, not for profile approval.

## 8. Next gate — approval request

**This profile is submitted for review and approval.** On approval:
- Stage 1C (calculator + per-member requirement tables with `[Reference]`/`[Individualized]` tags) may begin, **subject to the §7.1 blocking items** — B's numbers stay uncomputed until verified; A's energy stays at band-floor values with the physician gate attached.
- Later-fill items (§7.2) can be supplied at any time; the profile is versioned, and nothing in the approved research library is overwritten by intake data.
- **No meal plan will be generated before profile approval.**

---
**Version history:** v1.0 DRAFT compiled 2026-12-04 → **v1.1 APPROVED 2026-12-04** (clarifications C1–C6 recorded above; §1 confirmation item resolved; §4 Member-A screening reframed to adolescent BMI-for-age per C3; §7.1 updated to resolution status).

*Compiled under methodology v1.1 §2.3: missing data → `[Reference]` values with labels, never invented; medical flags add constraints and physician gates, they never block planning of the rest of the household. All research references (docs 01–13, S1–S64, evidence grades, the 12 flagged unresolved claims) remain permanent and unmodified by this document.*