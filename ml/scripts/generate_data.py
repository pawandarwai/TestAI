#!/usr/bin/env python3
"""
TestAI - Synthetic Multi-Sensor Electronic Tongue Data Generator
Inspired by Pannone et al., "Robust chemical analysis with graphene chemosensors
and machine learning", Nature 634 (2024).

Generates simulated sensor data for:
- pH (glass / ISFET / graphene chemosensor)
- TDS (Total Dissolved Solids in ppm)
- Electrical Conductivity (uS/cm)
- Temperature (°C)

Incorporates realistic physical non-idealities:
1. Device-to-device manufacturing variance across virtual hardware units.
2. Temporal sensor baseline drift (fouling, electrochemical drift).
3. Temperature-dependent conductivity coupling (~1.9% per °C).
4. Measurement Gaussian noise and class distribution overlap (especially milk adulteration).
"""

import os
import argparse
from typing import Dict, Any, List
import numpy as np
import pandas as pd

# Target classes
CLASSES = [
    "plain_water",
    "salt_water",
    "lemon_water",
    "fresh_milk",
    "adulterated_milk_10",
    "adulterated_milk_20",
    "adulterated_milk_30",
    "cola",
    "orange_juice",
]

# Physical reference baselines at 25°C:
# Each class defines mean and standard deviation for:
# - pH
# - Base electrical conductivity (uS/cm)
# - TDS-to-EC conversion coefficient k (TDS = k * EC)
BASE_PROFILES: Dict[str, Dict[str, Any]] = {
    "plain_water": {
        "ph_mean": 7.20,
        "ph_std": 0.22,
        "ec_mean": 290.0,
        "ec_std": 45.0,
        "k_tds": 0.64,
        "k_tds_std": 0.02,
    },
    "salt_water": {
        "ph_mean": 7.05,
        "ph_std": 0.25,
        "ec_mean": 4400.0,
        "ec_std": 450.0,
        "k_tds": 0.52,  # Typical for NaCl dominated electrolytes
        "k_tds_std": 0.02,
    },
    "lemon_water": {
        "ph_mean": 2.75,
        "ph_std": 0.18,
        "ec_mean": 950.0,
        "ec_std": 120.0,
        "k_tds": 0.66,
        "k_tds_std": 0.03,
    },
    "fresh_milk": {
        # Unadulterated cow milk: pH 6.6-6.7, EC ~4600-5000 uS/cm
        "ph_mean": 6.65,
        "ph_std": 0.07,
        "ec_mean": 4850.0,
        "ec_std": 160.0,
        "k_tds": 0.28,  # Complex emulsion/lactose/protein matrix
        "k_tds_std": 0.015,
    },
    "adulterated_milk_10": {
        # 10% water added: slight drop in ionic concentration, pH slightly shifts to water
        "ph_mean": 6.71,
        "ph_std": 0.08,
        "ec_mean": 4420.0,  # Overlaps with fresh_milk tail
        "ec_std": 170.0,
        "k_tds": 0.29,
        "k_tds_std": 0.015,
    },
    "adulterated_milk_20": {
        # 20% water added: further diluted
        "ph_mean": 6.77,
        "ph_std": 0.09,
        "ec_mean": 3980.0,  # Overlaps with 10% adulterated
        "ec_std": 180.0,
        "k_tds": 0.31,
        "k_tds_std": 0.015,
    },
    "adulterated_milk_30": {
        # 30% water added: heavily watered down
        "ph_mean": 6.84,
        "ph_std": 0.10,
        "ec_mean": 3520.0,
        "ec_std": 190.0,
        "k_tds": 0.33,
        "k_tds_std": 0.015,
    },
    "cola": {
        # High phosphoric / carbonic acid, carbonation
        "ph_mean": 2.52,
        "ph_std": 0.14,
        "ec_mean": 1180.0,
        "ec_std": 130.0,
        "k_tds": 0.62,
        "k_tds_std": 0.025,
    },
    "orange_juice": {
        # Organic acids, sugars, high potassium
        "ph_mean": 3.75,
        "ph_std": 0.18,
        "ec_mean": 3350.0,
        "ec_std": 260.0,
        "k_tds": 0.68,
        "k_tds_std": 0.03,
    },
}


def generate_device_calibrations(num_devices: int = 5, rng: np.random.Generator = None) -> Dict[str, Dict[str, float]]:
    """
    Simulate unit-to-unit hardware fabrication variations (sensor offsets & sensitivities).
    This mimics real graphene/ISFET batch variations highlighted in Pannone et al. (2024).
    """
    if rng is None:
        rng = np.random.default_rng(42)

    devices = {}
    for i in range(1, num_devices + 1):
        dev_id = f"UNIT_{i:02d}"
        devices[dev_id] = {
            "ph_offset": float(rng.normal(0.0, 0.08)),           # +/- ~0.15 pH offset
            "ph_gain": float(rng.normal(1.0, 0.02)),             # +/- 2% sensitivity
            "ec_gain": float(rng.normal(1.0, 0.04)),             # +/- 4% cell constant error
            "ec_offset": float(rng.normal(0.0, 20.0)),           # baseline zero offset (uS/cm)
            "temp_offset": float(rng.normal(0.0, 0.3)),          # thermistor calibration offset (°C)
        }
    return devices


