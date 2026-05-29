# SmartHome Shield

## Integrated Home Security & Environmental Safety System

### Project Overview

SmartHome Shield is an IoT-based real-time monitoring and alert system designed to improve home safety and security.

The system continuously monitors environmental conditions and detects potential threats such as:

* High temperature
* Fire/Flame detection
* Unauthorized motion

When abnormal conditions are detected, automated email alerts are sent to the user for immediate action.

---

## Features

* Real-time temperature monitoring
* Real-time humidity monitoring
* Flame/fire detection
* Motion detection using PIR sensor
* Automated email alert system
* Arduino-Python integration
* Serial communication-based data transfer

---

## Components Used

### Hardware

* Arduino Mega 2560
* DHT11 Temperature & Humidity Sensor
* Flame Sensor
* PIR Motion Sensor
* Breadboard
* Jumper Wires
* USB Cable

### Software

* Arduino IDE
* Python
* PySerial
* SMTP Email Service

---

## Project Architecture

Sensor Layer
↓
Arduino Mega
↓
Serial Communication (9600 baud)
↓
Python Monitoring Application
↓
Condition Checking
↓
Email Alert System

---

## Workflow

### Step 1: Sensor Data Collection

The Arduino continuously reads data from:

* DHT11 Sensor

  * Temperature
  * Humidity

* Flame Sensor

  * Fire detection

* PIR Sensor

  * Motion detection

---

### Step 2: Data Transmission

Arduino transmits sensor readings through serial communication in the format:

temp,humidity,flame,pir

Example:

32.4,65.0,1,0

---

### Step 3: Data Processing

The Python application:

* Receives serial data
* Parses sensor values
* Checks alert conditions
* Generates real-time status logs

---

### Step 4: Alert Generation

Email notifications are automatically triggered when:

* Temperature exceeds 50°C
* Flame is detected
* Motion is detected

---

## Sensors Used

| Sensor       | Purpose                           |
| ------------ | --------------------------------- |
| DHT11        | Temperature & Humidity Monitoring |
| Flame Sensor | Fire Detection                    |
| PIR Sensor   | Motion Detection                  |

---

## Folder Structure

```text
SmartHome-Shield
│
├── Arduino
│   └── smart_alert_system.ino
│
├── Python
│   └── alert_monitor.py
│
├── Images
│   ├── circuit diagram.jpeg
│   └── Real-time circuit setup.jpeg
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Requirements

Install required dependency:

```bash
pip install pyserial
```

---

## Results

Successfully developed and tested a real-time IoT monitoring system capable of:

* Monitoring environmental conditions
* Detecting fire hazards
* Detecting motion events
* Sending automated email alerts
* Integrating hardware and software components seamlessly

---

## Key Learning Outcomes

Through this project, I learned:

* Arduino programming
* Sensor interfacing
* Serial communication
* Python-Arduino integration
* SMTP email automation
* Real-time monitoring systems
* IoT system design
* Hardware-software integration

---

## Future Improvements

* SMS notification support
* Mobile application integration
* Cloud dashboard monitoring
* ESP32 WiFi connectivity
* Buzzer/Siren-based alerts
* Data logging and analytics
