"""
TestAI - Food Safety & Nutritional Scoring Engine
Nutri-Score inspired, transparent, rule-based scoring system.
Includes nutritional profiling, additive safety auditing (E-numbers),
and actionable reason breakdowns.
"""

from typing import Dict, Any, List, Tuple
from pydantic import BaseModel, Field

DISCLAIMER = "General guidance, not medical advice."

# Flagged Additive Registry (E-Numbers)
FLAGGED_ADDITIVES: Dict[str, Dict[str, Any]] = {
    # High Risk Additives
    "E102": {"name": "Tartrazine", "risk": "HIGH", "penalty": 12, "note": "Artificial yellow azo-dye; linked to hyperactivity in children and allergic reactions."},
    "E110": {"name": "Sunset Yellow FCF", "risk": "HIGH", "penalty": 12, "note": "Artificial azo dye; potential allergen and hyperactivity trigger."},
    "E129": {"name": "Allura Red AC", "risk": "HIGH", "penalty": 12, "note": "Synthetic red dye; restricted in European nations due to hypersensitivity concerns."},
    "E150D": {"name": "Caramel IV (Ammonia Sulphite)", "risk": "HIGH", "penalty": 10, "note": "Manufactured with ammonium & sulphite; contains 4-MeI compound of concern."},
    "E319": {"name": "TBHQ (Tert-Butylhydroquinone)", "risk": "HIGH", "penalty": 14, "note": "Synthetic phenolic antioxidant; potential oxidative stress and immune modulation concerns at higher intakes."},
    "E250": {"name": "Sodium Nitrite", "risk": "HIGH", "penalty": 14, "note": "Preservative; forms potentially carcinogenic nitrosamines under high heat/acidic digestion."},
    "E951": {"name": "Aspartame", "risk": "HIGH", "penalty": 10, "note": "Artificial sweetener classified by WHO IARC as Group 2B (possibly carcinogenic to humans)."},
    "E950": {"name": "Acesulfame Potassium", "risk": "MODERATE", "penalty": 7, "note": "Artificial sweetener; emerging research suggests disruption of gut microbiome."},
    "E955": {"name": "Sucralose", "risk": "MODERATE", "penalty": 6, "note": "High-intensity artificial sweetener; potential impact on gut bacterial biodiversity."},

    # Moderate Risk Additives
    "E150C": {"name": "Caramel III (Ammonia)", "risk": "MODERATE", "penalty": 6, "note": "Ammonia-treated caramel colour; mild immunological controversy."},
    "E211": {"name": "Sodium Benzoate", "risk": "MODERATE", "penalty": 7, "note": "Common preservative; can react with Vitamin C (Ascorbic acid) to form trace benzene."},
    "E220": {"name": "Sulphur Dioxide", "risk": "MODERATE", "penalty": 7, "note": "Sulphite preservative; strong allergen risk for asthmatic individuals."},
    "E223": {"name": "Sodium Metabisulphite", "risk": "MODERATE", "penalty": 7, "note": "Dough conditioner/preservative; sulphite sensitivity warning for asthmatics."},
    "E407": {"name": "Carrageenan", "risk": "MODERATE", "penalty": 6, "note": "Seaweed thickener; potential association with gastrointestinal mucosal inflammation."},
    "E452": {"name": "Polyphosphates", "risk": "MODERATE", "penalty": 5, "note": "Emulsifying salts; excess dietary phosphate intake linked to renal stress."},
    "E621": {"name": "Monosodium Glutamate (MSG)", "risk": "MODERATE", "penalty": 6, "note": "Flavour enhancer; sensitive individuals may experience flushing, headaches, or palpitations."},
    "E627": {"name": "Disodium Guanylate", "risk": "LOW_MODERATE", "penalty": 4, "note": "Purine-based flavour enhancer; individuals with gout should exercise caution."},
    "E631": {"name": "Disodium Inosinate", "risk": "LOW_MODERATE", "penalty": 4, "note": "Purine-based flavour enhancer; often paired synergistically with MSG."},
    "E635": {"name": "Disodium 5'-Ribonucleotides", "risk": "LOW_MODERATE", "penalty": 4, "note": "Combined nucleotide flavour enhancer; caution advised for uric acid sensitivity."},
}


def clean_additive_code(code: str) -> str:
    """Normalize additive strings (e.g. 'e150d', 'E500(ii)', 'E-621' -> 'E150D', 'E500', 'E621')."""
    raw = code.upper().replace("-", "").replace(" ", "").replace("EN:", "")
    if "(" in raw:
        raw = raw.split("(")[0]
    return raw


