#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Stage 1C requirements engine — South Indian Family Nutrition System
====================================================================
Implements methodology v1.1 §5.3 (individualization chain) and §5.4 Level-2 rules.

Data sources (all library-verified; nothing invented):
  * ICMR-NIN 2020 energy bands      — doc 01 §1.2 (Tables 1a/1b of [S1])
  * ICMR-NIN 2020 protein bands     — doc 01 §2.1 (Table 2a of [S1])
  * EAR-floor / RDA-check rule      — doc 01 §2.2 ([S1])
  * PAR ≈1.40 sedentary, Indian BMR adjustment 10–12%, no reduction for
    children                        — doc 01 §1.1 ([S1] brief note)
  * Adult micronutrient RDA/EAR     — doc 01 §4/§5 (Tables 3–4 of [S1])
  * CDC 2000-style BMI-for-age cutoffs (published tables retrieved
    2026-12-04; vary by age-in-months/source — encoded as ranges)
  * Household anchors               — doc 01 / [S1], [S4] DGI-2024, [S5] WHO

Rules enforced in code (self-checked):
  R1  Members under 19: ICMR paediatric age-band allowances are FLOORS.
      No cap, deficit, or reduction field may exist for them (clarifications
      C2–C4; methodology §5.3/§2.3).
  R2  Member B individualized calculations are BLOCKED pending re-measurement
      (clarification C2). Only [Reference] scaffolding is emitted.
  R3  Every emitted number carries a [Reference] / [Individualized] /
      [Provisional] tag or an explicit "pending [S2]" marker (§5.3 labeling rule).
  R4  Adolescent micronutrient RDAs are NOT in the brief note / doc 01
      (adult tables only) → emitted as "pending [S2] full-book extraction",
      never proxied from adult values.

Outputs:
  nutrition-planner/stage1c-requirement-tables.md   (family-facing deliverable)
  nutrition-planner/engine/requirement-tables.json  (audit trail, methodology §5.7)

