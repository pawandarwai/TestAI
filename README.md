# TestAI: AI-Powered Electronic Tongue & Food Safety Analyzer

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110%2B-009688.svg)](https://fastapi.tiangolo.com/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.2%2B-ee4c2c.svg)](https://pytorch.org/)
[![React 19](https://img.shields.io/badge/React-19.0-61dafb.svg)](https://react.dev/)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind-3.4-38b2ac.svg)](https://tailwindcss.com/)
[![Nature Inspiration](https://img.shields.io/badge/Nature-634%20(2024)-critical)](https://www.nature.com/articles/s41586-024-08003-w)

> Inspired by Pannone et al., *"Robust chemical analysis with graphene chemosensors and machine learning"*, **Nature 634**, 342–348 (October 2024).

TestAI is an AI-powered Electronic Tongue and Food Safety platform designed for real-time chemical discrimination, milk adulteration regression, and transparent packaged food nutrition auditing. The system pairs multi-channel sensor arrays with a 1D Convolutional Neural Network (ANN), k-Nearest Neighbors (k-NN), and SHAP (SHapley Additive exPlanations) explainability to overcome sensor drift and fabrication variations without physical hardware recalibration.

---

## 🏛️ System Architecture

```mermaid
flowchart TD
    subgraph SENSORS ["Input Sources & Hardware Interface"]
        SIM["WebSocket Simulator (/ws/simulator)\nDrift + Thermal Noise"]
        MAN["Manual 4-Sensor Input\n(pH, TDS, EC, Temp)"]
        CSV["CSV Batch Upload\nReplay / Bulk Predict"]
        ARD["Arduino Uno (A0, A1, I2C, 1-Wire)\nWeb Serial API (9600 baud)"]
    end

    subgraph BACKEND ["FastAPI Backend (Port 8000)"]
        INGEST["Common Schema Ingestion\n{ph, tds, conductivity, temp, source}"]
        SCALE["z-score Scaler\n(Train-fitted only)"]
        
        subgraph MODELS ["Inference Models (ml/models/)"]
            ANN["1D-Conv ANN (PyTorch)\nConv1d(1, 4) -> 512 -> 128 -> 9"]
            KNN["k-NN Classifier (k=5, L1 Manhattan)"]
        end
        
        SHAP_ENG["SHAP Explainer Engine\nKernel / Exact Feature Attribution"]
        MILK_REG["Milk Adulteration Estimator\nDilution % Regression"]
        FOOD_SCORER["Nutri-Score Scoring Engine\nAdditives Audit + Anti-Gaming Rules"]
        FOOD_DB[("100+ Packaged Foods\n(foods.json)")]
    end

    subgraph FRONTEND ["React 19 + Vite Dashboard (Port 5173)"]
        DASH["🧪 Electronic Tongue Dashboard\nTelemetry Chart, SHAP & Predictions"]
        FOOD_UI["🥗 Food Checker & Comparison\nCircular Gauge, Verdict, Additive Explanations"]
        RES_UI["📊 Results & Benchmarks\nDynamic Heatmaps & Paper vs TestAI Table"]
        ABOUT_UI["📖 About & Science\nGustatory Biology Mapping & Transparency"]
    end

    SIM --> INGEST
    MAN --> INGEST
    CSV --> INGEST
    ARD --> INGEST

    INGEST --> SCALE
    SCALE --> ANN & KNN
    ANN --> SHAP_ENG
    ANN --> MILK_REG

    FOOD_DB --> FOOD_SCORER

    ANN & KNN & SHAP_ENG & MILK_REG --> DASH
    FOOD_SCORER --> FOOD_UI
    MODELS --> RES_UI
```

---

## 📁 Monorepo Structure

```text
TestAI/
├── start_all.bat             # 1-Click launcher for both backend & frontend
├── DEMO_SCRIPT.md            # 5-minute step-by-step presentation script
├── backend/                  # FastAPI Application
│   ├── app/
│   │   ├── main.py           # FastAPI entrypoint, CORS, REST & WebSockets
│   │   ├── schemas.py        # Pydantic schemas (common sensor reading contract)
│   │   ├── ml_service.py     # PyTorch ANN loader, inference & SHAP engine
│   │   ├── simulator.py      # Virtual electronic tongue sensor simulator
│   │   ├── food_service.py   # Search & catalog manager
│   │   ├── food_scoring.py   # Nutri-Score calculation & additive penalty engine
│   │   └── data/
│   │       ├── foods.json    # 100 Indian packaged products with labels & E-numbers
│   │       └── fetch_openfoodfacts.py # Open Food Facts import script
│   ├── tests/                # Automated pytest suite (13 passing tests)
│   │   ├── test_predict.py   # E-Tongue endpoints & schema compliance tests
│   │   └── test_food.py      # Food search, Nutri-Score & additive tests
│   └── requirements.txt      # Python dependencies
├── ml/                       # Machine Learning Pipeline
│   ├── generate_data.py      # Synthetic multi-sensor dataset generator
│   ├── train.py              # Stratified split, k-NN, 1D-Conv ANN, device-split, SHAP
│   ├── data/
│   │   ├── sensor_data.csv   # 2,700 synthesized chemosensor samples (9 classes)
│   │   └── README.md         # Chemical ranges, drift & assumption documentation
│   ├── models/               # Saved model weights & encoders
│   │   ├── ann_model.pt      # Trained PyTorch 1D-Conv state dict
│   │   ├── knn_model.joblib  # Trained k-NN estimator
│   │   ├── scaler.joblib     # Fitted z-score StandardScaler
│   │   └── label_encoder.joblib
│   └── reports/              # Dynamic evaluation reports & figures
│       ├── metrics.json      # Complete confusion matrices, F1, & accuracies
│       ├── confusion_matrix_ann.png
│       ├── confusion_matrix_knn.png
│       ├── confusion_matrix_device_split_ann.png
│       └── shap_feature_importance.png
├── frontend/                 # React + Vite + Tailwind CSS Frontend
│   ├── src/
│   │   ├── App.jsx           # Master app with 4-page navigation
│   │   ├── components/
│   │   │   ├── Header.jsx    # Top nav, status badges, & input selector
│   │   │   ├── SensorChart.jsx      # Live multi-line telemetry chart
│   │   │   ├── PredictionCard.jsx   # Top-3 predictions, confidence, adulteration
│   │   │   ├── ShapChart.jsx        # Real-time feature attribution bar chart
│   │   │   ├── SimulatorControls.jsx# WebSocket virtual liquid dipping
│   │   │   ├── ManualControls.jsx   # Manual 4-feature input form
│   │   │   ├── CsvUploadControls.jsx# Bulk CSV upload & inspection
│   │   │   ├── HardwareControls.jsx # Web Serial API & Mock Serial dev mode
│   │   │   ├── FoodCheckerPage.jsx  # Food catalog, search, & category filter
│   │   │   ├── FoodProductCard.jsx  # Circular score gauge, table, additives
│   │   │   ├── FoodComparison.jsx   # Side-by-side head-to-head food compare
│   │   │   ├── ScoreGauge.jsx       # SVG circular score indicator
│   │   │   ├── ResultsPage.jsx      # Empirical results & Paper vs TestAI table
│   │   │   └── AboutPage.jsx        # Science, biology mapping & simulation disclosures
│   └── package.json
└── hardware/                 # Physical Hardware Integration
    ├── arduino_etongue/
    │   └── arduino_etongue.ino # Arduino Uno sketch (pH on A0, TDS on A1, Serial CSV)
    └── README.md             # Wiring pinout, circuit diagram, calibration steps
```

---

## ⚡ Quickstart: Running TestAI

### Option A: One-Click Startup (Windows)
Double-click `start_all.bat` from the root directory. This opens both the backend and frontend in separate terminals and launches the app.

### Option B: Manual Command-Line Startup

#### 1. Setup & Start Backend (Python 3.10+)
```powershell
cd backend
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```
- API Base: `http://localhost:8000`
- Interactive OpenAPI Docs: `http://localhost:8000/docs`
- Health Endpoint: `http://localhost:8000/health`

#### 2. Setup & Start Frontend (Node.js 18+)
```powershell
cd frontend
npm install
npm run dev
```
- Web Application: `http://localhost:5173`

---

## 🧪 Machine Learning Pipeline & Training

To regenerate the dataset and re-train the models from scratch:

```powershell
# 1. Generate 2,700 samples with drift and device variations
python ml/generate_data.py

# 2. Train ANN & k-NN, compute cross-device split, SHAP analysis, and save metrics
python ml/train.py
```

### Dynamic Evaluation Metrics (from `ml/reports/metrics.json`)

> **Academic Rule:** Zero hardcoded numbers in the UI. All values are read directly from `metrics.json` via `GET /api/metrics`.

| Classifier Model | Stratified 70/30 Accuracy | Macro F1-Score | Unseen Device (UNIT_05) Accuracy | Accuracy Retention |
| :--- | :---: | :---: | :---: | :---: |
| **1D-Conv ANN (PyTorch)** | **91.85%** | **91.87%** | **89.18%** | **97.1%** |
| **k-NN ($k=5$, Manhattan L1)** | **91.98%** | **91.91%** | **87.94%** | **95.6%** |

- **Classes (9)**: `plain_water`, `salt_water`, `lemon_water`, `fresh_milk`, `adulterated_milk_10`, `adulterated_milk_20`, `adulterated_milk_30`, `cola`, `orange_juice`.
- **SHAP Feature Importance**:
  1. **Conductivity**: $0.0974$ (drives electrolyte & ionic distinction)
  2. **TDS**: $0.0972$ (drives dissolved sugars & solids separation)
  3. **pH**: $0.0702$ (drives acidic citrus & cola vs neutral milk/water)
  4. **Temperature**: $0.0379$ (thermal density & baseline compensation)

---

## 🥗 Food Safety & Additives Engine

- **Nutri-Score Engine**: Evaluates negative nutritional criteria (sugars, saturated fat, sodium, calories) vs positive criteria (fiber, protein).
- **Anti-Gaming Rule**: Prevents ultra-processed wheat-gluten products (e.g. fried instant noodles) from masking high fat/salt with protein unless dietary fiber $\ge 4.0\text{g}/100\text{g}$.
- **Flagged Additive Detection**: Flags high-risk E-numbers (e.g. Tartrazine E102, TBHQ E319, Caramel IV E150d) with $-15$ point score penalties, and moderate-risk E-numbers (e.g. Sodium Benzoate E211, Ribonucleotides E635) with $-8$ point penalties.
- **Medical Disclaimer**: Stamped on all food cards and comparison views: *"General guidance, not medical advice."*

---

## 🔌 Hardware Integration (Web Serial API)

The app is hardware-ready. Users can connect an Arduino Uno running `hardware/arduino_etongue/arduino_etongue.ino` using Chrome or Edge over the browser's native **Web Serial API** at 9600 baud.

- **Serial Format**: `pH,TDS,CONDUCTIVITY,TEMP\n` (e.g., `6.65,1360.0,4850.0,24.0`).
- **Data Provenance**: The UI dynamically switches from **`SIMULATED DATA`** (pulsing amber) to **`HARDWARE ACTIVE`** (emerald) when real serial telemetry is streaming.
- **Mock Serial Dev Mode**: For presentations without hardware on hand, click *"Mock Serial"* to replay streaming sensor data over a synthetic serial line.

---

## 📸 Screenshots & UI Walkthrough

### 1. Electronic Tongue Live Telemetry & SHAP Explainability
*Real-time line charts, top-3 ranked predictions with confidence percentages, milk adulteration regression, and local SHAP attribution bars.*

### 2. Food Safety Checker & Additive Audit
*Debounced search over 100+ packaged Indian foods, circular SVG Nutri-Score gauge, per-100g nutrition table, flagged chemical additives with risk badges, and itemized reasons.*

### 3. Head-to-Head Food Comparison
*Direct side-by-side product comparison with automated winner detection and color-coded nutrient diff table.*

### 4. Empirical Evaluation Results & "Paper vs TestAI"
*Interactive confusion matrix heatmaps (Stratified vs Unseen Device), per-class precision/recall tables, and transparent comparison with Pannone et al., Nature 634 (2024).*

### 5. About & Gustatory Biology Mapping
*Biomimetic mapping from human taste receptors (sour, salty, sweet, umami, thermal) to electronic sensor channels.*

---

## 🧪 Automated Testing

Run the full pytest suite:
```powershell
cd backend
python -m pytest tests/ -v
```
All **13 tests pass**, verifying health endpoints, prediction schemas, milk adulteration levels, invalid payload handling, metrics loading, food search, Nutri-Score calculations, and additive penalties.

---

## 📜 Academic Attribution

If you use or adapt this project for academic coursework:
```bibtex
@article{pannone2024robust,
  title={Robust chemical analysis with graphene chemosensors and machine learning},
  author={Pannone, Andrew and et al.},
  journal={Nature},
  volume={634},
  pages={342--348},
  year={2024},
  publisher={Nature Publishing Group}
}
```