def score_food_product(
    per_100g: Dict[str, float],
    additives: List[str] = None,
    name: str = "Food Product",
    category: str = "packaged_food",
) -> Dict[str, Any]:
    """
    Compute rule-based food safety and nutritional score (0 - 100).
    Follows official Nutri-Score capping rules (protein bonus capped for high-negative foods).
    """
    if additives is None:
        additives = []

    sugar = per_100g.get("sugar_g", 0.0)
    sat_fat = per_100g.get("saturated_fat_g", 0.0)
    sodium = per_100g.get("sodium_mg", 0.0)
    energy = per_100g.get("energy_kcal", 0.0)
    fibre = per_100g.get("fibre_g", 0.0)
    protein = per_100g.get("protein_g", 0.0)

    reasons: List[str] = []
    penalty_total = 0.0
    bonus_total = 0.0

    # 1. Sugar Scoring (g / 100g)
    if sugar > 30.0:
        pts = 26.0
        reasons.append(f"Critical sugar level: {sugar}g/100g (exceeds 30% of product weight; heavy metabolic strain).")
    elif sugar > 20.0:
        pts = 18.0
        reasons.append(f"High sugar content: {sugar}g/100g (exceeds recommended threshold for packaged foods).")
    elif sugar > 10.0:
        pts = 10.0
        reasons.append(f"Moderate sugar: {sugar}g/100g.")
    elif sugar > 4.5:
        pts = 5.0
    else:
        pts = 0.0
    penalty_total += pts

    # 2. Saturated Fat Scoring (g / 100g)
    if sat_fat > 12.0:
        pts = 24.0
        reasons.append(f"High saturated fat: {sat_fat}g/100g (elevates LDL cholesterol; typical of palm/hydrogenated fats).")
    elif sat_fat > 6.0:
        pts = 16.0
        reasons.append(f"Moderate-to-high saturated fat: {sat_fat}g/100g.")
    elif sat_fat > 2.5:
        pts = 8.0
    elif sat_fat > 1.0:
        pts = 3.0
    else:
        pts = 0.0
    penalty_total += pts

    # 3. Sodium Scoring (mg / 100g)
    if sodium > 1000.0:
        pts = 28.0
        reasons.append(f"Excessive sodium: {sodium:.0f}mg/100g (over 50% of WHO recommended daily sodium limit in 100g).")
    elif sodium > 700.0:
        pts = 20.0
        reasons.append(f"High sodium: {sodium:.0f}mg/100g.")
    elif sodium > 400.0:
        pts = 12.0
        reasons.append(f"Moderate sodium: {sodium:.0f}mg/100g.")
    elif sodium > 150.0:
        pts = 5.0
    else:
        pts = 0.0
    penalty_total += pts

    # 4. Energy Density Scoring (kcal / 100g)
    if energy > 500.0:
        pts = 14.0
        reasons.append(f"Very high energy density: {energy:.0f} kcal/100g.")
    elif energy > 400.0:
        pts = 10.0
        reasons.append(f"High caloric density: {energy:.0f} kcal/100g.")
    elif energy > 250.0:
        pts = 5.0
    else:
        pts = 0.0
    penalty_total += pts

    # 5. Fibre Bonus (g / 100g)
    if fibre >= 6.0:
        bonus = 10.0
        reasons.append(f"High dietary fibre (+{fibre}g/100g): Supports digestive regulation and gut health.")
    elif fibre >= 3.5:
        bonus = 6.0
        reasons.append(f"Good source of dietary fibre (+{fibre}g/100g).")
    elif fibre >= 1.5:
        bonus = 3.0
    else:
        bonus = 0.0
    bonus_total += bonus

    # 6. Protein Bonus (g / 100g)
    # Nutri-Score Rule: If negative penalty is high (>= 30), protein bonus is ONLY granted if fibre >= 4.0g
    # This prevents ultra-processed foods (deep-fried noodles, biscuits) from masking high fat/salt with wheat gluten.
    allow_protein_bonus = (penalty_total < 30.0) or (fibre >= 4.0)

    if allow_protein_bonus:
        if protein >= 12.0:
            p_bonus = 10.0
            reasons.append(f"High protein (+{protein}g/100g): Contributes to daily protein targets and satiety.")
        elif protein >= 7.0:
            p_bonus = 6.0
            reasons.append(f"Good protein content (+{protein}g/100g).")
        elif protein >= 3.0:
            p_bonus = 2.0
        else:
            p_bonus = 0.0
        bonus_total += p_bonus
    else:
        if protein >= 7.0:
            reasons.append(f"Protein ({protein}g/100g) noted, but positive credit restricted due to high sodium/saturated fat balance.")

    # 7. Additives Audit
    additive_penalties = 0.0
    detected_flagged_additives = []
    for raw_code in additives:
        cleaned = clean_additive_code(raw_code)
        if cleaned in FLAGGED_ADDITIVES:
            meta = FLAGGED_ADDITIVES[cleaned]
            detected_flagged_additives.append({
                "code": raw_code,
                "name": meta["name"],
                "risk": meta["risk"],
                "note": meta["note"]
            })
            additive_penalties += meta["penalty"]
            reasons.append(f"Flagged additive [{raw_code} - {meta['name']}]: {meta['note']}")

    # Final Score Calculation
    raw_score = 100.0 - penalty_total + bonus_total - additive_penalties
    final_score = int(round(max(0.0, min(100.0, raw_score))))

    # Determine Verdict & Grade
    if final_score >= 65:
        verdict = "Safe to eat"
        grade = "A" if final_score >= 80 else "B"
    elif final_score >= 42:
        verdict = "Eat in moderation"
        grade = "C"
    else:
        verdict = "Avoid / limit"
        grade = "D" if final_score >= 25 else "E"

    if not reasons:
        reasons.append("Balanced nutrient composition with no high-risk flagged additives.")

    return {
        "score": final_score,
        "nutri_grade": grade,
        "verdict": verdict,
        "reasons": reasons,
        "penalty_score": round(penalty_total, 1),
        "bonus_score": round(bonus_total, 1),
        "additive_penalty": round(additive_penalties, 1),
        "flagged_additives": detected_flagged_additives,
        "disclaimer": DISCLAIMER,
    }
