\# 🚌 Smart Bus Monitoring System



A real-time bus monitoring system with ESP32 integration, camera-based overcrowd detection, and geofencing capabilities for Kathmandu's public transportation system.



\## 📋 Table of Contents

\- \[Features](#-features)

\- \[Tech Stack](#-tech-stack)

\- \[System Architecture](#-system-architecture)

\- \[API Endpoints](#-api-endpoints)

\- \[Database Schema](#-database-schema)

\- \[Setup Instructions](#-setup-instructions)

\- \[Deployment](#-deployment)

\- \[ESP32 Configuration](#-esp32-configuration)

\- \[Dashboard Features](#-dashboard-features)

\- \[Geofencing](#-geofencing)

\- \[Contributing](#-contributing)

\- \[License](#-license)

\- \[Contact](#-contact)



\## ✨ Features



\### Real-time Monitoring

\- 📍 GPS tracking with live location on interactive map

\- 🚦 Vehicle status (ignition ON/OFF)

\- 📡 ESP32 connection status (online/offline)

\- ⚡ Speed and acceleration monitoring

\- 🕐 Last seen timestamp



\### Camera \& Passenger Detection

\- 👥 Real-time passenger counting

\- 📸 Image capture on overcrowd events

\- 🚨 Overcrowd alerts and notifications

\- 📚 Historical event gallery with images

\- 🔍 "View More" functionality for event history



\### Geofencing \& Route Management

\- 🟣 Gyaneshwor Marg route tracking (30m radius)

\- 🟠 Kathmandu district boundary monitoring

\- ⚠️ Automatic alerts for route deviations

\- 🗺️ Visual zone indicators on map

\- 📊 Zone status display (HOME/ROUTE/OUTSIDE)



\### User Interface

\- 🎨 Modern, responsive design

\- 🗺️ Interactive map with Leaflet.js

\- 📊 Real-time data updates (3s polling)

\- 📱 Mobile-friendly layout

\- 🎯 "Locate Bus" button for quick navigation



\## 🛠️ Tech Stack



\### Backend

\- \*\*Runtime\*\*: Cloudflare Workers (Edge Computing)

\- \*\*Database\*\*: Cloudflare D1 (SQLite)

\- \*\*Language\*\*: JavaScript (ES Modules)

\- \*\*API\*\*: RESTful endpoints



\### Frontend

\- \*\*HTML/CSS\*\*: Custom design with CSS variables

\- \*\*JavaScript\*\*: Vanilla JS with async/await

\- \*\*Maps\*\*: Leaflet.js with OpenStreetMap tiles

\- \*\*Fonts\*\*: Google Fonts (Plus Jakarta Sans, Inter, JetBrains Mono)



\### Hardware

\- \*\*Microcontroller\*\*: ESP32

\- \*\*GPS Module\*\*: NEO-6M or similar

\- \*\*Camera\*\*: ESP32-CAM or OV2640

\- \*\*Sensors\*\*: Accelerometer (MPU6050 or similar)



\## 🏗️ System Architecture



