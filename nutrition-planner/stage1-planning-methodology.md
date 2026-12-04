# South Indian Family Nutrition Planner
## Stage 1 — Planning Methodology

| Field | Value |
|---|---|
| Version | **1.1** |
| Date | 2026-12-04 |
| Status | **APPROVED** — Stage 1 gate passed. Review modifications R1–R6 incorporated in v1.1. |
| Meal plan | **NOT generated.** None exists in this document or will exist until later stages. |
| Next gate | Stage 1A begins **only after the user confirms this revised methodology.** |

### Revision history

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-04 | Initial methodology draft submitted for review |
| 1.1 | 2026-12-04 | Review modifications R1–R6 incorporated; Stage 1 marked APPROVED; current Salem/TN price data (retrieved 4 Dec 2026) added as Appendix D seed reference |

### Review modifications (v1.1) — change map

| Mod | Requirement | Where resolved in v1.1 |
|---|---|---|
| **R1** | Taste remains a **primary hard constraint**; nutritional optimization must not fundamentally compromise identity, flavour, texture, or enjoyment of traditional dishes | §1.4 (new priority ladder + conflict-resolution rules); §4.2 (hard-gate language); §5.8 (new — identity attributes, approved toolset, mandatory re-scoring, documented trade-offs); §9.1 (identity check added); §9.5 (new failure mode guarded) |
| **R2** | Rice/dosa/idli/pongal are **legitimate components** of a balanced diet; optimize individual portions, never eliminate familiar foods | §5.5 (expanded staples policy: legitimacy statement, portion calibration, gradual member-specific adjustment only, no removal without family consent); §4.3 (no-go list extended) |
| **R3** | **Reference vs individual** requirements clearly distinguished; adult ICMR values never applied indiscriminately to children/adolescents; account for age, growth, activity, health | §5.3 (new — reference vs individualized definitions, calculation chain, under-19 rules, growth monitoring, infant rules, `[Reference]`/`[Individualized]` labeling); §5.4 Level 2 reworked; §2.3 updated |
| **R4** | Explicit food-safety requirements: refrigeration, storage durations, safe reheating, raw/cooked separation, batch preparation, perishable handling | §7.4 (fully expanded hard gate: cold chain, storage-duration table, reheating rules, separation, batch rules, perishable handling, vulnerable-member rules, hygiene); Module 5 renamed; §9.1 safety gate |
| **R5** | Measurable indicators for taste satisfaction, family acceptance, variety, preparation time, wastage, affordability, nutritional adequacy | §9.4 (replaced — 7 metric families with definitions, measurement method, targets, frequency, plus qualitative pulse) |
| **R6** | Use **actual local Salem prices** wherever possible; never assume one protein is always cheaper; calculate costs from current prices | §3.3 and §6 rewritten (calculated-not-assumed rankings, logging protocol, venue routing); Appendix D (dated seed price table retrieved 4 Dec 2026 + worked cost-per-protein example showing how rankings flip); References extended |

---

## Executive Summary

This document defines *how* we will build a Tamil Nadu–rooted family diet plan — not the plan itself. The core design commitments are:

1. **Taste is a hard constraint.** Every dish must be one a South Indian family already loves. No nutritional optimization may fundamentally compromise the identity, flavour, texture, or enjoyment of traditional dishes; where constraints collide, the priority ladder in §1.4 decides, and taste-identity conflicts are resolved in favour of the food.
2. **Traditional foods stay.** Rice, dosa, idli, pongal and other familiar staples are legitimate components of a balanced diet. We calibrate portions and accompaniments — we never eliminate or replace familiar foods (§5.5).
3. **One shared menu, personalized plates.** The family eats the same food; a per-person portion matrix absorbs differences in age, sex, weight, and activity. Individual additions (an extra egg, milk, a spoon of chutney) handle needs portions can't.
4. **Numbers behind every claim — correctly attributed.** Nutrition is validated against ICMR-NIN standards (RDA 2020, IFCT 2017), with a strict distinction between *reference* requirements and *individualized* member targets (§5.3). Cost is computed from actual logged Salem prices, never assumed (§3.3, §6, Appendix D).
5. **Safety is non-negotiable.** Cold chain, storage durations, reheating, and separation rules are validator-enforced gates, not advice (§7.4).

Each of the ten required sections below includes a **"Why"** block explaining the reasoning behind the major decisions. Sections changed in v1.1 are tagged `(v1.1, R#)`.

---

## 1. Overall Planning Architecture

### 1.1 The pipeline

```
┌────────────────────────────────────────────────────────────────────────┐
│  MODULE 1: FAMILY PROFILE (intake)                                     │
│  Per-member data + household data (budget, market, time, tastes)       │
└──────────────────────────────┬─────────────────────────────────────────┘
                               ▼
┌────────────────────────────────────────────────────────────────────────┐
│  MODULE 2: REQUIREMENT ENGINE                                          │
│  Reference vs individualized targets per member (ICMR-NIN 2020, §5.3)  │
│  Growth floors for children & adolescents; special-condition flags     │
└──────────────────────────────┬─────────────────────────────────────────┘
                               ▼
┌────────────────────────────────────────────────────────────────────────┐
│  MODULE 3: RECIPE LIBRARY (the canonical database)                     │
│  ~150–200 canonicalized Tamil recipes, each with: ingredients in       │
│  household measures, method, yield, servings, cost, nutrition,         │
│  taste scores, identity attributes, regional origin, prep-time class,  │
│  storage/safety notes, version                                         │
└──────────────────────────────┬─────────────────────────────────────────┘
                               ▼
┌────────────────────────────────────────────────────────────────────────┐
│  MODULE 4: WEEKLY PLAN GENERATOR                                       │
│  Assembles 7 days × 5 meals from rotation pools; enforces variety,     │
│  ingredient-reuse efficiency, and prep-time feasibility                │
└──────────────────────────────┬─────────────────────────────────────────┘
                               ▼
┌────────────────────────────────────────────────────────────────────────┐
│  MODULE 5: VALIDATORS (each plan must pass ALL)                        │
│  • Nutrition validator (per person, per day, per week — §5.4)          │
│  • Taste/sensory scorer (hard gate — §4.2, §5.8)                       │
│  • Budget validator (logged Salem prices — §6)                         │
│  • Logistics & Food Safety validator (cook time, cold chain, storage,  │
│    reheating, separation — §7)                                         │
└──────────────────────────────┬─────────────────────────────────────────┘
                               ▼
┌────────────────────────────────────────────────────────────────────────┐
│  MODULE 6: OUTPUT PACK                                                 │
│  Weekly menu grid • Portion matrix (per person per meal) •             │
│  Consolidated shopping list • Prep timeline • Recipe cards •           │
│  Cost report • Satisfaction-metric baseline                            │
└──────────────────────────────┬─────────────────────────────────────────┘
                               ▼
┌────────────────────────────────────────────────────────────────────────┐
│  MODULE 7: PILOT & FEEDBACK LOOP                                       │
│  Cook the plan → family feedback + §9.4 metrics → waste/cost actuals   │
│  → revise recipe library versions → next cycle                         │
└────────────────────────────────────────────────────────────────────────┘
```

### 1.2 Key architectural decisions

**D1 — Shared family menu with a "portion matrix," not separate meals.**
One menu is cooked for everyone; a portion matrix specifies grams/counts per person per meal (e.g., "Father: 1.5 kappal rice + 1 ladle sambar; 10-year-old: 1 kappal + 1 extra egg").
*Why:* Cooking 4–6 separate diets is impossible in a real household and destroys the social ritual of shared meals. Portion adjustment is the only scalable way to serve a 4-year-old, a teenager, and two adults from one pot — and it is exactly the mechanism modification R2 asks us to rely on: portions absorb the differences, familiar food stays on the table.

**D2 — Strict separation of recipe data from plan data.**
Recipes are canonical records (with versions); the weekly plan merely references recipe IDs and portions. Changing a recipe's oil quantity updates every plan that uses it.
*Why:* Enables iteration. When the family rejects a dish or a price jumps, we patch the library, not the plan.

**D3 — Validators are hard gates, not suggestions.**
A plan that fails *any* validator is not shown to the user as "ready." Failures are fixed before presentation.
*Why:* Prevents the classic failure modes of "technically balanced but nobody will eat it," "delicious but over budget," or "safe to cook but impossible in a 45-minute weekday window."

**D4 — The plan is a 4-week rotating cycle, not a 7-day sheet.**
Weeks share a skeleton (e.g., Tuesday sambar, Friday fish) with varying dishes, so the family gets familiarity plus variety, and grocery lists repeat (cheaper, less waste).
*Why:* Pure novelty every week maximizes shopping complexity and waste; pure repetition bores the family. A rotating skeleton with variation hits both.