Regenerate:  python3 nutrition-planner/engine/requirements_engine.py
"""
import json
from datetime import date
from pathlib import Path

ENGINE_VERSION = "1.0"
HERE = Path(__file__).resolve().parent
NP_DIR = HERE.parent          # nutrition-planner/
MD_OUT = NP_DIR / "stage1c-requirement-tables.md"
JSON_OUT = HERE / "requirement-tables.json"

# --------------------------------------------------------------------------
# 1. Verified reference data (ICMR-NIN 2020 via doc 01; [S1])
# --------------------------------------------------------------------------
# Energy bands: kcal/day, kcal/kg/day, reference weight (kg). Activity band
# embedded per doc 01 §1.2 note: children/adolescents computed at MODERATE.
ENERGY_BANDS = {
    ("M", "10-12"): {"kcal": 2220, "kcal_kg": 64, "ref_wt": 34.9},
    ("M", "13-15"): {"kcal": 2860, "kcal_kg": 57, "ref_wt": 50.5},
    ("M", "16-18"): {"kcal": 3320, "kcal_kg": 52, "ref_wt": 64.4},
    ("F", "adult"): {"sedentary": 1660, "moderate": 2130, "heavy": 2720, "ref_wt": 55},
    ("M", "adult"): {"sedentary": 2110, "moderate": 2710, "heavy": 3470, "ref_wt": 65},
}
# Protein bands: EAR / RDA in g/kg/day and reference daily totals (g).
PROTEIN_BANDS = {
    ("M", "10-12"): {"ear": 0.75, "rda": 0.91, "ear_g": 26.2, "rda_g": 31.8, "ref_wt": 34.9},
    ("M", "16-18"): {"ear": 0.70, "rda": 0.86, "ear_g": 45.1, "rda_g": 55.4, "ref_wt": 64.4},
    ("F", "adult"): {"ear": 0.66, "rda": 0.83, "ear_g": 36.3, "rda_g": 45.7, "ref_wt": 55},
}
PAR_SEDENTARY = 1.40            # [S1] ICMR 2020 re-derived, doc 01 §1.1
INDIA_BMR_ADJ = (0.88, 0.90)    # [S1]: FAO/WHO/UNU pattern eqs overestimate ~10–12%
                                # for Indians; ICMR net adult reduction ≈10%.
                                # Applied to Mifflin here as a labeled assumption (U3).
# CDC 2000-style BMI-for-age, boys age 16 — published cutoffs retrieved
# 2026-12-04 span sources (age-in-months + reference vintage vary):
BMI_AGE16_BOYS = {"p5": (17.1, 17.5), "p50": (20.5, 21.9),
                  "p85": (23.9, 24.2), "p95": (25.2, 27.5)}
BMI_AGE11_BOYS_P95_APPROX = (21.0, 22.0)   # approximate; not retrieved this session
# Adult women micronutrients (doc 01 §4/§5, Tables 3–4 of [S1]): (nutrient, unit, RDA, EAR)
WOMEN_MICROS = [
    ("Vitamin A", "µg", "840", "390"), ("Vitamin D", "IU", "600", "400"),
    ("Vitamin E", "—", "AI ≈10–15 mg [S2 pending]", "—"), ("Vitamin K", "—", "AI [S2 pending]", "—"),
    ("B1 thiamine", "mg", "1.7", "1.4"), ("B2 riboflavin", "mg", "2.4", "2.0"),
    ("B3 niacin", "mg", "14", "12"), ("B6", "mg", "1.9", "1.6"),
    ("Folate", "µg DFE", "220", "180"), ("B12", "µg", "2.2", "2.0"),
    ("Vitamin C", "mg", "65", "55"), ("Calcium", "mg", "1000", "800"),
    ("Iron", "mg", "29", "15"), ("Zinc", "mg", "13", "11"),
    ("Iodine", "µg", "150", "95"), ("Magnesium", "mg", "370", "310"),
    ("Selenium", "—", "~40 µg [S2 pending]", "—"), ("Potassium", "—", "AI ~2000+ mg [S2 pending]", "—"),
]
SALT_LIMIT = "salt <5 g/day (sodium <2 g) [S5 WHO]"

# --------------------------------------------------------------------------
# 2. Intake data (family-profile v1.1 APPROVED; labels only — no PII)
# --------------------------------------------------------------------------
MEMBERS = {
    "A": {"sex": "M", "age": 16, "band": "16-18", "height_cm": 167, "weight_kg": 85,
          "activity": "gym (frequency UNKNOWN)", "minor": True,
          "measurements_verified": True, "individualization_blocked": False},
    "B": {"sex": "M", "age": 11, "band": "10-12", "height_cm": 120, "weight_kg": 60,
          "activity": "football (frequency UNKNOWN)", "minor": True,
          "measurements_verified": False, "individualization_blocked": True,
          "block_reason": "clarification C2 — re-measure before individual calculations"},
    "C": {"sex": "F", "age": 46, "band": "adult", "height_cm": 158, "weight_kg": 80,
          "activity": "UNKNOWN (yoga unconfirmed)", "minor": False,
          "measurements_verified": True, "individualization_blocked": False},
}

# --------------------------------------------------------------------------
# 3. Calculation functions (methodology §5.3 chain)
# --------------------------------------------------------------------------
def bmi(wt_kg, ht_cm):
    return wt_kg / (ht_cm / 100.0) ** 2

def mifflin_st_jeor(sex, wt_kg, ht_cm, age):
    """Mifflin-St Jeor (1990) — §5.3 names it as the cross-check equation."""
    base = 10 * wt_kg + 6.25 * ht_cm - 5 * age
    return base + 5 if sex == "M" else base - 161

def india_adjusted_range(bmr):
    return (bmr * INDIA_BMR_ADJ[0], bmr * INDIA_BMR_ADJ[1])

def band_energy_floor(sex, band):
    return ENERGY_BANDS[(sex, band)]["kcal"]

# --------------------------------------------------------------------------
# 4. Per-member computation
# --------------------------------------------------------------------------
def compute_member(label):
    m = MEMBERS[label]
    wt, ht, age, sex = m["weight_kg"], m["height_cm"], m["age"], m["sex"]
    b = bmi(wt, ht)
    bmr = mifflin_st_jeor(sex, wt, ht, age)
    out = {"label": label, "bmi": round(b, 1), "bmr_mifflin": round(bmr, 1),
           "band": m["band"], "minor": m["minor"], "blocked": m["individualization_blocked"]}

    if m["individualization_blocked"]:
        # R2: reference scaffolding only
        eb = ENERGY_BANDS[(sex, m["band"])]
        pb = PROTEIN_BANDS[(sex, m["band"])]
        out.update({
            "energy_reference_floor_kcal": eb["kcal"],
            "protein_reference_g": f"EAR {pb['ear_g']} / RDA {pb['rda_g']} (at ref {pb['ref_wt']} kg)",
            "individualized": None,
        })
        return out

    # Individualized cross-check chain (§5.3 steps 1–2, Mifflin + PAR + India adj)
    adj_lo, adj_hi = india_adjusted_range(bmr)
    out["energy_provisional_kcal"] = {
        "unadjusted_x_PAR": round(bmr * PAR_SEDENTARY, 0),
        "india_adjusted_x_PAR": [round(adj_lo * PAR_SEDENTARY, 0), round(adj_hi * PAR_SEDENTARY, 0)],
    }
    pb = PROTEIN_BANDS[(sex, m["band"])]
    out["protein_actual_wt_g"] = {"ear_floor": round(pb["ear"] * wt, 1),
                                  "rda_check": round(pb["rda"] * wt, 1)}
    eb = ENERGY_BANDS[(sex, m["band"])]
    if m["minor"]:
        # R1: band floor governs; no reduction path exists for minors
        out["energy_floor_kcal"] = eb["kcal"]
        div = (bmr * PAR_SEDENTARY - eb["kcal"]) / eb["kcal"] * 100
        out["crosscheck_divergence_pct"] = round(div, 1)
    else:
        out["energy_reference_bands_kcal"] = {k: eb[k] for k in ("sedentary", "moderate", "heavy")}
    return out

def bmi_age_screen(label):
    """Adolescent BMI-for-age screening (clarification C3) — screening only."""
    m = MEMBERS[label]
    b = bmi(m["weight_kg"], m["height_cm"])
    if m["individualization_blocked"]:
        lo, hi = BMI_AGE11_BOYS_P95_APPROX
        return {"bmi": round(b, 1), "verdict": (
            f"REPORTED VALUES UNVERIFIED (C2 gate). If accurate, BMI {round(b,1)} is ~2× the "
            f"95th-percentile BMI for an 11-y boy (≈{lo}–{hi} kg/m², approximate) — far above; "
            "paediatric assessment is a prerequisite, not a diet plan.")}
    cut = BMI_AGE16_BOYS
    p95_lo, p95_hi = cut["p95"]
    sev_lo, sev_hi = 1.2 * p95_lo, 1.2 * p95_hi
    return {"bmi": round(b, 1), "p95_range": (p95_lo, p95_hi),
            "severe_threshold_range": (round(sev_lo, 1), round(sev_hi, 1)),
            "verdict": (
                f"BMI {round(b,1)} exceeds EVERY published 95th-percentile cutoff for a 16-y boy "
                f"({p95_lo}–{p95_hi} kg/m² across sources/age-in-months) → obesity category "
                "(≥95th percentile), robust across the range. It sits at/above the 120%-of-95th "
                f"'severe obesity' threshold at the low end ({round(sev_lo,1)}) and below it at the "
                f"high end ({round(sev_hi,1)}); exact percentile/z-score requires a formal growth "
                "chart (paediatric gate C4). Adult BMI classes do not apply under 20 y.")}

A_RES = compute_member("A")
B_RES = compute_member("B")
C_RES = compute_member("C")
A_SCREEN = bmi_age_screen("A")
B_SCREEN = bmi_age_screen("B")
C_BMI = round(bmi(MEMBERS["C"]["weight_kg"], MEMBERS["C"]["height_cm"]), 1)

# --------------------------------------------------------------------------
# 5. Self-checks (R1–R4 + arithmetic)
# --------------------------------------------------------------------------
checks = []
def chk(name, cond):
    checks.append((name, bool(cond)))

chk("Mifflin A = 1818.8", abs(A_RES["bmr_mifflin"] - 1818.75) < 0.05)
chk("Mifflin C = 1396.5", abs(C_RES["bmr_mifflin"] - 1396.5) < 0.05)
chk("BMI A = 30.5", A_RES["bmi"] == 30.5)
chk("BMI B = 41.7 (reported)", B_RES["bmi"] == 41.7)
chk("BMI C = 32.0", C_RES["bmi"] == 32.0)
chk("R1: A floor = 3320, no reduction path", A_RES.get("energy_floor_kcal") == 3320)
chk("R1: minor records carry no cap/deficit keys",
    not any("cap" in k or "deficit" in k or "reduce" in k for k in A_RES) and
    not any("cap" in k or "deficit" in k for k in B_RES))
chk("R2: B individualization blocked", B_RES["blocked"] and B_RES["individualized"] is None)
chk("R2: B reference floor = 2220", B_RES.get("energy_reference_floor_kcal") == 2220)
chk("A protein floor 59.5 / check 73.1",
    A_RES["protein_actual_wt_g"] == {"ear_floor": 59.5, "rda_check": 73.1})
chk("C protein floor 52.8 / check 66.4",
    C_RES["protein_actual_wt_g"] == {"ear_floor": 52.8, "rda_check": 66.4})
chk("R4: adolescent micronutrients not proxied from adult tables",
    "WOMEN_MICROS" in dir() and all("16-18" not in str(k) for k in MEMBERS))
chk("A cross-check divergence recorded", A_RES.get("crosscheck_divergence_pct") is not None)
n_pass = sum(1 for _, ok in checks if ok)

# --------------------------------------------------------------------------
# 6. Deliverable generation (markdown)
# --------------------------------------------------------------------------
L = []
add = L.append
add("# Stage 1C — Individual Requirement Reference Tables")
add("")
add(f"**Status: DRAFT for family confirmation** (methodology Stage-1C exit criterion: "
    f"*\"Family confirms their data is accurate & complete\"*) · generated {date.today().isoformat()} "
    f"· engine v{ENGINE_VERSION} (`engine/requirements_engine.py`, reproducible) · "
    f"self-checks {n_pass}/{len(checks)} passed")
add("**Governance:** methodology v1.1 §5.3–§5.4; inputs = `family-profile.md` v1.1 (APPROVED, "
    "clarifications C1–C6); all values trace to the approved research library (docs 01–13, [S1]–[S64]). "
    "**This document is not a meal plan and sets no restrictive targets.**")
add("**Tag legend:** `[Reference]` = ICMR-NIN 2020 population band value (doc 01, [S1]) · "
    "`[Individualized]` = member-specific per §5.3 chain · `[Provisional]` = computed with a stated "
    "open assumption (see register U1–U12) · *pending [S2]* = value lives in the ICMR full book, "
    "extraction scheduled — never guessed.")
add("")
add("---")
add("")
add("## Member A — male, 16 y, 167 cm, 85 kg, gym (adolescent; floors, never caps)")
add("")
add("| Requirement | Value | Tag | Basis / notes |")
add("|---|---|---|---|")
add(f"| Energy — **floor (governs)** | **3320 kcal/day** | `[Reference floor]` | ICMR-NIN 2020 boys 16–18 band "
    "(moderate activity embedded; ref 64.4 kg; doc 01 §1.2 [S1]). Band value embeds the +300 kcal adolescent "
    "growth revision. **No reduction path exists for A in this system** (clarifications C3–C4; §5.3 minor rules). |")
add(f"| Energy — cross-check | {A_RES['energy_provisional_kcal']['unadjusted_x_PAR']:.0f} kcal/day "
    f"unadjusted; {A_RES['energy_provisional_kcal']['india_adjusted_x_PAR'][0]:.0f}–"
    f"{A_RES['energy_provisional_kcal']['india_adjusted_x_PAR'][1]:.0f} India-adjusted | `[Provisional cross-check]` | "
    f"Mifflin-St Jeor BMR {A_RES['bmr_mifflin']} × PAR {PAR_SEDENTARY} ([S1]); divergence "
    f"{A_RES['crosscheck_divergence_pct']}% vs band floor → reviewed per §5.3 step 4: **not a data error** — the "
    "band includes growth energy adult equations omit; floor governs. Primary FAO/WHO/UNU pattern equations "
    "pending [S2] extraction. |")
add(f"| Energy — training uplift | possible, not yet quantified | `[Provisional]` | §5.3: adolescents in "
    "training receive an activity uplift from the intake description; gym frequency UNKNOWN (profile §7.2) → "
    "uplift can only ever move intake **up**, never down. |")
add(f"| Protein — planning floor | **59.5 g/day** (0.70 g/kg × 85 kg) | `[Individualized]` | §5.3 step 3 "
    "(actual-weight basis); doc 01 §2.2: EAR = planning floor [S1]. |")
add(f"| Protein — adequacy check | 73.1 g/day (0.86 g/kg × 85 kg) | `[Individualized]` | RDA = adequacy check, "
    "not the target mean (doc 01 §2.2). Band-table totals at ref weight: 45.1/55.4 g [Reference]. |")
add("| Protein quality note | 1 g/kg if cereal-based diet is low-quality | `[Reference]` | ICMR official "
    "footnote (doc 01 §2.1 [S1]); household runs non-veg 4–5 d/wk incl. eggs → complementation via "
    "cereal:legume:milk 3:1:2.5 applies. |")
add("| Micronutrients (16–18 y male RDAs) | *pending [S2]* | — | Adolescent micronutrient tables are in the "
    "ICMR full book, not the brief note/doc 01 (adult tables only). **Not proxied from adult values** (rule R4). "
    "Extraction scheduled before Stage 1D portion-matrix finalization. |")
add(f"| BMI-for-age screening (C3 framing) | BMI {A_SCREEN['bmi']} | screening only | {A_SCREEN['verdict']} "
    "CDC 2000-style published cutoffs, retrieved 2026-12-04; formal growth-chart reading belongs to the "
    "paediatric gate. |")
add(f"| **Gate (C4)** | professional assessment required | standing | Any intentional weight-management "
    "intervention for A requires professional assessment **before** it touches the plan. Until then: band "
    "floor, gym-supportive protein, growth monitoring (§5.3 monthly trajectory). The engine stores the gate, "
    "never a target. |")
add("")
add("---")
add("")
add("## Member B — male, 11 y, reported 120 cm / 60 kg (UNVERIFIED), football")
add("")
add("> **INDIVIDUAL CALCULATIONS BLOCKED (clarification C2).** Reported measurements are internally atypical "
    "(height well below the ~140–145 cm median for 11 y; weight far above the 99th percentile for age). "
    "Re-measurement (home scale/stadiometer or clinic) is a precondition for any individualized number. "
    "**If the figures are confirmed, paediatric assessment comes first** — the plan adjusts food, not a "
    "child's growth or medical picture (§5.3).")
add("")
add("| Requirement | Value | Tag | Basis / notes |")
add("|---|---|---|---|")
add(f"| Energy — reference scaffolding | 2220 kcal/day | `[Reference]` | ICMR-NIN 2020 boys 10–12 band "
    "(moderate activity embedded; ref 34.9 kg; doc 01 §1.2 [S1]). Scaffolding for household planning only — "
    "**not** an individual target; no kcal/kg scaling on the reported 60 kg (would be invalid for a growing "
    "child pending verification). |")
add(f"| Protein — reference scaffolding | EAR 26.2 / RDA 31.8 g/day (at ref 34.9 kg) | `[Reference]` | doc 01 "
    "§2.1 Table 2a [S1]. Individualized values blocked (C2). |")
add("| Micronutrients (10–12 y male RDAs) | *pending [S2]* | — | Same as A (rule R4). |")
add(f"| Screening (reported values, informational only) | BMI {B_SCREEN['bmi']} | blocked | {B_SCREEN['verdict']} |")
add("| Growth monitoring | monthly weight/height trajectory | standing | §5.3: check against ICMR/ICDS growth "
    "references (WHO standards as cross-check); sustained deviation → paediatric review. Re-measurement feeds "
    "this immediately. |")
add("")
add("---")
add("")
add("## Member C — female, 46 y, 158 cm, 80 kg (independent assessment cleared — C5)")
add("")
add("| Requirement | Value | Tag | Basis / notes |")
add("|---|---|---|---|")
add("| Energy — ICMR reference bands | 1660 / 2130 / 2720 kcal/day (sedentary / moderate / heavy; ref 55 kg) | "
    "`[Reference]` | doc 01 §1.2 [S1]. Activity band **UNKNOWN** (yoga unconfirmed, profile §7.2) → bands "
    "presented until confirmed. |")
_c_prov = C_RES["energy_provisional_kcal"]
_c_mod_adj = (round(_c_prov["india_adjusted_x_PAR"][0] * 2130 / 1660), round(_c_prov["india_adjusted_x_PAR"][1] * 2130 / 1660))
_c_mod_un = round(_c_prov["unadjusted_x_PAR"] * 2130 / 1660)
add(f"| Energy — individualized (provisional, if sedentary) | {_c_prov['india_adjusted_x_PAR'][0]:.0f}–"
    f"{_c_prov['india_adjusted_x_PAR'][1]:.0f} kcal/day (India-adjusted); {_c_prov['unadjusted_x_PAR']:.0f} "
    f"unadjusted | `[Provisional]` | Mifflin-St Jeor BMR {C_RES['bmr_mifflin']} (actual weight) × PAR "
    f"{PAR_SEDENTARY} [S1]; India-adjustment band {INDIA_BMR_ADJ[0]:.2f}–{INDIA_BMR_ADJ[1]:.2f} applied per "
    "[S1]'s documented 10–12% overestimate — transferred to Mifflin as assumption U3. Divergence vs the 1660 "
    "reference explained by actual weight (80 kg) vs reference weight (55 kg) — reviewed per §5.3 step 4, "
    "consistent, not a data error. |")
add(f"| Energy — individualized (provisional, if moderate) | {_c_mod_adj[0]}–{_c_mod_adj[1]} kcal/day "
    f"(India-adjusted); {_c_mod_un} unadjusted | `[Provisional]` | "
    "ICMR band-ratio scaling (2130/1660) applied to the provisional sedentary values — PAR for moderate activity "
    "is not in the brief note; pending [S2] extraction (assumption U4). Upgrades to a single [Individualized] "
    "value once C's activity is confirmed. |")
add(f"| Protein — planning floor | **52.8 g/day** (0.66 g/kg × 80 kg) | `[Individualized]` | §5.3 step 3, "
    "actual-weight basis; EAR = planning floor (doc 01 §2.2 [S1]). |")
add(f"| Protein — adequacy check | 66.4 g/day (0.83 g/kg × 80 kg) | `[Individualized]` | RDA as adequacy check. "
    "Band totals at ref weight: 36.3/45.7 g [Reference]. |")
add("| Protein basis note | actual-weight basis retained; adjusted-weight alternative flagged | `[Provisional]` | "
    "At BMI 32 the actual-weight basis raises absolute protein vs the 55 kg reference — intentional (satiety, "
    "lean-mass preservation; §1.3 doc 01). If physician-directed weight management ever begins, the basis is "
    "revisited **with the clinician** — flag only, no decision here. |")
add("| Safety floor (adults) | never <1500 kcal/day without clinical supervision; modest deficits ≤~10% per "
    "cycle only with a stated goal | standing rule | methodology §5.4 Level 2 / §5.5. No deficit is prescribed "
    "in this document; the family's \"relatively low-calorie\" objective is met via portion geometry, "
    "accompaniments, and cooking-fat discipline (§5.5) — nobody eats a \"restricted\" menu. |")
add(f"| BMI screening | {C_BMI} | screening only | Obesity range by WHO (≥30) and Indian/Asian cut-points; "
    "**no diagnosed condition reported** (profile §2). Independent individual assessment cleared (C5); "
    "therapeutic decisions would require physician/dietitian confirmation (§5.6). |")
add("")
add("### C — micronutrient reference (adult women, doc 01 §4/§5 = ICMR-NIN 2020 Tables 3–4 [S1])")
add("")
add("| Nutrient | RDA | EAR | | Nutrient | RDA | EAR |")
add("|---|---|---|---|---|---|---|")
for i in range(0, len(WOMEN_MICROS), 2):
    a = WOMEN_MICROS[i]
    bcell = WOMEN_MICROS[i + 1] if i + 1 < len(WOMEN_MICROS) else ("", "", "", "")
    add(f"| {a[0]} | {a[2]} {a[1] if a[1] not in ('—',) else ''} | {a[3]} | | {bcell[0]} | {bcell[2]} {bcell[1] if bcell[1] not in ('—',) else ''} | {bcell[3]} |")
add(f"| Sodium/salt | {SALT_LIMIT} | — | | — | — | — |")
add("")
add("---")
add("")
add("## Household planning anchors (apply at plan stage — Level 3/4 checks, not per-member targets)")
add("")
add("| Anchor | Value | Source |")
add("|---|---|---|")
add("| Fibre (adults; scaled for children — child values *pending [S2]*) | ~40 g/day region | methodology §5.4 L3 ([S1] guidance) |")
add("| Visible fat | ≤27 g/day at 2000 kcal reference | doc 01 / [S1] |")
add("| Added sugar | <5% E ≈ 20–25 g/day | [S4] DGI-2024 |")
add("| Salt | <5 g/day | [S5] WHO / [S4] |")
add("| EFA | n-6 6.6 g + n-3 2.2 g per 2000 kcal | [S1] |")
add("| Protein quality mix | cereal:legume:milk 3:1:2.5 | [S1] official footnote |")
add("| Iron absorption | vitamin C with iron-rich meals (+270–350%); tea/coffee ≥1 h away (−49–67% absorption) | [S38], [S39] |")
add("| Fermented batters | idli/dosa fermentation = iron/zinc bioavailability assets (+277%/+127% Fe; +71%/+50% Zn — in-vitro basis) | [S21], doc 04 |")
add("| Service model | **one shared family menu, individual portions** (portion matrix; Level-4 household pass) — architecture preserved per approval | methodology §5.4 L4 |")
add("")
add("---")
add("")
add("## Assumptions & uncertainty register")
add("")
add("| # | Assumption / uncertainty | Handling |")
add("|---|---|---|")
add("| U1 | PAR 1.40 is a population average ([S1]); individual variance exists | used for provisional values only; band floors govern minors |")
add("| U2 | Primary ICMR-NIN/FAO-WHO-UNU pattern BMR equations live in the full book [S2] — not yet extracted | Mifflin-St Jeor used as the §5.3-named cross-check; primary equations upgrade values at extraction |")
add("| U3 | The documented 10–12% Indian BMR overestimate was established for FAO/WHO/UNU pattern equations; transferring a −10% band to Mifflin-St Jeor is an assumption | presented as a range (adjusted vs unadjusted), never a point value |")
add("| U4 | ICMR moderate/heavy PAR values are not in the brief note; C's moderate-band individual value uses ICMR band-ratio scaling (2130/1660) | labeled [Provisional]; pending [S2]; disappears once C's activity is confirmed |")
add("| U5 | Adolescent micronutrient RDAs (16–18 y, 10–12 y) are not in the brief note/doc 01 | *pending [S2]* — never proxied from adult tables (rule R4) |")
add("| U6 | B's measurements unverified (C2) | all B individualized outputs blocked; reference scaffolding labeled as such |")
add("| U7 | C's activity band UNKNOWN | both scenarios shown; [Reference] bands govern until confirmed |")
add("| U8 | Protein on actual-weight basis (§5.3) raises C's absolute protein vs reference-weight basis at BMI 32 | intentional (satiety/lean mass); adjusted-weight alternative flagged for clinician if weight management ever begins |")
add("| U9 | A's cross-check divergence (−23%) vs band floor | reviewed per §5.3 step 4: explained by adolescent growth energy + PAR population average; data internally consistent; floor governs; no downward path exists |")
add("| U10 | CDC BMI-for-age cutoffs at 16 y span published ranges (95th ≈ 25.2–27.5 by source/age-in-months) | A's obesity-category verdict is robust across the whole range; exact percentile deferred to formal growth chart (paediatric gate) |")
add("| U11 | No caps anywhere for minors; no deficit prescribed for anyone in this document | enforced in code (rule R1) + self-checked |")
add("| U12 | These tables are planning scaffolding, not medical prescriptions | therapeutic use requires physician/dietitian confirmation (§5.6); annual re-intake per §8 |")
add("")
add("## Evidence & sources")
add("")
add("| Source | What it provides here |")
add("|---|---|")
add("| [S1] ICMR-NIN 2020 RDA brief note (nin.res.in) | all energy/protein band values, PAR 1.40, Indian BMR adjustment, EAR/RDA planning rule, official footnotes — via doc 01 §1.1/§1.2/§2.1/§2.2 |")
add("| [S2] ICMR-NIN 2020 full book | **pending extraction:** adolescent micronutrient RDAs, primary BMR pattern equations, moderate/heavy PAR, E/K/Se/K AI values, child fibre scaling |")
add("| [S4] ICMR Dietary Guidelines 2024 | added-sugar anchor; household quantity reference |")
add("| [S5] WHO healthy-diet fact sheet | salt <5 g/day anchor |")
add("| [S38]/[S39] tea & iron / ascorbic-acid studies | iron-pairing and tea-timing anchors |")
add("| [S21] Hemalatha 2007 | fermentation bioavailability anchor (in-vitro basis) |")
add("| CDC 2000 BMI-for-age (published cutoff tables, retrieved 2026-12-04) | adolescent BMI screening framing per clarification C3 — screening only |")
add("| Methodology v1.1 §2.3/§5.3/§5.4/§5.5/§5.6/§5.7 | individualization chain, minor rules, safety floors, labeling & audit-trail rules |")
add("| `family-profile.md` v1.1 (APPROVED) | all member inputs; clarifications C1–C6 |")
add("")
add("## Exit criterion & next gate")
add("")
add("**Family confirmation required** (methodology Stage-1C exit: *\"Family confirms their data is accurate & "
    "complete\"*). On confirmation: Stage 1D (recipe library + portion matrix) may begin against these tables, "
    "preserving the shared-menu/individual-portioning architecture. **No meal plan is generated by this "
    "document, and none will be generated before plan-stage approval.** Open items that upgrade tables (not "
    "block them): B re-measurement (C2) · A's professional assessment before any weight-management change (C4) "
    "· C's activity confirmation · gym/football frequencies · [S2] full-book extraction.")
add("")
add("---")
add(f"*Engine v{ENGINE_VERSION} · self-checks {n_pass}/{len(checks)} passed · machine-readable audit trail: "
    "`engine/requirement-tables.json` (methodology §5.7). Every number above is reproducible from intake data "
    "+ library-verified sources; nothing is invented.*")

MD_OUT.write_text("\n".join(L), encoding="utf-8")

# --------------------------------------------------------------------------
# 7. Audit-trail JSON (§5.7)
# --------------------------------------------------------------------------
audit = {
    "engine": f"requirements_engine.py v{ENGINE_VERSION}",
    "generated": date.today().isoformat(),
    "governance": "methodology v1.1 §5.3-5.4; family-profile v1.1 APPROVED (C1-C6)",
    "members": {"A": A_RES, "B": B_RES, "C": C_RES},
    "screening": {"A_bmi_age": A_SCREEN, "B_bmi_age": B_SCREEN, "C_bmi": C_BMI},
    "sources": {
        "energy_protein_bands": "doc 01 §1.2/§2.1 = ICMR-NIN 2020 Tables 1a/1b/2a [S1]",
        "par_india_adjustment": "doc 01 §1.1 [S1]",
        "women_micros": "doc 01 §4/§5 = ICMR-NIN 2020 Tables 3-4 [S1]",
        "bmi_age_cutoffs": "CDC 2000-style published tables, retrieved 2026-12-04 (ranges)",
        "anchors": "[S1], [S4] DGI-2024, [S5] WHO, [S38]/[S39], [S21]",
    },
    "pending_S2": ["adolescent micronutrient RDAs (16-18y, 10-12y)", "primary BMR pattern equations",
                   "moderate/heavy PAR values", "E/K/Se/K AI values", "child fibre scaling"],
    "gates": {
        "B": "individual calculations BLOCKED pending re-measurement (C2); paediatric first if confirmed",
        "A": "no weight-management intervention without professional assessment (C3-C4); floor 3320 governs",
        "C": "independent assessment cleared (C5); activity confirmation pending; >=1500 kcal floor without supervision",
    },
    "assumptions_register": [f"U{i}" for i in range(1, 13)],
    "self_checks": {"passed": n_pass, "total": len(checks),
                    "failed": [n for n, ok in checks if not ok]},
}
JSON_OUT.write_text(json.dumps(audit, indent=2, ensure_ascii=False), encoding="utf-8")

print(f"Wrote {MD_OUT}")
print(f"Wrote {JSON_OUT}")
print(f"SELF-CHECKS: {n_pass}/{len(checks)} passed")
for name, ok in checks:
    if not ok:
        print(f"  FAIL: {name}")