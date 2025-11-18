# IoT Door Security Alert System (ESP32-CAM + PIR)

## Overview
A door security monitoring system built with **ESP32-CAM** and **PIR motion sensor**.
When motion is detected the ESP32-CAM captures an image, sounds a buzzer, and sends
the image and alert to a simple cloud endpoint (HTTP/MQTT). This repository contains
example firmware for the ESP32-CAM, a small Python Flask receiver, and MQTT publisher example.

## Quick Start (ESP32-CAM)
1. Install the Arduino core for ESP32 in Arduino IDE (https://github.com/espressif/arduino-esp32).
2. Open `esp32_cam/esp32_cam.ino` and update Wi-Fi credentials and server URL/MQTT settings.
3. Upload to your ESP32-CAM module.
4. Power the PIR sensor and buzzer from 5V (or as appropriate).
5. Start the Flask server (optional) to receive alerts:
   ```
   cd server
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   python flask_server.py
   ```
6. On motion, the ESP32-CAM will POST an image to the server or publish via MQTT.

## Contents
- `esp32_cam/esp32_cam.ino` - Arduino/PlatformIO sketch for ESP32-CAM
- `server/flask_server.py` - Flask app to receive images and alerts (example cloud endpoint)
- `server/requirements.txt` - Python dependencies for the server
- `mqtt/mqtt_publisher.py` - Example MQTT publisher to publish alerts (optional)
- `circuit.md` - Wiring and hardware notes

## Notes
- This is a demo implementation intended for learning and prototyping.
- Secure the endpoints and credentials before using publicly.
- Do not use this system as a safety-critical alarm without proper testing.