def generate_synthetic_dataset(
    samples_per_class: int = 300,
    num_devices: int = 5,
    random_seed: int = 42,
) -> pd.DataFrame:
    """
    Generate synthetic multi-sensor dataset with physical constraints and real-world non-idealities.
    """
    rng = np.random.default_rng(random_seed)
    devices = generate_device_calibrations(num_devices, rng)
    device_keys = list(devices.keys())

    records: List[Dict[str, Any]] = []
    total_samples = len(CLASSES) * samples_per_class

    # Global continuous index to simulate chronological sensor drift
    global_index = 0

    for label in CLASSES:
        profile = BASE_PROFILES[label]

        for _ in range(samples_per_class):
            global_index += 1
            # Randomly allocate a virtual sensor unit
            device_id = rng.choice(device_keys)
            cal = devices[device_id]

            # 1. Temperature modeling: room temperature ~21°C to 26°C with slight temporal cycle
            ambient_temp = 23.5 + 1.8 * np.sin(2 * np.pi * global_index / (total_samples / 3))
            sample_temp = ambient_temp + rng.normal(0.0, 0.4) + cal["temp_offset"]
            sample_temp = max(18.0, min(32.0, sample_temp))  # realistic bounds

            # 2. Sensor Drift Modeling:
            # - Baseline linear drift over test lifespan
            # - Small random walk accumulation
            drift_progress = global_index / total_samples
            ph_drift = 0.12 * np.sin(3 * np.pi * drift_progress) + 0.08 * drift_progress
            ec_drift = 25.0 * drift_progress + rng.normal(0.0, 4.0)

            # 3. Base Electrochemical Generation (at 25°C reference)
            # Sample intrinsic solution properties
            base_ph = rng.normal(profile["ph_mean"], profile["ph_std"])
            base_ec_25 = rng.normal(profile["ec_mean"], profile["ec_std"])
            base_ec_25 = max(50.0, base_ec_25)

            # 4. Temperature compensation effect:
            # Real aqueous conductivity increases ~1.9% per °C deviation from 25°C
            temp_coeff = 0.0191
            actual_ec = base_ec_25 * (1.0 + temp_coeff * (sample_temp - 25.0))

            # 5. TDS Computation:
            # TDS (ppm) = k_tds * EC(uS/cm) + chemical variance
            k_ratio = rng.normal(profile["k_tds"], profile["k_tds_std"])
            k_ratio = max(0.20, min(0.85, k_ratio))
            base_tds = actual_ec * k_ratio

            # 6. Apply Device-to-Device Variation & Drift & Sensor Noise
            sensor_ph = (base_ph * cal["ph_gain"]) + cal["ph_offset"] + ph_drift + rng.normal(0.0, 0.03)
            sensor_ec = (actual_ec * cal["ec_gain"]) + cal["ec_offset"] + ec_drift + rng.normal(0.0, 15.0)
            
            # TDS sensor reads through conductivity electrode with slight conversion noise
            sensor_tds = (base_tds * cal["ec_gain"]) + (cal["ec_offset"] * k_ratio) + rng.normal(0.0, 8.0)

            # Enforce physical validity
            sensor_ph = round(float(np.clip(sensor_ph, 1.5, 12.0)), 2)
            sensor_tds = round(float(max(10.0, sensor_tds)), 1)
            sensor_ec = round(float(max(20.0, sensor_ec)), 1)
            measured_temp = round(float(sample_temp), 1)

            records.append({
                "sample_id": f"SMP_{global_index:05d}",
                "device_id": device_id,
                "ph": sensor_ph,
                "tds": sensor_tds,
                "conductivity": sensor_ec,
                "temperature": measured_temp,
                "label": label,
                "is_simulated": True,
            })

    # Shuffle the dataset to emulate randomised testing sequences
    df = pd.DataFrame(records)
    df = df.sample(frac=1.0, random_state=random_seed).reset_index(drop=True)
    return df


def main():
    parser = argparse.ArgumentParser(description="Generate synthetic electronic tongue multi-sensor dataset.")
    parser.add_argument("--samples-per-class", type=int, default=300, help="Number of samples per class (default: 300)")
    parser.add_argument("--devices", type=int, default=5, help="Number of virtual sensor units to simulate (default: 5)")
    parser.add_argument("--seed", type=int, default=42, help="Random generator seed for reproducibility (default: 42)")
    parser.add_argument("--output", type=str, default="ml/data/sensor_data.csv", help="Output CSV path")
    args = parser.parse_args()

    # Ensure output directory exists
    output_dir = os.path.dirname(os.path.abspath(args.output))
    os.makedirs(output_dir, exist_ok=True)

    print(f"Generating synthetic sensor data ({args.samples_per_class} samples/class x {len(CLASSES)} classes)...")
    print(f"Simulating {args.devices} virtual sensor devices with drift and device-to-device variance.")

    df = generate_synthetic_dataset(
        samples_per_class=args.samples_per_class,
        num_devices=args.devices,
        random_seed=args.seed,
    )

    df.to_csv(args.output, index=False)
    print(f"Successfully saved {len(df)} samples to: {args.output}")

    print("\n--- Summary by Class ---")
    summary = df.groupby("label")[["ph", "tds", "conductivity", "temperature"]].mean().round(2)
    print(summary)


if __name__ == "__main__":
    main()
