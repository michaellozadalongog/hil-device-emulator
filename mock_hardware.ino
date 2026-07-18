// Simulated ECG/Biometric Heartbeat Waveform generator for Arduino/ESP32
unsigned long lastTransmission = 0;
const int interval = 20; // Stream telemetry at 50Hz (every 20ms)
float angle = 0.0;

void setup() {
  Serial.begin(115200); // Open standard UART communication pipeline
}

void loop() {
  unsigned long currentMillis = millis();
  
  if (currentMillis - lastTransmission >= interval) {
    lastTransmission = currentMillis;
    
    // Generate a synthetic physiological waveform (Sine wave baseline + random variance)
    float baseHeartrateSignal = sin(angle) * 1.5;
    float noise = (random(-100, 100) / 100.0) * 0.15;
    float finalVoltageTelemetry = baseHeartrateSignal + noise;
    
    // Pump telemetry down the serial pipeline
    Serial.print("VITAL_HR:");
    Serial.println(finalVoltageTelemetry, 4);
    
    angle += 0.1;
    if (angle > 360.0) angle = 0.0;
  }
}
