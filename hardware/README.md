# TestAI Hardware Interface: Arduino Electronic Tongue

This directory contains the firmware and wiring specifications for connecting physical chemical sensors to the **TestAI** machine learning platform via the browser's native **Web Serial API**.

---

## 1. System Architecture & Data Protocol

The Arduino Uno / Nano microcontroller samples analog chemical sensor probes, computes oversampled averages, applies temperature compensation, and transmits a comma-separated reading over USB Serial once per second:

```text
Format: "pH,TDS,CONDUCTIVITY,TEMP\n"
Baud  : 9600 bps, 8-N-1
Example: "6.65,1360.2,4850.1,25.0"
```

The Web Serial layer in the frontend reads this stream, validates incoming numbers against the universal `SensorReading` schema with `source: "hardware"`, and feeds them into the PyTorch 1D-Conv ANN classification and SHAP attribution pipeline.

---

## 2. Hardware Wiring Table

| Component | Sensor Pin / Terminal | Arduino Uno Pin | Power Rail | Description & Function |
| :--- | :--- | :--- | :--- | :--- |
| **pH Sensor Module**<br>*(e.g., PH-4502C / DFRobot Analog pH)* | **VCC** | `5V` | $5.0\,\text{V}$ | Positive power rail |
| | **GND** | `GND` | Ground | Common ground |
| | **Po / AOUT** | `A0` | $0 - 5.0\,\text{V}$ | Analog pH voltage output |
| | **To** | *NC (or `A2`)* | &mdash; | Optional analog temperature pin |
| **Gravity TDS Sensor**<br>*(Total Dissolved Solids)* | **VCC / +** | `5V` | $5.0\,\text{V}$ | Positive power rail |
| | **GND / -** | `GND` | Ground | Common ground |
| | **Signal / A** | `A1` | $0 - 2.3\,\text{V}$ | Analog TDS sensor voltage |
| **Status LED** *(Optional)* | Anode ($+$) via $220\,\Omega$ | `D13` | Digital | Blinks on telemetry transmission |

> **IMPORTANT**: Ensure all sensor ground lines share a common ground with the Arduino `GND` rail to prevent ground loops and erratic ADC noise.

---

## 3. Sensor Calibration Procedure

Calibration constants are declared at the top of [`hardware/arduino_etongue/arduino_etongue.ino`](./arduino_etongue/arduino_etongue.ino). Follow this sequence prior to first liquid analysis:

### A. pH Sensor Calibration
1. **Neutral Offset Calibration (pH 7.00)**:
   - Rinse the glass electrode with deionized or distilled water and gently pat dry.
   - Immerse the probe into standard **pH 7.00** buffer solution.
   - Adjust the potentiometer on the pH-4502C module (or update `PH_NEUTRAL_VOLTAGE` in the sketch) until the analog voltage on pin `A0` reads approximately $2.50\,\text{V}$ (or Serial outputs `7.00`).
2. **Acid Slope Calibration (pH 4.01)**:
   - Rinse the probe and immerse it into standard **pH 4.01** buffer solution.
   - Note the voltage $V_{4.01}$. Calculate:
     $$\text{PH\_SLOPE} = \frac{V_{\text{neutral}} - V_{4.01}}{7.00 - 4.01}$$
   - Update `PH_SLOPE` in `arduino_etongue.ino` (nominal default: `0.18`).

### B. TDS / Conductivity Sensor Calibration
1. Immerse the TDS probe into a standard calibration solution (e.g. **$1413\,\mu\text{S/cm}$** conductivity standard or **$500\,\text{ppm}$** $\text{NaCl}$ solution).
2. Read the raw output on the Arduino Serial Monitor at 9600 baud.
3. If the reading deviates from the solution value, adjust `TDS_CALIBRATION_FACTOR` in the sketch:
   $$\text{TDS\_CALIBRATION\_FACTOR}_{\text{new}} = \text{TDS\_CALIBRATION\_FACTOR}_{\text{current}} \times \left(\frac{\text{Target Value}}{\text{Measured Value}}\right)$$
4. Re-upload the firmware to the Arduino.

---

## 4. Connecting via the Web Serial UI

1. Connect the Arduino Uno to your laptop/PC using a standard USB-A to USB-B cable.
2. Open the **TestAI Dashboard** in Google Chrome or Microsoft Edge (Web Serial is natively supported).
3. Select the **Hardware (Web Serial)** tab in the top navigation.
4. Click **"Connect Arduino"**.
5. In the browser permission pop-up, select the COM port corresponding to your Arduino (e.g. `USB-SERIAL CH340 (COM3)` or `Arduino Uno (COM4)`) and click **Connect**.
6. The dashboard will automatically transition to **`HARDWARE CONNECTED`**, reading live telemetry at 9600 baud and streaming real electrochemical readings into the neural network!
