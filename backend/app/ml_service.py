"""
TestAI - Machine Learning Inference & SHAP Explainability Service
Loads trained PyTorch ANN, Scaler, and LabelEncoder from ml/models/
Computes real-time inference, top-3 ranked classes, local SHAP attributions,
and milk adulteration estimations.
"""

from pathlib import Path
from typing import Dict, Any, Optional, List, Tuple
import numpy as np
import joblib
import torch
import torch.nn as nn
import shap

from .schemas import (
    SensorReading,
    PredictResponse,
    TopClassPrediction,
    MilkAdulterationEstimate,
)

FEATURE_NAMES = ["ph", "tds", "conductivity", "temperature"]
MILK_CLASSES = {
    "fresh_milk": 0.0,
    "adulterated_milk_10": 10.0,
    "adulterated_milk_20": 20.0,
    "adulterated_milk_30": 30.0,
}


class ChemosensorANN(nn.Module):
    """
    1D-Conv Architecture matching trained weights:
    Conv1d(1, 4, kernel=2, stride=1) -> Flatten -> Linear(12, 512) -> ReLU
    -> Linear(512, 128) -> ReLU -> Linear(128, num_classes)
    """
    def __init__(self, num_features: int = 4, num_classes: int = 9):
        super().__init__()
        self.conv1 = nn.Conv1d(in_channels=1, out_channels=4, kernel_size=2, stride=1)
        conv_out_dim = 4 * (num_features - 2 + 1)  # 4 * 3 = 12
        self.fc1 = nn.Linear(conv_out_dim, 512)
        self.fc2 = nn.Linear(512, 128)
        self.fc3 = nn.Linear(128, num_classes)
        self.relu = nn.ReLU()

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        if x.dim() == 2:
            x = x.unsqueeze(1)
        x = self.relu(self.conv1(x))
        x = torch.flatten(x, 1)
        x = self.relu(self.fc1(x))
        x = self.relu(self.fc2(x))
        return self.fc3(x)


