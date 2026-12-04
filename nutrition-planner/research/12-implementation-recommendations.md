# 12 · Implementation Recommendations & Final Research Audit

**Stage 1B deliverable 12 — closing document**
Two jobs: (1) translate the research library into concrete build recommendations for Stage 1C and beyond; (2) run the final research audit the brief demands — every domain checked, gaps named, citations/numbers/contradictions verified, **without claiming completeness**.

---

## Part 1 — Coverage matrix (brief domains A–L → research artifacts)

| Domain | Brief requirement | Primary artifact(s) | Status |
|---|---|---|---|
| **A** Human nutrition science | Energy/BMR/TDEE, macros, micros, EAA, electrolytes, hydration, bioavailability, absorption, interactions, deficiencies, cooking effects | Doc 01 §1–§10 | ✅ Covered (verified ICMR 2020 tables ✅-marked) |
| **B** Family-specific nutrition | Children, adolescents, adults, elderly; active vs sedentary; growth/bone/muscle/hormonal/cognitive; adult vs paediatric separated | Doc 05 (hard-distinction table §7) | ✅ Covered; ⚠️ paediatric *micro* RDAs pending full-book extraction (doc 11 §2.1) |
| **C** South Indian food research | Tamil meals, Kongu, Chettinad, breakfasts, snacks, beverages; Kerala/AP/Telangana/Karnataka pool | Doc 02 §1–§10 | ✅ Covered; ⚠️ district-level detail flagged for Stage 1C cookbook verification (doc 02 §7 note) |
| **D** Recipe nutrition DB (~22 dishes) | Ingredients, quantities, method, servings, energy/protein/carb/fat/fibre, micros, raw-vs-cooked weights | Doc 03 §2–§7 (34 dish rows; all 22 named brief dishes present + extras) | ✅ Structurally complete; ⚠️ values are ±20–30% estimates pending IFCT computation (doc 03 §0/§7) |
| **E** Taste & cooking science | Flavour, aroma, spices, texture, fermentation, Maillard, tempering, oil absorption, temperatures, calorie-density reduction preserving taste | Doc 04 §1–§8 (six-taste chemistry, aroma sequencing, cooking physics, 12-tool ED toolkit) | ✅ Covered |
| **F** Weight management & satiety | Energy density, portions, satiety, hunger regulation, no aggressive restriction | Doc 01 §1.3, §3.1; doc 04 §7; doc 07 §4 (obesity); doc 08 §G | ✅ Covered; conflicting evidence presented not resolved (doc 11 §3) |
| **G** Protein optimization | Eggs→legumes compared on quality, digestibility, amino acids, practical servings | Doc 01 §2.1–§2.4 (RDA, DIAAS, EAA); doc 03 §2.2/§2.4 + cost-per-100 g-protein (methodology App. D) | ✅ Covered |
| **H** Meal planning science | Composition, timing, variety, reuse, rotation, prep efficiency, shared menu + portions | Approved methodology §1–§7 (4-week cycle, grammar-based rotation doc 02 §1) | ✅ Covered (Stage 1 approved) |
| **I** Food safety | Recognized standards: refrigeration, storage, reheating, separation, batches, perishables | Doc 06 (WHO Five Keys ✅-based; storage-duration table; *B. cereus* deep-dive) | ✅ Covered |
| **J** Special dietary requirements | Diabetes, HT, cholesterol, obesity, underweight, lactose, gluten, allergies, digestive sensitivities; medical-supervision flags | Doc 07 §0 supervision matrix + §1–§14 | ✅ Covered; ⚠️ all condition management remains clinical (by design) |
| **K** Practical family cooking | Schedules, batch prep, shared ingredients, equipment, wastage, leftovers, school/work | Methodology §7; doc 06 §7 batch rules; doc 08 §H; doc 04 §8 tool lists | ✅ Covered |
| **L** Affordable nutrition | Value focus, cost per serving, protein cost, utilization — **without** live price tracking as prerequisite | Methodology §6 + App. D (dated seed prices, R6 log design); doc 03 cost columns | ✅ Covered by design; prices refresh via household log from Stage 1B onward |

