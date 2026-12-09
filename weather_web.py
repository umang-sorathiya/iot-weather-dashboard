import serial
import threading
from flask import Flask, render_template_string

# ✅ YOUR ARDUINO PORT
COM_PORT = "COM10"
BAUD_RATE = 9600

app = Flask(__name__)

temperature = "--"
humidity = "--"
pressure = "--"
air_quality = "--"
rain_status = "--"

def read_serial():
    global temperature, humidity, pressure, air_quality, rain_status
    try:
        ser = serial.Serial(COM_PORT, BAUD_RATE, timeout=1)
        print("✅ Connected to COM5")
    except Exception as e:
        print("❌ Serial connection failed:", e)
        return

    while True:
        try:
            line = ser.readline().decode(errors="ignore").strip()

            if not line:
                continue

            print("SERIAL >>", line)   # ✅ Shows values in CMD

            # ✅ Temperature & Humidity
            if "Temperature" in line and "Humidity" in line:
                # Example:
                # Temperature: 27.40 *C  (81.32 *F), Humidity: 48.70 %
                parts = line.replace(",", "").split()
                temperature = parts[1]
                humidity = parts[-2]

            # ✅ Pressure
            elif "Pressure" in line:
                # Example:
                # Pressure = 1013.25 hPa
                pressure = line.split("=")[-1].strip()

            # ✅ MQ135
            elif "MQ135" in line:
                # Example:
                # MQ135 Air Quality (raw): 524
                air_quality = line.split(":")[-1].strip()

            # ✅ Rain Status
            elif "Rain Sensor" in line:
                # Example:
                # Rain Sensor Analog: 700  | Digital: 1  -> No rain
                rain_status = line.split("->")[-1].strip()

        except Exception as e:
            print("Serial read error:", e)

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Live Weather Dashboard</title>
    <meta http-equiv="refresh" content="2">
    <style>
        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #74ebd5, #9face6);
            min-height: 100vh;
        }

        h1 {
            text-align: center;
            padding: 20px;
            color: white;
        }

        .container {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 20px;
            padding: 20px;
        }

        .card {
            background: white;
            border-radius: 15px;
            padding: 25px;
            box-shadow: 0 10px 20px rgba(0,0,0,0.25);
            text-align: center;
        }

        .temp   { background: #ff9a9e; }
        .humid  { background: #a1c4fd; }
        .press  { background: #fbc2eb; }
        .air    { background: #fddb92; }
        .rain   { background: #c2ffd8; }

        .title {
            font-size: 18px;
            font-weight: bold;
            margin-bottom: 10px;
        }

        .value {
            font-size: 28px;
            font-weight: bold;
        }

        footer {
            text-align: center;
            color: white;
            padding: 10px;
            font-size: 14px;
        }
    </style>
</head>
<body>

<h1>🌤 Live Weather Monitoring System</h1>

<div class="container">
    <div class="card temp">
        <div class="title">🌡 Temperature (°C)</div>
        <div class="value">{{ temp }}</div>
    </div>

    <div class="card humid">
        <div class="title">💧 Humidity (%)</div>
        <div class="value">{{ hum }}</div>
    </div>

    <div class="card press">
        <div class="title">🌬 Pressure</div>
        <div class="value">{{ pres }}</div>
    </div>

    <div class="card air">
        <div class="title">🌫 Air Quality (MQ135)</div>
        <div class="value">{{ air }}</div>
    </div>

    <div class="card rain">
        <div class="title">🌧 Rain Status</div>
        <div class="value">{{ rain }}</div>
    </div>
</div>

<footer style="background: rgba(0,0,0,0.2); padding: 15px; margin-top: 20px;">
    <div style="text-align:center; color:white; font-size:15px; font-weight:bold;">
        Project Members
    </div>

    <table style="margin:10px auto; border-collapse:collapse; color:white; font-size:14px;">
        <tr>
            <th style="border:1px solid white; padding:8px 15px;">Name</th>
            <th style="border:1px solid white; padding:8px 15px;">Enrollment No</th>
        </tr>
        <tr>
            <td style="border:1px solid white; padding:8px 15px;">Ritvik Shrigaddi</td>
            <td style="border:1px solid white; padding:8px 15px;">202400319010125</td>
        </tr>
        <tr>
            <td style="border:1px solid white; padding:8px 15px;">Umang Sorathiya</td>
            <td style="border:1px solid white; padding:8px 15px;">202400319010129</td>
        </tr>
        <tr>
            <td style="border:1px solid white; padding:8px 15px;">Milan Purhoit</td>
            <td style="border:1px solid white; padding:8px 15px;">202400319010117</td>
        </tr>
    </table>

    <div style="text-align:center; color:white; font-size:13px;">
        Real-Time Weather Monitoring | Arduino UNO + Python + Web Dashboard
    </div>
</footer>


</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(
        HTML_PAGE,
        temp=temperature,
        hum=humidity,
        pres=pressure,
        air=air_quality,
        rain=rain_status
    )

if __name__ == "__main__":
    t = threading.Thread(target=read_serial, daemon=True)
    t.start()

    print("🌐 Open browser and go to: http://127.0.0.1:5000")
    app.run(host="0.0.0.0", port=5000)
