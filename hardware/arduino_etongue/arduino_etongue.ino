/*
  ==============================================================================
  TestAI - Multi-Sensor Electronic Tongue & Food Safety Analyzer Firmware
  Target Board : Arduino Uno (ATmega328P) / Nano
  Baud Rate    : 9600 bps
  Output Format: pH,TDS,CONDUCTIVITY,TEMP\n (CSV once every 1000 ms)
  Inspired by  : Pannone et al., Nature 634 (2024)
  ==============================================================================
*/

// ==============================================================================
// 1. HARDWARE PIN DEFINITIONS
// ==============================================================================
const int PIN_PH  = A0;  // Analog input for pH probe module (e.g. PH-4502C / DFRobot)
const int PIN_TDS = A1;  // Analog input for Gravity TDS sensor module

// ==============================================================================
// 2. CALIBRATION CONSTANTS (User Configurable)
// ==============================================================================
// Operating ADC reference voltage (Arduino Uno 5.0V standard rail)
const float ADC_VREF = 5.00;

// ADC Resolution (10-bit: 0 to 1023)
const int ADC_RESOLUTION = 1024;

// pH Sensor Calibration:
// Measure voltage at pH 7.00 buffer (typically ~2.50V on PH-4502C with pot centered)
const float PH_NEUTRAL_VOLTAGE = 2.50; 
// Voltage slope per pH unit: (V_neutral - V_acid_4) / (7.0 - 4.0). Nominal ~0.18V/pH
const float PH_SLOPE = 0.18; 

// TDS Sensor Calibration:
// Calibration coefficient matching standard 1413 uS/cm or 500 ppm standard solution
const float TDS_CALIBRATION_FACTOR = 0.50; 

// Assumed reference temperature in Celsius if no external DS18B20/NTC is wired
const float FIXED_TEMPERATURE = 25.0; 

// Conversion ratio from TDS (ppm) to Electrical Conductivity (uS/cm)
// For typical aqueous mineral mixtures: TDS ~ 0.64 * EC  ==>  EC ~ TDS / 0.64
const float TDS_TO_EC_RATIO = 0.64;

// ==============================================================================
// 3. FILTERING & OVERSAMPLING CONSTANTS
// ==============================================================================
const int SAMPLE_COUNT = 30; // Analog oversampling sample size for noise suppression

// Timing variable
unsigned long lastPrintTime = 0;

void setup() {
  Serial.begin(9600);
  while (!Serial) {
    ; // Wait for serial port to connect (required for native USB boards)
  }
  
  pinMode(PIN_PH, INPUT);
  pinMode(PIN_TDS, INPUT);
}

// Function to read oversampled and averaged analog voltage
float readAnalogVoltage(int pin) {
  long sum = 0;
  for (int i = 0; i < SAMPLE_COUNT; i++) {
    sum += analogRead(pin);
    delay(2);
  }
  float avgRaw = (float)sum / SAMPLE_COUNT;
  return (avgRaw * ADC_VREF) / (float)ADC_RESOLUTION;
}

void loop() {
  unsigned long currentTime = millis();
  
  // Transmit telemetry exactly once every 1000 ms (1 Hz)
  if (currentTime - lastPrintTime >= 1000) {
    lastPrintTime = currentTime;

    // --------------------------------------------------------------------------
    // A. Read and Compute pH
    // --------------------------------------------------------------------------
    float phVoltage = readAnalogVoltage(PIN_PH);
    // Linear Nernst approximation: pH = 7.0 + (PH_NEUTRAL_VOLTAGE - V_measured) / PH_SLOPE
    float phValue = 7.0 + ((PH_NEUTRAL_VOLTAGE - phVoltage) / PH_SLOPE);
    // Physical bounds check
    if (phValue < 0.0) phValue = 0.0;
    if (phValue > 14.0) phValue = 14.0;

    // --------------------------------------------------------------------------
    // B. Read and Compute TDS (ppm) & Electrical Conductivity (uS/cm)
    // --------------------------------------------------------------------------
    float tdsVoltage = readAnalogVoltage(PIN_TDS);
    
    // Temperature compensation formula: f(T) = 1.0 + 0.02 * (T - 25.0)
    float tempCompensation = 1.0 + 0.02 * (FIXED_TEMPERATURE - 25.0);
    float compensatedVoltage = tdsVoltage / tempCompensation;

    // Polynomial transfer function for Gravity TDS sensor (voltage to ppm)
    // TDS = (133.42*V^3 - 255.86*V^2 + 857.39*V) * 0.5
    float tdsValue = (133.42 * pow(compensatedVoltage, 3) 
                    - 255.86 * pow(compensatedVoltage, 2) 
                    + 857.39 * compensatedVoltage) * TDS_CALIBRATION_FACTOR;
    if (tdsValue < 0.0) tdsValue = 0.0;

    // Compute Electrical Conductivity (EC in uS/cm) from TDS
    float conductivity = tdsValue / TDS_TO_EC_RATIO;
    if (conductivity < 0.0) conductivity = 0.0;

    // --------------------------------------------------------------------------
    // C. Output Telemetry via Serial in Expected CSV Format:
    // Format: "pH,TDS,CONDUCTIVITY,TEMP\n"
    // Example: "6.65,1360.2,4850.1,25.0"
    // --------------------------------------------------------------------------
    Serial.print(phValue, 2);
    Serial.print(",");
    Serial.print(tdsValue, 1);
    Serial.print(",");
    Serial.print(conductivity, 1);
    Serial.print(",");
    Serial.println(FIXED_TEMPERATURE, 1);
  }
}
