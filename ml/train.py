#!/usr/bin/env python3
"""
TestAI - Model Training, Cross-Device Validation, and SHAP Explainability
Inspired by Pannone et al., "Robust chemical analysis with graphene chemosensors
and machine learning", Nature 634 (2024).

Methodology:
1. z-score normalization fitted strictly on training data.
2. 70/30 stratified train/test split.
3. k-NN classifier (k=5, Manhattan/L1 distance).
4. PyTorch ANN:
   Conv1d (4 filters, kernel 2, stride 1) -> Flatten -> Linear(12, 512) -> ReLU
   -> Linear(512, 128) -> ReLU -> Linear(128, n_classes).
   Adam optimizer (lr=1e-3, weight_decay=1e-5), batch size 64.
5. "Split by sensor unit" evaluation:
   Train on units {UNIT_01, UNIT_02, UNIT_03, UNIT_04}, test on unseen {UNIT_05}
   to evaluate robustness against device-to-device fabrication variance.
6. Compute dynamic accuracy, per-class precision/recall, and confusion matrices.
7. SHAP feature attribution analysis on the trained ANN.
8. Save artifacts to ml/models/ and ml/reports/.
"""

import os
import json
import random
from typing import List, Dict, Any
import numpy as np
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import shap

# Set seeds for reproducibility
SEED = 42
random.seed(SEED)
np.random.seed(SEED)
torch.manual_seed(SEED)

DATA_PATH = "ml/data/sensor_data.csv"
MODELS_DIR = "ml/models"
REPORTS_DIR = "ml/reports"

os.makedirs(MODELS_DIR, exist_ok=True)
os.makedirs(REPORTS_DIR, exist_ok=True)

FEATURE_COLS = ["ph", "tds", "conductivity", "temperature"]


class ChemosensorANN(nn.Module):
    """
    1D Convolutional Neural Network for multi-sensor electronic tongue signals.
    Architecture:
      Conv1d(1 -> 4, kernel=2, stride=1)
      Flatten (4 * 3 = 12)
      Linear(12 -> 512) -> ReLU
      Linear(512 -> 128) -> ReLU
      Linear(128 -> n_classes)
    """
    def __init__(self, num_features: int = 4, num_classes: int = 9):
        super().__init__()
        # Input shape: (Batch, 1, num_features)
        self.conv1 = nn.Conv1d(in_channels=1, out_channels=4, kernel_size=2, stride=1)
        # Output length of conv: (4 - 2)//1 + 1 = 3
        # Flattened dim = 4 filters * 3 = 12
        conv_out_dim = 4 * (num_features - 2 + 1)
        self.fc1 = nn.Linear(conv_out_dim, 512)
        self.fc2 = nn.Linear(512, 128)
        self.fc3 = nn.Linear(128, num_classes)
        self.relu = nn.ReLU()

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # If passed 2D tensor (Batch, Features), unsqueeze channel dimension
        if x.dim() == 2:
            x = x.unsqueeze(1)
        x = self.relu(self.conv1(x))
        x = torch.flatten(x, 1)
        x = self.relu(self.fc1(x))
        x = self.relu(self.fc2(x))
        return self.fc3(x)


def train_pytorch_ann(
    model: nn.Module,
    X_train: np.ndarray,
    y_train: np.ndarray,
    epochs: int = 60,
    batch_size: int = 64,
    lr: float = 1e-3,
    weight_decay: float = 1e-5,
) -> List[float]:
    """Train the PyTorch ANN using Adam and CrossEntropyLoss."""
    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=lr, weight_decay=weight_decay)

    X_tensor = torch.tensor(X_train, dtype=torch.float32)
    y_tensor = torch.tensor(y_train, dtype=torch.long)
    dataset = TensorDataset(X_tensor, y_tensor)
    loader = DataLoader(dataset, batch_size=batch_size, shuffle=True)

    epoch_losses = []
    model.train()
    for epoch in range(1, epochs + 1):
        running_loss = 0.0
        for batch_x, batch_y in loader:
            optimizer.zero_grad()
            outputs = model(batch_x)
            loss = criterion(outputs, batch_y)
            loss.backward()
            optimizer.step()
            running_loss += loss.item() * batch_x.size(0)

        epoch_loss = running_loss / len(dataset)
        epoch_losses.append(epoch_loss)

    return epoch_losses


def predict_ann(model: nn.Module, X: np.ndarray) -> np.ndarray:
    """Inference helper returning class predictions."""
    model.eval()
    with torch.no_grad():
        t = torch.tensor(X, dtype=torch.float32)
        logits = model(t)
        preds = torch.argmax(logits, dim=1).numpy()
    return preds


