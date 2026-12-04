# South Indian Family Nutrition Planner
## Stage 1 — Planning Methodology (No Meal Plan in This Document)

| Field | Value |
|---|---|
| Version | 1.0 |
| Date | 2026-12-04 |
| Status | **DRAFT — awaiting user approval** |
| Scope | Methodology only. No actual meal plan, recipe menu, or shopping list is generated in this stage. |
| Gate | Stage 2 begins only after the user reviews and explicitly approves this document. |

---

## Executive Summary

This document defines *how* we will build a Tamil Nadu–rooted family diet plan — not the plan itself. The core design commitments are:

1. **Taste first.** Every dish must be one a South Indian family already loves. Calories are managed through portion geometry, oil discipline, and preparation technique — never by blandification or by swapping traditional dishes for "fitness" substitutes.
2. **One shared menu, personalized plates.** The family eats the same food; portions and individual additions (an extra egg, a bigger bowl of kootu, a glass of milk) absorb the differences in age, sex, weight, and activity.
3. **Numbers behind every claim.** Nutrition is validated against ICMR-NIN standards (RDA 2020, Food Composition Tables 2017), cost is tracked per serving and per gram of protein, and every recipe is versioned and testable.
4. **Built for a Salem household.** Ingredient availability, market prices, climate (batter fermentation, food safety), and cooking time are all treated as first-class constraints, not afterthoughts.

Each of the ten required sections below includes a **"Why"** block explaining the reasoning behind the major decisions.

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
│  Per-person energy/protein/micronutrient targets (ICMR-NIN 2020 based) │
│  Growth floors for children & adolescents; special-condition handling  │
└──────────────────────────────┬─────────────────────────────────────────┘
                               ▼
┌────────────────────────────────────────────────────────────────────────┐
│  MODULE 3: RECIPE LIBRARY (the canonical database)                     │
│  ~150–200 canonicalized Tamil recipes, each with: ingredients in       │
│  household measures, method, yield, servings, cost, nutrition,         │
│  taste scores, regional origin, prep-time class, storage notes         │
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
│  • Nutrition validator (per person, per day, per week)                 │
│  • Taste/sensory scorer (rubric-based, family-tested)                  │
│  • Budget validator (daily/weekly/monthly caps, cost per serving)      │
│  • Logistics validator (cook time, one-pot flow, storage, safety)      │
└──────────────────────────────┬─────────────────────────────────────────┘
                               ▼
┌────────────────────────────────────────────────────────────────────────┐
│  MODULE 6: OUTPUT PACK                                                 │
│  Weekly menu grid • Portion matrix (per person per meal) •             │
│  Consolidated shopping list • Prep timeline • Recipe cards •           │
│  Cost report                                                           │
└──────────────────────────────┬─────────────────────────────────────────┘
                               ▼
