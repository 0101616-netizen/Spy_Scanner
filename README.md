# Spy Scanner Project

A modular MicroPython project that reads raw UART binary frames from an **HLK-LD2450 24GHz mmWave radar sensor**, converts the hex bytes into real-time `(X, Y)` coordinates and speed values, and renders target tracking data onto an **OLED display**.

---

## Project Structure

The codebase separates hardware drivers, binary protocol parsing, and display rendering into distinct modules:

```text
/
├── ssd1306.py    # Standard MicroPython SSD1306 OLED display driver
├── ld2450.py     # UART reader and 30-byte binary frame parser for the LD2450
└── main.py       # Hardware initialization and main read/display loop
```

### Module Breakdown
* **`ld2450.py`**: Handles UART serial communication (256,000 baud), validates the `AA FF 03 00` header and `55 CC` footer, and decodes the 16-bit signed coordinate and speed bytes for up to 3 simultaneous targets.
* **`ssd1306.py`**: Low-level I2C/SPI driver for controlling the monochrome OLED screen.
* **`main.py`**: Initializes the UART and I2C buses, polls the radar module for parsed target tuples, and draws coordinates/radar blips onto the screen.

---

## Hardware Requirements

* **Microcontroller**: ESP32 or ESP8266 running MicroPython
* **Radar Sensor**: Hi-Link HLK-LD2450 (24GHz Multi-Target Tracking Sensor)
* **Display**: 0.96" or 1.3" SSD1306 OLED (128x64, I2C)
* **Power**: 5V power supply for the LD2450 (3.3V logic level on UART TX/RX)

---

## Wiring Reference

| LD2450 Pin | ESP32 Pin (Example) | Notes |
| :--- | :--- | :--- |
| **5V** | `5V` / `VIN` | LD2450 requires 5V power |
| **GND** | `GND` | Common ground |
| **TX** | `GPIO 16` (RX2) | Radar transmit to ESP receive |
| **RX** | `GPIO 17` (TX2) | Radar receive to ESP transmit |

| SSD1306 OLED Pin | ESP32 Pin (Example) | Notes |
| :--- | :--- | :--- |
| **VCC** | `3V3` | 3.3V logic power |
| **GND** | `GND` | Common ground |
| **SCL** | `GPIO 22` | I2C Clock |
| **SDA** | `GPIO 21` | I2C Data |

*(Note: Adjust GPIO pin numbers in `main.py` to match your specific board wiring.)*

---

## Installation & Setup

1. **Flash MicroPython** onto your ESP32/ESP8266 if not already installed.
2. **Upload all files** (`ssd1306.py`, `ld2450.py`, and `main.py`) to the root directory (`/`) of the board using Thonny IDE or `mpremote`:
   
   ```bash
   mpremote cp ssd1306.py ld2450.py main.py :
   ```
4. **Reset the board** to automatically run `main.py`.

---

## LD2450 Data Protocol Summary

* **Baud Rate**: `256000` (8N1)
* **Frame Size**: 30 bytes per report
* **Header**: `0xAA 0xFF 0x03 0x00`
* **Footer**: `0x55 0xCC`
* **Target Data**: Up to 3 targets per frame (8 bytes each: X coordinate, Y coordinate, Speed, and Distance Resolution).
