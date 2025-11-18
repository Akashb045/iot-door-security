# Wiring & Circuit Notes (ESP32-CAM + PIR + Buzzer)

**ESP32-CAM (AI-Thinker) typical pins**
- 5V (or VIN) -> VCC (power)
- GND -> GND
- GPIO 13 -> PIR output (digital read)
- GPIO 12 -> Buzzer (digital output)
- Camera pins are internal and used by the module

**PIR Sensor**
- VCC -> 5V
- GND -> GND
- OUT -> GPIO 13 (or other digital pin)

**Buzzer**
- One pin -> GPIO 12
- Other pin -> GND

**Power Notes**
- ESP32-CAM modules can be power-hungry at capture time. Use a stable 5V supply (1A or more recommended) or use a dedicated power regulator.
