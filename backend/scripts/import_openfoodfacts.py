#!/usr/bin/env python3
"""
TestAI - Open Food Facts Importer
Fetches and standardizes packaged food product data from Open Food Facts API
and merges them into backend/app/data/foods.json.
"""

import sys
import json
import argparse
import urllib.request
import urllib.parse
from pathlib import Path
from typing import Dict, Any, List, Optional

OFF_SEARCH_URL = "https://world.openfoodfacts.org/cgi/search.pl"
DATA_FILE = Path(__file__).resolve().parent.parent / "app" / "data" / "foods.json"


def fetch_from_openfoodfacts(query: str, page_size: int = 20) -> List[Dict[str, Any]]:
    """Query Open Food Facts JSON API for Indian market products."""
    params = {
        "search_terms": query,
        "search_tag": "countries",
        "tag_contains_0": "contains",
        "tag_0": "India",
        "json": "1",
        "page_size": str(page_size),
        "fields": "code,product_name,brands,categories_tags,nutriments,ingredients_text,additives_tags",
    }
    url = f"{OFF_SEARCH_URL}?{urllib.parse.urlencode(params)}"
    headers = {"User-Agent": "TestAI - ElectronicTongueCollegeProject/1.0 (contact@testai.edu)"}

    print(f"Requesting OFF API: {url[:80]}...")
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=15) as response:
            data = json.loads(response.read().decode("utf-8"))
            return data.get("products", [])
    except Exception as e:
        print(f"Error connecting to Open Food Facts API: {e}", file=sys.stderr)
        return []


def parse_product(prod: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Map Open Food Facts raw product record to TestAI schema."""
    name = prod.get("product_name") or prod.get("product_name_en")
    if not name:
        return None

    nutriments = prod.get("nutriments", {})
    code = prod.get("code", "off_unknown")

    # Additives mapping (e.g. "en:e621" -> "E621")
    raw_additives = prod.get("additives_tags", [])
    additives = []
    for a in raw_additives:
        clean_a = a.replace("en:", "").upper()
        if clean_a.startswith("E"):
            additives.append(clean_a)

    # Categories tag parsing
    cat_tags = prod.get("categories_tags", [])
    category = "packaged_food"
    if any("biscuit" in c or "cookie" in c for c in cat_tags):
        category = "biscuits"
    elif any("snack" in c or "chip" in c or "crisp" in c for c in cat_tags):
        category = "chips_snacks"
    elif any("noodle" in c or "pasta" in c for c in cat_tags):
        category = "instant_noodles"
    elif any("beverage" in c or "drink" in c or "juice" in c for c in cat_tags):
        category = "beverages"
    elif any("dairy" in c or "milk" in c or "cheese" in c for c in cat_tags):
        category = "dairy"

    # Nutrition per 100g
    energy_kcal = float(nutriments.get("energy-kcal_100g", nutriments.get("energy_100g", 0.0) / 4.184))
    sugar_g = float(nutriments.get("sugars_100g", 0.0))
    sat_fat_g = float(nutriments.get("saturated-fat_100g", 0.0))
    sodium_mg = float(nutriments.get("sodium_100g", 0.0)) * 1000.0  # grams to mg
    fibre_g = float(nutriments.get("fiber_100g", 0.0))
    protein_g = float(nutriments.get("proteins_100g", 0.0))

    ingredients_text = prod.get("ingredients_text") or ""
    ingredients = [i.strip() for i in ingredients_text.split(",") if i.strip()] or [name]

    return {
        "id": f"off_{code}",
        "name": name,
        "brand": prod.get("brands") or "Generic",
        "category": category,
        "per_100g": {
            "energy_kcal": round(energy_kcal, 1),
            "sugar_g": round(sugar_g, 1),
            "saturated_fat_g": round(sat_fat_g, 1),
            "sodium_mg": round(sodium_mg, 1),
            "fibre_g": round(fibre_g, 1),
            "protein_g": round(protein_g, 1),
        },
        "ingredients": ingredients,
        "additives": additives,
        "estimated": True,  # Imported from crowdsourced API
    }


def main():
    parser = argparse.ArgumentParser(description="Import packaged foods from Open Food Facts API.")
    parser.add_argument("--query", type=str, default="noodles", help="Search query (e.g. 'biscuits', 'milk', 'chips')")
    parser.add_argument("--limit", type=int, default=10, help="Maximum number of items to import (default: 10)")
    args = parser.parse_args()

    products = fetch_from_openfoodfacts(args.query, page_size=args.limit)
    print(f"Retrieved {len(products)} products from Open Food Facts.")

    imported = []
    for p in products:
        parsed = parse_product(p)
        if parsed:
            imported.append(parsed)

    print(f"Parsed {len(imported)} valid food items.")

    if not DATA_FILE.exists():
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
        existing = []
    else:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            existing = json.load(f)

    existing_ids = {item["id"] for item in existing}
    added_count = 0
    for item in imported:
        if item["id"] not in existing_ids:
            existing.append(item)
            existing_ids.add(item["id"])
            added_count += 1

    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(existing, f, indent=2, ensure_ascii=False)

    print(f"Added {added_count} new products. Total in foods.json: {len(existing)}")


if __name__ == "__main__":
    main()
