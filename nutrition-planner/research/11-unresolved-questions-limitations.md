# 11 · Unresolved Questions & Research Limitations

**Stage 1B deliverable 11**
Honesty register required by the brief (Sections 3–4, 6): what this research phase could **not** settle, what conflicts remain, and what needs family-specific or clinical input. No gap is papered over; nothing here blocks Stage 1A except where explicitly marked.

---

## 1. Questions that cannot be answered without family-specific information (deferred to Stage 1A intake)

| Question | Why it needs family data | Intake field |
|---|---|---|
| What are *this family's* energy/protein targets? | Individual targets require actual age/weight/height/activity/health (methodology §5.3) | §2.1 fields 2–7 |
| Which dishes will the family actually accept? | Taste is family-relative; rubric requires panel scoring | §2.1 fields 9–11 |
| What is the true weekly food budget? | Validator needs the household's cap | §2.2 field 1 |
| Which Salem venues & prices apply to *this* kitchen? | Prices vary by venue/day; median-of-4 log needed | §2.2 field 2 |
| Is there a freezer? How large is the fridge? | Batch plan & storage table conformance | §2.2 field 4 |
| Who cooks, how many minutes, how many burners? | Prep-time & logistics validators | §2.2 field 3 |
| Any member's medical conditions/allergies? | Priority-0 constraints | §2.1 fields 7–8, 12 |
| Tiffin needs, fasting days, eating-out pattern? | Plan shape | §2.1 fields 13–14 |

## 2. Research gaps (to close in Stage 1C or later)

1. **Paediatric micronutrient RDAs:** verified only for energy & protein (ICMR 2020 brief note [S1]); calcium/iron/zinc/vitamin values for 1–18 y live in the full ICMR-NIN 2020 book [S2] — exact extraction scheduled at Stage 1C. **Until then, children's micro-validation uses adult-table logic flagged [Reference] — acceptable for planning, not for clinical claims.**
2. **Elderly-specific ICMR bands:** same situation — full book [S2] extraction pending.
3. **Dish-level nutrition:** all values in doc 3 are ±20–30% engineering estimates; exact per-recipe IFCT computation is a Stage 1C deliverable, with a ±20% spot-verification gate on 10 pilot dishes.
4. **TN/state-level data:** national NFHS-5/INDIAB figures used throughout; Tamil Nadu state cuts (anaemia, diabetes, salt) not extracted — Stage 1C extension.
5. **Exact IFCT values for several flagged ingredients** (ragi iron, bajra iron, kollu iron, sesame calcium, jaggery iron, horse-gram profile): recorded as ranges with "verify IFCT" flags in doc 3 — resolution needs IFCT table extraction (the PDF is available [S3]; component-level lookup scheduled).
6. **Rice arsenic & polishing:** not covered in this phase (relevant for brown-rice advice); flag for Stage 1C review.
7. **Indian GI tables for South Indian dishes:** international GI values exist for many TN dishes but were not compiled here; Stage 1C can add a GI column where reliable tables exist (marked per source).
8. **FODMAP loads of traditional dishes:** not quantified; IBS support currently qualitative (doc 7 §9).
9. **Protein DIAAS values for mixed Indian meals:** FAO 2013 methodology cited [S7]; meal-level DIAAS datasets not compiled.
10. **Vitamin D supplementation guidance:** IAP 2021 [S53] exists but paediatric/elderly dosing is clinical — planner only flags.

## 3. Contradictory / contested evidence register (conflicts stated, not averaged)

