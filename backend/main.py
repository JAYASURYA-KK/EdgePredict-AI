"""
EdgePredict AI - FastAPI Backend Server
Provides REST API endpoints for vehicle health prediction and monitoring.
"""

import os
import sys
from datetime import datetime
from typing import List, Optional

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI, Query, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel, Field

from backend.inference import predict_from_dict, get_predictor, LABEL_NAMES
from backend.database import (
    init_database,
    insert_vehicle_data,
    insert_prediction,
    insert_alert,
    get_recent_predictions,
    get_recent_alerts,
    get_health_history,
    get_latest_health,
    resolve_alert,
)

# Initialize app
app = FastAPI(
    title="EdgePredict AI",
    description="Edge AI-Based Vehicle Health and Predictive Maintenance System",
    version="1.0.0",
)

# CORS - allow frontend to connect from any origin
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ─── Pydantic Models ──────────────────────────────────────────────────────────

class SensorData(BaseModel):
    engine_rpm: float = Field(..., ge=0, le=10000, description="Engine RPM")
    coolant_temp: float = Field(..., ge=0, le=200, description="Coolant Temperature (°C)")
    battery_voltage: float = Field(..., ge=0, le=20, description="Battery Voltage (V)")
    fuel_pressure: float = Field(..., ge=0, le=200, description="Fuel Pressure (PSI)")
    intake_air_temp: float = Field(..., ge=-20, le=100, description="Intake Air Temperature (°C)")
    o2_sensor_voltage: float = Field(..., ge=0, le=2, description="O2 Sensor Voltage (V)")
    throttle_position: float = Field(..., ge=0, le=100, description="Throttle Position (%)")
    speed: float = Field(..., ge=0, le=300, description="Vehicle Speed (km/h)")


class PredictionResponse(BaseModel):
    predicted_label: int
    label_name: str
    health_score: float
    confidence: float
    is_anomaly: int
    analysis: dict
    probabilities: dict


class HealthResponse(BaseModel):
    status: str
    model_loaded: bool
    total_predictions: int
    current_health_score: float
    active_alerts: int
    uptime_seconds: float


class HistoryPoint(BaseModel):
    timestamp: str
    health_score: float
    predicted_label: int
    is_anomaly: int


# ─── Startup Event ────────────────────────────────────────────────────────────

@app.on_event("startup")
async def startup():
    """Initialize database and model on startup."""
    # Create data directory if needed
    os.makedirs(os.path.join(os.path.dirname(__file__), "..", "data"), exist_ok=True)

    # Initialize database
    init_database()

    # Pre-load model
    try:
        get_predictor()
        print("[OK] Model loaded successfully")
    except Exception as e:
        print(f"[WARN] Model not loaded: {e}")
        print("   Run 'python src/train_model.py' first to train models.")


# ─── API Endpoints ────────────────────────────────────────────────────────────

@app.get("/")
async def root():
    """Root endpoint - returns API info."""
    return {
        "service": "EdgePredict AI",
        "version": "1.0.0",
        "status": "running",
        "endpoints": {
            "/predict": "POST - Predict vehicle health from sensor data",
            "/health": "GET - System health status",
            "/history": "GET - Prediction history",
            "/alerts": "GET - Active alerts",
            "/dashboard": "GET - Dashboard HTML",
        },
    }


@app.post("/predict", response_model=PredictionResponse)
async def predict(data: SensorData):
    """
    Predict vehicle health from sensor data.
    Runs inference locally using ONNX Runtime (Edge AI).
    """
    # Convert to dict
    sensor_dict = data.model_dump()

    # Store sensor data in database
    vehicle_data_id = insert_vehicle_data(sensor_dict)

    # Run inference
    try:
        result = predict_from_dict(sensor_dict)
    except FileNotFoundError as e:
        raise HTTPException(
            status_code=503,
            detail=f"Model not available: {str(e)}. Train the model first using 'python src/train_model.py'",
        )

    # Store prediction
    prediction_record = {
        "vehicle_data_id": vehicle_data_id,
        "timestamp": datetime.now().isoformat(),
        "model_used": "xgboost",
        "predicted_label": result["predicted_label"],
        "health_score": result["health_score"],
        "confidence": result["confidence"],
        "is_anomaly": result["is_anomaly"],
    }
    insert_prediction(prediction_record)

    # Create alert if anomaly detected
    if result["is_anomaly"]:
        alert_record = {
            "timestamp": datetime.now().isoformat(),
            "alert_type": "maintenance",
            "severity": result["analysis"].get("severity", "warning"),
            "component": result["analysis"].get("component", "Unknown"),
            "message": result["analysis"].get("message", "Anomaly detected"),
            "health_score": result["health_score"],
            "predicted_label": result["predicted_label"],
        }
        insert_alert(alert_record)

    return result


@app.get("/health", response_model=HealthResponse)
async def health():
    """Get system health status and statistics."""
    latest = get_latest_health()
    alerts = get_recent_alerts(limit=100, unresolved_only=True)
    predictions = get_recent_predictions(limit=1)

    try:
        predictor = get_predictor()
        model_loaded = True
    except Exception:
        model_loaded = False

    return {
        "status": "healthy" if model_loaded else "degraded",
        "model_loaded": model_loaded,
        "total_predictions": len(get_recent_predictions(limit=10000)),
        "current_health_score": latest.get("health_score", 100.0),
        "active_alerts": len(alerts),
        "uptime_seconds": 0,  # Would track in production
    }


@app.get("/history")
async def history(limit: int = Query(default=100, ge=1, le=1000)):
    """Get prediction history for charts."""
    history_data = get_health_history(limit=limit)
    return {"history": history_data, "count": len(history_data)}


@app.get("/alerts")
async def alerts(unresolved_only: bool = Query(default=False)):
    """Get recent alerts."""
    alert_list = get_recent_alerts(limit=50, unresolved_only=unresolved_only)
    return {"alerts": alert_list, "count": len(alert_list)}


@app.post("/alerts/{alert_id}/resolve")
async def resolve(alert_id: int):
    """Mark an alert as resolved."""
    success = resolve_alert(alert_id)
    if not success:
        raise HTTPException(status_code=404, detail="Alert not found")
    return {"status": "resolved", "alert_id": alert_id}


@app.get("/dashboard")
async def dashboard():
    """Serve the dashboard HTML."""
    dashboard_path = os.path.join(
        os.path.dirname(__file__), "..", "frontend", "dashboard.html"
    )
    if os.path.exists(dashboard_path):
        return FileResponse(dashboard_path)
    raise HTTPException(status_code=404, detail="Dashboard not found")


@app.get("/api/info")
async def api_info():
    """Get model and system information."""
    predictor_status = {"model_loaded": False}
    try:
        predictor = get_predictor()
        predictor_status = predictor.get_status_summary()
        predictor_status["model_loaded"] = True
    except Exception:
        pass

    return {
        "application": "EdgePredict AI",
        "version": "1.0.0",
        "features": [
            "Edge AI Inference (ONNX Runtime)",
            "Real-time Anomaly Detection",
            "Predictive Maintenance Alerts",
            "Health Score Monitoring",
        ],
        "models": ["Isolation Forest", "Random Forest", "XGBoost"],
        **predictor_status,
    }


# ─── Main Entry Point ─────────────────────────────────────────────────────────

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "backend.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )
