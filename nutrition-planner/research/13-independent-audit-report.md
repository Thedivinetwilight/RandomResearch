# 13 · Independent Scientific & Technical Audit Report

**Stage 1B audit · performed 2026-12-04 · auditor: independent audit pass over the full research library**
Scope: all 13 Stage 1B documents (docs 01–12 + README), the approved methodology's cited data, and every load-bearing numeric claim. **No meal plan was generated; no family intake was started.** Classification scale (per audit instruction): `VERIFIED` / `VERIFIED WITH LIMITATIONS` / `INCORRECT` / `UNSUPPORTED` / `REQUIRES FURTHER RESEARCH`.

---

## 1. Audit method

1. **Scripted consistency checks** — citation-key resolution across all docs; Atwater arithmetic (4P+4C+9F vs stated kcal) on every prepared-dish row; cross-document numeric consistency (energy/protein/anaemia/diabetes/salt values); artifact sweeps (placeholders, stray characters).
2. **Primary-source re-verification** — full re-fetch and cell-by-cell comparison of the ICMR-NIN 2020 brief note (Tables 1a, 1b, 2a, 3, 4); ICMR Dietary Guidelines 2024 PDF; 10 primary studies re-fetched (PMIDs 16969377, 37301218, 35429987, 25056502, 18400710, 34794522, 38825014, 28802292, 36604939 + Indian Pediatrics full text); targeted verification searches for the remaining load-bearing sources (S13, S16, S35, S45, S47, S48, S51, Davy 2008).
3. **Document-by-document claim review** — all 60 FAQ entries; safety guide temperature/storage tables; paediatric tables; cooking-science claims; special-diet supervision matrix; myth verdicts.
4. **Correction policy** — demonstrable errors corrected in place (all listed in §5); uncertain claims left unmodified and flagged (all listed in §6).

---

## 2. Findings by audit focus area

### 2.1 The +277% iron bioaccessibility claim (idli) — `VERIFIED WITH LIMITATIONS`
- **Source confirmed verbatim:** Hemalatha S, Platel K, Srinivasan K. *Eur J Clin Nutr* 2007;61(3):342-8 (PMID 16969377): fermented rice+black-gram batter (2:1 idli, 3:1 dosa) raised **iron bioaccessibility by 277% (idli) / 127% (dosa)**; **zinc bioaccessibility 71% / 50%**. The docs' numbers are exact.
- **Limitations that must travel with the claim:**
  1. **In-vitro** simulated-digestion basis — not human absorption or iron-status outcomes. Docs 01 §10 and 04 §8 already label this correctly ("human translation directional").
  2. **Composition-specific:** the same study found multi-legume **dhokla-type batter gained no mineral benefit** (phytate persisted), and **germination lowered zinc bioaccessibility** (−38%/−44%) while raising iron (+20–62%). Docs 01 §5 and 04 §4 previously omitted this; nuance notes **added** during this audit.
  3. Baseline-dependent: percentage gains depend on the starting bioaccessibility of the unfermented batter.
- **Verdict:** the claim as used (fermented idli/dosa batter = iron-bioavailability asset) is sound and correctly hedged; now more completely hedged.

