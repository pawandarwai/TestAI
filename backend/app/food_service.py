"""
TestAI - Food Service
Provides search and analysis over Indian packaged food products dataset.
Scores products on-the-fly using the rule-based Nutri-Score & additive audit engine.
"""

import json
from pathlib import Path
from typing import List, Dict, Any, Optional

from .schemas import (
    FoodProduct,
    NutritionPer100g,
    AnalyzeFoodRequest,
    AnalyzeFoodResponse,
)
from .food_scoring import score_food_product, DISCLAIMER

DATA_FILE = Path(__file__).resolve().parent / "data" / "foods.json"


class FoodService:
    def __init__(self):
        self._load_foods()

    def _load_foods(self):
        if not DATA_FILE.exists():
            print(f"Warning: foods.json not found at {DATA_FILE}")
            self.foods = []
            return

        with open(DATA_FILE, "r", encoding="utf-8") as f:
            self.foods = json.load(f)
        print(f"FoodService loaded {len(self.foods)} food products from {DATA_FILE}")

    def reload(self):
        """Reload dataset from disk if modified."""
        self._load_foods()

    def search_foods(self, query: str = "", limit: int = 50) -> Dict[str, Any]:
        """
        Search foods by name, brand, category, or ingredients.
        Applies transparent nutritional and additive safety scoring to results.
        """
        q = query.strip().lower()
        matched = []

        for item in self.foods:
            if q:
                name_match = q in item.get("name", "").lower()
                brand_match = q in item.get("brand", "").lower()
                cat_match = q in item.get("category", "").lower()
                ing_match = any(q in ing.lower() for ing in item.get("ingredients", []))
                if not (name_match or brand_match or cat_match or ing_match):
                    continue

            # Compute dynamic score
            score_res = score_food_product(
                per_100g=item["per_100g"],
                additives=item.get("additives", []),
                name=item["name"],
                category=item.get("category", "packaged_food"),
            )

            product = FoodProduct(
                id=item["id"],
                name=item["name"],
                brand=item.get("brand", "Unknown"),
                category=item.get("category", "packaged_food"),
                per_100g=NutritionPer100g(**item["per_100g"]),
                ingredients=item.get("ingredients", []),
                additives=item.get("additives", []),
                flagged_additives=score_res.get("flagged_additives", []),
                estimated=item.get("estimated", False),
                score=score_res["score"],
                nutri_grade=score_res["nutri_grade"],
                verdict=score_res["verdict"],
                reasons=score_res["reasons"],
                disclaimer=DISCLAIMER,
            )
            matched.append(product)
            if len(matched) >= limit:
                break

        return {
            "query": query,
            "total_matches": len(matched),
            "results": matched,
            "disclaimer": DISCLAIMER,
        }

    def analyze_food(self, req: AnalyzeFoodRequest) -> AnalyzeFoodResponse:
        """
        Score a custom food product from user input nutrition facts, ingredients, and additives.
        """
        score_res = score_food_product(
            per_100g=req.per_100g.model_dump(),
            additives=req.additives,
            name=req.name,
            category=req.category,
        )

        return AnalyzeFoodResponse(
            product_name=req.name,
            score=score_res["score"],
            nutri_grade=score_res["nutri_grade"],
            verdict=score_res["verdict"],
            reasons=score_res["reasons"],
            flagged_additives=score_res["flagged_additives"],
            disclaimer=DISCLAIMER,
        )


food_service = FoodService()
