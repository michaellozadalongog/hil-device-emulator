# Hardware-in-the-Loop (HIL) Device Emulator

An integration suite designed to interface embedded hardware microcontrollers directly with central computer processing software. This repository features C++ microcontroller firmware paired with an asynchronous Python telemetry parsing script to process incoming UART data streams.

## 🎛️ Engineering Core & Field Service Value
Field service engineers are tasked with evaluating software interfaces that integrate with actual physical circuit boards. This platform implements a robust **Hardware-in-the-Loop (HIL)** configuration. 

By flashing microcontrollers to generate synthetic, noisy biometric voltage variations and establishing active pipelines using raw serial protocols, it models real testing workflows managed by manufacturers like *Philips Healthcare* or *Olympus*.

## ⚙️ Repository Layout
* **`mock_hardware.ino`**: C++ source sketch meant to be flashed onto an Arduino, ESP32, or Raspberry Pi Pico to stream 50Hz serial data bursts.
* **`app.py`**: The asset parser tracking backend, parsing stream telemetry inputs down specified terminal serial ports.
* **`dashboard.py`**: A thread-safe, continuous monitoring console tracking raw hardware voltage numbers synchronously.

## 🚀 Setup & Deployment
Run this inside your isolated virtual environment sandbox to open the console:
```bash
source venv/bin/activate
python3 dashboard.py
```