### 2.2 The 10–12% Indian BMR adjustment — `VERIFIED`
Re-fetched the ICMR-NIN brief note. Verbatim: FAO/WHO/UNU equations "can **overestimate the BMR by 10-12%**"; ICMR 2010 applied a 5% reduction, 2020 applied **another 5%** for adults; recommended adult energy is therefore "**lower by 3 to 8 kcal/kg/day**" vs 2010; **no reduction for children** (no evidence Indian children's BMR is lower). Also verbatim: **PAR recalculated from 1.53 → 1.40** for sedentary Indians. Doc 01 §1.1 states all of this accurately. The "thin-fat phenotype" gloss is an interpretation consistent with the source's body-composition rationale.

### 2.3 All ICMR-NIN numerical reference values — `VERIFIED` (one source-internal inconsistency noted)
Cell-by-cell comparison of doc 01 §1.2/§2.1/§4/§5 and doc 05 §1 against the brief note tables:
- **Energy (Tables 1a/1b):** all 20 rows match exactly (2110/2710/3470; 1660/2130/2720; +350; +600/+520; 530/660; 1070-range; 1360; 1700; 2220/2060; 2860/2400; 3320/2500; reference weights 65/55/5.8/8.5/12.9/18.3/25.3/34.9/36.4/50.5/49.6/64.4/55.7; kcal/kg columns all consistent). The +300 (boys 16–18) and +110 (boys 13–15) revision figures match the Difference column exactly.
- **Protein (Table 2a):** all 21 rows match exactly (0.66/0.83 adults; 1.16/1.40 infants … 0.67/0.83 girls 16–18; all gram totals; pregnancy +7.6/+9.5, +17.6/+22.0; lactation +13.6/+16.9, +10.6/+13.2). Both official footnotes (1 g/kg cereal-based low-quality diets; 3:1:2.5 cereal–legume–milk) quoted verbatim.
- **Vitamins (Table 3/4) & minerals:** every value in doc 01's tables matches (A 1000/460·840/390; D 600/400; B1 1.8/1.5·1.7/1.4; B2 2.5/2.1·2.4/2.0; B3 18/15·14/12; B6 2.4/2.1·1.9/1.6; folate 300/250·220/180; B12 2.2/2.0; C 80/65·65/55; Ca 1000/800; Fe 19/11·29/15; Zn 17/14·13/11; iodine 150/95; Mg 440/370·370/310). Visible fat ≤27 g @2000 kcal and EFA 6.6 g/2.2 g verbatim. EAR-planning and "RDA not for menu planning" recommendations verbatim. Selenium/potassium/vitamin E/K AI values were **not** in the brief note and are correctly deferred to the full book [S2] — honest handling.
- **Limitation found (in the source itself):** Table 1a lists 1–3 y energy as **1070** while Table 1b lists **1110** — and Table 1b's own kcal/kg column (83 × 12.9 kg ≈ 1070) supports 1070. The docs carry the range "1070–1110"; a source-inconsistency footnote was **added** to docs 01 §1.2 and 05 §1.1. (Minor: the source describes RDA as both "97.5th percentile" and "upper 95th percentile" in different paragraphs; docs follow the 97.5th, consistent with standard DRI practice.)

### 2.4 Raw vs cooked recipe calculations — `VERIFIED` (arithmetic) / `VERIFIED WITH LIMITATIONS` (basis)
- **Internal arithmetic checks all pass:** 1 kappal raw rice 190 g × ≈3.46 kcal/g = 657 ≈ "660 kcal" ✅; protein 190 × 0.07 = 13.3 ≈ "13 g" ✅; cooked 125–135 kcal/100 g × ≈190 g/kappal = 240–260 ✅; raw→cooked ×2.5–3 consistent with 190 g → 450–550 g ✅; 2710 kcal man scaling 250 g → 339 g ≈ "300–340 g" ✅; 1 tsp oil 4.5 g ≈ 40 kcal ✅; 1 medium egg 70–80 kcal / 6.3–7 g protein ✅.
- **Atwater check on all 33 prepared-dish rows (doc 03 §3):** every row's stated kcal is within ±14% of 4P+4C+9F at range midpoints (worst: meen kuzhambu −13.8%; all others ≤12%) — no internally inconsistent dish row.
- **Limitations:** all dish values remain declared ±20–30% engineering estimates (doc 03 §0 — correct labelling); kappal volume is household-variable (240 ml is a declared standard; doc flags Stage 1A/1B recalibration — correct); the S19 trial's own cooked-rice composition (104 kcal/100 g, Polish variety basis) differs from doc 03's 125–135 — variety/water-basis variance, covered by the Stage 1C ±20% weighed gate.

### 2.5 Estimated nutritional values & uncertainty ranges — `VERIFIED WITH LIMITATIONS`
The ✅/≈ labeling convention is applied consistently; dual-basis values (sardine calcium 382 vs 42 vs 1027 mg) are never averaged; the Stage 1C verification plan (IFCT lookup + ±20% weighed spot-check on 10 pilot dishes) is correctly specified as a **pre-use gate**. Residual item: specific "verify IFCT" flags (ragi/sesame/kollu/jaggery/sardine rows) remain open by design.

### 2.6 Cooking, fermentation & nutrient-retention claims — mostly `VERIFIED`; two `INCORRECT` items corrected
- **Verified:** broccoli vitamin C retention 92/91/78/66% (Galgano 2007, J Food Sci — actual 92.4/90.6/77.6/65.8%; rounding accurate; sulforaphane pressure-cooking advantage accurate); *B. cereus* mechanism (spores survive cooking; emetic toxin heat-stable; reheating kills bacteria not toxin); Maillard/acrylamide temperature guidance; fermentation microbiology (Leuconostoc → lactobacilli succession) consistent with S23 + literature; oil-uptake 10–30% labeled as engineering range (plausible); piperine–curcumin +2000% (Shoba 1998, PMID 9619120 — landmark, correctly dose-hedged as supplement-level).
- **INCORRECT → corrected:**
  1. **Doc 04 §2: "ghee burns at moderate heat"** — false; ghee's smoke point is high (~200–250 °C, milk solids removed). The finishing-fat recommendation stands but on correct grounds (delicate aroma + SFA density, not burn risk). Corrected in place.
  2. **RS3 attribution (docs 01 §3.1, 07 §1, 08 Q4):** "0.64 → 1.65 g/100 g" was cited to [S19, S20], but those figures come from **S20 only** (Grade-C summary, RS3 fraction); the S19 T1D trial measured **total RS 7.5 → 12.0 g/100 g** (verified in full text). All three locations re-attributed with both bases stated.
  3. **Doc 06 §4 onset times:** "vomiting, 6–12 h onset" conflated the forms — standard toxicology: emetic 0.5–6 h, diarrhoeal 6–15 h. Corrected.
- **Stray artifact** `°C?` in doc 04 §2 removed.

### 2.7 Paediatric nutritional references — `VERIFIED` (tables) / `REQUIRES FURTHER RESEARCH` (micronutrients)
- All paediatric energy/protein values match ICMR 2020 exactly (§2.3 above); the adult-vs-paediatric hard-distinction table (doc 05 §11) is consistent with the sources; "no calorie caps for growers" is a methodology rule, not a factual claim.
- **CNNS vitamin D verified against full text:** Rana G et al., *Indian Pediatr* 2023;60(3):202-206 (PMID 36604939): VDD <12 ng/mL = **13.7% (1–4 y), 18.2% (5–9 y), 23.9% (10–19 y)**; **girls 34.3% vs boys 13.8%** in adolescents — the docs' "34% vs 14%" is accurate.
- **Corrected:** doc 05 §12 cited "[S53 context]" for growth standards — S53 is the IAP vitamin-D guideline, not a growth-standards source. Re-cited as named standards. Doc 05 §3's school-performance claim was over-attributed to [S44] (an adult metabolic-outcomes study) — reworded to what the evidence supports.
- **Hedged:** doc 05 §8's assertion "ICMR elderly bands exist in the full book" is unverified (the brief note shows adult bands only) — reworded to "confirm from full book at Stage 1C."
- **Open (by design):** paediatric **micronutrient** RDAs live in the full ICMR book [S2] — extraction scheduled Stage 1C; correctly not guessed anywhere.

### 2.8 Food-safety recommendations — `VERIFIED` (one correction)
WHO Five Keys values exact (70 °C cook; 5–60 °C danger zone; <5 °C cold; >60 °C hot; ≤2 h room temp); USDA two-stage cooling (60→21 °C/2 h; 21→5 °C/4 h) exact; *B. cereus*, *Staph* (heat-stable enterotoxin), *C. perfringens* (spores), *Listeria* (≤5 °C growth), *Vibrio*, Hepatitis A mechanics all standard and correctly applied; "no honey <1 y" correct; poultry wash-free handling consistent with WHO position; egg/Salmonella and tiffin hot-hot/cold-cold rules sound. Storage-duration table values are consistent with USDA/FDA defaults and are explicitly labeled household defaults pending pilot validation — appropriate. The one error (onset times) is corrected in §2.6.3.

### 2.9 All 60 FAQ answers — 55 `VERIFIED` as written; 5 corrected; 0 dangerous
Every entry was read against the verified evidence base. The 60 answers are scientifically sound overall; the mandated 5-part format is followed throughout; exceptions/medical boundaries are consistently present. Corrections applied:
| Q | Issue | Class | Action |
|---|---|---|---|
| Q4 | RS3 figures attributed to [S19,S20]; belong to S20 (RS3 fraction) vs S19 (total RS 7.5→12.0) | INCORRECT (attribution) | fixed, both bases stated |
| Q5 | Millet target quoted without the guideline's adult-specific 20–30% / children-≤10 20% table figures | VERIFIED WITH LIMITATIONS | nuance added |
| Q15 | "diet quality" outcome attributed to [S44], which studied adult waist/insulin/lipids | INCORRECT (attribution) | reworded to what S44 supports |
| Q18 | Davy 2008 cited to *Obesity* with "weight-loss benefits"; actual: *J Am Diet Assoc*, acute meal-intake reduction (−74 kcal, ~13%, n=24 obese older adults) | INCORRECT (journal + outcome) | fixed; registered as [S64] with verified URL — resolves the library's one citation-exception |
| Q29 | "2–3×" band difference vs the example's 3.2× | minor | fixed to "~2–3×+ (≈3.2×)" |
All other 55 entries: values, evidence grades and exceptions verified or consistently hedged (e.g., Q25 oil-reuse limits labeled practice-consensus with FSSAI pointer; Q43 jaggery flagged variable; Q49 organic evidence labeled mixed).

### 2.10 Claim-to-source coverage — `VERIFIED WITH LIMITATIONS`
- **Citation keys:** every `[S#]` used resolves to doc 10 (59 used; S26/S60 defined-but-uncited — harmless; S10 similarly unused). No orphan citations.
- **Re-verified this audit against primary sources:** S1 (full tables), S4 (plate figures + ≤45% cereals + millets + sugar 20–25 g + protein-supplement caution), S5 (fat/salt/sugar/trans figures; fibre attribution refined), S6, S7, S11 (men 25.0%/women 57.0%/children 67.1% — multi-source confirmed), S12 (all six prevalences exact), S13 (10.98 g exact), S16 (83/67 exact), S17 (57.6/73/79.6 exact), S19 (trial + full-text RS values), S21 (verbatim), S24 (+240 kcal exact), S27/S28, S29 (exact), S33 (0.24/0.40 exact), S35 (HR 0.99 exact), S38 (49/66/67% + 270/343/291/350% exact), S45 (−0.66 kg + 9.89 mg/dL exact), S46 (apoB +0.09, non-HDL +0.53 exact), S47 (OR 1.15 exact; year corrected), S48 (51% + subgroup figures exact), S51 (full text), S53 (named), S59 (named, values standard), S62/S63 (named).
- **Not re-fetched (left as labeled):** S15 (Grade C, labeled), S20/S23/S30/S32 (Grade C/B, labeled directional), S31 (Grade B, range plausible), S37 (hedged RR 1.20), S41/S43 (dual-basis sardine Ca — S41's journal (lapinjournals.com *Int J Zoo Env Lif Sci*) could not be quality-assessed; **REQUIRES FURTHER RESEARCH**; the dual-basis labeling is the correct mitigation), S42 (382 mg consistent with USDA canned-sardine basis), S44 (+4.6 cm effect size not re-fetched; direction consistent), S49 (Grade B compilation), S50, S52 (66.4% not re-fetched; consistent with known meta-analytic range), S54–S58 (cultural sources, B/C, used descriptively), S61 (book).
- **Newly added:** **S64** (Davy 2008, *J Am Diet Assoc*, doi 10.1016/j.jada.2008.04.013) with verified URL.

---

## 3. Cross-document numeric consistency — `VERIFIED`
2110/1660, 2710, 0.66/0.83, 44.9 g, 29/19 mg iron, 67.1/57.0/25.0%, 11.4/15.3/35.5/28.6/39.5/81.2%, 10.98 vs 8.0 g salt, 49–66/67% tea, +270–350% vitamin C, +277/+127% fermentation, 92/78/66% retention, 0.24/0.40 g/kg MPS, −0.66 kg/+9.89 breakfast, apoB +0.09/non-HDL +0.53, OR 1.15 — all consistent across docs 01/03/05/07/08/09/11/12 after this audit's edits. No contradictions found between documents.

## 4. Scripted-check results
- **Atwater arithmetic:** 33/33 dish rows pass (max deviation −13.8%).
- **Citation resolution:** 100% of used keys defined.
- **Artifact sweep:** zero placeholders, zero CJK/stray characters, zero broken cross-references after corrections (the `doc 6 §g` family — 5 occurrences — and two `?` artifacts removed).
- **Staple-math chain:** raw↔cooked↔kcal↔protein mutually consistent (§2.4).

---

## 5. Corrections applied (all demonstrable errors; 38 edits across 11 files)

| # | File · location | Before → After | Why |
|---|---|---|---|
| 1 | doc 10 · S13 | "Mohan A. et al." → **Johnson C, Praveen D, Pope A, Raj TS, Pillai RN, Land MA, Neal B** + PMID 27755388 + I²≈100% note | Author attribution wrong (verified via Monash record) |
| 2 | doc 10 · S33 | "Drummond MJ et al." → **Moore DR, Churchward-Venne TA, Witard O, Breen L, Burd NA, Tipton K, Phillips SM** + borderline-p note | Drummond wrote the companion commentary, not the paper |
| 3 | doc 10 · S16 | "Thomas, Wolever et al." → **Wolever TMS, Jenkins DJA, et al.** + diabetic-subject (n=18) note | "Thomas" is Wolever's first name misparsed as surname; GI measured in diabetics |
| 4 | doc 10 · S47 | "*Progress in Nutrition* **2027?**" → **2025;27(3):16889** + primary URL (mattioli1885journals) + Aulesa/Fernandez affiliation | Impossible year; primary source located during audit |
| 5 | doc 10 · S4 | added milk/curd 300 ml; millet nuance (text 30–40%; table 20–30% adults / 20% children ≤10) | Plate description incomplete; single millet figure was only half the guideline |
| 6 | doc 10 · S12 | added dyslipidaemia subset denominator + "press-figure" caveat for ~101 M/~136 M | Denominator and absolute-count provenance clarified |
| 7 | doc 10 · S5 | fibre ≥25 g re-attributed to WHO/FAO chronic-disease guidance (value unchanged) | Fact sheet does not carry the fibre figure |
| 8 | doc 10 · new **S64** | Davy 2008, *J Am Diet Assoc*, doi, verified URL | Resolves the library's one unverified named citation |
| 9 | doc 01 §1.2 | 1–3 y source-inconsistency footnote (Table 1a 1070 vs 1b 1110) | Source-internal conflict surfaced by audit |
| 10 | doc 01 §2.3 | MPS caveat: retrospective pooling; older breakpoint p=.055 | Precision about evidence strength |
| 11 | doc 01 §3.1 | RS3 re-attribution (0.64→1.65 = S20; S19 total RS 7.5→12.0) | Attribution error |
| 12 | doc 01 §3.2 | ghee row cross-ref "§3.3" → "below (§3.2)" | Broken internal reference |
| 13 | doc 01 §5 | S21 nuance: dhokla null result; germination ↑Fe ↓Zn; in-vitro basis | Completeness — the cited study's full findings |
| 14 | doc 01 §9 | note: ~101 M/~136 M = press figures; dyslipidaemia subset denominator | Provenance |
| 15 | doc 01 §10 | tea range "(21–67%)" → "49–67% for 1–2 cups [S38]" | **21% lower bound was unsupported by any cited source** |
| 16 | doc 03 §2.1 | Varagu row: "(kambu/short-grain millet)" → "(little millet/short-grain — Tamil *varagu*; distinct from kambu/pearl millet)" | Internal contradiction with the kambu row two lines above |
| 17 | doc 03 §4 | millet-share nuance (text vs body-weight table) | Same as #5 |
| 18 | doc 04 §2 | "ghee burns at moderate heat" → high smoke point (~200–250 °C); finishing-fat rationale corrected; stray `°C?` removed | **Factual error** |
| 19 | doc 04 §4 | S21 composition-specificity nuance added | Same as #13 |
| 20 | doc 05 ×5 | broken cross-reference "doc 6 §g" → "doc 6 §7, §11" | Section §g does not exist |
| 21 | doc 05 §1.1 | 1–3 y source-note added | Same as #9 |
| 22 | doc 05 §3 | school-performance claim reworded ("anchors the day," not "boosts grades") | [S44] does not support school-performance claims |
| 23 | doc 05 §8 | "ICMR elderly bands exist in the full book" → "confirm from full book at Stage 1C; brief note shows adult bands only" | Unsupported assertion about [S2] contents |
| 24 | doc 05 §12 | "[S53 context]" for growth standards → named standards (S53 is the IAP vitamin-D guideline) | Mis-citation |
| 25 | doc 06 §4 | onset "6–12 h" → emetic 0.5–6 h / diarrhoeal 6–15 h | Conflated the two *B. cereus* forms |
| 26 | doc 07 §1 | RS3 figures re-attributed (S20 fraction / S19 total) | Same as #11 |
| 27 | doc 07 §2 | "[S14 context]" CVD-death claim → WHO/GBD named-context + Stage 1C cleanup note | Loose sourcing |
| 28 | doc 08 Q4 | RS3 re-attribution | Same as #11 |
| 29 | doc 08 Q5 | millet nuance | Same as #5 |
| 30 | doc 08 Q15 | S44 outcome reworded | Same as #22 |
| 31 | doc 08 Q18 | Davy: journal *Obesity*→*J Am Diet Assoc*; "weight-loss benefits"→acute ~74 kcal (~13%) meal-intake reduction; [S64] added | **Wrong journal + wrong outcome class** |
| 32 | doc 08 Q29 | "2–3×" → "~2–3×+ (≈3.2×)" | Example exceeded the stated range |
| 33 | doc 09 M24 | "(97%? — physiologically rigid)" → "narrow physiological range (≈7.35–7.45)" | Residual drafting artifact (an earlier fix had not persisted) |
| 34 | doc 11 §3 | tea row "21% to 66%" → "49–67% [S38]" | Same as #15 |
| 35 | doc 11 §4.2 | audit note added (S64 added; attributions corrected) | Record-keeping |
| 36 | doc 12 §2.2 | Davy exception marked resolved via S64; self-audit claim annotated as superseded in part by doc 13 | Honesty about the audit findings |
| 37 | doc 12 closing | "13 files, 63 sources" → "13 + audit addendum, 64 sources" | Count update |
| 38 | README | index row 13 added | Index completeness |

---

## 6. Claims deliberately NOT changed (uncertain — flagged, not silently modified)

| Claim | Location | Class | Status |
|---|---|---|---|
| Sardine Ca 1027 mg/100 g (whole-with-bones) | docs 01/03/08; S41 | REQUIRES FURTHER RESEARCH | Source journal (lapinjournals.com) could not be quality-assessed; dual-basis labeling (42 IFCT-basis vs 382 USDA-consistent vs 1027 study-basis) is the correct mitigation and is retained |
| Jaggery "≈90–95 g sugars/100 g" | doc 03 §2.3, doc 08 Q43 | REQUIRES FURTHER RESEARCH | Possibly total carbohydrate rather than sugars; "verify IFCT" flag already present |
| "Current cereal intakes 50–70% of energy" | doc 01 §3.1 | REQUIRES FURTHER RESEARCH | Contextual claim, plausible per DGI discussion; not re-verified this phase |
| Vit D 66.4% at <20 ng/mL (S52) | docs 01/05/11 | VERIFIED WITH LIMITATIONS | Not re-fetched; consistent with known meta-analytic range; cutoff-dependence already stated |
| Breakfast cohort effect sizes (+4.6 cm waist; S44) | doc 10; docs 05/08 | VERIFIED WITH LIMITATIONS | Direction multi-source consistent; exact effect size not re-fetched |
| Egg cancer-mortality RR 1.20 (S37) | docs 01/08/09 | VERIFIED WITH LIMITATIONS | Already hedged "possible, low-moderate certainty" in-file |
| Lactose 27–66% / South-India 60–80% (S31/S32) | doc 07 §6 | VERIFIED WITH LIMITATIONS | Grade B/C sources; range-labeled, never single-numbered — correct handling retained |
| Non-veg B12 deficiency 50.8% (S49) | docs 01/08 | VERIFIED WITH LIMITATIONS | Grade B compilation; plausible; labeled |
| Edible oil 8.2→23.5 kg/capita (S15) | docs 01/03/07/08 | VERIFIED WITH LIMITATIONS | Grade C media aggregation, labeled; used directionally only |
| Oil uptake 10–30% of product weight | doc 04 §5 | VERIFIED WITH LIMITATIONS | Labeled engineering range; food-specific variance stated |
| Davy longer-term weight effects | doc 08 Q18 | REQUIRES FURTHER RESEARCH | The 2008 JADA trial is acute-intake only; any 12-week preload trial needs its own citation before use (noted in Q18) |
| Storage-duration table | doc 06 §3 | VERIFIED WITH LIMITATIONS | USDA/FDA-consistent defaults, explicitly labeled "validated against this fridge in pilot" — correct design |

## 7. Residual risks & Stage 1C carry-forward (unchanged from doc 11, re-confirmed by this audit)
1. Paediatric/elderly **micronutrient** tables — full-book [S2] extraction.
2. IFCT exact rows for flagged ingredients (ragi, sesame, kollu, jaggery, sardine) + per-dish computation with ±20% weighed gate.
3. S41 journal quality assessment; TN-state-level epidemiological cuts; rice-arsenic note; FODMAP loads; meal-level DIAAS; TN-dish GI table.
4. The contested-evidence register (doc 11 §3) stands — nine conflicts preserved with handling rules, none resolved by averaging.

## 8. Audit verdict

**The library is scientifically sound for planning-grade use after the 38 corrections above.** Every load-bearing number traced to a verified primary source or carries an explicit estimate label; the ICMR reference tables match the official brief note cell-for-cell; the two most-audited claims (277% idli iron; 10–12% BMR adjustment) are verbatim-accurate with their limitations now fully stated. The errors found were citation-level (authors, journal, year) or attribution-level (which study measured what) — **no fabricated statistics and no unsafe recommendation was found**. Uncertain claims were flagged, never silently altered.

**Boundary compliance:** no meal plan generated; no family data assumed; no intake started; taste-first philosophy (methodology v1.1) untouched by any correction.

**Next gate:** user review of this audit + the corrected library → approval decision → Stage 1A (family intake) only on approval.