**D5 — Everything is measured in household units, calibrated once.**
Recipes use kappal/cup/ladle/tbsp/spoon and counts ("1 small onion," "2 sprigs curry leaves"), calibrated against the household's actual vessels during intake.
*Why:* Tamil cooks measure by feel and family vessels. A system that demands gram scales for everything will not survive week two.

### 1.3 What this architecture deliberately is NOT

- Not a weight-loss program. Adults may lose weight *as a side effect* of portion discipline, but no member is placed on a restrictive target without explicit medical need, and no under-18 member ever receives a calorie cap (§5.3).
- Not a meal-kit/subscription model. Everything must be shoppable at a Salem market or supermarket.
- Not a "diabetes menu" by default. Medical diets are handled as constrained variations (§5.6), designed with a doctor's input where required.
- Not a traditional-food-elimination scheme. Staples such as rice, dosa, idli and pongal are permanent menu citizens (§5.5).

### 1.4 Constraint priority and conflict resolution (v1.1, R1)

When constraints collide, they are resolved in this order:

| Priority | Constraint | Never overridden by |
|---|---|---|
| 0 (absolute) | Allergen exclusions; physician-directed medical constraints; food-safety rules (§7.4) | Nothing |
| 1 | **Taste & identity hard gate** — rotation dishes keep family taste score ≥ 4.0; identity attributes protected (§5.8) | Nutrition, budget, convenience |
| 2 | **Nutritional adequacy** — individualized per member (§5.3) | Taste-identity violations |
| 3 | **Budget caps** | Dish-level taste failure |
| 4 | **Convenience / cook time** | All of the above |

Rules:

- A lower-priority constraint is never satisfied by violating a higher-priority one.
- When nutrition (2) collides with taste identity (1), the resolution path is tried in order: **portion adjustment → nutrient-dense addition → same-family registry substitution → recipe change with mandatory re-scoring**. If none passes, the nutritional ideal yields and the trade-off is documented for family (and physician, where relevant) review — never silently forced (§5.8).
- Budget (3) never drags a dish below the taste gate; it selects *within* the compliant pool, cheapest-acceptable first.
- *Why this order:* the project's primary objective is food the family genuinely enjoys — a plan they won't eat fails every other objective too. But safety and nutrition are never discarded either: unresolved conflicts become explicit, documented decisions for the family instead of quiet degradation of the food.

---

## 2. Family Information Required

### 2.1 Per-member intake form (one row per person)

| # | Field | Why we need it |
|---|---|---|
| 1 | Name / role in household | Tracking; kids' scores need ownership |
| 2 | Age (exact, in months if < 2) | Drives ICMR age-band requirement lookup; infant/toddler rules differ completely (§5.3) |
| 3 | Sex | Energy/protein reference values differ (ICMR: 65 kg reference man, 55 kg reference woman) |
| 4 | Height & current weight | **Individualized** target computation (§5.3); flags under/over-weight for doctor discussion |
| 5 | Activity level (sedentary / moderate / heavy, with description: desk job, field work, sports training) | Selects the ICMR activity band for that member's individual target |
| 6 | Growth stage flag (child / adolescent / adult / pregnant / lactating / elderly) | Adolescents and growing children get **floors, never calorie caps**; pregnancy/lactation get ICMR increments (§5.3) |
| 7 | Known medical conditions (diabetes, thyroid, PCOS, anemia, BP, kidney, GI issues…) | Triggers constraint flags and a "consult physician/dietitian" gate; we do not self-prescribe therapeutic diets |
| 8 | Allergies / intolerances (hard exclusions) | Priority-0 hard filter in the recipe generator — non-negotiable |
| 9 | Disliked ingredients/dishes (hard exclusions vs "won't complain but doesn't love") | Keeps the plan inside what the family will actually eat |
| 10 | Favorite dishes (top 5) | Anchors the rotation pools; the plan must feel like "our food" |
| 11 | Spice tolerance (low / medium / high) and oil preference | Sets seasoning targets per dish; the household's palate, not a fitness standard |
| 12 | Dietary pattern (pure veg / eggetarian / non-veg / Jain / vegan mix) | Filters protein sources; a veg-only member needs a B12/iron strategy |
| 13 | Eating times & where they eat (home / school tiffin / office tiffin) | Determines meal timing, tiffin-friendly dishes, cold-chain needs (§7.4) |
| 14 | Eating-out / festival / fasting days (e.g., monthly fasts, Friday fasts) | Planned around, not fought against |

### 2.2 Household-level intake

| # | Field | Why we need it |
|---|---|---|
| 1 | Weekly & monthly food budget (groceries only, or all-inclusive?) | Hard constraint for the budget validator |
| 2 | Shopping pattern: which markets/supermarkets, how often, transport | Price-log design and shopping-list routing (Salem venues, §3.3) |
| 3 | Who cooks, and how many minutes per weekday meal / weekend meal | Prep-time validator; dictates batch and semi-homemade choices |
| 4 | Kitchen equipment (gas/electric/induction, number of burners, pressure cooker size, mixer/grinder, microwave, fridge size **with freezer?**, fridge thermometer?) | Determines feasible recipes, batch sizes, and cold-chain setup (§7.4) |
| 5 | Number of family meals eaten at home per day (some members may skip breakfast at home) | Adjusts portion matrix and totals |
| 6 | Current typical week's menu (as-is snapshot) | Baseline: what we're improving from; reveals hidden costs and gaps |
| 7 | Any supplements/medications tied to food (iron, calcium, thyroid meds timing) | Interaction and timing notes; physician-directed items are preserved, never replaced |

### 2.3 Handling incomplete or sensitive data (v1.1, R3)

- If weight/height or medical data are missing, we proceed with **ICMR reference values only**, and every affected number is labeled `[Reference]` (definition and rules in §5.3). Plans are re-run as individualized targets once real data arrives.
- Medical conditions never block planning; they add constraints and a standing note that a physician/dietitian should confirm anything therapeutic.
- Children and adolescents: we **never** set energy targets below ICMR age-band allowances, never apply adult reference values to under-19s, and never present weight-loss goals for anyone under 18 without a doctor's involvement.

**Why this section exists:** The entire downstream engine is only as good as the intake data. Every field maps to a specific validator input (§5, §6, §7); nothing is collected "just in case." Collecting taste data (items 9–11) as rigorously as nutrition data is what keeps this plan delicious instead of merely correct — and the height/weight/activity fields are what let us compute *individual* rather than reference requirements (§5.3, R3).

---

## 3. Food Research Methodology

### 3.1 Recipe canonization standard

Every recipe entering the library gets a canonical record:

| Field | Content |
|---|---|
| Recipe ID | e.g., `TN-SMB-001` (Tamil Nadu – Sambar – serial) |
| Name (Tamil + English) | sambar / kozhambu — both names, as the family says them |
| Regional origin | Home-style TN general; Chettinad; Kongu Nadu (Salem's home region — millets, groundnut, country preparations); Chola/Kaveri delta; coastal (Nagercoil–Chennai fish cuisine); Iyer/Iyengar; Tamil Muslim (e.g., Dindigul-style); hill/tribal millet belts (Yelagiri/Yercaud side) |
| Meal class | breakfast / mid-morning / lunch main / lunch side / dinner / evening |
| Sub-class | idli-dosa batters, poriyal, kootu, kuzhambu, sambar, rasam, podi, thokku, pickle, payasam, etc. |
| Ingredients | exact quantities in household measures + gram equivalents; oil flagged separately |
| Method | numbered steps with times and doneness cues |
| Yield & serving | total weight/volume → servings at a defined ladle size |
| **Identity attributes** (v1.1, R1) | the non-negotiable character markers of the dish (e.g., sambar = tamarind tang + roasted sambar-podi aroma; pongal = ghee-roast aroma + pepper-cummin heat) — protected by §5.8 |
| Taste profile | scores per §4 rubric |
| Nutrition | computed per §5 |
| Cost | computed per §6 |
| Prep class | quick (<20 min) / medium (20–45) / weekend (45+) / batch (make-once-use-many) |
| Storage & safety notes (v1.1, R4) | shelf life, reheating rule, cooling requirement per §7.4 table; what leftovers become next day (e.g., leftover sambar → thattu/kanji base) |
| Version | v1.0, v1.1… with change log |

### 3.2 Building the library (target: 150–200 recipes)

Sourcing order (each source is captured into the canonical format above):

1. **The family's own recipes first** — interviewed/cook-along capture of what currently works. This is both the taste baseline and the emotional anchor.
2. **Verified Tamil home-cooking sources** — established TN cookbooks and trusted regional home-cook documentation, cross-checked against at least one family-tested variant for ambiguous steps.
3. **Regional expansion set** — deliberately sampled from each regional cuisine in §3.1 so the week's variety isn't all one flavor profile (e.g., a Kongu week gets jonna rotti and a millet preparation; a coastal week gets meen kuzhambu and nethili fry).
4. **Seasonal & festival additions** — ellu neer/sesame-season items, mango preparations, seasonal greens; festival dishes are optional slots, not core.

Every recipe is **trial-cooked at least once** before it can score taste points and enter rotation pools. Library size math: ~5 breakfast bases × several variants, ~10 lunch mains, ~12 sides (kootu/poriyal/kuzhambu), ~4 sambar/rasam variants, proteins (chicken/fish/egg) across preparations, snacks, curd/payasam/accompaniments — reachable within 150–200 without bloat.

### 3.3 Salem market intelligence layer (v1.1, R6)

- **Weekly price log** (template: Appendix D.4): every recurring ingredient recorded with **date, venue, unit price, season/quality notes**. Venues = the household's actual shopping spots: local vendors and shops, weekly shandy (Salem district has 5 wholesale mandis/market committees; the wholesale vegetable market runs roughly 5:00–13:30), supermarkets, and cooperative/Amudham channels where subsidised staples are stocked (e.g., rice/dal intervention sales reported across TN in Oct 2026 — availability must be re-confirmed before routing purchases there).
- **Planning prices = median of the last 4 logged entries** per item. An item with no fresh log entry is excluded from auto-substitution — we do not plan on stale prices.
- **Protein rankings are calculated, never assumed.** No protein is permanently "cheap" or "expensive." A cost-per-100 g-protein table is recomputed monthly from the current log (worked example: Appendix D.3). The market proves the point within weeks: Namakkal-zone egg farmgate price fell ₹6.70 → ₹5.40/piece (~20%) in about two weeks in Nov 2026, while TN toor-dal wholesale rose ₹126 → ~₹150/kg between Sep and Oct 2026. Any fixed assumption about which protein is cheapest would have been wrong inside a month.
- **Seasonal produce calendar for TN/Salem** drives vegetable choices and cost. Salem's own belts (Mecheri, Omalur, Attur, Thalaivasal, Edappadi, Sankari, Yercaud foothills) supply tomato, small onion, brinjal, drumstick, gourds and tropical greens; Salem district is known for mango, tapioca, tomato and small-onion production — seasonality here is an advantage we exploit in menu design.
- **Seed reference data:** dated public-source Salem/TN prices retrieved **4 Dec 2026** are embedded in Appendix D purely to seed and sanity-check the cost model until the household's own log supersedes them.

### 3.4 Variety & reuse rules (enforced by the plan generator)

- **No identical dish twice within 3 days** in the same meal slot; no identical *protein* two days running.
- **Ingredient reuse matrix**: each weekly ingredient must appear in ≥ 2 dishes (e.g., one tamarind extraction feeds sambar + rasam + a kuzhambu; one onion-tomato masala base fans out into 3 gravies; leftover sambar → next-morning thattu/kanji base). Target: ≤ 35–40 distinct ingredients for a full week.
- **Flavor-progression rule within a day**: meals move across textures and flavor profiles (soft breakfast → spiced lunch → light dinner), not the same profile five times.

**Why:** Research that isn't canonized can't be validated; prices that aren't logged can't be optimized — and prices that are *assumed* can't be trusted at all (R6); variety that isn't rule-enforced decays into "same three dishes forever" by week two.

---

## 4. Taste Optimization Methodology

### 4.1 The flavor framework (what we optimize, explicitly)

South Indian palates are trained on **balance across the six tastes (ruchira)** — sweet (madhurya), sour (samlyam/amlu), salty (lavana), pungent (katu), astringent (kashaya), bitter (tuvida) — plus three physical dimensions: **aroma, texture, and heat**. Every recipe is scored against this framework:

| Dimension | What we check | Traditional levers |
|---|---|---|
| Taste balance | All six tastes present/appropriate for the dish class | Tamarind, curd, jaggery (tiny amounts in sambar/kootu), salt, astringency from raw mango/wood-apple, bitterness from bitter gourd handled by tempering |
| Aroma | Tempering (tadka/uppu) done right | Mustard seeds, cumin, fenugreek, asafoetida, **curry leaves added to hot oil**, roasted dhal, garlic tempering; freshly crushed pepper/whole spices over pre-ground powder where it matters |
| Texture | Contrast within and across the meal | Crisp (appalam, podi vada, roast interfaces), soft (idli, koozh), grainy (kootu with coarse podi), whole (whole dal in sambar) |
| Spice balance | Heat level matched to the household's tolerance (intake field 11) | Per-dish heat dial: full / medium / mild versions of the same recipe kept in the library |
| Umami depth | Savory depth without extra fat | Tamarind, tomato, sun-dried/fermented items, well-browned onion masala, fish/meat stocks, podi |
| Familiarity | "Tastes like home" | Regional-origin tagging; the family's own recipes weighted into the rotation |

### 4.2 The taste scoring rubric (family-tested, 1–5 each) (v1.1, R1)

Each trial-cooked recipe is scored by the **family tasting panel** (all available members, including kids):

1. Flavour (overall deliciousness) — weight ×3
2. Aroma — ×2
3. Texture — ×2
4. Spice balance (fit to household tolerance) — ×2
5. Familiarity ("this is our food") — ×2
6. Would you eat it again voluntarily? — ×3 (the single strongest acceptance signal)

**Thresholds:** weighted score ≥ 4.0 → enters rotation pools. 3.0–3.9 → revision candidate (fix and re-test). < 3.0 → retired or reassigned to a "special occasion" slot. The plan generator only draws from recipes scoring ≥ 4.0 in the *last* test.

**Taste is a hard constraint (R1):** a recipe below threshold never enters rotation *regardless of its nutritional merit*, and any nutrition-driven change to a recipe must survive re-scoring under §5.8 before it stays changed.

**Why this rubric:** "Would you eat it again" separates polite acceptance from genuine enjoyment — and taste is the project's primary objective, so it carries the highest weight, explicitly above any calorie consideration.

### 4.3 Calorie reduction that preserves the dish's character

The rule: **reduce fat quantity and energy density, never flavor compounds or the eating experience.** Techniques, in order of preference:

1. **Tadka-first technique.** Temper whole spices in 1–2 tsp oil instead of 3–4 tbsp; aromatic compounds bloom in small fat quantities. The dish still *smells and tastes* tempered — it just carries less oil.
2. **Onion-tomato masala body.** Build gravies (kuzhambu, chicken/fish masala) on browned onion-tomato base instead of oil volume. Depth comes from browning (Maillard), not fat.
3. **Measured oil discipline.** One calibrated oil spoon per cooking session, logged as an ingredient. Household default ceilings: ~2–3 tsp per serving of curry-based dish, ~1 tsp per poriyal serving — then tuned to taste, not to dogma.
4. **Finishing fat instead of cooking fat.** 5–10 g ghee/nalla ennai drizzled over the *served* portion (pongal, kanji, idli) delivers more satisfaction per calorie than the same fat absorbed during cooking.
5. **Roast/steam instead of shallow-fry** for poriyals and vada-style items where the dish tolerates it; where it doesn't (medu vada, poori), the dish stays as-is but moves to an occasional slot — we do not deep-fry daily and we do not fake fried foods.
6. **Non-stick + pressure cookers** do the work oil used to do (no sticking, less needed fat; tender meat/legumes with less oil).
7. **Flavor boosters that are calorie-cheap:** fresh coriander, lime, roasted podi, curry-leaf crush, tamarind water, freshly roasted sambar powder, asafoetida in tempering.
8. **Portion geometry.** Rice is *one measured kappal* with generous curries/vegetables around it; the plate fills with volume (kootu, poriyal, thokku, curd, salad) before rice. Satiety per calorie rises without anyone feeling they got the "small plate."
9. **Sweetness and salt moderation** in payasam, chutney, and pickles over time (10–15% reductions across a cycle, re-tasted — gradual, never abrupt).

**Explicit no-go list (per project directive and R1/R2):**

- No oats-for-rice swaps; no protein pancakes-for-dosa; no tasteless "fitness" recreations.
- No artificial sweeteners in traditional dishes by default.
- **No elimination — and no automatic reduction — of beloved traditional staples (rice, dosa, idli, pongal, kanji) from the family menu.** Portions may be calibrated; familiarity never disappears (§5.5).
- No substitution that silently removes a named family favorite.

**Why these work:** Flavor in Tamil cooking lives in tempering, souring agents, roasted spice powders, and browning — all of which function at low fat. The calorie density of traditional meals comes mostly from (a) oil volume, (b) rice quantity, and (c) fried daily items. Attacking those three targets the calories while leaving the dish's identity intact.

### 4.4 Taste QA loop

Every recipe change → re-taste within the same week → score update → version bump. After each pilot week, the family panel re-scores the week's dishes and the two lowest and two highest scorers get attention (fix the low ones, learn from the high ones).

---

## 5. Nutritional Calculation Methodology

### 5.1 Data sources (hierarchy)

1. **IFCT 2017 (ICMR-NIN, *Indian Food Composition Tables 2017*)** — primary source: 528 key Indian foods × 151 components, regional composites including South Indian foods, values for raw foods. Used for all staples, dals, vegetables, oils, millets, meat/fish/egg/milk basics.
2. **Brand labels / FSSAI declarations** — for packaged items (podi powders, ready mixes, beverages).
3. **USDA FoodData Central / other published tables** — fallback only for IFCT gaps, flagged as lower-confidence in the audit trail.
4. **Household calibration** — for measures (kappal → grams for *this family's* rice variety, ladle → ml).

### 5.2 Computation chain

```
Ingredient (IFCT value per 100 g raw)
  × quantity in grams (from household-measure calibration)
  → per-recipe totals (energy, protein, carb, fat, fibre, key micros)
  ÷ yield/servings
  → per-serving nutrition  ──► stored on the recipe record
```

Cooking losses (vitamin C in cooked vegetables, folate) are handled with standard retention factors applied conservatively; oil is always accounted (it is the most commonly under-counted item in Indian meal audits).

### 5.3 Individualized requirements — reference vs individual values (v1.1, R3)

**Definitions.**

- **Reference requirements** are population averages: ICMR-NIN RDA/EAR 2020 values by age band, sex, and activity band, computed on *reference* body weights (65 kg man, 55 kg woman). Uses: household-level planning, setting floors, and filling gaps when intake data is incomplete — always labeled `[Reference]`.
- **Individual requirements** are member-specific, computed from the member's actual data: age, sex, current weight/height, growth stage, activity description, and health status. Anything presented as a member's target is labeled `[Individualized]`.

**Individualization chain (adults; adolescents 12+ with complete data):**

1. BMR from a validated equation (ICMR-NIN / FAO-WHO-UNU pattern equations, with Mifflin-St Jeor as cross-check) using the member's **actual** body weight — never the reference weight.
2. × activity factor mapped from the intake activity description to the ICMR band (sedentary / moderate / heavy).
3. Protein: 0.83 g/kg/day (ICMR-NIN 2020 RDA) × **actual** body weight; EAR 0.66 g/kg/day known as the floor; growth-stage and pregnancy/lactation increments added per ICMR.
4. Cross-check the result against the ICMR age-band table. A large divergence triggers a data review — not automatic acceptance of either number.

**Children and adolescents (under 19) — special rules (R3):**

- **Adult reference energy values (2110 / 1660 kcal etc.) are never applied to anyone under 19.** ICMR paediatric age-band allowances — which already embed growth increments — govern instead.
- Growing members get **floors, not caps**: they may eat above reference values, and an adolescent in sports/training receives an activity uplift from the intake description.
- **Growth monitoring:** monthly weight/height trajectory checked against ICMR/ICDS growth references (and WHO Child Growth Standards as cross-check); sustained deviation is flagged for pediatric review — the plan adjusts food, not the child's growth.

**Infants and toddlers:** 0–6 months — exclusive breastfeeding; the planner introduces no foods. 6–24 months — family-compatible complementary options (iron-rich first foods, age-appropriate textures) designed under pediatric guidance, woven into the family menu rather than cooked separately where possible.

**Health considerations:** conditions from intake adjust targets only within clinically appropriate ranges; anything therapeutic requires physician/dietitian confirmation (§5.6). The planner never overrides medical instructions.

**Labeling & audit rule:** every requirement number shown to the family carries a `[Reference]` or `[Individualized]` tag plus its input data. Incomplete data → reference fallback, explicitly stated (§2.3).

**Why:** A 14-year-old athlete, a 6-year-old, and a sedentary 65-year-old share nothing except being "Indian." Adult ICMR values applied indiscriminately would underfeed growth or mis-set every target; reference values are planning scaffolding, while individual values — computed from real age, growth, activity, and health data — are what each person's plate is actually checked against.

### 5.4 Validation levels (all must pass) (v1.1, R3)

**Level 1 — Per meal slot (daily shape).**
Approximate energy distribution across the day: breakfast ~20–25%, mid-morning ~10%, lunch ~30–35%, evening ~10%, dinner ~25–30% (tuned to each member's schedule). Every main meal contains an explicit protein source; mid-morning/evening slots rotate light-but-substantive items (rasam soup-style, buttermilk + banana, podi with curd, sprouts/ellu items).

**Level 2 — Per person, per day (the core check).**
Compare each member's portion-matrix total against their **individualized target (§5.3)** when data permits, otherwise against `[Reference]` ICMR age-band values — with the tag shown in the output. Reference anchors for adult planning (ICMR-NIN 2020; reference body weights): men — sedentary 2110 kcal, moderate 2710, heavy 3470; women — 1660 / 2130 / 2720; protein RDA 0.83 g/kg/day. Rules:

- Adults: individual target per §5.3. If a weight-management goal exists (and only with a doctor's awareness for anyone with a medical condition), a *modest* deficit applies to adults only — never below ~1500 kcal (women) / ~1800 kcal (men) without clinical supervision.
- **Children & adolescents: ICMR paediatric age-band allowances with growth increments; floors, never caps; adult reference values never applied** (§5.3).
- Pregnancy/lactation: ICMR increments added to the individual member's target; no weight goals by default.

**Level 3 — Per week (pattern quality).**

- **Micronutrient coverage:** iron (women, adolescents), calcium (children, pregnancy), vitamin A & C (daily produce), B12 (non-veg members fine; pure-veg members get an explicit strategy — dairy, fortified foods, or physician-guided supplement), zinc.
- **Fibre:** adult target in the region of 40 g/day (ICMR-NIN guidance), scaled for children; built from whole dals, vegetables, fruit, and sensible staple choices — by portion and accompaniment, never by grain replacement (§5.5).
- **Protein quality:** cereal + legume pairing across the day (rice+sambhar, idli+sambar, dosa+chutney-with-dal) to complement amino acid profiles; weekly animal-protein frequency appropriate to each member's dietary pattern.
- **Fat quality:** oil variety across the week (groundnut/sesame/mustard as the household uses; minimal reused oil), ghee capped, fried items ≤ 1–2 slots/week per person.
- **Sugar & salt:** payasam/sweetened items as occasional slots; salt tuned so pickles/podi/thespvda are counted in the daily total (targets within WHO/ICMR-consistent limits, adjusted for hot-climate sweating with physician input where relevant).

**Level 4 — Household pass.** Every member passes Levels 1–3 on the *same* menu via their portion-matrix row. A plan where one member only passes by eating a separately cooked dish fails — unless that addition is a standing individual item approved in intake (daily egg, glass of milk).

### 5.5 Rice and traditional-staples policy (v1.1, R2 — strengthened)

- **Traditional foods are legitimate.** Rice, dosa, idli, pongal, kanji, koozh, puttu, appam and other familiar Tamil foods are valid components of a nutritionally balanced diet. The planner's job is **portion calibration, accompaniment balance, and cooking-fat discipline — not elimination or replacement** of familiar foods.
- **Rice is never replaced as a staple** (§4.3 no-go list). Portion policy: measured kappal per member per meal by age/activity band; larger lunch, lighter dinner by design; high-volume accompaniments (kootu, poriyal, thokku, curd, salad, sambar) provide satiety around the rice.
- **Energy adjustments, if any** (adults only, with a stated goal and doctor awareness where a condition exists): gradual — ≤ ~10% per cycle — achieved first through portion geometry and accompaniment swaps. Familiar food stays on the table throughout; nobody eats a "restricted" menu.
- **Millets** (Kongu tradition: jonna, ragi) appear as *optional additions and rotations* (jonna rotti, ragi mudade, koozh) — never as mandatory rice replacements.
- **No staple is removed from the family menu** without explicit family consent recorded at intake.

**Why:** R2 is a correction the food itself demands: these staples are the cultural and sensory centre of the meals. A "balanced" plan that removes them will be rejected by the family and by us — portion and accompaniment discipline achieves the nutritional goal while the menu still looks and feels like home.

### 5.6 Medical-condition handling

Conditions from intake create **constraint flags** (e.g., diabetes → low-GI choices *within the same dish family* — parboiled-rice portions, more fibre, no daily sugary payasam slots, fruit timing; anemia → iron-rich pairings + vitamin-C-with-iron meals; thyroid/PCOS → iodine and weight considerations). All therapeutic decisions are marked "confirm with physician/dietitian," and the planner never overrides a doctor's instruction — it works inside it.

### 5.7 Tooling & audit

A small script/spreadsheet calculator (built in Stage 1C) takes recipe records → per-serving nutrition → daily/weekly member reports, with an audit trail showing every data source, every retention factor, and the `[Reference]`/`[Individualized]` tag of every target. Numbers shown to the family are reproducible from the recipe library.

### 5.8 Taste constraint on nutritional adjustments (v1.1, R1)

Nutritional validators may only propose adjustments that satisfy all of the following:

1. **Identity preservation.** Each recipe records *identity attributes* (§3.1) — its non-negotiable character markers. An adjustment that alters them is not an adjustment; it is a different dish.
2. **Approved toolset only.** Adjustments come from the §4.3 flavour-first ladder (oil-quantity discipline, portion geometry, nutrient-dense additions, registry substitutions) — never from recipe reinvention.
3. **Mandatory re-scoring.** Any changed recipe is re-tasted and re-scored within the same week; if the weighted score drops below 4.0, the change is **rejected and reverted**.
4. **Documented trade-offs.** If no taste-preserving adjustment can close a nutritional gap, the gap is logged with options for family (and physician) review — never silently forced through.

**Why:** This codifies modification R1 in enforceable form. Nutrition optimization may never fundamentally compromise the identity, flavour, texture, or enjoyment of traditional dishes: where the two collide, taste wins the identity, and nutrition is pursued through portions, additions, and substitutions that keep the dish itself intact.

---

## 6. Budget Optimization

### 6.1 Cost model (v1.1, R6)

- **Ingredient cost database:** every ingredient carries a cost record (₹/kg, ₹/litre, ₹/piece) **sourced from the household's weekly Salem price log** (§3.3, Appendix D.4). Each ingredient can map to multiple venues (local vendor / supermarket / shandy / cooperative-Amudham); the shopping list routes each item to the cheapest reliable venue based on logged data.
- **Planning prices** are the median of the last 4 logged entries per item; stale/missing data excludes an item from auto-substitution. Appendix D's dated seed table (retrieved 4 Dec 2026) is used only until the household's log takes over.
- **Recipe cost** = Σ (ingredient cost × quantity used). **Cost per serving** = recipe cost ÷ servings. **Protein cost** = recipe cost ÷ grams of protein per serving — computed on *edible-portion* cost (cleaned fish, bone-in chicken yields), because that is the honest comparison.
- **Batch/shared-cost allocation:** batch items (idli batter, tamarind extraction, onion-tomato base) are costed once and allocated across the dishes that consume them.

### 6.2 Targets and tracking

| Metric | How it's controlled |
|---|---|
| Daily household spend | Plan generator reports it; validator compares against budget/7 (weekend-vs-weekday weighted) |
| Weekly grocery bill | Consolidated shopping list with venue routing; projected vs actual logged after shopping |
| Monthly projection | 4-week cycle cost × rolling average; inflation flags when the price log shows > 10% moves |
| Cost per serving & per person per day | Tracked per dish; expensive dishes get portion-scaled or rotated to less frequent slots rather than deleted |
| Protein cost efficiency | Monthly computed ₹/100 g-protein table (§3.3, Appendix D.3) — rankings are **calculated from current prices every month, never assumed**; taste and dietary-pattern eligibility always govern which proteins are even candidates |
| Ingredient utilization / waste | Whole-ingredient rules (below) + weekly waste audit (peelings, leftovers, unsold produce) |

### 6.3 Optimization levers (in priority order)

1. **Seasonal produce first** — menu vegetables follow what's cheap and in season in Salem this week (price-log driven; Salem's own growing belts make seasonal greens notably cheap — e.g., Dec 2026 retail: spinach/amaranth ₹11–13/kg, pumpkin ₹23–27/kg).
2. **Protein mix from the computed ranking** (v1.1, R6) — the monthly ₹/100 g-protein table decides which proteins anchor the daily backbone and which take planned slots. Rankings **can flip**: at Dec 2026 Salem prices eggs (~₹5.50/piece) sit near sardines on protein cost, while in Nov 2026 Namakkal egg farmgate prices fell ~20% in two weeks and dal wholesale rose ~19% over Sep–Oct. No protein is assumed cheap or expensive; the log decides.
3. **Bulk staples** — rice, dals, oil, and spices bought monthly in larger packs from the cheapest reliable venue (including cooperative/Amudham channels where subsidised staples are currently stocked — re-verified each month); weekly lists cover perishables only.
4. **Whole-ingredient utilization** — coriander stems into sambar, edible tops where applicable, fish heads/bones for rasam or stock, leftover sambar → next-day kanji/thatthu base, day-2 idli batter adaptations, stale appalam reused.
5. **Leftover design, not leftover guilt** — the plan intentionally includes one or two "planned-over" meals (dinner portions becoming next-day tiffin) so nothing is thrown away.
6. **Anti-waste shopping discipline** — the list is derived from the plan (nothing impulse-bought); the weekly waste audit feeds next cycle's quantities.
7. **Convenience trade-offs made explicit** — ready mixes/powders are flagged with their ₹/serving premium vs homemade podi/masala; the family decides knowingly.

### 6.4 How optimization actually runs

We do **not** run a formal linear-programming solver. The generator picks from pre-validated rotation pools (taste ≥ 4.0, nutrition-passing variants exist), biased by the current cost-per-serving and the monthly protein-cost table; the budget validator then checks the assembled week against the cap. If over budget, compliant swaps (from the §8 registry, price-aware) are applied automatically and re-validated.
*Why:* A full solver over real cooking is brittle and opaque; pool-biasing + validation achieves most of the savings with decisions the family can understand and veto.

**Why logged prices instead of assumed prices (R6):** Grocery prices in Tamil Nadu move weekly and venue-to-venue — the Nov 2026 egg crash and the Sep–Oct dal climb both happened inside eight weeks. A methodology that hard-codes or assumes prices rots within a month; logged, dated, median-filtered prices keep the economics honest and let us show the family real savings.

---

## 7. Meal Preparation Strategy

### 7.1 The weekly cooking rhythm

| Slot | Approach |
|---|---|
| **Sunday (batch day, ~2–3 h)** | Idli/dosa batter start (fermentation is climate-assisted in Salem heat); bulk tamarind extraction & portion-freezing; onion-chili paste base; sambar-podi/podi stock items batch-roasted; one protein prep (cleaned, marinated, portioned for the week's slots); freezable bases (kootu base, rasam base). All batch items cooled, labeled, stored per §7.4. |
| **Weekday mornings (~20–35 min)** | Breakfast runs on batters/soaked items + one quick side (fresh-ground chutney — 3 min in mixer; pickle from fridge); tiffin packing per intake schedule with cold-chain rules (§7.4f/g). |
| **Weekday lunch (~45–60 min)** | Parallel workflow: pressure cooker 1 (rice) + cooker 2 (sambar or kootu) + tawa (poriyal) + tadka station; the shared masala base does the heavy lifting. |
| **Weekday evenings (~30–45 min)** | Lighter: batter leftovers (thattu, pongal), koozh, one-dish meals; protein slots per plan. |
| **Weekend flexible** | Slower dishes allowed here by design (Chettinad gravies, payasam, fried items) — ambitious dishes live on Sat/Sun. |

### 7.2 The "fan-out base" principle

A small set of bases serves many dishes, cutting daily cook time and shopping complexity:

- **Onion-tomato masala base** → chicken masala, fish masala, veg kuzhambu, paruppu uzhunnu base
- **Sambar base** (tamarind + dal + sambar powder + veg) → classic sambar; a spoon fried in mustard/curry leaf → thattu/kanji next morning
- **Rasam base** (tamarind + toor + rasam podi) → regular rasam, pepper-rasam variant, milagu rasam for cold days
- **Curd** → kalamma kulambu base, majjiga, mor kuzhambu, sides, marinade
- **Freshly ground chutney (daily, 3 min)** → coconut-based variants rotate by day so chutney never feels repetitive

### 7.3 Semi-homemade rules

Paste-making (onion-chili, tamarind, coconut) is batched weekly; *grinding of spices and fresh chutneys stays daily*, because aroma is the first thing semi-homemade convenience destroys. Roasted podi is made at home in batches; buying finished podi is allowed only as a logged cost-premium fallback.

### 7.4 Food safety requirements (hard gate) (v1.1, R4)

Food safety is a **validated gate**: a plan that cannot be safely stored, transported, and reheated in this household is not publishable. Defaults below follow WHO "Five Keys to Safer Food," FSSAI guidance, and standard cold-chain practice, and are verified against the household's actual fridge during the pilot (thermometer check at intake).

**a. Refrigeration & cold chain.** Fridge ≤ 4–5 °C; freezer ≤ −18 °C; a standalone fridge thermometer is placed at intake and checked monthly. Cooked food cools in shallow containers and reaches the fridge **within 2 hours of cooking** (ideally within 1). The danger zone is 5–60 °C — transit time is minimized. Shopping and tiffin transport use insulated bags with ice packs (mandatory in Salem's hot months; always for dairy, rice, meat, fish, and cooked-item tiffins).

**b. Storage durations (household defaults; table below).** First-in-first-out; every container labeled with contents + date; weekly fridge audit; **"when in doubt, throw it out"** — spoiled food is never taste-tested to "check."

| Item | Refrigerated (≤4–5 °C) | Freezer (≤ −18 °C) | Reheating rule |
|---|---|---|---|
| Cooked rice / rice dishes | 3–4 days | 1–2 months | Reheat **once**, piping hot (≥ 74 °C); overnight-at-room-temperature rice → discard |
| Sambar / kootu / veg kuzhambu | 3–4 days | 1–2 months | Rolling boil |
| Rasam | 3–4 days | — | Boil |
| Cooked dals / legumes | 3–4 days | 1–2 months | Boil |
| Curd-based sides (mor, majjiga items) | 2–3 days | not recommended | Serve cool/room temp |
| Coconut chutney | 1 day (hot climate) | not recommended | Best fresh |
| Non-coconut chutneys / thuvayal | 2 days | — | Room temp |
| Cooked meat / fish curry | 2–3 days | 1–2 months | Boil once |
| Raw marinated meat / fish | same day–next day | freeze same day | Cook from thawed, thoroughly |
| Raw fish / prawns | same day | freeze same day if not same-day cook | Cook thoroughly |
| Eggs (in shell) | to label date (~3 weeks) | — | Cook until firm |
| Idli / dosa batter | 2–3 days (fridge slows fermentation) | — | Use within window; discard on off-smell |
| Cooked kanji / porridge | 2 days | — | Boil |
| Cut fruit | same day | — | — |
| Pickles (oil-assisted) | months (per recipe) | — | Clean, dry spoon only |

**c. Safe reheating.** Liquids (sambar, rasam, kootu, dal) go to a **rolling boil**. Rice-based dishes reheat **once only**, piping hot throughout (≥ 74 °C). Portion from the cold container and reheat only what will be eaten — the container never cycles in and out of heat. Reheated food is never left warm at room temperature.

**d. Raw & cooked separation.** Dedicated board + knife for raw meat/fish vs vegetables/ready-to-eat items (or a thorough hot soapy wash between uses). Fridge hierarchy: cooked/ready-to-eat on upper shelves; raw meat/fish in sealed containers on the bottom shelf. Hands washed before cooking and after handling raw items; separate cloths for produce and meat.

**e. Batch preparation.** Batches cool in shallow portions within 2 hours; label and date; freeze in meal-size portions the same day if not used inside the fridge window. For a batch eaten across several days, the first day's portion is set aside *before* the container begins any reheat/cool cycles; each portion is reheated only once.

**f. Perishable handling.** Fish, meat, and eggs are bought last on shopping trips or carried with cold transport and reach the fridge **within 30 minutes of coming home**; they are cooked the same day or frozen the same day. Produce is washed in potable water before storage (boiled-and-cooled or filtered water for infants and immunocompromised members). Eggs are refrigerated and used within label dates. Curd and milk live at the back of the fridge (coldest spot), never in door racks.

**g. Vulnerable-member rules (stricter).** For children under 5, elderly members, pregnant members, and anyone immunocompromised: no room-temperature rice older than the same day; eggs fully cooked (no runny); strict ice-pack tiffins; reheated leftovers only when they pass the boil/steam test.

**h. Water & hygiene.** Potable water for cooking, washing, and ice. Tiffin boxes and fermentation vessels (poori/kal chatti) washed and sun-dried daily. Salem's heat accelerates both fermentation and spoilage — batters and fermented items get smell/appearance checks before use; anything off is discarded, not corrected.

**Why:** Modification R4 requires explicit coverage — and this household's reality (hot climate, same-day fresh fish runs, overnight batter fermentation, tiffin culture, batch cooking) makes cold chain, storage durations, and reheating discipline the most common real-world failure points. These rules are validator-enforced (§9.1), not advisory.

### 7.5 Equipment fit

The plan is generated against the household's actual equipment (intake §2.2 #4): burner count caps parallel dishes per meal; pressure-cooker size caps batch sizes; no-freezer households get a no-freezer variant of the batch plan (smaller batches, higher frequency); fridge capacity is checked against the storage table in §7.4b.

**Why:** The best-designed menu dies if it can't be cooked in the family's real kitchen in real time — and stored safely afterwards. Time, burners, equipment, and the cold chain are constraints in the validator, exactly like budget and nutrition.

---

## 8. Ingredient Substitution Framework

### 8.1 Substitution classes

| Class | Examples of allowed swaps | Notes |
|---|---|---|
| **Seasonal vegetable swap** | Within the same dish role (a poriyal vegetable ↔ another in-season poriyal vegetable; kootu dal-veg pairings) | Driven by the Salem price log; taste-role match required |
| **Protein swap** | Chicken ↔ egg ↔ fish ↔ paneer/soy (where pattern allows); dal ↔ dal within sambar/kootu roles | Conversion ratios defined per dish (e.g., fish-in-kuzhambu vs chicken-in-kuzhambu cooking-time differences); eligibility gated by dietary pattern; price-awareness per §6 |
| **Oil swap** | Groundnut ↔ sesame ↔ sunflower (household preference + logged price) | Nutrition delta logged; quantity rules govern, not oil vilification |
| **Dairy swap** | Curd ↔ buttermilk ↔ milk in drink/side roles | Calcium/protein deltas tracked |
| **Convenience swap** | Fresh paste ↔ batched paste; homemade podi ↔ quality store-bought (logged premium) | Explicit cost & aroma trade-off stated |
| **Fortification addition** | Adding a nutrient-dense item to fix a validator gap (groundnut/sesame into chutney, milk into payasam, egg-topping) | Additions preferred over ingredient removals; additions must pass the taste gate (§5.8) |

### 8.2 Decision hierarchy for any substitution (checked in order)

1. **Safety/allergen** — hard veto if it breaks an intake exclusion.
2. **Taste-role match** — the substitute must play the same role in the dish (souring agent, thickener, protein anchor). A swap that changes the dish's identity is not a substitution; it's a different recipe (§5.8).
3. **Nutrition equivalence** — protein/iron/calcium contribution must be equal or better, or the loss must be compensated elsewhere in the day (compensation rule, §5.4 Level 3).
4. **Cost delta** — cheaper or neutral substitutions are auto-preferred *per the current logged prices*; costlier ones require validator headroom.
5. **Availability in Salem** — only what the household's actual markets reliably stock.

### 8.3 Impact tagging & registry

Every documented substitution pair carries tags: `taste-neutral` / `taste-altering` / `nutrition-upgrade` / `nutrition-downgrade` (downgrades require a named compensation). The **substitution registry** grows through the pilot: each approved swap — with ratio, dish examples, and family verdict — becomes a reusable asset. The registry is the only source the auto-swapper (§6.4) may draw from; no ad-hoc substitutions in generated plans.

### 8.4 Hard no-go substitutions (standing policy)

- Rice → oats/other grain substitutes in staple roles
- Dosa/idli → protein pancakes or "fitness" recreations
- Traditional curries → boiled/steamed tasteless versions
- Artificial sweeteners in traditional dishes by default
- Any substitution that silently removes a named family favorite or a traditional staple (§5.5)

**Why:** Substitution is the engine's correction mechanism (price spikes, stock-outs, validator gaps), so it must be rule-governed, price-aware, and taste-vetted — otherwise cost optimization quietly degrades the very things the project prioritizes.

---

## 9. Quality Assurance

### 9.1 Pre-publication checklist (every plan must pass before presentation) (v1.1)

| Check | Pass criterion |
|---|---|
| Nutrition | All members pass Levels 1–4 (§5.4) with audit trail; every target tagged `[Reference]` or `[Individualized]` (§5.3) |
| Taste | All dishes scored ≥ 4.0 in last family test; ≥ 70% of the week's dishes are family-tested recipes (new dishes capped and flagged) |
| Taste identity (R1) | No recipe's identity attributes altered; every nutrition-driven adjustment re-scored ≥ 4.0 (§5.8) |
| Variety | No dish twice in 3 days in same slot; protein diversity across the week; ≥ 3 regional flavor profiles per 4-week cycle |
| Budget | Projected weekly cost ≤ cap, computed from logged Salem prices; cost/person/day reported; no dish above the cost-per-serving ceiling without flag |
| Logistics | Every weekday meal fits the family's cook-time & equipment envelope (§7) |
| **Food safety (R4)** | §7.4 gate: storage notes on every perishable-heavy dish; cold-chain plan for tiffins/shopping; reheating & separation rules feasible in this kitchen; batch plan complies with the 2-hour cooling rule; storage-duration table respected |
| Efficiency | ≤ ~40 distinct ingredients/week; ≥ 2 dishes per major ingredient (reuse matrix) |

### 9.2 Pilot week & feedback loop

1. Cook the approved week exactly as planned.
2. Daily: family panel scores each dish (§4.2 rubric, quick 1–5 form); plate-waste observation; cook-time actuals vs plan.
3. Post-week: cost actuals vs projection; waste audit; §9.4 metrics computed; validator re-run on any substitutions actually made.
4. Revise: recipe version bumps, registry updates, pool re-weighting → next cycle.

### 9.3 Ongoing cadence

| Cadence | Activity |
|---|---|
| Weekly | Price-log refresh (median of last 4 recomputed); feedback scores; waste audit; fridge audit (§7.4b) |
| Monthly | **Protein cost table recomputed from logged prices (R6)**; children's requirement re-check against growth references (§5.3); budget vs actuals review |
| Quarterly | Seasonal menu rotation update; recipe library expansion; taste re-baseline of oldest recipes |
| Annually | Full re-intake (weights, activity, preferences drift); health-checkup reminder per member; plan philosophy review |

### 9.4 Family satisfaction metrics (v1.1, R5)

Seven measurable indicator families, each with a definition, target, measurement method, and frequency:

| # | Indicator | Measurable definition | Target | Measured how | Frequency |
|---|---|---|---|---|---|
| 1 | **Taste satisfaction** | Weighted rubric score (§4.2, 1–5) of each consumed dish; household mean + per-person mean | Household mean ≥ 4.0; no individual member mean < 3.5 for 2 consecutive weeks | Tasting-panel scores | Per dish; weekly roll-up |
| 2 | **Family acceptance** | % of dishes scoring ≥ 4.0 **and** "would eat again" ≥ 4; child voluntary-acceptance sub-metric (portion finished / asked for more) | ≥ 85% of dishes accepted; every member's personal mean ≥ 3.5 | Daily quick-form + plate observation | Weekly |
| 3 | **Meal variety** | Distinct dishes/week; distinct proteins/week; ≤ 2 repeats of any single dish per week; ≥ 3 regional flavor profiles per 4-week cycle | ≥ 18–20 distinct dishes per 4-week cycle; ≥ 4–5 protein sources/week (pattern-dependent) | Plan audit + served-dish log | Weekly / per cycle |
| 4 | **Preparation time** | % of meals completed within their planned envelope; household mean cook-minutes/day vs intake cap | ≥ 90% within envelope; daily minutes ≤ cap | Cook log | Weekly |
| 5 | **Food wastage** | Plate waste + discarded ingredient mass as % of weekly purchased mass; planned-leftover success rate | Wastage ≤ 5%; planned leftovers repurposed ≥ 90% | Plate/bin observation + waste audit | Weekly |
| 6 | **Affordability** | Actual vs budgeted cost per person per day; month-on-month variance; shopping-list hit rate (items bought as planned) | ≤ 100% of budget; variance ≤ 10%; hit rate ≥ 90% | Price log + receipts/bills | Weekly / monthly |
| 7 | **Nutritional adequacy** | % of members meeting their individualized targets: energy within ±10% (growth floors respected), protein ≥ 90–100% of target, fibre/iron/calcium/B12 weekly averages ≥ 90% of target | 100% of members passing | Nutrition calculator (§5.7) | Daily computed; weekly report |

**Qualitative pulse:** monthly "favorite / least-favorite" vote per member; annual full satisfaction survey. Results feed the §9.3 revision cadence and are displayed on the family dashboard each cycle.

**Why:** R5 asks for measurable family satisfaction — and satisfaction is only manageable if it is scored the same way every week, per person, with targets that can be missed and therefore improved. The seven families above map one-to-one onto what the family actually experiences: does it taste good, do they accept it, is it varied, can it be cooked in time, is anything wasted, does it fit the budget, and is everyone actually nourished.

### 9.5 Failure modes we explicitly guard against

- **"Healthy but hated"** — blocked by taste thresholds + the re-eat question in the rubric.
- **"Improved but no longer ours" (R1)** — identity attributes + mandatory re-scoring (§5.8) block nutrition-driven drift away from traditional dishes.
- **"Portion-cut poverty plates" (R2)** — staples policy forbids eliminating familiar foods; adjustments are gradual, portion-based, and member-specific (§5.5).
- **"Adult numbers on a child" (R3)** — under-19 rules and `[Reference]`/`[Individualized]` tagging make misapplied targets visible and blocked (§5.3).
- **"Loved but unbalanced"** — blocked by Level 2–4 nutrition validation.
- **"Balanced, loved, but unaffordable"** — blocked by budget validator + monthly computed protein-cost table.
- **"Cooked but not safe" (R4)** — the §7.4 gate blocks any plan whose storage/reheating/cold-chain reality fails.
- **"Perfect on paper, impossible to cook"** — blocked by logistics validator (time, burners, equipment).
- **Drift** — blocked by versioned recipes, the substitution registry, and the cadence table.

**Why QA is a module, not a vibe:** A family diet plan lives or dies in weeks 2–4, when novelty fades and friction appears. The checklist, pilot loop, metrics, and cadence are what keep the plan alive past the honeymoon week.

---

## 10. Implementation Roadmap

| Stage | What happens | Deliverables | Acceptance gate |
|---|---|---|---|
| **Stage 0 — Methodology (this document)** | Design the system; incorporate review modifications | This document (v1.1) | **APPROVED — gate passed with R1–R6 incorporated** |
| **Stage 1A — Family intake** | Fill §2 forms with the family; confirm budget, Salem market pattern, equipment (incl. fridge/freezer + thermometer need), favorites/exclusions; compute each member's requirement table with `[Reference]` vs `[Individualized]` tags per §5.3 | Completed intake sheets; per-member requirement table | Family confirms their data is accurate & complete |
| **Stage 1B — Databases** | Build recipe library skeleton (~60–80 core recipes from family + verified sources), ingredient DB with gram conversions, household-measure calibration (Appendix A), **first household Salem price-log entries seeded/validated against Appendix D**, food-safety defaults validated against the household fridge (§7.4b) | Recipe records, ingredient table, price log v1, calibrated storage table | Every core recipe has ingredients in household measures + nutrition computed + storage notes |
| **Stage 1C — Calculator & validators** | Build nutrition calculator (IFCT-based, §5.7), taste rubric sheet, cost model (§6.1), budget validator, food-safety checklist | Working script/spreadsheet pipeline with audit trail | Test case: a known traditional day's menu reproduces sensible ICMR-checked numbers |
| **Stage 1D — Pilot week plan** | First 7-day plan + portion matrix + shopping list + prep timeline + cold-chain plan; all validators green (§9.1) | Output Pack v1 | All §9.1 checklist items pass; **user reviews the pack** |
| **Stage 2 — Pilot execution** | Cook the week; run feedback loop (§9.2) and compute §9.4 metrics | Scored week, cost actuals, waste audit, revised recipe versions | ≥ 85% of dishes accepted (§9.4 metric 2); cost within budget; zero food-safety incidents |
| **Stage 3 — Full 4-week cycle** | Extend to rotating 4-week plan with regional variety; auto-substitution rules active; monthly protein-cost recomputation running | 4-week plan + rotation rules + registry v1 | Family approval of the cycle |
| **Stage 4 — Steady state** | Cadence (§9.3) runs; monthly re-optimization; seasonal updates; metric dashboard per cycle | Ongoing dashboard & revisions | — |

Estimated effort: Stage 1A–1C are the heavy build (data entry + calculator); 1D–2 are the real-world test; the system is designed so Stage 3+ is mostly maintenance, not new design.

**Why this order:** Data before plans. Building the plan first (the tempting shortcut) bakes in unvalidated assumptions; building intake → databases → calculator first means the first plan the family sees is already nutrition-checked, taste-scored, price-logged, and safety-validated.

---

## Appendices (templates to be filled in Stage 1A–1B)

- **Appendix A — Household measure calibration sheet:** the family's kappal, ladle, tea-glass, spoon → gram equivalents for rice, dals, oil, etc.
- **Appendix B — Family intake form** (§2 tables, per member).
- **Appendix C — Taste scoring sheet** (§4.2 rubric, printable per-dish form).
- **Appendix D — Price data (v1.1, R6):** D.1–D.3 seed reference below; D.4 weekly log template.
- **Appendix E — Substitution registry** (pairs, ratios, tags, dish examples, family verdicts).

### Appendix D — Salem/TN price data

> **Purpose & caveat:** D.1–D.3 are dated public-source prices retrieved **4 December 2026**, used only to *seed and sanity-check* the cost model and to demonstrate the calculation method. They are **reference, not gospel** — aggregator prices are indicative, vary by venue and day, and are superseded by the household's own logged prices (D.4) from Stage 1B onward.

#### D.1 Salem fresh produce — retail ranges, ₹/kg (Salem market-committee data, retrieved 4 Dec 2026)

Onion (big) 61–72 · Small onion 75–88 · Shallot/pearl onion 45–53 · Tomato 32–38 · Potato 35–42 · Carrot 37–44 · Beetroot 37–44 · Okra 33–39 · Brinjal 40–47 · Cabbage 33–39 · Cauliflower 37–44 · Cluster beans 45–53 · French beans 64–75 · Green peas 67–79 · Drumstick 83–98 · Pumpkin 23–27 · Ash gourd 21–25 · Bottle gourd 34–40 · Snake gourd 36–43 · Ridge gourd 42–49 · Bitter gourd 47–56 · Cucumber 31–36 · Raw banana 13–16 · Sweet potato 42–49 · Colocasia root 30–35 · Elephant yam 42–49 · Ginger 165–195 · Garlic 167–198 · Green chili 72–85 · Lime 110–130 · Coconut 72–85 · Mushroom 94–111 · Mango 100–118 (Dec ≈ end of season)

Greens & herbs (per bunch/pack as listed): spinach 11–13 · amaranth 11–13 · mustard leaves 17–20 · fenugreek 17–20 · sorrel 14–17 · coriander 15–18 · curry leaves 37–44 · mint 7–8 · dill 11–13.

Market context: Salem has 5 wholesale mandis/market committees; the wholesale vegetable market runs ~5:00–13:30; principal growing belts include Mecheri, Omalur, Attur, Thalaivasal, Ayothiyapattinam, Konganapuram, Edappadi, Sankari and the Yercaud foothills.

#### D.2 Protein & staple references (dated, multi-source)

| Item | Price | Source date |
|---|---|---|
| Chicken egg (Salem) | ₹5.50/piece | 4 Dec 2026 |
| Country chicken egg (Salem) | ₹10/piece | 4 Dec 2026 |
| Duck egg / quail egg (Salem) | ₹10 / ₹7 per piece | 4 Dec 2026 |
| Chicken, live / whole dressed / skinless / boneless (TN) | ₹130 / ₹170 / ₹190 / ₹210 per kg | 2 Dec 2026 |
| Chicken liver (TN) | ₹110/kg | 2 Dec 2026 |
| Country chicken, live / dressed (TN) | ₹250 / ₹350 per kg | 2 Dec 2026 |
| Sardine (mathi meen, TN) | ₹100/kg | 14 Oct 2026 |
| Anchovy (nethili, TN) | ₹150/kg | 14 Oct 2026 |
| Red snapper / tilapia / prawn (TN) | ₹175 / ₹200 / ₹300 per kg | 14 Oct 2026 |
| Pomfret / king mackerel (TN) | ₹600 / ₹700 per kg | 14 Oct 2026 |
| Egg farmgate, Namakkal zone | ₹6.70 → ₹5.40/piece (11 → 24 Nov 2026, ~−20% in 2 weeks) | 25 Nov 2026 |
| Chicken paper rate, Namakkal zone | ₹116 → ₹90/kg live (18 → 24 Nov 2026) | 25 Nov 2026 |
| Rice, TN retail average | ₹61.66/kg (Sep 2026; festive spike up to +35% in a month reported) | Oct 2026 report |
| Rice/dal via govt Amudham-cooperative channels (purchase limits; re-verify availability) | Fine rice ₹30/kg · Boiled ponni ₹60/kg · Toor dal ₹130/kg · Urad dal ₹140/kg · Garlic ₹240/kg · Coriander seed ₹240/kg · Dry chili ₹330/kg | announced 16 Oct 2026 |
| Toor dal, TN | Retail ₹134.23/kg (Sep); wholesale ₹126 → ₹143 (Sep→Oct) → ~₹150 (late Oct) | Oct 2026 reports |
| Urad / moong / gram dal, wholesale (Koyambedu) | ₹128 / ₹112 / ₹90 per kg | Oct 2026 |
| Onion, TN retail | ₹59.28/kg | Oct 2026 |
| Palm oil / branded gingelly / branded groundnut oil (Chennai retail) | ₹160.28 / ~₹440 / ~₹280 per litre | Oct 2026 |

#### D.3 Worked example — cost per 100 g protein (method demonstration, not a permanent ranking)

Protein values are IFCT-based approximations; edible-yield assumptions vary ±10%; prices as dated in D.2.

| Protein | Price used | Protein (approx.) | Edible yield | Computed ₹ per 100 g protein |
|---|---|---|---|---|
| Toor dal | ₹134–150/kg retail | ~22 g/100 g | ~100% | **~₹61–68** |
| Chicken egg | ₹5.50/piece ≈ ₹99–110/kg (18–20 med. eggs/kg) | ~12.5 g/100 g (in-shell basis) | — | **~₹79–88** |
| Sardine (whole fish) | ₹100/kg whole | ~18 g/100 g | 55–65% cleaned | **~₹85–101** |
| Chicken (whole, bone-in) | ₹170/kg | ~19 g/100 g | 60–70% | **~₹128–149** |
| Country chicken egg | ₹10/piece | ~12.5 g/100 g | — | **~₹152** |
| Country chicken (dressed) | ₹350/kg | ~19 g/100 g | 55–65% | **~₹283–335** |

**How to read this (the R6 lesson):** in this December 2026 snapshot, toor dal is the cheapest protein per gram, with farm eggs and sardines close behind and overlapping ranges. Two weeks earlier, Namakkal egg farmgate prices were ~20% higher — had retail followed, eggs would have ranked above sardines; meanwhile dal wholesale climbed ~19% across Sep–Oct, narrowing dal's lead. **Rankings move; therefore we recompute monthly from the household's logged Salem prices and never hard-code "eggs are cheap" or "dal is always cheapest."** The table demonstrates the method — the household's own log governs.

#### D.4 Weekly price-log template (filled by the household in Stage 1B)

| Date | Venue | Item | Unit | Price (₹) | Season/quality notes |
|---|---|---|---|---|---|
| | (vendor / shandy / supermarket / Amudham) | | kg / litre / piece / bunch | | |

---

## References

**Nutrition standards**
1. ICMR–NIN, *Nutrient Requirements for Indians: RDA and EAR*, 2020 — adult energy bands (men 2110/2710/3470 kcal; women 1660/2130/2720 kcal by activity; reference weights 65 kg/55 kg), protein RDA 0.83 g/kg/day (EAR 0.66). https://www.nin.res.in/rdabook/brief_note.pdf
2. Longvah T., Ananthan R., Bhaskarachary K., Venkaiah K. (eds.), *Indian Food Composition Tables 2017*, ICMR–NIN — 528 foods × 151 components. https://www.nin.res.in/ebooks/IFCT2017.pdf
3. ICMR-NIN RDA 2020 clinical application review, Indian J Forensic Community Med. https://ijfcm.org/archive/volume/10/issue/1/article/14656

**Price data (retrieved/reported Oct–Dec 2026; see Appendix D for usage caveats)**
4. Salem vegetable prices, market-committee data, retrieved 4 Dec 2026 — market.todaypricerates.com/Salem-vegetables-price-in-Tamil-Nadu
5. Salem egg prices, 4 Dec 2026 — rates.goldenchennai.com/egg-price/salem-egg-price-today/
6. Tamil Nadu fish prices, 14 Oct 2026 — rates.goldenchennai.com/fish-price/tamil-nadu-fish-price-today/
7. Tamil Nadu chicken prices, updated 2 Dec 2026 — indiaprices.co.in/chicken/tamil-nadu-chicken-price/
8. "Egg and chicken prices drop sharply in Namakkal," New Indian Express, 25 Nov 2026 (NECC farmgate rates).
9. "Rising food prices put Tamil Nadu households under pressure," ThePrint, 29 Oct 2026 (TN retail rice/dal/onion/oil).
10. "Tamil Nadu government steps in to curb food inflation," Deccan Herald, 16 Oct 2026 (Amudham/cooperative rice & dal sales).
11. "Wholesale prices leap, Tamil Nadu trims grocery list," dtNext, 7 Oct 2026 (Koyambedu wholesale dal/oil prices).

**Food-safety basis**
12. WHO, *Five Keys to Safer Food*; FSSAI guidance; USDA cold-chain/reheating standards — basis for §7.4 defaults (storage durations, ≥74 °C reheating, 2-hour cooling rule, danger-zone temperatures).

---

*Stage 1 status: **APPROVED (v1.1)** — review modifications R1–R6 incorporated. No meal plan has been generated, and none will be. Stage 1A (family intake) begins only after the user confirms this revised methodology.*