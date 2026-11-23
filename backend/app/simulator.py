"""
TestAI - Virtual Sensor Stream Simulator
Simulates a multi-sensor electronic tongue streaming data in real-time
with Gaussian measurement noise, temporal drift, and temperature coupling.
All messages are explicitly stamped with `"source": "simulated"`.
"""

import time
import math
import random
from typing import Dict, Any

# Reference baseline profiles
BASE_LIQUIDS: Dict[str, Dict[str, float]] = {
    "plain_water": {"ph": 7.20, "ec": 290.0, "k": 0.64},
    "salt_water": {"ph": 7.05, "ec": 4400.0, "k": 0.52},
    "lemon_water": {"ph": 2.75, "ec": 950.0, "k": 0.66},
    "fresh_milk": {"ph": 6.65, "ec": 4850.0, "k": 0.28},
    "adulterated_milk_10": {"ph": 6.71, "ec": 4420.0, "k": 0.29},
    "adulterated_milk_20": {"ph": 6.77, "ec": 3980.0, "k": 0.31},
    "adulterated_milk_30": {"ph": 6.84, "ec": 3520.0, "k": 0.33},
    "cola": {"ph": 2.52, "ec": 1180.0, "k": 0.62},
    "orange_juice": {"ph": 3.75, "ec": 3350.0, "k": 0.68},
}


class VirtualSensorSimulator:
    """
    Maintains continuous state for a virtual electronic tongue:
    - Simulates slow continuous baseline drift over time (polarization / fouling)
    - Applies temperature fluctuations
    - Stretches and perturbs readings with realistic Gaussian noise
    """
    def __init__(self):
        self.step_count = 0
        self.ambient_temp = 23.5
        self.current_liquid = "fresh_milk"

    def set_liquid(self, liquid_name: str):
        if liquid_name in BASE_LIQUIDS:
            self.current_liquid = liquid_name

    def generate_next_reading(self) -> Dict[str, Any]:
        self.step_count += 1
        t = self.step_count

        # Slow ambient temperature oscillation: 22.0 - 25.0 °C
        temp = self.ambient_temp + 1.2 * math.sin(t * 0.05) + random.gauss(0.0, 0.2)
        temp = round(float(temp), 1)

        profile = BASE_LIQUIDS.get(self.current_liquid, BASE_LIQUIDS["plain_water"])

        # Temporal drift terms (slow sinusoidal + linear baseline drift)
        ph_drift = 0.05 * math.sin(t * 0.03) + 0.001 * t
        ec_drift = 15.0 * math.sin(t * 0.02) + 0.1 * t

        # Temperature coupling (+1.91% per °C from 25°C)
        temp_factor = 1.0 + 0.0191 * (temp - 25.0)

        # Baseline + noise + drift
        ph_val = profile["ph"] + ph_drift + random.gauss(0.0, 0.04)
        ec_val = (profile["ec"] * temp_factor) + ec_drift + random.gauss(0.0, 18.0)
        tds_val = (ec_val * profile["k"]) + random.gauss(0.0, 8.0)

        # Physical clamping
        ph_val = round(max(1.0, min(14.0, ph_val)), 2)
        tds_val = round(max(5.0, tds_val), 1)
        ec_val = round(max(10.0, ec_val), 1)

        return {
            "ph": ph_val,
            "tds": tds_val,
            "conductivity": ec_val,
            "temperature": temp,
            "source": "simulated",
            "liquid": self.current_liquid,
            "step": self.step_count,
            "timestamp": time.time(),
        }