class MLService:
    def __init__(self):
        # Resolve models directory relative to backend or repo root
        base_dir = Path(__file__).resolve().parent.parent.parent
        self.models_dir = base_dir / "ml" / "models"
        self.reports_dir = base_dir / "ml" / "reports"

        if not (self.models_dir / "ann_model.pt").exists():
            # Alternative path if run from backend folder directly
            self.models_dir = Path("../ml/models").resolve()
            self.reports_dir = Path("../ml/reports").resolve()

        print(f"Loading ML models from: {self.models_dir}")
        self.scaler = joblib.load(self.models_dir / "scaler.joblib")
        self.label_encoder = joblib.load(self.models_dir / "label_encoder.joblib")
        self.classes: List[str] = list(self.label_encoder.classes_)
        self.num_classes = len(self.classes)

        # Initialize PyTorch ANN
        self.model = ChemosensorANN(num_features=len(FEATURE_NAMES), num_classes=self.num_classes)
        state_dict = torch.load(self.models_dir / "ann_model.pt", map_location=torch.device("cpu"))
        self.model.load_state_dict(state_dict)
        self.model.eval()

        # Initialize SHAP ExactExplainer with a synthetic baseline grid
        # Mean/std zero background in normalized z-space
        background = np.array([
            [0.0, 0.0, 0.0, 0.0],
            [-1.0, -1.0, -1.0, 0.0],
            [1.0, 1.0, 1.0, 0.0],
            [-0.5, 0.5, 0.5, -0.5],
            [0.5, -0.5, -0.5, 0.5],
        ], dtype=np.float32)

        def predict_probs(arr: np.ndarray) -> np.ndarray:
            t = torch.tensor(arr, dtype=torch.float32)
            with torch.no_grad():
                logits = self.model(t)
                probs = torch.softmax(logits, dim=1).numpy()
            return probs

        self.shap_explainer = shap.Explainer(predict_probs, background)
        print("MLService initialized successfully with PyTorch ANN and SHAP Explainer.")

    def get_metrics_json(self) -> Dict[str, Any]:
        """Load evaluation metrics JSON dynamically generated during training."""
        metrics_path = self.reports_dir / "metrics.json"
        if not metrics_path.exists():
            raise FileNotFoundError(f"Metrics file not found at: {metrics_path}")
        import json
        with open(metrics_path, "r") as f:
            return json.load(f)

    def predict(self, reading: SensorReading) -> PredictResponse:
        """
        Run inference on the incoming sensor reading.
        Returns label, confidence, top3 probabilities, SHAP contributions,
        and adulteration analysis if applicable.
        """
        raw_features = np.array([[
            reading.ph,
            reading.tds,
            reading.conductivity,
            reading.temperature
        ]], dtype=np.float32)

        # 1. z-score normalize using training scaler
        norm_features = self.scaler.transform(raw_features)

        # 2. ANN Forward Pass
        with torch.no_grad():
            t = torch.tensor(norm_features, dtype=torch.float32)
            logits = self.model(t)
            probs = torch.softmax(logits, dim=1).numpy()[0]

        pred_idx = int(np.argmax(probs))
        pred_label = self.classes[pred_idx]
        confidence = float(probs[pred_idx])

        # 3. Top-3 Classes
        sorted_indices = np.argsort(probs)[::-1][:3]
        top3 = [
            TopClassPrediction(
                label=self.classes[i],
                probability=round(float(probs[i]), 4)
            )
            for i in sorted_indices
        ]

        # 4. SHAP Feature Contributions for predicted class
        # shap_values has shape (1, 4, num_classes)
        shap_values = self.shap_explainer(norm_features)
        # Extract contributions for the specific predicted class
        class_shap = shap_values.values[0, :, pred_idx]
        shap_dict = {
            FEATURE_NAMES[i]: round(float(class_shap[i]), 4)
            for i in range(len(FEATURE_NAMES))
        }

        # 5. Adulteration Estimation if milk
        adulteration_info = self._calculate_milk_adulteration(
            pred_label, probs, reading.conductivity
        )

        return PredictResponse(
            label=pred_label,
            confidence=round(confidence, 4),
            top3=top3,
            shap_contributions=shap_dict,
            adulteration_estimate_if_milk=adulteration_info,
            source=reading.source,
        )

    def _calculate_milk_adulteration(
        self,
        pred_label: str,
        probs: np.ndarray,
        conductivity: float
    ) -> Optional[MilkAdulterationEstimate]:
        """
        If sample is identified as milk or adulterated milk, estimate dilution percentage.
        """
        # Calculate aggregate milk likelihood
        milk_prob_sum = sum(
            probs[self.classes.index(c)]
            for c in MILK_CLASSES.keys()
            if c in self.classes
        )

        # Only evaluate if top prediction is milk or combined milk probability > 50%
        if pred_label not in MILK_CLASSES and milk_prob_sum < 0.50:
            return None

        # Weighted expectation of water percentage across milk classes
        weighted_pct = sum(
            probs[self.classes.index(c)] * MILK_CLASSES[c]
            for c in MILK_CLASSES.keys()
            if c in self.classes
        ) / max(milk_prob_sum, 1e-6)

        # Cross-reference with electrical conductivity:
        # Pure fresh milk has EC ~4850 uS/cm; tap water has ~290 uS/cm
        # EC_mix = pure_ec * (1 - x) + water_ec * x  => x = (pure_ec - EC_mix) / (pure_ec - water_ec)
        ec_dilution_pct = max(0.0, min(40.0, (4850.0 - conductivity) / (4850.0 - 290.0) * 100.0))

        # Combined estimate (weighted average of classification expectation & ionic dilution)
        est_pct = round(float(0.65 * weighted_pct + 0.35 * ec_dilution_pct), 1)

        # Band classification
        if est_pct < 5.0:
            band = "Unadulterated Pure Milk"
            severity = "SAFE"
        elif est_pct < 15.0:
            band = "Mild Dilution (~10% added water)"
            severity = "MILD_ADULTERATION"
        elif est_pct < 25.0:
            band = "Moderate Dilution (~20% added water)"
            severity = "MODERATE_ADULTERATION"
        else:
            band = "Severe Dilution (~30%+ added water)"
            severity = "SEVERE_ADULTERATION"

        return MilkAdulterationEstimate(
            is_milk=True,
            estimated_water_percentage=est_pct,
            adulteration_band=band,
            severity_level=severity,
        )


# Singleton service instance
ml_service = MLService()
