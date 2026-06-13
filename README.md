# 🌱 IoT-Enabled Smart Agriculture Monitoring System

## 📌 Project Overview

The **IoT-Enabled Smart Agriculture Monitoring System** is a smart farming solution designed to monitor agricultural environmental conditions in real time using virtual IoT sensors and automation logic.

This project simulates important agricultural parameters such as:

* 🌱 Soil Moisture
* 🌡 Temperature
* 💧 Humidity
* ☀ Light Intensity
* 🚰 Water Level

The system automatically analyzes sensor values, generates alerts, and simulates irrigation decisions to improve crop growth and water efficiency.

A professional dashboard is implemented using **Python and Streamlit** to visualize real-time farm conditions.

---

## 🎯 Objective

The objective of this project is to develop an **IoT-based smart agriculture monitoring platform** that:

* Monitors environmental conditions in real time
* Detects dry soil conditions
* Automates irrigation decisions
* Generates smart alerts
* Logs sensor data for analysis
* Provides a real-time monitoring dashboard

---

## 🚨 Problem Statement

Traditional farming methods often face issues such as:

* Overwatering crops
* Underwatering crops
* Water wastage
* Manual monitoring
* Delayed response to environmental changes

This smart agriculture system helps reduce these issues through automation and real-time monitoring.

---

## 🌍 Industry Relevance

Smart Agriculture is widely used in:

* Smart Farming Startups
* Greenhouses
* Agriculture Companies
* Irrigation Systems
* Precision Farming
* Automated Crop Monitoring

This project demonstrates core IoT concepts used in modern agriculture systems.

---

## 🛠 Technologies Used

### Programming Language

* Python

### Libraries

* Streamlit
* Pandas
* Matplotlib
* NumPy

### Simulation

* Virtual Sensor Simulation

### Dashboard

* Streamlit Dashboard

### Data Storage

* CSV Logging

---

## ⚙ Features

✅ Real-time Sensor Monitoring
✅ Virtual IoT Sensor Simulation
✅ Soil Moisture Monitoring
✅ Temperature Monitoring
✅ Humidity Monitoring
✅ Light Intensity Monitoring
✅ Water Level Detection
✅ Automated Irrigation Logic
✅ Pump ON/OFF Simulation
✅ Smart Alert System
✅ CSV Data Logging
✅ Interactive Dashboard
✅ Sensor Trend Graphs
✅ Farm Health Monitoring

---

## 🧠 System Workflow

```text
Sensor Data
      ↓
Python Simulation
      ↓
Threshold Analysis
      ↓
Smart Decision Logic
      ↓
Dashboard Update
      ↓
Alert Generation
      ↓
Pump ON/OFF Decision
      ↓
CSV Logging
```

---

## 🏗 Project Architecture

```text
+---------------------------+
| Virtual Sensor Simulation |
+---------------------------+
            ↓
+---------------------------+
| Data Processing Layer     |
+---------------------------+
            ↓
+---------------------------+
| Threshold Decision Logic  |
+---------------------------+
            ↓
+-----------------------------------+
| Dashboard + Alerts + CSV Logging |
+-----------------------------------+
            ↓
+---------------------------+
| Pump Automation Logic     |
+---------------------------+
```

---

## 📂 Folder Structure

```text
IoT-Smart-Agriculture-Monitoring-System/
│
├── arduino_code/
│   └── smart_agriculture.ino
│
├── python_simulation/
│   ├── main.py
│   ├── dashboard.py
│   └── sensor_simulator.py
│
├── dashboard/
│
├── data/
│   └── sensor_logs.csv
│
├── outputs/
│
├── images/
│
├── circuit_diagram/
│
├── docs/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🔧 Installation Guide

### 1. Clone Repository

```bash
git clone https://github.com/your-username/IoT-Smart-Agriculture-Monitoring-System.git
```

### 2. Navigate to Project Folder

```bash
cd IoT-Smart-Agriculture-Monitoring-System
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Dashboard

```bash
cd python_simulation
streamlit run dashboard.py
```

---

## 📊 Dashboard Features

The dashboard includes:

* Real-time Sensor Monitoring
* Soil Moisture Tracking
* Temperature Monitoring
* Humidity Analysis
* Light Intensity Detection
* Water Level Monitoring
* Smart Alerts
* Pump Status
* Farm Health Score
* CSV Download
* Sensor Trend Visualization

---

## 🚿 Smart Irrigation Logic

### Pump ON Condition

```text
If Soil Moisture < 35%
→ Pump ON
```

### Pump OFF Condition

```text
If Soil Moisture ≥ 35%
→ Pump OFF
```

---

## 🚨 Smart Alerts

The system generates alerts for:

### Dry Soil Alert

When soil moisture becomes too low.

### High Temperature Alert

When temperature exceeds threshold.

### Low Water Level Alert

When tank water becomes low.

### Low Light Alert

When insufficient light is detected.

---

## 📈 Sample Output

```text
Soil Moisture: 20%
Temperature: 38°C
Humidity: 65%
Light Intensity: 200
Water Level: 10%

Pump Status: ON

Alerts:
⚠ Dry Soil Alert
🔥 High Temperature Alert
🚨 Low Water Level Alert
💡 Low Light Alert
```

---

## 📸 Project Screenshots

Add screenshots here:

### Dashboard Home

![Dashboard](images/dashboard_home.png)

### Pump ON State

![Pump ON](images/pump_on.png)

### Alert State

![Alerts](images/alert_state.png)

### Sensor Graph

![Graph](images/sensor_graph.png)

---

## 🎓 Learning Outcomes

Through this project, I learned:

* IoT System Design
* Sensor Simulation
* Automation Logic
* Smart Irrigation Concepts
* Dashboard Development
* Data Logging
* Python Programming
* Streamlit Development
* Smart Farming Concepts

---

## 🔮 Future Enhancements

* Cloud Integration
* MQTT Communication
* Real Hardware Sensors
* Mobile Notifications
* AI-Based Irrigation Prediction
* Weather Forecast Integration

---

## 👨‍💻 Author

**Kishor Kumar L**

Computer Science & Engineering (AIML) Student
Passionate about IoT, AI, Automation, Smart Systems, and Technology.

---
