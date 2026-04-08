# SentinelLite

Lightweight user-mode process monitoring prototype inspired by EDR architecture concepts.

## Overview

SentinelLite is a simple security-focused monitoring tool that tracks newly created processes in real time and applies basic behavioral detection logic.

This project was built as a learning exercise to explore:

- Process telemetry
- Risk scoring logic
- Behavioral detection concepts
- Windows system monitoring using Python

## Features

- Real-time process monitoring
- Suspicious name detection
- Suspicious path detection
- Memory usage analysis
- Risk scoring system (Low / Medium / High)
- Event logging to file

## Technologies Used

- Python
- psutil
- Basic risk scoring engine

## Project Structure

```
SentinelLite/
│
├── main.py
├── process_monitor.py
├── detection_engine.py
├── risk_scoring.py
├── logger_engine.py
├── config.py
├── requirements.txt
└── README.md
```

## How to Run

1. Install dependencies:

```
pip install psutil colorama
```

2. Run the monitor:

```
python main.py
```

## Future Improvements

- JSON export support
- Whitelisting system
- Basic web dashboard
- Improved detection logic

---

This project is part of my journey into cybersecurity and system-level software development.