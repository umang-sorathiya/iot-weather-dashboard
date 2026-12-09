# IoT Live Weather Monitoring Dashboard

Real-time weather monitoring dashboard built with **Python**, **Flask**, **PySerial**, and **Arduino**.

## Features
- Background serial listener thread (`COM10`, 9600 baud) parsing Arduino sensor telemetry
- Live auto-refreshing HTML/CSS dashboard cards for Temperature, Humidity, Pressure, MQ135 Air Quality, and Rain Status

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Connect Arduino and update `COM_PORT` in `weather_web.py` if needed
3. Run: `python weather_web.py`