def evaluate_classifier(y_true: np.ndarray, y_pred: np.ndarray, class_names: List[str]) -> Dict[str, Any]:
    """Compute accuracy, per-class metrics, and confusion matrix."""
    acc = float(accuracy_score(y_true, y_pred))
    report = classification_report(y_true, y_pred, target_names=class_names, output_dict=True, zero_division=0)
    cm = confusion_matrix(y_true, y_pred).tolist()
    return {
        "accuracy": acc,
        "classification_report": report,
        "confusion_matrix": cm,
    }


def plot_confusion_matrix(cm: List[List[int]], class_names: List[str], title: str, output_path: str):
    """Plot and save a formatted confusion matrix heatmap."""
    plt.figure(figsize=(9, 7))
    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=class_names,
        yticklabels=class_names,
        cbar=True,
    )
    plt.title(title, fontsize=13, pad=12)
    plt.xlabel("Predicted Class", fontsize=11)
    plt.ylabel("True Class", fontsize=11)
    plt.xticks(rotation=45, ha="right", fontsize=9)
    plt.yticks(rotation=0, fontsize=9)
    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close()


def run_shap_analysis(model: nn.Module, X_train: np.ndarray, X_test: np.ndarray, feature_names: List[str], class_names: List[str]):
    """
    Perform SHAP explainability analysis on the PyTorch ANN.
    Produces feature attribution bar chart.
    """
    model.eval()

    def predict_probs(x_arr: np.ndarray) -> np.ndarray:
        t = torch.tensor(x_arr, dtype=torch.float32)
        with torch.no_grad():
            logits = model(t)
            probs = torch.softmax(logits, dim=1).numpy()
        return probs

    # Take 50 background samples from training set
    bg_indices = np.random.choice(len(X_train), size=min(50, len(X_train)), replace=False)
    background = X_train[bg_indices]

    # Evaluate on a representative subset of test samples
    test_indices = np.random.choice(len(X_test), size=min(100, len(X_test)), replace=False)
    X_eval = X_test[test_indices]

    print("Computing SHAP values for ANN with ExactExplainer...")
    explainer = shap.Explainer(predict_probs, background)
    shap_explanation = explainer(X_eval)

    # shap_explanation.values has shape (samples, features, classes)
    # Mean absolute SHAP value across all samples and classes
    # to calculate overall feature importance
    mean_abs_shap = np.mean(np.abs(shap_explanation.values), axis=(0, 2))

    # Feature importance plot
    plt.figure(figsize=(8, 5))
    sorted_idx = np.argsort(mean_abs_shap)[::-1]
    sorted_features = [feature_names[i] for i in sorted_idx]
    sorted_values = [mean_abs_shap[i] for i in sorted_idx]

    colors = ["#2563eb", "#3b82f6", "#60a5fa", "#93c5fd"]
    bars = plt.barh(sorted_features[::-1], sorted_values[::-1], color=colors[::-1], edgecolor="#1e40af")
    plt.title("TestAI: Multi-Sensor Electronic Tongue SHAP Feature Importance (ANN)", fontsize=12, pad=12)
    plt.xlabel("Mean |SHAP Value| (Impact on Model Class Probabilities)", fontsize=10)
    plt.ylabel("Physical Sensor Feature", fontsize=10)
    plt.grid(axis="x", linestyle="--", alpha=0.5)

    for bar in bars:
        width = bar.get_width()
        plt.text(width + 0.002, bar.get_y() + bar.get_height()/2, f"{width:.4f}", va="center", fontsize=9)

    plt.tight_layout()
    shap_path = os.path.join(REPORTS_DIR, "shap_feature_importance.png")
    plt.savefig(shap_path, dpi=300)
    plt.close()
    print(f"Saved SHAP feature importance plot to {shap_path}")

    return {feature_names[i]: float(mean_abs_shap[i]) for i in range(len(feature_names))}


