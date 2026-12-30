/*
  PADMA-POWER — ESP32 + INA219 serial logger
  Starter firmware; not hardware-validated.
  Install "Adafruit INA219" from Arduino Library Manager.
  Default ESP32 I2C pins: SDA=GPIO21, SCL=GPIO22.
  Serial CSV output: 115200 baud.

  Use only a low-voltage DC source within your actual sensor rating.
  Put VIN+/VIN- in series with the positive load path (high-side).
  Never directly parallel the PV and generator outputs.
  Power ESP32 from USB during initial bench testing.
*/
#include <Wire.h>
#include <Adafruit_INA219.h>

constexpr int I2C_SDA = 21;
constexpr int I2C_SCL = 22;
constexpr unsigned long SAMPLE_INTERVAL_MS = 1000;

Adafruit_INA219 ina219;
unsigned long lastSample = 0;
bool sensorReady = false;

void setup() {
  Serial.begin(115200);
  delay(500);
  Wire.begin(I2C_SDA, I2C_SCL);
  sensorReady = ina219.begin();

  if (!sensorReady) {
    Serial.println("# ERROR: INA219 not detected; check power, I2C wiring and address.");
    return;
  }

  Serial.println("# PADMA-POWER INA219 logger");
  Serial.println("# Units: ms,V,mV,mA,mW");
  Serial.println("elapsed_ms,bus_voltage_V,shunt_voltage_mV,current_mA,power_mW");
}

void loop() {
  if (!sensorReady) {
    delay(2000);
    return;
  }

  const unsigned long now = millis();
  if (now - lastSample < SAMPLE_INTERVAL_MS) return;
  lastSample = now;

  const float busV = ina219.getBusVoltage_V();
  const float shuntmV = ina219.getShuntVoltage_mV();
  const float currentmA = ina219.getCurrent_mA();
  const float powermW = ina219.getPower_mW();

  if (isnan(busV) || isnan(shuntmV) || isnan(currentmA) || isnan(powermW)) {
    Serial.println("# ERROR: invalid sensor reading");
    return;
  }

  Serial.print(now); Serial.print(',');
  Serial.print(busV, 3); Serial.print(',');
  Serial.print(shuntmV, 3); Serial.print(',');
  Serial.print(currentmA, 3); Serial.print(',');
  Serial.println(powermW, 3);
}