| Topic | Conflict | How the system handles it |
|---|---|---|
| Breakfast skipping | Cohorts: chronic skipping → worse markers [S44]; RCT meta: weight ↓0.66 kg but LDL ↑9.89 [S45] | Regular breakfast default; no weight-loss framing; individual fasting = doctor-aware choice |
| Energy-density compensation | Passive overconsumption RCTs [S24] vs two-component model with partial compensation above ~1.75 kcal/g [S25] | ED-aware design without relying on compensation; portion geometry dominates |
| Vitamin D prevalence | 14–24% at <12 ng/mL (CNNS [S51]) vs 66% at <20 ng/mL (meta [S52]) | Cutoffs always stated; testing = physician |
| Sardine calcium | ≈1027 mg/100 g whole-bone basis [S41] vs IFCT-basis 42 mg/100 g [S43] | Basis-labelled dual values; "eat-the-bone small fish" framed as preparation-dependent |
| Ghee & CHD | RCT: apoB/non-HDL ↑ vs olive oil [S46]; meta: OR 1.15 ns [S47] | Finishing-fat role; SFA ceiling; no health-halo claims |
| Salt intake mean | 10.98 g/day (systematic review [S13]) vs 8.0 g/day (spot-urine survey [S14]) | Planning range "≈8–11 g"; reduction target unchanged |
| Eggs & mortality | CVD null [S35, S36] vs possible cancer-mortality signal at high intake (low-moderate certainty) [S37] | ≤1/day pragmatic ceiling |
| Tea–iron inhibition magnitude | 49–67% for 1–2 cups in Indian women [S38]; meal-/iron-status-dependent per review [S39] | "≥45–60 min away from meals" rule covers the range |
| Seed-oil fear vs consensus | Online claims vs ICMR/WHO unsaturated-substitution position [S5, S1] | Follow institutional consensus; variety + heat-appropriateness |

## 4. Limitations of this research phase (stated plainly)

1. **No laboratory analysis** — dish/ingredient numbers are composition-engineered estimates, not measurements; the Stage 1C calculator + pilot spot-checks are the correction mechanism (doc 3 §7).
2. **Source access limits** — a subset of sources (Grade B/C: media summaries, education sites) were used only directionally and cross-checked where possible; URL verification was performed during this phase (2026-12-04) for all linked sources; named-standard entries (TRS 916/926, NRC DRIs, FSSAI, ICMR full book) are traceable but were not re-downloaded here. The independent audit (doc 13, 2026-12-04) re-verified the load-bearing primary sources, added [S64] (Davy 2008) with URL, and corrected three author attributions and one publication year in doc 10.
3. **No primary extraction of the full ICMR 2020 book or IFCT PDFs** — verified values came from the brief note [S1] and search-verified summaries; full-table extraction is scheduled (doc 3 §7, gap §2.1–2.2).
4. **Prices intentionally not continuously tracked** (per Stage 1B instruction): methodology Appendix D seed prices are dated (Dec 2026) illustrations; the household's own log governs from Stage 1B.
5. **Culinary descriptions** draw on published regional sources [S54–S58] + established cultural knowledge; dish variants within TN are wide — family recipes (Stage 1A/1B capture) will arbitrate local truth.
6. **Single-analyst synthesis** — this library was compiled in one pass; a second-pass verification against primary PDFs (IFCT component rows; ICMR full-book tables) is the recommended Stage 1C QC step.

## 5. Freshness & maintenance

| Data class | As-of | Refresh trigger |
|---|---|---|
| Requirement standards (ICMR/IFCT/WHO) | 2020/2017/current fact sheets | guideline revision (monitor annually) |
| Epidemiology (NFHS-5, INDIAB-17) | 2019–21 / 2023 | new survey waves |
| Seed prices | 4 Dec 2026 | household weekly log (supersedes) |
| Cuisine catalogue | Dec 2026 literature | family capture + seasonal calendar |

## 6. Open questions for clinical experts (physician/dietitian input needed)

- Member-level: any condition → target setting, supplement decisions, monitoring plan (doc 7 §0 matrix).
- Adolescent girls with heavy menstrual bleeding: iron protocol adequacy vs testing/suppression — paediatrician/gynaecologist.
- Elderly with B12-malabsorption risk: testing frequency & supplement form — physician.
- Diabetics on insulin: cooling/RS3 strategies vs hypoglycaemia [S19] — endocrinologist/dietitian.
- Renal/cardiac comorbidity: potassium & fluid guidance — physician (planner flag-only).

## 7. Bottom line

The evidence base is **strong where it matters most** (ICMR requirements tables ✅, WHO safety keys ✅, iron/bioavailability science ✅, GI/starch science ✅, epidemiological burden ✅) and **honestly weaker** at dish-level precision, state-level cuts, and the contested niches listed above — each with a named resolution path. Nothing here requires guessing: every gap is scheduled or deferred to the family-intake/Stage-1C pipeline.