def main():
    print("=" * 70)
    print("TestAI ML Training & Validation Pipeline (Nature 634 (2024) Methodology)")
    print("=" * 70)

    # 1. Load Data
    df = pd.read_csv(DATA_PATH)
    print(f"Loaded dataset: {len(df)} samples across {df['label'].nunique()} classes.")

    label_encoder = LabelEncoder()
    y_all = label_encoder.fit_transform(df["label"])
    class_names = list(label_encoder.classes_)
    num_classes = len(class_names)

    X_all = df[FEATURE_COLS].values

    # =========================================================================
    # Scenario 1: Standard 70/30 Stratified Train/Test Split
    # =========================================================================
    print("\n" + "-" * 50)
    print("1. Standard 70/30 Stratified Split Evaluation")
    print("-" * 50)

    X_train_raw, X_test_raw, y_train, y_test = train_test_split(
        X_all, y_all, test_size=0.30, stratify=y_all, random_state=SEED
    )

    # Rule 1: z-score normalisation fitted on train set ONLY
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train_raw)
    X_test = scaler.transform(X_test_raw)

    print(f"Train samples: {len(X_train)} | Test samples: {len(X_test)}")

    # --- 1A. k-NN Classifier (k=5, Manhattan/L1 distance) ---
    print("\nTraining k-NN (k=5, metric='manhattan')...")
    knn = KNeighborsClassifier(n_neighbors=5, metric="manhattan")
    knn.fit(X_train, y_train)
    y_pred_knn = knn.predict(X_test)
    knn_metrics = evaluate_classifier(y_test, y_pred_knn, class_names)
    print(f">> k-NN Test Accuracy: {knn_metrics['accuracy'] * 100:.2f}%")

    # --- 1B. PyTorch ANN ---
    print("\nTraining PyTorch 1D-Conv ANN (60 epochs, Adam lr=1e-3, weight_decay=1e-5)...")
    ann = ChemosensorANN(num_features=len(FEATURE_COLS), num_classes=num_classes)
    loss_curve = train_pytorch_ann(
        ann, X_train, y_train, epochs=60, batch_size=64, lr=1e-3, weight_decay=1e-5
    )
    y_pred_ann = predict_ann(ann, X_test)
    ann_metrics = evaluate_classifier(y_test, y_pred_ann, class_names)
    print(f">> PyTorch ANN Test Accuracy: {ann_metrics['accuracy'] * 100:.2f}%")

    # Plot training loss curve
    plt.figure(figsize=(7, 4))
    plt.plot(range(1, len(loss_curve) + 1), loss_curve, marker="o", markersize=3, color="#2563eb", linewidth=1.5)
    plt.title("PyTorch ANN Training Loss Curve (CrossEntropy)", fontsize=12)
    plt.xlabel("Epoch", fontsize=10)
    plt.ylabel("Loss", fontsize=10)
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(os.path.join(REPORTS_DIR, "ann_loss_curve.png"), dpi=300)
    plt.close()

    # Save Confusion Matrices
    plot_confusion_matrix(
        knn_metrics["confusion_matrix"],
        class_names,
        "k-NN (k=5, Manhattan Distance) Confusion Matrix",
        os.path.join(REPORTS_DIR, "confusion_matrix_knn.png"),
    )
    plot_confusion_matrix(
        ann_metrics["confusion_matrix"],
        class_names,
        "PyTorch 1D-Conv ANN Confusion Matrix",
        os.path.join(REPORTS_DIR, "confusion_matrix_ann.png"),
    )

    # =========================================================================
    # Scenario 2: Split by Sensor Unit (Cross-Device Robustness Evaluation)
    # Train on UNIT_01, UNIT_02, UNIT_03, UNIT_04; Test on unseen UNIT_05
    # =========================================================================
    print("\n" + "-" * 50)
    print("2. Cross-Device Robustness: Split by Virtual Sensor Unit")
    print("   Train Units: {UNIT_01, UNIT_02, UNIT_03, UNIT_04}")
    print("   Test Unit:   {UNIT_05} (Unseen Device Hardware)")
    print("-" * 50)

    train_mask = df["device_id"] != "UNIT_05"
    test_mask = df["device_id"] == "UNIT_05"

    X_dev_train_raw = df.loc[train_mask, FEATURE_COLS].values
    y_dev_train = y_all[train_mask]
    X_dev_test_raw = df.loc[test_mask, FEATURE_COLS].values
    y_dev_test = y_all[test_mask]

    # z-score fitted on device train set ONLY
    dev_scaler = StandardScaler()
    X_dev_train = dev_scaler.fit_transform(X_dev_train_raw)
    X_dev_test = dev_scaler.transform(X_dev_test_raw)

    print(f"Device-Split Train samples: {len(X_dev_train)} | Test samples on UNIT_05: {len(X_dev_test)}")

    # k-NN on unseen device
    dev_knn = KNeighborsClassifier(n_neighbors=5, metric="manhattan")
    dev_knn.fit(X_dev_train, y_dev_train)
    y_dev_pred_knn = dev_knn.predict(X_dev_test)
    dev_knn_metrics = evaluate_classifier(y_dev_test, y_dev_pred_knn, class_names)
    print(f">> k-NN Unseen Device Accuracy (UNIT_05): {dev_knn_metrics['accuracy'] * 100:.2f}%")

    # ANN on unseen device
    dev_ann = ChemosensorANN(num_features=len(FEATURE_COLS), num_classes=num_classes)
    train_pytorch_ann(dev_ann, X_dev_train, y_dev_train, epochs=60, batch_size=64, lr=1e-3, weight_decay=1e-5)
    y_dev_pred_ann = predict_ann(dev_ann, X_dev_test)
    dev_ann_metrics = evaluate_classifier(y_dev_test, y_dev_pred_ann, class_names)
    print(f">> PyTorch ANN Unseen Device Accuracy (UNIT_05): {dev_ann_metrics['accuracy'] * 100:.2f}%")

    # Plot Cross-Device Confusion Matrices
    plot_confusion_matrix(
        dev_knn_metrics["confusion_matrix"],
        class_names,
        "k-NN Cross-Device (Unseen UNIT_05) Confusion Matrix",
        os.path.join(REPORTS_DIR, "confusion_matrix_device_split_knn.png"),
    )
    plot_confusion_matrix(
        dev_ann_metrics["confusion_matrix"],
        class_names,
        "PyTorch ANN Cross-Device (Unseen UNIT_05) Confusion Matrix",
        os.path.join(REPORTS_DIR, "confusion_matrix_device_split_ann.png"),
    )

    # =========================================================================
    # 3. SHAP Explainability Analysis (ANN)
    # =========================================================================
    print("\n" + "-" * 50)
    print("3. SHAP Attribution Analysis for PyTorch ANN")
    print("-" * 50)
    shap_importance = run_shap_analysis(ann, X_train, X_test, FEATURE_COLS, class_names)
    print("Mean Absolute SHAP feature importance:")
    for feat, imp in sorted(shap_importance.items(), key=lambda x: x[1], reverse=True):
        print(f"  {feat:15s}: {imp:.5f}")

    # =========================================================================
    # 4. Save Models & Scalers
    # =========================================================================
    joblib.dump(knn, os.path.join(MODELS_DIR, "knn_model.joblib"))
    joblib.dump(scaler, os.path.join(MODELS_DIR, "scaler.joblib"))
    joblib.dump(label_encoder, os.path.join(MODELS_DIR, "label_encoder.joblib"))
    torch.save(ann.state_dict(), os.path.join(MODELS_DIR, "ann_model.pt"))

    # Also save cross-device models
    joblib.dump(dev_knn, os.path.join(MODELS_DIR, "dev_knn_model.joblib"))
    joblib.dump(dev_scaler, os.path.join(MODELS_DIR, "dev_scaler.joblib"))
    torch.save(dev_ann.state_dict(), os.path.join(MODELS_DIR, "dev_ann_model.pt"))

    print(f"\nTrained models successfully saved to {MODELS_DIR}/")

    # =========================================================================
    # 5. Save Comprehensive Metrics JSON
    # =========================================================================
    full_metrics = {
        "metadata": {
            "dataset": DATA_PATH,
            "classes": class_names,
            "num_samples": len(df),
            "features": FEATURE_COLS,
            "random_seed": SEED,
            "is_simulated": True,
        },
        "stratified_70_30": {
            "knn": {
                "accuracy": knn_metrics["accuracy"],
                "macro_f1": knn_metrics["classification_report"]["macro avg"]["f1-score"],
                "weighted_f1": knn_metrics["classification_report"]["weighted avg"]["f1-score"],
                "classification_report": knn_metrics["classification_report"],
                "confusion_matrix": knn_metrics["confusion_matrix"],
            },
            "ann": {
                "accuracy": ann_metrics["accuracy"],
                "macro_f1": ann_metrics["classification_report"]["macro avg"]["f1-score"],
                "weighted_f1": ann_metrics["classification_report"]["weighted avg"]["f1-score"],
                "classification_report": ann_metrics["classification_report"],
                "confusion_matrix": ann_metrics["confusion_matrix"],
            },
        },
        "cross_device_unseen_unit": {
            "train_devices": ["UNIT_01", "UNIT_02", "UNIT_03", "UNIT_04"],
            "test_device": "UNIT_05",
            "knn": {
                "accuracy": dev_knn_metrics["accuracy"],
                "macro_f1": dev_knn_metrics["classification_report"]["macro avg"]["f1-score"],
                "weighted_f1": dev_knn_metrics["classification_report"]["weighted avg"]["f1-score"],
                "classification_report": dev_knn_metrics["classification_report"],
                "confusion_matrix": dev_knn_metrics["confusion_matrix"],
            },
            "ann": {
                "accuracy": dev_ann_metrics["accuracy"],
                "macro_f1": dev_ann_metrics["classification_report"]["macro avg"]["f1-score"],
                "weighted_f1": dev_ann_metrics["classification_report"]["weighted avg"]["f1-score"],
                "classification_report": dev_ann_metrics["classification_report"],
                "confusion_matrix": dev_ann_metrics["confusion_matrix"],
            },
        },
        "shap_importance": shap_importance,
    }

    metrics_file = os.path.join(REPORTS_DIR, "metrics.json")
    with open(metrics_file, "w") as f:
        json.dump(full_metrics, f, indent=2)

    print(f"Metrics saved to {metrics_file}")
    print("\n" + "=" * 70)
    print("Pipeline Execution Completed Successfully.")
    print("=" * 70)


if __name__ == "__main__":
    main()
