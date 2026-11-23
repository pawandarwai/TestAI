"""
TestAI - Pydantic Schemas for Sensor Readings, Predictions, and Food Products.
Defines the standard hardware/simulator common schema and food analysis contracts.
"""

from typing import List, Dict, Any, Optional, Literal
from pydantic import BaseModel, Field


class SensorReading(BaseModel):
    """
    Standard Electronic Tongue Sensor Reading Schema.
    Universal schema used by:
    - Virtual simulated sensor stream
    - ML inference input
    - Future physical hardware (Arduino / ADC) serial stream
    """
    ph: float = Field(..., ge=0.0, le=14.0, description="pH value (0-14)")
    tds: float = Field(..., ge=0.0, description="Total Dissolved Solids in ppm")
    conductivity: float = Field(..., ge=0.0, description="Electrical Conductivity in uS/cm")
    temperature: float = Field(..., description="Temperature in degrees Celsius")
    source: Literal["simulated", "hardware"] = Field(
        default="simulated",
        description="Data origin flag: 'simulated' or 'hardware'"
    )


class PredictRequest(SensorReading):
    """Request payload for liquid classification endpoint."""
    pass


class TopClassPrediction(BaseModel):
    """Ranked prediction class probability."""
    label: str
    probability: float


class MilkAdulterationEstimate(BaseModel):
    """Adulteration estimation metrics when sample is identified as milk."""
    is_milk: bool = True
    estimated_water_percentage: float = Field(..., description="Estimated added water percentage (e.g. 0.0 - 35.0%)")
    adulteration_band: str = Field(..., description="Classification band: 'Unadulterated Pure Milk', 'Mild (~10%)', 'Moderate (~20%)', 'Severe (~30%)'")
    severity_level: Literal["SAFE", "MILD_ADULTERATION", "MODERATE_ADULTERATION", "SEVERE_ADULTERATION"]


class PredictResponse(BaseModel):
    """Response payload for liquid classification."""
    label: str
    confidence: float
    top3: List[TopClassPrediction]
    shap_contributions: Dict[str, float]
    adulteration_estimate_if_milk: Optional[MilkAdulterationEstimate] = None
    source: str = "simulated"


# -------------------------------------------------------------
# Food Product Safety & Nutrition Schemas
# -------------------------------------------------------------

class NutritionPer100g(BaseModel):
    """Nutritional metrics per 100 grams of product."""
    energy_kcal: float = Field(..., ge=0.0, description="Energy in kcal per 100g")
    sugar_g: float = Field(..., ge=0.0, description="Total sugars in grams per 100g")
    saturated_fat_g: float = Field(..., ge=0.0, description="Saturated fat in grams per 100g")
    sodium_mg: float = Field(..., ge=0.0, description="Sodium in milligrams per 100g")
    fibre_g: float = Field(default=0.0, ge=0.0, description="Dietary fibre in grams per 100g")
    protein_g: float = Field(default=0.0, ge=0.0, description="Protein in grams per 100g")


class FoodProduct(BaseModel):
    """Full food product item record with computed scores."""
    id: str
    name: str
    brand: str
    category: str
    per_100g: NutritionPer100g
    ingredients: List[str] = []
    additives: List[str] = []
    flagged_additives: List[Dict[str, Any]] = []
    estimated: bool = False
    score: Optional[int] = None
    nutri_grade: Optional[str] = None
    verdict: Optional[str] = None
    reasons: Optional[List[str]] = None
    disclaimer: str = "General guidance, not medical advice."


class AnalyzeFoodRequest(BaseModel):
    """Custom food product analysis request payload."""
    name: str = Field(default="Custom Product", description="Product title")
    brand: Optional[str] = Field(default="Custom", description="Brand name")
    category: Optional[str] = Field(default="packaged_food", description="Product category")
    per_100g: NutritionPer100g
    ingredients: List[str] = Field(default=[], description="List of declared ingredients")
    additives: List[str] = Field(default=[], description="Detected or declared additive codes (e.g. ['E102', 'E621'])")


class AnalyzeFoodResponse(BaseModel):
    """Response payload for food safety and nutritional analysis."""
    product_name: str
    score: int = Field(..., ge=0, le=100, description="0-100 overall food safety & health score")
    nutri_grade: str = Field(..., description="Nutri-grade (A, B, C, D, E)")
    verdict: Literal["Safe to eat", "Eat in moderation", "Avoid / limit"]
    reasons: List[str]
    flagged_additives: List[Dict[str, Any]]
    disclaimer: str = "General guidance, not medical advice."
