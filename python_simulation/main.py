import pandas as pd
import time
import os
from datetime import datetime

from sensor_simulator import generate_sensor_data


CSV_FILE = "../data/sensor_logs.csv"


def irrigation_logic(soil_moisture):
    """
    Smart irrigation logic
    """

    if soil_moisture < 35:
        return "ON"
    elif soil_moisture > 60:
        return "OFF"
    return "STANDBY"


def generate_alerts(data):
    """
    Generate smart agriculture alerts
    """

    alerts = []

    if data["soil_moisture"] < 35:
        alerts.append("⚠️ Dry Soil Alert")

    if data["temperature"] > 35:
        alerts.append("🔥 High Temperature Alert")

    if data["water_level"] < 20:
        alerts.append("🚨 Low Water Level Alert")

    if data["light_intensity"] < 300:
        alerts.append("💡 Low Light Alert")

    return alerts


def save_to_csv(data, pump_status):
    """
    Save sensor data to CSV
    """

    row = {
        "timestamp": datetime.now(),
        "soil_moisture": data["soil_moisture"],
        "temperature": data["temperature"],
        "humidity": data["humidity"],
        "light_intensity": data["light_intensity"],
        "water_level": data["water_level"],
        "pump_status": pump_status
    }

    df = pd.DataFrame([row])

    file_exists = os.path.isfile(CSV_FILE)

    df.to_csv(
        CSV_FILE,
        mode="a",
        header=not file_exists,
        index=False
    )


while True:

    sensor_data = generate_sensor_data()

    pump_status = irrigation_logic(
        sensor_data["soil_moisture"]
    )

    alerts = generate_alerts(sensor_data)

    print("\n===== SMART AGRICULTURE REPORT =====")
    print(
        f"Soil Moisture: "
        f"{sensor_data['soil_moisture']}%"
    )
    print(
        f"Temperature: "
        f"{sensor_data['temperature']}°C"
    )
    print(
        f"Humidity: "
        f"{sensor_data['humidity']}%"
    )
    print(
        f"Light Intensity: "
        f"{sensor_data['light_intensity']}"
    )
    print(
        f"Water Level: "
        f"{sensor_data['water_level']}%"
    )
    print(f"Pump Status: {pump_status}")

    print("\nAlerts:")

    if alerts:
        for alert in alerts:
            print(alert)
    else:
        print("✅ No Alerts")

    save_to_csv(sensor_data, pump_status)

    time.sleep(5)