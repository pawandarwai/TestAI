# TestAI - College Presentation Datasets (`college_datasets/`)

This folder contains all standalone CSV datasets (from the active 2,700-sample training baseline up to 45,000-row large-scale benchmarks) organized cleanly for opening in **Microsoft Excel**, **Google Sheets**, or **VS Code** during your college demonstration.

> **Note:** The active live application (`ml/data/sensor_data.csv`, `ml/models/`, `ml/reports/metrics.json`) remains 100% synchronized on the **2,700-sample** run (`91.85%` 1D-Conv ANN / `91.98%` k-NN) so that all UI benchmarks, confusion matrices, and documentation match seamlessly with zero errors.

---

## 📊 Available CSV Files

| File Name | Rows | Description & Purpose | Type |
| :--- | :---: | :--- | :--- |
| `etongue_sensor_active_2700.csv` | **2,700** | Exact copy of `ml/data/sensor_data.csv` used to train the live ANN & k-NN models (`300` samples &times; 9 liquid classes) | `SIMULATED` |
| `etongue_sensor_45k.csv` | **45,000** | Large-scale E-Tongue multi-sensor dataset (`5,000` samples &times; 9 classes, drift + thermal coupling + 5 virtual sensor units) | `SIMULATED` |
| `etongue_train_70_31500.csv` | **31,500** | 70% stratified training split from the 45k dataset | `SIMULATED` |
| `etongue_test_30_13500.csv` | **13,500** | 30% stratified hold-out test split from the 45k dataset | `SIMULATED` |
| `etongue_cross_device_train_units01_04.csv` | **35,726** | Multi-device training split across virtual units `UNIT_01` to `UNIT_04` | `SIMULATED` |
| `etongue_cross_device_test_unit05.csv` | **9,274** | Unseen sensor hardware (`UNIT_05`) hold-out dataset for cross-device robustness | `SIMULATED` |
| `milk_adulteration_regression_20k.csv` | **20,000** | Continuous `0.0%–40.0%` water-in-milk dilution telemetry dataset (`water_dilution_pct` + 4 severity bands) | `SIMULATED` |
| `food_nutrition_benchmark_20k.csv` | **20,000** | Large packaged-food nutrition & additive safety classification benchmark across 6 food categories | `SIMULATED` |
| `indian_packaged_foods_audited_100.csv` | **100** | Audited export of the 100 Indian packaged foods from `backend/app/data/foods.json` with Nutri-Score, grade & verdict | Real / Audited (`estimated` tagged) |
| `flagged_additives_reference.csv` | **19** | Regulatory E-number toxicology table (`E102`, `E319`, `E150D`, `E621`, `E635`, etc.) | Reference |