┌────────────────────────────────────────────────────────────────────────┐
│  MODULE 7: PILOT & FEEDBACK LOOP                                       │
│  Cook the plan → family feedback scores → waste/cost actuals →         │
│  revise recipe library versions → next cycle                           │
└────────────────────────────────────────────────────────────────────────┘
```

### 1.2 Key architectural decisions

**D1 — Shared family menu with a "portion matrix," not separate meals.**
One menu is cooked for everyone; a portion matrix specifies grams/counts per person per meal (e.g., "Father: 1.5 kappal rice + 1 ladle sambar; 10-year-old: 1 kappal + 1 extra egg").
*Why:* Cooking 4–6 separate diets is impossible in a real household and destroys the social ritual of shared meals. Portion adjustment is the only scalable way to serve a 4-year-old, a teenager, and two adults from one pot. Individual *additions* (boiled egg, milk, a spoon of groundnut chutney) handle needs that portions alone can't.

**D2 — Strict separation of recipe data from plan data.**
Recipes are canonical records (with versions); the weekly plan merely references recipe IDs and portions. Changing a recipe's oil quantity updates every plan that uses it.
*Why:* Enables iteration. When the family rejects a dish or a price jumps, we patch the library, not the plan.

**D3 — Validators are hard gates, not suggestions.**
A plan that fails *any* validator is not shown to the user as "ready." Failures are fixed before presentation.
*Why:* Prevents the classic failure mode of "technically balanced but nobody will eat it" or "delicious but over budget / under-protein for the teenager."

**D4 — The plan is a 4-week rotating cycle, not a 7-day sheet.**
Weeks share a skeleton (e.g., Tuesday sambar, Friday fish) with varying dishes, so the family gets familiarity plus variety, and grocery lists repeat (cheaper, less waste).
*Why:* Pure novelty every week maximizes shopping complexity and waste; pure repetition bores the family. A rotating skeleton with variation hits both.

**D5 — Everything is measured in household units, calibrated once.**
Recipes use kappal/cup/ladle/tbsp/spoon and counts ("1 small onion," "2 sprigs curry leaves"), calibrated against the household's actual vessels during intake.
*Why:* Tamil cooks measure by feel and family vessels. A system that demands gram scales for everything will not survive week two.

### 1.3 What this architecture deliberately is NOT

- Not a weight-loss program. Adults may lose weight *as a side effect* of portion discipline, but no member is placed on a restrictive target without explicit medical need.
- Not a meal-kit/subscription model. Everything must be shoppable at a Salem market or supermarket.
- Not a "diabetes menu" by default. Medical diets are handled as constrained variations (Section 5.5), designed with a doctor's input where required.

---

## 2. Family Information Required

### 2.1 Per-member intake form (one row per person)

| # | Field | Why we need it |
|---|---|---|
| 1 | Name / role in household | Tracking; kids' scores need ownership |
| 2 | Age (exact, in months if < 2) | Drives ICMR age-band requirement lookup; infant/toddler rules differ completely |
| 3 | Sex | Energy/protein reference values differ (ICMR: 65 kg reference man, 55 kg reference woman) |
| 4 | Height & current weight | Estimate habitual intake vs requirement; flag under/over-weight for discussion with a doctor |
| 5 | Activity level (sedentary / moderate / heavy, with description: desk job, field work, sports training) | Selects the correct ICMR activity band (e.g., adult men 2110 / 2710 / 3470 kcal) |
| 6 | Growth stage flag (child / adolescent / adult / pregnant / lactating / elderly) | Adolescents and growing children get **floors, never calorie caps**; pregnancy/lactation get ICMR increments |
| 7 | Known medical conditions (diabetes, thyroid, PCOS, anemia, BP, kidney, GI issues…) | Triggers constraint flags and a "consult physician/dietitian" gate; we do not self-prescribe therapeutic diets |
| 8 | Allergies / intolerances (hard exclusions) | Hard filter in the recipe generator — non-negotiable |
| 9 | Disliked ingredients/dishes (hard exclusions vs "won't complain but doesn't love") | Keeps the plan inside what the family will actually eat |
| 10 | Favorite dishes (top 5) | Anchors the rotation pools; the plan must feel like "our food" |
| 11 | Spice tolerance (low / medium / high) and oil preference | Sets seasoning targets per dish; the household's palate, not a fitness standard |
| 12 | Dietary pattern (pure veg / eggetarian / non-veg / Jain / vegan mix) | Filters protein sources; a veg-only member needs a B12/iron strategy |
| 13 | Eating times & where they eat (home / school tiffin / office tiffin) | Determines meal timing, tiffin-friendly dishes, and storage rules |
| 14 | Eating-out / festival / fasting days (e.g., monthly fasts, Friday fasts) | Planned around, not fought against |

### 2.2 Household-level intake

| # | Field | Why we need it |
|---|---|---|
| 1 | Weekly & monthly food budget (groceries only, or all-inclusive?) | Hard constraint for the budget validator |
| 2 | Shopping pattern: which markets/supermarkets, how often, transport | Price model and shopping-list design (Salem local markets vs supermarkets) |
| 3 | Who cooks, and how many minutes per weekday meal / weekend meal | Prep-time validator; dictates batch and semi-homemade choices |
| 4 | Kitchen equipment (gas/electric/induction, number of burners, pressure cooker size, mixer/grinder age, microwave, fridge size, freezer?) | Determines feasible recipes and batch sizes |
| 5 | Number of family meals eaten at home per day (some members may skip breakfast at home) | Adjusts portion matrix and totals |
| 6 | Current typical week's menu (as-is snapshot) | Baseline: what we're improving from; reveals hidden costs and gaps |
| 7 | Any supplements/medications tied to food (iron, calcium, thyroid meds timing) | Interaction and timing notes; physician-directed items are preserved, never replaced |

### 2.3 Handling incomplete or sensitive data

- If weight/height or medical data are missing, we proceed with **ICMR age/sex/activity reference values only** and clearly mark affected numbers as "reference-based, not individualized."
- Medical conditions never block planning; they add constraints and a standing note that a physician/dietitian should confirm anything therapeutic.
- Children and adolescents: we **never** set energy targets below ICMR age-band allowances, and we never present weight-loss goals for anyone under 18 without a doctor's involvement.

**Why this section exists:** The entire downstream engine is only as good as the intake data. Every field maps to a specific validator input (Section 5, 6); nothing is collected "just in case." Collecting taste data (items 9–11) as rigorously as nutrition data is what keeps this plan delicious instead of merely correct.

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
| Taste profile | scores per Section 4 rubric |
| Nutrition | computed per Section 5 |
| Cost | computed per Section 6 |
| Prep class | quick (<20 min) / medium (20–45) / weekend (45+) / batch (make-once-use-many) |
| Storage & reuse | shelf life, what it becomes the next day (e.g., leftover sambar → thattu/kanji base next morning) |
| Version | v1.0, v1.1… with change log |

### 3.2 Building the library (target: 150–200 recipes)

Sourcing order (each source is captured into the canonical format above):

1. **The family's own recipes first** — interviewed/cook-along capture of what currently works. This is both the taste baseline and the emotional anchor.
2. **Verified Tamil home-cooking sources** — established TN cookbooks and trusted regional home-cook documentation, cross-checked against at least one family-tested variant for ambiguous steps.
3. **Regional expansion set** — deliberately sampled from each regional cuisine in 3.1 so the week's variety isn't all one flavor profile (e.g., a Kongu week gets jonna rotti and a millet preparation; a coastal week gets meen kuzhambu and nethili fry).
4. **Seasonal & festival additions** — ellu neer/ella sandhai (sesame season), mango preparations, seasonal greens; festival dishes are optional slots, not core.

Every recipe is **trial-cooked at least once** before it can score taste points and enter rotation pools. Library size math: ~5 breakfasts × 4 variants, ~10 lunch mains, ~12 sides (kootu/poriyal/kuzhambu), ~4 sambar/rasam variants, proteins (chicken/fish/egg) across preparations, snacks, curd/payasam/accompaniments — reachable within 150–200 without bloat.

### 3.3 Salem market intelligence layer

- **Weekly price log** (template in Appendix D): price per kg/litre/piece for all recurring ingredients, captured from the household's actual markets (local vendors, weekly shandy, supermarket offers). Prices are *observations*, never guesses.
- **Seasonal produce calendar for Tamil Nadu/Salem**: which greens, vegetables, and fish are in season now → drives the rotating menu's produce choices and cost.
- **Protein landscape table** (refreshed monthly from the price log): cost per 100 g protein for the household's realistic options — legumes/dals (paruppu, kadugu/urad, semul/panai-kadalai), groundnut, eggs, small fish (sardines/chemmeen, nethili — typically among the cheapest animal proteins in TN), bangada-type river fish where available, country chicken vs broiler chicken, milk/curd. This table directly feeds Module 6's protein rotation.

### 3.4 Variety & reuse rules (enforced by the plan generator)

- **No identical dish twice within 3 days** in the same meal slot; no identical *protein* two days running.
- **Ingredient reuse matrix**: each weekly ingredient must appear in ≥ 2 dishes (e.g., one tamarind extraction feeds sambar + rasam + a kuzhambu; one onion-tomato masala base fans out into 3 gravies; idli batter's leftover → thattu or kanchipuram-style adaptation). Target: ≤ 35–40 distinct ingredients for a full week.
- **Flavor-progression rule within a day**: the day's meals should move across textures and flavor profiles (soft breakfast → spiced lunch → light dinner), not repeat the same profile five times.

**Why:** Research that isn't canonized can't be validated; prices that aren't logged can't be optimized; variety that isn't rule-enforced decays into "same three dishes forever" by week two.

---

## 4. Taste Optimization Methodology

### 4.1 The flavor framework (what we optimize, explicitly)

South Indian palates are trained on **balance across the six tastes (ruchira)** — sweet (madhurya), sour (amlu), salty (lavana), pungent (katu), astringent (kashaya), bitter (tuvida) — plus three physical dimensions: **aroma, texture, and heat**. Every recipe is scored against this framework:

| Dimension | What we check | Traditional levers |
|---|---|---|
| Taste balance | All six tastes present/appropriate for the dish class | Tamarind, curd, jaggery (tiny amounts in sambar/kootu), salt, astringency from raw mango/wood-apple, bitterness from bitter gourd/seerkai handled by tempering |
| Aroma | Tempering (tadka/uppu) done right | Mustard seeds, cumin, fenugreek, asafoetida, **curry leaves added to hot oil**, roasted dhal, garlic tempering; freshly crushed pepper/whole spices over pre-ground powder where it matters |
| Texture | Contrast within and across the meal | Crisp (appalam, podi vada, roast interfaces), soft (idli, koozh), grainy (kootu with coarse podi), whole (whole dal in sambar) |
| Spice balance | Heat level matched to the household's tolerance (intake field 11) | Per-dish heat dial: full / medium / mild versions of the same recipe kept in the library |
| Umami depth | Savory depth without extra fat | Tamarind, tomato, sun-dried/fermented items, well-browned onion masala, fish/meat stocks, podi |
| Familiarity | "Tastes like home" | Regional-origin tagging; the family's own recipes weighted into the rotation |

### 4.2 The taste scoring rubric (family-tested, 1–5 each)

Each trial-cooked recipe is scored by the **family tasting panel** (all available members, including kids):

1. Flavour (overall deliciousness) — weight ×3
2. Aroma — ×2
3. Texture — ×2
4. Spice balance (fit to household tolerance) — ×2
5. Familiarity ("this is our food") — ×2
6. Would you eat it again voluntarily? — ×3 (the single strongest acceptance signal)

**Thresholds:** weighted score ≥ 4.0 → enters rotation pools. 3.0–3.9 → revision candidate (fix and re-test). < 3.0 → retired or reassigned to a "special occasion" slot. The plan generator only draws from recipes scoring ≥ 4.0 in the *last* test.

**Why this rubric:** "Would you eat it again" separates polite acceptance from genuine enjoyment — and taste is the project's primary objective, so it carries the highest weight, explicitly above any calorie consideration.

### 4.3 Calorie reduction that preserves the dish's character

The rule: **reduce fat quantity and energy density, never flavor compounds or the eating experience.** Techniques, in order of preference:

1. **Tadka-first technique.** Temper whole spices in 1–2 tsp oil instead of 3–4 tbsp; aromatic compounds bloom in small fat quantities. The dish still *smells and tastes* tempered — it just carries less oil.
2. **Onion-tomato masala body.** Build gravies (kuzhambu, chicken/fish masala) on browned onion-tomato base instead of oil volume. Depth comes from browning (Maillard), not fat.
3. **Measured oil discipline.** One calibrated oil spoon per cooking session, logged as an ingredient. Household default ceilings: ~2–3 tsp per serving of curry-based dish, ~1 tsp per poriyal serving — then we tune to taste, not to a dogma.
4. **Finishing fat instead of cooking fat.** 5–10 g ghee/nalla ennai drizzled over the *served* portion (pongal, kanji, idli) delivers more satisfaction per calorie than the same fat absorbed during cooking.
5. **Roast/steam instead of shallow-fry** for poriyals, uppu vazhai, and vada-style items where the dish tolerates it; where it doesn't (medu vada, poori), the dish stays as-is but moves to an occasional slot — we do not deep-fry daily and we do not fake fried foods.
6. **Non-stick + pressure cookers** do the work oil used to do (no sticking, less needed fat; tender meat/legumes with less oil).
7. **Flavor boosters that are calorie-cheap:** fresh coriander, lime, roasted podi, curry leaf oil-free crush, tamarind water, sambar powder roasted fresh, asafetida in tempering.
8. **Portion geometry.** Rice is *one measured kappal* with generous curries/vegetables around it; the plate fills with volume (kootu, poriyal, thokku, curd, salad) before rice. Satiety per calorie goes up without anyone feeling they got the "small plate."
9. **Sweetness and salt moderation** in payasam, chutney, and pickles over time (10–15% reductions across a cycle, re-tasted — gradual, not abrupt).

**Explicit no-go list (per project directive):** no oats-for-rice swaps, no protein pancakes-for-dosa, no tasteless "fitness" recreations, no artificial sweeteners in traditional dishes by default, no substituting rice in lunch/dinner staples. Rice stays — at sensible portions (Section 5.4).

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

### 5.3 Validation levels (all must pass)

**Level 1 — Per meal slot (daily shape).**
Approximate energy distribution across the day: breakfast ~20–25%, mid-morning ~10%, lunch ~30–35%, evening ~10%, dinner ~25–30% (tuned to each member's schedule from intake). Every main meal contains an explicit protein source; mid-morning/evening slots rotate light-but-substantive items (soup-based rasam, buttermilk + banana, podi with curd, sprouts/ellu items).

**Level 2 — Per person, per day (the core check).**
Compare the plan against **ICMR-NIN RDA/EAR 2020** for that member's age band, sex, and activity band. Anchors (ICMR-NIN 2020, for reference adults): men — sedentary 2110 kcal, moderate 2710, heavy 3470; women — 1660 / 2130 / 2720; protein RDA 0.83 g/kg/day (revised down from 1.0 in 2010); pregnancy and lactation carry ICMR increments. Rules:

- Adults: energy target = ICMR band value adjusted for body weight; if a weight-management goal exists (and only with a doctor's awareness for anyone with a medical condition), a *modest* deficit is applied to adults only — never below ~1500 kcal for women / ~1800 kcal for men without clinical supervision.
- **Children & adolescents: floors, not caps.** Energy and protein follow ICMR age-band allowances; growing members may eat *above* reference values; no restriction targets are ever set for under-18s.
- Pregnancy/lactation: ICMR increments added; no weight goals during these periods by default.

**Level 3 — Per week (pattern quality).**

- **Micronutrient coverage check:** iron (women, adolescents), calcium (children, pregnancy), vitamin A & C (daily produce), B12 (non-veg members fine; pure-veg members get an explicit strategy — dairy, B12-fortified foods, or a physician-guided supplement), zinc.
- **Fibre:** adult target in the region of 40 g/day (ICMR-NIN guidance), scaled for children; built from whole dals, vegetables, fruit, and sensible retention of bran in rice (parboiled/ponni handled by portion, not by switching grains).
- **Protein quality:** cereal + legume pairing in the same meal day (rice+sambhar/dal, idli+sambar, dosa+chutney-with-dal) to complement amino acid profiles; weekly animal-protein frequency appropriate to each member's dietary pattern.
- **Fat quality:** oil variety across the week (groundnut/sesame/mustard as the household uses; minimal reused oil), ghee capped, fried items ≤ 1–2 slots/week per person.
- **Sugar & salt:** payasam/sweetened items as occasional slots; salt tuned so pickles/podi/thespvda are accounted in the daily total (target within WHO/ICMR-consistent limits, adjusted for hot-climate sweating with physician input where relevant).

**Level 4 — Household pass.** Every member passes Levels 1–3 on the *same* menu via their portion matrix row. A plan where one member only passes by eating a separate cooked dish fails (unless that separate dish is a standing individual addition like a daily egg or milk, approved in intake).

### 5.4 Rice and staple handling (explicit policy)

Rice is not replaced. Policy: portion-calibrated rice (measured kappal per person per meal by activity/age band), paired with high-volume, high-fibre accompaniments (kootu, poriyal, thokku, curd, salad) and protein. Breakfast and dinner portions can differ from lunch by design (larger lunch, lighter dinner) without any grain substitution. Millets (from Kongu tradition — jonna, ragi) appear as *additions and rotations* (jonna rotti, ragi mudade, koozh), never as mandatory rice replacements.

### 5.5 Medical-condition handling

Conditions from intake create **constraint flags** (e.g., diabetes → low-GI staple choices within the same dish family — parboiled rice portions, more fibre, no sugary payasam slots, timing of fruit; anemia → iron-rich pairings + vitamin-C-with-iron meals; thyroid/PCOS → iodine and weight considerations). All therapeutic decisions are marked "confirm with physician/dietitian" and the planner never overrides a doctor's instruction — it works inside it.

### 5.6 Tooling & audit

A small script/spreadsheet calculator (built in Stage 1B) takes recipe records → per-serving nutrition → daily/weekly member reports, with an audit trail showing every data source and every retention factor used. Numbers shown to the family are reproducible from the recipe library.

**Why ICMR-NIN and not generic apps:** IFCT 2017 and RDA 2020 are the authoritative Indian sources built on Indian foods and Indian requirement data — they correctly handle rice-based diets, Indian dals, and Indian cooking-unit realities that US-centric databases distort. And the four-level structure enforces the project directive: a meal is never judged by calories alone — energy is checked *alongside* protein, fibre, micros, food variety, and household-wide adequacy.

---

## 6. Budget Optimization

### 6.1 Cost model

- **Ingredient cost database:** every ingredient has a cost record (₹/kg, ₹/litre, ₹/piece) sourced from the weekly Salem price log (Appendix D). Supermarket vs local-market prices are stored separately so the shopping list can route items to the cheaper venue.
- **Recipe cost** = Σ (ingredient cost × quantity used). **Cost per serving** = recipe cost ÷ servings. **Protein cost** = recipe cost ÷ grams of protein per serving — the honest comparison metric across dal vs egg vs fish vs chicken.
- **Batch/shared-cost allocation:** batch items (idli batter, tamarind extraction, onion-tomato base) are costed once and allocated across the dishes that consume them.

### 6.2 Targets and tracking

| Metric | How it's controlled |
|---|---|
| Daily household spend | Plan generator reports it; validator compares against budget/7 (with weekend-vs-weekday weighting) |
| Weekly grocery bill | Consolidated shopping list with venue routing (market vs supermarket); projected vs actual logged after shopping |
| Monthly projection | 4-week cycle cost × rolling average; inflation flags when price log shows > 10% moves |
| Cost per serving & per person per day | Tracked per dish; expensive dishes get portion-scaled or rotated to less frequent slots rather than deleted |
| Protein cost efficiency | Protein landscape table (3.3) ranks options ₹/100 g protein monthly; rotation pools biased toward efficient proteins *within* taste rules |
| Ingredient utilization / waste | Whole-ingredient rules (below) + weekly waste audit (peelings, leftovers, unsold produce) |

### 6.3 Optimization levers (in priority order)

1. **Seasonal produce first** — the menu's vegetable choices follow what's cheap and in season in Salem this week (price log driven).
2. **Protein hierarchy by cost-per-protein** — legumes and groundnut as the daily backbone; eggs and small fish (sardines/chemmeen/nethili) as the cheap animal proteins; chicken in planned slots; country preparations where the family wants them (costed honestly).
3. **Bulk staples** — rice, dals, oil, and spices bought monthly in larger packs from the cheapest reliable venue; weekly list covers only perishables.
4. **Whole-ingredient utilization** — coriander stems into sambar, radish/bean tops where edible, fish heads/bones for rasam or stock, leftover sambar into next-day kanji/thatthu base, yesterday's idli batter → tiffin adaptations, stale appalam → uppu vazhai-like reuse.
5. **Leftover design, not leftover guilt** — the plan intentionally includes one or two "planned-over" meals (dinner portions that become next-day lunch tiffin) so nobody throws away food.
6. **Anti-waste shopping discipline** — the consolidated list is derived from the plan (nothing impulse-bought); weekly waste audit feeds back into next cycle's quantities.
7. **Avoid cost creep through convenience** — ready mixes/powders are flagged with their ₹/serving premium vs homemade podi/masala; the family decides the convenience-vs-cost trade knowingly.

### 6.4 How optimization actually runs

We do **not** run a formal linear-programming solver. Instead: the generator picks from pre-validated rotation pools (taste ≥ 4.0, nutrition-passing variants exist), biased by the current cost-per-serving and protein-cost tables; the budget validator then checks the assembled week against the cap. If over budget, the cheapest compliant swaps (from the substitution registry, Section 8) are applied automatically and re-validated.
*Why:* A full solver over real cooking is brittle and opaque; pool-biasing + validation achieves most of the savings with decisions the family can understand and veto.

**Why price logs instead of assumed prices:** Grocery prices in Tamil Nadu move seasonally and venue-to-venue; a methodology that hard-codes prices rot within a month. Logged, dated prices keep the economics honest and let us show the family real savings.

---

## 7. Meal Preparation Strategy

### 7.1 The weekly cooking rhythm

| Slot | Approach |
|---|---|
| **Sunday (batch day, ~2–3 h)** | Idli/dosa batter start (fermentation is climate-assisted in Salem heat); bulk tamarind extraction & freezing in portions; onion-onion-chili paste base; large batch of sambar powder/podi stock items; one protein prep (cleaned & marinated fish/chicken portioned for the week's slots); any dish that freezes well (kootu base, rasam base) |
| **Weekday mornings (~20–35 min)** | Breakfast runs on batters/soaked items + one quick side (chutney ground fresh — 3 min in mixer; pickle/thespvda from fridge); tiffin packing per intake schedule |
| **Weekday lunch (~45–60 min)** | Parallel workflow: pressure cooker 1 (rice) + cooker 2 (sambar or kootu) + tawa (poriyal) + tadka station; the shared masala base does the heavy lifting |
| **Weekday evenings (~30–45 min)** | Lighter: breakfast-batter leftovers (thattu, pongal), koozh, one-dish meals; protein slots per plan |
| **Weekend flexible** | Slower dishes allowed here by design (Chettinad gravies, payasam, fried items) — the plan's ambitious dishes live on Sat/Sun |

### 7.2 The "fan-out base" principle

A small set of bases serves many dishes, cutting daily cook time and shopping complexity:

- **Onion-tomato masala base** → chicken masala, fish masala, veg kuzhambu, paruppu uzhunnu base
- **Sambar base (tamarind + dal + sambar powder + veg)** → classic sambar; a spoon fried in mustard/curry leaf → thattu/kanji next morning
- **Rasam base (tamarind + toor + rasam podi)** → regular rasam, pepper rasam variant, milagu rasam for cold days
- **Curd** → thakkali/kalamma kulambu base, majjiga, mor kuzhambu, raibana-style sides, marinade
- **Freshly ground chutney (daily, 3 min)** → coconut-based variants rotate by day so chutney never feels repetitive

### 7.3 Semi-homemade rules

Paste-making (onion-chili, tamarind, coconut) is batched weekly; *grinding of spices and fresh chutneys stays daily* because aroma is the first thing semi-homemade convenience destroys. Roasted podi is made at home in batches; buying finished podi is allowed only as a logged cost-premium fallback.

### 7.4 Food safety & storage (Salem climate-aware)

- Cooked food not left at room temperature > ~2 hours (rice dishes especially — *Bacillus cereus* risk); cooled and refrigerated in shallow containers.
- Batters: covered, warm place, checked for rise; discard on off-smell.
- Fish/egg/chicken: bought fresh same-day where possible, refrigerated immediately, cooked within the day or frozen portioned same-day.
- Tiffin transport: insulated tiffin + ice pack in hot months; fermented/rice items prioritized for same-day consumption.
- Leftover rule from Section 6.3: only *planned* leftovers; anything unplanned gets a same-day reuse suggestion (Section 3.1 storage field).

### 7.5 Equipment fit

The plan is generated against the household's actual equipment (intake 2.2 #4): burner count caps parallel dishes per meal; pressure-cooker size caps batch sizes; no-freezer households get a no-freezer variant of the batch plan (smaller batches, higher frequency).

**Why:** The best-designed menu dies if it can't be cooked in the family's real kitchen in real time. Time, burners, and climate are constraints in the validator, exactly like budget and nutrition.

---

## 8. Ingredient Substitution Framework

### 8.1 Substitution classes

| Class | Examples of allowed swaps | Notes |
|---|---|---|
| **Seasonal vegetable swap** | Within the same dish role (a poriyal vegetable ↔ another in-season poriyal vegetable; kootu dal-veg pairings) | Driven by Salem price log; taste-role match required |
| **Protein swap** | Chicken ↔ egg ↔ fish ↔ paneer/soy (where pattern allows); dal ↔ dal within sambar/kootu roles | Conversion ratios defined per dish (e.g., fish-in-kuzhambu vs chicken-in-kuzhambu cooking-time differences) |
| **Oil swap** | Groundnut ↔ sesame ↔ sunflower (household preference + price) | Nutrition delta logged; no oil is "forbidden," quantity rules govern |
| **Dairy swap** | Curd ↔ buttermilk ↔ milk in drink/side roles | Calcium/protein deltas tracked |
| **Convenience swap** | Fresh paste ↔ batched paste; homemade podi ↔ quality store-bought (logged premium) | Explicit cost & aroma trade-off stated |
| **Fortification addition** | Adding a nutrient-dense item to fix a validator gap (groundnut/sesame into chutney, milk into payasam, egg-topping) | Additions preferred over ingredient removals |

### 8.2 Decision hierarchy for any substitution (checked in order)

1. **Safety/allergen** — hard veto if it breaks an intake exclusion.
2. **Taste-role match** — the substitute must play the same role in the dish (souring agent, thickener, protein anchor). A swap that changes the dish's identity is not a substitution; it's a different recipe.
3. **Nutrition equivalence** — protein/iron/calcium contribution must be equal or better, or the loss must be compensated elsewhere in the day (compensation rule, Section 5).
4. **Cost delta** — cheaper or neutral substitutions are auto-preferred; costlier ones require validator headroom.
5. **Availability in Salem** — only what the household's actual markets reliably stock.

### 8.3 Impact tagging & registry

Every documented substitution pair carries tags: `taste-neutral` / `taste-altering` / `nutrition-upgrade` / `nutrition-downgrade` (downgrades require a named compensation). The **substitution registry** grows through the pilot: each approved swap, with ratio, dish examples, and family verdict, becomes a reusable asset. The registry is the only source the auto-swapper (Section 6.4) may draw from — no ad-hoc substitutions in generated plans.

### 8.4 Hard no-go substitutions (standing policy)

- Rice → oats/other grain substitutes in staple roles
- Dosa/idli → protein pancakes or "fitness" recreations
- Traditional curries → boiled/steamed tasteless versions
- Artificial sweeteners in traditional dishes by default
- Any substitution that silently removes a named family favorite

**Why:** Substitution is the engine's correction mechanism (price spikes, stock-outs, validator gaps), so it must be rule-governed and taste-vetted — otherwise cost optimization quietly degrades the very things the project prioritizes.

---

## 9. Quality Assurance

### 9.1 Pre-publication checklist (every plan must pass before presentation)

| Check | Pass criterion |
|---|---|
| Nutrition | All members pass Levels 1–4 (Section 5.3) with audit trail |
| Taste | All dishes scored ≥ 4.0 in last family test; ≥ 70% of the week's dishes are family-tested recipes (new dishes capped and flagged) |
| Variety | No dish twice in 3 days in same slot; protein diversity across the week (per dietary pattern); ≥ 3 regional flavor profiles represented per 4-week cycle |
| Budget | Projected weekly cost ≤ cap; cost/person/day reported; no dish above the cost-per-serving ceiling without flag |
| Logistics | Every weekday meal fits the family's cook-time & equipment envelope (Section 7); batch plan included |
| Safety | Allergen cross-check vs intake; storage notes on every perishable-heavy dish |
| Efficiency | ≤ ~40 distinct ingredients/week; ≥ 2 dishes per major ingredient (reuse matrix) |

### 9.2 Pilot week & feedback loop

1. Cook the approved week exactly as planned.
2. Daily: family panel scores each dish (Section 4.2 rubric, quick 1–5 form); plate-waste observation (which items get left — the truth serum); cook-time actuals vs plan.
3. Post-week: cost actuals vs projection; waste audit; validator re-run on any substitutions actually made.
4. Revise: recipe version bumps, registry updates, pool re-weighting → next cycle.

### 9.3 Ongoing cadence

| Cadence | Activity |
|---|---|
| Weekly | Price log refresh; feedback scores; waste audit |
| Monthly | Protein cost table refresh; children's requirement re-check (growth!); budget vs actuals review |
| Quarterly | Seasonal menu rotation update; recipe library expansion (new regional dishes); taste re-baseline of oldest recipes |
| Annually | Full re-intake (weights, activity, preferences drift); health-checkup reminder per member; plan philosophy review |

### 9.4 Metrics dashboard (shown to the family each cycle)

- Family acceptance % (dishes ≥ 4.0) and per-person favorite/least-favorite
- Cost per person per day vs budget
- Protein adequacy % (average across members)
- Variety index (distinct dishes/week, distinct proteins/week)
- Waste % (planned leftover success + discarded food)
- Cook-time adherence % (meals finished within envelope)

### 9.5 Failure modes we explicitly guard against

- **"Healthy but hated"** — blocked by taste thresholds + the re-eat question in the rubric.
- **"Loved but unbalanced"** — blocked by Level 2–4 nutrition validation.
- **"Balanced, loved, but unaffordable"** — blocked by budget validator + protein-cost biasing.
- **"Perfect on paper, impossible to cook"** — blocked by logistics validator (time, burners, equipment).
- **Drift** — blocked by versioned recipes, the substitution registry, and the cadence table.

**Why QA is a module, not a vibe:** A family diet plan lives or dies in weeks 2–4, when novelty fades and friction appears. The checklist, pilot loop, and cadence are what keep the plan alive past the honeymoon week.

---

## 10. Implementation Roadmap

| Stage | What happens | Deliverables | Acceptance gate |
|---|---|---|---|
| **Stage 0 — Methodology (this document)** | Design the system | This document | **User approval ← we are here** |
| **Stage 1A — Family intake** | Fill Section 2 forms with the family; confirm budget, Salem market pattern, equipment, favorites/exclusions | Completed intake sheets; requirement table per member (ICMR-based) | Family confirms their data is accurate & complete |
| **Stage 1B — Databases** | Build recipe library skeleton (~60–80 core recipes from family + verified sources), ingredient DB with gram conversions, Salem price log v1 | Recipe records, ingredient table, first price log | Every core recipe has ingredients in household measures + nutrition computed |
| **Stage 1C — Calculator & validators** | Build nutrition calculator (IFCT-based), taste rubric sheet, cost model, budget validator | Working script/spreadsheet pipeline with audit trail | Test case: a known traditional day's menu reproduces sensible ICMR-checked numbers |
| **Stage 1D — Pilot week plan** | First 7-day plan + portion matrix + shopping list + prep timeline, all validators green | Output Pack v1 | All Section 9.1 checklist items pass; **user reviews the pack** |
| **Stage 2 — Pilot execution** | Cook the week; run feedback loop (9.2) | Scored week, cost actuals, waste audit, revised recipe versions | ≥ 70% dishes accepted ≥ 4.0; cost within budget |
| **Stage 3 — Full 4-week cycle** | Extend to rotating 4-week plan with regional variety; auto-substitution rules active | 4-week plan + rotation rules + registry v1 | Family approval of the cycle |
| **Stage 4 — Steady state** | Cadence (9.3) runs; monthly re-optimization; seasonal updates | Ongoing dashboard & revisions | — |

Estimated effort: Stage 1A–1C are the heavy build (data entry + calculator); 1D–2 are the real-world test; the system is designed so Stage 3+ is mostly maintenance, not new design.

**Why this order:** Data before plans. Building the plan first (the tempting shortcut) bakes in unvalidated assumptions; building intake → databases → calculator first means the first plan the family sees is already nutrition-checked, cost-checked, and taste-scored.

---

## Appendices (templates to be filled in Stage 1A–1B)

- **Appendix A — Household measure calibration sheet:** the family's kappal, ladle, tea-glass, spoon → gram equivalents for rice, dals, oil, etc.
- **Appendix B — Family intake form** (Section 2 tables, per member).
- **Appendix C — Taste scoring sheet** (Section 4.2 rubric, printable per-dish form).
- **Appendix D — Salem weekly price log** (date, venue, item, unit price, observed season notes).
- **Appendix E — Substitution registry** (pairs, ratios, tags, dish examples, family verdicts).

## References

1. ICMR–NIN, *Nutrient Requirements for Indians: Recommended Dietary Allowances (RDA) and Estimated Average Requirements (EAR)*, 2020 — adult energy bands (2110/2710/3470 kcal men; 1660/2130/2720 kcal women, sedentary/moderate/heavy) and protein RDA 0.83 g/kg/day. https://www.nin.res.in/rdabook/brief_note.pdf
2. Longvah T., Ananthan R., Bhaskarachary K., Venkaiah K. (eds.), *Indian Food Composition Tables 2017*, ICMR–NIN, Hyderabad — 528 foods × 151 components. https://www.nin.res.in/ebooks/IFCT2017.pdf
3. ICMR–NIN RDA 2020 clinical summary (Indian J Forensic Community Med review), for bedside application of the 2020 values. https://ijfcm.org/archive/volume/10/issue/1/article/14656

---

*End of Stage 1 methodology. No meal plan has been generated. Awaiting user review and approval before Stage 1A/1B begins.*