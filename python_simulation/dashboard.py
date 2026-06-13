import streamlit as st
import pandas as pd
import random
import os
from datetime import datetime
import matplotlib.pyplot as plt

# -------------------------
# Page Config
# -------------------------

st.set_page_config(
    page_title="Smart Agriculture Dashboard",
    page_icon="🌱",
    layout="wide"
)

CSV_FILE = "../data/sensor_logs.csv"

# -------------------------
# Custom Styling
# -------------------------

st.markdown("""
<style>

/* Main App Background */
.stApp {
    background-color: #e8f5e9;
}

/* Main Container */
.block-container {
    padding-top: 2rem;
}

/* Headers */
h1, h2, h3 {
    color: #1b5e20 !important;
    font-weight: bold;
}

/* Metric Cards */
[data-testid="metric-container"] {
    background-color: #ffffff;
    border: 2px solid #66bb6a;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 2px 4px 10px rgba(0,0,0,0.1);
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #c8e6c9;
}

/* Buttons */
.stButton > button {
    background-color: #2e7d32;
    color: white;
    border-radius: 10px;
    border: none;
}

/* Progress Bar */
.stProgress > div > div > div > div {
    background-color: #2e7d32;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border-radius: 10px;
    border: 1px solid #81c784;
}

</style>
""", unsafe_allow_html=True)

# -------------------------
# Header
# -------------------------

st.title("🌱 IoT Smart Agriculture Monitoring System")
st.caption("Real-Time Smart Farming Dashboard")

current_time = datetime.now().strftime(
    "%d-%m-%Y %H:%M:%S"
)

st.write(f"🕒 Last Updated: {current_time}")

# -------------------------
# Sidebar
# -------------------------

st.sidebar.title("🎛 Smart Controls")

manual_mode = st.sidebar.checkbox(
    "Manual Sensor Mode"
)

if manual_mode:

    soil = st.sidebar.slider(
        "🌱 Soil Moisture (%)",
        0,
        100,
        45
    )

    temp = st.sidebar.slider(
        "🌡 Temperature (°C)",
        0,
        50,
        28
    )

    humidity = st.sidebar.slider(
        "💧 Humidity (%)",
        0,
        100,
        60
    )

    light = st.sidebar.slider(
        "☀ Light Intensity",
        0,
        1000,
        500
    )

    water = st.sidebar.slider(
        "🚰 Water Level (%)",
        0,
        100,
        70
    )

else:

    soil = random.randint(20, 90)
    temp = random.randint(20, 40)
    humidity = random.randint(30, 90)
    light = random.randint(200, 1000)
    water = random.randint(10, 100)

# -------------------------
# Pump Logic
# -------------------------

pump_status = "OFF"

if soil < 35:
    pump_status = "ON"

# -------------------------
# Alerts
# -------------------------

alerts = []

if soil < 35:
    alerts.append("⚠️ Dry Soil Alert")

if temp > 35:
    alerts.append("🔥 High Temperature Alert")

if water < 20:
    alerts.append("🚨 Low Water Level Alert")

if light < 300:
    alerts.append("💡 Low Light Alert")

# -------------------------
# Farm Health Score
# -------------------------

health_score = 100

if soil < 35:
    health_score -= 25

if temp > 35:
    health_score -= 20

if water < 20:
    health_score -= 25

if light < 300:
    health_score -= 15

# -------------------------
# Save Data
# -------------------------

new_row = {
    "timestamp": datetime.now(),
    "soil_moisture": soil,
    "temperature": temp,
    "humidity": humidity,
    "light_intensity": light,
    "water_level": water,
    "pump_status": pump_status
}

df_new = pd.DataFrame([new_row])

file_exists = os.path.isfile(CSV_FILE)

df_new.to_csv(
    CSV_FILE,
    mode="a",
    header=not file_exists,
    index=False
)

df = pd.read_csv(CSV_FILE)

# -------------------------
# KPI Cards
# -------------------------

st.subheader("📊 Smart Farm Monitoring")

col1, col2, col3 = st.columns(3)

col1.metric(
    "🌱 Soil Moisture",
    f"{soil}%"
)

col2.metric(
    "🌡 Temperature",
    f"{temp}°C"
)

col3.metric(
    "💧 Humidity",
    f"{humidity}%"
)

col4, col5, col6 = st.columns(3)

col4.metric(
    "☀ Light Intensity",
    light
)

col5.metric(
    "🚰 Water Level",
    f"{water}%"
)

col6.metric(
    "🚿 Pump Status",
    pump_status
)

# -------------------------
# Farm Health
# -------------------------

st.subheader("🧠 Farm Health Score")

st.progress(health_score)

st.write(
    f"Farm Health Score: {health_score}%"
)

# -------------------------
# Chart
# -------------------------

st.subheader("📈 Smart Agriculture Analytics")

fig, ax = plt.subplots(figsize=(12, 5))

ax.plot(
    df["soil_moisture"].tail(20),
    label="Soil Moisture"
)

ax.plot(
    df["temperature"].tail(20),
    label="Temperature"
)

ax.plot(
    df["humidity"].tail(20),
    label="Humidity"
)

ax.legend()

st.pyplot(fig)

# -------------------------
# Alerts Section
# -------------------------

st.subheader("🚨 Alert Center")

if alerts:
    for alert in alerts:
        st.error(alert)
else:
    st.success(
        "✅ Farm Conditions Normal"
    )

# -------------------------
# Logs
# -------------------------

st.subheader("📄 Recent Sensor Logs")

st.dataframe(df.tail(10))

# -------------------------
# Download CSV
# -------------------------

st.download_button(
    label="📥 Download Sensor Logs",
    data=df.to_csv(index=False),
    file_name="sensor_logs.csv",
    mime="text/csv"
)

st.success(
    "🌱 Smart Agriculture System Running Successfully"
)