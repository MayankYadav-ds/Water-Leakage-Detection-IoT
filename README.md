# Smart Water Leakage Detection & Prediction

A compact IoT and machine-learning prototype for monitoring a water network, detecting abnormal pressure/flow behaviour, and recording alerts for review.

> **Project status:** The repository currently contains an ESP32 Arduino sketch and a Python CLI demo. The Android app, web dashboard, live API, and production valve controller are not included in this repository. Screenshots of an Android app cannot be provided until the app and genuine screenshots are added.

## How it works

- **ESP32 sketch (`main.ino`)** reads analog inputs connected to flow and pressure sensors, compares readings with configurable thresholds, and prints a normal/leak status to Serial Monitor.
- **Python demo (`main.py`)** invokes `LeakDetectionService` from the `app` package, bootstraps its model/database, simulates normal and leak scenarios, and prints detection and alert history.
- **SQLite** is used by the Python service for local records. Runtime database files are generated locally and are not source files.

The Arduino sketch and Python demo are separate prototype components in the current repository; the sketch does not currently send sensor readings to the Python service.

## Repository contents

```text
.
├── main.ino         # ESP32 sensor-reading and threshold demo
├── main.py          # Python detection-service demo entry point
├── requirements.txt # Python dependency manifest (references backend/requirements.txt)
└── .gitignore       # Ignores generated files and local databases
```

`main.py` imports `app.detector`, but the `app/` package is not currently present in this repository. Add the application package and its dependencies (or update the import/manifest) before running the Python demo from a clean clone.

## Hardware

- ESP32 development board
- Flow sensor with an output compatible with the chosen input circuit
- Pressure sensor with an output compatible with the chosen input circuit
- Arduino IDE or PlatformIO with the ESP32 board support package

### Pin configuration

The sketch currently assigns GPIO 4 to the flow input and GPIO 34 to the pressure input. Confirm the sensor output voltage and the board's ADC/input requirements before wiring. Sensor calibration and threshold values depend on the specific hardware.

## Run the ESP32 sketch

1. Open `main.ino` in Arduino IDE and select the correct ESP32 board and serial port.
2. Connect the sensors to the configured pins and provide suitable power/conditioning.
3. Upload the sketch and open Serial Monitor at **115200 baud**.
4. Adjust `flowThreshold` and `pressureThreshold` for the calibrated sensors.

The Wi-Fi variables in the sketch are placeholders (`YOUR_WIFI` and `YOUR_PASSWORD`); replace them locally. Never commit real credentials. Wi-Fi is initialized but currently is not used to transmit data.

## Run the Python demo

The demo requires the missing `app` package and the dependencies referenced by `requirements.txt`. Once those project files are present:

```bash
python -m pip install -r requirements.txt
python main.py
```

The demo is designed to show a normal scenario and simulated leaks near nodes 2 and 3, then print recent records and alert information.

## Android screenshots

No Android source project, APK, or screenshots are present in this repository. Add genuine, non-sensitive screenshots under `docs/images/` and link them here, for example:

```markdown
![Android dashboard](docs/images/android-dashboard.png)
```

Do not use mock screenshots as evidence of a running app. Crop or blur personal notifications, phone numbers, account names, network identifiers, and location details before publishing screenshots.

## Security and data

- Keep Wi-Fi passwords, API keys, tokens, and private network details out of source control.
- Generated SQLite databases and local data files are ignored by Git.
- Use synthetic or anonymized sensor data in public examples.
- This is a prototype; validate sensor calibration, thresholds, and response behaviour before relying on it in a real water system.

## Contributing

Issues and pull requests are welcome. Please include reproducible steps and avoid uploading credentials, personal data, or private sensor logs.

## License

No license file is currently included. All rights remain with the repository owner unless a license is added.
