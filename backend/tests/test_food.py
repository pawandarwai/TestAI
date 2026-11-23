"""
TestAI - Test Suite for Food Product Search, Nutri-Score, and Additive Analysis
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.food_scoring import DISCLAIMER

client = TestClient(app)


def test_food_search_default():
    """Verify searching without query returns the catalog with scores."""
    response = client.get("/api/food/search")
    assert response.status_code == 200
    data = response.json()

    assert data["total_matches"] >= 50
    assert len(data["results"]) >= 50
    assert data["disclaimer"] == DISCLAIMER

    first = data["results"][0]
    assert "name" in first
    assert "brand" in first
    assert "category" in first
    assert "per_100g" in first
    assert 0 <= first["score"] <= 100
    assert first["verdict"] in ["Safe to eat", "Eat in moderation", "Avoid / limit"]
    assert isinstance(first["reasons"], list)
    assert len(first["reasons"]) > 0


def test_food_search_query_maggi():
    """Verify searching for Maggi returns noodles with sodium & additive warnings."""
    response = client.get("/api/food/search?q=maggi")
    assert response.status_code == 200
    data = response.json()

    assert data["total_matches"] >= 1
    maggi = next((p for p in data["results"] if "Maggi 2-Minute" in p["name"]), None)
    assert maggi is not None
    assert maggi["brand"] == "Nestlé"
    assert maggi["category"] == "instant_noodles"
    # Maggi noodles have high sodium (~1020mg) and saturated palm oil fat
    assert maggi["score"] < 50
    assert maggi["verdict"] in ["Avoid / limit", "Eat in moderation"]
    assert any("sodium" in r.lower() for r in maggi["reasons"])


def test_food_search_healthy_product():
    """Verify wholesome whole grains receive 'Safe to eat' verdict."""
    response = client.get("/api/food/search?q=quaker")
    assert response.status_code == 200
    data = response.json()

    quaker = next((p for p in data["results"] if "Quaker" in p["name"]), None)
    assert quaker is not None
    assert quaker["score"] >= 70
    assert quaker["verdict"] == "Safe to eat"
    assert any("fibre" in r.lower() for r in quaker["reasons"])


def test_food_analyze_unhealthy():
    """Verify custom analysis penalizes high sugar, saturated fat, sodium, and toxic additives."""
    payload = {
        "name": "Super Sweet Fizzy Drink",
        "brand": "DangerBrand",
        "category": "beverages",
        "per_100g": {
            "energy_kcal": 420.0,
            "sugar_g": 38.0,
            "saturated_fat_g": 12.0,
            "sodium_mg": 950.0,
            "fibre_g": 0.0,
            "protein_g": 0.5,
        },
        "ingredients": ["Water", "Sugar", "Hydrogenated Palm Oil", "Artificial Colors"],
        "additives": ["E102", "E150d", "E319"],
    }
    response = client.post("/api/food/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()

    assert data["product_name"] == "Super Sweet Fizzy Drink"
    assert data["score"] < 35
    assert data["verdict"] == "Avoid / limit"
    assert data["nutri_grade"] in ["D", "E"]
    assert data["disclaimer"] == DISCLAIMER

    # Check that reasons mention sugar, sodium, and all 3 flagged additives
    reasons_text = " ".join(data["reasons"]).lower()
    assert "sugar" in reasons_text
    assert "sodium" in reasons_text
    assert "tartrazine" in reasons_text or "e102" in reasons_text
    assert "tbhq" in reasons_text or "e319" in reasons_text
    assert "caramel" in reasons_text or "e150d" in reasons_text


def test_food_analyze_healthy():
    """Verify nutritious food receives high score and praise for fibre and protein."""
    payload = {
        "name": "Organic Sprouted Lentil Salad",
        "brand": "NutriFresh",
        "category": "ready_meals",
        "per_100g": {
            "energy_kcal": 130.0,
            "sugar_g": 1.5,
            "saturated_fat_g": 0.5,
            "sodium_mg": 120.0,
            "fibre_g": 8.0,
            "protein_g": 13.0,
        },
        "ingredients": ["Sprouted Moong Beans", "Lemon Juice", "Cucumber", "Coriander", "Rock Salt"],
        "additives": [],
    }
    response = client.post("/api/food/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()

    assert data["score"] >= 80
    assert data["verdict"] == "Safe to eat"
    assert data["nutri_grade"] in ["A", "B"]
    reasons_text = " ".join(data["reasons"]).lower()
    assert "fibre" in reasons_text
    assert "protein" in reasons_text
    assert data["disclaimer"] == DISCLAIMER
