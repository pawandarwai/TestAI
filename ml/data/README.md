# Multi-Sensor Electronic Tongue Dataset: Synthetic Benchmark

> **IMPORTANT NOTICE: SIMULATED DATA**
> All sensor readings, baseline shifts, and values contained in `sensor_data.csv` are **100% SIMULATED**.
> No biological, chemical, or human consumption data from physical lab sensors are represented here.
> This synthetic dataset was modeled to benchmark machine learning algorithms against non-idealities in chemical sensors, following the experimental findings of Pannone et al., *"Robust chemical analysis with graphene chemosensors and machine learning"*, Nature 634, 63–69 (2024).

---

## 1. Overview & Dataset Specs

- **File Path**: `ml/data/sensor_data.csv`
- **Total Samples**: 2,700 (300 samples &times; 9 classes)
- **Features**:
  1. `ph`: Potential of Hydrogen (dimensionless, 0–14 scale)
  2. `tds`: Total Dissolved Solids in parts per million ($\text{ppm}$ or $\text{mg/L}$)
  3. `conductivity`: Electrical Conductivity ($\mu\text{S/cm}$)
  4. `temperature`: Sample temperature in degrees Celsius ($^\circ\text{C}$)
- **Metadata**:
  - `sample_id`: Unique tracking ID (`SMP_00001` to `SMP_02700`)
  - `device_id`: Virtual hardware unit identifier (`UNIT_01` to `UNIT_05`)
  - `label`: Target chemical category
  - `is_simulated`: Always `True`

---

## 2. Chemical Classes & Physical Ranges

Ranges are modeled from electrochemistry and food safety literature at ambient reference ($25^\circ\text{C}$):

| Class | Base pH ($\mu \pm \sigma$) | Base Conductivity $\mu\text{S/cm}$ ($\mu \pm \sigma$) | $k_{\text{TDS}}$ Ratio ($TDS / EC$) | Primary Chemical Characteristics |
| :--- | :--- | :--- | :--- | :--- |
| **`plain_water`** | $7.20 \pm 0.22$ | $290 \pm 45$ | $\sim 0.64$ | Tap/drinking water. Moderate minerals, near-neutral pH. |
| **`salt_water`** | $7.05 \pm 0.25$ | $4400 \pm 450$ | $\sim 0.52$ | Saline ($\text{NaCl}$) solution. High mobile ions ($Na^+, Cl^-$), strong conductivity. |
| **`lemon_water`** | $2.75 \pm 0.18$ | $950 \pm 120$ | $\sim 0.66$ | Citric acid solution. Strong acidity, low-to-moderate mineral salts. |
| **`fresh_milk`** | $6.65 \pm 0.07$ | $4850 \pm 160$ | $\sim 0.28$ | Pure bovine milk. Rich in colloidal caseins, lactose, and minerals ($Ca^{2+}, K^+, Cl^-$). |
| **`adulterated_milk_10`** | $6.71 \pm 0.08$ | $4420 \pm 170$ | $\sim 0.29$ | 10% tap water dilution. Slight drop in ionic density, minor shift towards neutral pH. |
| **`adulterated_milk_20`** | $6.77 \pm 0.09$ | $3980 \pm 180$ | $\sim 0.31$ | 20% tap water dilution. Noticeable dilution, overlapping with 10% and 30% bands. |
| **`adulterated_milk_30`** | $6.84 \pm 0.10$ | $3520 \pm 190$ | $\sim 0.33$ | 30% tap water dilution. Severe economic adulteration. |
| **`cola`** | $2.52 \pm 0.14$ | $1180 \pm 130$ | $\sim 0.62$ | Carbonated beverage with phosphoric & carbonic acids. Overlaps with lemon water pH. |
| **`orange_juice`** | $3.75 \pm 0.18$ | $3350 \pm 260$ | $\sim 0.68$ | High potassium ($K^+$), citric/malic acids, and fruit sugars. Distinct multi-sensor profile. |

---

## 3. Modeling Non-Idealities (Pannone et al., 2024 Inspiration)

Physical sensors in real-world conditions suffer from systematic errors and drift that cause simple thresholding to fail. We model three major non-idealities:

### A. Device-to-Device Variation
Manufacturing variance across sensor chips is simulated across 5 virtual units (`UNIT_01` &ndash; `UNIT_05`):
- **pH Zero-offset**: $\delta_{\text{pH}} \sim \mathcal{N}(0, 0.08)$
- **pH Sensitivity Gain**: $\gamma_{\text{pH}} \sim \mathcal{N}(1.0, 0.02)$
- **Conductivity Cell Factor**: $\gamma_{\text{EC}} \sim \mathcal{N}(1.0, 0.04)$
- **EC Offset**: $\delta_{\text{EC}} \sim \mathcal{N}(0, 20.0\,\mu\text{S/cm})$
- **Temperature Probe Error**: $\delta_{\text{temp}} \sim \mathcal{N}(0, 0.3^\circ\text{C})$

### B. Temporal Sensor Drift
Simulates electrode polarization, surface fouling, and chemical aging over testing time:
$$\text{Drift}_{\text{pH}}(t) = 0.12 \sin\left(3\pi \frac{t}{N}\right) + 0.08 \left(\frac{t}{N}\right)$$
$$\text{Drift}_{\text{EC}}(t) = 25.0 \left(\frac{t}{N}\right) + \mathcal{N}(0, 4.0)$$
where $t$ is sample test order and $N$ is total sample count.

### C. Temperature Coupling
Electrical conductivity in aqueous solutions depends on temperature due to ion mobility:
$$\text{EC}(T) = \text{EC}_{25} \times [1 + \beta (T - 25^\circ\text{C})]$$
where $\beta = 0.0191 / ^\circ\text{C}$ (standard $\approx 1.9\%$ per $^\circ\text{C}$ temperature coefficient).

### D. Gaussian Measurement Noise & Class Overlap
- Gaussian random noise is superimposed on each measurement ($\sigma_{\text{pH}} = 0.03$, $\sigma_{\text{EC}} = 15.0\,\mu\text{S/cm}$, $\sigma_{\text{TDS}} = 8.0\,\text{ppm}$).
- **Non-trivial separability**: The milk dilution sequence (`fresh_milk` &rarr; `adulterated_milk_10` &rarr; `adulterated_milk_20` &rarr; `adulterated_milk_30`) exhibits overlapping distributions in both conductivity and pH, necessitating non-linear multi-variable machine learning rather than naive univariate thresholds.

---

## 4. How to Regenerate

```bash
# Run from repository root
python ml/generate_data.py --samples-per-class 300 --seed 42
```
Options:
- `--samples-per-class`: Samples per target class (default: 300)
- `--devices`: Number of simulated sensor units (default: 5)
- `--seed`: Pseudorandom seed for exact reproducibility (default: 42)
- `--output`: Destination path (default: `ml/data/sensor_data.csv`)