**Cross-cutting brief deliverables:** FAQ (doc 08 — 60 Q&As in mandated 5-part format) ✅ · Myths (doc 09 — 32 entries incl. 5 true-beliefs kept) ✅ · Bibliography (doc 10 — S1–S63 with grades + URLs) ✅ · Limitations (doc 11) ✅ · This audit (doc 12).

---

## Part 2 — Final research audit

### 2.1 Domain check — anything asked but not found?
Everything listed in the brief maps to at least one artifact (matrix above). Three **named sub-gaps** remain (not silent):
1. Paediatric/elderly **micronutrient** reference tables (doc 11 §2.1–2.2) → Stage 1C extraction from ICMR-NIN 2020 full book [S2].
2. **Dish-level exactness** — structure complete, numbers estimated (doc 03 §0) → Stage 1C IFCT computation + ±20% pilot gate.
3. **State/district granularity** — TN cuts and district cookbook verification (doc 11 §2.4–2.5) → Stage 1C extension.

### 2.2 Citation audit
- Every significant claim carries an `[S#]` key resolving to doc 10 (source, URL, access date, grade). ✅
- **✅-marked values** (energy/protein tables, WHO keys, GI figures, iron-inhibition %, B12/vit-D prevalence) were taken from fetched/verified primary or near-primary sources (ICMR brief note [S1], WHO fact sheets [S5, S6], named studies). 
- **≈-marked values** are engineering estimates — never presented as measured fact anywhere. 
- Exception convention: the doc 08 FAQ's named RCT (Davy 2008, pre-load water study) was URL-unverified at writing; the independent audit (doc 13) verified it, corrected its journal to *J Am Diet Assoc*, and registered it as [S64]. 
- **No invented citations or statistics were found in this self-audit** — every number traced to either an [S#] key, an explicit estimate label, or a stated household calibration target (doc 03 §1, to be verified at Stage 1A/1B). *Superseded in part by the independent audit (doc 13): three author attributions (S13, S16, S33), one journal name (Q18 Davy) and one publication year (S47) were corrected there; all numbers and statistics themselves stood.*

### 2.3 Numeric-claim audit (spot re-check of load-bearing figures)
| Claim | Value | Consistent across docs? |
|---|---|---|
| Adult sedentary energy | 2110 men / 1660 women kcal | Doc 01 §1.2 = methodology §5 = doc 05 ✅ |
| Protein EAR/RDA | 0.66 / 0.83 g/kg/day | Doc 01 §2.1 = doc 05 ✅ |
| PAR sedentary | 1.40 (not 1.53) | Doc 01 §1.1 = methodology ✅ |
| Anaemia (NFHS-5) | 67.1% / 57.0% / 25.0% | Doc 01 §9 = doc 07 §10 ✅ |
| Diabetes (INDIAB-17) | 11.4% | Doc 01 §9 = doc 07 §1 = README ✅ |
| Tea-iron inhibition | 49–67% | Doc 01 §7 = doc 08 = doc 09 ✅ |
| Free-sugar limit | <10% E (ideally <5%); ICMR 20–25 g/d | Doc 01 §3.1 = doc 07 ✅ |
| Salt | <5 g WHO vs ≈8–11 g intake | Doc 01 §3.2 = doc 07 §2 = doc 11 §3 ✅ |

No contradictions found between documents. The **evidence-level conflicts** (breakfast, ED compensation, ghee, sardine calcium, vit-D cutoffs, salt mean, eggs) are deliberately preserved in doc 11 §3 — they are not data errors.

### 2.4 Contradictory-evidence check
All contested topics identified during research are registered in doc 11 §3 with both sides and a stated handling rule. None was silently averaged or one-sideded.

### 2.5 Family-data-dependent questions
Correctly deferred to Stage 1A (doc 11 §1 lists all eight, mapped to intake fields). No target, price, or preference was assumed anywhere in the library.

### 2.6 Honest completeness statement
**The research phase is complete as scoped for planning-grade use, and explicitly NOT complete in four respects**: (1) dish numbers are estimates until Stage 1C computation; (2) paediatric/elderly micro tables pending; (3) state-level and district culinary detail pending; (4) the contested niches stay contested. Anyone reading this library should treat ✅/≈ labels as the contract.

---

## Part 3 — Implementation recommendations (Stage 1C and beyond)

### 3.1 Build order
1. **1C-a · Calculator module** — implement the requirement engine (per-member: reference [S1] → individualization chain, methodology §5.3) + nutrition validator (L1 meal shape, L3 weekly checks from methodology §5). Data: doc 01 tables + doc 03 rows, IFCT-verified where extractable.
2. **1C-b · IFCT extraction pass** — resolve every "verify IFCT" flag in doc 03 (ragi/sesame/kollu/jaggery rows first — they anchor the millet & iron strategies); extract paediatric/elderly micro tables from [S2].
3. **1C-c · Recipe library schema** — implement doc 04 §8 record fields + doc 02 §10 onboarding notes; load Kongu-first ordering (doc 02 §7 priority ladder) to ~40 recipes before Stage 2.
4. **1C-d · Validators** — the hard-gate set (taste ≥4.0 gate, safety §11 hooks, budget cap, member-energy ±10%); failures fixed pre-presentation (methodology D3).
5. **1D pilot** — 4-week cycle, weekly price log live (supersedes App. D seeds), 10-dish weighed spot-check (±20% gate), 7-family satisfaction metrics (methodology §9.4).

### 3.2 Data-handling rules carried forward
- Raw vs cooked weights **never silently converted** — dual values, explicit conversion notes (doc 03 §5).
- Dual-basis values (sardine calcium) **never averaged** (doc 11 §3).
- Prices: median-of-last-4 household entries; protein-cost ranking recomputed monthly (methodology §6/R6).
- `[Reference]` / `[Individualized]` tagging on every computed target.
- Safety values are gate conditions, not scores: fail = regenerate plan.

### 3.3 What Stage 1A (family intake) must capture — priority list
Fields that unblock the most work first: (1) per-member age/sex/weight/height/activity/health flags; (2) allergy/condition list (priority-0 constraints); (3) weekly food budget; (4) cooking time/burners/equipment incl. freezer; (5) family taste baseline (favourites + reject list); (6) tiffin/fasting/eating-out patterns; (7) 10 current-recipe captures for the pilot library.

### 3.4 Risks the research flagged for the build phase
| Risk | Source | Mitigation |
|---|---|---|
| Estimate drift in dish numbers | doc 03 §0 | Stage 1C ±20% weighed gate before any plan ships |
| Taste-gate failure from over-optimisation | methodology R1/R2 | §5.8 re-score-or-revert rule; no-go list §8.4 |
| Adherence collapse on salt/ED changes | doc 11 §3, doc 07 §2 | Gradual ladders; identity-preservation rules |
| Price staleness | methodology App. D | Household log supersedes seeds from day 1 |
| Medical overreach | doc 07 §0 | Flag-only stance; physician boundary text embedded in outputs |

---

## Closing note

The Stage 1B library (13 files + audit addendum doc 13, ~2,200 lines, 64 registered sources) stands on verified primary standards where it counts — ICMR-NIN 2020 requirement tables, WHO safety keys, FAO protein-quality methodology, named RCTs and national surveys — and labels every estimate honestly. The methodology (Stage 1 v1.1, approved) governs *how* the system is built; this library governs *what it knows*. Next gate: **user review of Stage 1B → Stage 1A family intake**. No meal plan, no member targets, and no preferences are assumed anywhere in these documents.