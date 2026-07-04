<!-- ================================================================== -->
<!--                     EDGEPREDICT AI - README                        -->
<!-- ================================================================== -->

<h1 align="center">🚗 EdgePredict AI</h1>
<p align="center">
  <strong>Edge AI-Based Vehicle Health & Predictive Maintenance System</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?logo=python&style=for-the-badge" alt="Python 3.10+"/>
  <img src="https://img.shields.io/badge/FastAPI-0.104+-green?logo=fastapi&style=for-the-badge" alt="FastAPI"/>
  <img src="https://img.shields.io/badge/ONNX-Edge%20AI-purple?logo=onnx&style=for-the-badge" alt="ONNX Edge AI"/>
  <img src="https://img.shields.io/badge/XGBoost-Gradient%20Boosting-orange?style=for-the-badge" alt="XGBoost"/>
  <img src="https://img.shields.io/badge/SQLite-Local%20DB-lightgrey?style=for-the-badge" alt="SQLite"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="MIT License"/>
</p>

<p align="center">
  🏆 <strong>Tata Technologies InnoVent Hackathon</strong> — AI at the Edge Solutions for Automotive
</p>

---

## 📑 Table of Contents

- [1. Project Overview](#1-project-overview)
- [2. Problem Statement](#2-problem-statement)
- [3. Solution Approach](#3-solution-approach)
- [4. System Architecture](#4-system-architecture)
- [5. Workflow / Flowchart](#5-workflow--flowchart)
- [6. Dataset](#6-dataset)
- [7. Machine Learning Models](#7-machine-learning-models)
- [8. Edge AI Deployment (ONNX)](#8-edge-ai-deployment-onnx)
- [9. Technology Stack](#9-technology-stack)
- [10. Project Structure](#10-project-structure)
- [11. Quick Start Guide](#11-quick-start-guide)
- [12. API Endpoints](#12-api-endpoints)
- [13. Dashboard Features](#13-dashboard-features)
- [14. UI Screenshots](#14-ui-screenshots)
- [15. Project Plan & Timeline](#15-project-plan--timeline)
- [16. Deliverables Package](#16-deliverables-package)
- [17. Future Scope](#17-future-scope)
- [18. References](#18-references)
- [19. License](#19-license)

---

## 1. Project Overview

**EdgePredict AI** is a complete **Edge AI-based predictive maintenance system** for vehicles. It predicts component failures before they occur by running machine learning models locally on-device, with zero cloud dependency.

### Key Capabilities

| Capability | Description |
|------------|-------------|
| 🔮 **Predictive Maintenance** | Predicts failures **before** they occur using real-time sensor data |
| 🖥️ **Edge AI Inference** | Runs **locally** via ONNX Runtime — no cloud/internet required |
| 🧠 **3 ML Models** | Isolation Forest, Random Forest, and XGBoost ensemble |
| 📊 **Real-time Dashboard** | Interactive HTML dashboard with health monitoring |
| 🚨 **Alert System** | Generates alerts for engine, battery, temperature, and sensor anomalies |
| 🗄️ **Local Storage** | SQLite database for historical tracking |
| ⚡ **FastAPI Backend** | Lightweight REST API for all operations |

### Why EdgePredict AI?

- **❌ No internet needed** — works in remote areas, tunnels, basements
- **⚡ Real-time prediction** — milliseconds latency, not seconds
- **🔒 Privacy guaranteed** — all data stays on-device
- **💰 Cost effective** — no cloud hosting or API fees
- **🛠️ Easy maintenance** — self-contained Python application

---

## 2. Problem Statement

Modern vehicles generate vast amounts of sensor data through CAN Bus and OBD-II systems. However, this data is severely underutilized for proactive maintenance.

### Current Challenges

| Challenge | Impact |
|-----------|--------|
| 🚗 **Reactive Maintenance** | Most repairs happen AFTER breakdowns — costly downtime |
| 📡 **Data Overload** | Service technicians cannot analyze all sensor data manually |
| ☁️ **Cloud Dependency** | Existing AI solutions require constant internet connectivity |
| ⏱️ **Latency Issues** | Cloud-based analysis introduces unacceptable delays (seconds) |
| 🔓 **Privacy Concerns** | Vehicle data sent to external servers — security risk |

### Our Solution

**EdgePredict AI brings AI inference directly to the edge device**, solving all these challenges:

1. ✅ Predicts failures before they happen
2. ✅ Analyzes sensor data automatically with ML
3. ✅ Works fully offline — no internet required
4. ✅ Milliseconds-level inference latency
5. ✅ All data stays on-device

---

## 3. Solution Approach

### High-Level Approach

```
┌─────────────────────────────────────────────────────────────────┐
│                       DATA INGESTION                            │
│  Vehicle Sensors (CAN Bus/OBD-II)  │  Synthetic Data Generator  │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      PREPROCESSING                              │
│            StandardScaler Normalization                         │
│            Feature Extraction & Validation                      │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    ML MODEL ENSEMBLE                            │
│  🌲 Isolation Forest  │  🌳 Random Forest  │  ⚡ XGBoost        │
│  (Unsupervised)       │  (Supervised)      │  (Supervised)      │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    EDGE DEPLOYMENT                              │
│            ONNX Conversion → ONNX Runtime                       │
│            Local Inference — No Cloud Required                  │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    OUTPUT & VISUALIZATION                       │
│  📊 Dashboard   │  🚨 Alerts   │  📈 Analytics   │  🗄️ SQLite   │
└─────────────────────────────────────────────────────────────────┘
```

### Core Workflow

1. **Sensor Data Collection** — 8 real-time vehicle sensor readings
2. **Preprocessing** — StandardScaler normalization for consistent input
3. **ML Inference** — Ensemble models predict health status
4. **Health Scoring** — 0-100% health score with severity assessment
5. **Alert Generation** — Automatic alerts for anomalies
6. **Storage & Visualization** — Dashboard + SQLite persistence
7. **Continuous Monitoring** — 3-second simulation loop in real-time

---

## 4. System Architecture

> 📁 **View the full diagram:** [`deliverables/System_Architecture.svg`](deliverables/System_Architecture.svg)

The system follows a **6-layer modular architecture**:

### Layer 1: Data Sources
- **Vehicle Sensors** — CAN Bus / OBD-II interface (8 features)
- **Synthetic Data Generator** — Creates realistic training data (6,000+ samples)
- **SQLite Database** — Stores historical records and alert data

### Layer 2: Preprocessing
- **StandardScaler** — Normalizes all features to zero mean, unit variance
- **Feature Extraction** — Validates and prepares data for model input

### Layer 3: ML Models (Ensemble)
| Model | Type | Purpose |
|-------|------|---------|
| 🌲 **Isolation Forest** | Unsupervised | Anomaly detection baseline (200 estimators) |
| 🌳 **Random Forest** | Supervised | Multi-class classification (200 trees) |
| ⚡ **XGBoost** | Supervised | Best accuracy — production default (200 estimators) |

### Layer 4: Edge Deployment
- **ONNX Conversion** — All models converted to ONNX format
- **ONNX Runtime** — Lightweight, cross-platform inference engine
- **Pickle Fallback** — Automatic fallback if ONNX unavailable

### Layer 5: API Layer (FastAPI)
- RESTful endpoints for prediction, health checks, history & alerts
- CORS-enabled for frontend connectivity
- Auto-generated Swagger docs at `/docs`

### Layer 6: Output
- **📊 Dashboard** — Real-time HTML/CSS/JS with Chart.js
- **🚨 Alerts** — Severity-based notifications persisted in DB
- **📈 Analytics** — Health score history and trend analysis
- **🗄️ SQLite** — All predictions and alerts stored locally

---

## 5. Workflow / Flowchart

> 📁 **View the full diagram:** [`deliverables/System_Flowchart.svg`](deliverables/System_Flowchart.svg)

### Detailed Process Flow

```
┌──────────────────────────────────────────────────────────────────┐
│                          🚀 START                                │
│                    System Initialization                         │
└──────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌──────────────────────────────────────────────────────────────────┐
│                    📡 DATA INGESTION                             │
│  ┌───────────────────┐  ┌───────────────────┐  ┌─────────────┐  │
│  │ CAN Bus / OBD-II  │  │ Synthetic Data    │  │ 8 Features  │  │
│  │ Vehicle Sensors   │  │ Generator         │  │ Collected   │  │
│  └───────────────────┘  └───────────────────┘  └─────────────┘  │
└──────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌──────────────────────────────────────────────────────────────────┐
│                      ⚙️ PREPROCESSING                            │
│  ┌────────────────────┐  ┌──────────────────┐  ┌─────────────┐  │
│  │ StandardScaler     │  │ Feature          │  │ Data        │  │
│  │ Normalization      │  │ Extraction       │  │ Validation  │  │
│  └────────────────────┘  └──────────────────┘  └─────────────┘  │
└──────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌──────────────────────────────────────────────────────────────────┐
│                   🧠 ML MODEL PREDICTION                         │
│         ┌─────────────────────────────────────┐                 │
│         │   ONNX Runtime Inference Engine     │                 │
│         │  🌲 Isolation Forest  (Unsupervised) │                 │
│         │  🌳 Random Forest     (Supervised)   │                 │
│         │  ⚡ XGBoost           (Best Accuracy)│                 │
│         └─────────────────────────────────────┘                 │
└──────────────────────────────────────────────────────────────────┘
                              │
              ┌───────────────┴───────────────┐
              │                               │
              ▼                               ▼
┌─────────────────────────┐    ┌─────────────────────────────┐
│   ✅ NORMAL OPERATION   │    │   ⚠️ ANOMALY DETECTED       │
│   Health Score > 80%   │    │   Health Score < 70%        │
│   No alert generated    │    │   Alert generated           │
│   Dashboard: 🟢 Green   │    │   Component diagnosis       │
└─────────────────────────┘    └─────────────────────────────┘
              │                               │
              └───────────────┬───────────────┘
                              ▼
┌──────────────────────────────────────────────────────────────────┐
│                    💾 DATA STORAGE (SQLite)                      │
│  ┌────────────────────┐  ┌──────────────────┐  ┌─────────────┐  │
│  │ Prediction Record  │  │ Health Score     │  │ Alert       │  │
│  │ Saved              │  │ History          │  │ Stored      │  │
│  └────────────────────┘  └──────────────────┘  └─────────────┘  │
└──────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌──────────────────────────────────────────────────────────────────┐
│                    📊 DASHBOARD RENDERING                        │
│  ┌──────────────────┐  ┌────────────────┐  ┌─────────────────┐  │
│  │ Health Score     │  │ Component      │  │ Alert           │  │
│  │ Gauge            │  │ Status Cards   │  │ Notifications   │  │
│  └──────────────────┘  └────────────────┘  └─────────────────┘  │
│  ┌──────────────────┐  ┌────────────────┐                       │
│  │ Historical       │  │ Manual         │                       │
│  │ Trend Chart      │  │ Prediction     │                       │
│  └──────────────────┘  └────────────────┘                       │
└──────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌──────────────────────────────────────────────────────────────────┐
│                   🔄 CONTINUOUS MONITORING                      │
│              Live simulation every 3 seconds                    │
│              Real-time updates to dashboard                     │
└──────────────────────────────────────────────────────────────────┘
```

### Decision Logic

1. **Normal Path** → Health Score ≥ 80% → Green status → No alerts
2. **Warning Path** → Health Score 50-80% → Yellow status → Monitor
3. **Critical Path** → Health Score < 50% → Red status → Alert generated

---

## 6. Dataset

### Vehicle Sensor Features (8 total)

The system uses **8 sensor features** commonly available from OBD-II / CAN Bus interfaces:

| # | Feature | Normal Range | Unit | Description |
|---|---------|-------------|------|-------------|
| 1 | `engine_rpm` | 600 — 3,500 | RPM | Engine rotational speed |
| 2 | `coolant_temp` | 75 — 105 | °C | Engine coolant temperature |
| 3 | `battery_voltage` | 12.0 — 14.8 | V | Battery/alternator voltage |
| 4 | `fuel_pressure` | 25 — 85 | PSI | Fuel system pressure |
| 5 | `intake_air_temp` | 15 — 55 | °C | Intake air temperature |
| 6 | `o2_sensor_voltage` | 0.05 — 0.95 | V | Oxygen sensor reading |
| 7 | `throttle_position` | 0 — 100 | % | Throttle opening percentage |
| 8 | `speed` | 0 — 130 | km/h | Vehicle speed |

### Anomaly Types (Label Classes)

| Label | Class | Samples | Description |
|-------|-------|---------|-------------|
| 0 | ✅ **Normal** | 5,000 | Normal vehicle operation |
| 1 | 🔴 **Engine** | 300 | Misfire / overheating (high RPM, high coolant temp) |
| 2 | 🔋 **Battery** | 300 | Electrical failure (low voltage) |
| 3 | 🌡️ **Temperature** | 300 | Cooling system failure (high temps) |
| 4 | 📡 **Sensor** | 300 | Sensor malfunction (erratic readings) |

**Total Dataset:** 6,200 samples (stratified train/test split: 80/20)

### Data Generation

Synthetic data is generated using realistic statistical models:
- Normal samples use Gaussian distributions within healthy ranges
- Anomaly samples deliberately push one or more features beyond thresholds
- Timestamps simulate real driving scenarios (2-second intervals)
- Test set (1,200 samples) uses a different date range

---

## 7. Machine Learning Models

### Model Comparison

| Feature | 🌲 Isolation Forest | 🌳 Random Forest | ⚡ XGBoost |
|---------|-------------------|-----------------|-----------|
| **Type** | Unsupervised | Supervised | Supervised |
| **Algorithm** | Tree isolation | Ensemble of decision trees | Gradient boosting |
| **Purpose** | Anomaly baseline | Multi-class | Best accuracy (default) |
| **Estimators** | 200 | 200 | 200 |
| **Max Depth** | Auto | 20 | 12 |
| **Learning Rate** | N/A | N/A | 0.1 |
| **Subsample** | N/A | Bootstrap=True | 0.8 |
| **Output** | Binary (-1/1) | 5 classes | 5 classes + probabilities |
| **Inference** | ONNX + Pickle | ONNX + Pickle | ONNX + Pickle |

### Model Selection Strategy

1. **Isolation Forest** — Provides unsupervised anomaly detection baseline (no labels needed)
2. **Random Forest** — Robust multi-class classifier with ensemble averaging
3. **XGBoost** — **Default production model** with highest accuracy via gradient boosting

### Training Pipeline

All models undergo the same pipeline:
1. **Data Loading** — CSV parsed with pandas
2. **Train/Test Split** — 80/20 stratified split preserving class distribution
3. **Feature Scaling** — StandardScaler normalization
4. **Model Training** — Independent training with optimized hyperparameters
5. **Evaluation** — Accuracy, precision, recall, F1-score per class
6. **ONNX Conversion** — sklearn models converted for edge deployment

---

## 8. Edge AI Deployment (ONNX)

### Why ONNX?

| Benefit | Description |
|---------|-------------|
| 🏠 **Local Execution** | Runs entirely on-device — no cloud dependency |
| ⚡ **Low Latency** | Real-time inference in **<10 milliseconds** |
| 🔒 **Privacy** | All sensor data stays on the edge device |
| 📡 **Offline Operation** | Works without internet connectivity |
| 🔄 **Cross-platform** | Runs on Windows, Linux, macOS, ARM |
| 🔧 **Lightweight** | Minimal memory and CPU footprint |

### Deployment Architecture

```
Trained Model (sklearn/XGBoost)
         │
         ▼
    ONNX Conversion
  (skl2onnx / onnxmltools)
         │
         ▼
    ONNX Model (.onnx)
         │
    ┌────┴────┐
    ▼         ▼
ONNX Runtime  Pickle Fallback
(Preferred)   (Backup)
    │         │
    └────┬────┘
         ▼
  Inference Engine
  (EdgePredictor class)
```

### Fallback Mechanism

If ONNX Runtime is unavailable or the ONNX conversion fails:
1. Automatically falls back to **pickle (.pkl) models**
2. Transparent to the API — same prediction interface
3. Logs a warning but continues operating normally

---

## 9. Technology Stack

| Component | Technology | Version | Purpose |
|-----------|------------|---------|---------|
| 🐍 **Language** | Python | 3.10+ | Core programming language |
| 🧠 **ML Framework** | scikit-learn | 1.3+ | Isolation Forest, Random Forest, Preprocessing |
| ⚡ **Gradient Boosting** | XGBoost | 2.0+ | Best accuracy model |
| 🔄 **Edge AI** | ONNX Runtime | 1.16+ | Cross-platform inference engine |
| 🔄 **ONNX Conversion** | skl2onnx | 1.15+ | Model format conversion |
| ⚡ **Backend** | FastAPI | 0.104+ | REST API framework |
| 🌐 **Server** | Uvicorn | 0.24+ | ASGI server |
| 🗄️ **Database** | SQLite | Built-in | Local data persistence |
| 📊 **Charts** | Chart.js | 4.4+ | Dashboard visualizations |
| 📱 **Frontend** | HTML/CSS/JS | — | Real-time dashboard UI |
| 🔢 **Numerical** | NumPy | 1.24+ | Array operations |
| 📋 **Data** | Pandas | 2.0+ | Data manipulation |
| ✅ **Validation** | Pydantic | 2.5+ | Request/response validation |

---

## 10. Project Structure

```
edgepredict-ai/
│
├── 📁 src/                          # Source code
│   ├── 📄 generate_data.py          # Synthetic data generator (6,200 samples)
│   └── 📄 train_model.py            # ML training + ONNX conversion pipeline
│
├── 📁 backend/                      # Backend server
│   ├── 📄 main.py                   # FastAPI server (8 endpoints)
│   ├── 📄 inference.py              # ONNX Runtime inference engine
│   └── 📄 database.py               # SQLite database layer
│
├── 📁 frontend/                     # Frontend
│   └── 📄 dashboard.html            # Real-time dashboard UI (self-contained)
│
├── 📁 data/                         # Generated data & database
│   ├── 📄 vehicle_sensor_data.csv   # Training dataset (6,200 samples)
│   ├── 📄 vehicle_sensor_data_test.csv # Test dataset (1,200 samples)
│   ├── 📄 edgepredict.db            # SQLite database
│   ├── 📁 raw/                      # Raw data files
│   └── 📁 processed/                # Processed data files
│
├── 📁 models/                       # Trained ML models
│   ├── 📄 isolation_forest.pkl      # Isolation Forest model
│   ├── 📄 random_forest.pkl         # Random Forest model
│   ├── 📄 xgboost.pkl              # XGBoost model (default)
│   └── 📄 scaler.pkl               # StandardScaler parameters
│
├── 📁 scripts/                      # Utility scripts
│   ├── 📄 download_dataset.py       # External dataset downloader
│   └── 📄 generate_deliverables.py  # Deliverable files generator
│
├── 📁 deliverables/                 # Project deliverables package
│   ├── 📄 EdgePredict_AI_Project_Presentation.pptx   # 12-slide PPTX
│   ├── 📄 Project_Proposal.pdf                       # Full proposal
│   ├── 📄 Project_Timeline.pdf                       # 12-week roadmap
│   ├── 📄 References.pdf                             # Academic references
│   ├── 🖼️ System_Architecture.svg                   # Architecture diagram
│   ├── 🖼️ System_Flowchart.svg                      # Process flowchart
│   ├── 🖼️ Dashboard_UI.png                          # Dashboard screenshot
│   └── 🖼️ Alert_Screen.png                          # Alert screen screenshot
│
├── 📄 requirements.txt              # Python dependencies
├── 📄 README.md                     # This file
└── 📄 LICENSE                       # MIT License
```

---

## 11. Quick Start Guide

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)
- 4 GB RAM minimum
- 500 MB disk space

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

<details>
<summary>📦 Click to see all dependencies</summary>

```
numpy>=1.24.0        # Numerical computing
pandas>=2.0.0        # Data manipulation
scikit-learn>=1.3.0  # ML models & preprocessing
xgboost>=2.0.0       # Gradient boosting
skl2onnx>=1.15.0     # ONNX conversion
onnx>=1.15.0         # ONNX format
onnxruntime>=1.16.0  # ONNX inference
fastapi>=0.104.0     # REST API
uvicorn>=0.24.0      # ASGI server
pydantic>=2.5.0      # Data validation
python-multipart     # Form data support
aiofiles>=23.2.0     # Async file I/O
```
</details>

### Step 2: Generate Synthetic Dataset

```bash
python src/generate_data.py
```

This creates:
- `data/vehicle_sensor_data.csv` — 6,200 training samples
- `data/vehicle_sensor_data_test.csv` — 1,200 test samples

### Step 3: Train Machine Learning Models

```bash
python src/train_model.py
```

This trains 3 models and saves them to `models/`:
- ✅ `models/isolation_forest.pkl` — Unsupervised anomaly detection
- ✅ `models/random_forest.pkl` — Multi-class classification
- ✅ `models/xgboost.pkl` — Best accuracy (default)
- ✅ `models/scaler.pkl` — Feature normalization parameters

### Step 4: Start the Backend Server

```bash
uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
```

The server starts with:
- Model auto-loading on startup
- Database auto-initialization
- CORS enabled for all origins

### Step 5: Open the Dashboard

Navigate to: **[http://localhost:8000/dashboard](http://localhost:8000/dashboard)**

The dashboard will:
- Auto-connect to the backend
- Start live simulation every 3 seconds
- Display real-time health scores
- Show component statuses
- Generate alerts for anomalies

### Step 6: Test the API

```bash
# Test health endpoint
curl http://localhost:8000/health

# Test prediction with normal data
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "engine_rpm": 1500,
    "coolant_temp": 90,
    "battery_voltage": 13.2,
    "fuel_pressure": 55,
    "intake_air_temp": 35,
    "o2_sensor_voltage": 0.5,
    "throttle_position": 25,
    "speed": 60
  }'
```

---

## 12. API Endpoints

| Endpoint | Method | Description | Request | Response |
|----------|--------|-------------|---------|----------|
| `/` | GET | API info & available endpoints | — | Service metadata |
| `/predict` | POST | Vehicle health prediction | 8 sensor values JSON | Health score, label, confidence |
| `/health` | GET | System health status | — | Model loaded, prediction count |
| `/history` | GET | Prediction history | `?limit=100` | Array of historical data |
| `/alerts` | GET | Active alerts | `?unresolved_only=true` | Alert list |
| `/alerts/{id}/resolve` | POST | Resolve an alert | Alert ID | Success/failure |
| `/dashboard` | GET | HTML dashboard | — | Full dashboard UI |
| `/api/info` | GET | Model & system info | — | Model metadata |
| `/docs` | GET | Swagger docs | — | Interactive API docs |

### Prediction Request Format

```json
{
  "engine_rpm": 1500.0,
  "coolant_temp": 90.0,
  "battery_voltage": 13.2,
  "fuel_pressure": 55.0,
  "intake_air_temp": 35.0,
  "o2_sensor_voltage": 0.5,
  "throttle_position": 25.0,
  "speed": 60.0
}
```

### Prediction Response Format

```json
{
  "predicted_label": 0,
  "label_name": "Normal",
  "health_score": 98.5,
  "confidence": 0.9523,
  "is_anomaly": 0,
  "analysis": {
    "component": "All Systems",
    "status": "Healthy",
    "severity": "none",
    "message": "All vehicle systems operating normally.",
    "details": {
      "current_readings": {},
      "anomalous_sensors": []
    }
  },
  "probabilities": {
    "Normal": 0.9523,
    "Engine": 0.0182,
    "Battery": 0.0101,
    "Temperature": 0.0124,
    "Sensor": 0.0070
  }
}
```

---

## 13. Dashboard Features

### 🎯 Real-time Health Score

- **Circular gauge** with animated progress ring
- **Color-coded**: 🟢 Green (≥80%) | 🟡 Yellow (50-79%) | 🔴 Red (<50%)
- **Instant updates** every 3 seconds via live simulation

### 🔧 Component Status Cards

| Component | Sensor | Status Indicator |
|-----------|--------|-----------------|
| 🚗 Engine | RPM | Bar + Healthy/Warning/Critical |
| 🔋 Battery | Voltage | Bar + Healthy/Warning/Critical |
| 🌡️ Temperature | Coolant Temp | Bar + Normal/Warning/Critical |
| ⛽ Fuel System | Fuel Pressure | Bar + Normal/Warning/Critical |

### 🚨 Live Alerts Panel

- **Time-stamped** anomaly notifications
- **Severity badges**: 🚨 Critical | ⚠️ Warning | ℹ️ Info
- **Component diagnosis** with specific sensor readings
- **Health score** at time of alert
- **Scrollable list** with slide-in animations

### 📈 Health History Chart

- **Trend line** with smooth bezier curves
- **Anomaly threshold** (70%) dashed line
- **Interactive tooltips** on hover
- **Auto-scaling** with latest 50 data points

### 🔬 Manual Prediction Test

- **8 input fields** — one for each sensor feature
- **Preset buttons**: Normal / Anomaly Test
- **One-click predict** with instant result feedback
- **Toast notifications** for success/error

### 🔄 Live Simulation

- **Auto-generates** realistic sensor data every 3 seconds
- **8% anomaly rate** — random engine/battery/temperature/sensor faults
- **Pause/Resume** toggle with status indicator
- **Updates dashboard** in real-time

### 📱 Responsive Design

- **Desktop** (1440px+): full 4-column grid
- **Tablet** (768-1200px): 2-column layout
- **Mobile** (<768px): single-column stacking
- **Dark theme** optimized for automotive displays

---

## 14. UI Screenshots

### Dashboard UI

> 📁 **View full image:** [`deliverables/Dashboard_UI.png`](deliverables/Dashboard_UI.png)

The main dashboard showing:
- Health score gauge (green/yellow/red)
- Component status cards
- Health history chart (Chart.js)
- Alert notifications panel
- Manual prediction inputs
- Live simulation controls

### Alert Screen

> 📁 **View full image:** [`deliverables/Alert_Screen.png`](deliverables/Alert_Screen.png)

Anomaly detection in action showing:
- Red health score for critical condition
- Component fault diagnosis
- Active alert notification with severity
- Anomalous sensor readings highlighted

---

## 15. Project Plan & Timeline

> 📁 **View full document:** [`deliverables/Project_Timeline.pdf`](deliverables/Project_Timeline.pdf)

### 12-Week Development Roadmap

```
Phase 1: Foundation (Weeks 1-3)
├── Week 1: Project Setup & Research
│   ├── Define requirements and architecture
│   ├── Research vehicle sensor data patterns
│   └── Set up development environment
├── Week 2: Data Pipeline
│   ├── Build synthetic data generator
│   ├── Create preprocessing pipeline
│   └── Implement SQLite database schema
└── Week 3: ML Model Training
    ├── Train Isolation Forest (unsupervised baseline)
    ├── Train Random Forest (supervised multi-class)
    ├── Train XGBoost (best accuracy)
    └── Evaluate and compare model performance

Phase 2: Edge Deployment (Weeks 4-6)
├── Week 4: ONNX Conversion
│   ├── Convert sklearn models to ONNX format
│   ├── Implement ONNX Runtime inference engine
│   └── Build pickle fallback mechanism
├── Week 5: Backend API Development
│   ├── Implement FastAPI REST endpoints
│   ├── Add database CRUD operations
│   └── Create alert generation system
└── Week 6: Integration Testing
    ├── End-to-end API testing
    ├── Model accuracy validation
    └── Performance benchmarking

Phase 3: Frontend & Dashboard (Weeks 7-9)
├── Week 7: Dashboard Design
│   ├── Design UI mockups and wireframes
│   ├── Implement health score gauge
│   └── Create component status cards
├── Week 8: Dashboard Development
│   ├── Integrate Chart.js for trend visualization
│   ├── Build alert panel with real-time updates
│   └── Add manual prediction input form
└── Week 9: Simulation & Polish
    ├── Implement live simulation mode
    ├── Add responsive design
    └── Polish UI/UX with animations

Phase 4: Documentation & Delivery (Weeks 10-12)
├── Week 10: Testing & QA
│   ├── Comprehensive system testing
│   ├── Edge case handling
│   └── Performance optimization
├── Week 11: Documentation
│   ├── Write README and setup guide
│   ├── Create API documentation
│   └── Prepare user manual
└── Week 12: Final Polish & Submission
    ├── Create project presentation
    ├── Record demo video
    └── Final submission package
```

### Key Milestones

| Week | Milestone |
|------|-----------|
| 3 | ✅ All 3 ML models trained and evaluated |
| 4 | ✅ ONNX models deployed and tested |
| 6 | ✅ Backend API fully functional |
| 8 | ✅ Dashboard MVP complete |
| 9 | ✅ Live simulation working |
| 10 | ✅ All tests passing |
| 11 | ✅ Documentation complete |
| 12 | ✅ Final submission package ready |

---

## 16. Deliverables Package

All project deliverables are organized in the **`deliverables/`** folder for easy submission to Google Drive / hackathon platform.

### Folder Structure (Google Drive Ready)

```
📁 Team_Name_EdgePredict_AI/
│
├── 📄 EdgePredict_AI_Project_Presentation.pptx   # 12-slide presentation
├── 📄 Project_Proposal.pdf                        # Full project proposal
├── 📄 Project_Timeline.pdf                        # 12-week development plan
├── 📄 References.pdf                              # Academic & technical refs
├── 🖼️ System_Architecture.svg                     # System architecture diagram
├── 🖼️ System_Flowchart.svg                        # Process flowchart
├── 🖼️ Dashboard_UI.png                            # Dashboard screenshot
└── 🖼️ Alert_Screen.png                            # Alert screen screenshot
```

### What Each Deliverable Contains

| File | Type | Content |
|------|------|---------|
| **Presentation** | PPTX (47 KB) | 12 slides: Title, Problem, Solution, Architecture, Dataset, ML Models, Edge AI, API/Dashboard, Results, Tech Stack, Future Scope, Thank You — dark theme with custom cards and accents |
| **Proposal** | PDF (9 KB) | 10 sections: Executive Summary through Future Scope — dark-themed professional document |
| **Timeline** | PDF (5 KB) | 4 phases over 12 weeks with detailed weekly tasks + milestone summary |
| **References** | PDF (2 KB) | 12 references: academic papers (Isolation Forest, Random Forests, XGBoost), technical docs (ONNX, FastAPI, Chart.js, SQLite), industry standards (ISO 26262, SAE J1939, OBD-II) |
| **Architecture** | SVG (11 KB) | 6-layer system diagram showing data flow from sensors → preprocessing → ML → ONNX → API → output |
| **Flowchart** | SVG (8 KB) | End-to-end process flow with branching logic for normal/anomaly paths |
| **Dashboard UI** | PNG (376 KB) | Live screenshot of the actual working dashboard with health gauge, component cards, chart, and alerts |
| **Alert Screen** | PNG (383 KB) | Screenshot showing anomaly detection with red health status and active alert notifications |

---

## 17. Future Scope

### Short-term Enhancements

| Feature | Description | Priority |
|---------|-------------|----------|
| 📱 **Mobile App** | React Native dashboard for smartphones | High |
| 🔧 **Real Vehicle Integration** | Connect to actual CAN Bus hardware | High |
| 📡 **MQTT Protocol** | Real-time data streaming from vehicle ECUs | Medium |
| 🧠 **Deep Learning** | LSTM/Transformer models for time-series prediction | Medium |

### Long-term Vision

| Feature | Description | Impact |
|---------|-------------|--------|
| 📊 **Fleet Management** | Multi-vehicle monitoring dashboard | 🏢 Enterprise |
| ☁️ **Hybrid Cloud** | Optional cloud sync for fleet analytics | 🌐 Scale |
| 🔔 **Push Notifications** | SMS/email alerts for critical failures | 📱 Reach |
| 🎯 **RUL Prediction** | Remaining Useful Life estimation | 🔮 Precision |
| 🗺️ **GPS Integration** | Location-based maintenance alerts | 📍 Context |
| 🔄 **OTA Updates** | Over-the-air model updates | 🚀 Agility |

---

## 18. References

> 📁 **View full document:** [`deliverables/References.pdf`](deliverables/References.pdf)

### Academic Papers

1. **Liu, F. T., Ting, K. M., & Zhou, Z. H.** (2008). Isolation Forest. *In 2008 Eighth IEEE International Conference on Data Mining*.
2. **Breiman, L.** (2001). Random Forests. *Machine Learning*, 45(1), 5-32.
3. **Chen, T., & Guestrin, C.** (2016). XGBoost: A Scalable Tree Boosting System. *In Proceedings of the 22nd ACM SIGKDD*.

### Technical Documentation

4. **ONNX Runtime.** Microsoft. https://onnxruntime.ai/
5. **scikit-learn: Machine Learning in Python.** Pedregosa et al. *JMLR 12*, pp. 2825-2830, 2011.
6. **FastAPI: Modern, fast web framework for building APIs.** https://fastapi.tiangolo.com/
7. **Chart.js: Simple, clean HTML5 JavaScript charts.** https://www.chartjs.org/
8. **SQLite: Small, fast, self-contained SQL database engine.** https://www.sqlite.org/

### Industry Standards

9. **Tata Technologies InnoVent Hackathon.** (2026). AI at the Edge Solutions for Automotive. Competition Guidelines.
10. **ISO 26262:** Road vehicles — Functional safety. International Standard, 2018.
11. **SAE J1939:** Serial Control and Communications Heavy Duty Vehicle Network. SAE International.
12. **OBD-II Diagnostic Standards.** SAE J1979/J1962.

---

## 19. License

This project is licensed under the **MIT License**.

```
MIT License

Copyright (c) 2026 EdgePredict AI Team

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

---

<p align="center">
  <strong>EdgePredict AI</strong> — Built for <strong>Tata Technologies InnoVent</strong><br>
  🏆 AI at the Edge Solutions for Automotive<br><br>
  <em>Predict failures before they happen. 🚗⚡🔮</em>
</p>
